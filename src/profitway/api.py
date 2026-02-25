import requests
import json
import re
from enum import Enum
from util import CostMetrics, RevenueMetrics, Filters, Jobs



class CraftsimData:
    def __init__(self, home_server, cost_metric=CostMetrics.MAT_MIN_COST, revenue_metric=RevenueMetrics.REV_REG_MIN):
        self.home_server = home_server
        self.cost_metric = cost_metric
        self.revenue_metric = revenue_metric
        self.response = {}
        self.crafted_items = []

    def _prepare_payload(self, payload):
        cleansed_payload = {}
        for key in payload.keys():
            item = payload[key]
            if isinstance(item, list):
                fresh_list = []
                for i in item:
                    if isinstance(i, Enum):
                        fresh_list.append(i.value)
                    else:
                         fresh_list.append(i)
                cleansed_payload[key] = fresh_list
            elif isinstance(item, Enum):
                cleansed_payload[key] = item.value
            else:
                cleansed_payload[key] = item

        return cleansed_payload

    def call_craftsim_post(self,
                           sales_per_week,
                           median_sale_price,
                           max_material_cost,
                           filters=[
                               Filters.ARMS,
                               Filters.TOOLS,
                               Filters.FURNISHINGS,
                               Filters.EXT_FURNISHINGS,
                               Filters.INT_FURNISHINGS,
                               Filters.OUTDOOR_FURNISHINGS,
                               Filters.CHAIRS_AND_BEDS,
                               Filters.TABLES,
                               Filters.TABLETOP,
                               Filters.WALL_MOUNTED,
                               Filters.RUGS,
                               Filters.PAINTINGS,
                               Filters.MEDS_AND_MEALS,
                               Filters.TOOLS,
                               Filters.ARMOR,
                               Filters.ACCESSORIES

                           ],
                           jobs=[Jobs.OMNI],
                           stars=-1,
                           lvl_lower_limit=-1,
                           lvl_upper_limit=100,
                           yields=-1,
                           hide_expert_recipes=True):
        request_url = 'https://docs.saddlebagexchange.com/api/v2/craftsim'
        payload = {
            'home_server': self.home_server,
            'cost_metric': self.cost_metric,
            'revenue_metric': self.revenue_metric,
            'sales_per_week': sales_per_week,
            'median_sale_price': median_sale_price,
            'max_material_cost': max_material_cost,
            'filters': filters,
            'jobs': jobs,
            'stars': stars,
            'lvl_lower_limit': lvl_lower_limit,
            'lvl_upper_limit': lvl_upper_limit,
            'yields': yields,
            'hide_expert_recipes': hide_expert_recipes
        }
        print(json.dumps(self._prepare_payload(payload)))
        res = requests.post(request_url, json=self._prepare_payload(payload))
        if res.status_code != requests.codes.ok:
            print(f"Server response was not ok; {res.status_code}")
            res.raise_for_status()
            return
        self.response = res.json()
        self.crafted_items = self.response['data']
        return

    def sort_result_by_field(self, field_name="profitEst"):
        crafted_items_by_proft = {}
        parent_field = None
        if (re.match(r'revenue_(avg|home_min_listing|region_min_listing|median)', field_name)):
            parent_field = 'revenueEst'
        elif (re.match(r'material_(min_listing_cost|avg_cost|median_cost)', field_name)):
            parent_field = 'costEst'
        elif (field_name == 'profitEst'):
            pass
        else:
            print(f'Sort field provided, "{field_name}" was not a valid option. Failed to sort output')
            return

        for item in self.response['data']:
            target_field_value = item[field_name] if parent_field == None else item[parent_field][field_name]
            crafted_items_by_proft[str(target_field_value)] = item

        self.crafted_items.clear()

        sorted_profits = list(crafted_items_by_proft.keys())
        sorted_profits.sort(key=int, reverse=True)
        print(sorted_profits)
        for price in sorted_profits:
            self.crafted_items.append(crafted_items_by_proft[price])

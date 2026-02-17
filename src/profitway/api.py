import requests
import json
from enum import Enum, StrEnum, IntEnum

class CostMetrics(StrEnum):
    MAT_AVG_COST = "material_avg_cost"
    MAT_MED_COST = "material_median_cost"
    MAT_MIN_COST = "material_min_listing_cost"

class RevenueMetrics(StrEnum):
    REV_AVG = 'revenue_average'
    REV_MED = 'revenue_median'
    REV_HOME_MIN = 'revenue_home_min_listing'
    REV_REG_MIN = 'revenue_region_min_listing'

class Jobs(IntEnum):
    OMNI = 0
    CRP = 8
    BSM = 9
    ARM = 10
    GSM = 11
    LTW = 12
    WVR = 13
    ALC = 14
    CUL = 15

class Filters(IntEnum):
    ARMS = 1
    TOOLS = 2
    ARMOR = 3
    ACCESSORIES = 4
    MEDS_AND_MEALS = 5
    MATERIALS = 6
    OTHER = 7
    PUG_ARMS = 9
    GLD_ARMS = 10
    MRD_ARMS = 11
    ARC_ARMS = 12
    LNC_ARMS = 13
    THM_ARMS = 14
    CNJ_ARMS = 15
    ACN_ARMS = 16
    SHIELDS = 17
    CRP_TOOLS = 19
    BSM_TOOLS = 20
    ARM_TOOLS = 21
    GSM_TOOLS = 22
    LTW_TOOLS = 23
    WVR_TOOLS = 24
    ALC_TOOLS = 25
    CUL_TOOLS = 26
    MIN_TOOLS = 27
    BTN_TOOLS = 28
    FIS_TOOLS = 29
    FIS_TACKLE = 30
    HEAD = 31
    BODY = 33
    LEGS = 35
    HANDS = 36
    FEET = 37
    NECKLACES = 39
    EARRINGS = 40
    BRACELETS = 41
    RINGS = 42
    MEDICINE = 43
    INGREDIENTS = 44
    MEALS = 45
    SEAFOOD = 46
    STONE = 47
    METAL = 48
    LUMBER = 49
    CLOTH = 50
    LEATHER = 51
    BONE = 52
    REAGENTS = 53
    DYES = 54
    WEAPON_PARTS = 55
    FURNISHINGS = 56
    MATERIA = 57
    CRYSTALS = 58
    CATALYSTS = 59
    MISC = 60
    EXT_FURNISHINGS = 65
    INT_FURNISHINGS = 66
    OUTDOOR_FURNISHINGS = 67
    CHAIRS_AND_BEDS = 68
    TABLES = 69
    TABLETOP = 70
    WALL_MOUNTED = 71
    RUGS = 72
    ROG_ARMS = 73
    SEASONAL_MISC = 74
    MINIONS = 75
    DRK_ARMS = 76
    MAC_ARMS = 77
    AST_ARMS = 78
    AIRSUB_COMPONENTS = 79
    ORCHESTRION_COMPONENTS = 80
    GARDENING = 81
    PAINTINGS = 82
    SAM_ARMS = 83
    RDM_ARMS = 84
    SCH_ARMS = 85
    GNB_ARMS = 86
    DNC_ARMS = 87
    RPR_ARMS = 88
    SGE_ARMS = 89
    REGISTRABLE_MISC = 90
    BLU_ARMS = 105
    VPR_ARMS = 91
    PCT_ARMS = 92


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

    def sort_result_by_profit(self):
        crafted_items_by_proft = {}
        for item in self.response['data']:
            crafted_items_by_proft[str(item['profitEst'])] = item

        self.crafted_items.clear()

        sorted_profits = list(crafted_items_by_proft.keys())
        sorted_profits.sort(key=int, reverse=True)
        print(sorted_profits)
        for price in sorted_profits:
            self.crafted_items.append(crafted_items_by_proft[price])
import json
import datetime
from api import *

def main():
    craftsim = CraftsimData("Seraph", cost_metric=CostMetrics.MAT_AVG_COST, revenue_metric=RevenueMetrics.REV_AVG)
    craftsim.call_craftsim_post(10, 100000, 100000, jobs=[Jobs.BSM, Jobs.ALC, Jobs.ARM, Jobs.CRP, Jobs.GSM, Jobs.LTW, Jobs.WVR], lvl_upper_limit=1000, hide_expert_recipes=False)
    craftsim.sort_result_by_profit()
    today = datetime.date.today()
    file_name = f'./output_{today.isoformat()}.json'
    with open(file_name, 'wt') as output:
        output.write(json.dumps(craftsim.crafted_items, indent=2))
    return

if __name__ == '__main__':
    main()
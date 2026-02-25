import json
import datetime
from api import *

def main():
    craftsim = CraftsimData("Leviathan", cost_metric=CostMetrics.MAT_MIN_COST, revenue_metric=RevenueMetrics.REV_REG_MIN)
    craftsim.call_craftsim_post(50, 75000, 1000000, jobs=[Jobs.BSM, Jobs.ALC, Jobs.ARM], lvl_upper_limit=90, hide_expert_recipes=True)
    craftsim.sort_result_by_field()
    today = datetime.date.today()
    file_name = f'./output_{today.isoformat()}.json'
    with open(file_name, 'wt') as output:
        output.write(json.dumps(craftsim.crafted_items, indent=2))
    return

if __name__ == '__main__':
    main()
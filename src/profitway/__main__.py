import json
import datetime
from api import *

def main():
    craftsim = CraftsimData("Seraph", revenue_metric=RevenueMetrics.REV_REG_MIN)
    craftsim.call_craftsim_post(50, 40000, 100000, jobs=[Jobs.BSM, Jobs.ALC, Jobs.ARM, Jobs.CRP, Jobs.GSM, Jobs.LTW, Jobs.WVR], lvl_upper_limit=84)
    craftsim.sort_result_by_profit()
    today = datetime.date.today()
    file_name = f'./output_{today.isoformat()}.json'
    with open(file_name, 'wt') as output:
        output.write(json.dumps(craftsim.crafted_items, indent=2))
    return

if __name__ == '__main__':
    main()
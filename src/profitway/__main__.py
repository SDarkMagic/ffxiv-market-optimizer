import json
import datetime
import argparse
import util
from pathlib import Path
from api import *

def fetch_from_saddlebag(args: argparse.Namespace):
    print('called fetch from saddlebag')
    cost_metric = util.CostMetrics.get_member_from_index(args.material_cost_metric)
    rev_metric = util.RevenueMetrics.get_member_from_index(args.revenue_metric)
    craftsim = CraftsimData(args.server, cost_metric=cost_metric, revenue_metric=rev_metric)
    jobs = util.parse_jobs(args.jobs)
    craftsim.call_craftsim_post(args.qty, args.price, args.cost, jobs=jobs, lvl_upper_limit=args.lvl_upper_limit, hide_expert_recipes=args.hide_expert)
    craftsim.sort_result_by_field()
    output = args.output
    if not output.is_file():
        today = datetime.date.today()
        output = output / f'output_{today.isoformat()}.json'

    with open(output, 'wt') as output:
        output.write(json.dumps(craftsim.crafted_items, indent=2))
    return

def main():
    parser = argparse.ArgumentParser("profitway", description="A program for fetching and calculating optimal crafts based on market conditions in FFXIV.")
    subparsers = parser.add_subparsers()

    fetch_parser = subparsers.add_parser("fetch", help="Main function. Calls the saddlebag exchange api endpoint, then sorts returned data.")
    fetch_parser.add_argument("-s", '--server', help='Home server name. Make sure you spell this correctly.', required=True, type=str)
    fetch_parser.add_argument('-j', '--jobs', help="Comma separated list of jobs that can be used to complete the returned crafts. Defaults to omnicrafter.", required=False, default='omni', type=str)
    fetch_parser.add_argument('-l', '-L', '--lvl-upper-limit', help='Max level requirement for the returned crafts. Defaults to max level.', required=False, default=1000, type=int)
    fetch_parser.add_argument('-q', '--qty', '--quantity', help='Amount sold per week. Defaults to 50.', type=int, default=50, required=False)
    fetch_parser.add_argument('-p', '--price', '--sale-price', help='Median sale price.', type=int, required=True)
    fetch_parser.add_argument('-c', '--cost', '--mat-cost', help='Maximum amount of gil you are willing to spend on materials. If gathering your own materials, set this high.', type=int, required=True)
    fetch_parser.add_argument('-e', '--hide-expert', help='Hide expert recipes from the search. Will not return any results that require expert recipes to sell.', action='store_true', required=False, default=False)
    fetch_parser.add_argument('-m', '--material-cost-metric', help='How material cost should be evalutated when searching. 0 for average material cost, 1 for median material cost, 2 for material minimum cost. Defaults to 0 for average material cost.', default=2, choices=[0, 1, 2], required=False, type=int)
    fetch_parser.add_argument('-r', '--revenue-metric', help='How to find target revenue when searching. 0 for average revenue, 1 for median revenue, 2 for home server minimum revenue, 2 for data center region minimum revenue. Defaults to 0 for average revenue.', type=int, default=0, choices=[0, 1, 2, 3], required=False)
    fetch_parser.add_argument('-o', '--output', help='Target destination for the output json file. Can be either a folder or a file name. Will default to outputting in the cwd.', type=Path, required=False, default=Path('./'))
    # TODO
    # Add sort method and filter arguments


    fetch_parser.set_defaults(func=fetch_from_saddlebag)

    args = parser.parse_args()
    args.func(args)

    """
    craftsim = CraftsimData("Leviathan", cost_metric=CostMetrics.MAT_MIN_COST, revenue_metric=RevenueMetrics.REV_REG_MIN)
    craftsim.call_craftsim_post(50, 75000, 1000000, jobs=[Jobs.BSM, Jobs.ALC, Jobs.ARM], lvl_upper_limit=90, hide_expert_recipes=True)
    craftsim.sort_result_by_field()
    today = datetime.date.today()
    file_name = f'./output_{today.isoformat()}.json'
    with open(file_name, 'wt') as output:
        output.write(json.dumps(craftsim.crafted_items, indent=2))
    return
    """

if __name__ == '__main__':
    main()
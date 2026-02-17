import re
from enum import Enum, StrEnum, IntEnum

class CostMetrics(StrEnum):
    MAT_AVG_COST = "material_avg_cost"
    MAT_MED_COST = "material_median_cost"
    MAT_MIN_COST = "material_min_listing_cost"

class RevenueMetrics(StrEnum):
    REV_AVG = 'revenue_avg'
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

def parse_jobs(jobs: str) -> list[Jobs]:
    job_list = []
    if re.match(r'omni|all', jobs) != None:
        job_list.append(Jobs.OMNI)
        return job_list

    pattern = re.compile(r"""
        (?P<arm>arm(orer)?$) |
        (?P<crp>carpenter|crp) |
        (?P<bsm>blacksmith|bsm) |
        (?P<gsm>goldsmith|gsm) |
        (?P<ltw>leatherworker|ltw) |
        (?P<wvr>weaver|wvr) |
        (?P<alc>alc(hemist)?$) |
        (?P<cul>cul(inarian)?$)
    """, re.I)

    for job in jobs.split(','):
        match_object = pattern.fullmatch(job)
        match match_object.lastgroup:
            case 'arm':
                job_list.append(Jobs.ARM)
            case 'crp':
                job_list.append(Jobs.CRP)
            case 'bsm':
                job_list.append(Jobs.BSM)
            case 'gsm':
                job_list.append(Jobs.GSM)
            case 'ltw':
                job_list.append(Jobs.LTW)
            case 'wvr':
                job_list.append(Jobs.WVR)
            case 'alc':
                job_list.append(Jobs.ALC)
            case 'cul':
                job_list.append(Jobs.CUL)
            case _:
                print(f'Error: The job "{job}" could not be parsed and will not be included in the search.')
    return job_list
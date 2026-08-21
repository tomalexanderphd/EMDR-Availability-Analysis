"""
Recode specification — EMDR / N-SUMHSS 2024
Auto-deposited by Chunk 16. Every derived variable used in the headline model.

PUF codes are STRINGS: '1'=Yes, '0'=No, 'L'/'.L'=logical skip (structural, NOT imputed),
'M'/'.M'=item missing (MICE handles these), 'D'=Don't know.
"""
SEED = 2024

OUTCOME = "TREATEMDR"                      # Q.B6; EMDR_CAP = 1 if '1' else 0
ANALYTIC_BASE = "TREATEMDR in ('0','1')"   # drops .L (n=7615) and .M (n=6105)

THERAPY_COMPONENTS = {'individual_psychotherapy': 'TREATPSYCHOTHRPY', 'cbt': 'TREATCOGTHRPY', 'dbt': 'TREATDIALTHRPY', 'group_therapy': 'TREATGRPTHRPY', 'family_therapy': 'TREATFAMTHRPY'}
# therapy_index = count of the 5 modalities above; EMDR EXCLUDED from its own index.
# NaN if ANY component is item-missing (not silently counted as No).

BREADTH_ITEMS = {'case_management': 'MHCASEMGMT', 'intensive_case_mgmt': 'MHINTCASEMGMT', 'act': 'ASSERTCOMM', 'integrated_primary_care': 'PRIMARYCARE', 'crisis_team': 'CRISISTEAM2', 'psych_emergency': 'MHEMGCY', 'suicide_prevention': 'MHSUICIDE', 'peer_support': 'MHCONSUMER', 'psychosocial_rehab': 'MHPSYCHREHAB', 'vocational_rehab': 'MHVOCREHAB', 'supported_employment': 'SUPPEMPLOY', 'housing': 'MHHOUSING', 'education_services': 'MHEDUCATION'}
# service_breadth_index = count of ancillary/support services; contains NO psychotherapy
# modality, so it is non-redundant with therapy_index by construction.

PAY_ITEMS = {'pay_medicaid': 'REVCHK5_MH', 'pay_medicare': 'REVCHK8_MH', 'pay_private': 'REVCHK2_MH', 'pay_cash': 'REVCHK1_MH', 'pay_slidingfee': 'FEESCALE', 'pay_assistance': 'PAYASST'}

OWNERSHIP_MAP    = {'1': 'For-profit', '2': 'Non-profit', '3': 'Government', '4': 'Government', '5': 'Government', '6': 'Government'}                 # ref = For-profit
FACILITY_TYPE_MAP = {'11': 'Outpatient MH', '8': 'CMHC', '9': 'CCBHC', '1': 'Hospital/inpatient', '2': 'Hospital/inpatient', '3': 'Hospital/inpatient', '4': 'Residential', '5': 'Residential', '6': 'Residential', '7': 'VAMC/VA', '10': 'Partial/multi/other', '12': 'Partial/multi/other', '13': 'Partial/multi/other'}         # ref = Outpatient MH; VAMC kept separate
LEVEL_OF_CARE = "hierarchical from SETTINGIP > SETTINGRC > SETTINGDTPH > SETTINGOP; ref = Outpatient"
AGE_POPULATION = "child/adolescent-serving (YNGCHLD|CHILDREN|ADOLES) vs Adults only; ref = Adults only"
VETERAN_SERVING = "any of SRVC113_MH (veterans), SRVC114_MH (active duty), SRVC115_MH (military families)"
LICENSURE = "LICENMH_MH (state MENTAL HEALTH agency licensure)"
ACCREDITATION = "JCAHO_MH OR CARF_MH"
FQHC_CAT = "FQHC / Not FQHC / Don't know ('D' kept as its own level); ref = Not FQHC"
CLUSTER_VAR = "LOCATIONSTATE (STATE)"
ORG_ID = None   # the PUF releases NO parent-organization identifier (MPRID is facility-unique)

HEADLINE_FORMULA = "EMDR_CAP ~ C(ownership, Treatment('For-profit')) + C(facility_type, Treatment('Outpatient MH')) + C(level_of_care, Treatment('Outpatient')) + accreditation + licensure + pay_medicaid + pay_medicare + pay_private + pay_cash + pay_slidingfee + pay_assistance + therapy_index + TREATDUALMHSA_bin + service_breadth_index + C(age_population, Treatment('Adults only')) + veteran_serving + M1NETWORK_bin + individual_psychotherapy + RELIG_bin + C(FQHC_cat, Treatment('Not FQHC')) + C(focus_cat, Treatment('MH-only'))"

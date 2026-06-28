from __future__ import annotations

from dataclasses import dataclass


OPENALEX_MAILTO = ""
YEAR_FROM = 2006
YEAR_TO = 2026
ARTICLES_PER_JOURNAL = 100
CANDIDATES_PER_JOURNAL = 400
SUCCESS_TARGET_PER_JOURNAL = 100


@dataclass(frozen=True)
class JournalSpec:
    corpus_group: str
    corpus_subgroup: str
    journal: str
    openalex_source_id: str
    issn_l: str
    retrieval_note: str


JOURNALS = [
    JournalSpec("water", "water", "Water Resources Research", "S204847658", "0043-1397", "Wiley; PDF-direct sometimes available"),
    JournalSpec("water", "water", "Journal of Hydrology", "S55737203", "0022-1694", "Elsevier; structured landing page or DOI handling likely needed"),
    JournalSpec("water", "water", "Advances in Water Resources", "S145524021", "0309-1708", "Elsevier; structured landing page or DOI handling likely needed"),
    JournalSpec("water", "water", "Water Research", "S52566953", "0043-1354", "Elsevier; structured landing page or DOI handling likely needed"),
    JournalSpec("water", "water", "Hydrology and Earth System Sciences", "S93121129", "1027-5606", "Copernicus; HTML/PDF friendly"),
    JournalSpec("comparison", "environmental_near_neighbor", "Environmental Science & Technology", "S13479253", "0013-936X", "ACS; source-specific handling likely needed"),
    JournalSpec("comparison", "environmental_near_neighbor", "Environment International", "S143381477", "0160-4120", "Elsevier; structured landing page or DOI handling likely needed"),
    JournalSpec("comparison", "environmental_near_neighbor", "Environmental Research", "S173943867", "0013-9351", "Elsevier; structured landing page or DOI handling likely needed"),
    JournalSpec("comparison", "environmental_near_neighbor", "Environmental Pollution", "S201530359", "0269-7491", "Elsevier; structured landing page or DOI handling likely needed"),
    JournalSpec("comparison", "environmental_near_neighbor", "Journal of Environmental Management", "S44455300", "0301-4797", "Elsevier; structured landing page or DOI handling likely needed"),
    JournalSpec("comparison", "general_academic", "Nature Communications", "S64187185", "2041-1723", "Nature; HTML/PDF friendly"),
    JournalSpec("comparison", "general_academic", "Science Advances", "S2737427234", "2375-2548", "AAAS; HTML/PDF likely available"),
    JournalSpec("comparison", "general_academic", "Proceedings of the National Academy of Sciences", "S125754415", "0027-8424", "PNAS; HTML/PDF handling needed"),
    JournalSpec("comparison", "general_academic", "eLife", "S1336409049", "2050-084X", "JATS/XML friendly"),
    JournalSpec("comparison", "general_academic", "Scientific Reports", "S196734849", "2045-2322", "Nature; HTML/PDF friendly"),
]


BACKUP_JOURNALS = [
    JournalSpec("water", "water", "Frontiers in Water", "S4210177373", "2624-9375", "Frontiers; HTML/PDF friendly backup water source"),
    JournalSpec("water", "water", "npj Clean Water", "S4210171286", "2059-7037", "Nature; HTML/PDF friendly backup water source"),
    JournalSpec("water", "water", "Environmental Science: Water Research & Technology", "S4210190644", "2053-1400", "RSC; PDF/HTML friendly backup water source"),
    JournalSpec("water", "water", "Water", "S134216166", "2073-4441", "MDPI; HTML likely parseable backup water source"),
    JournalSpec("water", "water", "PLOS Water", "S4220651631", "2767-3219", "PLOS; HTML/PDF friendly backup water source"),
    JournalSpec("water", "water", "HydroResearch", "S4210235403", "2589-7578", "Elsevier; backup water source"),
    JournalSpec("environmental_backup", "environmental_near_neighbor", "Frontiers in Environmental Science", "S2596204836", "2296-665X", "Frontiers; HTML/PDF friendly backup environmental source"),
    JournalSpec("environmental_backup", "environmental_near_neighbor", "Atmospheric Chemistry and Physics", "S162708223", "1680-7316", "Copernicus; HTML/PDF friendly backup environmental source"),
    JournalSpec("environmental_backup", "environmental_near_neighbor", "Biogeosciences", "S13442111", "1726-4170", "Copernicus; HTML/PDF friendly backup environmental source"),
    JournalSpec("environmental_backup", "environmental_near_neighbor", "Environmental Sciences Europe", "S100566859", "2190-4715", "SpringerOpen; HTML/PDF friendly backup environmental source"),
    JournalSpec("environmental_backup", "environmental_near_neighbor", "Earth System Science Data", "S106909380", "1866-3508", "Copernicus; HTML/PDF friendly backup environmental source"),
    JournalSpec("general_backup", "general_academic", "PLOS ONE", "S202381698", "1932-6203", "PLOS; HTML/PDF friendly backup general source"),
    JournalSpec("general_backup", "general_academic", "Royal Society Open Science", "S2737558550", "2054-5703", "Royal Society; HTML/PDF friendly backup general source"),
    JournalSpec("general_backup", "general_academic", "PeerJ", "S1983995261", "2167-8359", "PeerJ; HTML/PDF friendly backup general source"),
    JournalSpec("general_backup", "general_academic", "RSC Advances", "S2481244646", "2046-2069", "RSC; HTML/PDF friendly backup general source"),
    JournalSpec("general_backup", "general_academic", "Heliyon", "S2898612692", "2405-8440", "Elsevier Cell Press; backup general source"),
]


GENERAL_EXCLUSION_TERMS = {
    "water",
    "watershed",
    "hydrology",
    "hydrological",
    "groundwater",
    "wastewater",
    "drinking water",
    "river",
    "lake",
    "runoff",
    "catchment",
    "effluent",
    "aquifer",
    "environment",
    "environmental",
    "ecology",
    "ecological",
    "pollution",
    "pollutant",
    "contaminant",
    "contamination",
}


SELECT_FIELDS = ",".join(
    [
        "id",
        "doi",
        "title",
        "publication_year",
        "publication_date",
        "type",
        "open_access",
        "primary_location",
        "locations",
        "authorships",
        "concepts",
        "abstract_inverted_index",
    ]
)

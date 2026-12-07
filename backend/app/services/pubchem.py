import requests

BASE = "https://pubchem.ncbi.nlm.nih.gov/rest/pug"
TIMEOUT = 20


class DrugNotFound(Exception):
    pass


def get_drug_identity(name: str) -> dict:
    """Fetch chemical identity for a drug name from live PubChem data."""
    name = name.strip()
    props = (
        "IUPACName,MolecularFormula,MolecularWeight,"
        "CanonicalSMILES,InChIKey,XLogP"
    )
    url = f"{BASE}/compound/name/{requests.utils.quote(name)}/property/{props}/JSON"
    r = requests.get(url, timeout=TIMEOUT)
    if r.status_code == 404:
        raise DrugNotFound(f"No PubChem compound found for '{name}'")
    r.raise_for_status()
    p = r.json()["PropertyTable"]["Properties"][0]
    cid = p["CID"]

    syn_url = f"{BASE}/compound/cid/{cid}/synonyms/JSON"
    s = requests.get(syn_url, timeout=TIMEOUT)
    synonyms = []
    if s.ok:
        synonyms = s.json()["InformationList"]["Information"][0].get("Synonym", [])[:15]

    return {
        "query": name,
        "pubchem_cid": cid,
        "iupac_name": p.get("IUPACName"),
        "molecular_formula": p.get("MolecularFormula"),
        "molecular_weight": p.get("MolecularWeight"),
        "smiles": p.get("CanonicalSMILES") or p.get("ConnectivitySMILES"),
        "inchikey": p.get("InChIKey"),
        "xlogp": p.get("XLogP"),
        "synonyms": synonyms,
        "source": {
            "name": "PubChem",
            "url": f"https://pubchem.ncbi.nlm.nih.gov/compound/{cid}",
            "evidence_type": "curated database record",
        },
    }
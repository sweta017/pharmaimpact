import pytest
from app.services.pubchem import get_drug_identity, DrugNotFound


def test_diclofenac():
    d = get_drug_identity("diclofenac")
    assert d["molecular_formula"] == "C14H11Cl2NO2"
    assert d["pubchem_cid"] == 3033


def test_unknown_drug():
    with pytest.raises(DrugNotFound):
        get_drug_identity("xyzabcnotadrug")
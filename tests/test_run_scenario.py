from src.run_scenario import config_hash, run_model_stub

def test_config_hash_deterministic():
    cfg = {"a": 1, "b": 2}
    assert config_hash(cfg) == config_hash({"b": 2, "a": 1})

def test_run_model_stub_cover_crop_higher():
    baseline = run_model_stub("F1", {"tillage": "conventional", "cover_crop": False})
    practice = run_model_stub("F1", {"tillage": "no-till", "cover_crop": True})
    assert practice["estimated_soc_change_kg_ha_yr"] > baseline["estimated_soc_change_kg_ha_yr"]

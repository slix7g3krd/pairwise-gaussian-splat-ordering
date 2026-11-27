import pytest
import graphics.splat_sort as mod

CASES = [
    ("sort_version_sync", (1,)),
    ("depth_layer_stable_sort", (1,)),
    ("tile_bounds_coverage", (1,)),
    ("upload_sort_barrier", (1,)),
    ("stereo_sort_share", (1,)),
    ("async_queue_reclaim", (1,)),
    ("load_splat", (1,)),
    ("project_splat", (1,)),
    ("composite_splat", (1,)),
    ("present_splat", (1,)),
    ("validate_splat", (1,)),
    ("metrics_splat", (1,)),
    ("audit_splat", (1,)),
    ("fallback_splat", (1,)),
    ("determinism_splat", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None

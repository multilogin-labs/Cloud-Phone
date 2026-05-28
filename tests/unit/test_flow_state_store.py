from flows.state.store import FlowStateStore


def test_flow_state_store_roundtrip(tmp_path):
    store = FlowStateStore("flowX", "accY", output_dir=str(tmp_path))
    store.write(step="step_1", status="running", data={"k": "v"})
    row = store.read()
    assert row is not None
    assert row["step"] == "step_1"
    assert row["status"] == "running"
    assert row["data"]["k"] == "v"

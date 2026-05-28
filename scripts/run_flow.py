import argparse
import json
import uuid

from core.orchestrator import Orchestrator
from flows.base.flow import FlowContext
from flows.registry import FlowRegistry


def main() -> None:
    parser = argparse.ArgumentParser(description="Run a registered automation flow.")
    parser.add_argument("--flow", required=True, help="Flow key, e.g. tiktok.create_account")
    parser.add_argument("--account-id", required=True)
    parser.add_argument("--payload-json", default="{}")
    parser.add_argument("--adaptive", action="store_true", help="Enable preflight validation + adaptive throttle")
    args = parser.parse_args()

    orchestrator = Orchestrator("config/default.yml")
    session_id = f"{args.account_id}_{uuid.uuid4().hex[:8]}"
    device = orchestrator.create_adaptive_device(session_id) if args.adaptive else orchestrator.create_device(session_id)
    try:
        flow = FlowRegistry.create(args.flow, device=device)
        context = FlowContext(account_id=args.account_id, payload=json.loads(args.payload_json))
        result = flow.run(context)
        print(json.dumps(result, ensure_ascii=True))
    finally:
        device.close()


if __name__ == "__main__":
    main()

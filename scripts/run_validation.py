from validator.runner import ValidationRunner


def main() -> None:
    runner = ValidationRunner()
    _, report = runner.run_session("manual_session")
    print(f"Report generated: {report}")


if __name__ == "__main__":
    main()

from workflow import dynamic_workflow, hatchet


def main() -> None:
    print(f"Starting worker for workflow: {dynamic_workflow.config.name}")

    worker = hatchet.worker(
        "labeled-worker",
        slots=10,
        labels={"team": "my-team"},
        workflows=[dynamic_workflow],
    )
    worker.start()


if __name__ == "__main__":
    main()

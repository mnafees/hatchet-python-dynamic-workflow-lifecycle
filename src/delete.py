from workflow import dynamic_workflow


def main() -> None:
    workflow_id = dynamic_workflow.id
    print(f"Deleting workflow {dynamic_workflow.config.name} (id={workflow_id})")

    dynamic_workflow.delete()

    print("Workflow deleted.")


if __name__ == "__main__":
    main()

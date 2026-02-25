from workflow import MyInput, dynamic_workflow


def main() -> None:
    print(f"Workflow name: {dynamic_workflow.config.name}")
    print(f"Workflow ID:   {dynamic_workflow.id}")

    result = dynamic_workflow.run(input=MyInput(data="hello"))
    print(f"Result: {result}")


if __name__ == "__main__":
    main()

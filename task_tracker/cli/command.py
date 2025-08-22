def add_task(args):
    print(f"成功添加任务: {args.desc}")


def update_task(task_id: int, task_desc: str):
    print(f"成功更新任务: {task_id} {task_desc}")

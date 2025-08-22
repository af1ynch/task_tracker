import argparse

from task_tracker.cli.command import add_task, update_task


# 创建顶级解析器
parser = argparse.ArgumentParser(
    description="Task Tracker",
    epilog='使用 "<command> -h" 查看特定命令的帮助',
)

# 添加全局参数
parser.add_argument("--verbose", "-v", action="store_true", help="启用详细输出")

# 创建子命令解析器
subparsers = parser.add_subparsers(title="commands")

# 创建新任务
parser_init = subparsers.add_parser("add", help="添加新任务")
parser_init.add_argument("desc", help="任务描述")

parser_init.set_defaults(func=add_task)

# 更新任务名和任务状态
parser_build = subparsers.add_parser("update", help="更新任务")
parser_build.add_argument("task_id", type=int, help="任务ID")
# 可选参数
parser_build.add_argument("-d", "--desc", help="任务描述")
parser_build.add_argument("-s", "--status", help="任务状态")
parser_build.set_defaults(func=update_task)

# 1. Project Desc  // 项目描述

Task tracker is a project used to track and manage your tasks. In this task, you will build a simple command line interface (CLI) to track what you need to do, what you have done, and what you are currently working on. This project will help you practice your programming skills, including working with the filesystem, handling user inputs, and building a simple CLI application.

任务追踪器是一个用于跟踪和管理我们的任务的项目。该项目中，我们将开发一个简单的命令行界面，用于记录我们需要做的任务，已完成的任务和正在做的任务。这个项目可以帮助我们提升编程技能，包括文件系统操作、处理用户输入和开发简单的命令行应用

# 2. Requirements  // 项目需求

## 2.1. Features  // 功能说明

The application should run from the command line, accept user actions and inputs as arguments, and store the tasks in a JSON file. The user should be able to:

应用程序应从命令行启动，接受用户操作和输入作为参数，并将任务保存在 JSON 文件中。用户应能：

* Add, Update, and Delete tasks  // 添加、更新和删除任务
* Mark a task as in progress or done  // 将任务标记为进行中或完成
* List all tasks  // 列出所有任务
* List all tasks that are done  // 列出所有已完成任务
* List all tasks that are not done  // 列出所有未完成的任务
* List all tasks that are in progress  // 列出所有正在进行中的任务

![](https://bytedance.larkoffice.com/space/api/box/stream/download/asynccode/?code=MWU2NTM3ZmM5MGYzMTc1NTc3MWQ0NGJmNTJhOWQ1YjhfVmtGc1RCa0xSaUlicUM0MGJ6c1FOVzVHQjdnYUtzUWFfVG9rZW46UVVWdmJ2QlZQb0dVVGl4ZldscWxQbTk2Z0ZkXzE3NTU2OTYxMzY6MTc1NTY5OTczNl9WNA)

## 2.2. Constraints  // 约束

* You can use any programming language to build this project.  // 你可以用任何编程语言来构建这个项目。
* Use positional arguments in command line to accept user inputs.  // 使用命令行位置参数接收用户输入。
* Use a JSON file to store the tasks in the current directory.  // 使用 JSON 文件将任务保存在当前目录中。
* The JSON file should be created if it does not exist.  // 如果 JSON 文件不存在，则应创建它。
* Use the native file system module of your programming language to interact with the JSON file.  // 使用您编程语言自带的文件系统模块来操作 JSON 文件。
* Do not use any external libraries or frameworks to build this project.  // 请不要使用任何外部库或框架来构建这个项目。
* Ensure to handle errors and edge cases gracefully.  // 确保优雅地处理错误和边缘情况。

## 2.3. Fields  // 字段说明

Each task should have the following properties:  // 每个任务都应包含以下属性：

* `id`: A unique identifier for the task  // **`id`** : 任务的一个唯一标识
* `description`: A short description of the task  // 任务简短描述
* `status`: The status of the task (`todo`, `in-progress`, `done`)  // 任务的当前状态（ **`todo`** ， **`in-progress`** ， **`done`** ）
* `createdAt`: The date and time when the task was created  // 任务创建的具体日期和时间
* `updatedAt`: The date and time when the task was last updated  // 任务最后更新的日期和时间

Make sure to add these properties to the JSON file when adding a new task and update them when updating a task.  // 添加新任务时，请确保向 JSON 文件中添加这些属性，更新任务时也请更新它们。

import json

from task_tracker.core.path_conf import TASK_DATA_PATH

class TaskCRUD:

    def create_task(self, task: Task):
        with open(TASK_DATA_PATH, "w") as f:
            json.dump(task.model_dump(), f, indent=4)

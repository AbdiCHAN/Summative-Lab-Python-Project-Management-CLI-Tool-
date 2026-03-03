from models.task import Task

def test_task_complete():
    task = Task("Build feature", "Alex")
    task.complete()
    assert task.status == "Completed"
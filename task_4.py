new_tasks = ['task_001', 'task_011', 'task_007', 'task_015', 'task_005']
completed_tasks = ['task_002', 'task_012', 'task_006']
completed_tasks.append(new_tasks.pop(4)) #удаляем из списка new_tasks, добавляя в completed_tasks
new_tasks.remove('task_007') #удаляем нужное значение
print(new_tasks[-1]) #выводим последнее значение с конца списка
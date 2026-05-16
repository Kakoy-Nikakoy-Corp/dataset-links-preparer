from pathlib import Path

TAGS = ['svyat', 'kolya', 'max', 'gleb', 'lera', 'diana', 'timur']
URL = 'https://dataset.irbis.wild1.net'
DATASET_DIR = Path('./dataset')
TAGS_DIR = Path('./tags')

TAGS_DIR.mkdir(parents=True, exist_ok=True)

if not DATASET_DIR.exists():
    raise ValueError(f'Directory `{DATASET_DIR}` does not exist.')

tasks = []
for img_path in DATASET_DIR.rglob('*'):
    if img_path.is_file():
        task = str(img_path).replace(DATASET_DIR.name, URL)
        task = task.replace('\\', '/')
        task = task.replace(' ', '%20')
        tasks.append(task)

total_tags = len(TAGS)
tasks_per_tag = len(tasks) // total_tags + 1

for i in range(total_tags):
    tag_path = TAGS_DIR / f"{TAGS[i]}.txt"

    with open(tag_path, 'w', encoding='utf-8') as f:
        part = tasks[tasks_per_tag * i: tasks_per_tag * (i + 1)]
        part_str = '\n'.join(part) + '\n'
        f.write(part_str)

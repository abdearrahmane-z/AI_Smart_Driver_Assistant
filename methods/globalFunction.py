import os
from csv import writer

filesPath = {
    "yawnFile": "logs/yawnDetected.csv",
    "sleepFile": "logs/sleepDetected.csv"
}

headers = {
    "yawnFile": ["number of yawn detected", "is fatigue", "monitoring time"],
    "sleepFile": ["number of sleep detected", "is fatigue", "monitoring time"]
}

def saveData(file_key, data: list):
    file_path = filesPath[file_key]

    # Ensure directory exists
    os.makedirs(os.path.dirname(file_path), exist_ok=True)

    file_exists = os.path.isfile(file_path)

    with open(file_path, 'a', newline='') as f_object:
        writer_object = writer(f_object)

        # If file doesn't exist, write header first
        if not file_exists:
            writer_object.writerow(headers[file_key])

        # Write actual data
        writer_object.writerow(data)



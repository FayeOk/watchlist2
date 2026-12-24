from models import Contact
import json
from pathlib import Path

DEFAULT_PATH = Path(__file__).resolve().parent / "storage.json"


def save_contacts(contacts, file_path = DEFAULT_PATH):
    
    contacts_data = [c.to_dict() for c in contacts.values()] #如果你直接 for c in self.contacts，取出来的是键（name，字符串），不是Contact对象；要取对象得用self.contacts.values()

    #试探针
    def find_bad_values(obj, path="root"):
        if isinstance(obj, dict):
            for k, v in obj.items():
                find_bad_values(v, f"{path}[{k!r}]")
        elif isinstance(obj, list):
            for i, v in enumerate(obj):
                find_bad_values(v, f"{path}[{i}]")
        elif not isinstance(obj, (str, int, float, bool, type(None))):
            print("发现可疑对象:", path, type(obj), repr(obj))


    find_bad_values(contacts_data)
    with open(file_path, 'w', encoding = "utf-8") as f:
        json.dump(contacts_data, f, ensure_ascii = False, indent = 2)


def load_contacts(file_path = DEFAULT_PATH):
    try:
        with open(file_path, 'r', encoding = "utf-8") as f:
            raw_contacts = json.load(f)
            
            contacts = [Contact.from_dict(c) for c in raw_contacts]
            return contacts
    
    except FileNotFoundError:
        return []
    
    except json.JSONDecodeError:
        print("Data file is corrupted; initialized an empty address book.")
        return []
from models import Contact, ContactNotFoundError, ContactExistsError
from storage import save_contacts, load_contacts

class manage_contacts:
    def __init__(self):
        loaded=load_contacts()
        #从loaded每次取出一个contact对象，临时叫它c，拿这个对象的姓名当键。
        self.contacts={c.name: c for c in loaded}


    
    def _save(self): #接受的是self.contacts列表
        save_contacts(self.contacts) 


    def add(self, name, phone, email = None, notes = None):
        if name in self.contacts:
            raise ContactExistsError(f"Contact '{name}' already exists.")
        
        new_contact = Contact(name, phone, email, notes) #调用方传参时，不用写None
        self.contacts[name] = new_contact
        self._save()
        return self.contacts[name]


    def delete(self, name):
        if name not in self.contacts:
            raise ContactNotFoundError(f"Contact '{name}' doesn't exist.")

        del self.contacts[name]
        self._save()
        return name


    def update(self, name, **kwargs):
        if name not in self.contacts:
            raise ContactNotFoundError(f"Contact '{name}' doesn't exist.")

        contact=self.contacts[name]

        if "phone" in kwargs and kwargs["phone"] is not None:
            contact.phone = kwargs["phone"]
        if "email" in kwargs and kwargs["email"] is not None:
            contact.email = kwargs["email"]
        if "notes" in kwargs and kwargs["notes"] is not None:
            contact.notes = kwargs["notes"]

        self._save()
        return self.contacts[name]


    def search(self, name):
        if name not in self.contacts:
            raise ContactNotFoundError(f"Contact '{name}' doesn't exist.")

        return self.contacts[name]


    def list_all(self):
        return list(self.contacts.values())


    def search_by_keyword(self, keyword):
        key = keyword.lower()
        return [
            contact
            for contact in self.contacts.values()
            if(
                key in (contact.name or "").lower()
                or key in (contact.phone or "").lower()
                or key in (contact.email or "").lower()
                or key in (contact.notes or "").lower()
            )
        ]

from dataclasses import asdict, dataclass



class ContactNotFoundError(Exception):
    """Contact Not Found Error"""
    pass

class ContactExistsError(Exception):
    """Contact Exists Error"""
    pass


# class Contact:
#     def __init__(self, name, phone, email=None, notes=None):
#         self.name=name
#         self.phone=phone
#         self.email=email
#         self.notes=notes

#     def __str__(self):
#         return '%s | %s | %s | %s' % (self.name, self.phone, self.email, self.notes)

#     def to_dict(self):
#         return{
#             "name":self.name,
#             "phone":self.phone,
#             "email":self.email,
#             "notes":self.notes,
#         }

#     @classmethod
#     def from_dict(cls, data:dict):
#         return cls(
#             name=data["name"],
#             phone=data["phone"],
#             email=data.get["email"],
#             notes=data.get["notes"]
#         )



#dataClass用法

@dataclass
class Contact:
    name: str
    phone: str
    email: str 
    notes: str 

    def __str__(self) -> str:
        return f"{self.name} | {self.phone} | {self.email or '-'} | {self.notes or '-'}"

    def to_dict(self): #会把自己当前对象的字段都打包成字典，除了self不需要加额外参数
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            name=data["name"],
            phone=data["phone"],
            email=data.get("email"),
            notes=data.get("notes"),
        )
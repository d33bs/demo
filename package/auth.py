class User:
    def __init__(self, user_id, role, active):
        self.id = user_id
        self.role = role
        self.active = active


class Resource:
    def __init__(self, owner_id, shared_with):
        self.owner_id = owner_id
        self.shared_with = shared_with


def can_edit(user, resource):
    if user.role == "admin" or user.id == resource.owner_id and user.active:
        return True
    return user.id in resource.shared_with

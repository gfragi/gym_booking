# models.py

class Member: # Represents a gym member
    def __init__(self, member_id: int, name: str, email: str):
        self.member_id = member_id
        self.name = name
        self.email = email

    def __str__(self) -> str: # String representation of the member
        return f"{self.member_id}: {self.name} ({self.email})"


class ClassSession: # Represents a gym class session
    def __init__(self, session_id: int, title: str, date: str, time: str,
                 capacity: int, current_participants: int = 0):
        self.session_id = session_id
        self.title = title
        self.date = date
        self.time = time
        self.capacity = capacity
        self.current_participants = current_participants

    def has_free_spot(self) -> bool:
        # TODO: επιστρέψτε True αν υπάρχει διαθέσιμη θέση
        return self.current_participants < self.capacity

    def add_participant(self) -> None:
        # TODO: αυξήστε τον αριθμό συμμετεχόντων κατά 1
        self.current_participants += 1

    def __str__(self) -> str: # String representation of the class session
        return (f"{self.session_id}: {self.title} "
                f"({self.date} {self.time}) "
                f"[{self.current_participants}/{self.capacity}]")

class Booking:
    def __init__(self, booking_id: int, member: Member, session: ClassSession):
        self.booking_id = booking_id
        self.member = member
        self.session = session

    def __str__(self) -> str:
        return (f"Booking {self.booking_id} - {self.member.name} "
                f"-> {self.session.title} ({self.session.date} {self.session.time})")

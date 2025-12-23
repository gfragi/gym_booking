# gym_system.py

from models import Member, ClassSession, Booking


class GymSystem:
    def __init__(self):
        self.members: list[Member] = [] # List to store members
        self.sessions: list[ClassSession] = [] # List to store class sessions
        self.bookings: list[Booking] = [] # List to store bookings

        self._next_member_id = 1 # Internal counter for member IDs
        self._next_session_id = 1 # Internal counter for session IDs
        self._next_booking_id = 1 # Internal counter for booking IDs

        self._seed_demo_data() 

    def _seed_demo_data(self) -> None:
        """Δημιουργεί 2-3 έτοιμα μαθήματα για τις δοκιμές."""
        self.add_session("Yoga", "2025-03-10", "18:00", capacity=3)
        self.add_session("Pilates", "2025-03-11", "19:00", capacity=2)
        self.add_session("HIIT", "2025-03-12", "20:00", capacity=1)

    # ------- sessions ---------

    def add_session(self, title: str, date: str, time: str, capacity: int) -> ClassSession:
        session = ClassSession(self._next_session_id, title, date, time, capacity)
        self.sessions.append(session) # Add session to the list
        self._next_session_id += 1 # Increment session ID for next session
        return session

    def list_sessions(self) -> list[ClassSession]:
        return self.sessions # Return the list of sessions

    def find_session_by_id(self, session_id: int) -> ClassSession | None:
        for s in self.sessions:
            if s.session_id == session_id: # Match found
                return s # Return the session
        return None # No match found

    # ------- members ---------

    def find_or_create_member(self, name: str, email: str) -> Member:
        for m in self.members:
            if m.email == email:
                return m
        member = Member(self._next_member_id, name, email)
        self.members.append(member)
        self._next_member_id += 1
        return member

    # ------- bookings ---------

    def book_session(self, member: Member, session_id: int) -> Booking | None:
        session = self.find_session_by_id(session_id)
        if session is None: # TODO: ελέγξτε αν το session υπάρχει
            print("Δεν βρέθηκε μάθημα με αυτό το id.") 
            return None 

        # TODO: ελέγξτε αν υπάρχει διαθέσιμη θέση (has_free_spot)
        if not session.has_free_spot(): # Check for available spots
            print("Το μάθημα είναι πλήρες.") # Print message if full
            return None

        # TODO: αυξήστε συμμετέχοντες και δημιουργήστε Booking αντικείμενο
        session.add_participant() # Increment participants
        booking = Booking(self._next_booking_id, member, session) # Create booking
        self.bookings.append(booking) # Add booking to the list
        self._next_booking_id += 1 # Increment booking ID
        return booking

    def bookings_for_member(self, member: Member) -> list[Booking]:
        # TODO: επιστρέψτε λίστα bookings για αυτό το μέλος
        return [b for b in self.bookings if b.member == member]

# WhatsApp Leads Control System

class Lead:
    def __init__(self, name, phone_number, license_plate):
        self.name = name
        self.phone_number = phone_number
        self.license_plate = license_plate

class LeadControlSystem:
    def __init__(self):
        self.leads = []

    def add_lead(self, name, phone_number, license_plate):
        new_lead = Lead(name, phone_number, license_plate)
        self.leads.append(new_lead)
        print(f"Lead added: {new_lead.__dict__}")

    def display_leads(self):
        for lead in self.leads:
            print(lead.__dict__)

if __name__ == '__main__':
    system = LeadControlSystem()
    # Example usage
    system.add_lead('John Doe', '1234567890', 'XYZ-1234')
    system.add_lead('Jane Smith', '0987654321', 'ABC-5678')
    print("Current Leads:")
    system.display_leads()
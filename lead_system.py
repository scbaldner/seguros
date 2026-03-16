class Lead:
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone

class LeadControlSystem:
    def __init__(self):
        self.leads = []

    def add_lead(self, lead):
        self.leads.append(lead)

    def get_all_leads(self):
        return self.leads

class Property:
    def __init__(self, id, address, price, area):
        self.id = id
        self.address = address
        self.price = price
        self.area = area

class Agent:
    def __init__(self, id, name, phone):
        self.id = id
        self.name = name
        self.phone = phone
        self.properties = []

    def add_property(self, property):
        self.properties.append(property)

class Buyer:
    def __init__(self, id, name, budget):
        self.id = id
        self.name = name
        self.budget = budget
        self.properties = []

    def add_property(self, property):
        if property.price <= self.budget:
            self.properties.append(property)
        else:
            print("Bu mulk sotib olish uchun yetarli mablag'ingiz yo'q")

class RealEstateSystem:
    def __init__(self):
        self.agents = []
        self.buyers = []
        self.properties = []

    def add_agent(self, agent):
        self.agents.append(agent)

    def add_buyer(self, buyer):
        self.buyers.append(buyer)

    def add_property(self, property):
        self.properties.append(property)

    def find_properties_by_agent(self, agent_id):
        for agent in self.agents:
            if agent.id == agent_id:
                return agent.properties
        return []

    def find_properties_by_buyer(self, buyer_id):
        for buyer in self.buyers:
            if buyer.id == buyer_id:
                return buyer.properties
        return []

agent1 = Agent(1, "John Doe", "1234567890")
agent2 = Agent(2, "Jane Doe", "9876543210")

buyer1 = Buyer(1, "Bob Smith", 1000000)
buyer2 = Buyer(2, "Alice Johnson", 500000)

property1 = Property(1, "123 Main St", 500000, 2000)
property2 = Property(2, "456 Elm St", 750000, 3000)
property3 = Property(3, "789 Oak St", 250000, 1000)

agent1.add_property(property1)
agent1.add_property(property2)
agent2.add_property(property3)

buyer1.add_property(property1)
buyer1.add_property(property2)
buyer2.add_property(property3)

system = RealEstateSystem()
system.add_agent(agent1)
system.add_agent(agent2)
system.add_buyer(buyer1)
system.add_buyer(buyer2)
system.add_property(property1)
system.add_property(property2)
system.add_property(property3)

print(system.find_properties_by_agent(1))
print(system.find_properties_by_buyer(1))
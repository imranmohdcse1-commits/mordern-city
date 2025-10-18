import json
import time

DATA_FILE = "city_status.json"

def init_data():
    """Initializes the data structure for the city."""
    data = {
        "timestamp": time.time(),
        "TrafficController": {"density": 0, "local_action": "N/A", "status": "Offline"},
        "EnergyGrid": {"balance": 0, "local_action": "N/A", "status": "Offline"},
        "WaterReservoir": {"level": 0, "local_action": "N/A", "status": "Offline"},
        "Bin_A101": {"fill_level": 0, "local_action": "N/A", "status": "Offline"},
        "CityManager": {"synergy_alert": "None", "directive": "None", "city_status": {}}
    }
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=4)

def update_agent_status(agent_name, data):
    """Updates a specific agent's status in the central file."""
    try:
        with open(DATA_FILE, 'r') as f:
            city_data = json.load(f)
    except FileNotFoundError:
        init_data()
        with open(DATA_FILE, 'r') as f:
            city_data = json.load(f)
            
    city_data["timestamp"] = time.time()
    city_data[agent_name].update(data)
    
    with open(DATA_FILE, 'w') as f:
        json.dump(city_data, f, indent=4)

def get_city_data():
    """Reads the current data for the Streamlit dashboard."""
    try:
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        init_data()
        return get_city_data()
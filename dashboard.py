import streamlit as st
import pandas as pd
import time
from data_storage import get_city_data # Assumes data_storage.py is in the same directory

# --- Streamlit Configuration ---
st.set_page_config(
    page_title="Smart City MAS Optimization Dashboard",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("🌆 Hyderabad Smart City – Multi-Agent System Dashboard")
st.subheader("Real-time simulation for Traffic, Energy, Water, and Waste Management")


# Initialize placeholder for dynamic updates
if 'placeholder' not in st.session_state:
    st.session_state.placeholder = st.empty()

# --- Functions to Render UI Components ---

def get_color_status(status_text):
    """Helper to map status to a color for visual emphasis."""
    if 'SHED_LOAD' in status_text or 'RESTRICT_FLOW' in status_text or 'High Density' in status_text or 'Grid Stress' in status_text:
        return '🔴 High Alert'
    if 'REQUEST_PICKUP' in status_text:
        return '🟠 Urgent'
    return '🟢 Normal'

def create_key_metrics_card(title, value, unit, color_status):
    """Renders a single metric card."""
    with st.container():
        st.markdown(f"### {title}")
        st.metric(label=f"Current Value ({unit})", value=value)
        st.markdown(f"**Status:** **{color_status}**")
        st.markdown("---")


def render_agent_status(data):
    """Renders the status of all individual agents."""
    
    st.header("1. Individual Agent Status & Local Decisions")
    
    col1, col2, col3, col4 = st.columns(4)
    agents = {
        "TrafficController": (col1, "Traffic Density", "%"),
        "EnergyGrid": (col2, "Energy Balance", "kWh"),
        "WaterReservoir": (col3, "Reservoir Level", "%"),
        "Bin_A101": (col4, "Fill Level", "%")
    }
    
    for agent_name, (col, metric_label, unit) in agents.items():
        agent_data = data.get(agent_name, {})
        
        # Determine the value to display based on agent type
        if 'density' in agent_data:
            value = f"{agent_data.get('density', 0)}"
            status_val = f"{agent_data.get('density', 0)}%"
        elif 'balance' in agent_data:
            value = f"{agent_data.get('balance', 0)}"
            status_val = f"{agent_data.get('balance', 0)}kWh"
        elif 'level' in agent_data:
            value = f"{agent_data.get('level', 0):.1f}"
            status_val = f"{agent_data.get('level', 0):.1f}%"
        elif 'fill_level' in agent_data:
            value = f"{agent_data.get('fill_level', 0)}"
            status_val = f"{agent_data.get('fill_level', 0)}%"
        else:
            continue
            
        local_action = agent_data.get('local_action', 'N/A')
        color = get_color_status(local_action)
        
        with col:
            st.markdown(f"#### {agent_name}")
            st.metric(metric_label, value)
            st.text(f"Local Action: {local_action}")
            st.markdown(f"Status: **{color}**")
            st.progress(float(status_val.strip('%kWh')) / 100) # Simple progress bar visual
            

def render_manager_status(data):
    """Renders the coordination and optimization status."""
    
    manager_data = data.get("CityManager", {})
    synergy_alert = manager_data.get('synergy_alert', 'None')
    directive = manager_data.get('directive', 'None')
    
    st.header("2. Central Coordination & Synergy Optimization")
    colA, colB = st.columns(2)
    
    with colA:
        st.subheader("Optimization Alert")
        if synergy_alert != "None":
            st.error(f"**🚨 {synergy_alert}**")
            st.markdown(f"**Directive Issued:** `{directive}`")
        else:
            st.success("System Stable. No Coordination Needed.")
            st.markdown(f"**Last Directive:** `{directive}`")
            
    with colB:
        st.subheader("Overall City Status")
        city_status = manager_data.get('city_status', {})
        # Convert the dictionary to a DataFrame for clean display
        status_df = pd.DataFrame(city_status.items(), columns=['System', 'Condition'])
        st.dataframe(status_df, use_container_width=True, hide_index=True)


# --- Main Dashboard Loop ---
def main_dashboard():
    with st.session_state.placeholder.container():
        # Display the last update time
        data = get_city_data()
        st.sidebar.markdown(f"**Last Data Update:** `{time.ctime(data['timestamp'])}`")
        
        render_agent_status(data)
        st.markdown("---")
        render_manager_status(data)

# Run the dashboard and update every second
if __name__ == '__main__':
    st.session_state.placeholder = st.empty()
    while True:
        main_dashboard()
        time.sleep(1) # Refresh the UI every second
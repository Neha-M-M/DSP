import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt

# --- Initialize Global Graph ---
G = nx.Graph()

# --- Streamlit Page Setup ---
st.set_page_config(page_title="Smart Contact Recommender", page_icon="🤝", layout="centered")
st.title("🤝 Smart Contact Recommender System")
st.write("A simple network-based friend recommender built with Streamlit + NetworkX")

# --- Helper Functions ---
def add_user(user):
    """Add a new user to the network."""
    if user and user not in G.nodes:
        G.add_node(user)
        st.success(f"✅ {user} added to the network.")
    elif user in G.nodes:
        st.warning(f"⚠️ User '{user}' already exists.")
    else:
        st.error("Please enter a valid user name.")

def add_connection(user1, user2):
    """Connect two existing users."""
    if user1 not in G.nodes or user2 not in G.nodes:
        st.error("❌ One or both users do not exist.")
        return
    if G.has_edge(user1, user2):
        st.warning(f"⚠️ Connection already exists between {user1} and {user2}.")
    else:
        G.add_edge(user1, user2)
        st.success(f"🔗 Connection added between {user1} and {user2}.")

def recommend_friends(user):
    """Recommend friends for a given user based on friends of friends."""
    if user not in G.nodes:
        st.error(f"❌ User '{user}' not found.")
        return []
    friends = set(G.neighbors(user))
    fof = set()
    for friend in friends:
        fof.update(G.neighbors(friend))
    recommendations = fof - friends - {user}
    return recommendations

def show_network_graph():
    """Visualize the graph."""
    fig, ax = plt.subplots(figsize=(6, 4))
    nx.draw(G, with_labels=True, node_color='skyblue', node_size=1200, font_size=10, font_weight='bold', ax=ax)
    st.pyplot(fig)

# --- Default Data (Optional) ---
if "initialized" not in st.session_state:
    users = ["amitha", "visha", "suba", "hema"]
    for u in users:
        G.add_node(u)
    connections = [("amitha", "visha"), ("visha", "suba"), ("suba", "hema")]
    G.add_edges_from(connections)
    st.session_state.initialized = True

# --- Tabs for Navigation ---
tab1, tab2, tab3, tab4 = st.tabs(["👤 Add User", "🔗 Add Connection", "🧠 Recommend Friends", "🌐 View Network"])

with tab1:
    st.subheader("Add a New User")
    new_user = st.text_input("Enter new user name:")
    if st.button("Add User"):
        add_user(new_user)

with tab2:
    st.subheader("Add a Connection")
    user1 = st.text_input("Enter first user:")
    user2 = st.text_input("Enter second user:")
    if st.button("Add Connection"):
        add_connection(user1, user2)

with tab3:
    st.subheader("Friend Recommendations")
    selected_user = st.selectbox("Choose a user:", list(G.nodes))
    if st.button("Get Recommendations"):
        recs = recommend_friends(selected_user)
        if recs:
            st.success(f"Friend recommendations for **{selected_user}**: {', '.join(recs)}")
        else:
            st.info(f"No friend recommendations for {selected_user} at this time.")

with tab4:
    st.subheader("Network Visualization")
    show_network_graph()

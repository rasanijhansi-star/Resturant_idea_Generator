import streamlit as st
import utils


st.set_page_config(
    page_title="Restaurant AI",
    page_icon="", 
    layout="centered" 
    )

st.title("Restaurant Idea Generator")

st.sidebar.title("Select Cuisine and category")

cuisine=st.sidebar.selectbox('Select your cuisine:', ['Italian', 'Chinese', 'Indian', 'American', 'Mexican', 'Arabian'])

category=st.sidebar.radio('Select your preference', ['Vegetarian', 'Non-vegetarian','Hot-Beverages', 'cold-Beverages', 'chats', 'Desserts'])

currency=st.sidebar.selectbox('Select the currency', ['Select Currency', 'dollars', 'yen', 'rupees'])

location = st.sidebar.selectbox('Select the location', ['Bangalore', 'Pune', 'Delhi', 'Mumbai', 'Hyderabad', 'Chennai', 'Kolkata', 'Goa']
)
if st.sidebar.button('Submit'):
    try:
        with st.spinner(f"Generating for {category} and {cuisine}..."):
            response = utils.generate_restaurant_name_menu(cuisine, category, currency)
            st.divider()
            st.markdown("Your's Restaurant: ")
            st.success(f"{response['Restaurant_name']}")
            st.markdown(f"""<h2>{category} Signature menu </h2>""", unsafe_allow_html=True)
            menu_items=response['menu_items'].split(',')
            for item in menu_items:
                st.write(f"{item.strip()} \n\n")
    except Exception as e:
        st.error("Something went wrong!!!")
        st.exception(e)
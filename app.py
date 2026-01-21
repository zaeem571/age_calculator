import streamlit as st
import gradio as gr
import datetime

# --- CONFIGURATION ---
# Set this to 'streamlit' or 'gradio' depending on how you want to run it
APP_TYPE = 'streamlit' 

def calculate_age(birth_year):
    """
    Calculates age based on current year.
    Returns a string message.
    """
    try:
        current_year = datetime.date.today().year
        birth_year = int(birth_year)
        
        if birth_year > current_year:
            return "Error: Birth year cannot be in the future."
        elif birth_year < 1900:
            return "Error: Please enter a valid birth year (1900 or later)."
            
        age = current_year - birth_year
        return f"You are approximately {age} years old."
    except ValueError:
        return "Error: Please enter a valid number."

# --- MAIN EXECUTION ---
if __name__ == "__main__" or APP_TYPE == 'streamlit':
    
    if APP_TYPE == 'streamlit':
        # Streamlit UI
        st.title("🎂 Age Calculator")
        
        b_year = st.number_input(
            "Enter your Birth Year", 
            min_value=1900, 
            max_value=datetime.date.today().year, 
            value=2000,
            step=1
        )
        
        if st.button("Calculate Age"):
            result = calculate_age(b_year)
            if "Error" in result:
                st.error(result)
            else:
                st.success(result)

    elif APP_TYPE == 'gradio':
        # Gradio UI
        interface = gr.Interface(
            fn=calculate_age,
            inputs=gr.Number(label="Birth Year", precision=0),
            outputs="text",
            title="🎂 Age Calculator",
            description="Enter your birth year to find out your age."
        )
        # Prevent auto-launch when running via 'streamlit run' to avoid port conflicts
        interface.launch()

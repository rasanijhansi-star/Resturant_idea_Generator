from locale import currency

from langchain_google_genai import GoogleGenerativeAI
from dotenv import load_dotenv
import os
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser


load_dotenv()

llm=GoogleGenerativeAI(model='gemini-2.5-flash-lite', temperature=0.6)
def generate_restaurant_name_menu(cuisine, category, currency):
    res_name=PromptTemplate.from_template("Suggest one fancy name for the {cuisine} restaurant that will serve {category} food" )
    menu_name=PromptTemplate.from_template(
        """
        List 5 {category} signature dishes for {restaurant_name} with prices in {currency}. 
        
        Return ONLY in this format:

        Dish Name - PRICE
        Dish Name - PRICE
        Dish Name - PRICE
        Dish Name - PRICE
        Dish Name - PRICE
        Do not include descriptions.
        Do not include headings.
        Do not include extra text.
        """
        )
    name_chain=res_name|llm|StrOutputParser()
    menu_chain=menu_name|llm|StrOutputParser()

    restaurant_name=name_chain.invoke({'cuisine':cuisine, 'category': category}, config=
    {"run_name": None, "callbacks": []}).strip()
    menu_items=menu_chain.invoke({'category': category, 'currency': currency,
        'restaurant_name': restaurant_name}, config={"run_name": None, "callbacks":[]}).strip()
    return {
        'Restaurant_name': restaurant_name,
        'menu_items': menu_items
    }
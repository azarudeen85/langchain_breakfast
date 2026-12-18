import streamlit as st
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

load_dotenv()

st.set_page_config(page_title="Recipe Generator", page_icon="🍳")
st.title("Recipe Generator")
st.caption("Powered by LangChain (LCEL) + OpenAI")


@st.cache_resource
def get_chain():
    prompt_template = ChatPromptTemplate.from_messages([
        ("system", "You are an expert chef. Create a recipe for the following ingredients: {ingredients}"),
        ("human", "I want to make something with {ingredients}"),
    ])
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.3)
    parser = StrOutputParser()
    return prompt_template | llm | parser


chain = get_chain()

with st.form("recipe_form"):
    ingredients = st.text_input(
        "Ingredients (comma-separated)",
        placeholder="Mutton, Basmati rice",
    )
    submitted = st.form_submit_button("Generate Recipe")

if submitted:
    cleaned = ingredients.strip() or "chicken, rice, broccoli"
    st.subheader(f"Recipe for: {cleaned}")
    st.write_stream(chain.stream({"ingredients": cleaned}))

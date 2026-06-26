"""
 Search bar component
"""
import streamlit as st
def search_bar(placeholder: str = "Search for news...") -> str:
   """
   Display search bar input
   
   Args:
       placeholder: Placeholder text in search box
       
   Returns:
       Search query string
   """
   search_query = st.text_input(
       label="Search",
       placeholder=placeholder,
       label_visibility="collapsed"
   )
   
   return search_query.strip()
def date_range_filter():
   """
   Display date range filter
   
   Returns:
       Tuple of (from_date, to_date)
   """
   col1, col2 = st.columns(2)
   
   with col1:
       from_date = st.date_input(
           "From Date",
           key="from_date"
       )
   
   with col2:
       to_date = st.date_input(
           "To Date",
           key="to_date"
       )
   
   return str(from_date), str(to_date)
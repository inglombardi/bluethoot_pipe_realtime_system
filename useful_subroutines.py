"""
@author: Nicola Lombardi - Software Engineer

 =================================================================
 |	Author	of	the	Project	-	Engineer	Nicola	Lombardi	|
 =================================================================
 |	MSc.	in	Telecommunications	and	Internet	of	Things	|
 |	Telecommunications Engineering    	|	SW HW	ENGINEER	|

 |Professional	Profile
 |		it.linkedin.com/in/nicola-lombardi-09046b205

Period of PIPE Stress Test -> 03-2025

This file contains:

-Logic constants
-Time constants
-Display support functions
-Operating systems support functions
-bit complements, boolean algebra and casting operation support functions
-Parsing support functions

-Statistics support functions
--Approximation
--Measures of central tendency
--Measures of dispersion
--Covariance and Correlation
--Specific functions for voltage-current test
--Test function to see functionality

-Networking support functions

"""
from constant import *
import pandas as pd
def print_dataframe(df: pd.DataFrame, msg: str):
    """
    :param df: a generic dataframe
    :param msg:  information about the context
    :return:  NONE
    """
    print(dataframe_plot)
    print(f"Event name: {msg}")


def display_status_msg(string):
  print("*****************************************************************************************")
  print(f"\t\t\t\t\t\t\t*****{string}*****")
  print("*****************************************************************************************")
#!/usr/bin/env python
# coding: utf-8

# In[2]:


import pandas as pd
import numpy as np


# In[4]:


def detect_column_types(df, threshold=20):
    """
    Automatically detects column types in a DataFrame.

    Parameters:
    -----------
    df : pandas.DataFrame
        Input dataframe
    threshold : int
        Number of unique values below which numeric columns are treated as categorical.

    Returns:
    --------
    dict
        Dictionary with lists of 'numerical', 'categorical', and 'text' columns
    """
    numerical_cols = []
    categorical_cols = []
    text_cols = []

    for col in df.columns:
        dtype = df[col].dtype
        
       
        if np.issubdtype(dtype, np.number):
            unique_values = df[col].nunique()
            if unique_values < threshold:
                categorical_cols.append(col)
            else:
                numerical_cols.append(col)
        
        
        elif dtype == 'object':
            avg_len = df[col].astype(str).map(len).mean()
            unique_ratio = df[col].nunique() / len(df)
            if avg_len > 30 or unique_ratio > 0.5:
                text_cols.append(col)
            else:
                categorical_cols.append(col)
    
    return {
        "numerical": numerical_cols,
        "categorical": categorical_cols,
        "text": text_cols
    }


# In[5]:


data = {
    'Age': [23, 45, 31, 22, 35],
    'Gender': ['Male', 'Female', 'Female', 'Male', 'Female'],
    'ZIP': [560001, 560002, 560001, 560003, 560002],
    'Review': ['Good food', 'Excellent service', 'Bad taste', 'Loved it', 'Nice ambience']
}

df = pd.DataFrame(data)
df


# In[6]:


detect_column_types(df)


# In[7]:


get_ipython().run_cell_magic('writefile', 'column_detector.py', '\nimport pandas as pd\nimport numpy as np\n\ndef detect_column_types(df, threshold=20):\n    """\n    Automatically detects column types in a DataFrame.\n    """\n    numerical_cols = []\n    categorical_cols = []\n    text_cols = []\n\n    for col in df.columns:\n        dtype = df[col].dtype\n        \n        if np.issubdtype(dtype, np.number):\n            unique_values = df[col].nunique()\n            if unique_values < threshold:\n                categorical_cols.append(col)\n            else:\n                numerical_cols.append(col)\n        elif dtype == \'object\':\n            avg_len = df[col].astype(str).map(len).mean()\n            unique_ratio = df[col].nunique() / len(df)\n            if avg_len > 30 or unique_ratio > 0.5:\n                text_cols.append(col)\n            else:\n                categorical_cols.append(col)\n    \n    return {\n        "numerical": numerical_cols,\n        "categorical": categorical_cols,\n        "text": text_cols\n    }\n')


# In[8]:


from column_detector import detect_column_types

detect_column_types(df)


# In[ ]:





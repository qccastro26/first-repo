#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd


# In[2]:


import pandas as pd

# Read the CSV file
data = pd.read_csv('latency.csv')

# Show the first five rows
data.head()


# In[3]:


import pandas as pd


# In[4]:


# Read the CSV file
data = pd.read_csv('latency.csv')


# In[5]:


import pandas as pd


# In[6]:


data = pd.read_csv('latency.csv')


# In[7]:


import pandas as pd


# In[8]:


data = pd.read_csv('latency.csv')


# In[ ]:





# In[9]:


import pandas as pd

# Read the CSV file
data = pd.read_csv('latency.csv')

# Show the first five rows
data.head()


# In[10]:


import pandas as pd

# Read the CSV file
data = pd.read_csv('latency.csv')


# In[11]:


import pandas as pd

# Read the CSV file
data = pd.read_csv('latency.csv')

# Show the all rows
data.head()


# In[12]:


# Print summary statistics
data.describe()


# In[ ]:





# In[13]:


data.describe(include='all')


# In[14]:


print(data.columns)


# In[15]:


import matplotlib.pyplot as plt

plt.figure(figsize=(8, 5))

plt.hist(data['response_time'].dropna(), bins=10)

plt.title('Histogram of Response Time')
plt.xlabel('Response Time')
plt.ylabel('Frequency')

plt.savefig('latency_histogram.png', dpi=300)

plt.show()


# In[16]:


print(data.columns)


# In[17]:


import matplotlib.pyplot as plt

plt.figure(figsize=(8, 5))

plt.hist(data['latency_ms'].dropna(), bins=10)

plt.title('Histogram of Response Time')
plt.xlabel('Latency (ms)')
plt.ylabel('Frequency')

plt.savefig('latency_histogram.png', dpi=300)

plt.show()


# In[ ]:





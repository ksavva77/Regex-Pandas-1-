"""
hello.py
====================================
This is an example file with correct docstring examples

| Author: Seth McNeill
| Date: 2025 September 07
"""
import requests
import re
import pandas as pd
import pdb

myURL = "https://forecast.weather.gov/obslocal.php?warnzone=IAZ031&local_place=Sioux%20City%20IA&zoneid=CDT&offset=18000"
if __name__ == '__main__':
    """Runs if file called as script as opposed to being imported as a library
    """
    response = requests.get(myURL)
    response.raise_for_status() # check for errors
    myhtml = response.text
    print(f'myhtml is {len(myhtml)} characters long')
    data = re.findall(r'<td>(\d+)</td>[\s\r\n]+<td>(\d+)</td>[\s\r\n]+<td>(\d+)</td>[\s\r\n]+', myhtml)
    print(f'Found {len(data)} data numbers')
    dataDict = {'Temps':[], 'Dew':[],'Hum':[]}
    for i in data:
        dataDict['Temps'].append(int(i[0]))
        dataDict['Dew'].append(int(i[1]))
        dataDict['Hum'].append(int(i[2]))
        print(f'{i[0]}, {i[1]}, {i[2]}')
    df = pd.DataFrame(dataDict)
    
    avg_val = df['Temps'].mean()
    min_val = df['Temps'].min()
    max_val = df['Temps'].max()


    print(f"Average Temperature: {avg_val:.2f}")
    print(f"Minimum Temperature: {min_val:.2f}")
    print(f"Maximum Temperature: {max_val:.2f}")

   
        
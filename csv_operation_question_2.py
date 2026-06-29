import pandas as pd
from itertools import cycle,islice
def csv_operation():
    #read the csv file to pandas
    df = pd.read_csv('RewardsData.csv')
    
    #1. remove the tags column from the data frame
    df=df.drop(columns='Tags')
    
    #2. replace  all formats of Winston-salem with Wiston-Salem in the city column
    df['City'] = df['City'].str.strip()
    df['City']=df['City'].replace('Winston-salem', 'Wiston-Salem')
    
    #3. Case correction to title case in city column
    df['City']=df['City'].str.title()
     
    
    #4 get the columns whose values are a single alphabet
    condition = (df['City'].str.len() == 1) & (df['City'].str.isalpha())
    
    #drop rows that meets thecondition above
    df = df.drop(df[condition].index)
    
    #replaces empty cells with the  values from the cities (list)
    cities = ["Minneapolis","Los Angelis","Merida","Winston-Salem","Thomasville","Goldsboro","Raleigh","Bethesda","Midlothian","Jacksonville"]
    missing_idx = df[df['City'].isna()].index
    df.loc[missing_idx, 'City'] = list(
    islice(cycle(cities), len(missing_idx)))
    
    
    

    #5. drop duplicate values returning unique values from city column
    df = df.drop_duplicates(subset='City')
    # sort the data frame in ascending order based on the city column
    df=df.sort_values('City', ascending=True).reset_index(drop=True)
    
    
    usa_states = {
    "AL": "Alabama",
    "AK": "Alaska",
    "AZ": "Arizona",
    "AR": "Arkansas",
    "CA": "California",
    "CO": "Colorado",
    "CT": "Connecticut",
    "DE": "Delaware",
    "FL": "Florida",
    "GA": "Georgia",
    "HI": "Hawaii",
    "ID": "Idaho",
    "IL": "Illinois",
    "IN": "Indiana",
    "IA": "Iowa",
    "KS": "Kansas",
    "KY": "Kentucky",
    "LA": "Louisiana",
    "ME": "Maine",
    "MD": "Maryland",
    "MA": "Massachusetts",
    "MI": "Michigan",
    "MN": "Minnesota",
    "MS": "Mississippi",
    "MO": "Missouri",
    "MT": "Montana",
    "NE": "Nebraska",
    "NV": "Nevada",
    "NH": "New Hampshire",
    "NJ": "New Jersey",
    "NM": "New Mexico",
    "NY": "New York",
    "NC": "North Carolina",
    "ND": "North Dakota",
    "OH": "Ohio",
    "OK": "Oklahoma",
    "OR": "Oregon",
    "PA": "Pennsylvania",
    "RI": "Rhode Island",
    "SC": "South Carolina",
    "SD": "South Dakota",
    "TN": "Tennessee",
    "TX": "Texas",
    "UT": "Utah",
    "VT": "Vermont",
    "VA": "Virginia",
    "WA": "Washington",
    "WV": "West Virginia",
    "WI": "Wisconsin",
    "WY": "Wyoming"
}
    df['State']=(df['State'].str.upper().replace(usa_states))
    sorted_states=sorted(usa_states.values())
    
    empty_cells_indices =df["State"].isna()
    df.loc[empty_cells_indices, "State"] = list(islice(cycle(sorted_states), empty_cells_indices.sum()))
    
    df = df.drop_duplicates(subset='State')
    #sort the  data based on the state
    df=df.sort_values('State', ascending=True).reset_index(drop=True)
    # df['Zip']=df['Zip'].str[:5]
    df = df[df['Zip'].str.len() >=5]
    df = df.dropna(subset='Last Seen')
    df["Last Seen"] = pd.to_datetime(df["Last Seen"],errors="coerce")
    df['Birthdate'] =df['Last Seen'].dt.date
    
    df.to_csv('RewardsData_cleaned.csv', index=False)
    return 'Data successfully cleaned and saved'
    
print(csv_operation())
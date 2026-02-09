#This imports a huge .csv file for our program to use. It consists of columns that are houses and rows that are qualities
from google.colab import drive
drive.mount('/content/drive')
import pandas as pd
file_path = '/content/drive/My Drive/AmesHousing.csv'
df = pd.read_csv(file_path)

#This is for the future graphs
import matplotlib.pyplot as plt

print("Welcome to the house ranking system!")
#This is a dictionary consisting of qualities and what questions should be asked for those qualities. For example if the user selects Order, they'll be asked a question specific to Order.
qualitiesAndQuestions = {
    "MS Zoning": "What would you like for 'MS Zoning'? (e.g., A (agr), C (all), FV, I (all), RH)",
    "Lot Frontage": "What is your desired value for 'Lot Frontage'? (Range: 21 to 313)",
    "Lot Area": "What is your desired value for 'Lot Area'? (Range: 1300 to 215245)",
    "Street": "What would you like for 'Street'? (e.g., Grvl, Pave)",
    "Alley": "What would you like for 'Alley'? (e.g., Grvl, Pave)",
    "Lot Shape": "What would you like for 'Lot Shape'? (e.g., IR1, IR2, IR3, Reg)",
    "Land Contour": "What would you like for 'Land Contour'? (e.g., Bnk, HLS, Low, Lvl)",
    "Lot Config": "What would you like for 'Lot Config'? (e.g., Corner, CulDSac, FR2, FR3, Inside)",
    "Land Slope": "What would you like for 'Land Slope'? (e.g., Gtl, Mod, Sev)",
    "Neighborhood": "What would you like for 'Neighborhood'? (e.g., Blmngtn, Blueste, BrDale, BrkSide, ClearCr)",
    "Condition 1": "What would you like for 'Condition 1'? (e.g., Artery, Feedr, Norm, PosA, PosN)",
    "Bldg Type": "What would you like for 'Bldg Type'? (e.g., 1Fam, 2fmCon, Duplex, Twnhs, TwnhsE)",
    "House Style": "What would you like for 'House Style'? (e.g., 1.5Fin, 1.5Unf, 1Story, 2.5Fin, 2.5Unf)",
    "Overall Qual": "What is your desired value for 'Overall Qual'? (Range: 1 to 10)",
    "Overall Cond": "What is your desired value for 'Overall Cond'? (Range: 1 to 9)",
    "Year Built": "What is your desired value for 'Year Built'? (Range: 1872 to 2010)",
    "Year Remod/Add": "What is your desired value for 'Year Remod/Add'? (Range: 1950 to 2010)",
    "Roof Style": "What would you like for 'Roof Style'? (e.g., Flat, Gable, Gambrel, Hip, Mansard)",
    "Exterior 1st": "What would you like for 'Exterior 1st'? (e.g., AsbShng, AsphShn, BrkComm, BrkFace, CBlock)",
    "Mas Vnr Type": "What would you like for 'Mas Vnr Type'? (e.g., BrkCmn, BrkFace, CBlock, None, Stone)",
    "Exter Qual": "What would you like for 'Exter Qual'? (e.g., Ex, Fa, Gd, TA)",
    "Exter Cond": "What would you like for 'Exter Cond'? (e.g., Ex, Fa, Gd, Po, TA)",
    "Foundation": "What would you like for 'Foundation'? (e.g., BrkTil, CBlock, PConc, Slab, Stone)",
    "Bsmt Qual": "What would you like for 'Bsmt Qual'? (e.g., Ex, Fa, Gd, Po, TA)",
    "Bsmt Cond": "What would you like for 'Bsmt Cond'? (e.g., Ex, Fa, Gd, Po, TA)",
    "Bsmt Exposure": "What would you like for 'Bsmt Exposure'? (e.g., Av, Gd, Mn, No)",
    "BsmtFin Type 1": "What would you like for 'BsmtFin Type 1'? (e.g., ALQ, BLQ, GLQ, LwQ, Rec)",
    "BsmtFin SF 1": "What is your desired value for 'BsmtFin SF 1'? (Range: 0 to 5644)",
    "BsmtFin Type 2": "What would you like for 'BsmtFin Type 2'? (e.g., ALQ, BLQ, GLQ, LwQ, Rec)",
    "Total Bsmt SF": "What is your desired value for 'Total Bsmt SF'? (Range: 0 to 6110)",
    "Heating": "What would you like for 'Heating'? (e.g., Floor, GasA, GasW, Grav, OthW)",
    "Heating QC": "What would you like for 'Heating QC'? (e.g., Ex, Fa, Gd, Po, TA)",
    "Central Air": "What would you like for 'Central Air'? (e.g., N, Y)",
    "1st Flr SF": "What is your desired value for '1st Flr SF'? (Range: 334 to 5095)",
    "2nd Flr SF": "What is your desired value for '2nd Flr SF'? (Range: 0 to 2065)",
    "Low Qual Fin SF": "What is your desired value for 'Low Qual Fin SF'? (Range: 0 to 1064)",
    "Gr Liv Area": "What is your desired value for 'Gr Liv Area'? (Range: 334 to 5642)",
    "Bsmt Full Bath": "What is your desired value for 'Bsmt Full Bath'? (Range: 0 to 3)",
    "Bsmt Half Bath": "What is your desired value for 'Bsmt Half Bath'? (Range: 0 to 2)",
    "Full Bath": "What is your desired value for 'Full Bath'? (Range: 0 to 4)",
    "Half Bath": "What is your desired value for 'Half Bath'? (Range: 0 to 2)",
    "Bedroom AbvGr": "What is your desired value for 'Bedroom AbvGr'? (Range: 0 to 8)",
    "Kitchen Qual": "What would you like for 'Kitchen Qual'? (e.g., Ex, Fa, Gd, Po, TA)",
    "Functional": "What would you like for 'Functional'? (e.g., Maj1, Maj2, Min1, Min2, Mod)",
    "Fireplace Qu": "What would you like for 'Fireplace Qu'? (e.g., Ex, Fa, Gd, Po, TA)",
    "Garage Type": "What would you like for 'Garage Type'? (e.g., 2Types, Attchd, Basment, BuiltIn, CarPort)",
    "Garage Finish": "What would you like for 'Garage Finish'? (e.g., Fin, RFn, Unf)",
    "Garage Area": "What is your desired value for 'Garage Area'? (Range: 0 to 1488)",
    "Garage Qual": "What would you like for 'Garage Qual'? (e.g., Ex, Fa, Gd, Po, TA)",
    "Paved Drive": "What would you like for 'Paved Drive'? (e.g., N, P, Y)",
    "Wood Deck SF": "What is your desired value for 'Wood Deck SF'? (Range: 0 to 1424)",
    "Open Porch SF": "What is your desired value for 'Open Porch SF'? (Range: 0 to 742)",
    "Pool Area": "What is your desired value for 'Pool Area'? (Range: 0 to 800)",
    "Pool QC": "What would you like for 'Pool QC'? (e.g., Ex, Fa, Gd, TA)",
    "Fence": "What would you like for 'Fence'? (e.g., GdPrv, GdWo, MnPrv, MnWw)",
    "Misc Feature": "What would you like for 'Misc Feature'? (e.g., Elev, Gar2, Othr, Shed, TenC)",
    "Sale Type": "What would you like for 'Sale Type'? (e.g., COD, CWD, Con, ConLD, ConLI)",
    "Sale Condition": "What would you like for 'Sale Condition'? (e.g., Abnorml, AdjLand, Alloca, Family, Normal)",
    "SalePrice": "What is your desired value for 'SalePrice'? (Range: 12789 to 755000)"
}

#Empty dictionaries that will be used to rank and track houses.
houses_ranked = {}
remaining_houses = df.copy()

#This is a function that will return an associated specific question with the quality.
def qualityChooser(qualification):
  if qualification not in qualitiesAndQuestions:
    print("Error, you must input a quality that's in the quality.")
    qualification = input("Please select your quality from the list above: ")
  else:
    for i in qualitiesAndQuestions:
      if i == qualification:
        return (qualitiesAndQuestions[i])

#This function narrows down the ranked house list based on provided info from the user on what they want.
def qualitySpecifier(qualification):
  global remaining_houses, houses_ranked
  if qualification not in qualitiesAndQuestions:
    print("That quality is not recognized, please choose from the list.")
    return
  specific_question = qualitiesAndQuestions[qualification]
  userSpecificQuality = input(f"{specific_question}")
  try:
    dtype = remaining_houses[qualification].dtype
    if dtype in ['int64', 'float64']:
      if "-" in userSpecificQuality:
        parts = userSpecificQuality.split("-")
        min_val = float(parts[0].strip())
        max_val = float(parts[1].strip())
        remaining_houses = remaining_houses[
            (remaining_houses[qualification] >= min_val) & (remaining_houses[qualification] <= max_val)]
      else:
        val = float(userSpecificQuality)
        remaining_houses = remaining_houses[remaining_houses[qualification] >= val]

    else:
      valid_values = remaining_houses[qualification].dropna().unique()
      if userSpecificQuality not in valid_values:
        print(f"{userSpecificQuality} is not a valid option for {qualification}.")
        return
      remaining_houses = remaining_houses[remaining_houses[qualification] == userSpecificQuality]

  except Exception as e:
    print(f" Error: {e}")
    return
  houses_ranked.clear()
  for i, row in remaining_houses.head(20).iterrows():
    house_id = row["Order"]
    houses_ranked[house_id] = row.to_dict()
  for i, house_id in enumerate(houses_ranked.keys(), 1):
    print(f"{i}. House ID: {house_id}")
  remaining_houses = remaining_houses.sort_values("SalePrice", ascending=True)
  return houses_ranked

#Function that returns all info based on a house
def houseChecker(house_id):
  house_id = int(house_id)
  if house_id in houses_ranked:
    return houses_ranked[house_id]
  else:
    return "Sorry that house ID is not in your top matches."

#Function that plots the ranked houses by what neighborhoods they're in
def plot_neighborhood_distribution():
  counts = remaining_houses["Neighborhood"].value_counts().sort_values(ascending=True)
  counts.plot(kind="barh", color="lightgreen")
  plt.title("Filtered Houses by Neighborhood")
  plt.xlabel("Number of Houses")
  plt.tight_layout()
  plt.show()

#Another function that plots ranked houses by price distribution and history
def plot_price_distribution():
  if remaining_houses.empty:
    print("No remaining houses to display in graph.")
    return
  remaining_houses["SalePrice"].plot(kind='hist', bins=20, color='skyblue', edgecolor='black')
  plt.title("Price Distribution of Remaining Houses")
  plt.xlabel("Sale Price ($)")
  plt.ylabel("Number of Houses")
  plt.grid(True)
  plt.show()

#Last function that plots the area v. prices of the ranked houses
def plot_area_vs_price():
  if remaining_houses.empty:
    print("No remaining houses to display in graph.")
    return
  plt.scatter(remaining_houses["Gr Liv Area"], remaining_houses["SalePrice"], alpha=0.6)
  plt.title("Living Area v. Sale Price")
  plt.xlabel("Ground Living Area (sq ft)")
  plt.ylabel("Sale Price ($)")
  plt.grid(True)
  plt.show()

#Clears our list of ranked houses in case user wants to start over
def clearList():
  global remaining_houses, houses_ranked
  remaining_houses = df.copy()
  houses_ranked = {}
  return("Cleared!")

#Kill switch
systemRunning = True;

#Main menu
while systemRunning:
  print("\n🏠 House Ranking Menu:")
  print("1. Add a quality")
  print("2. View a house by ID")
  print("3. See graphs")
  print("4. Clear your ranked list.")
  print("5. Quit")

  choice = input("Enter your choice (1-5): ")
  match choice:
    #Adding a quality to the ranked list
    case "1":
      print(qualitiesAndQuestions.keys())
      qualification = input("Please select your quality from the list above: ")
      print(qualitySpecifier(qualification))
    #Accessing house information
    case "2":
      house_id = input("Please enter the house ID to access all of respective information.")
      print(houseChecker(house_id))
    #See graphs of the houses
    case "3":
      print("1. Price distribution, 2. By neighborhood, 3. Area vs Price")
      gtype = input("Choose a graph: ")
      if gtype == "1":
        plot_price_distribution()
      elif gtype == "2":
        plot_neighborhood_distribution()
      elif gtype == "3":
        plot_area_vs_price()
    #Clear list of ranked list
    case "4":
      print(clearList())
    #Exit
    case "5":
      print("Exiting, thank you!")
      systemRunning = False
    #Error handling
    case _:
      print("Invalid choice, try again")

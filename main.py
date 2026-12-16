import os
import requests
import matplotlib.pyplot as plt
import datetime

def fetch_countries(url, api_key, limit=100):
    # Fethes country data from ApI using pagination
    # Returns a list of country dictionaries and handles request errors.
    
    headers = {"Authorization": f"Bearer {api_key}"}

    countries = []
    offset = 0


    try:
        while True:
            params = {
                "limit": limit,
                "offset": offset
            }

            response = requests.get(
                url,
                headers=headers,
                params=params,
                timeout=15
            )

            if response.status_code != 200:
                print(f"Error: Server returned code {response.status_code}")
                raise SystemExit(1)

            data = response.json()

            page = data["data"]["objects"]

            countries.extend(page)

            print(f"Downloaded {len(countries)} countries.")

            if not page:
                print("Error: No records returned for the next page.")
                raise SystemExit(1)
            
            if not data["data"]["meta"]["more"]:
                break

            offset += len(page)

    except requests.exceptions.RequestException as e:
        print(f"Error: Could not complete the API request: {e}")
        raise SystemExit(1)

    return countries

def parse_countries(countries):
    # Converts raw API country records into simplier dictionaries.
    # Uses .get() and fallback values to handle missing fields.
    
    clean_countries = []

    for item in countries:
        names = item.get("names") or {}
        name = names.get("common") or "Unknown"

        capitals = item.get("capitals") or []

        if capitals: 
            capital = capitals[0].get("name") or "N/A"
        else: 
            capital = "N/A"

        region = item.get("region") or "N/A"

        population = item.get("population")

        if not isinstance(population, int):
            population = None

        country = { "name": name, "capital": capital, "region": region, "population": population}

        clean_countries.append(country)

    return clean_countries

def search(countries, target):
    # Case insensitive and partial name search.
    # Returns a list of matching countries
    
    matching_countries = []

    target = target.strip().lower()
   

    for country in countries:
        if target in country["name"].lower():
            matching_countries.append(country)

    return matching_countries

def filter_region(countries, target):
    # Filters countries by region and then sorts them from greatest to smallest.
    # Missing populations are placed last.
    
    matching_regions = []

    for country in countries:
        if target.lower() == country["region"].lower():
            matching_regions.append(country)

    sorted_regions = sorted(
            matching_regions,
            key=lambda country: (
                country["population"]
                if country["population"] is not None
                else -1
            ),
            reverse=True
        )

    return sorted_regions

def display_countries(countries):
    # Displays the provided list of countries in a clean format.
    # Shows N/A when population data is missing.
    
    if not countries:
        print("No countries to display.")
        return

    print("\nCountry | Capital | Region | Population")
    print("====================================================")
    for country in countries:
        population = country["population"]

        if population is None:
            population_display = "N/A"
        else:
            population_display = f"{population:,}"
            
        print(f"\n{country["name"]} | {country["capital"]} | {country["region"]} | {population_display}")
        print("====================================================")

def compare_countries(country1, country2):
    # Compares two countries and gives the difference of the two countries populations.
    # Only calculates the difference when both populations are available.
    
    population1 = country1["population"]
    population2 = country2["population"]

    print(f"\nName:             {country1["name"]}              {country2["name"]}")
  
    print(f"\nCapital:          {country1["capital"]}           {country2["capital"]}")
  
    print(f"\nRegion:           {country1["region"]}            {country2["region"]}")
  
    print(f"\nPopulation:       {country1["population"]}        {country2["population"]}")

    if population1 is None or population2 is None:
        print("\nCannot compare populations because data is missing")
        return

    elif population1 > population2:
        difference = abs(population1 - population2)
        print(f'\n{country1["name"]} has {difference:,} more people.')

    elif population2 > population1:
        difference = abs(population1 - population2)
        print(f'\n{country2["name"]} has {difference:,} more people.')

    else:
        print("\nBoth countries have the same population")

    # Creates a bar chart after comparing populations.    
    labels = [country1["name"], country2["name"]]
    values = [population1 / 1000000 , population2 / 1000000]

   
    plt.bar(labels, values)
    plt.xlabel("Country Name")
    plt.ylabel("Population (Millions)")
    plt.title(f"Comparison of {country1["name"]}'s and {country2["name"]}'s Population")
    plt.tight_layout()
    plt.savefig(f"{country1["name"]}_and_{country2["name"]}_population_chart.png")
    plt.show()
    plt.close()

def find_country(countries, target):
    # Finds one country using case insensitive search.
    # Returns None if no match.
    
    for country in countries:
        if country["name"].lower() == target.strip().lower():
            return country

    return None

def most_populous(countries):
    # Sorts countries from greatest to smallest based on population.
    # Returns the first 25 countries.
    sorted_countries = sorted(
            (countries),
            key=lambda country: (
                country["population"]
                if country["population"] is not None
                else -1
            ),
            reverse=True
        )
    top_25 = sorted_countries[:25]
    return top_25

def plot_top_25(top_25):
    # Creates horizontal bar chart displaying top 25 countries based on population.
    # Accesses the date to put the month and year in the chart title. 
    labels =[]
    values =[]
    
    from datetime import datetime
    now = datetime.now()
    
    for country in top_25:
        labels.append(country["name"])
        values.append(country["population"] / 1000000)

    plt.figure(figsize=(12, 10))
    plt.barh(labels, values)
    plt.xlabel("Population (Millions)")
    plt.ylabel("Country Name")
    plt.title(f"25 Most Populous countries in the world. (API Data) Date retrieved: {now.strftime("%B %Y")}")
    plt.gca().invert_yaxis()
    plt.tight_layout()
    plt.savefig(f"most_populous_countries.png")
    plt.show()
    plt.close()
    return "most_populous_countries.png"

def plot_region(matching_regions):
    labels =[]
    values =[]
    
    from datetime import datetime
    now = datetime.now()

    # Gets the total population of requested region
    region_population = 0
    
    for country in matching_regions:
        
        population = country["population"]

        if population is None:
            continue

        region_population += population

        labels.append(country["name"])
        values.append(country["population"] / 1000000)

    if not labels: 
        print("No population data available for this region.")
        return None

    region_name = matching_regions[0]["region"]

    print(f"\n{region_name} has a total population of {region_population:,}")
   
    plt.figure(figsize=(12, 10))
    plt.barh(labels, values)
    plt.xlabel("Population (Millions)")
    plt.ylabel("Country Name")
    plt.title(f"Population of all of the Countries in {region_name} as of {now.strftime("%B %Y")}")
    plt.gca().invert_yaxis()
    plt.tight_layout()

    filename = f"countries_in_{region_name.lower()}.png"
    plt.savefig(filename)
    plt.show()
    plt.close()
    return filename
    
def show_menu():
    # Displays main menu and returns the user's selected option.
    
    print("\n=== Country Explorer ===")
    print("1. Search by name")
    print("2. Filter by region")
    print("3. Display all countries")
    print("4. Compare two countries")
    print("5. Top 25 Countries by population")
    print("6. Quit")

    choice = input("Choose an option (1-6): ")
    return choice

def main():
    # Coordinates API fetching, data processing, and the interactive menu.
    # Handles user choices and calls the appropriate functions
    
    api_key = os.environ.get("RESTCOUNTRIES_API_KEY")

    if not api_key:
        print("Error: API key not found.")
        raise SystemExit(1)

    url = "https://api.restcountries.com/countries/v5?response_fields=names.common,capitals,region,population"

    countries = fetch_countries(url, api_key)

    clean_countries = parse_countries(countries)

    print("Total countries fetched:", len(countries))
    print(f"Total countries processed: {len(clean_countries)}")

    while True:
        choice = show_menu()

        if choice == "1":
            target = input("Search: ").strip()
            matching_countries = search(clean_countries, target)

            if not target:
                print("Please enter a country name")
                continue

            if not matching_countries:
                print("No matching countries found.")
            else:
                    display_countries(matching_countries)

        elif choice == "2":
            target = input("Enter a region: ").strip()
            matching_regions = filter_region(clean_countries, target)

            if not target:
                print("Please enter a region")
                continue

            if not matching_regions:
                print("No countries found in that region.")
                continue
            else:
                    display_countries(matching_regions)
                    plot_region(matching_regions)
            

        elif choice == "3":
            display_countries(clean_countries)

        elif choice == "4": 
            first_name = input("Enter the first country: ").strip()
            second_name = input("Enter the second country: ").strip()

            country1 = find_country(clean_countries, first_name)
            country2 = find_country(clean_countries, second_name)

            if country1 is None or country2 is None:
                print("One or both countries could not be found.")
            else:
                compare_countries(country1, country2)
        elif choice == "5":
            top_25 = most_populous(clean_countries)
            
            display_countries(top_25)
            
            plot_top_25(top_25)

        elif choice == "6": 
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please choose 1, 2, 3, 4, 5, 6.")

if __name__ == "__main__":
    # Runs main() when this file is executed directly.
    main()
Country Explorer CLI 

Project Description:

    Country Explorer CLI is a Python command-line application that uses the REST Countries API to retrieve country information and allow users to interact with the data.

    The application downloads country records and simplifies the API JSON response into simplier Python dictionaries, and provides an interactive menu to explore all of the countries' data.

    Users are able to search for countries, filter countries by region, display all countries available information in a clean format, and compare two countries.

API Used:

    This project uses the REST Countries API (v5) to retrieve the following data
        - Country name
        - Capital
        - Region
        - Population

    API Website: https://restcountries.com/

    The application uses authenticated requests and pagination to retrieve country data at startup of program.

    NO API Key is stored in the source code.

Features:

    1. Search by Country name:

        Searches for countries using a case-insensitive and partial name matching search. (ex. searching land will return multiple countries containing those letters such as Greenland, Finland, Iceland etc.)

    2. Filter by Region

        Find countries within a specified region, such as Europe, Asia, Africa, or the Americas. This feature totals up the population of the whole region. Countries results are sorted by population from largest to smallest. Also generates a horizontal bar graph of each country within the regions population.

    3. Display all countries

        Displays the complete downloaded dataset with each country's name, capital, region and population.

    4. Compare Two Countries

        Enter two country names to compare their capitals, regions and populations. If population data is available for both countries, this feature identifies which country has the larger population and calculates the difference in population. Also creates a bar chart comparing the two countries populations.

    5. Top 25 Countries by Population

        Sorts all downloaded countries by population and displays the 25 most populous. This feature also generates a horizontal bar chart displaying the population of each individual country in the millions.

    6. Quit

        Exits the application.

Requirements:

    - Python 3.13 or newer
    - Internet connection
    - REST Countries API key
    - requests
    - matplotlib


Installation:
    1. Clone the repository: 
   
    2. Create a virtual environment: 
        python3 -m venv . venv
   
    3. Activate the virtual environment(macOS/Linux): 
        source .venv/bin/activate
   
    4. Install the required dependencies: 
        python -m pip install -r requirements.txt

    This application requires an API Key from REST Countries.

    Obtain an API key through https://restcountries.com/

    On macOS or Linux, set the environment variable in your terminal:
        export RESTCOUNTRIES_API_KEY="YOUR_API_KEY_HERE"

    Replace "YOUR_API_KEY_HERE" with your own API key.

    The application retrieves it using: 
        api_key = os.environ.get("RESTCOUNTRIES_API_KEY") 

    REMEMBER don't commit any API Key to GitHub or code any API key to main.py.

Running the Application:
    Once the virtual environment has been activated and the API key has been configured in your terminal run:
        python main.py
    

    Once done the interactive menu will continue to appear until the user enters "6" (Quit)

Visualization:
    Extension Track: Option A - Visualization 
        For my final project Part II I chose option A as the track I wanted to pursue. I used Matplotlib to create three different population visualizations from the data collected through the REST Countries API.
    
    What the Charts Show:
        1. Top 25 Countries:
            This chart when prompted by selecting option 5 displays the 25 most populous countries in descending order with their populations displayed in the millions.
        
        2. Plot Region:
            This Chart when prompted through selecting option 2 displays the population of each country in any given region. (ex. Africa, Asia, Europe) The given chart is a horizontal bar graph in order that proper comparisons and analysis can be made.

        3. Compare Countries: This chart when prompted through selecting option 4 will display the population of two countries that the user inputted. 
    
    Takeaways:
        One of the main takeways is that we live in a very populated world. Through the Plot Region feature one is able to learn that the most populated country in Africa is Nigeria; a fact that many including myself did not know until now. Through the Top 25 Countries visualizations one is able to truly see visually how big of a difference China and India's population is compared to the other more populated countries in the world. These takeways are the reason why I chose this particular track and the reason why I chose to visualize those particular features.  
    
    Technical Decisions:
        Included are some technical decisions that I made in visualizing the charts and features:
            
            I separated the chart generation logic into reusable functions to keep the code for the main menu organizied.

            I used sorted() with a lambda function to organize countries by population. Countries with missing population values are placed at the end of the list.

            For the regional population chart, countries with missing population values are excluded from the total and visualization to prevent calculation errors.

            I divided population values by 1,000,000 for the graphs to make their numerical scales easier to understand.

Data Limitations
    The population values come from the REST Countries API. They are NOT estimates measured during the month when the program runs.

    The program uses current date to indicate when the data was retrieved.

    Missing population data may result in incomplete regional population totals.

Generated Files
    The application generates PNG chart files in the directory from which it is run.

    Examples include:
        most_populous_countries.png - Top 25 countries by population
        countries_in_asia.png - Region comparison if user input Asia
        France_and_Germany_population_chart.png - generated PNG if user chose to compare France and Germany

        The top-25 and regional chart filenames are reused when the corresponding charts are generated again.

Video Demonstration:
    Watch the walkthrough of the project demonstration:
        https://youtu.be/zm7iwz8Sbkw
# python3.py
# main python script 
# Zachary McMillan


import requests
# api link
API_URL = "https://swapi.dev/api/starships/"
TIMEOUT = 15 #time to create connection max

def fetch_starships():
    """
    Retrieve all starships from the Star Wars API
    Automatically follow pagination
    """

    starships = []
    next_url = API_URL

    print("Connecting to the Star Wars API...")
    # try to establish connection to the API
    while next_url:
        try:
            response = requests.get(next_url, timeout=TIMEOUT)
            response.raise_for_status()
            
            # get data in form of json
            data = response.json()

            if not isinstance(data, dict):
                raise ValueError("Unexpected API response format.")

            results = data.get("results")

            if not isinstance(results, list):
                raise ValueError("API response missing results")

            # move to next starship
            starships.extend(results)
            next_url = data.get("next")

            print(f"Retrieved {len(starships)} starships so far...")

        # api specific errors
        except requests.exceptions.RequestException as error:
            print(f"API conn error: {error}")
            return None

        # unexpected API reponse
        except ValueError as e:
            print(f"Invalid API repsonse: {e}") 
            return None
    
    # return all starship data after pagination
    return starships

def display_starships(starships):
    """
    Display starship info into a readable table
    """

    if not starships:
        print("No starships returned")
        return
    #column names for each type of data (name, model, manu, ship class)
    columns = [
        ("Name", "name"),
        ("Model", "model"),
        ("Manufacturer", "manufacturer"),
        ("Class", "starship_class")
    ]
    # table spacing horizontilly
    widths = {
        "Name": 25,
        "Model": 30,
        "Manufacturer": 35,
        "Class": 22
    }
    # space each column name
    header = " | ".join(
        column.ljust(widths[column])
        for column, _ in columns
    )

    print("\n" + "=" * len(header))
    print(header)
    print("=" * len(header))
    
    # fill in data if applicable otherwise fill in as "unknown"
    for ship in starships:
        row = " | ".join(
            str(ship.get(field) or "Unknown")[:widths[column]]
            .ljust(widths[column])
            for column, field in columns
        )

        print(row)

    print("=" * len(header))
    print(f"Total starships retrieved: {len(starships)}")


def main():
    """
    Main entry point
    """
    
    # get starship data from method
    starships = fetch_starships()

    if starships is None:
        print("Unable to retrieve starship info")
        return
    
    # display to console
    display_starships(starships)

if __name__ == "__main__":
    main()

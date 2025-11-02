"""
Sydney HobbyMatch Rental App (7 Suburbs)
This program simulates a rental app and matches you with your
desired accommodation, based on your interests.

Users enter their budget, bedroom preference, and hobbies,
and the app recommends suburbs and available properties
that best match their lifestyle.

"""

#Property class

class Property:
    # Each Property stores details about a rental listing

    def __init__(self, prop_id: str, suburb: str, weekly_rent: int, bedrooms: int, room_type: str | None, distance_note: str):
        self.prop_id = prop_id
        self.suburb = suburb
        self.weekly_rent = weekly_rent
        self.bedrooms = bedrooms
        self.room_type = room_type
        self.distance_note = distance_note

    # Check if a property meets the user's chosen filters

    def matches_filters(self, max_budget: int, min_beds: int, room_type: str | None) -> bool:
        if self.weekly_rent > max_budget:
            return False
        if self.bedrooms < min_beds:
            return False
        if room_type and self.room_type.lower() != room_type.lower():
            return False
        return True

#suburb class
class Suburb:
   
    # each suburb has a name, list of hobby tags, and available properties
    def __init__(self, name: str, tags: list[str]):
        self.name = name
        self.tags = tags
        self.properties = []

    # Calculate how well a suburb matches the user's interests
    def interest_score(self, interest_tokens: list[str]) -> int:
        tag_set = set(t.lower() for t in self.tags)
        return sum(1 for t in interest_tokens if t.lower() in tag_set)

#Rental app class
class RentalApp:
    
    # Create the rental app with suburb data and property listings
    def __init__(self):
              
        # Dictionary of suburbs and their related hobbies/interests
        suburb_tags = {
            "Bondi": ["beach", "surf", "ocean", "coastal", "swim"],
            "Newtown": ["music", "art", "gigs", "theatre", "vegan"],
            "Surry Hills": ["cafes", "coffee", "gallery", "design", "bars"],
            "Parramatta": ["riverside", "stadium", "foodie", "parks"],
            "Manly": ["beach", "surf", "ferries", "ocean", "snorkel"],
            "Marrickville": ["breweries", "music", "markets", "art", "community"],
            "Mosman": ["zoo", "harbour", "bushwalk", "nature", "kayak"],
        }

        #list of property objects across all suburbs

        properties = [
            Property("BON-1", "Bondi", 1100, 2, "Private", "Walk to beach"),
            Property("BON-2", "Bondi", 900, 1, "Shared", "Near coastal walk"),
            Property("BON-3", "Bondi", 1250, 3, "Private", "Close to station"),
            Property("NEW-1", "Newtown", 850, 2, "Shared", "Steps from live gigs"),
            Property("NEW-2", "Newtown", 980, 2, "Private", "Next to markets"),
            Property("NEW-3", "Newtown", 700, 1, "Shared", "Close to UTS/USYD"),
            Property("SUR-1", "Surry Hills", 1000, 2, "Private", "5 min to cafes"),
            Property("SUR-2", "Surry Hills", 780, 1, "Shared", "Quiet, leafy street"),
            Property("SUR-3", "Surry Hills", 1200, 3, "Private", "Park across the road"),
            Property("PAR-1", "Parramatta", 720, 2, "Shared", "Close to station"),
            Property("PAR-2", "Parramatta", 880, 2, "Private", "Riverside walks"),
            Property("PAR-3", "Parramatta", 650, 1, "Shared", "Park across the road"),
            Property("MAN-1", "Manly", 1150, 3, "Private", "Harbour glimpses"),
            Property("MAN-2", "Manly", 950, 2, "Shared", "Walk to beach"),
            Property("MAN-3", "Manly", 800, 1, "Private", "Near coastal walk"),
            Property("MAR-1", "Marrickville", 780, 2, "Shared", "Next to markets"),
            Property("MAR-2", "Marrickville", 950, 2, "Private", "Steps from live gigs"),
            Property("MAR-3", "Marrickville", 700, 1, "Shared", "Quiet, leafy street"),
            Property("MOS-1", "Mosman", 1200, 3, "Private", "Harbour glimpses"),
            Property("MOS-2", "Mosman", 950, 2, "Shared", "Close to station"),
            Property("MOS-3", "Mosman", 1000, 2, "Private", "Park across the road"),
        ]

        # create suburb objects and link each property to its suburb

        suburbs = {name: Suburb(name, tags) for name, tags in suburb_tags.items()}
        for p in properties:
            suburbs[p.suburb].properties.append(p)

        self.suburbs = suburbs  #store all suburbs for the app

    #USEr input functions 

    # Ask the user for a number input (like budget or bedrooms)
    def ask_int(self, prompt: str, minimum: int = 0) -> int:
        while True:
            try:
                raw = input(prompt).strip()
                value = int(raw)
                if value < minimum:
                    raise ValueError(f"Value must be >= {minimum}")
                return value
            except ValueError as ve:
                print(f"  Input error: {ve}. Try again.")
    
    
    # Ask the user to choose between specific options (like private, shared, either)
    def ask_choice(self, prompt: str, choices: tuple[str, ...]):
        choices_lower = tuple(c.lower() for c in choices)
        while True:
            raw = input(f"{prompt} {choices}: ").strip().lower()
            if raw in choices_lower:
                return raw
            print(f"  Please choose one of: {', '.join(choices)}")

    def tokenise_interests(self, raw: str) -> list[str]:
        tokens = []
        
        # Replace separators like (/, ;) with commas
        for chunk in raw.replace("/", ",").replace(";", ",").split(","):
            word = chunk.strip().lower()
            if not word:
                continue
            tokens.append(word)
        return tokens

    #Matching properties to score
    def recommend_suburbs(self, interest_tokens: list[str]) -> list[tuple[Suburb, int]]:
        scored = []
        for suburb in self.suburbs.values():
            score = suburb.interest_score(interest_tokens)
            if score > 0:
                scored.append((suburb, score))
        
        # Sort by descending score, then alphabetically by name
        scored.sort(key=lambda item: (-item[1], item[0].name))
        return scored

    def search_properties(self, suburbs: list[Suburb], max_budget: int, min_beds: int, room_type: str | None) -> list[Property]:
        results = []
        for suburb in suburbs:
            for p in suburb.properties:
                if p.matches_filters(max_budget, min_beds, room_type):
                    results.append(p)
        return results

    # main program
    
    
    def run(self):
        """Main program flow: collect inputs, recommend suburbs, and show matches."""
        
        print("\nWelcome to Sydney HobbyMatch Rentals (7 Suburbs) — tell us your hobbies!\n")
        
        # loop until user chooses to quit
        while True:
            #Gather user preferences
            
            budget = self.ask_int("Your maximum weekly budget (AUD): $", minimum=100)
            bedrooms = self.ask_int("Minimum bedrooms (e.g., 1, 2, 3): ", minimum=0)
            room_choice = self.ask_choice("Room type?", ("Private", "Shared", "Either"))
            room_type = None if room_choice == "either" else room_choice

            #Ask for user’s interests

            raw_interests = input("List your interests (comma-separated, e.g., beach, surf, cafes): ").strip()
            if not raw_interests:
                print("  No interests entered — try again.\n")
                continue
            tokens = self.tokenise_interests(raw_interests)

            #Rank suburbs based on hobbies
            ranked = self.recommend_suburbs(tokens)
            if not ranked:
                print("\nNo suburb matches your hobbies. Try keywords like beach, surf, music, cafes, riverside.\n")
                continue

            #display matching suburbs and scores
            print("\nTop matching suburbs:")
            for idx, (suburb, score) in enumerate(ranked, start=1):
                print(f"  {idx}. {suburb.name}  — interest match score: {score}")

            # let user select which suburb or more to view
            choice = input("\nType a number to focus on that suburb, 'all' to see all matches, or 'q' to quit: ").strip().lower()
            if choice in {"q", "quit", "exit"}:
                print("Bye!")
                break

            if choice == "all":
                focus_suburbs = [s for s, _ in ranked]
            else:
                try:
                    n = int(choice)
                    if n < 1 or n > len(ranked):
                        raise ValueError("selection out of range")
                    focus_suburbs = [ranked[n-1][0]]
                except Exception:
                    print("  Not a valid choice — showing all matches instead.\n")
                    focus_suburbs = [s for s, _ in ranked]

            # filter properties in chosen suburbs
            matches = self.search_properties(
                suburbs=focus_suburbs,
                max_budget=budget,
                min_beds=bedrooms,
                room_type=room_type,
            )

            # Handle no matches
            if not matches:
                print("\nNo properties matched your filters in these suburbs. Adjust budget/bedrooms/room type and try again.\n")
                continue

            # Display matching listings
            print("\nMatching properties:")
            for p in matches:
                print(f"  #{p.prop_id} — {p.suburb}: ${p.weekly_rent}/wk, {p.bedrooms}BR, {p.room_type} • {p.distance_note}")

            # Ask if user wants to search again
            again = input("\nSearch again? (y/n): ").strip().lower()
            if again not in {"y", "yes"}:
                print("Thanks for using HobbyMatch — happy house hunting!")
                break

def main():
    app = RentalApp()
    app.run()

if __name__ == "__main__":
    main()

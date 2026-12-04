from drafter import *
from dataclasses import dataclass


set_website_title("Where in the Bay?")
set_site_information(
    author="Linnea Hain",
    description="Find the location of your sample!",
    sources="https://eyesonthebay.dnr.maryland.gov/, https://www.chesapeakebay.net/discover/field-guide/critters?s=&fieldGuideType=Grasses&fieldGuideType=Herbaceous&fieldGuideType=Submerged+Aquatic+Vegetation&fieldGuideType=Trees+%26+Shrubs, https://www.proptalk.com/see-bay-still-pond",
    planning=[""],
    links=["https://github.com/your-username/your-repository"]
)
hide_debug_information()
set_website_framed(False)

@dataclass
class Location:
    name: str
    temperature: float
    pH: float
    salinity: float
    plant_life:str
    wildlife: str
    physical_characteristics: str
    
@dataclass
class State:
    temperature: str
    pH: str
    salinity: str
    matches: list[str]
    locations: list[Location]
    


ALL_LOCATIONS = [Location("Still Pond", 37.90, 7.80, 3.00, "Underwater plants include wild celery, water stargrass, and american pondweed. Plants that grow along the shore include arrow arum, american groundnut, and swamp milkweed.", "Wildlife at still pond consist of great blue herons, osprey, otters, beaver, largemouth bass, and more.", "Large freshwater flow, shallow flats, hilly shorelines, and lower temperatures."),
                Location("Turkey Point", 38.10, 8.20, 0.20, "Underwater plants include wild celery, water stargrass, and american pondweed. Plants that grow along the shore include arrow arum, american groundnut, and swamp milkweed.", "Wildlife at still pond consist of great blue herons, osprey, otters, beaver, largemouth bass, and more.", "Large freshwater flow, shallow flats, hilly shorelines, and lower temperatures."),
                Location("Swan Point", 38.50, 8.00, 11.40, "Eelgrass, Widgeon grass, Smooth Cordgrass, Saltmeadow Cordgrass, Loblolly Pine, WaxMyrtle, and American Holly.", "Summer Flounder, Atlantic Croaker, Bluefish, Blue Crabs, Eastern Oysters, Horseshoe Crab, Atlantic Bottlenose Dolphins, Harbor Seals, Bald Eagles, and Red Knot.", "High salinity(18-30 ppt), deep channels and shallow flats, sandy shores, marshes, and mudflats."),
                Location("Bay Bridge(N)", 39.00, 8.20, 13.20, "Widgeon Grass, Sago Pondweed, American Holly, Pawpaw, and Atlantic White Cedar", "Blue Crabs, Eastern Oysters, Striped Bass, American Shad, Blue Catfish, Ospreys, Bald Eagles, and Tundra Swans.", "Mid level salinity, wide range of depth(20-175 ft), and tidal marshes."),
                Location("Kent Point(SW)", 39.20, 8.20, 15.10, "Widgeon Grass, Sago Pondweed, American Holly, Pawpaw, and Atlantic White Cedar", "Blue Crabs, Eastern Oysters, Striped Bass, American Shad, Blue Catfish, Ospreys, Bald Eagles, and Tundra Swans.", "Mid level salinity, wide range of depth(20-175 ft), and tidal marshes."),
                Location("MD Mid Bay", 39.20, 8.20, 16.40, "Widgeon Grass, Sago Pondweed, American Holly, Pawpaw, and Atlantic White Cedar", "Blue Crabs, Eastern Oysters, Striped Bass, American Shad, Blue Catfish, Ospreys, Bald Eagles, and Tundra Swans.", "Mid level salinity, wide range of depth(20-175 ft), and tidal marshes."),
                Location("Choptank River", 39.60, 8.20, 17.50, "Eelgrass, Widgeon grass, Smooth Cordgrass, Saltmeadow Cordgrass, Loblolly Pine, Wax Myrtle, and American Holly.", "Summer Flounder, Atlantic Croaker, Bluefish, Blue Crabs, Eastern Oysters, Horseshoe Crab, Atlantic Bottlenose Dolphins, Harbor Seals, Bald Eagles, and Red Knot.", "High salinity(18-30 ppt), deep channels and shallow flats, sandy shores, marshes, and mudflats."),
                Location("Cove Point", 40.30, 8.30, 16.80, "Eelgrass, Widgeon grass, Smooth Cordgrass, Saltmeadow Cordgrass, Loblolly Pine, Wax Myrtle, and American Holly.", "Summer Flounder, Atlantic Croaker, Bluefish, Blue Crabs, Eastern Oysters, Horseshoe Crab, Atlantic Bottlenose Dolphins, Harbor Seals, Bald Eagles, and Red Knot.", "High salinity(18-30 ppt), deep channels and shallow flats, sandy shores, marshes, and mudflats."),
                Location("Point No Point", 40.50, 8.20, 19.30, "Eelgrass, Widgeon grass, Smooth Cordgrass, Saltmeadow Cordgrass, Loblolly Pine, Wax Myrtle, and American Holly.", "Summer Flounder, Atlantic Croaker, Bluefish, Blue Crabs, Eastern Oysters, Horseshoe Crab, Atlantic Bottlenose Dolphins, Harbor Seals, Bald Eagles, and Red Knot.", "High salinity(18-30 ppt), deep channels and shallow flats, sandy shores, marshes, and mudflats."),
                Location("Smith Point", 41.00, 8.20, 19.80, "Eelgrass, Widgeon grass, Smooth Cordgrass, Saltmeadow Cordgrass, Loblolly Pine, Wax Myrtle, and American Holly.", "Summer Flounder, Atlantic Croaker, Bluefish, Blue Crabs, Eastern Oysters, Horseshoe Crab, Atlantic Bottlenose Dolphins, Harbor Seals, Bald Eagles, and Red Knot.", "High salinity(18-30 ppt), deep channels and shallow flats, sandy shores, marshes, and mudflats.") 
                 ]

@route
def index(state: State)-> Page:
    return Page(state, [
                        Header("Where in the Bay?"),
                        LineBreak(),      
                            #LineBreak() creates a line tab on the website so that the text doesn't become one large paragraph. 
                        
                        Text("Where in the bay is your sample from?"),
                        LineBreak(),
                        Text("Input your information below regarding a sample from January of 2026 to generate possible locations!"),
                        LineBreak(),
                        LineBreak(),
                        Text("Add values as floats."),
                        LineBreak(),
                        LineBreak(),
                        
                        Text("Enter Temperature in Farhenheit"),
                        TextBox("temperature", state.temperature),
                        LineBreak(),
                        
                        Text("Enter pH"),
                        TextBox("pH",state.pH),
                        LineBreak(),
                        
                        Text("Enter Salinity in ppt"),
                        TextBox("salinity", state.salinity),
                        LineBreak(),
                    
                        Button("Submit", process_matches)
                        ])
@route
def submit(state: State)-> Page:

    return Page(state, [
                        Text("All values:"),
                        LineBreak(),
                        
                        Text("Temperature:"+ state.temperature),
                        LineBreak(),
                        
                        Text("pH:" + state.pH),
                        LineBreak(),
                        
                        Text("Salinity:" + state.salinity),
                        LineBreak()
                        
                        ])

@route
def plant_life(state: State)-> Page:
    
    page = [
        Header("Plant Life"),
        LineBreak()
        ]
    
    for location in state.locations:
        if location.name in state.matches:
            page.append(bold(location.name))
            page.append(LineBreak())
            page.append(Text(location.plant_life))
            page.append(LineBreak())
           
    page.append(Button("Wildlife", wildlife))
    page.append(Button("Physical Characteristics", physical_characteristics))
    page.append(Button("Locations", possible_locations))
                
                

    return Page(state, page)

@route
def wildlife(state: State)-> Page:

    page = [
        Header("Wildlife"),
        LineBreak()
        ]
    
    for location in state.locations:
        if location.name in state.matches:
            page.append(bold(location.name))
            page.append(LineBreak())
            page.append(Text(location.wildlife))
            page.append(LineBreak())
           
    page.append(Button("Plantlife", plant_life))
    page.append(Button("Physical Characteristics", physical_characteristics))
    page.append(Button("Locations", possible_locations))
                
                

    return Page(state, page)
@route
def physical_characteristics(state: State)-> Page:

    page = [
        Header("Physical Characteristics"),
        LineBreak()
        ]
    
    for location in state.locations:
        if location.name in state.matches:
            page.append(bold(location.name))
            page.append(LineBreak())
            page.append(Text(location.physical_characteristics))
            page.append(LineBreak())
           
    page.append(Button("Wildlife", wildlife))
    page.append(Button("Plant Life", plant_life))
    page.append(Button("Locations", possible_locations))
                
                

    return Page(state, page)
@route
def process_matches(state: State, temperature: str, pH: str, salinity: str) -> Page:
    
    if temperature == "" or pH == "" or salinity == "":
        return Page(state,
                   [Header("All values need to be filled."),
                    Button("Return Home", index)
                       ] 
                    
                    )
    temperature = float(temperature)
    pH = float(pH)
    salinity = float(salinity)
    
    state = State(str(temperature), str(pH), str(salinity), [], [])

    state.matches = []
    state.locations = []

    for location in ALL_LOCATIONS:
        if (abs(location.temperature - temperature) <= 3 and
            abs(location.pH - pH) <= 0.2 and
            abs(location.salinity - salinity) <= 3):
            #abs() is the absolute value of an expression. This if statement checks to see
            #if the given sample is within a reasonable range of some possible known location's values.
            state.matches.append(location.name)
            state.locations.append(location)

    if len(state.matches) > 0:
        return possible_locations(state)
    
    else:
        return Page(state, [
            Header("No matching locations found.")
            #This page is returned if there are not locations that match the data put into the system
        ])


@route
def possible_locations(state: State) -> Page:
    
    page = [
        Header("Possible Matches"),
        Text("The following locations are possible spots in the bay that your sample could have originated from."),
        LineBreak()
        ]
    
    for location in state.matches:
        page.append(bold(location))
        page.append(LineBreak())
        
    page.append(LineBreak())
    page.append(Button("Plant Life", plant_life))
    page.append(Button("Wildlife", wildlife))
    page.append(Button("Physical Characteristics", physical_characteristics))
    
    return Page(state, page)
start_server(State("","","", [], []))
                        
                        
                        
                        
                        
                        
                        
                        
                        


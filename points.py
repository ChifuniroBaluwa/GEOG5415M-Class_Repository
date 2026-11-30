# points.py
# A simple py file that contains a list of points and a function that reads
# the list and returns the points

# ****************** EDIT BELOW ******************
# Add your point as a new item in the list. 
# Create a new line for your point, and don't forget the square brackets and the comma
# Points should be in the following format:
# [ latitude, longitude, "description" ],

points_list = [
    [  53.808478, -1.5527924, "University of Leeds" ],
    [  53.840032, -1.6432286, "Nick's neighbourhood" ],

    # Add more points here

    [ 53.818726, -1.560450, "Chifu's home" ],
    [ 53.817433, -1.558519, "Leeds city academy" ],

    [ 53.476963, -2.229765, "Manchester Piccadilly"],
    [ 53.464643, -2.286801, "O2 Victoria Warehouse Manchester" ],
    [ 53.792125572338215, -1.539759638196141, "The Tetley" ],
    [ 53.80010498914858, -1.5406602241317697, "The Grand Theatre & Opera House" ],
    [ 53.95526725873658, -1.078316897953191, "York Castle Museum" ],
    [ 37.851632607772046, 15.28588276276153, "Amazing holiday" ],
    [ 48.8584, 2.2945, "Eiffel Tower" ],
    [ 53.7956, -1.5480, "Leeds Train Station" ],
]

def get_points():
    """Return the list of points"""
    return points_list

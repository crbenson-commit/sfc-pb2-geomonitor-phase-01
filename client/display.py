"""Functions for formatting earthquake data for terminal display."""


def format_earthquake(quake):
    """Format a single earthquake as a human-readable string.

    Args:
        quake: A parsed earthquake dict with keys like magnitude, place, time.

    Returns:
        A formatted string for display in the terminal.
        Example: "M 6.2  |  45km NNE of Hualien City, Taiwan  |  2024-04-03 00:58 UTC"
    """
    magnitude = quake.get("magnitude", "N/A")
    place = quake.get("place", "N/A")
    time = quake.get("time", "N/A")
    return f"M {magnitude}  |  {place}  |  {time}"


def display_earthquakes(quakes):
    """Print a formatted list of earthquakes to the terminal.

    Should include a header with the count of results, then each earthquake
    formatted using format_earthquake(). If the list is empty, print a
    "no results" message instead.

    Args:
        quakes: List of parsed earthquake dicts.
    """
    if len(quakes) == 0:
        print("no results\n")
    else:
        print(f"Showing {len(quakes)} results:\n")
        for quake in quakes:
            print(format_earthquake(quake))

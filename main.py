
from pyscript import display, document

#Hunger games train ahh

postal_registry = {
    "Carlos Landlock": (
        "A letter demanding the return of seventeen spoons",
        101,
        0.025
    ),

    "OrnateLim": (
        "A wedding invitation addressed to a deceased king",
        102,
        0.015
    ),

    "OnofreDeLos": (
        "A postcard depicting a train that does not exist",
        103,
        0.010
    ),

    "LaupNoxin": (
        "A Christmas letter delivered three years late",
        104,
        0.020
    ),

    "Belladonne": (
        "A package containing 47 buttons and one apology",
        105,
        1.250
    ),

    "ForceDeLucena": (
        "An unsigned letter addressed to the moon",
        106,
        0.018
    ),

    "GatosMobi": (
        "A complaint regarding an excessively loud pigeon",
        107,
        0.030
    ),

    "CantonneyaTerra": (
        "A handwritten recipe for suspicious soup",
        108,
        0.040
    ),

    "VInigoLetales": (
        "A birthday card for someone who has not been born yet",
        109,
        0.012
    ),

    "Winter'sLove": (
        "A love letter that was never meant to be sent",
        110,
        0.016
    ),

    "Panem": (
        "A missing railway timetable from 1892",
        111,
        0.080
    ),

    "Baltimore": (
        "A formal invitation to absolutely nowhere",
        112,
        0.022
    ),

    "Heavensbee": (
        "A box of letters written by an unknown postman",
        113,
        0.750
    ),

    "TheSeam": (
        "A pressed flower accompanied by a lengthy complaint",
        114,
        0.009
    ),

    "DuskTheeonTerrain": (
        "A royal decree requesting more biscuits",
        115,
        0.035
    )
}


def element_checker(e):

    document.getElementById("result").innerHTML = ""

    element1 = document.getElementById(
        "element_name"
    ).value.strip().title()

    result = postal_registry.get(
        element1,
        ("Destination not found", "--", "--")
    )

    if result[1] != "--":

#when I catch you Drasilla when I catsh you
 
        document.getElementById("result").innerHTML = f"""
        <p class="result-heading">
            DELIVERY RECORD LOCATED
        </p>

        <div class="ticket-line"></div>

        <b>ROUTE DESIGNATION:</b> {element1}<br>

        <b>REGISTERED MAIL:</b> {result[0]}<br>

        <b>POSTAL REGISTRY NUMBER:</b> {result[1]}<br>

        <b>PARCEL WEIGHT (u):</b> {result[2]}<br>

        <div class="ticket-line"></div>

        <p class="small-text">
            CORRESPONDENCE HAS BEEN SUCCESSFULLY
            REGISTERED WITH THE LIONSHIRE RAILWAY
            POSTAL SERVICE.
        </p>
        """

    else:

        document.getElementById("result").innerHTML = """
        <p class="result-heading">
            DESTINATION NOT RECOGNIZED
        </p>

        <div class="ticket-line"></div>

        Unfortunately, the requested destination
        does not appear in our railway postal registry.

        <p class="small-text">
            PLEASE VERIFY YOUR ROUTE DESIGNATION
            AND RESUBMIT YOUR REQUEST.
        </p>
        """

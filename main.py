import os
from dotenv import load_dotenv

from pypresence import Presence
from datetime import date
import time

load_dotenv()

CLIENT_ID = os.environ["DISCORD_CLIENT_ID"]

rpc = Presence(CLIENT_ID)
rpc.connect()

# October 16, 2017 commenced the four-day Jungle Inferno teaser rollout
teaser_release_date = date(2017, 10, 16)

while True:
    n = (date.today() - teaser_release_date).days

    rpc.update(
        details=f"{n} days since Jungle Inferno",
        state="Still waiting for the next major update"
    )

    print(f"Presence updated: {n} days")
    time.sleep(60)
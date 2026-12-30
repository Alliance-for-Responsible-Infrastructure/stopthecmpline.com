"""Council meeting dates shown on stopthecmpline.com: the bar at the top of every page, the home
page cards and the Take Action list. Past dates hide themselves. Edit here, then run build.py.

Copied Dec 30, 2026 from each town's own calendar. Workshops are left out.
- Falmouth: falmouthme.org/calendar.aspx (nothing posted after June 14 yet; add July on when posted)
- Cumberland: townofcumberlandmaine.gov/calendar.aspx
- Westbrook: westbrookmaine.gov/calendar.aspx
- Portland: portlandme.portal.civicclerk.com (nothing posted for July and August yet)
- Yarmouth: no 2027 list posted. These are the third Thursdays, from the standing schedule on
  yarmouth.me.us/government/town_council.php ("third Thursday ... formal voting meeting").
"""
from datetime import date
from html import escape

# town: (card title, short name for the bar, usual time, place, dates as M/D; "M/D time" overrides the time)
COUNCILS = {
    "Portland": ("Portland City Council", "5pm", "City Hall, 389 Congress St.",
                 "1/4 5:30pm, 1/20, 2/1, 2/22, 3/1, 3/15, 4/12, 4/26, 5/3, 5/17, 6/7, 6/21, 9/8, 9/20, "
                 "10/4, 10/18, 11/1, 11/15, 12/6 6:30pm, 12/20"),
    "Westbrook": ("Westbrook City Council", "6pm", "Westbrook High School, Room 114",
                  "1/4, 1/25, 2/1, 2/22, 3/1, 3/15, 4/5, 4/26, 5/3, 5/17, 6/7, 6/21, 7/12, 8/2, 9/13, 9/20, "
                  "10/4, 10/18, 11/1, 11/15, 12/6, 12/20"),
    "Falmouth": ("Falmouth Town Council", "7pm", "Town Hall, 271 Falmouth Rd.",
                 "1/11, 1/25, 2/8, 2/22, 3/8, 3/22, 4/12, 4/26, 5/10, 5/24, 6/14"),
    "Cumberland": ("Cumberland Town Council", "7pm", "Town Hall, 290 Tuttle Rd.",
                   "1/11, 1/25, 2/8, 2/22, 3/8, 3/22, 4/12, 4/26, 5/10, 5/24, 6/14, 6/28, 7/12, 7/26, 8/9, 8/23, "
                   "9/13, 9/27, 10/11, 10/25, 11/8, 11/22, 12/13, 12/27"),
    "Yarmouth": ("Yarmouth Town Council", "7pm", "usual third-Thursday meeting; check the posted agenda",
                 "1/21, 2/18, 3/18, 4/15, 5/20, 6/17, 7/15, 8/19, 9/16, 10/21, 11/18, 12/16"),
}
YEAR = 2027


def cards():
    rows = []
    for order, (town, (title, usual, place, dates)) in enumerate(COUNCILS.items()):
        for item in dates.split(","):
            day, _, time = item.strip().partition(" ")
            month, dom = map(int, day.split("/"))
            rows.append((date(YEAR, month, dom), order, town, title, time or usual, place))
    return "".join(
        f'<div class="cal-card" data-until="{d}" data-short="{town} Council {time}"><div class="cal-d"><small>{d:%b}</small>'
        f'<b>{d.day}</b></div><div class="cal-t"><strong>{escape(title)}</strong><span>{d:%A}, {time}, {escape(place)}</span></div></div>'
        for d, _, town, title, time, place in sorted(rows))

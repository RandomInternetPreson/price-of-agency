"""The short videos made from the book's stories, and where the web edition links each one.

Each entry: where (the label of the chapter or part whose head carries the link: 'ch11', 'partV'), the video's id on YouTube,
its title there, and the section of the web edition it tells (the address printed in the video's description).
`build_web.py` puts a "Watch the short" line under the chapter's title; the README's table is written from the same list
(`python design/videos.py` prints it). The PDF editions carry no links to the videos.

To add a video: add a line here, run `python design/build_web.py`, and paste the table this file prints into the README.
"""
CHANNEL = 'https://www.youtube.com/@priceofagencybook'
CREDIT = 'Directed by Aaron Alai. Scripts: Claude (Anthropic), adapted from the book. Animation and narration: ChatGPT (OpenAI), with a synthetic voice.'
BOOK = 'https://randominternetpreson.github.io/price-of-agency/'

VIDEOS = [
    dict(where='ch2',   id='4h9EMauQ09c', anchor='ch2',     title="What if the universe doesn't have to rig your choices?"),
    dict(where='ch4',   id='FkH45ImqtWQ', anchor='ch4-s2',  title='If nobody can predict your next move, are you free?'),
    dict(where='ch5',   id='HqnPhKLUgk0', anchor='ch5-s2',  title="She took every driving lesson. Why can't you tell?"),
    dict(where='ch7',   id='MPx0-gaLzv8', anchor='ch7-s2',  title='He paid for every hour. What did he take?'),
    dict(where='ch7',   id='F2NmwCev2zY', anchor='ch7-s2',  title="What's an hour worth when you only have two?"),
    dict(where='ch9',   id='4V32O4zbMb4', anchor='ch9-s2',  title='A robber knows her every habit. Can three coin flips fool him?'),
    dict(where='ch11',  id='pwim7H0ml_0', anchor='ch11',    title='What happens when everyone follows the best fisherman in town?'),
    dict(where='ch11',  id='lzSIu7nKI3s', anchor='ch11',    title='What happens when 931 fishing boats trust the same forecast?'),
    dict(where='ch11',  id='XF2SXLEkfcI', anchor='ch11',    title="He's right 85% of the time. Why does following him double the risk of famine?"),
    dict(where='ch11',  id='rkTd1aRjusc', anchor='ch11',    title='Why does training the worst fisherman triple the risk of famine?'),
    dict(where='ch11',  id='bB4SLWs_rzo', anchor='ch11',    title='Every fisherman makes the right call. Why does the town starve?'),
    dict(where='ch13',  id='Gwj9nlv4vEU', anchor='ch13-s2', title='Your shift moved from Thursday to Friday. Who decided?'),
    dict(where='ch13',  id='R2KKV6Tk4u0', anchor='ch13-s2', title="Your boss can change tomorrow's shift. Does your paycheck cover the cost?"),
    dict(where='partV', id='CMl-QM2AeRU', anchor='partV',   title='He found gold. Why does he get a say in how your school is run?'),
]

NAMES = {'ch2': 'Chapter 2', 'ch4': 'Chapter 4', 'ch5': 'Chapter 5', 'ch7': 'Chapter 7', 'ch9': 'Chapter 9', 'ch11': 'Chapter 11', 'ch13': 'Chapter 13', 'partV': 'Part V'}


def url(v): return 'https://www.youtube.com/shorts/' + v['id']


def at(where): return [v for v in VIDEOS if v['where'] == where]


if __name__ == '__main__':
    print('| The short | Tells | In the web edition |\n|---|---|---|')
    for v in VIDEOS:
        print('| [%s](%s) | %s | [`#%s`](%s#%s) |' % (v['title'], url(v), NAMES[v['where']], v['anchor'], BOOK, v['anchor']))

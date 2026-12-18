#! python 3
# pw.py - an insecure password locker program

PASSWORDS = {'email' : '44g9Haj6Dz0P9ujwq',
'blog' : '786uitIU53GU2kI6sa', 
'luggage' : '22424',
'facebook': '3t9Dek10bO0ay315afaHin02',
'instagram' : 'aiey3y32gjhageDgjGK33oi59'}

import sys,pyperclip

if len(sys.argv) < 2:
    print('Usage: py pw.py [account] - copy account password')
    sys.exit()

account = sys.argv[1]  #first command line arg is the account name

if account in PASSWORDS:
    pyperclip.copy(PASSWORDS[account])
    print('Password for ' + account + ' copied to clipboard.')
else:
    print('There is no account named ' + account)

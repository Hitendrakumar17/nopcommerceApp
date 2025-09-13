import logging

logging.basicConfig(filename='automation.log', level=logging.DEBUG)

def nameCheck(name):
    if len(name) <5:
        logging.info('Length checking testing')
        return 'Invalid Name'

print(nameCheck('Hite'))

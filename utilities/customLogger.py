import logging

class LogGen:
    @staticmethod
    def loggen():
        logging.basicConfig(filename='demotest.log', level=logging.DEBUG)
        #logging.basicConfig(filename=".\\Logs\\automation.log",
        #                    format='%(asctime)s: %(levelname)s: %(message)s', datefmt='%m/%d/%Y %I:%M:%S %p')
        logger=logging.getLogger()
        #logger.setLevel(logging.INFO)
        logger.setLevel(logging.DEBUG)

        return logger

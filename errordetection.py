#error detection or detector

#error detector with logging
import logging
import traceback
logging.basicConfig(
    filename='error_log.txt',
    level= logging.ERROR,
    format ="%(asctime)s - %(levelname)s - %(message)s"
)
def error_detection():
    try:
        num1 = input("Enter a number: ")
        num2 = input("Enter another number: ")
        result = num1 / num2
        print(result)
    except Exception as e:
        logging.error("An error has occured", exc_info = True)
        print("Error occured")

#advanced error detection
def error_detector():
    try:
        file = open("data.txt" , 'r')
        print(file.read())
    except Exception as e:
        print("An error has occured", e)
        print(traceback.format_exc())

error_detector()
error_detection()




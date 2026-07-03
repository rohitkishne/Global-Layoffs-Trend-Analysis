# Import Logger 
import logging

# Logging Configuration
logging.basicConfig(
    filename='Layoffs_Analysis.log',
    level=logging.INFO,
    format='%(asctime)s-%(levelname)s-%(message)s',
    filemode='w'
)
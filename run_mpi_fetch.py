
import sys
import os
sys.path.append(os.path.dirname(__file__))
import mpi_fetch
import tn_districts

districts = tn_districts.get_districts_list()
output_file = sys.argv[1] if len(sys.argv) > 1 else 'data/weather.json'
num_processors = int(sys.argv[2]) if len(sys.argv) > 2 else 4

mpi_fetch.fetch_weather_data(districts, output_file, num_processors)

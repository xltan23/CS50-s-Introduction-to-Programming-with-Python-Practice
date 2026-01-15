import argparse

parser = argparse.ArgumentParser(description='Meow a specified number of times.')
parser.add_argument('-n', default=1, type=int, required=True, help='Number of times to meow')
args =  parser.parse_args()

for _ in range(args.n):
    print("Meow!")
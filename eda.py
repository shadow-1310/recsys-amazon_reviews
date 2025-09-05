import gzip
import json
from tqdm import tqdm

def parse(path):
    g = gzip.open(path, 'rt')
    for l in g:
        yield json.loads(l)

ratings = []
asin = []
users = []

path_reviews = "/mnt/storage/data/recsys_data/amazon_reviews/All_Amazon_Review_5.json.gz"
path_meta= "/mnt/storage/data/recsys_data/amazon_reviews/All_Amazon_Meta.json.gz"
# for review in parse(path_reviews):
#     ratings.append(review['overall'])
for review in tqdm(parse(path_reviews)):
    users.append(review['reviewerID'])
# for meta in tqdm(parse(path_reviews)):
#     asin.append(meta['asin'])

print(len(users))
print(len(set(users)))
# print(sum(ratings) / len(ratings))

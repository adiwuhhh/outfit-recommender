
from recommender.outfit_recommender import OutfitRecommender
def main():
  recommender = OutfitRecommender("data/outfits.csv")
  print("Recommendations for color='Black', occasion='Casual':")
  print(recommender.recommend(color='Black', occasion='Casual'))
if __name__ == "__main__":
  main()


import numpy as np
import matplotlib.pyplot as plt

def main():

    # Load Data

    Data = np.genfromtxt("IPL dataset final.csv",delimiter=",",dtype=None , encoding='utf-8' , names=True)

    # Basic Information
    print("--------- NUMPY IPL REPORT ANALYSIS ----------")
    print()

    ##############################################
    print("DEMO DATA WITH FIRST FIVE ROWS-------")
    print()
    print(Data[:5])
    print()

    ##############################################
    print("COLUMN NAMES------")
    print()
    for i in Data.dtype.names:
        print(i)
    print()

    ##############################################
    print("NUMBER OF PLAYERS IN DATASET----")
    print()
    print(Data.shape[0])
    print()



    # WORST 5 batsman by Average Strike rate

    top_sr_indices = np.argsort(Data['SR'])[:5]

    top_player = Data[top_sr_indices]
    print("WORST 5 batsman by Average Strike rate")

    print()
    print('Player', "           ", "  ", 'Runs')
    print("________________________________________")
    for player in top_player[['Player','SR','Runs']]:
        for j in player:
            print(j , end= "\t | ")
        print()

    print()

    # Average Player Age

    avg_age = np.mean(Data['AGE'])
    print("AVERAGE AGE OF PLAYRS IS : ",round(avg_age,2))

    # Total RUns By Indian Players
    indian_mask = Data['COUNTRY'] == "IND"
    total_runs_by_indian = np.sum(Data["Runs"][indian_mask])
    print()
    print("TOTAL RUNS BY INDIAN PLAYERS : ",total_runs_by_indian)
    print()

    # Most Expensive Player sold

    max_price_index = np.argmax(Data["SOLD_PRICE"])
    print("HIGHEST PAID PLAYER : ",Data[max_price_index]["Player"], " | ",Data[max_price_index]["SOLD_PRICE"])
    print()

    # Plotting Chart
    import matplotlib.pyplot as plt

    top_100s_indices = np.argsort(Data['100s'])[::-1][:5]
    print("Top 5 Players with Most 100s:\n")
    for i in top_100s_indices:
        player = Data[i]
        print(f"{player['Player']} - {player['100s']} hundreds")


    players = [Data[i]['Player'] for i in top_100s_indices]
    hundreds = [Data[i]['100s'] for i in top_100s_indices]

    plt.barh(players, hundreds, color='purple')
    plt.xlabel("Number of 100s")
    plt.title("Top 5 Players with Most 100s")
    plt.gca().invert_yaxis()  # Highest at the top
    plt.grid(axis='x', linestyle='--', alpha=0.6)
    plt.show()


if __name__ == "__main__":
    main()


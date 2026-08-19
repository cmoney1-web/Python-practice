#compare bids in the dictonary
def find_highest_bidder(bidding_dictionary):  #bidding dictionary is just a temporary name for whatever you pass into the function

    winner = ""  #we dont know who the winner is yet so start with an empty string
    highest_bid = 0  #we havent checked any bids, so the highest bid starts at 0

    for bidder in bidding_dictionary:

        bid_amount = bidding_dictionary[bidder]  #gets the value belonging to the current bidder

        if bid_amount > highest_bid:  #checks if the persons bid is bigger than the highest bid

            highest_bid = bid_amount  #if it is bigger it becomes our new highest bid
            winner = bidder  #save the name of the person that made the bid

    print(f"the winner is {winner} with a bid of ${highest_bid}")


bids = {}  #empty dictionary. #make sure it is outside while loop if it is inside the while loop you will lose the data

continue_bidding = True

while continue_bidding:  #keeps the auction running while there are still more bidders

    #ask for the bidders name
    name = input("please input name: ")

    while True:  #keeps asking for a price until the user enters a valid number
        try:
            price = int(input("please input your price please: "))
            break  #exits this loop if a valid price is inserted
        except ValueError:
            print("please insert a valid price")  #if price is empty or not a number ask again

    bids[name] = price  ##saves data in the dictionary in this format name:price

    should_continue = input("are there any other bidders? Type yes or no: ").lower()

    if should_continue == "no":

        continue_bidding = False  #exits the loop

        find_highest_bidder(bids)

    elif should_continue == "yes":

        print("\n" * 20)
        

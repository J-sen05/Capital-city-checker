# A list of state in Malaysia
states = {"JOHOR" : "Johor Bahru",
         "KEDAH" : "Alor Setar",
         "KELANTAN" : "Kota Bharu",
         "MELAKA" : "Malacca City",
         "NEGERI SEMBILAN" : "Seremban",
         "PAHANG" : "Kuantan",
         "PENANG" : "George Town",
         "PERAK" : "Ipoh",
         "PERLIS" : "Kangar",
         "SELANGOR" : "Shah Alam",
         "TERENGGANU" : "Kuala Terengganu",
         "SABAH" : "Kota Kinabalu",
         "SARAWAK" : "Kuching"}


while True: # To loop the prompt if input is blank
    state = input("What is your state?: ").upper() # To prompt user to enter their state

    if state != "":
        break
    else:
        continue

if states.get(state): #To compare if the state that the user enter match with the key in states dictionary
    print (f"The state  {state} exists and the capital city is {states.get(state)}")
else:
    print (f"The state {state} does not exist")

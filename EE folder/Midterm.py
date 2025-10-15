print("WELCOME TO THE CALIFORNIA POWERGRID SIMUNLATOR")
while True:
    CH1 = input("what section of california do you want to explore? PG&E '1', Thomas Edison '2', SDGE '3', or END '4': ")
    if CH1 == "1":
        NCH2 = input("what city DATA do you want? San Francisco '1', Sacremento '2', Stockton '3': ")
        if NCH2 == "1":
            SF = open('SF.txt', 'r')
            F = SF.readlines()
            for can in F:
                SFlist.append(can.strip())
            
            print(SFlist)
    
        if NCH2 == "2":
            SC = open('SC.txt', 'r')
            C = SC.readlines()
            SClist = []
            for ban in C:
                SClist.append(ban.strip())
            
            print(SClist)
        
        if NCH2 == "3":
            open('ST.txt', 'r')
            T = ST.readlines()
            STlist = []
            for ran in T:
                STlist.append(ran.strip())
            
            print(STlist)
    if CH1 == "2":
        SCH2 = input("what city DATA do you want? Los Angles '1', San Bernardino '2', Ventura '3': ")
        if SCH2 == "1":
            open('LA.txt', 'r')
            l = LA.readlines()
            LAlist = []
            for lib in l:
                LAlist.append(lib.strip())
            
            print(LAlist)
    
        if SCH2 == "2":
            open('SB.txt', 'r')
            B = SB.readlines()
            SBlist = []
            for lid in B:
                SBlist.append(lid.strip())
            
            print(SBlist)
        
        if SCH2 == "3":
            open('VT.txt', 'r')
            V = VT.readlines()
            VTlist = []
            for lik in V:
                VTlist.append(lik.strip())
            
            print(VTlist)
    if CH1 == "3":
        open('SanDiego.txt', 'r')
        i = SanDiego.readlines()
        SDlist = []
        for line in i:
            SDlist.append(line.strip())
            
        print(SDlist)
    if CH1 == "4":
        break
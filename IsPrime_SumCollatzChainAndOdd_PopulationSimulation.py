
# TODO; My functions
# TODO; My functions
#1
#determines if a number is prime
def is_prime(num):
    count = 0
    if (num <= 0):
        return False
    if(num == 1):
        return False
    for i in range(1, num + 1, 1):
        if (num % i == 0):
            count = count + 1 
        else:
            pass
    if (count > 2):
        return False
    else:
        return True


# TODO; My functions
#2.1
#creates a collatz chain and return the sum
def collatz_chain(num):
        if(num <= 0):
            print("Invalid Input")
            return -1
        sumNum = num
        print(num, end = " ")
        while(num != 1):
            if(num % 2 == 0):
                newNum = num // 2
            else:
                newNum = (num * 3) + 1
            sumNum = newNum + sumNum
            print(newNum, end=" ")
            num = newNum
        print()
        return sumNum

#2.2
#sums the odd numbers in a collatz chain
def collatz_chain_skips(num):
        if(num <= 0): 
            print("Invalid Input")
            return -1
        if (num % 2 != 0):
            print(num, end = " ")
            sumNum = num
        else:
            sumNum = 0
        while(num != 1):
            if(num % 2 == 0):
                newNum = num // 2
            else:
                newNum = (num * 3) + 1
            if (newNum % 2 != 0):
                sumNum = newNum + sumNum
                print(newNum, end=" ")
            num = newNum
        print()
        return sumNum

#3
#creates a population model with a certain rate of change and a limited carrying capacity
def nearest_whole_num(num):
    mod = num % 1
    if(mod >= 0.5):
        num = num // 1
        num += 1
    elif(mod < 0.5):
        num = num // 1
    else:
        pass
    return num


    
def population_sim(startingPopulation, rateChange, carryingCapacity):
    hasErrors = False
    if((startingPopulation % 1 != 0) or (startingPopulation < 0)):
        print("Starting population must be a positive, whole number")
        hasErrors = True
    if((rateChange > 1) or (rateChange < 0)):
        print("Rate of change must be between 0.0 and 1.0, inclusive")
        hasErrors = True
    if(((carryingCapacity % 1 != 0) or carryingCapacity < 0)):
        print("Carrying capacity must be a positive, whole number")
        hasErrors = True
    if(hasErrors == True):
        return -1

    solution = 1
    newPopulation = startingPopulation
    step = 1
    while((solution) > 0.01 ):
        startingPopulation = newPopulation
        changeInPopulation= (rateChange * startingPopulation) * (1 - (startingPopulation / carryingCapacity))
        newPopulation = changeInPopulation + startingPopulation
        solution = (newPopulation - startingPopulation) / startingPopulation
        print("Step ",step, end =" ")
        print(nearest_whole_num(startingPopulation), " -> ", nearest_whole_num(newPopulation))
        step += 1
       
    return startingPopulation

def main():
    print(is_prime(14))
    collatz_chain(1)
    collatz_chain_skips(9)
    population_sim(1626.0, 1.6166555354863457, 396.533)
    population_sim(6473.0, 0.4363603931223779, -4983.781)


if __name__ == "__main__":
    main()



# Q2

class Horse:

    def __init__(self, pName, pMaxFenceHeight, pPercentageSuccess):
        self.Name = pName
        self.MaxFenceHeight = pMaxFenceHeight
        self.PercentageSuccess = pPercentageSuccess

    def GetName(self):
        return self.Name

    def GetMaxFenceHeight(self):
        return self.MaxFenceHeight

    def Success(self, Height, Risk):

        # If the fence is higher than the horse's maximum height
        if Height > self.MaxFenceHeight:
            return self.PercentageSuccess * 0.2

        else:

            if Risk == 1:
                return self.PercentageSuccess * 1.0

            elif Risk == 2:
                return self.PercentageSuccess * 0.9

            elif Risk == 3:
                return self.PercentageSuccess * 0.8

            elif Risk == 4:
                return self.PercentageSuccess * 0.7

            elif Risk == 5:
                return self.PercentageSuccess * 0.6


# Part b(i)

Horses = []

Horses.append(Horse("Beauty", 150, 72))
Horses.append(Horse("Jet", 160, 65))

print(Horses[0].GetName())
print(Horses[1].GetName())


# Part c

class Fence:

    def __init__(self, pHeight, pRisk):
        self.Height = pHeight
        self.Risk = pRisk

    def GetHeight(self):
        return self.Height

    def GetRisk(self):
        return self.Risk


# Part c(ii)

Course = []

# Input details for 4 fences
for x in range(0, 4):

    # Validate fence height
    Valid = False

    while Valid == False:

        Height = int(input("Please enter the required height: "))

        if Height >= 70 and Height <= 180:
            Valid = True
        else:
            print("Height must be between 70 and 180.")

    # Validate risk level
    Valid = False

    while Valid == False:

        Risk = int(input("Enter the Risk level from 1-5: "))

        if Risk >= 1 and Risk <= 5:
            Valid = True
        else:
            print("Risk must be between 1 and 5.")

    # Add the fence to the Course array
    Course.append(Fence(Height, Risk))


# Calculate success chance for each horse on each fence
for y in range(0, 2):

    for i in range(0, 4):

        chance = Horses[y].Success(
            Course[i].GetHeight(),
            Course[i].GetRisk()
        )

        print(
            Horses[y].GetName(),
            "Fence", i + 1,
            "Chance of success is:",
            chance,
            "%"
        )


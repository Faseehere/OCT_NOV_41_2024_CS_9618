#Q1: october/november/2024/41
def ReadData():
    Array = []
    try:
        file = open(r"D:\A2_SKL_WORK\ALL CS NOTES\A2\pastpaper\Data.txt", "r")  #adjust this accordingly. add the path of your file.
        data = file.read().split("\n")
        Array = data
        file.close()
        return Array

    except:
        print("File Not Found Error")


def FormatArray(Array_data):
    OutputStr = ""

    for x in range(0, 45):
        OutputStr = OutputStr + Array_data[x] + " "

    return OutputStr


r = ReadData()



def CompareStrings(Data1,Data2):
    count = 0
    while True:
        if Data1[count] > Data2[count]:
            return 1
        elif Data2[count] > Data1[count]:
            return 2
        else:
            count += 1


def Bubble(Array):
    for x in range(0,len(Array)):
        for y in range(x+1,len(Array)):
            if Array[x] > Array[y]:
                Temp = Array[x]
                Array[x] = Array[y]
                Array[y] = Temp
    return Array

Bubble(r)

FA = FormatArray(r)

#example for learning
def WriteData(FA):
    try:
        file = open(r"D:\A2_SKL_WORK\ALL CS NOTES\A2\pastpaper\DataSorted.txt", "w") #adjust this accordingly. add the path of your file.
        file.write(FA)
        file.close()
    except:
        print("File couldnt be found!")
     

WriteData(FA)



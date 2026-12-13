class Seller:
    sellerData = [
        {"id": "sh1", "name": "Alice", "contact": 9876543210, "location": "Hosur"},
        {"id": "sh2", "name": "Jame", "contact": 9876543320,  "location": "Krishnagiri"},
        {"id": "sh3", "name": "priya","contact" :8965231478, "location": "uthangarai"},
        {"id": "sh4", "name": "velu", "contact" :8974561234, "location":"palani"},
        {"id":"sh5" ,"name": "ktk","contact":8974561230,"location":"assam"},
    ]

    def __init__(self):
        self.sellers = {}

    def showSellerList(self):
        return self.sellerData

    def addSeller(self):
        newData = {}
        newData["id"] = "sh" + str(len(self.sellerData) + 1)
        newData["name"] = input('sellerName :')
        newData["contact"]= input('sellercontact :')
        newData["location"] = input('sellerlocation :')
        self.sellerData.append(newData)
        print("seller data added successfully")
        return True

    def updateSeller(self, id, data):
        print(data)
        for seller in self.sellerData :
            if(seller["id"])==id:
                seller.update(data)
                print("seller update sucessfully")
                return True
    
        

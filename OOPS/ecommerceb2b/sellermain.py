from seller import Seller
sellerObj = Seller()


sellerList = sellerObj.showSellerList()

print(sellerList)

# Add SellerData
sellerObj.addSeller()

print(sellerList)

#update seller sh3 and display final list 
sellerObj.updateSeller( "sh3", {"name": "Preity","contact":6541239870, "location": "hosur"})

# display update seller list
print(sellerObj.showSellerList())
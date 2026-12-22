if True:
    print("Hello")

delivery_status = "delivered"
if delivery_status == "delivered":
    print("Your delivery has arrived!")

delivery_status = "in progress"
if delivery_status == "delivered":
    print("Your delivery has arrived!")
else:
    print("Your delivery has not arrived yet ...")

delivery_status = "in progress"
if delivery_status == "delivered":
    print("Your delivery has arrived!")
elif delivery_status == "in progress":
    print("Your delivery is in progress")

delivery_status = "to_prepare"

if delivery_status != "in progress" and delivery_status != "delivered":
    print("The delivery is currently being prepared.")

if delivery_status not in ["in progress", "delivered"]:
    print("The delivery is currently being prepared.")

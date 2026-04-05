resources={
    'water': 300,
    'milk': 200,
    'coffee': 100,
    'money': 0
}
menu={
    "espresso":{
        'water': 50,
        'coffee': 18,
        'milk': 0,
        'money':150
    },
    "latte":{
        'water': 200,
        'milk': 150,
        'coffee':24,
        'money':250
    },
    "cappuccino":{
        'water': 250,
        'milk': 100,
        'coffee':24,
        'money':300
    }
}
class CoffeeMachine:
    def resource_update(self,order):
        for keys,values in resources.items():
            if keys=="money":
                resources[keys]+=menu[order][keys]
            else:
                resources[keys]-=menu[order][keys]
    def check_resources(self,order):
        if(resources["water"]<menu[order]["water"] or resources["milk"]<menu[order]["milk"] or resources["coffee"]<menu[order]["coffee"]):
            print("Sorry! We are out of resources\nYour Money will be funded")
        else:
            print("You need to pay :- ",menu[order]["money"],"rs")
            hunders=int(input("Number of 100rs Notes :- "))
            tens=int(input("Number of 10rs Notes :- "))
            ones=int(input("Number of 1rs coins :- "))
            temp=menu[order]["money"]
            temp= (100*hunders+10*tens+ones)-temp
            print("Your change :- ",temp,"\n\n\t\t\t\t\tENJOY YOUR ",order.upper(),"\n\n")
            self.resource_update(order)
coffee=CoffeeMachine()
while(1):
    order=input("What would you like? (espresso/latte/cappuccino) :- ")
    if order== 'off':
        exit(0)
    elif order=='report':
        for keys,values in resources.items():
            print(keys," : ",values) 
    else:
        coffee.check_resources(order)
from OBD2_CAN import OBD2, cls

bus = OBD2('COM12', 38400)
bus.begin(False, False, False, 6, False)

r = bus.sendRaw("010C")
print(r)

a = input()

del bus
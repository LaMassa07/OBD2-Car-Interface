from OBD2_CAN import OBD2

bus = OBD2('COM12', 38400)
bus.begin(protocol_n=6)



#code


del bus
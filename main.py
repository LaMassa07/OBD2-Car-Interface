from OBD2_CAN import OBD2

bus = OBD2('COM12', 38400)
bus.begin(protocol_n=6)

print("\ngetRPM:")
try:
	print(bus.getRPM())
except Exception as e:
	print(f"Errore: {e}")

print("\ngetSPEED:")
try:
	print(bus.getSPEED())
except Exception as e:
	print(f"Errore: {e}")

print("\ngetTDC:")
try:
	print(bus.getTDC())
except Exception as e:
	print(f"Errore: {e}")

print("\ngetAIR_TEMP:")
try:
	print(bus.getAIR_TEMP())
except Exception as e:
	print(f"Errore: {e}")

print("\ngetMAF:")
try:
	print(bus.getMAF())
except Exception as e:
	print(f"Errore: {e}")

print("\ngetTHROTTLE:")
try:
	print(bus.getTHROTTLE())
except Exception as e:
	print(f"Errore: {e}")

print("\ngetFUEL_PRESSION:")
try:
	print(bus.getFUEL_PRESSION())
except Exception as e:
	print(f"Errore: {e}")

print("\ngetINTAKE_PRESSURE:")
try:
	print(bus.getINTAKE_PRESSURE())
except Exception as e:
	print(f"Errore: {e}")

print("\ngetLOAD:")
try:
	print(bus.getLOAD())
except Exception as e:
	print(f"Errore: {e}")

print("\ngetCOOLANT_TEMP:")
try:
	print(bus.getCOOLANT_TEMP())
except Exception as e:
	print(f"Errore: {e}")

print("\ngetFUEL_STATUS:")
try:
	print(bus.getFUEL_STATUS())
except Exception as e:
	print(f"Errore: {e}")
	
print("\ngetODOMETER:")
try:
	print(bus.getODOMETER())
except Exception as e:
	print(f"Errore: {e}")
	
print("\ngetSTANDARD:")
try:
	print(bus.getSTANDARD())
except Exception as e:
	print(f"Errore: {e}")
	
print("\ngetRUN_TIME:")
try:
	print(bus.getRUN_TIME())
except Exception as e:
	print(f"Errore: {e}")

print("\ngetERRORS:")
try:
	print(bus.getERRORS())
except Exception as e:
	print(f"Errore: {e}")



print(bus.getPIDs())


del bus
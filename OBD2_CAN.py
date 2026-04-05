import serial  # type:ignore
from time import sleep
import re



title1 = """
\033[38;2;0;191;255m
 ██╗ ██╗ ██╗       ██████╗ ██████╗ ██████╗       ██╗██╗    ██████╗  ██████╗ ██████╗ ████████╗
████████╗╚██╗     ██╔═══██╗██╔══██╗██╔══██╗      ██║██║    ██╔══██╗██╔═══██╗██╔══██╗╚══██╔══╝
╚██╔═██╔╝ ╚██╗    ██║   ██║██████╔╝██║  ██║█████╗██║██║    ██████╔╝██║   ██║██████╔╝   ██║   
████████╗ ██╔╝    ██║   ██║██╔══██╗██║  ██║╚════╝██║██║    ██╔═══╝ ██║   ██║██╔══██╗   ██║   
╚██╔═██╔╝██╔╝     ╚██████╔╝██████╔╝██████╔╝      ██║██║    ██║     ╚██████╔╝██║  ██║   ██║   
 ╚═╝ ╚═╝ ╚═╝       ╚═════╝ ╚═════╝ ╚═════╝       ╚═╝╚═╝    ╚═╝      ╚═════╝ ╚═╝  ╚═╝   ╚═╝   \033[0m
INIZIALIZZAZIONE PORTA OBD...\n
"""

title2 = """
\033[38;2;0;191;255m
 ██╗ ██╗  ██████╗ █████╗ ██████╗ ██╗      
████████╗██╔════╝██╔══██╗██╔══██╗╚██╗     
╚██╔═██╔╝██║     ███████║██████╔╝ ╚██╗    
████████╗██║     ██╔══██║██╔══██╗ ██╔╝    
╚██╔═██╔╝╚██████╗██║  ██║██║  ██║██╔╝     
 ╚═╝ ╚═╝  ╚═════╝╚═╝  ╚═╝╚═╝  ╚═╝╚═╝      \033[0m                 
"""

def cls():
    print("\033c", end="")

fuel_system_status_description = {
    0:	"The motor is off",
    1:	"Open loop due to insufficient engine temperature",
    2:	"Closed loop, using oxygen sensor feedback to determine fuel mix",
    4:	"Open loop due to engine load OR fuel cut due to deceleration",
    8:	"Open loop due to system failure",
    16: "Closed loop, using at least one oxygen sensor but there is a fault in the feedback system"
}

standards_OBD = {
    1:	"OBD-II as defined by the CARB",
    2:	"OBD as defined by the EPA",
    3:	"OBD and OBD-II",
    4:	"OBD-I",
    5:	"Not OBD compliant",
    6:	"EOBD (Europe)",
    7:	"EOBD and OBD-II",
    8:	"EOBD and OBD",
    9:	"EOBD, OBD and OBD II",
    10:	"JOBD (Japan)",
    11:	"JOBD and OBD II",
    12:	"JOBD and EOBD",
    13:	"JOBD, EOBD, and OBD II",
    14:	"OBD, EOBD, and KOBD",
    15:	"OBD, OBD II, EOBD, and KOBD",
    16:	"Reserved",
    17:	"Engine Manufacturer Diagnostics (EMD)",
    18:	"Engine Manufacturer Diagnostics Enhanced (EMD+)",
    19:	"Heavy Duty On-Board Diagnostics (Child/Partial) (HD OBD-C)",
    20:	"Heavy Duty On-Board Diagnostics (HD OBD)",
    21:	"World Wide Harmonized OBD (WWH OBD)",
    22:	"Reserved",
    23:	"Heavy Duty Euro OBD Stage I without NOx control (HD EOBD-I)",
    24:	"Heavy Duty Euro OBD Stage I with NOx control (HD EOBD-I N)",
    25:	"Heavy Duty Euro OBD Stage II without NOx control (HD EOBD-II)",
    26:	"Heavy Duty Euro OBD Stage II with NOx control (HD EOBD-II N)",
    27:	"Heavy Duty ZEV",
    28:	"Brazil OBD Phase 1 (OBDBr-1)",
    29:	"Brazil OBD Phase 2 (OBDBr-2)",
    30:	"Korean OBD (KOBD)",
    31:	"India OBD I (IOBD I)",
    32:	"India OBD II (IOBD II)",
    33:	"Heavy Duty Euro OBD Stage VI (HD EOBD-IV)",
    34:	"OBD, OBD-II, and HD OBD",
    35:	"Brazil OBD Phase 3 (OBDBr-3)"
}

dtc_codes = {
    "00": 'P', #Powertrain
    "01": 'C', #Chassis
    "10": 'B', #Body
    "11": 'U' #Network
}



class OBD2:
    #com tra '', baud come int
    def __init__(self, com, baud): 
        self.ser = serial.Serial(com, baudrate=baud, timeout=1)

    #sendRaw: invia il codice richiesto e returna l'output grezzo
    def sendRaw(self, cmd):
        self.ser.write((cmd + '\r').encode())  # <-- usare self.ser
        sleep(0.2)
        resp = self.ser.read_all().decode(errors='ignore')
        return resp
    
    #stare attenti
    def sendATRaw(self, cmd):
        cmd = "AT"+cmd
        self.ser.write((cmd + '\r').encode())  # <-- usare self.ser
        sleep(0.2)
        resp = self.ser.read_all().decode(errors='ignore')
        return resp
    
    #begin
    def begin(self, echo = False, spaces = False, header = False, protocol_n = 0, speed = False):
        cls()
        print(title1)

        #device description
        print("device: ", end='')
        print(self.sendRaw("AT@1"))

        # reset ELM327 e versione
        v = self.sendRaw("ATZ") 
        match = re.search(r"ELM327 v([0-9]+\.[0-9a-zA-Z]+)", v)
        if match:
            version = match.group(1)
            print("Versione ELM327:", version)
        else:
            print("Versione non trovata")

        #echo 
        if echo:
            self.sendRaw("ATE1")
            print("ECHO: on, ", end='')
        else:
            self.sendRaw("ATE0")
            print("ECHO: off, ", end='')

        #spaces
        if spaces:
            self.sendRaw("ATS1")
            print("SPACES: on, ", end='')
        else:
            self.sendRaw("ATS0")
            print("SPACES: off, ", end='')

        #header
        if header:
            self.sendRaw("ATH1")
            print("HEADER: on, ", end='')
        else:
            self.sendRaw("ATH0")
            print("HEADER: off, ", end='')

        #consenti messaggi lunghi
        self.sendRaw("AL")

        #protocol
        p = "ATSP"+str(protocol_n)
        self.sendRaw(p)
        print(f"PROTOCOL: {protocol_n}, ")
        
        #speed settings
        if speed:
            self.sendRaw("ATAT2")
            self.sendRaw("ST0A")

        print()
        _ = input("premi invio per continuare...")

        cls()
        print(title2)

    #PIDs disponibili
    def getPIDs(self):
        for i in range(7):
            cmd = "01" + hex(32*i)[2:].zfill(2)
            r = self.sendRaw(cmd)
            if len(r) < 12:
                print(f"Risposta non valida per comando {cmd}: {r}")
                continue

            ABCD = r[4:12]
            num = int(ABCD, 16)
            bin_value = bin(num)[2:].zfill(len(ABCD)*4)

            for j in range(1, 33):
                if j > 200:
                    break
                print(f"PID {hex(j*i)}: {'✅' if bin_value[j-1] == '1' else '❌'}")

    #stored errors
    def getERRORS(self):
        r = self.sendRaw("03")
        A = r[2:4]

        num = int(A, 16)
        bin_value = bin(num)[2:].zfill(len(A)*4)

        code = dtc_codes[bin_value[0:2]]
        n1 = bin_value[2:4]

        s = code + n1 + r[4:]
        return s




    #OTTENERE PARAMETRI (PER ORA FUNZIONA SOLO CON IL begin() DEFAULT)
    #rpm
    def getRPM(self):
        r = self.sendRaw("010C")
        A = int(r[4:6], 16)
        B = int(r[6:8], 16)
        rpm = ((256*A) + B)/4
        return str(rpm) + "rpm"
    
    #speed
    def getSPEED(self):
        r = self.sendRaw("010C")
        A = int(r[4:6], 16)
        speed = A
        return str(speed) + "km/h"
    
    #timing advance
    def getTDC(self):
        r = self.sendRaw("010C")
        A = int(r[4:6], 16)
        ta = (A/2)-64
        return str(ta) + "° before TDC"
    
    #intake air temperature
    def getAIR_TEMP(self):
        r = self.sendRaw("010C")
        A = int(r[4:6], 16)
        iat = A-40
        return str(iat) + "°C"
    
    #mass air flow rate
    def getMAF(self):
        r = self.sendRaw("010C")
        A = int(r[4:6], 16)
        B = int(r[6:8], 16)
        maf = ((256*A)+B)/100
        return str(maf) + "g/s"
    
    #throttle position
    def getTHROTTLE(self):
        r = self.sendRaw("010C")
        A = int(r[4:6], 16)
        tp = (A*100)/255
        return str(tp) + "%"
    
    #fuel pression
    def getFUEL_PRESSION(self):
        r = self.sendRaw("010C")
        A = int(r[4:6], 16)
        p = 3*A
        return str(p) + "kPa"
    
    #intake manifold absolute pressure
    def getINTAKE_PRESSURE(self):
        r = self.sendRaw("010C")
        A = int(r[4:6], 16)
        p = A
        return str(p) + "kPa"
    
    #calculated engine load
    def getLOAD(self):
        r = self.sendRaw("010C")
        A = int(r[4:6], 16)
        l = (A*100)/255
        return str(l) + "%"
    
    #engine coolant temperature
    def getCOOLANT_TEMP(self):
        r = self.sendRaw("010C")
        A = int(r[4:6], 16)
        t = A-40
        return str(t) + "°C"
    
    #fuel system status
    def getFUEL_STATUS(self):
        r = self.sendRaw("010C")
        A = int(r[4:6], 16)
        if A in fuel_system_status_description:
            return fuel_system_status_description[A]
        else:
            return "errore con il FUEL_SYSTEM_STATUS!"

    #odometer
    def getODOMETER(self):
        r = self.sendRaw("01A6")
        A = int(r[4:6], 16)
        B = int(r[6:8], 16)
        C = int(r[8:10], 16)
        D = int(r[10:12], 16)
        o = ((A * pow(2, 24)) + (B * pow(2, 16)) + (C * pow(2, 8)) + D)/10
        return str(o) + "km"

    #standard OBD
    def getSTANDARD(self):
        r = self.sendRaw("011C")
        A = int(r[4:6], 16)
        if A in standards_OBD:
            s = standards_OBD[A]
        else:
            s = "not available"
        return s
    
    #run time since engine start
    def getRUN_TIME(self):
        r = self.sendRaw("011F")
        A = int(r[4:6], 16)
        B = int(r[6:8], 16)
        rt = (256 * A)+B
        return str(rt) + "s"


    #distruttore
    def __del__(self):
        if self.ser and self.ser.is_open:
            self.ser.close()
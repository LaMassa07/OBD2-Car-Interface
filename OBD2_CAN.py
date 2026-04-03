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
    
    #FUNZIONI PER INIZIALIZZARE
    #begin
    def begin(self, echo = False, spaces = False, header = False, protocol_n = 0, speed = False):
        cls()
        print(title1)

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
    

    #distruttore
    def __del__(self):
        if self.ser and self.ser.is_open:
            self.ser.close()
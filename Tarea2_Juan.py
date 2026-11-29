# Control de Temperatura en Autoclave de Alimentos (Sensor MAX31855) 

temperatura = int(input("Ingrese la temperatura del sensor: "))
sistema_activo = True

while sistema_activo: 
    if temperatura < 115:
        print("Estado: Calentando autoclave") 
        temperatura += 2
        
    elif temperatura >= 115 and temperatura <= 121: 
        print("Estado: Fase estable de esterilización") 
        temperatura += 1 
    
    elif temperatura > 121 and temperatura <= 131: 
        print("Estado: Enfriamiento activo") 
        temperatura -= 3
        
    else:
        print("ALERTA CRÍTICA: Parada de emergencia") 
        sistema_activo = False
        

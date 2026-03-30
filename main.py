import serial
from serial.tools.list_ports import comports

def get_data():
    for port in  comports():
        print(port.hwid)
        print(port.device)
        print(port.serial_number)
        print(port.description)
        air_data = dict()
        air_data_receiving = False
        arduino = serial.Serial(port=port.device, baudrate=9600)
        while arduino.readable():
            arduino_data = arduino.readline().decode().strip()
            if len(arduino_data) > 0:
                print("Received: ", arduino_data)
            if air_data_receiving:
                air_data_rec = arduino_data.split(':')
                if len(air_data_rec) > 1:
                    air_data.update({air_data_rec[0]: air_data_rec[1]})
            if "START" in arduino_data:
                air_data_receiving = True
                air_data.clear()
            if "END" in arduino_data:
                air_data_receiving = False
                print(air_data)
        arduino.close()


if __name__ == '__main__':
    get_data()

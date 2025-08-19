from ctypes import BigEndianStructure, c_uint16, c_uint8
from struct import *

vendor_ID = 0x1209
product_ID = 0x0001
timeout = 10000 # ms
EP_write_number = 1

max_DAC_value = int ((2 ** 16) - 1)
reference_DAC_voltage = 2.5 # V
max_current = 500 # mA
max_ADC_value = (2 ** 12) - 1
reference_ADC_voltage = 3.3 # V

class YIG_driver_control (BigEndianStructure):
    _pack_ = 1
    _fields_ = [
        ('header', c_uint8), 
        ('DAC_1_value', c_uint16),
        ('DAC_2_value', c_uint16)
    ]
    def __init__ (self):
        self.header = 0
        self.DAC_1_value = 0
        self.DAC_2_value = 0

def send_to_device (DAC_1_value, DAC_2_value, write_to_flash, output_enabled, dev):
    header = 0b0
    if write_to_flash == True:
        header |= 0b10
    if output_enabled == True:
        header |= 0b01
    
    control_structure = YIG_driver_control ()
    control_structure.header = header
    control_structure.DAC_1_value = DAC_1_value
    control_structure.DAC_2_value = DAC_2_value
    
    control_array = bytes (control_structure)

    if dev is None:
        print ('ERROR: failed to find device')
        return -1
    else:
        TX_length = dev.write (EP_write_number, control_array, timeout = timeout) # send package with settings to device
        if TX_length != len (control_array):
            print (f'WARNING: failed to send command, wrong length of transmitted package: TX_length = {TX_length} instead of {len (control_array)}')
            return -2
        else:
            return 0

def device_feedback (dev):
    if dev is None:
        print ('ERROR: failed to find device')
        return -1
    else:
        feedback_request_control_structure = YIG_driver_control ()
        feedback_request_control_structure.header = 0b100
        feedback_request_control_array = bytes (feedback_request_control_structure)
        # send feedback request
        TX_length = dev.write (EP_write_number, feedback_request_control_array, timeout = timeout)
        if TX_length != len (feedback_request_control_array):
            print (f'WARNING: failed to send command, wrong length of transmitted package: TX_length = {TX_length} instead of {len (feedback_request_control_array)}')
            return -2
        else:
            # read feedback response
            feedback_bytes = bytes (dev.read (EP_write_number | (1 << 7), 64, timeout = 1000))
            try:
                feedback_variables = unpack ('HHHHHHB', feedback_bytes)
                # feedback_variables structure: (ADC_1, ADC_2, DAC_1_setting, DAC_2_setting, DAC_1_flash, DAC_2_flash, status_byte)
                return feedback_variables
            except:
                return -3
        
def measured_current (ADC_value):
    return max_current * (ADC_value / max_ADC_value) * (reference_ADC_voltage / reference_DAC_voltage)

    
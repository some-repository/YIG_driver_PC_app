import sys
from PySide6.QtWidgets import QApplication, QWidget
from PySide6.QtCore import QTimer
from struct import *
import usb.core
import YIG_driver
from ui_form import Ui_Widget # ui_form was created in QtCreator

polling_interval = 100 # ms

class main_window (QWidget):
    def __init__ (self):
        super ().__init__ ()
        self.UI = Ui_Widget ()
        self.UI.setupUi (self)

        # Set properties of current spinboxes
        current_step = YIG_driver.max_current / YIG_driver.max_DAC_value
        self.UI.current_1_spinbox.setSingleStep (current_step)
        self.UI.current_2_spinbox.setSingleStep (current_step)
        self.UI.current_1_spinbox.setKeyboardTracking (False)
        self.UI.current_2_spinbox.setKeyboardTracking (False)
        # Local variables
        self.DAC_1_value = 0
        self.DAC_2_value = 0
        self.dev = None
        # Attach event handlers for buttons
        self.UI.connect_button.clicked.connect (self.connect_button_handler)
        self.UI.write_to_flash_button.clicked.connect (self.write_to_flash_button_handler)
        self.UI.enable_output_checkbox.toggled.connect (self.enable_output_checkbox_handler)
        # Attach event handlers for spinboxes
        self.UI.current_1_spinbox.valueChanged.connect (self.current_1_spinbox_handler)
        self.UI.current_2_spinbox.valueChanged.connect (self.current_2_spinbox_handler)
        self.UI.DAC_1_spinbox.valueChanged.connect (self.DAC_1_spinbox_handler)
        self.UI.DAC_2_spinbox.valueChanged.connect (self.DAC_2_spinbox_handler)

    def connect_button_handler (self):
        # Check if device object already exists
        if self.dev is not None:
            # Check if device can be still accessed using existing device object 
            try:
                feedback = YIG_driver.device_feedback (self.dev)
            # If device is not accessible (for example in case of reconnection), try to find it
            except:
                self.dev = usb.core.find (idVendor = YIG_driver.vendor_ID, idProduct = YIG_driver.product_ID)
        # Try to find device if device object is not present
        else:
            self.dev = usb.core.find (idVendor = YIG_driver.vendor_ID, idProduct = YIG_driver.product_ID)

        if self.dev is None:
            self.UI.text_output.insertPlainText ('ERROR: failed to find device\n')
        else:
            feedback = YIG_driver.device_feedback (self.dev)
            if (type (feedback) is tuple) and (len (feedback) == 7):
                self.UI.text_output.insertPlainText ('Connected to device\n')
                (ADC_1, ADC_2, DAC_1_setting, DAC_2_setting, DAC_1_flash, DAC_2_flash, status_byte) = feedback
                output_state = status_byte & 0b1
                #print (f"first feedback received, output_state = {output_state}")
                self.DAC_1_value = DAC_1_flash
                self.DAC_2_value = DAC_2_flash
                # Set device's DAC values according to the values from device's flash and disable output
                result = YIG_driver.send_to_device (self.DAC_1_value, self.DAC_2_value, True, False, self.dev)
                #print ("first command sent")
                if result != 0:
                    self.UI.text_output.insertPlainText ('Failed to send command to device\n')

                # Uncheck enable output checkbox
                self.UI.enable_output_checkbox.setChecked (False)
                self.old_output_state = 0
                # Set values in spinboxes according to the values stored in device's flash
                self.UI.DAC_1_spinbox.setValue (self.DAC_1_value)
                self.UI.DAC_2_spinbox.setValue (self.DAC_2_value)
                self.UI.current_1_spinbox.setValue ((self.DAC_1_value / YIG_driver.max_DAC_value) * YIG_driver.max_current)
                self.UI.current_2_spinbox.setValue ((self.DAC_2_value / YIG_driver.max_DAC_value) * YIG_driver.max_current)
                # Send feedback requests and recive feedback periodically
                self.polling_timer = QTimer ()
                self.polling_timer.setSingleShot (True)
                self.polling_timer.setInterval (polling_interval)
                self.polling_timer.timeout.connect (self.poll_device)
                self.polling_timer.start ()
            elif feedback == -2:
                self.UI.text_output.insertPlainText ('WARNING: failed to send feedback request to device\n')
            else:
                self.UI.text_output.insertPlainText ('WARNING: device returned wrong data\n')

    def poll_device (self):
        if self.dev is None:
            self.UI.text_output.insertPlainText ('ERROR: device is not connected\n')
        else:
            try:
                feedback = YIG_driver.device_feedback (self.dev)
                if (type (feedback) is tuple) and (len (feedback) == 7):
                    (ADC_1, ADC_2, DAC_1_setting, DAC_2_setting, DAC_1_flash, DAC_2_flash, status_byte) = feedback
                    # Set values of the measured current indicators
                    self.UI.measured_current_1.setText (f"{YIG_driver.measured_current (ADC_1) : 6.3f} mA")
                    self.UI.measured_current_2.setText (f"{YIG_driver.measured_current (ADC_2) : 6.3f} mA")
                    # Set value of the additional power supply availability indicator
                    if status_byte & 0b10 != 0:
                        self.UI.external_power_indicator.setText ("Additional power supply is available")
                    else:
                        self.UI.external_power_indicator.setText ("Additional power supply is NOT available")
                    
                    # Set enable output checkbox state according to the actual output state
                    # (output can be enabled or disabled by physical button too)
                    output_state = status_byte & 0b1
                    #print (f"output_state = {output_state}, old_output_state = {self.old_output_state}")
                    # Check if output state has changed
                    if output_state != self.old_output_state:
                        self.UI.enable_output_checkbox.setChecked (bool (output_state))
                        #print (f"checkbox = {output_state}")
                    self.old_output_state = output_state
                    # Wait for polling_interval ms and poll device again
                    self.polling_timer.start ()
                elif feedback == -2:
                    self.UI.text_output.insertPlainText ('WARNING: failed to send feedback request to device\n')
                else:
                    self.UI.text_output.insertPlainText ('WARNING: device returned wrong data\n')
            except:
                self.UI.text_output.insertPlainText ('WARNING: device is not accessible, try to reconnect it\n')

    def write_to_flash_button_handler (self):
        if self.dev is None:
            self.UI.text_output.insertPlainText ('ERROR: device is not connected\n')
        else:
            self.DAC_1_value = self.UI.DAC_1_spinbox.value ()
            self.DAC_2_value = self.UI.DAC_2_spinbox.value ()
            result = YIG_driver.send_to_device (self.DAC_1_value, self.DAC_2_value, True, self.UI.enable_output_checkbox.isChecked (), self.dev)
            if result != 0:
                self.UI.text_output.insertPlainText ('Failed to send command to device\n')

    def enable_output_checkbox_handler (self):
        if self.dev is None:
            self.UI.text_output.insertPlainText ('ERROR: device is not connected\n')
        else:
            result = YIG_driver.send_to_device (self.DAC_1_value, self.DAC_2_value, False, self.UI.enable_output_checkbox.isChecked (), self.dev)
            if result != 0:
                self.UI.text_output.insertPlainText ('Failed to send command to device\n')

    def current_1_spinbox_handler (self):
        DAC_value = round ((self.UI.current_1_spinbox.value () / YIG_driver.max_current) * YIG_driver.max_DAC_value)
        self.UI.DAC_1_spinbox.setValue (DAC_value)
        self.UI.current_1_spinbox.setValue ((DAC_value / YIG_driver.max_DAC_value) * YIG_driver.max_current)

    def current_2_spinbox_handler (self):
        DAC_value = round ((self.UI.current_2_spinbox.value () / YIG_driver.max_current) * YIG_driver.max_DAC_value)
        self.UI.DAC_2_spinbox.setValue (DAC_value)
        self.UI.current_2_spinbox.setValue ((DAC_value / YIG_driver.max_DAC_value) * YIG_driver.max_current)

    def DAC_1_spinbox_handler (self):
        DAC_value = self.UI.DAC_1_spinbox.value ()
        self.UI.current_1_spinbox.setValue ((DAC_value / YIG_driver.max_DAC_value) * YIG_driver.max_current)

    def DAC_2_spinbox_handler (self):
        DAC_value = self.UI.DAC_2_spinbox.value ()
        self.UI.current_2_spinbox.setValue ((DAC_value / YIG_driver.max_DAC_value) * YIG_driver.max_current)

if __name__ == "__main__":
    app = QApplication (sys.argv)
    widget = main_window ()
    widget.show ()
    sys.exit (app.exec ())
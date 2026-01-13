from ipywidgets import interactive_output, Layout, IntSlider, Button, HBox, VBox, Label, Output
#from spikegen_tools import recording_reponse
import dynapse1utils as ut
from dynapse1constants import *

bias_slider_style = {'description_width': 'initial'}
label_style = {'font_weight' : 'bold'}
grid_gap='10px 70px'

def make_bias_slider():
    bias_slider = IntSlider(
        value=0,
        min=0,
        max=24e+08,
        step=1,
        description='Bias:',
        disabled=False,
        continuous_update=False, 
        orientation='horizontal',
        readout=True,
        readout_format='d'
    )
    
    
def make_interactive_bias_slider(model, chip_id, core_id, bias_tag):
    bias_name = BIAS_NAMES[BIAS_TAGS_LOOKUP[bias_tag]]
    bias_value = int(ut._get_bias(model, chip_id, core_id, bias_name, 'index'))
    bias_value_tuple = ut._bias_as_tuple(bias_value, 'index')
    bias_label = Label(f"C{chip_id}c{core_id}: " + BIAS_NAMES_SHORT[BIAS_TAGS_LOOKUP[bias_tag]],
                       layout=Layout(width='140px'))
    slider_handle = IntSlider(description='',
                              style=bias_slider_style,
                              min=0,
                              max=1811,
                              value=bias_value,
                              layout=Layout(width='300px'))
    tuple_label = Label(f"({bias_value_tuple[0]},{bias_value_tuple[1]})")
    
    def update_tuple_bias(new_value):
        coarse, fine = ut._bias_as_tuple(new_value['new'], 'index')
        tuple_label.value = f'({coarse},{fine})'
    
    slider_handle.observe(update_tuple_bias, names='value')
    
    slider_bind = interactive_output(lambda x: ut._set_bias(model, chip_id, core_id, bias_name, x, 'index'), {'x':slider_handle})
    return HBox([bias_label, slider_handle, tuple_label], layout=Layout(display='flex', align_items="center")) #, slider_bind
    
def make_parameter_slider_box(model, parameter_list : list, header_label='Parameter block'):
    slider_widgets = []
    #interactive_binders = []
    for parameter_tag in parameter_list:
        chip_id = int(parameter_tag.split(':')[0].split("C")[1].split('c')[0].strip())
        core_id = int(parameter_tag.split(':')[0].split("c")[1].strip())
        bias_tag = parameter_tag.split(':')[1]
        
        if bias_tag in BIAS_TAGS:
            slider_widgets.append(make_interactive_bias_slider(model, chip_id, core_id, bias_tag))
    
    header_label_widget = Label(header_label, style=label_style)
    return VBox([header_label_widget] + slider_widgets)

#def make_widget_

def make_function_button(function, text_label):
    button = Button(description=text_label, style=label_style)
    button.on_click(function)
    return button
    
    
    
# # Gui Styling
# style = {'description_width': 'initial'}
# style_labels = {'font_weight' : 'bold'}


# # WTA_Gui setup
# sfa_label1 = Label('SFA demo setup', style=style_labels)

# sfa_label2 = Label('Main neuron parameters', style=style_labels)

# sfa_label3 = Label('Adaptation parameters', style=style_labels)


# # Create button to open the full bias slider window (if needed)
# def show_full_sliders_gui(b):
#     run_threaded_gui(model)
    
# button_show_bias_gui = Button(description='Full biases window', style=style_labels)
# button_show_bias_gui.on_click(show_full_sliders_gui)

# # Create button to send a regular rate pulse to demonstrate adaptation

# def single_pulse(b):
#     TG_SFA.set_regular_bump_input(0.5, sigma=10, amplitude=100)
#     sleep(0.5)
#     TG_SFA.regular_spike_gen.stop()
    
# button_single_pulse = Button(description='One 100 Hz Pulse (0.5s)', style=style_labels)
# button_single_pulse.on_click(single_pulse)

# def regular_input_on(b):
#     TG_SFA.set_regular_bump_input(0.5, sigma=10, amplitude=100)
    
# button_constant_input = Button(description='100 Hz constant input', style=style_labels)
# button_constant_input.on_click(regular_input_on)

# def ten_pulses(b):
#     for _ in range(10):
#         single_pulse(b)
#         sleep(1)
    
# button_ten_pulses = Button(description='10 pulses (100Hz, 0.5s)', style=style_labels)
# button_ten_pulses.on_click(ten_pulses)

# def record_single_response(b):
#     #from IPython.display import clear_output
#     #clear_output(wait=True)
#     #%matplotlib notebook
#     recording_reponse(TG_SFA.sink_node, TG_SFA.regular_spike_gen, TG_SFA.exc_size)
#     plt.show()
    
# button_adaptation_plot = Button(description='Plot pulse response', style=style_labels)
# button_adaptation_plot.on_click(record_single_response)

# # Input to Exc weight (NMDA)
# sfa_inp_bias = ut.get_nmda_weight(model, sfa_chip_id, sfa_core_id, 'index') # get the loaded value to the slider
# sfa_slider1 = IntSlider(description='Inp->E (NMDA)', style=style, min=0, max=1811, value=sfa_inp_bias)
# sfa_inp_wgt_slider = interactive_output(lambda x: ut.set_nmda_weight(model, sfa_chip_id, sfa_core_id, x, 'index'), {'x':sfa_slider1})
# # DC input bias
# sfa_neuron_dc_bias = ut.get_neuron_dc(model, sfa_chip_id, sfa_core_id, 'index') # get the loaded value to the slider
# sfa_slider2 = IntSlider(description='Core DC input', style=style, min=0, max=1811, value=sfa_neuron_dc_bias)
# sfa_ee_wgt_slider = interactive_output(lambda x: ut.set_neuron_dc(model, sfa_chip_id, sfa_core_id, x, 'index'), {'x':sfa_slider2})
# # Tau 1 bias
# sfa_tau1_bias = ut.get_neuron_tau1(model, sfa_chip_id, sfa_core_id, 'index') # get the loaded value to the slider
# sfa_slider3 = IntSlider(description='Tau 1', style=style, min=0, max=1811, value=sfa_tau1_bias)
# sfa_ie_wgt_slider = interactive_output(lambda x: ut.set_neuron_tau1(model, sfa_chip_id, sfa_core_id, x, 'index'), {'x':sfa_slider3})
# # Refractory period bias
# sfa_rfr_bias = ut.get_neuron_refractory_period(model, sfa_chip_id, sfa_core_id, 'index') # get the loaded value to the slider
# sfa_slider4 = IntSlider(description='Refractory period', style=style, min=0, max=1811, value=sfa_rfr_bias)
# sfa_ie_wgt_slider = interactive_output(lambda x: ut.set_neuron_refractory_period(model, sfa_chip_id, sfa_core_id, x, 'index'), {'x':sfa_slider4})
# # Neuron gain bias
# sfa_gain_bias = ut.get_neuron_gain(model, sfa_chip_id, sfa_core_id, 'index') # get the loaded value to the slider
# sfa_slider5 = IntSlider(description='Neuron gain', style=style, min=0, max=1811, value=sfa_gain_bias)
# sfa_ie_wgt_slider = interactive_output(lambda x: ut.set_neuron_gain(model, sfa_chip_id, sfa_core_id, x, 'index'), {'x':sfa_slider5})


# # Adaptation weight
# sfa_ahp_wgt_bias = ut.get_neuron_adaptation_weight(model, sfa_chip_id, sfa_core_id, 'index') # get the loaded value to the slider
# sfa_slider6 = IntSlider(description='SFA weight', style=style, min=0, max=1811, value=sfa_ahp_wgt_bias)
# sfa_ie_wgt_slider = interactive_output(lambda x: ut.set_neuron_adaptation_weight(model, sfa_chip_id, sfa_core_id, x, 'index'), {'x':sfa_slider6})
# # Adaptation tau
# sfa_ahp_tau_bias = ut.get_neuron_adaptation_tau(model, sfa_chip_id, sfa_core_id, 'index') # get the loaded value to the slider
# sfa_slider7 = IntSlider(description='SFA tau', style=style, min=0, max=1811, value=sfa_ahp_tau_bias)
# sfa_ie_tau_slider = interactive_output(lambda x: ut.set_neuron_adaptation_tau(model, sfa_chip_id, sfa_core_id, x, 'index'), {'x':sfa_slider7})
# # Adaptation weight
# sfa_ahp_gain_bias = ut.get_neuron_adaptation_gain(model, sfa_chip_id, sfa_core_id, 'index') # get the loaded value to the slider
# sfa_slider8 = IntSlider(description='SFA gain', style=style, min=0, max=1811, value=sfa_ahp_gain_bias)
# sfa_ie_gain_slider = interactive_output(lambda x: ut.set_neuron_adaptation_gain(model, sfa_chip_id, sfa_core_id, x, 'index'), {'x':sfa_slider8})


# SFA_label_box = VBox([sfa_label1, button_show_bias_gui, button_single_pulse, button_constant_input, button_ten_pulses])
# SFA_main_biases_box = VBox([sfa_label2, sfa_slider1, sfa_slider2, sfa_slider3, sfa_slider4, sfa_slider5])
# SFA_sfa_biases_box = VBox([sfa_label3, sfa_slider6, sfa_slider7, sfa_slider8, button_adaptation_plot])

# HBox([SFA_label_box, SFA_main_biases_box, SFA_sfa_biases_box], layout=Layout(grid_gap='10px 70px'))
import numpy as np
import tkinter as tk

real_spacing = 5
imag_spacing = 4
real_low_bound=-2.5
real_up_bound=1.5
imag_low_bound=-1.5j
imag_up_bound=1.5j

x_coord_ar=np.array(np.linspace(real_low_bound,real_up_bound, real_spacing), dtype=complex)
y_coord_ar=np.array(np.linspace(imag_up_bound,imag_low_bound, imag_spacing), dtype=complex)

xy_ar=y_coord_ar[:,None] + x_coord_ar[None,:]

print(xy_ar)
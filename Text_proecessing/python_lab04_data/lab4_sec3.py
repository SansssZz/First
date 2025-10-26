from matplotlib import pyplot as plt
def load_signal(filename):
    infile=open(""+filename,"r")
    t_values = []
    v_values = []
    for line in infile:
        val=line.split()
        t=float(val[0])
        v=float(val[1])
        t_values.append(t)
        v_values.append(v)
    return t_values,v_values

def moving_average(signal, window_size):
    averaged_signal = []
    half_window = window_size // 2
    signal_length = len(signal)

    for i in range(signal_length):
        window_start = max(0, i - half_window)
        window_end = min(signal_length, i + half_window + 1)
        window = signal[window_start:window_end]
        window_average = sum(window) / len(window)
        averaged_signal.append(window_average)

    return averaged_signal
t_values, v_values = load_signal(r"Text_proecessing\python_lab04_data\noisy_signal.txt")
plt.plot(t_values, v_values)
plt.show()
smoothed_v_values = moving_average(v_values, 20)
plt.plot(t_values, smoothed_v_values)
plt.show()
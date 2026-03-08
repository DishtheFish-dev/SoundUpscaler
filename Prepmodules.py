# my lovely constants module works surprisingly well here - being a kotlin developer really leaves a mark on you huh
# my old self would be horrified that there's a separate python file for constants but hey it works and its not a complete anarchy of strings
# so who really gives a shit

import os
import subprocess
import tkinter as tk
from textcontainer import *
from tkinter import simpledialog, messagebox

# this is the most useless function ive ever written but it looks pretty so im keeping it
# to the idiot that decides to leak this code - congratulations you found the useless function

def start():
    bigmsg=open(TERMINAL_MSG,"r").read()
    print(bigmsg)

# I wish there was a better way to do this but alas subprocess is all I have
# also virtualenv is required for this to work - make sure to pip install virtualenv beforehand
# and also what the hell python why do you have different venv commands for different oses
# and why is it so broken on windows
# also why is it so hard to find documentation on this
# also why does everyone use conda instead of venv
# also why does conda work better than venv
# also why am I even bothering with venv when conda is so much better
# also why am I still writing comments instead of code
# also why do I have so many questions
# also why am I like this
# also why
# this is just sad I should get on with coding now

# see this is why linux is lovely

def Linuxinstalldependencies_venv(venv_path, torchcuda="none", torchrocm="none"):
    torchcuda = tk_nvidia_prompt()
    torchrocm = tk_rocm_prompt()
    if torchcuda.lower() != "none" and torchrocm.lower() != "none":
        temp = simpledialog.askstring("You cannot have both", "You lucky duck seem to have both an NVIDIA and AMD GPU - \nplease choose which one you want to use for PyTorch installation (nvidia/amd, default nvidia): ")
        if temp.lower() == "nvidia":
            torchrocm = "none"
        elif temp.lower() == "amd":
            torchcuda = "none"
        elif temp.lower() == None:
            torchrocm = "none"

    subprocess.run(["python", "-m", "venv", venv_path])
    subprocess.run(["python", "-m", "virtualenv", venv_path])
    subprocess.run([os.path.join(venv_path, "bin", "pip3"), "install", "-r", DEP_LOCATION])
    if torchcuda.lower() != "none":
        subprocess.run([os.path.join(venv_path, "bin", "pip3"), "install", "torch", "torchaudio", "--index-url", f"{INDEX_LINK_MODERN}cu{torchcuda}"])
    else:
        if torchrocm.lower() != "none":
            subprocess.run([os.path.join(venv_path, "bin", "pip3"), "install", "torch", "torchaudio", "--index-url", f"{INDEX_LINK_MODERN}rocm{torchrocm}"])
        else:
            subprocess.run([os.path.join(venv_path, "bin", "pip3"), "install", "torch", "torchaudio", "--index-url", f"{INDEX_LINK_MODERN}cpu"])

# I guarantee you bill gates would rise from his retirement and shut down windows if he saw what a mess it is

def Windowsinstalldependencies_venv(venv_path, torchcuda="none", torchrocm="none"):
    messagebox.showinfo("Windows detected", "Windows detected - \nIf you have an AMD GPU, ROCm support is not available due to lack of ROCm support on Windows.\nIf you want to use ROCm, please for the love of god switch to Linux.\nThe installer will proceed to install the CPU version of PyTorch if you have an AMD GPU.")
    torchrocm = "none"
    torchcuda = tk_nvidia_prompt()
    subprocess.run(["python", "-m", "venv", venv_path])
    subprocess.run(["python", "-m", "virtualenv", venv_path])
    subprocess.run([os.path.join(venv_path, "Scripts", "pip3"), "install", "-r", DEP_LOCATION])
    if torchcuda.lower() != "none":
        subprocess.run([os.path.join(venv_path, "Scripts", "pip3"), "install", "torch", "torchaudio", "--index-url", f"{INDEX_LINK_MODERN}cu{torchcuda}"])
    else:
        subprocess.run([os.path.join(venv_path, "Scripts", "pip3"), "install", "torch", "torchaudio", "--index-url", f"{INDEX_LINK_MODERN}cpu"])    

# Holy proprietary software batman
# Im fighting the joker that is macOS
# also to anyone wanting to use CUDA on macOS - no.

def macOSinstalldependencies_venv(venv_path, torchcuda="none", torchrocm="none"):
    messagebox.showinfo("macOS detected", "macOS detected - \nplease note that NVIDIA GPU support is not available on macOS due to lack of drivers from NVIDIA.\nIf you have an AMD GPU, ROCm support is also not available due to lack of ROCm support on macOS.\nThe installer will proceed to install the CPU version of PyTorch.")
    #this is a complete joke - macOS has no support for nvidia or rocm
    #it wouldn't be here if I wasn't lazy
    torchcuda="none"
    torchrocm="none"
    subprocess.run(["python3", "-m", "venv", venv_path])
    subprocess.run(["python3", "-m", "virtualenv", venv_path])  
    subprocess.run([os.path.join(venv_path, "bin", "pip3"), "install", "-r", DEP_LOCATION])
    subprocess.run([os.path.join(venv_path, "bin", "pip3"), "install", "torch", "torchaudio", "--index-url", f"{INDEX_LINK_MODERN}cpu"])

# TKinter NVIDIA GPU CUDA version prompt
# to whichever idiot thought it was a good idea to name their graphics cards with random numbers and letters instead of generations go screw yourself
# but anyway it should hopefully work - cant test as I dont have multiple generations of nvidia gpus or a functional nvidia gpu at all
# and I'm building this on linux anyway so rip nvidia support for me

def tk_nvidia_prompt():
    root = tk.Tk()
    root.geometry(TK_SCREEN_RES)
    root.title("Prep Modules: NVIDIA GPU (good choice)")

    nvda_option_default = tk.StringVar(value=NVDA_MSG_DEFAULT)  
    cuda_option=tk.OptionMenu(root, nvda_option_default, *NVIDIA_GPU_GENERATIONS).pack()  
    cuda_version = tk.StringVar(value="none")
    def test():
        print(cuda_version.get())

    def got_nvda_option(nvda_option=nvda_option_default):
        selected = nvda_option.get()
        torchcuda = LATEST_CUDA_PER_GEN.get(selected)
        cuda_version.set(torchcuda)
        test()
        root.destroy()

    def advanced_options():
        ask_cuda = simpledialog.askstring(ADVANCED_TXT, ADVANCED_CUDA_PROMPT)
        if ask_cuda == None or "":
            return
        cuda_version.set(ask_cuda)
        root.destroy()


    advanced = tk.Button(root, text=ADVANCED_TXT, command=advanced_options).pack()
    selected_gpu = tk.Button(root, text=FINISHED_TXT, command=lambda: got_nvda_option(nvda_option=nvda_option_default)).pack()


    root.mainloop()  
    return cuda_version.get()

def tk_rocm_prompt():
    root = tk.Tk()
    root.geometry(TK_SCREEN_RES)
    root.title("Prep Modules: AMD GPU (good choice)")

    amd_option_default = tk.StringVar(value=AMD_MSG_DEFAULT)  
    rocm_option=tk.OptionMenu(root, amd_option_default, *AMD_GPU_GENERATIONS).pack()  
    rocm_version = tk.StringVar(value="none")
    def test():
        print(rocm_version.get())

    def got_amd_option(amd_option=amd_option_default):
        selected = amd_option.get()
        torchrocm = LATEST_ROCM_PER_GEN.get(selected)
        rocm_version.set(torchrocm)
        test()
        root.destroy()

    def advanced_options():
        ask_rocm = simpledialog.askstring(ADVANCED_TXT, ADVANCED_ROCM_PROMPT)
        if ask_rocm == None or "":
            return
        rocm_version.set(ask_rocm)
        root.destroy()


    advanced = tk.Button(root, text=ADVANCED_TXT, command=advanced_options).pack()
    selected_gpu = tk.Button(root, text=FINISHED_TXT, command=lambda: got_amd_option(amd_option=amd_option_default)).pack()


    root.mainloop()  
    return rocm_version.get()

#screw if __name__ == "__main__": because I'm a rebel ahahahahahah
#if some idiot tries to import this file imma be mad
#if you do put if __name__ == "__main__": around this you are conforming to the system and that's lame

start()


if os.name == 'nt':
    Windowsinstalldependencies_venv("venv")
elif os.uname().sysname == 'Darwin':
    macOSinstalldependencies_venv("venv")
else:
    Linuxinstalldependencies_venv("venv")


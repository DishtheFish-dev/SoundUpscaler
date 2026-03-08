#holy kotlin developer
#me smort now me likey constants file
INDEX_LINK_MODERN="https://download.pytorch.org/whl/"
DEP_LOCATION="dependencies.txt"
TERMINAL_MSG="BigMSG.txt"
NVDA_MSG_DEFAULT="We only recommend using modern mobile dGPUs. \nSelect NVIDIA GPU (if you have one - if not select none) - \nplease do note that we do not support pre-700 series graphics cards due to their terrible performance - \ninstead use cpu.\nLaptops have weird naming schemes - \nsearch for graphics processor codename - it will be the same as one of the listed, and instead select that."
AMD_MSG_DEFAULT="Select AMD GPU (if you have one - if not select none). \nWe don't recommend mobile dGPUs for AMD either - \nif you do have one, do your own research and find out what generation it is, then select that generation.\n Please do note we do not support pre 6000 series dGPUs \ndue to their finicky support, and in fact 6000-series cards have linited support as well. \nIf your GPU isn't in this list, find out it's architecture codename by searching online and use that instead."
FINISHED_TXT="Finished!"
NVIDIA_GPU_GENERATIONS = [
    "Kepler - GTX 700 series, Quadro K series, Tesla K40 series, GTX Titan, GTX Titan Black, GTX Titan Z",
    "Maxwell - GTX 800M series, GTX 900 series, Quadro M series, Tesla M40 series, GTX Titan X",
    "Pascal - GTX 10 series, Tesla P100, Quadro P series, Titan X, Titan Xp",
    "Volta - Tesla V100 series, Quadro GV100 series, Titan V"
    "Turing - RTX 20 series, GTX 16 series, Quadro RTX series, Tesla T4 series, Titan RTX",
    "Ampere - RTX 30 series, RTX A series",
    "Lovelace - RTX 40 series, RTX Ada, RTX professional series",
    "Hopper - H100, H200"
    "Blackwell - RTX 50 series, GB200 family",
    "none"]
AMD_GPU_GENERATIONS = [
    "CDNA4 - MI355X series, MI350X series",
    "CDNA3 - MI325X series, MI300X series, MI300A series",
    "CDNA2 - MI250X series, MI250 series, MI210 series",
    "CDNA1 - MI100 series",
    "RDNA2 - RX 6000 series",
    "RDNA3 - RX 7000 series, Radeon Pro W7700 series, W7800 series, W7900 series",
    "RDNA4 - RX 9000 series, Radeon AI PRO R9700 series",
    "none"]
LATEST_ROCM_PER_GEN = {"CDNA4 - MI355X series, MI350X series": "6.4", "CDNA3 - MI325X series, MI300X series, MI300A series": "7.1", "CDNA2 - MI250X series, MI250 series, MI210 series": "7.1", "CDNA1 - MI100 series": "7.1", "RDNA2 - RX 6000 series": "6.4", "RDNA3 - RX 7000 series, Radeon Pro W7700 series, W7800 series, W7900 series": "7.1", "RDNA4 - RX 9000 series, Radeon AI PRO R9700 series": "7.1", "none": "none"}

LATEST_CUDA_PER_GEN = {"Kepler - GTX 700 series, Quadro K series, Tesla K40 series, GTX Titan, GTX Titan Black, GTX Titan Z": "114",
"Maxwell - GTX 800M series, GTX 900 series, Quadro M series, Tesla M40 series, GTX Titan X": "128",
"Pascal - GTX 10 series, Tesla P100, Quadro P series, Titan X, Titan Xp": "128",
"Volta - Tesla V100 series, Quadro GV100 series, Titan V": "128",
"Turing - RTX 20 series, GTX 16 series, Quadro RTX series, Tesla T4 series, Titan RTX": "128",
"Ampere - RTX 30 series, RTX A series": "128",
"Lovelace - RTX 40 series, RTX Ada, RTX professional series": "130",
"Hopper - H100, H200": "130",
"Blackwell - RTX 50 series, GB200 family": "130",
"none": "none"}
ADVANCED_TXT = "Advanced Options"
ADVANCED_CUDA_PROMPT = "Provide your own CUDA feature level (ymmv - at your own risk) \nin the format x(x).y --> x(x)y (eg: 11.8 --> 118 or 9.2 --> 92).\nDon't even bother with cuda toolkits before 7.5 I assure you they will NOT work: "
ADVANCED_ROCM_PROMPT = "Provide your own ROCm feature level (ymmv - at your own risk) \nin the format x.x (eg: 7.1 --> 7.1 or 6.4 --> 6.4) - pretty simple.\nIf you are trying to find a hacky workaround for your \nslightly too old AMD gpu you can use this to manually specify feature version.\nThey have NO support, and you are expected to do your own research: "
TK_SCREEN_RES = "1270x800"

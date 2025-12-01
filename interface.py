from maya import Maya
import time

# For AMD GPU
import os
os.environ["PYTORCH_ROCM_USE_FLASH_ATTENTION"] = "1"
os.environ["TORCH_ROCM_AOTRITON_ENABLE_EXPERIMENTAL"] = "1"
os.environ["TORCH_LOGS"] = "+attention"


if __name__ == "__main__":
    time_start = time.time()
    maya = Maya()
    maya.generate_voice(
        description="Hissing, cold male voice, no clear age, sinister and menacing tone. High pitch, slow, deliberate pacing.",
        text='There is no good and evil. <angry> There is only power, and those too weak to seek it. <chuckle> Foolish boy.',
        output_file_location='outputs/output.wav'
    )
    time_end = time.time()
    print(f"\nTotal execution time: {time_end - time_start:.2f} seconds")

                       
   
                                   

           

        
                              
                              
   

                                 
                                         
                                 

import os
import warnings
from io import StringIO

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
from matplotlib.ticker import FuncFormatter

                                      
warnings.filterwarnings("ignore")

                               
matplotlib.rcParams.update({
    'font.family': 'Times New Roman',
    'mathtext.fontset': 'custom',
    'mathtext.rm': 'Times New Roman',
    'mathtext.it': 'Times New Roman:italic',
    'mathtext.bf': 'Times New Roman:bold',
})

                                 
                            
                                 

WORK_FOLDER = os.getcwd()

TEST_IDS = [
    "M1_100_D4_L13", "M2_100_D2.5_L18.75",
    "M3_96.5_D1.8_L5.4", "M4_96.7_D6_L18", "M5_93.3_D6_L18_W", "M6_95.5_D6_L18_VF",
    "M7_98.5_D1.8_L9", "M8_97_D6_L30",
    "M9_97.5_D4_L15", "M10_96.6_D8_L30",
    "M11_69.1_D6_L18", "M12_62.5_D6_L18_VF"
]

                                 
              
                                 

test_info_data = {}
test_time_data = {}
test_BM_data = {}

for test_id in TEST_IDS:
    file_path = os.path.join(WORK_FOLDER, f'{test_id}.csv')
    with open(file_path, encoding='utf-8') as file:
        lines = file.readlines()

                                 
    metadata_idx = next(i for i, l in enumerate(lines) if "# Test Metadata" in l)
    time_idx = next(i for i, l in enumerate(lines) if "# Monotonic Loading Results" in l)
    bm_idx = next(i for i, l in enumerate(lines) if "# Bending Moment by Depth" in l)

                      
    metadata = lines[metadata_idx + 2: time_idx - 1]
    df_meta = pd.DataFrame([
        line.strip().split(',') for line in metadata if line.strip()
    ], columns=["Parameter", "Value"])
    test_info_data[test_id] = df_meta

                      
    df_time = pd.read_csv(StringIO("".join(lines[time_idx + 1: bm_idx - 1])))
    test_time_data[test_id] = df_time

                         
    df_bm = pd.read_csv(StringIO("".join(lines[bm_idx + 1:])))
    test_BM_data[test_id] = df_bm

    print(f"\n✅ Loaded: {test_id}")
    print(df_meta.head())
    print(df_time.head())
    print(df_bm.head())

print("\n✅ All test data successfully loaded.")

                                 
                                                  
                                 

def plot_bending_moment(key, title_note, xlim, ylim, scatter_offsets, text_coordinate):
    meta = test_info_data[key]
    load_height = float(meta.iloc[9, 1])
    df_BM = test_BM_data[key].to_numpy()
    steps = np.linspace((df_BM.shape[1] - 2) / 20, (df_BM.shape[1] - 2), 20, dtype=int)
    df_load = test_time_data[key].to_numpy()[steps-1, 4]

    fig, ax = plt.subplots(1, 1, figsize=(6, 8))

    for idx_step, step in enumerate(steps):
        ax.plot(abs(df_BM[:, step]), df_BM[:, 0] * 1000,
                linestyle='-', linewidth=1.5,
                color=plt.cm.tab20(idx_step % 20 / 20), marker='o', markersize=6, zorder=1)

        for dz in scatter_offsets:
            ax.scatter(df_load[idx_step] * (load_height - dz),
                       [dz * 1000],
                       marker='x', s=100, edgecolor='black', color='black', zorder=2)

    ax.set_xlabel(r'Bending moment, $M$ [kNm]', fontsize=18, fontweight='bold', labelpad=5)
    ax.set_ylabel(r'Depth, $Z$ [mm]', fontsize=18, fontweight='bold', labelpad=5)
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.tick_params(axis='both', labelsize=18)
    ax.xaxis.set_ticks_position('top')
    ax.xaxis.set_label_position('top')
    ax.yaxis.set_major_formatter(FuncFormatter(lambda x, _: f'{int(x):d}'))

    ax.text(text_coordinate[0], text_coordinate[1], title_note,
            ha='left', va='top', fontsize=14, fontweight='bold')

    plt.tight_layout()
    plt.savefig(f"MIDAS_Monotonic_{key}_BM.png", dpi=600)
    plt.show()

                                 
                        
                                 

plot_bending_moment(
    key='M4_96.7_D6_L18',
    title_note=(
                "M4_96.7_D6_L18" "\n\n"
                r"Marker '$\times$' indicates the " "\n"
                r"theoretical bending moment values " "\n"
                r"calculated from load cell force."
                ),
    xlim=(0, 0.8),
    ylim=(-200, 50),
    scatter_offsets=[0, 0.02, 0.04],
    text_coordinate = [0.25, -150]
)

plot_bending_moment(
    key='M8_97_D6_L30',
    title_note=(
                "M8_97_D6_L30" "\n\n"
                r"Marker '$\times$' indicates the " "\n"
                r"theoretical bending moment values " "\n"
                r"calculated from load cell force."
                ),
    xlim=(0, 2),
    ylim=(-300, 50),
    scatter_offsets=[0.003, 0.03],
    text_coordinate = [0.7, -225]
)

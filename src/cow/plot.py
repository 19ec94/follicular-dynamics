import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import PowerNorm
import gc

# ===================
# Configuration
# ===================

folders = ["cow-beta0-0/", "cow-beta1-1/"]
files = ["phi0.csv", "phi1.csv", "phi2.csv", "phi3.csv"]

output_file = "cow419-wave2-phi.pdf"
epsilon = 1e-3

# Font settings
FONT_SIZE_LABEL = 16
FONT_SIZE_TITLE = 18
FONT_SIZE_COLORBAR_LABEL = 16
FONT_SIZE_TICKS = 14

color_list = ["#3d99cc", "#f2a024", "#74b236", "#eb6235"]

# ===================
# First pass: global maximum
# ===================

global_max = epsilon

for folder in folders:
    for filename in files:
        df = pd.read_csv(folder + filename)

        phi_cols = [
            col for col in df.columns
            if col.startswith("phi_t")
        ]

        if not phi_cols:
            raise ValueError(
                f"No phi_t columns found in {folder + filename}"
            )

        values = df[phi_cols].to_numpy()

        if values.size:
            local_max = np.nanmax(values)

            if np.isfinite(local_max):
                global_max = max(global_max, local_max + epsilon)

        del values, df
        gc.collect()

print(f"Global maximum: {global_max}", flush=True)

shared_norm = PowerNorm(
    gamma=0.3,
    vmin=epsilon,
    vmax=global_max
)

# ===================
# Load m values, adaptive times, and case logs
# ===================

all_mvals = []
all_real_times = []
case_logs = []

for folder in folders:

    # Load m values
    df = pd.read_csv(folder + "phi0.csv")
    all_mvals.append(df["m"].to_numpy())
    del df

    # Load simulation log
    log = pd.read_csv(folder + "case_log.csv")
    case_logs.append(log)

    # Actual adaptive time points for the heatmap.
    # The heatmap includes the initial state at t = 0.
    time = np.insert(log["t"].to_numpy(), 0, 0.0)
    all_real_times.append(time)

# ===================
# Create figure
# ===================

fig, axes = plt.subplots(
    4,
    2,
    figsize=(10, 10),
    constrained_layout=True,
    squeeze=False
)

# ===================
# Plot heatmaps and s/x ratios
# ===================

for i, folder in enumerate(folders):

    time = all_real_times[i]
    mvals = all_mvals[i]
    log = case_logs[i]

    for j, filename in enumerate(files):

        print(f"Reading {folder + filename}", flush=True)

        # -------------------
        # Load heatmap matrix
        # -------------------

        df = pd.read_csv(folder + filename)

        phi_cols = [
            col for col in df.columns
            if col.startswith("phi_t")
        ]

        matrix = df[phi_cols].to_numpy()
        matrix += epsilon

        del df

        # -------------------
        # Validate dimensions
        # -------------------

        if matrix.shape[0] != len(mvals):
            raise ValueError(
                f"Mismatch in m dimension for {folder + filename}: "
                f"{matrix.shape[0]} rows, {len(mvals)} m values"
            )

        if matrix.shape[1] not in (len(time), len(time) - 1):
            raise ValueError(
                f"Mismatch in time dimension for {folder + filename}: "
                f"{matrix.shape[1]} columns, {len(time)} time points"
            )

        # -------------------
        # Plot heatmap
        # -------------------

        ax = axes[j, i]
        T, M = np.meshgrid(time, mvals)   # shape (N_t, N_m)

        im = ax.pcolormesh(
            T,
            M,
            matrix,
            norm=shared_norm,
            shading="auto",
            cmap="binary",
            rasterized=True
        )

        # Release the local matrix reference.
        # Matplotlib retains the plotted data needed for the figure.
        del matrix
        gc.collect()

        # Primary axis title and labels
        ax.set_title(
            rf"$\phi_{{{j}}}$",
            fontsize=FONT_SIZE_TITLE
        )

        if i == 0:
            ax.set_ylabel(
                "m",
                fontsize=FONT_SIZE_LABEL
            )
            ax.set_yticks(np.arange(0, 1.01, 0.25))


        if j == len(files) - 1:
            ax.set_xlabel(
                "t (days)",
                fontsize=FONT_SIZE_LABEL
            )

        ax.tick_params(labelsize=FONT_SIZE_TICKS)

        # Set primary y-axis ticks
        ax.set_ylim(-0.01, 1.01)

        # -------------------
        # Secondary axis: s_j / x_j
        # -------------------

        ax2 = ax.twinx()

        # Use only actual simulation times from case_log.csv.
        # No artificial value is added at t = 0.
        t = log["t"].to_numpy()
        s = log[f"s{j}"].to_numpy()
        x = log[f"x{j}"].to_numpy()

        # Avoid division by zero.
        sx_ratio = np.divide(
            s,
            x,
            out=np.full_like(s, np.nan, dtype=float),
            where=(x != 0)
        )

        ax2.plot(
            t,
            sx_ratio,
            linewidth=1.5,
            linestyle="-",
            color=color_list[j],
            label=rf"$s_{j}/x_{j}$"
        )

        ax2.set_ylim(-0.01, 1.01)


        ax2.legend(
            loc="best",
            fontsize=10
        )

        ax2.tick_params(labelsize=FONT_SIZE_TICKS)

        # Secondary y-axis label on right column only
        if i == len(folders) - 1:
            ax2.set_ylabel(
                r"$s/x$",
                fontsize=FONT_SIZE_LABEL
            )
            ax2.set_yticks(np.arange(0, 1.01, 0.25))
        else:
            ax2.set_ylabel("")

        # Hide secondary y-axis ticks on left column
        if i == 0:
            ax2.tick_params(
                axis="y",
                which="both",
                right=False,
                labelright=False
            )

# ===================
# Shared colorbar
# ===================

cbar = fig.colorbar(
    im,
    ax=axes,
    location="right",
    orientation="vertical",
    shrink=0.8
)

cbar.set_label(
    r"$\phi$",
    fontsize=FONT_SIZE_COLORBAR_LABEL
)

cbar.ax.tick_params(labelsize=FONT_SIZE_TICKS)

# ===================
# Save figure
# ===================

print("Saving PDF...", flush=True)

fig.savefig(
    output_file,
    dpi=150,
    bbox_inches="tight",
    format="pdf",
    transparent=True
)

print(f"Saved successfully: {output_file}", flush=True)

plt.close(fig)

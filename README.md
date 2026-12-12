# Reproducing data in "Molecular gradients shape synaptic specificity of a visuomotor transformation" with a random number generator

**Summary**

- In the Source Data sheet `Ext Fig. 10b-c`, 33 of the 37 values in three columns ("Control KK", "UAS-beat-VI RNAi KK" and "UAS-beat-VI RNAi GD") equal NumPy normal draws after `np.random.seed(42)`, rounded to 3 decimals: one run of the generator, draws 50–86, in three blocks of 12, 12 and 13 with one mean and SD per column.
- Three of the other four cells are the generated value shifted by exactly 100 (D2 and G3 up, E6 down); the fourth, D7, is not explained.
- The paper presents the values as per-brain LPLC2–GF axo-dendritic overlap measurements (Extended Data Fig. 10c, "Circles, brains (one side per animal)") and tests them with Welch's t-test. We found no statement that any of them were simulated.
- The legend's two RNAi P values (0.149 and 0.2956) recompute exactly from the sheet as published. The other three columns of the sheet, including "Control GD", are not reproduced by seed 42 or by any generator in the screen's index.

## Paper

Mark Dombrovski, Yixin Zang, Giovanni Frighetto, Andrea Vaccari, HyoJong Jang, Parmis S. Mirshahidi, Fangming Xie, Piero Sanfilippo, Bryce W. Hina, Aadil Rehan, Roni H. Hussein, Pegah S. Mirshahidi, Catherine Lee, Aileen Morris, Mark A. Frye, Catherine R. von Reyn, Yerbol Z. Kurmangaliyev, Gwyneth M. Card, S. Lawrence Zipursky. "Molecular gradients shape synaptic specificity of a visuomotor transformation". *Nature* 644(8076), 453–462 (2025). [doi:10.1038/s41586-025-09037-4](https://doi.org/10.1038/s41586-025-09037-4), [Europe PMC PMC12350164](https://europepmc.org/article/PMC/PMC12350164).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Download the article's Source Data archive for the Extended Data figures, `41586_2025_9037_MOESM4_ESM.zip` (listed under "Source data" on the article page, [doi:10.1038/s41586-025-09037-4](https://doi.org/10.1038/s41586-025-09037-4), and in the PMC Open Access bucket at <https://pmc-oa-opendata.s3.amazonaws.com/PMC12350164.1/41586_2025_9037_MOESM4_ESM.zip>). Unzip it and open `2024-09-18368B-f1-4;sf1-4&6-11.xlsx`. In the sheet `Ext Fig. 10b-c`, the values are in column D ("Control KK", D2:D14), column E ("UAS-beat-VI RNAi KK", E2:E13) and column G ("UAS-beat-VI RNAi GD", G2:G13). `ext_fig_10b_c.csv` in this repository is a transcription of the whole sheet (columns A, B, D, E, F, G; column C is empty), one row per sheet row.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/Nature-2025-PMC12350164-10.1038--s41586-025-09037-4-axo-dendritic-overlap.git
   cd Nature-2025-PMC12350164-10.1038--s41586-025-09037-4-axo-dendritic-overlap
   ```
3. **Install.** Python 3 with NumPy (and SciPy for `checks.py`):
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy global generator (`np.random.seed`, `np.random.normal`, the `RandomState` Mersenne Twister), whose stream has not changed between NumPy versions.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   UAS-beat-VI RNAi KK (E, draws 50-61): 11 of 12 cells reproduced
   UAS-beat-VI RNAi GD (G, draws 62-73): 11 of 12 cells reproduced
   Control KK (D, draws 74-86): 11 of 13 cells reproduced
   not reproduced (listed in README): D2, D7, E6, G3
   33 of 33 claimed cells reproduced at the printed precision (37 cells generated, 4 not reproduced).
   ```
   Success is the last line `33 of 33 ...` and exit status 0. It writes `compare.csv` with the published value, the generated value and their difference for each of the 37 cells.
5. **Check it by hand, without this repository's code.** In any Python session with NumPy:
   ```python
   import numpy as np
   np.random.seed(42)
   np.random.normal(size=50)                                    # draws 0-49
   print(np.random.normal(177.984, 59.615, 12)[:4].round(3))    # UAS-beat-VI RNAi KK
   print(np.random.normal(164.2139, 49.503, 12)[:4].round(3))   # UAS-beat-VI RNAi GD
   ```
   It prints `[197.304 155.027 137.629 214.449]` and `[109.447 104.998 204.436 231.352]`. In the sheet, E2 = 197.304, E3 = 155.027, E4 = 137.629, E5 = 214.449; G2 = 109.447, G4 = 204.436, G5 = 231.352, and G3 is 204.998, the generated 104.998 plus 100.

## Dataset

Data availability: "Source data are provided with this paper." The workbook has 28 sheets, one per figure panel or group of panels. The sheet `Ext Fig. 10b-c` has six columns: "wild type" (12 values), "side-IInull" (12), "Control KK" (13), "UAS-beat-VI RNAi KK" (12), "Control GD" (14) and "UAS-beat-VI RNAi GD" (12).

The Extended Data Fig. 10 legend says: "b-c , Comparison of axo-dendritic overlap between LPLC2 and the GF in controls (n = 12) vs side-II null (n = 12) animals ( b ), and in animals expressing control RNAi (n = 13, 14) vs two beat-VI RNAi (n = 12, 12) in LPLC2 ( c ). Circles, brains (one side per animal). Error bars: mean ± 95% confidence intervals." It reports Welch's t-tests, not significant in all three comparisons (P = 0.3884, 0.149 and 0.2956).

The Results rely on the panel: "Neither the loss of Beat-VI nor its binding partner Side-II affected LPLC2–GF axo-dendritic overlap (Extended Data Fig. 10b,c )." The Methods describe the measurement: confocal stacks were reconstructed in Imaris, and "The overlap between the two reconstructed surfaces was then assessed to quantify the spatial relationship between the LPLC2 axons and GF dendrites." The statistics section says: "All statistical analyses were performed using RStudio 1.4.1103, MATLAB 2022b or Prism 9.2.0 (GraphPad)."

## Finding

The stream is NumPy's legacy generator, so the program is in Python:

```python
import numpy as np

np.random.seed(42)
np.random.normal(size=50)                            # draws 0-49: not found in the workbook

rnai_kk = np.random.normal(177.984, 59.615, 12)      # draws 50-61: UAS-beat-VI RNAi KK, E2:E13
rnai_gd = np.random.normal(164.2139, 49.503, 12)     # draws 62-73: UAS-beat-VI RNAi GD, G2:G13
control_kk = np.random.normal(196.7176, 53.9102, 13) # draws 74-86: Control KK, D2:D14

for name, col in [("Control KK", control_kk), ("UAS-beat-VI RNAi KK", rnai_kk), ("UAS-beat-VI RNAi GD", rnai_gd)]:
    print(name, col.round(3))
```

- **Distributions.** Each column is a normal sample with its own mean and SD: 177.984 and 59.615 ("UAS-beat-VI RNAi KK"), 164.2139 and 49.503 ("UAS-beat-VI RNAi GD"), 196.7176 and 53.9102 ("Control KK"). These are the shortest constants that reproduce every matched cell; the authors' own may carry more digits.
- **Stream positions.** The three blocks are consecutive draws of one seeded run, 50–61, 62–73 and 74–86, in the order E, G, D, not the sheet's left-to-right order. Draws 0–49 were not found anywhere in the workbook.
- **Rounding.** Every reproduced cell is the generated value rounded to 3 decimals (four of them end in a zero that Excel does not store, e.g. 201.41 for 201.410).
- **The four other cells.** D2 (155.487), E6 (139.447) and G3 (204.998) equal the generated value + 100, − 100 and + 100, to all 3 decimals. D7 (189.2277, the only 4-decimal cell in the sheet) is 99.66 above its generated value, 89.567.
- The paper does not say that these values were simulated.

Running and checking it: see "How to reproduce".

## Published vs generated values

All 37 generated cells (from `compare.csv`, via `make_tables.py`); "draw" is the 0-based position after `np.random.seed(42)`. Bold cells are not reproduced.

<table>
<tr><th rowspan="2">sheet row</th><th colspan="3">Control KK (column D)</th><th colspan="3">UAS-beat-VI RNAi KK (column E)</th><th colspan="3">UAS-beat-VI RNAi GD (column G)</th></tr>
<tr><th>draw</th><th>published</th><th>generated</th><th>draw</th><th>published</th><th>generated</th><th>draw</th><th>published</th><th>generated</th></tr>
<tr><td>2</td><td>74</td><td><b>155.487</b></td><td>55.487</td><td>50</td><td>197.304</td><td>197.304</td><td>62</td><td>109.447</td><td>109.447</td></tr>
<tr><td>3</td><td>75</td><td>241.027</td><td>241.027</td><td>51</td><td>155.027</td><td>155.027</td><td>63</td><td><b>204.998</b></td><td>104.998</td></tr>
<tr><td>4</td><td>76</td><td>201.41</td><td>201.410</td><td>52</td><td>137.629</td><td>137.629</td><td>64</td><td>204.436</td><td>204.436</td></tr>
<tr><td>5</td><td>77</td><td>180.598</td><td>180.598</td><td>53</td><td>214.449</td><td>214.449</td><td>65</td><td>231.352</td><td>231.352</td></tr>
<tr><td>6</td><td>78</td><td>201.664</td><td>201.664</td><td>54</td><td><b>139.447</b></td><td>239.447</td><td>66</td><td>160.649</td><td>160.649</td></tr>
<tr><td>7</td><td>79</td><td><b>189.2277</b></td><td>89.5674</td><td>55</td><td>233.502</td><td>233.502</td><td>67</td><td>213.892</td><td>213.892</td></tr>
<tr><td>8</td><td>80</td><td>184.875</td><td>184.875</td><td>56</td><td>127.954</td><td>127.954</td><td>68</td><td>182.116</td><td>182.116</td></tr>
<tr><td>9</td><td>81</td><td>215.97</td><td>215.970</td><td>57</td><td>159.55</td><td>159.550</td><td>69</td><td>132.279</td><td>132.279</td></tr>
<tr><td>10</td><td>82</td><td>276.391</td><td>276.391</td><td>58</td><td>197.732</td><td>197.732</td><td>70</td><td>182.104</td><td>182.104</td></tr>
<tr><td>11</td><td>83</td><td>168.778</td><td>168.778</td><td>59</td><td>236.141</td><td>236.141</td><td>71</td><td>240.351</td><td>240.351</td></tr>
<tr><td>12</td><td>84</td><td>153.132</td><td>153.132</td><td>60</td><td>149.418</td><td>149.418</td><td>72</td><td>162.44</td><td>162.440</td></tr>
<tr><td>13</td><td>85</td><td>169.668</td><td>169.668</td><td>61</td><td>166.916</td><td>166.916</td><td>73</td><td>241.668</td><td>241.668</td></tr>
<tr><td>14</td><td>86</td><td>246.067</td><td>246.067</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
</table>

## Supporting observations

From `python checks.py`:

1. **Group sizes match the legend.** The sheet holds 12, 12, 13, 12, 14 and 12 values, the legend's n = 12 vs 12 (panel b) and 13, 14 vs 12, 12 (panel c).
2. **The legend's P values are computed from this sheet.** Welch's t-test on the published columns gives P = 0.3884 (wild type vs side-IInull), 0.1490 (Control KK vs UAS-beat-VI RNAi KK) and 0.2956 (Control GD vs UAS-beat-VI RNAi GD), the legend's three values.
3. **Effect of the four non-reproduced cells.** With D2, D7, E6 and G3 set to their generated values, the KK comparison gives P = 0.9554 instead of 0.1490 and the GD comparison P = 0.1681 instead of 0.2956. Both are not significant either way.
4. **Stored precision.** The two genetic-mutant columns ("wild type", "side-IInull") hold whole numbers and one-decimal values (10 and 2 in each). The four RNAi columns hold 3-decimal values (with trailing zeros dropped), except D7 with 4.
5. **Whole-workbook search.** Across all 306 numeric columns of the workbook, the only runs of 5 consecutive values equal to an affine image of seed-42 normal or uniform draws 0–2999 are the 12 overlapping windows in columns D, E and G of this sheet (`screen/workbook_seed42_search.txt`, from `search_workbook.py`).
6. **The other columns of the sheet.** No line `a + b × draw` through seed-42 normal draws 0–999 fits more than 4 of the 12 "wild type" or "side-IInull" values or 3 of the 14 "Control GD" values within their printed precision, which is what two arbitrary points and chance give. `rngdetect screen --deep` (CPU; ordered, sorted and trend matching against every generator and seed of its index) found no match in these three columns or in columns D and E as published (5 sequences, 0 hits; `screen/ext_fig_10b_c_other_columns.screen.json`).

## Not explained

- **D2, E6 and G3.** Each equals its generated value shifted by exactly 100. Possible explanations include manual edits of single cells after generation and a later step we have not identified; the sheet itself does not show which.
- **D7 (189.2277).** It is the only 4-decimal value in the sheet and is not the generated value (89.567) shifted by a whole hundred. It may have been typed or derived differently.
- **Draws 0–49.** The program's first 50 draws do not appear in the workbook. They may belong to a column that was generated and then replaced, or to output not published.
- **"Control GD", "wild type" and "side-IInull".** These columns are not reproduced by seed 42 (observation 6) or by any generator and seed in the screen's index (observation 6). They may be measured values.
- **The constants.** Why the three columns have these means and SDs (177.984/59.615, 164.2139/49.503, 196.7176/53.9102) is not known; they do not equal the mean or SD of any column of the sheet.

## Open checks

- Supplementary Table 2 ("Detailed statistical analyses for behavioural data, HCR-FISH data and neuroanatomical data") was not examined.
- Whether the plotted circles of Extended Data Fig. 10c are these values, cell for cell, was not checked against the figure.
- The confocal stacks on Zenodo (10.5281/zenodo.14968994 and 10.5281/zenodo.14969126) were not examined for the RNAi brains of Extended Data Fig. 10c.
- No earlier version of the work (a preprint or thesis) was looked for.

## Status

- Found with `rngdetect` version 0.3.0 (PMC Open Access supplementary-spreadsheet screen, 2026-12-12).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match. It does not establish how or why the values entered the source data.

## Technical notes

- `np.random.normal(loc, scale, n)` on the legacy global generator returns `loc + scale * z`, where `z` are the polar-method Gaussian draws that `np.random.standard_normal` returns. The three blocks start at even positions (50, 62, 74), so calling `np.random.normal` three times in a row, or once for 87 standard normals, gives the same values.
- The screen flagged only G4:G13 (draws 64–73). The column's first two cells, and columns D and E, were found here by fitting each column at the stream positions next to the flagged block. The kit's own fit for G4:G13 uses an SD of 49.5028; the rounder 49.503 used here reproduces the same cells.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper presents as data or results exactly from a standard random-number generator with a well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the authors probably used that language), so you do not need to trust any detection tool: run them and compare the output with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every cell it reports as reproduced equals the published value, and any published cell that does not reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's output. It does not show how they got there. There can be innocent explanations, such as a placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed anonymisation. The sections above state what the paper says about the values and what is still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | 41586_2025_9037_MOESM4_ESM.zip, 2024-09-18368B-f1-4;sf1-4&6-11.xlsx [Ext Fig. 10b-c] G4:G13 | `np.random.seed(42)`, then `np.random.normal(164.2139, 49.5028, 74)` | — | 64–73 | 10 of 10 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `ext_fig_10b_c.csv` | transcription of the sheet `Ext Fig. 10b-c` (all six columns) |
| `transcribe.py` | writes `ext_fig_10b_c.csv` from the workbook in `sources/` |
| `replay.py` | regenerates columns D, E and G with NumPy and compares every cell; writes `compare.csv` |
| `compare.csv` | cell, column, sheet row, stream position, published, generated, diff |
| `checks.py` | group sizes, Welch t-tests, the four non-reproduced cells, stored precision, search summary |
| `make_tables.py` | prints the published vs generated table above from `compare.csv` |
| `search_workbook.py` | seed-42 search of every numeric column in the workbook |
| `screen/` | `workbook_seed42_search.txt`, and the `rngdetect screen` input and output for the columns not reproduced |
| `requirements.txt` | numpy and scipy (`transcribe.py` and `search_workbook.py` also need openpyxl and the workbook in `sources/`) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Acknowledgements). "This work was funded by the HHMI-HHWF Fellowship (to M.D.), NEI K99EY036123 (to M.D.), NEI K99EY036889 (to G.F.), NEI R01EY026031 (to M.A.F.) and NINDS R01NS118562 (to C.R.v.R). G.M.C. is an investigator of the Howard Hughes Medical Institute."

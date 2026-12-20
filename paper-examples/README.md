# Engineering papers worth studying

25 original research papers on integrated circuits, microwaves, MEMS and photonics. Each reading note points to one figure or table and identifies the conditions that matter when stating the result.

[BibTeX](references.bib) · [CSV catalogue](catalogue.csv) · [Paired readings](#four-paired-readings) · [Selection and sources](#selection-and-sources)

| Journal | Papers | Included PDFs | Source links |
|---|---:|---:|---:|
| [IEEE Journal of Solid-State Circuits](#ieee-journal-of-solid-state-circuits) | 4 | 1 | 3 |
| [IEEE Transactions on Microwave Theory and Techniques](#ieee-transactions-on-microwave-theory-and-techniques) | 5 | 1 | 4 |
| [Nature](#nature) | 4 | 3 | 1 |
| [Nature Electronics](#nature-electronics) | 4 | 1 | 3 |
| [Nature Photonics](#nature-photonics) | 4 | 3 | 1 |
| [Nature Communications](#nature-communications) | 4 | 4 | 0 |

Open [index.html](index.html) in a browser after cloning the repository to search the collection. On GitHub, use the journal links above. PDF page numbers include any repository cover sheets.

The 13 included PDFs are distributed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). For JSSC-01 and TMTT-05, we removed the repository cover page. All article pages remain unchanged. Each entry links to the original source and journal record. The authors and copyright notices appear in the PDFs. The bibliography lists all authors.

The 12 **Source PDF** links open files hosted by publishers, universities or authors. The CSV lists the local path, original URL and inclusion status for each paper. The hashes in [SHA256SUMS](SHA256SUMS) cover the files bundled here.

## Four paired readings

### From core to system

[Khaddam-Aljameh, IEEE Journal of Solid-State Circuits, Fig. 5 · PDF p. 5](papers/JSSC/01-Khaddam-Aljameh-2022-HERMES-Core.pdf#page=5) · [Le Gallo, Nature Electronics, Table I · PDF p. 19](https://cris.unibo.it/bitstream/11585/961655/3/Hermes___A_64_core_in_memory_compute_chip_based_on_14nm_CMOS_and_phase_change_memory_for_deep_learning_inference.pdf#page=19)

Start with the calibration of 256 converters. Then ask which read mode the 64-core chip uses for peak throughput and which it uses for inference accuracy. What changes between the two abstracts?

### Two Doherty amplifiers

[Piacibello, IEEE Transactions on Microwave Theory and Techniques, Fig. 3 · PDF p. 5](papers/TMTT/05-Piacibello-2023-Doherty-MMIC.pdf#page=5) · [Pashaeifar, IEEE Journal of Solid-State Circuits, Fig. 21 · PDF p. 11](https://repository.tudelft.nl/file/File_408c7804-8d10-4861-935c-b2b2061434d2#page=11)

Compare a chart for choosing feasible line impedances with a detector check on fabricated silicon. Which figure would a reader need to reproduce your design, and which to trust a measurement?

### What counts as scale?

[Zhang, Nature, Fig. 4 · PDF p. 5](papers/Nature/01-Zhang-2022-MEMS-LiDAR.pdf#page=5) · [Rizzo, Nature Photonics, Fig. 5 · PDF p. 7](papers/Nat-Photon/01-Rizzo-2023-Kerr-Comb-Link.pdf#page=7)

Compare the fabricated LiDAR array with the subarray used for imaging. Then count how many optical channels the authors tested simultaneously. Write one sentence for each paper that keeps both numbers visible.

### A platform or a processor?

[Shu, Nature, Fig. 3 · PDF p. 4](papers/Nature/02-Shu-2022-Microcomb-Systems.pdf#page=4) · [Bai, Nature Communications, Fig. 2 · PDF p. 4](papers/Nat-Commun/02-Bai-2023-Photonic-Processor.pdf#page=4)

The first paper tests one source in two applications. The second builds from a weighted operation to a convolutional layer. Sketch the figure order for each claim before looking at the captions.

## Selection and sources

The search covered 20 December 2021 through 20 December 2026, inclusive. OpenAlex supplied citation-sorted candidates for each journal. For Nature and Nature Communications, the search also used electronics and photonics terms. Selection favored original experiments, accessible full texts and useful examples of technical writing. The selected papers appeared in 2022–2025. The order within each journal carries no ranking.

OpenAlex citation counts were recorded on 20 December 2026. A percentile compares a paper with others of the same type, year and subfield over the publication year and the following three years, or the elapsed portion for newer papers. The CSV includes these percentiles and the assigned subfields. Citation counts can change.

For each paper, the authors of a later publication cite its DOI in the references deposited with Crossref. No author matched by family name and first initial across any original paper and its selected citing paper. This documents scholarly use. A citation alone cannot establish endorsement or lasting significance.

Years beside authors follow journal records. OpenAlex dates in the CSV can precede the issue year. The set contains 19 journal-formatted copies and six manuscripts. The links use PDF page numbers. If your reader ignores a page link, use the displayed PDF page number. Cite the journal DOI and check the published version before quoting.

[OpenAlex metric definitions](https://help.openalex.org/data/works/attributes/) · [Crossref metadata](https://www.crossref.org/documentation/retrieve-metadata/rest-api/)

## IEEE Journal of Solid-State Circuits

What circuit decision does the measurement isolate? Look for the control that makes the comparison interpretable.

### JSSC-01 · HERMES-Core—A 1.59-TOPS/mm² PCM on 14-nm CMOS In-Memory Compute Core Using 300-ps/LSB Linearized CCO-Based ADCs

Khaddam-Aljameh et al. (2022) · IEEE Journal of Solid-State Circuits 57, 1027–1038 · [Journal DOI](https://doi.org/10.1109/JSSC.2022.3140414) · [197 citations](https://openalex.org/works/W4210530509)

[Full PDF](papers/JSSC/01-Khaddam-Aljameh-2022-HERMES-Core.pdf) · [Fig. 5 · PDF p. 5](papers/JSSC/01-Khaddam-Aljameh-2022-HERMES-Core.pdf#page=5) · [Published IEEE article, CC BY 4.0 (repository cover omitted)](https://repository.tudelft.nl/file/File_5db3a1ef-d43a-4262-bd14-05f2242232a4)

**Derive the calibration sequence from the error model**

Equation (8) separates gain, nonlinearity and offset. Section III-D explains why the controls interact, then Fig. 5 traces the order in which the authors tune all 256 ADCs.

After analog calibration, gain still varies by up to ±21% from the reference, so the digital stage in Fig. 6 corrects the residual error.

Cited by Duan et al. (2024) in *Advanced Materials*, [Memristor‐Based Neuromorphic Chips](https://doi.org/10.1002/adma.202310704).

### JSSC-02 · NeuralTree: A 256-Channel 0.227-μJ/Class Versatile Neural Activity Classification and Closed-Loop Neuromodulation SoC

Shin et al. (2022) · IEEE Journal of Solid-State Circuits 57, 3243–3257 · [Journal DOI](https://doi.org/10.1109/JSSC.2022.3204508) · [168 citations](https://openalex.org/works/W4308481155)

[Source PDF](https://arxiv.org/pdf/2205.06090) · [Fig. 17 · PDF p. 11](https://arxiv.org/pdf/2205.06090#page=11) · [Author manuscript, arXiv 2205.06090v3, linked to the JSSC DOI (template header retained)](https://arxiv.org/pdf/2205.06090)

**Identify the data behind each panel**

Fig. 17(a–d) shows the recording setup and extracted biomarkers in a rat. Panels (e–f) switch to human datasets and pair each classifier output with its reference label, making the source of each result explicit.

The tremor results draw on recordings from one patient, with fivefold cross-validation within that dataset.

Cited by Kassiri et al. (2024) in *IEEE Transactions on Biomedical Circuits and Systems*, [Closed-Loop Implantable Neurostimulators for Individualized Treatment of Intractable Epilepsy: A Review of Recent Developments, Ongoing Challenges, and Future Opportunities](https://doi.org/10.1109/tbcas.2024.3456825).

### JSSC-03 · A 20-GHz PLL With 20.9-fs Random Jitter

Zhao et al. (2023) · IEEE Journal of Solid-State Circuits 58, 1597–1609 · [Journal DOI](https://doi.org/10.1109/JSSC.2022.3225105) · [104 citations](https://openalex.org/works/W4312261872)

[Source PDF](https://www.seas.ucla.edu/brweb/papers/Journals/Yu_JSSC_2023_20fs.pdf) · [Fig. 23 · PDF p. 10](https://www.seas.ucla.edu/brweb/papers/Journals/Yu_JSSC_2023_20fs.pdf#page=10) · [Published article hosted by UCLA’s Communication Circuits Laboratory](https://www.seas.ucla.edu/brweb/papers/Journals/Yu_JSSC_2023_20fs.pdf)

**Keep bandwidth fixed in a jitter comparison**

Fig. 23(a) compares single and double sampling on the same chip. Footnote 13 identifies the transconductance adjustment that keeps loop bandwidth constant, a detail needed to interpret the two traces.

The 20.9 fs figure covers 10 kHz to 40 MHz at a fixed 20 GHz output and excludes spurs attributed to the analyzer.

Cited by Liu et al. (2024) in *IEEE Journal of Solid-State Circuits*, [A Multireference PLL: Theory and Implementation](https://doi.org/10.1109/jssc.2024.3383605).

### JSSC-04 · A Millimeter-Wave CMOS Series-Doherty Power Amplifier With Post-Silicon Inter-Stage Passive Validation

Pashaeifar et al. (2022) · IEEE Journal of Solid-State Circuits 57, 2999–3013 · [Journal DOI](https://doi.org/10.1109/JSSC.2022.3175685) · [65 citations](https://openalex.org/works/W4285120765)

[Source PDF](https://repository.tudelft.nl/file/File_408c7804-8d10-4861-935c-b2b2061434d2) · [Fig. 21 · PDF p. 11](https://repository.tudelft.nl/file/File_408c7804-8d10-4861-935c-b2b2061434d2#page=11) · [Published article with TU Delft repository cover sheets](https://repository.tudelft.nl/file/File_408c7804-8d10-4861-935c-b2b2061434d2)

**Verify the detector before trusting internal measurements**

Fig. 21 quantifies detector error before Figs. 22–23 use the detectors to test internal circuit nodes. Section V-B gives both 3 dB bands for the driver input, 21–34 GHz in simulation and 20–32.7 GHz on silicon.

Detector accuracy is highest at power back-off because the available dynamic range limits accuracy at high drive.

Cited by Zhang et al. (2025) in *Science China Information Sciences*, [Developments and challenges of silicon-based millimeter-wave integrated phased arrays: system, circuit, and device modeling](https://doi.org/10.1007/s11432-024-4387-5).

## IEEE Transactions on Microwave Theory and Techniques

How does a model become a design choice, and how do the authors test it on hardware?

### TMTT-01 · Flexible Metasurface-Coupled Efficient Wireless Power Transfer System for Implantable Devices

Shah et al. (2024) · IEEE Transactions on Microwave Theory and Techniques 72, 2534–2547 · [Journal DOI](https://doi.org/10.1109/TMTT.2023.3319050) · [128 citations](https://openalex.org/works/W4387449150)

[Source PDF](https://abl.simpleintra.net/2016_project/download.php?mode=result&&filename=Flexible_Metasurface-Coupled_Efficient_Wireless_Power_Transfer_System_for_Implantable_Devices.pdf) · [Fig. 26 · PDF p. 10](https://abl.simpleintra.net/2016_project/download.php?mode=result&&filename=Flexible_Metasurface-Coupled_Efficient_Wireless_Power_Transfer_System_for_Implantable_Devices.pdf#page=10) · [Published IEEE article, Hanyang University author copy](https://abl.simpleintra.net/2016_project/download.php?mode=result&&filename=Flexible_Metasurface-Coupled_Efficient_Wireless_Power_Transfer_System_for_Implantable_Devices.pdf)

**Repeat the same control in simulation and measurement**

Figure 19 compares simulated magnetic fields with and without the metasurface. Figure 26 uses the same two cases to compare measured power transfer efficiency as the authors vary the gap and lateral offset separately.

Figure 28(a) separates the simulated rectifier efficiency of 73.7% at 6 dBm from the measured peak of 68% at 5 dBm.

Cited by Gomes et al. (2026) in *IEEE Access*, [RF Design Characteristics in Wireless Implantable Biomedical Devices: A Scoping Review](https://doi.org/10.1109/access.2026.3706791).

### TMTT-02 · A Fully Packaged 135-GHz Multiuser MIMO Transmitter Array Tile for Wireless Communications

Farid et al. (2022) · IEEE Transactions on Microwave Theory and Techniques 70, 3396–3405 · [Journal DOI](https://doi.org/10.1109/TMTT.2022.3161972) · [99 citations](https://openalex.org/works/W4226018536)

[Source PDF](https://web.ece.ucsb.edu/Faculty/rodwell/publications_and_presentations/publications/2022_MTT_T_Farid.pdf) · [Table IV · PDF p. 8](https://web.ece.ucsb.edu/Faculty/rodwell/publications_and_presentations/publications/2022_MTT_T_Farid.pdf#page=8) · [Published IEEE article, UC Santa Barbara author copy](https://web.ece.ucsb.edu/Faculty/rodwell/publications_and_presentations/publications/2022_MTT_T_Farid.pdf)

**Separate single-channel and array results**

The abstract pairs each prototype with its own power and modulation results. Tables III and IV repeat the constellation plots for the single channel and the eight-channel tile, making the change in test conditions easy to follow.

The single channel reached 30 Gb/s with 64-QAM, while the tile demonstrated 1.92 Gb/s with 16-QAM in single-beam operation.

Cited by Zandboer et al. (2025) in *IEEE Open Journal of Antennas and Propagation*, [A Review on Antenna Technology Developments for Sub-THz Wireless Communication: Application, Challenges and Opportunities](https://doi.org/10.1109/ojap.2025.3546122).

### TMTT-03 · Wireless Picosecond Time Synchronization for Distributed Antenna Arrays

Merlo et al. (2023) · IEEE Transactions on Microwave Theory and Techniques 71, 1720–1731 · [Journal DOI](https://doi.org/10.1109/TMTT.2022.3227878) · [98 citations](https://openalex.org/works/W4312206540)

[Source PDF](https://merlo.io/assets/pdf/wireless_time_frequency_synchronization_2022.pdf) · [Fig. 12 · PDF p. 10](https://merlo.io/assets/pdf/wireless_time_frequency_synchronization_2022.pdf#page=10) · [Author manuscript linked to the journal DOI on Jason Merlo’s publications page (no journal pagination)](https://merlo.io/assets/pdf/wireless_time_frequency_synchronization_2022.pdf)

**Change one reference at a time**

Figures 6–8 reuse the same schematic as the authors switch first the timing link and then the frequency reference to wireless operation. Figure 12 repeats that order across three plots, so readers can see which change introduces a precision floor.

The 2.26 ps standard deviation at 36 dB SNR used a cabled frequency reference, while the fully wireless setup reached a floor near 10 ps.

Cited by Nabati et al. (2025) in *IEEE Internet of Things Journal*, [Opportunities and Challenges of Native Sensing in 6G: A Survey on Research and Standardization](https://doi.org/10.1109/jiot.2025.3626854).

### TMTT-04 · Highly Sensitive Reflective-Mode Phase-Variation Permittivity Sensors Using Coupled Line Sections

Casacuberta et al. (2023) · IEEE Transactions on Microwave Theory and Techniques 71, 2970–2984 · [Journal DOI](https://doi.org/10.1109/TMTT.2023.3234272) · [81 citations](https://openalex.org/works/W4315631899)

[Source PDF](https://ddd.uab.cat/pub/artpub/2023/279318/TMTT-2022-07-1103.r1_final_version.pdf) · [Fig. 8 · PDF p. 10](https://ddd.uab.cat/pub/artpub/2023/279318/TMTT-2022-07-1103.r1_final_version.pdf#page=10) · [Accepted manuscript, Universitat Autònoma de Barcelona repository](https://ddd.uab.cat/pub/artpub/2023/279318/TMTT-2022-07-1103.r1_final_version.pdf)

**Report the useful range beside peak sensitivity**

Figure 8(b) shows how sharply sensitivity changes with permittivity. Table I puts the peak beside the interval over which sensitivity stays above half its maximum and distinguishes the sensing area from the total footprint.

Sensor B′ has the higher peak, but its half-maximum permittivity interval is 0.15 compared with 0.33 for sensor B.

Cited by Sharma et al. (2026) in *Physica Scripta*, [Microwave sensors for dielectric characterization of materials: a review](https://doi.org/10.1088/1402-4896/ae4839).

### TMTT-05 · 3-Way Doherty Power Amplifiers: Design Guidelines and MMIC Implementation at 28 GHz

Piacibello et al. (2023) · IEEE Transactions on Microwave Theory and Techniques 71, 2016–2028 · [Journal DOI](https://doi.org/10.1109/TMTT.2022.3225316) · [67 citations](https://openalex.org/works/W4313029530)

[Full PDF](papers/TMTT/05-Piacibello-2023-Doherty-MMIC.pdf) · [Fig. 3 · PDF p. 5](papers/TMTT/05-Piacibello-2023-Doherty-MMIC.pdf#page=5) · [Published IEEE article, CC BY 4.0 (repository cover omitted)](https://iris.polito.it/bitstream/11583/2973737/2/Piacibello-3-Way.pdf)

**Turn a derivation into a design decision**

Figure 2 turns the derivation into a design procedure with a decision about feasible combiner impedances. Figure 3 shows how to make that decision by shading the realizable region for each of the three transmission lines.

In Fig. 14(c), the authors measured total drain current and simulated the individual branch currents because the layout precluded separate measurements.

Cited by Zang et al. (2025) in *Energies*, [Load Mismatch Compensation of Load-Modulated Power Amplifiers: A Comprehensive Review](https://doi.org/10.3390/en18092157).

## Nature

Which experiment makes the central result meaningful beyond the device itself?

### Nature-01 · A large-scale microelectromechanical-systems-based silicon photonics LiDAR

Zhang et al. (2022) · Nature 603, 253–258 · [Journal DOI](https://doi.org/10.1038/s41586-022-04415-8) · [538 citations](https://openalex.org/works/W4220706180)

[Full PDF](papers/Nature/01-Zhang-2022-MEMS-LiDAR.pdf) · [Fig. 4 · PDF p. 5](papers/Nature/01-Zhang-2022-MEMS-LiDAR.pdf#page=5) · [Published article](https://www.nature.com/articles/s41586-022-04415-8.pdf)

**Build from one switching pixel to a depth image**

Figure 1 explains pixel selection. Figures 2 and 3 move from the fabricated array to a measured beam, leaving Fig. 4 to establish that the scanner can form a depth image.

The chip has 128 × 128 elements. The tested, wire-bonded subarray was 128 × 96.

Cited by Shekhar et al. (2024) in *Nature Communications*, [Roadmapping the next generation of silicon photonics](https://doi.org/10.1038/s41467-024-44750-0).

### Nature-02 · Microcomb-driven silicon photonic systems

Shu et al. (2022) · Nature 605, 457–463 · [Journal DOI](https://doi.org/10.1038/s41586-022-04579-3) · [556 citations](https://openalex.org/works/W4280617936)

[Full PDF](papers/Nature/02-Shu-2022-Microcomb-Systems.pdf) · [Fig. 3 · PDF p. 4](papers/Nature/02-Shu-2022-Microcomb-Systems.pdf#page=4) · [Published article](https://pmc-oa-opendata.s3.amazonaws.com/PMC9117125.1/PMC9117125.1.pdf)

**Use two applications to establish a platform claim**

Read Fig. 1 as a set of possibilities. Figure 2 establishes the comb source, then Figs. 3 and 4 test that source in data transmission and reconfigurable microwave filtering.

The filter setup uses an off-chip photodetector. Label the actual system boundary in each diagram.

Cited by Corcoran et al. (2025) in *Nature Photonics*, [Optical microcombs for ultrahigh-bandwidth communications](https://doi.org/10.1038/s41566-025-01662-9).

### Nature-03 · Lithium tantalate photonic integrated circuits for volume manufacturing

Wang et al. (2024) · Nature 629, 784–790 · [Journal DOI](https://doi.org/10.1038/s41586-024-07369-1) · [380 citations](https://openalex.org/works/W4396732481)

[Full PDF](papers/Nature/03-Wang-2024-Lithium-Tantalate.pdf) · [Fig. 2 · PDF p. 3](papers/Nature/03-Wang-2024-Lithium-Tantalate.pdf#page=3) · [Published article](https://www.nature.com/articles/s41586-024-07369-1.pdf)

**Make manufacturability a measurable claim**

Figure 1 introduces the fabrication process. Figure 2 tests uniformity with a wafer map and a distribution before Figs. 3–4 show what the platform can do.

The best field had a propagation loss of 8.8 dB/m. The wafer average was 17.1 dB/m.

Cited by Tian et al. (2025) in *Photonics*, [Photonic Integrated Circuits: Research Advances and Challenges in Interconnection and Packaging Technologies](https://doi.org/10.3390/photonics12080821).

### Nature-04 · Photonic chip-based low-noise microwave oscillator

Kudelin et al. (2024) · Nature 627, 534–539 · [Journal DOI](https://doi.org/10.1038/s41586-024-07058-z) · [307 citations](https://openalex.org/works/W4392500162)

[Source PDF](https://www.nature.com/articles/s41586-024-07058-z.pdf) · [Fig. 4 · PDF p. 4](https://www.nature.com/articles/s41586-024-07058-z.pdf#page=4) · [Published article](https://www.nature.com/articles/s41586-024-07058-z.pdf)

**Put competing oscillators on a common scale**

Read the experiment in Fig. 2 beside the comparison in Fig. 4. Scaling phase noise to a common 10 GHz carrier makes the basis of comparison visible.

Figure 5 proposes a path to a single chip. The experimental setup in Fig. 2 includes external equipment.

Cited by Shukla et al. (2026) in *Discover Electronics*, [Advances in photonic integrated circuit optoelectronic oscillators for next-generation sensing applications](https://doi.org/10.1007/s44291-026-00314-8).

## Nature Electronics

Where do the authors move from component performance to a claim about a working system?

### Nat-Electron-01 · Qubits made by advanced semiconductor manufacturing

Zwerver et al. (2022) · Nature Electronics 5, 184–190 · [Journal DOI](https://doi.org/10.1038/s41928-022-00727-9) · [568 citations](https://openalex.org/works/W3128881740)

[Full PDF](papers/Nat-Electron/01-Zwerver-2022-Manufactured-Qubits.pdf) · [Fig. 2 · PDF p. 3](papers/Nat-Electron/01-Zwerver-2022-Manufactured-Qubits.pdf#page=3) · [Corrected version of record from Nature Electronics](https://www.nature.com/articles/s41928-022-00727-9.pdf)

**Distinguish electrical yield from qubit operation**

Before reporting yield, the authors specify one test device per die and define the electrical checks it must pass. Follow Fig. 2a–c from the wafer map to the comparison of room-temperature and cryogenic thresholds, then turn to Fig. 4 for coherent control.

The roughly 98% yield on wafer 20 describes room-temperature electrical tests, while the team studied coherent control in three qubits.

Cited by Cheng et al. (2023) in *Frontiers of Physics*, [Noisy intermediate-scale quantum computers](https://doi.org/10.1007/s11467-022-1249-z).

### Nat-Electron-02 · A 64-core mixed-signal in-memory compute chip based on phase-change memory for deep neural network inference

Le Gallo et al. (2023) · Nature Electronics 6, 680–693 · [Journal DOI](https://doi.org/10.1038/s41928-023-01010-1) · [467 citations](https://openalex.org/works/W4385896568)

[Source PDF](https://cris.unibo.it/bitstream/11585/961655/3/Hermes___A_64_core_in_memory_compute_chip_based_on_14nm_CMOS_and_phase_change_memory_for_deep_learning_inference.pdf) · [Table I · PDF p. 19](https://cris.unibo.it/bitstream/11585/961655/3/Hermes___A_64_core_in_memory_compute_chip_based_on_14nm_CMOS_and_phase_change_memory_for_deep_learning_inference.pdf#page=19) · [Accepted manuscript from the University of Bologna](https://cris.unibo.it/bitstream/11585/961655/3/Hermes___A_64_core_in_memory_compute_chip_based_on_14nm_CMOS_and_phase_change_memory_for_deep_learning_inference.pdf)

**Relate chip utilization to application performance**

Panels a and b of Fig. 3 use matching colours to map ResNet layers onto the physical cores. Read across Table I to see how the authors separate full utilization, a single ResNet layer and one LSTM time step, with both read modes shown for each.

The 63.1 TOPS peak applies to one-phase matrix–vector multiplication at full utilization, while the reported inference accuracies use four-phase reads.

Cited by Kudithipudi et al. (2025) in *Nature*, [Neuromorphic computing at scale](https://doi.org/10.1038/s41586-024-08253-8).

### Nat-Electron-03 · An autonomous wearable biosensor powered by a perovskite solar cell

Min et al. (2023) · Nature Electronics 6, 630–641 · [Journal DOI](https://doi.org/10.1038/s41928-023-00996-y) · [425 citations](https://openalex.org/works/W4384927833)

[Source PDF](https://epub.jku.at/obvulioa/content/titleinfo/9003119/full.pdf) · [Fig. 3 · PDF p. 39](https://epub.jku.at/obvulioa/content/titleinfo/9003119/full.pdf#page=39) · [Accepted manuscript from Johannes Kepler University Linz (rotate PDF pages 37–40 clockwise)](https://epub.jku.at/obvulioa/content/titleinfo/9003119/full.pdf)

**Show when harvested power covers demand**

Fig. 3f plots capacitor voltage above the power drawn by sensing and radio bursts on the same time axis. That pairing lets readers check the energy budget before Fig. 4g follows a wearer through a day of changing light and activity.

During the 12-hour trial, the interval between multiplexed readings increased from 8 to 60 seconds under dimmer evening lighting.

Cited by Mahato et al. (2024) in *Nature Electronics*, [Hybrid multimodal wearable sensors for comprehensive health monitoring](https://doi.org/10.1038/s41928-024-01247-4).

### Nat-Electron-04 · Low-loss interconnects for modular superconducting quantum processors

Niu et al. (2023) · Nature Electronics 6, 235–241 · [Journal DOI](https://doi.org/10.1038/s41928-023-00925-z) · [184 citations](https://openalex.org/works/W4321076636)

[Source PDF](https://www.osti.gov/servlets/purl/1989368) · [Fig. 2 · PDF p. 11](https://www.osti.gov/servlets/purl/1989368#page=11) · [Accepted manuscript from the US Department of Energy archive](https://www.osti.gov/servlets/purl/1989368)

**Map variation to physical links**

Fig. 2a draws the tenth standing-wave mode directly on the cable to show why the wire bond sits at a current node. Panels c–f arrange the four decay plots around the central module, so readers can match each lifetime to a physical link.

For the eleventh mode, the lifetime ranges from 2.6 to 26.4 microseconds across the four links, and the quoted quality factor of 810,000 is the best result.

Cited by Knörzer et al. (2026) in *Reports on Progress in Physics*, [Distributed quantum information processing: a review of recent progress](https://doi.org/10.1088/1361-6633/ae74e0).

## Nature Photonics

Which figure connects the physical mechanism to the measured optical performance?

### Nat-Photon-01 · Massively scalable Kerr comb-driven silicon photonic link

Rizzo et al. (2023) · Nature Photonics 17, 781–790 · [Journal DOI](https://doi.org/10.1038/s41566-023-01244-7) · [288 citations](https://openalex.org/works/W4382726075)

[Full PDF](papers/Nat-Photon/01-Rizzo-2023-Kerr-Comb-Link.pdf) · [Fig. 5 · PDF p. 7](papers/Nat-Photon/01-Rizzo-2023-Kerr-Comb-Link.pdf#page=7) · [Published article](https://www.nature.com/articles/s41566-023-01244-7.pdf)

**Show which channels were tested together**

Figure 2 exposes the constraint in a single bus. Figure 3 shows the architectural change. Read the 32 eye diagrams in Fig. 4 together with the error-rate tests in Fig. 5.

The authors characterized the 32 channels individually. The simultaneous test in Fig. 5b covers two adjacent channels.

Cited by Corcoran et al. (2025) in *Nature Photonics*, [Optical microcombs for ultrahigh-bandwidth communications](https://doi.org/10.1038/s41566-025-01662-9).

### Nat-Photon-02 · Surpassing the nonlinear conversion efficiency of soliton microcombs

Helgason et al. (2023) · Nature Photonics 17, 992–999 · [Journal DOI](https://doi.org/10.1038/s41566-023-01280-3) · [252 citations](https://openalex.org/works/W4386324871)

[Full PDF](papers/Nat-Photon/02-Helgason-2023-Soliton-Efficiency.pdf) · [Fig. 2 · PDF p. 4](papers/Nat-Photon/02-Helgason-2023-Soliton-Efficiency.pdf#page=4) · [Published article](https://www.nature.com/articles/s41566-023-01280-3.pdf)

**Connect the predicted operating region to the device**

Figure 1 isolates the pump resonance as the design variable. Figure 2 maps the predicted operating region. Figures 3–4 show how the device enters that region and what it produces.

The reported efficiency above 50% covers optical pump-to-comb conversion. A wall-plug efficiency claim would also require the electrical input power.

Cited by Zhang et al. (2024) in *npj Nanophotonics*, [Advances in resonator-based Kerr frequency combs with high conversion efficiencies](https://doi.org/10.1038/s44310-024-00030-9).

### Nat-Photon-03 · Broadband optical fibre with an attenuation lower than 0.1 decibel per kilometre

Petrovich et al. (2025) · Nature Photonics 19, 1203–1208 · [Journal DOI](https://doi.org/10.1038/s41566-025-01747-5) · [252 citations](https://openalex.org/works/W4413882850)

[Full PDF](papers/Nat-Photon/03-Petrovich-2025-Hollow-Core-Fibre.pdf) · [Fig. 4 · PDF p. 5](papers/Nat-Photon/03-Petrovich-2025-Hollow-Core-Fibre.pdf#page=5) · [Published article](https://www.nature.com/articles/s41566-025-01747-5.pdf)

**Give predictions their own figure**

Figure 1 validates the model. Figure 2 characterizes the fabricated fibre, Fig. 3 compares alternatives and Fig. 4 reserves a separate space for predictions.

The 0.091 dB/km value applies at 1,550 nm. The broader 66 THz interval uses a 0.2 dB/km threshold.

Cited by Borzycki (2026) in *Photonics*, [Recent Progress in Development of Hollow-Core Fibers for Telecommunications and Data Transmission Applications](https://doi.org/10.3390/photonics13050494).

### Nat-Photon-04 · Video-rate hyperspectral camera based on a CMOS-compatible random array of Fabry–Pérot filters

Yako et al. (2023) · Nature Photonics 17, 218–223 · [Journal DOI](https://doi.org/10.1038/s41566-022-01141-5) · [240 citations](https://openalex.org/works/W4317815839)

[Source PDF](https://link.springer.com/content/pdf/10.1038/s41566-022-01141-5.pdf) · [Fig. 4 · PDF p. 5](https://link.springer.com/content/pdf/10.1038/s41566-022-01141-5.pdf#page=5) · [Published article](https://link.springer.com/content/pdf/10.1038/s41566-022-01141-5.pdf)

**Pair real scenes with a controlled benchmark**

Figures 1–2 connect the mask design to the fabricated filters. Figure 3 shows real scenes. Figure 4 makes reconstruction errors visible against known images.

The benchmark in Fig. 4 uses simulated inputs from datasets. It answers a different question from the camera captures in Fig. 3.

Cited by Xue et al. (2024) in *Advanced Science*, [Advances in Miniaturized Computational Spectrometers](https://doi.org/10.1002/advs.202404448).

## Nature Communications

How do the authors divide a system claim into experiments that a reader can check separately?

### Nat-Commun-01 · Planar chiral metasurfaces with maximal and tunable chiroptical response driven by bound states in the continuum

Shi et al. (2022) · Nature Communications 13, article 4111 · [Journal DOI](https://doi.org/10.1038/s41467-022-31877-1) · [683 citations](https://openalex.org/works/W4285592030)

[Full PDF](papers/Nat-Commun/01-Shi-2022-Chiral-Metasurfaces.pdf) · [Fig. 4 · PDF p. 6](papers/Nat-Commun/01-Shi-2022-Chiral-Metasurfaces.pdf#page=6) · [Published article](https://www.nature.com/articles/s41467-022-31877-1.pdf)

**Separate two routes to the same effect**

Figure 3 changes the illumination symmetry. Figure 4 changes the structure. Keeping those experiments apart lets readers distinguish two routes to chirality.

For the nonlinear response, distinguish the predicted circular dichroism of 0.99 from the measured 0.81 in Fig. 5.

Cited by Muhammad et al. (2024) in *Light: Science & Applications*, [Radiationless optical modes in metasurfaces: recent progress and applications](https://doi.org/10.1038/s41377-024-01548-5).

### Nat-Commun-02 · Microcomb-based integrated photonic processing unit

Bai et al. (2023) · Nature Communications 14, article 66 · [Journal DOI](https://doi.org/10.1038/s41467-022-35506-9) · [445 citations](https://openalex.org/works/W4313596643)

[Full PDF](papers/Nat-Commun/02-Bai-2023-Photonic-Processor.pdf) · [Fig. 2 · PDF p. 4](papers/Nat-Commun/02-Bai-2023-Photonic-Processor.pdf#page=4) · [Published article](https://www.nature.com/articles/s41467-022-35506-9.pdf)

**Validate the operation before the workload**

After the architecture in Fig. 1, Fig. 2 checks the weighted operation. Figures 3–4 then test image processing and a convolutional layer. Each step validates a different claim.

The image experiment uses an off-chip detector and an oscilloscope. Identify where computation ends and readout begins.

Cited by Farmakidis et al. (2024) in *Nature Reviews Electrical Engineering*, [Integrated photonic neuromorphic computing: opportunities and challenges](https://doi.org/10.1038/s44287-024-00050-9).

### Nat-Commun-03 · Phototunable chip-scale topological photonics: 160 Gbps waveguide and demultiplexer for THz 6G communication

Kumar et al. (2022) · Nature Communications 13, article 5404 · [Journal DOI](https://doi.org/10.1038/s41467-022-32909-6) · [296 citations](https://openalex.org/works/W4295949255)

[Full PDF](papers/Nat-Commun/03-Kumar-2022-THz-Demultiplexer.pdf) · [Fig. 4 · PDF p. 7](papers/Nat-Commun/03-Kumar-2022-THz-Demultiplexer.pdf#page=7) · [Published article](https://pmc-oa-opendata.s3.amazonaws.com/PMC9478161.1/PMC9478161.1.pdf)

**Keep link and demultiplexer rates distinct**

Figure 2 characterizes the waveguide. Figure 3 introduces the coupled cavity, and Fig. 4 tests channel separation and video transmission. Give the two configurations separate claims.

The 160 Gbit/s demonstration is a single-channel link. The demultiplexing experiment uses 40 Gbit/s signals.

Cited by Zhao et al. (2025) in *Research*, [Topological and Reconfigurable Terahertz Metadevices](https://doi.org/10.34133/research.0882).

### Nat-Commun-04 · Intelligent metasurface system for automatic tracking of moving targets and wireless communications based on computer vision

Li et al. (2023) · Nature Communications 14, article 989 · [Journal DOI](https://doi.org/10.1038/s41467-023-36645-3) · [225 citations](https://openalex.org/works/W4321483002)

[Full PDF](papers/Nat-Commun/04-Li-2023-Target-Tracking.pdf) · [Fig. 7 · PDF p. 8](papers/Nat-Commun/04-Li-2023-Target-Tracking.pdf#page=8) · [Published article](https://www.nature.com/articles/s41467-023-36645-3.pdf)

**Test tracking and communication separately**

Figures 2–3 establish the radio hardware, Fig. 4 introduces the vision and control system, and Figs. 6–7 distinguish signal detection from an actual communication test.

The moving targets are model cars in a controlled setup. Claims about tracking should retain those conditions.

Cited by Wang et al. (2025) in *Research*, [Recent Advances in Metasurfaces: From THz Biosensing to Microwave Wireless Communications](https://doi.org/10.34133/research.0820).

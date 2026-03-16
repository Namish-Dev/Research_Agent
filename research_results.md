# Research Results: Underwater sea life detection with YOLOv8

## Subtasks (8 generated)

### 1. Underwater Dataset Collection and Annotation  (Priority 1)

Gather a comprehensive dataset of underwater images featuring various sea life species, ensuring diverse conditions (depth, clarity, lighting). Annotate bounding boxes for detection tasks, addressing challenges like occlusion and small objects.

**Keywords:** underwater dataset collection, sea life annotation, marine object detection dataset

---

### 2. Image Preprocessing for Underwater Conditions  (Priority 2)

Develop and apply preprocessing techniques to mitigate underwater image degradation, such as color cast correction, haze removal, and noise reduction, to improve input quality for YOLOv8.

**Keywords:** underwater image enhancement, color correction algorithms, marine image preprocessing

---

### 3. YOLOv8 Architecture Optimization for Underwater Detection  (Priority 1)

Adapt the YOLOv8 model architecture to better suit underwater detection tasks, potentially by modifying backbone, neck, or head components to handle small objects and low contrast.

**Keywords:** YOLOv8 architecture modification, underwater object detection model, YOLO for marine environments

---

### 4. Training Protocol and Hyperparameter Optimization  (Priority 2)

Design a robust training regimen including data augmentation specific to underwater scenarios, and fine-tune hyperparameters like learning rate, batch size, and optimizer settings for optimal performance.

**Keywords:** YOLOv8 training strategies, hyperparameter tuning underwater, data augmentation underwater

---

### 5. Evaluation Metrics and Benchmarking  (Priority 3)

Establish appropriate evaluation metrics (e.g., mAP, precision-recall) tailored to underwater detection challenges, and benchmark against existing models and datasets to validate improvements.

**Keywords:** underwater detection evaluation, YOLOv8 benchmark metrics, marine object detection assessment

---

### 6. Real-time Implementation and Deployment Strategies  (Priority 4)

Optimize the trained model for real-time inference on edge devices or underwater vehicles, considering computational constraints and power efficiency.

**Keywords:** real-time YOLOv8 deployment, underwater robotics detection, edge computing marine

---

### 7. Handling Class Imbalance and Rare Species  (Priority 3)

Address issues of class imbalance in underwater datasets, where some species may be rare, using techniques like focal loss, oversampling, or synthetic data generation.

**Keywords:** class imbalance object detection, rare species detection YOLO, YOLOv8 loss function adaptation

---

### 8. Multimodal Data Fusion for Enhanced Detection  (Priority 5)

Explore integration of YOLOv8 with other sensor data (e.g., sonar, acoustic) to improve detection accuracy and reliability in challenging underwater environments.

**Keywords:** multimodal underwater detection, sensor fusion YOLO, acoustic-visual detection

---

## Papers Found (20 total)

- **arXiv:** 3
- **Tavily:** 17

### 1. [TAVILY] 

**URL:** https://arxiv.org/html/2506.23505v1

**Abstract/Content:**

adds 1.2 million parameters, while SEM and SDWH module integrations increase YOLOv8n’s FLOPs by approximately 10%. Concurrently, detecting small, obscured, or rare objects persists as a critical limitation: YOLOv9s-SD [jmse13020230] struggles with scallop detection, and Bi2F-YOLO [Liu2025Bi2F-YOLO] exhibits significant accuracy degradation under high occlusion. Advanced frameworks encounter inherent difficulties with infrequent classes: YOLOv9 fails to recognize ’animal crab’ and ’shipwrecks’ during plastic debris detection, and YOLOv7-CHS [jmse11101949] exhibits constrained effectiveness for minute targets [...] of separate enhancement (latency, artifacts, generalization issues), recent work prioritizes end-to-end detection. This has spurred numerous adaptations of efficient architectures, particularly YOLO variants: YOLOv5 [YOLOv5-based-Enhanced] demonstrated feasibility for specific tasks like seaweed detection, while advanced YOLOv8 derivatives introduced key innovations: FEB-YOLOv8 [FEB-YOLOv8] incorporated Partial Convolution and Efficient Multi-Scale Attention for lightweight efficiency; CSTC-YOLOv8 [CSTC-YOLOv8] integrated Coordinate Attention and Swin Transformers for small object detection; and ALW-YOLOv8n [ALW-YOLOv8n] employed ADown and Large Separable Kernel Attention. Beyond YOLO, YSOOB [YSOOB] proposed a novel Multi-Spectrum Wavelet Encoder to handle degradation in the frequency [...] #### 4.2.1 UDD Dataset [liu2021new]

This dataset addresses severe class imbalance in underwater harvesting scenarios through Poisson GAN augmentation. Derived from 1,827 original 4K images captured at 8-15m depths near Zhangzidao, China, it employs Poisson blending to generate 18,661 synthetic images containing 129,396 instances across three commercially valuable species: sea urchin, sea cucumber, and scallop. Key contributions include automated minority-class instance insertion with natural appearance preservation and dual-restriction loss for artifact suppression. Designed for robotic harvesting systems, the dataset mitigates extreme class imbalance by reducing the sea urchin-to-scallop ratio from 48:1 to 10.5:1 while preserving authentic seabed textures.

---

### 2. [TAVILY] 

**URL:** https://www.oaepublish.com/articles/ces.2023.19

**Abstract/Content:**

Figure 9. Qualitative comparison results on the dense small objects under low contrast scenario

In Figure 7, we showcase the detection outcomes of ground truth bounding boxes, YOLOv8, Cascade RCNN, and AWF-YOLO. It is evident from the illustration that YOLOv8 and Cascade RCNN fail to detect certain sea cucumbers, starfish, and sea urchins. Particularly in underwater blurry environments, their performance exhibits poor noise resilience. In comparison, AWF-YOLO demonstrates superior recall and accuracy in detecting low-contrast underwater objects, thereby exhibiting heightened noise resilience. [...] ### 3.6. Perceptual comparisons

Our proposed AWF-YOLO effectively solves the problem of low detection accuracy caused by dense small objects and underwater scenes with low contrast. To visually demonstrate the effectiveness of our method, we prepare image sets representing three different scenes: dense small objects, low contrast, and dense small objects at low contrast. For each scene, we choose three representative images. We apply the YOLOv8 method and our AWF-YOLO method to detect the objects in each scene. The results are shown in Figure 7, 8, and 9.

Figure 7. Qualitative comparison results on the low contrast scenario

Figure 8. Qualitative comparison results on the dense small objects scenario [...] From Table 2 and Table 3, it is evident that the incorporation of the small detection head, AWFE architecture, and AWFPN architecture in both YOLOv5 and YOLOv8 frameworks leads to significant improvements in performance metrics. These results demonstrate the effectiveness of each module in our approach.

To provide a more intuitive demonstration of the significance of each module, we conducted tests in three distinct scenarios: low-contrast scenes, dense small object scenes, and low-contrast dense small object scenes. As our baseline, we employed YOLOv8 and subsequently incrementally integrated modules while applying visual processing. The experimental findings are showcased in Figure 6.

Figure 6. Visualization of ablation effect.

---

### 3. [TAVILY] 

**URL:** https://gsarpublishers.com/wp-content/uploads/2024/12/GSARJMS2372024-Gelary-script.pdf

**Abstract/Content:**

the dataset was laid with the "Sea Animals Image Dataset" which is also available on Kaggle. This initial dataset included 496 images each for eel and fish (including lionfish), along with 500 images for lobster and 846 images for jellyfish. To enrich the model's adaptability and extend its capabilities, the dataset underwent a substantial expansion. Additional images were curated from diverse online repositories such as Fathomnet and images.cv. Manual annotation using Roboflow ensured precise labeling for each image . Leveraging Roboflow's capabilities, image augmentation techniques were applied, encompassing adjustments for noise, brightness, saturation, and exposure. Preprocessing steps involved auto-orientation and resizing to a standardized 640x640 pixels. The final dataset, a result [...] will concentrate on enhancing the model's adaptability to diverse lighting conditions and meticulously refining its competence in identifying and categorizing multiple instances of objects. This commitment seeks to solidify the model's performance in real-world scenarios, reinforcing its utility across a spectrum of applications. Looking ahead, our exploration extends beyond the confines of the current YOLOv8 architecture. The incorporation of advanced algorithms or techniques holds considerable promise. Future endeavors will focus on innovative approaches to data augmentation and preprocessing, tailored meticulously for underwater settings. This refinement aims to unlock additional potential, fortifying the model's robustness in intricate and challenging conditions. The extensibility of [...] Object Detection and Domain Generalization." 23 Dec. 2023, arXiv:2312.15275. 2. Knausgård, Kristian Muri; Wiklund, Arne; Sørdalen, Tonje Knutsen; Halvorsen, Kim Tallaksen; Kleiven, Alf Ring; Jiao, Lei; Goodwin, Morten. (2022). "Temperate fish detection and classification: a deep learning based approach." Applied Intelligence, 52(6), 6988-7001. 3. Kaiyue Liu, Qi Sun, Daming Sun, Mengduo Yang, Nizhuan Wang, ―Underwater target detection based on improved YOLOv7‖, 14 Feb 2023, arXiv:2302.06939 4. Andre Jesus, Claudio Zito, Claudio Tortorici, Eloy Roura, Giulia De Masi, ―Underwater Object Classification and Detection: first results and open challenges‖. 4 Jan 2022, arXiv:2201.00977. 5. Xu, S., Zhang, M., Song, W., Mei, H., He, Q., Liotta, A., "A systematic review and analysis of deep

---

### 4. [TAVILY] 

**URL:** https://www.ijfmr.com/papers/2023/6/10565.pdf

**Abstract/Content:**

and contain different environments and conditions under the water. The data set has 4 categories i.e.; fishes, plants, rocks, and seabed. There are 500 images in the data set and the data set is divided into 346 images of training and 154 images of testing data sets. 2.2. YOLO-V8 YOLO v8 is the latest iteration in the YOLO series of real-time object detectors, offering cutting-edge performance in terms of accuracy and speed. It includes five variants i.e.; YOLO v8n, YOLO v8s, YOLO v8m, YOLO v8l, and YOLO v8x whose sizes and other parameters increase gradually as they increase. An image is first processed by the backbone for feature extraction, followed by the neck for feature fusion, and finally is outputted as the head for the prediction of objects. This working model is integrated with [...] life species, reservoirs, minerals, oil, and more. Underwater marine life encompasses a rich diversity of species, many of which remain undocumented due to the challenges of deep sea exploration. when we go deeper into oceans, this is very dangerous to human lives. There are many cases happening in the water.  The application of machine learning can revolutionize the study of these species by analyzing vast amounts of data collected from underwater sensors, autonomous under-water vehicles (AUVs), and remotely operated vehicles (ROVs). This paper outlines the potential of ML in advancing our understanding of marine ecosystems. YOLO v8 appears to be a combination of design elements and techniques from recent object detection and instance segmentation models such as YOLO X, YOLO v6, YOLO v7, [...] proposed to improve the performance of a modified YOLO v5 network for underwater object detection: International Journal for Multidisciplinary Research (IJFMR) E-ISSN: 2582-2160 ● Website: www.ijfmr.com ● Email: editor@ijfmr.com IJFMR230610565 Volume 5, Issue 6, November-December 2023 2 1. TC-YOLO is integrated with YOLO V8 to improve the quality of the network to get improved images with better resolutions and enhanced picture quality. 2. SAM is used as an integration algorithm to provide better real-time segmentation of images. 2.1. Data-set We used a test and train data-set approach to pre-train our model. We used a custom data set to pre-train the model. The images in the data set are from different sources from the internet and contain different environments and conditions under the

---

### 5. [TAVILY] 

**URL:** https://www.sciencedirect.com/science/article/pii/S2090447924006087

**Abstract/Content:**

Underwater litter has been a major issue in preserving the marine ecosystem. Human waste is deposited into lakes, rivers, and seas which leads to polluted water. The underwater litter harms aquatic life and pollutes water bodies and ecosystems. Therefore, there is a need for effective and efficient methods for detecting underwater litter. An improved YOLOV8s model is proposed for the detection of underwater litter. The fine-tuning of all the YOLOV8 variants was performed to choose the best model i.e. YOLOV8s. OFAT technique examines how various configurations affect the performance of the optimized YOLOV8s model. YOLOV8s was used to optimize and tune the hyperparameters of the model. Additionally, two hyperparameter tuning techniques were compared, and the results demonstrated that the [...] used in the proposed study to test the proposed optimized YOLOV8s model. In terms of effectiveness and efficiency, the UW\_Garbage\_Debris\_Dataset gave better results in comparison with the studies of literature. Furthermore, the research synthesis was conducted which shows the overall model’s performance is outstanding. Future research should try various optimizers, batch sizes, and learning rates, as well as other hyperparameters tuning techniques. [...] ## Keywords

YOLOV8s

Artificial Intelligence

Underwater Garbage Detection

Hyper Parameters Tuning

Optimization

Object Detection

Deep Learning

Underwater Litter Detection

## Cited by (0)

Faiza Rehman is currently pursuing the MSIT degree from Government College University Faisalabad, Pakistan. Her research interests include artificial intelligence, robotics, cyber security, LLM and e-health.

---

### 6. [ARXIV] SOD-YOLOv8 -- Enhancing YOLOv8 for Small Object Detection in Traffic Scenes

**URL:** https://arxiv.org/pdf/2408.04786v1

**Authors:** Boshra Khalili, Andrew W. Smyth

**Published:** 2024-08-08T23:05:25+00:00

**Abstract/Content:**

Object detection as part of computer vision can be crucial for traffic management, emergency response, autonomous vehicles, and smart cities. Despite significant advances in object detection, detecting small objects in images captured by distant cameras remains challenging due to their size, distance from the camera, varied shapes, and cluttered backgrounds. To address these challenges, we propose Small Object Detection YOLOv8 (SOD-YOLOv8), a novel model specifically designed for scenarios involving numerous small objects. Inspired by Efficient Generalized Feature Pyramid Networks (GFPN), we enhance multi-path fusion within YOLOv8 to integrate features across different levels, preserving details from shallower layers and improving small object detection accuracy. Also, A fourth detection layer is added to leverage high-resolution spatial information effectively. The Efficient Multi-Scale Attention Module (EMA) in the C2f-EMA module enhances feature extraction by redistributing weights and prioritizing relevant features. We introduce Powerful-IoU (PIoU) as a replacement for CIoU, focusing on moderate-quality anchor boxes and adding a penalty based on differences between predicted and ground truth bounding box corners. This approach simplifies calculations, speeds up convergence, and enhances detection accuracy. SOD-YOLOv8 significantly improves small object detection, surpassing widely used models in various metrics, without substantially increasing computational cost or latency compared to YOLOv8s. Specifically, it increases recall from 40.1\% to 43.9\%, precision from 51.2\% to 53.9\%, $\text{mAP}_{0.5}$ from 40.6\% to 45.1\%, and $\text{mAP}_{0.5:0.95}$ from 24\% to 26.6\%. In dynamic real-world traffic scenes, SOD-YOLOv8 demonstrated notable improvements in diverse conditions, proving its reliability and effectiveness in detecting small objects even in challenging environments.

---

### 7. [TAVILY] 

**URL:** https://iarjset.com/wp-content/uploads/2025/05/IARJSET.2025.125227.pdf

**Abstract/Content:**

environments such as rivers, lakes, and oceans. The dataset includes diverse object categories and environmental conditions like low light, turbidity, and varied backgrounds to enhance model robustness. IARJSET International Advanced Research Journal in Science, Engineering and Technology Impact Factor 8.066Peer-reviewed & Refereed journalVol. 12, Issue 5, May 2025 DOI: 10.17148/IARJSET.2025.125227 © IARJSET This work is licensed under a Creative Commons Attribution 4.0 International License 1335 ISSN (O) 2393-8021, ISSN (P) 2394-1588 Fig -1: Types of Wastes IV. METHODOLOGY Fig -2: Flowchart of Personality Prediction 1.3 DATA COLLECTION This phase involves collecting a diverse dataset of underwater images or video frames containing debris like plastic bottles, fishing nets, bags, and [...] Effective machine-learning algorithms are vital for the successful navigation of underwater environments and the intelligent recognition of objects in murky waters. The advancement of modern society has led to increased pollution in marine ecosystems, particularly in oceans, rivers, and lakes, which threatens our precious water resources. Despite existing environmental regulations, solid waste, including refuse and debris, continues to be directly dumped into the ocean, negatively affecting the survival and health of marine life. Consequently, it is imperative to employ suitable methods for the precise detection and analysis of features in these specific environments. In this study, we have utilized the YoloV8 algorithm for underwater waste detection, utilizing a dataset comprising 5096 [...] bottles, bags, nets, and cans, even under low visibility, turbidity, or cluttered backgrounds. Its optimized architecture ensures high speed and accuracy while remaining computationally efficient. The system runs effectively on standard hardware, including Jetson Nano or Raspberry Pi with accelerators, making it affordable and accessible for small organizations and NGOs. The system merges efficiency, affordability, and adaptability for impactful marine waste detection. DATASETS The dataset for underwater garbage detection with YOLOv8 consists of annotated images or video frames featuring debris like plastic bottles, bags, cans, and fishing nets. These images are captured from underwater cameras, ROVs, or drones in real aquatic environments such as rivers, lakes, and oceans. The dataset

---

### 8. [TAVILY] 

**URL:** https://link.springer.com/article/10.1007/s44295-024-00023-6

**Abstract/Content:**

Currently, most datasets used for underwater object detection tasks focus on marine organisms. The TrashCan (Hong et al. 2020 Trashcan: a semantically-segmented dataset towards visual detection of marine debris. Preprint at arXiv:2007.08097")) dataset consists mainly of underwater garbage, with annotations in the form of instance-segmented annotations containing bitmaps with masks. TrashCan consists of 7212 annotated images, including images of underwater debris, underwater robots, and various underwater animals and plants. This dataset uses bounding boxes and segmentation labels for annotation, which can be used for underwater object detection and segmentation tasks. Figure 5 shows the original image of the TrashCan dataset.

Fig. 5 [...] ")) underwent a reorganization that involved collecting and reannotating various existing underwater datasets, including URPC2017, URPC2018, URPC2019, and other datasets previously published in underwater robot competitions. After eliminating excessively similar images, the resulting dataset consists of 7782 underwater images, comprising 6671 images for training and 1111 images for testing. The DUO dataset specifically focuses on four categories of marine organisms: sea cucumbers, thorns, scallops, and starfish. The annotations have been refined to improve the accuracy of underwater object detection. A selection of original images from the DUO dataset’s training and testing sets can be found in Fig. 7. As shown in the figure, (a) represents an original image from the [...] covered data collection techniques for aquatic animals, such as fish, shrimp, and sea cucumbers; comparison of underwater object detection datasets; preprocessing methods for underwater image data; different underwater object detection technologies; and the application of deep learning in detection and tracking.

---

### 9. [TAVILY] 

**URL:** https://ijrpr.com/uploads/V6ISSUE12/IJRPR57248.pdf

**Abstract/Content:**

feature extraction; hence, it is suitable for an underwater environment. Higher contrast enhances feature extraction. This validates the proposed workflow: Lightweight Enhancement → YOLOv8 Detection → Alert System 3. Methodology This project proposes a sequential enhancement–detection framework designed for underwater visual analysis. The methodology consists of four stages: (i) preprocessing and colour correction, International Journal of Research Publication and Reviews, Vol 6, Issue 12, pp 1778-1784 December, 2025 1780 (ii) contrast and illumination enhancement, (iii) species detection using YOLOv8, and (iv) alert generation for abnormal objects. 3.1 Input Acquisition Underwater images often suffer from colour attenuation, low contrast, and uneven illumination. All input images in this [...] contrast, and visual structure. Keywords: Underwater Image Enhancement, YOLOv8, Marine Species Detection, Computer Vision, OpenCV Preprocessing, Image Quality Assessment, PSNR, SSIM, Deep Learning, Object Detection. 1.Introduction Underwater imaging is an essential function in marine research, ocean exploration, and monitoring of the ocean environment. The usual underwater images suffer greatly due to degradation brought about by absorption, scattering, turbidity, and colour distortion of light. These issues reduce visibility, contrast, and structural details, thus making both manual analysis and automated computer-vision models highly unreliable. Traditional enhancement techniques, including Histogram Equalization, CLAHE, and white balancing, offer only partial improvement. This is [...] visuals. These enhanced images are then processed in Ultralytics YOLOv8-a very powerful deep learning model, state-of-the-art for object detection-and have been performing with high accuracy regarding the detection of underwater objects like fish and any other marine species. To enhance its reliability further, an Alert Module is part of the system to verify if such detected objects belong to the classes the model has gone through during training. If the image includes unknown species, irrelevant objects, or no valid detections, the system itself warns the user. This prevents wrong results from being considered and ensures that only meaningful images taken underwater are considered. These metrics quantify improvements in luminance, contrast, and visual structure. Keywords: Underwater

---

### 10. [TAVILY] 

**URL:** https://arxiv.org/html/2509.17561v1

**Abstract/Content:**

Although prior UOD research has focused heavily on refining model architectures tailored for underwater conditions such as backbone and attention layer modifications fayaz\_underwater\_2022 , nguyen\_improve\_2025  and preprocessing techniques chen\_underwater\_2024(1) , relatively few studies delve into why model performance degrades under real-world underwater distortions. [...] rows: clean-water images can add unintended textures, noisy images hide details, and enhanced images often restore clarity and boost confidence. These shifts underline how sensitive object detection is to image quality, and how choosing the right enhancement method can make a critical difference in challenging underwater settings. [...] The contributions of this work are as follows:

We conduct one of the first systematic robustness evaluations of recent YOLO models (YOLOV8, YOLOV9, YOLOV10, YOLO11, YOLOV12) under diverse and challenging underwater conditions, providing clear insights into why detection performance declines in noisy and distorted environments.

We establish a clear link between low-level feature degradation, covering texture, edges, and color, and detection accuracy through a targeted sensitivity analysis of critical underwater distortions such as noise. Furthermore, we show that class imbalance is primarily driven by image count and instance frequency, with object appearance playing only a secondary role.

---

### 11. [TAVILY] 

**URL:** https://arxiv.org/pdf/2506.23505

**Abstract/Content:**

Designed for robotic harvesting systems, the dataset mitigates ex-treme class imbalance by reducing the sea urchin-to-scallop ratio from 48:1 to 10.5:1 while preserving authentic seabed textures. [...] learning rates, which effectively accommodated three key underwater data irregularities: extreme class imbalance where echinus domi-nates 67.3 percent of Diverse Underwater Objects instances versus scallop at just 2.4 percent, heterogeneous lighting conditions with Secchi depth variations be-tween 0.5 and 8 meters in Brackish, and turbidity-induced feature inconsistency across frames. SGD fixed learning rate caused persistent oscillations during late-stage training, particularly when learning fine-grained features for small targets, resulting in a 1.1 percentage point deficit in mAP at IoU 0.5. AdamW decoupled weight decay of five times ten to the power of negative four and additionally prevented overfitting to dominant classes while maintaining precision on rare species, demonstrating [...] Table 1. Summary of underwater object detection datasets Dataset Images Instances Classes UDD 18,661 129,396 3 Brackish 14,518 25,613 6 URPC2019 5,786 -4 DUO 7,782 74,515 4 10 Tinh Nguyen UDD Dataset  This dataset addresses severe class imbalance in under-water harvesting scenarios through Poisson GAN augmentation. Derived from 1,827 original 4K images captured at 8-15m depths near Zhangzidao, China, it employs Poisson blending to generate 18,661 synthetic images containing 129,396 instances across three commercially valuable species: sea urchin, sea cucumber, and scallop. Key contributions include automated minority-class instance inser-tion with natural appearance preservation and dual-restriction loss for artifact suppression. Designed for robotic harvesting systems, the dataset

---

### 12. [ARXIV] Real-Time Sound Event Localization and Detection: Deployment Challenges on Edge Devices

**URL:** https://arxiv.org/pdf/2409.11700v1

**Authors:** Jun Wei Yeow, Ee-Leng Tan, Jisheng Bai, Santi Peksi, Woon-Seng Gan

**Published:** 2024-09-18T04:46:17+00:00

**Abstract/Content:**

Sound event localization and detection (SELD) is critical for various real-world applications, including smart monitoring and Internet of Things (IoT) systems. Although deep neural networks (DNNs) represent the state-of-the-art approach for SELD, their significant computational complexity and model sizes present challenges for deployment on resource-constrained edge devices, especially under real-time conditions. Despite the growing need for real-time SELD, research in this area remains limited. In this paper, we investigate the unique challenges of deploying SELD systems for real-world, real-time applications by performing extensive experiments on a commercially available Raspberry Pi 3 edge device. Our findings reveal two critical, often overlooked considerations: the high computational cost of feature extraction and the performance degradation associated with low-latency, real-time inference. This paper provides valuable insights and considerations for future work toward developing more efficient and robust real-time SELD systems

---

### 13. [TAVILY] 

**URL:** https://pmc.ncbi.nlm.nih.gov/articles/PMC12846078/

**Abstract/Content:**

The marine environment exhibits significant complexity. Under conditions of dense ship traffic, nighttime, overcast days, or adverse sea states, visible light images often feature cluttered backgrounds and low contrast between targets and the background. Additionally, marine targets, particularly distant ships, frequently appear as small-scale objects with substantial variations in size. More complexly, ships generally exhibit asymmetric geometric characteristics: cargo ships and oil tankers typically have a slender structure, whereas tugboats and patrol boats may appear nearly rectangular or short and wide. This asymmetry results in significant morphological differences in ship appearances under different viewing angles, orientations, and imaging distances. For instance, the long axis of [...] The above mechanistic deficiencies result in YOLOv8’s inadequate capture of global contextual information and direction-sensitive features for small-scale and asymmetric geometric targets on the sea surface from long distances: On one hand, the model struggles to effectively perceive long-range dependencies between targets and backgrounds, leading to limitations in feature extraction and localization accuracy for small targets in complex marine environments with low contrast and significant scale variations, which can easily result in missed detections or false positives. On the other hand, its preconceived symmetry in target morphology makes it unable to adapt to the visual saliency differences in width-to-length directions caused by the nonsymmetric aspect ratios of ships, thereby [...] Despite the remarkable progress of YOLO-based methods in object detection, they still exhibit certain limitations when applied to complex marine scenarios. Firstly, in terms of multi-scale and asymmetric target adaptation, the 3 × 3 convolutional layers in YOLOv8, with their fixed receptive fields, tend to face challenges in capturing the contextual dependencies of small targets and accurately modeling the geometric characteristics of slender maritime targets. Secondly, regarding feature fusion, the static upsampling mechanism commonly used in existing YOLO architectures may lead to the loss of fine-grained edge information for small ships, which stands in contrast to the improved performance brought by dynamic feature fusion techniques . Thirdly, the issue of regression stability for

---

### 14. [TAVILY] 

**URL:** https://jestec.taylors.edu.my/Vol%2020%20Issue%201%20February%202025/20_1_11.pdf

**Abstract/Content:**

in maritime environments. This study focuses on the performance of different object detection algorithms and its respective variants: YOLOv8 and Faster-RCNN across two specialised maritime datasets: the SeaShip and Sea Maritime Dataset (SMD). Through comprehensive intra-domain and cross-domain evaluations, we analysed the models' precision, recall, and mean Average Precision (mAP) metrics over 50 training epochs. Notably, the YOLOv8x variant demonstrated exceptional adaptability to the SMD dataset, achieving high precision and recall rates with scores of 98.3% and 96.1%respectively. Whilst the YOLOv8m variant was more effective on the SeaShip dataset. The Faster R-CNN X101-FPN model variant shared similar metrics to the intra-domain evaluations for the YOLO comparisons, however showed [...] across epoch step (b) SeaShip-model recall across epoch step. Table 4 provides a comparative analysis of the YOLOv8x and YOLOv8m variants on the SMD and SeaShip datasets, respectively. This table highlights the performance metrics of each variant, showing how well each adapts to different maritime environments. The YOLOv8x variant demonstrates remarkable effectiveness on the SMD dataset with higher precision and mAP scores compared to YOLOv8m, suggesting its suitability for environments like SMD. Conversely, YOLOv8m shows superior performance metrics on the SeaShip dataset, emphasising its adaptability to different maritime contexts. Table 4. Evaluated control models for YOLOv8 models. Metrics Dataset SMD-YOLOv8x SeaShip-YOLOv8m Precision 0.983 0.913 Recall 0.961 0.889 mAP(50) 0.988 0.954 [...] evaluations for the YOLO comparisons, however showed significant improvement for cross-domain evaluation, noticeable for the SMD model, outperforming its YOLO counterpart with an improvement of 47.9% for the mAP(50) score. Likewise, the SeaShip model had an improvement of 4.48% for the same metric This paper highlights the challenges of applying machine vision in maritime settings due to environmental variability and dataset specificity. The cross-domain analysis revealed significant performance degradation when models were applied outside their training dataset, emphasising the need for robust domain adaptation strategies. Our findings underscore the importance of selecting appropriate object detection algorithms tailored to specific dataset characteristics to optimise object detection

---

### 15. [TAVILY] 

**URL:** https://arxiv.org/html/2509.08490v1

**Abstract/Content:**

Bounding Box Issues:
Most detection methods rely heavily on bounding boxes to locate and classify objects within an image . However, these methods face significant difficulties in underwater environments where objects often overlap or occlude each other. Small, closely packed objects, such as schools of fish or clustered debris, are particularly challenging to differentiate, leading to misclassification or undercounting. In many cases, multiple overlapping objects are inaccurately identified as a single entity within the bounding box, reducing detection precision and limiting the system’s ability to handle complex underwater scenes effectively . [...] Occlusions and Overlapping Objects:
Underwater scenes frequently feature partial or full occlusions, where objects of interest are blocked by marine life, debris, or other environmental elements. These occlusions reduce the visibility of targets and challenge detection models. Overlapping objects, particularly small ones, add another layer of complexity. Traditional bounding box approaches often struggle to differentiate and separate multiple objects within the same region, leading to inaccurate localization or identification . [...] #### 5.2.3 Results and Observations

At the end of 20 epochs, the fine-tuned Florence-2 model demonstrated strong localization capabilities, successfully detecting and localizing small underwater objects. The model excelled in drawing bounding boxes around targets, particularly for challenging classes like starfish and echinus. This highlights the potential of Florence-2 in addressing UOD challenges, especially in identifying small or occluded objects. However, some limitations were observed:

---

### 16. [TAVILY] 

**URL:** https://media.sciltp.com/articles/2504000037/2504000037.pdf

**Abstract/Content:**

2021 URPC2021  10,000 4 Bounding Box UOD sea cucumbers, sea urchins, scallops, starfish 2021 DUO  7,782 4 Bounding Box UOD sea cucumbers, sea urchins, scallops, starfish 2021 UODD  3,194 3 Bounding Box UOD sea cucumbers, sea urchins, scallops 2022 UDD  2,227 3 Bounding Box UOD sea cucumbers, sea urchins, scallops 2017 OUC-Vision  4,400 -Bounding Box USOD 220 individual objects with four pose variations 2019 MUED  8,600 -Bounding Box USOD 430 underwater objects 2020 UFO-120  1,620 -Pixel-Wise labels USOD multiple locations having different water types 2020 USOD  300 -Pixel-Wise labels USOD various underwater objects 2022 USOD10K  10,225 70 Pixel-Wise labels USOD various underwater objects Fish4Knowledge (F4K) dataset  is an extensive collection of fish species, as shown in Figure 2. It [...] We perform a thorough analysis to address these ongoing challenges and provide insightful recommendations.
In addition, we contribute to the research community by introducing a novel underwater object multitask dataset (UOMT). The UOMT dataset is carefully curated and includes various underwater scenes. It offers two essential types of annotation: object detection annotations in the COCO format and salient object detection masks with pixel-level labels. [...] 1) For overlapping objects, they are labeled according to whether they belong to the same category. Objects of the same category are labeled as a whole; objects of different categories are labeled as different categories, and over-lapping parts are treated as edges.
2) For objects with very complex boundaries, such as sea urchins with many sharp spines, we label the outline of each spine as meticulously as possible rather than simply drawing an approximate shape.
3) For some fuzzy or difficult-to-distinguish objects, we correct the annotation results through mutual review among 20 annotators to ensure accuracy and consistency.

---

### 17. [TAVILY] 

**URL:** https://www.mdpi.com/2077-1312/12/11/1991

**Abstract/Content:**

the neck structure of YOLOv8, allowing for better focus on underwater target features and improving multi-scale feature fusion capacity, ultimately boosting detection accuracy and overall model performance. [...] In this study, we propose an advanced deep learning model named YOLOv8-CPG, which is designed to tackle the challenge of low detection accuracy in underwater object detection. This model introduces the C2f module into the backbone architecture of YOLOv8 and utilizes larger convolutional kernels in deeper layers, which, with their greater receptive field, enable the more accurate identification of object contours. This leads to improvements in detection accuracy and efficiency. The model also maintains strong feature extraction capabilities while improving inference speed and efficiency. Additionally, the integration of the PSA attention mechanism and the use of the Gold-YOLO low-level collection-distribution mechanism enhance the neck structure of YOLOv8, allowing for better focus on [...] To address the issue of small underwater targets, we employ the low-level collection-distribution mechanism from the Gold-YOLO architecture to refine the neck structure of YOLOv8. This enhancement bolsters multi-scale feature fusion capabilities, thereby increasing the accuracy of target detection.

---

### 18. [TAVILY] 

**URL:** https://www.frontiersin.org/journals/marine-science/articles/10.3389/fmars.2024.1513740/full

**Abstract/Content:**

low contrast and densely clustered small objects, the model successfully identifies underwater targets. Similarly, in Figures 12C, D, LFN-YOLO demonstrates strong robustness in detecting objects in complex backgrounds with occlusions. [...] Table 4 presents the comprehensive experimental results of LFN-YOLO compared to other models on the TrashCan dataset. Our model achieved a mAP@0.5 of 66.2%, demonstrating a significant advantage in accuracy over other algorithms, while also being more lightweight in terms of model parameters and GFLOPs compared to many real-time detection algorithms. Figure 12 shows the detection results of LFN-YOLO across four different underwater environments in the TrashCan dataset. In particularly challenging conditions where human vision struggles to discern objects that blend almost seamlessly with their surroundings, LFN-YOLO can accurately and effectively detect these targets. As illustrated in Figures 12A, B, even in scenarios with extremely low contrast and densely clustered small objects, the [...] respectively, improving upon YOLOv8 by 2.6%, 1.2%, and 2.1%. Meanwhile, the model reduces parameters and GFLOPs by 15.6% and 19.1%, meeting the requirements for both lightweight design and high precision. This makes it suitable for small underwater object detection and marine species diversity surveys. In the future, we will explore underwater multi-source information fusion, specifically by integrating underwater visible light images with various underwater sensors, such as sonar, to enable the model to perform underwater exploration tasks in low-light or no-light conditions. This approach aims to further enhance the model’s generalization capability and adaptability to diverse environments. At the same time, we will optimize the model end-to-end to improve its real-time detection

---

### 19. [TAVILY] 

**URL:** https://www.mdpi.com/2077-1312/12/5/697

**Abstract/Content:**

In this paper, the YOLOv8  model was selected as the baseline model, and a new lightweight method based on neural network structure search and distillation is proposed to solve the problems of limited computing power, low recognition accuracy, high model complexity, and the high latency of edge nodes in an edge computing environment. Specifically, there are two steps: (1) Use the once for all neural architecture search algorithm and compress the YOLOv8 model backbone network to obtain a backbone network with low model complexity and high accuracy; (2) To compensate for the loss of accuracy, a mixed distillation method is designed, which integrates Channel-wise Distillation (CWD)  and KD  algorithms to achieve a synchronous distillation of the intermediate knowledge layers and to label [...] Figure 1. Edge computing architecture for underwater object detection.

Although edge platforms have natural advantages in performing marine organism detection tasks, due to hardware limitations, performing deep learning inference on mobile edge devices can easily lead to excessive load, thus resulting in an insufficient object detection capability so that the detection requirements cannot be met. In order to enable edge nodes to execute deep learning-based detection algorithms more efficiently, mature deep neural network models can be compressed to obtain lightweight models to better perform edge node computing tasks. [...] ## 7. Edge Computing Platform Applications

This chapter mainly studies the deployment and application of the edge computing platform of the object detection algorithm that was constructed with Jetson Xavier NX (which is shown in Figure 14) as the deployment platform used to improve YOLOv8n. This chapter also shows how the model was accelerated through TensorRT, which further improves the detection speed of the model, as well as how the server framework was used to implement the streaming of video and the post-processing of detection data.

Figure 14. Jetson Xavier NX.

---

### 20. [ARXIV] SPMamba-YOLO: An Underwater Object Detection Network Based on Multi-Scale Feature Enhancement and Global Context Modeling

**URL:** https://arxiv.org/pdf/2602.22674v1

**Authors:** Guanghao Liao, Zhen Liu, Liyuan Cao, Yonghui Yang, Qi Li

**Published:** 2026-02-26T06:45:11+00:00

**Abstract/Content:**

Underwater object detection is a critical yet challenging research problem owing to severe light attenuation, color distortion, background clutter, and the small scale of underwater targets. To address these challenges, we propose SPMamba-YOLO, a novel underwater object detection network that integrates multi-scale feature enhancement with global context modeling. Specifically, a Spatial Pyramid Pooling Enhanced Layer Aggregation Network (SPPELAN) module is introduced to strengthen multi-scale feature aggregation and expand the receptive field, while a Pyramid Split Attention (PSA) mechanism enhances feature discrimination by emphasizing informative regions and suppressing background interference. In addition, a Mamba-based state space modeling module is incorporated to efficiently capture long-range dependencies and global contextual information, thereby improving detection robustness in complex underwater environments. Extensive experiments on the URPC2022 dataset demonstrate that SPMamba-YOLO outperforms the YOLOv8n baseline by more than 4.9\% in mAP@0.5, particularly for small and densely distributed underwater objects, while maintaining a favorable balance between detection accuracy and computational cost.

---

## Paper Insights (20 analyzed)

### 1. 

**Year:** Unknown

**Source:** https://arxiv.org/html/2506.23505v1

#### Summary

This paper examines the limitations of advanced YOLO object detectors in detecting small, obscured, and rare objects, and proposes various architectural adaptations and data augmentation techniques to enhance detection performance, with a focus on underwater scenarios using the UDD dataset.

#### Methodology

The methodology involves integrating modules like Partial Convolution, Efficient Multi-Scale Attention, Coordinate Attention, Swin Transformers, ADown, Large Separable Kernel Attention, and Multi-Spectrum Wavelet Encoder into YOLO-based frameworks, along with Poisson GAN-based data augmentation to address class imbalance.

#### Key Results

Key findings reveal significant performance degradation in existing YOLO models for challenging objects (e.g., YOLOv9s-SD on scallops, Bi2F-YOLO under occlusion, YOLOv9 on rare classes), and demonstrate that proposed adaptations and augmentation can mitigate these issues, such as reducing class imbalance from 48:1 to 10.5:1 in the UDD dataset.

#### Metrics

- **added_parameters:** 1200000
- **flops_increase:** 0.1
- **imbalance_ratio_before:** 48
- **imbalance_ratio_after:** 10.5

**Datasets:** UDD

#### Limitations

YOLO-based detectors exhibit poor performance on small objects (e.g., YOLOv7-CHS for minute targets), under high occlusion (e.g., Bi2F-YOLO), and on rare classes (e.g., YOLOv9 for 'animal crab' and 'shipwrecks'), highlighting robustness issues in challenging detection scenarios.

---

### 2. AWF-YOLO: An Enhanced Object Detection Model for Underwater Scenes

**Year:** 2023

**Source:** https://www.oaepublish.com/articles/ces.2023.19

#### Summary

This paper introduces AWF-YOLO, an object detection model designed for underwater scenes with dense small objects and low contrast. It enhances the YOLO framework by integrating a small detection head, Adaptive Wavelet Feature Enhancement (AWFE), and Adaptive Wavelet Feature Pyramid Network (AWFPN) to improve feature extraction. Evaluations through ablation studies and qualitative comparisons across low-contrast, dense small object, and combined scenarios demonstrate that AWF-YOLO significantly outperforms baseline models like YOLOv8 and Cascade RCNN in recall, accuracy, and noise resilience.

#### Methodology

Integration of three modules into the YOLO framework: a small detection head, Adaptive Wavelet Feature Enhancement (AWFE), and Adaptive Wavelet Feature Pyramid Network (AWFPN).

#### Key Results

AWF-YOLO shows superior performance over YOLOv8 and Cascade RCNN in underwater object detection, with higher recall, accuracy, and noise resilience in challenging conditions involving dense small objects and low contrast.

---

### 3. 

**Year:** Unknown

**Source:** https://gsarpublishers.com/wp-content/uploads/2024/12/GSARJMS2372024-Gelary-script.pdf

#### Summary

The paper focuses on expanding the Sea Animals Image Dataset and enhancing a YOLOv8-based model for underwater object detection, specifically improving adaptability to diverse lighting conditions and multi-instance detection, but no quantitative results are presented in this excerpt.

#### Methodology

Enhancing YOLOv8 for underwater lighting conditions and multi-instance object detection through dataset expansion and augmentation.

#### Key Results

No specific performance metrics or results are reported in the provided excerpt.

**Datasets:** Sea Animals Image Dataset

#### Limitations

Limitations are not explicitly discussed; future work suggests exploring advanced algorithms and specialized data augmentation/preprocessing for underwater environments.

---

### 4. 

**Year:** 2023

**Source:** https://www.ijfmr.com/papers/2023/6/10565.pdf

#### Summary

This research proposes an integrated model combining TC-YOLO with YOLO-V8 and the Segment Anything Model (SAM) to improve underwater object detection. The key claim is that machine learning, applied to data from AUVs and ROVs, can revolutionize the study of marine ecosystems by analyzing vast datasets.

#### Methodology

The methodology uses a custom dataset of 500 images across four categories (fishes, plants, rocks, seabed), split into 346 training and 154 testing images. YOLO-V8's architecture (backbone, neck, head) is utilized, with TC-YOLO integrated to enhance image resolution and quality, and SAM for improved real-time segmentation.

#### Key Results

Not specified in the provided summary.

**Datasets:** Custom underwater dataset

---

### 5. Optimized YOLOv8s for Underwater Litter Detection

**Year:** Unknown

**Source:** https://www.sciencedirect.com/science/article/pii/S2090447924006087

#### Summary

This paper presents an optimized YOLOv8s model for underwater litter detection to protect marine ecosystems. The methodology involves fine-tuning YOLOv8 variants, selecting YOLOv8s as the base, and using the One-Factor-At-a-Time (OFAT) technique for hyperparameter tuning on the UW_Garbage_Debris_Dataset. The model outperforms existing literature, though specific metrics are not detailed.

#### Methodology

Fine-tuning all YOLOv8 model variants, selecting YOLOv8s as the base, and applying the One-Factor-At-a-Time (OFAT) hyperparameter tuning technique with a comparison of two tuning methods.

#### Key Results

The proposed optimized YOLOv8s model achieved superior performance on the UW_Garbage_Debris_Dataset compared to existing methods, with overall outstanding results as determined by research synthesis.

**Datasets:** UW_Garbage_Debris_Dataset

#### Limitations

Specific performance metrics (e.g., mAP, precision, recall) are not provided in the excerpt. The comparison of hyperparameter tuning techniques is not fully detailed, and future work suggests exploring additional optimizers, batch sizes, and learning rates.

---

### 6. SOD-YOLOv8 -- Enhancing YOLOv8 for Small Object Detection in Traffic Scenes

**Authors:** Boshra Khalili, Andrew W. Smyth

**Year:** 2024

**Source:** https://arxiv.org/pdf/2408.04786v1

#### Summary

SOD-YOLOv8 is an enhanced YOLOv8 model for small object detection in traffic scenes, particularly from UAV and distant cameras. Key modifications include an improved Generalized Feature Pyramid Network (GFPN) with skip connections and Queen-Fusion, a fourth detection layer using high-resolution P2 features, a C2f-EMA module with Efficient Multi-Scale Attention, and replacement of CIoU loss with Powerful-IoU (PIoU). Evaluated on VisDrone-DET and real-world traffic scenes, it shows improved recall, precision, and mAP without substantial computational overhead.

#### Methodology

The methodology modifies YOLOv8 by: 1) replacing the neck with an enhanced GFPN featuring dense-link and log(n)-link skip connections and Queen-Fusion for robust multi-scale feature integration; 2) adding a fourth detection layer utilizing P2 feature maps (320x320) to preserve high-resolution details; 3) integrating the Efficient Multi-Scale Attention (EMA) mechanism into C2f blocks to create C2f-EMA for enhanced feature extraction; and 4) substituting CIoU loss with PIoU loss, which uses a Euclidean distance-based penalty and focuses on moderate-quality anchor boxes for stable convergence.

#### Key Results

On VisDrone-DET, SOD-YOLOv8 achieves recall of 43.9%, precision of 53.9%, mAP@0.5 of 45.1%, and mAP@0.5:0.95 of 26.6%, outperforming the YOLOv8s baseline. PIoU loss improves convergence and prevents anchor box enlargement. The model maintains efficiency with minimal latency increase and performs well on real-world traffic scenes from building-mounted cameras.

#### Metrics

- **mAP@0.5:** 0.451
- **mAP@0.5:0.95:** 0.266
- **recall:** 0.439
- **precision:** 0.539

**Datasets:** VisDrone-DET, Real-world traffic scenes (building-mounted cameras)

#### Limitations

The primary limitation is the challenge of accurately detecting dense small objects, especially in highly crowded or low-visibility conditions. While computational cost is not significantly increased, performance may degrade in extreme scenarios.

---

### 7. Underwater Waste Detection System Using YOLOv8

**Year:** 2025

**Source:** https://iarjset.com/wp-content/uploads/2025/05/IARJSET.2025.125227.pdf

#### Summary

This paper presents an underwater waste detection system using YOLOv8 to identify marine debris like plastic bottles, fishing nets, bags, and cans in challenging conditions such as low light, turbidity, and cluttered backgrounds. A custom dataset of 5,096 annotated images or video frames from underwater cameras, ROVs, and drones in real aquatic environments is utilized for robustness.

#### Methodology

The methodology involves collecting and annotating a custom dataset of 5,096 underwater images or video frames captured from underwater cameras, ROVs, and drones in rivers, lakes, and oceans, followed by training and optimizing the YOLOv8 algorithm for detection under varied environmental conditions.

#### Key Results

YOLOv8 demonstrates accurate detection of diverse marine debris in challenging underwater scenarios. The system is optimized for high speed, accuracy, and computational efficiency, and is designed to run on affordable hardware like Jetson Nano or Raspberry Pi with accelerators, enhancing accessibility for small organizations and NGOs.

**Datasets:** Custom underwater waste dataset (5,096 images)

#### Limitations

No specific limitations are discussed in the provided excerpt; the focus is on system capabilities without addressing potential constraints such as dataset bias or environmental extremes.

#### DOIs / References

- `10.17148/IARJSET.2025.125227`

---

### 8. 

**Year:** Unknown

**Source:** https://link.springer.com/article/10.1007/s44295-024-00023-6

#### Summary

This paper presents two underwater object detection datasets: TrashCan for debris detection with 7212 annotated images including bounding boxes and instance segmentation masks, and DUO for marine organism detection, reorganized from competition datasets with 7782 images (6671 training, 1111 testing) and refined annotations.

#### Methodology

Dataset compilation and annotation for underwater object detection, involving the creation of TrashCan and the reorganization and refinement of existing competition datasets into DUO.

#### Key Results

TrashCan dataset contains 7212 images with detailed annotations. DUO dataset contains 7782 images after deduplication, split into 6671 training and 1111 testing images, with improved annotations for four marine organism categories: sea cucumbers, thorns, scallops, and starfish.

#### Metrics

- **TrashCan_total_images:** 7212
- **DUO_total_images:** 7782
- **DUO_train_images:** 6671
- **DUO_test_images:** 1111

**Datasets:** TrashCan, DUO

#### Limitations

No limitations are specified in the provided summaries.

---

### 9. 

**Year:** Unknown

**Source:** https://ijrpr.com/uploads/V6ISSUE12/IJRPR57248.pdf

#### Summary

A sequential framework for underwater visual analysis is proposed, integrating lightweight enhancement, YOLOv8 detection, and an alert system to mitigate degradation from absorption, scattering, and color distortion. The methodology comprises four stages: preprocessing and color correction, contrast and illumination enhancement, species detection using YOLOv8, and an alert generation module for verification. Performance is assessed using PSNR and SSIM metrics, with reported improvements in image quality, though specific values are not provided. No specific dataset names are cited.

#### Methodology

Sequential framework: preprocessing and color correction, contrast and illumination enhancement, YOLOv8-based species detection, and alert generation.

#### Key Results

The enhancement step improves image quality as measured by PSNR and SSIM, and the alert system enhances detection reliability by verifying results and warning about unknown species, irrelevant objects, or lack of valid detections.

#### Limitations

Not explicitly stated.

---

### 10. Robustness Evaluation of YOLOv8-YOLOv12 in Underwater Object Detection

**Year:** Unknown

**Source:** https://arxiv.org/html/2509.17561v1

#### Summary

This paper investigates the robustness of YOLO models (versions 8 through 12) for underwater object detection under simulated distortions. It finds that degradation in low-level image features—texture, edges, and color—directly correlates with reduced detection accuracy, especially under noisy conditions. Additionally, class imbalance in underwater datasets is primarily driven by the total number of images and object instance frequency, with visual appearance as a secondary factor.

#### Methodology

Systematic robustness evaluation across YOLOv8 to YOLOv12 using simulated underwater distortions, including noise and blur, to analyze model sensitivity.

#### Key Results

Degradation of low-level features (texture, edges, color) leads to a drop in detection accuracy, particularly under noise. Class imbalance in underwater datasets is mainly caused by image count and instance frequency, not object appearance.

#### Limitations

The paper does not specify the exact datasets used for the robustness evaluation in the provided text.

---

### 11. 

**Year:** Unknown

**Source:** https://arxiv.org/pdf/2506.23505

#### Summary

This paper introduces a new underwater object detection dataset for robotic harvesting, derived from 1,827 original 4K images near Zhangzidao, China. It employs Poisson GAN augmentation to mitigate extreme class imbalance and addresses underwater data irregularities like heterogeneous lighting and turbidity. The dataset contains 18,661 synthetic images with 129,396 instances across three classes: sea urchin, sea cucumber, and scallop. Training experiments show AdamW optimizer outperforms SGD, with a 1.1 percentage point improvement in mAP@0.5.

#### Methodology

Poisson GAN augmentation with dual-restriction loss for class imbalance mitigation and artifact suppression

#### Key Results

AdamW optimizer achieved a 1.1 percentage point higher mAP@0.5 compared to SGD; Poisson GAN reduced sea urchin-to-scallop ratio from 48:1 to 10.5:1 while preserving authentic seabed textures.

**Datasets:** New underwater dataset for robotic harvesting, UDD, Brackish, URPC2019, DUO

#### Limitations

Not explicitly stated in the provided summary.

---

### 12. Real-Time Sound Event Localization and Detection: Deployment Challenges on Edge Devices

**Authors:** Jun Wei Yeow, Ee-Leng Tan, Jisheng Bai, Santi Peksi, Woon-Seng Gan

**Year:** 2024

**Source:** https://arxiv.org/pdf/2409.11700v1

#### Summary

This paper examines real-time Sound Event Localization and Detection (SELD) deployment on edge devices, using a Raspberry Pi 3. It highlights critical challenges: high computational burden from feature extraction and performance degradation under low-latency constraints. Using the STARSS23 dataset with tetrahedral microphones, it compares features (SALSA-Lite, SALSA-Mel, Mel GCC) and models (SELDNet, ResNet-18). Key findings include performance trade-offs with inference window duration, feature extraction bottlenecks, and SALSA-Lite's efficiency. The study offers insights for designing efficient real-time SELD systems for edge environments.

#### Methodology

Experiments conducted on a Raspberry Pi 3 with ONNX runtime, utilizing the STARSS23 dataset (tetrahedral microphone array). Input features evaluated: SALSA-Lite, SALSA-Mel, and Mel GCC. Models: SELDNet and ResNet-18 with multi-ACCDOA output and permutation invariant training. Latency components (feature extraction, inference, excess time) measured, and analysis performed across varying input window durations (Tw) to assess computational and performance trade-offs.

#### Key Results

Reducing Tw from 5 to 1 second degrades SELD performance: SELDNet's aggregated error (E_SELD) increases by 9.6% on average, while ResNet-18's increases by 3.3%. Feature extraction consumes up to 43.4% of the processing time budget. SALSA-Lite is computationally most efficient despite larger dimensions, yielding lower overall latency. ResNet-18 shows greater robustness to Tw reduction but at the cost of higher computational latency.

#### Metrics

- **E_SELD_degradation_SELDNet:** 9.6%
- **E_SELD_degradation_ResNet18:** 3.3%
- **feature_extraction_latency_percentage:** 43.4%

**Datasets:** STARSS23

#### Limitations

The study identifies inherent limitations in real-time SELD edge deployment: significant computational overhead from feature extraction, substantial performance drops with reduced inference windows (especially for simpler models), and trade-offs between model complexity, latency, and accuracy. These challenges constrain efficient implementation on resource-constrained devices.

---

### 13. 

**Year:** Unknown

**Source:** https://pmc.ncbi.nlm.nih.gov/articles/PMC12846078/

#### Summary

The paper critiques the YOLOv8 object detection model for marine environments, highlighting three main deficiencies: inadequate multi-scale and asymmetric target adaptation, suboptimal feature fusion leading to loss of fine-grained edge information, and implied issues with bounding box regression stability.

#### Methodology

None (critical analysis)

#### Key Results

YOLOv8's fixed receptive fields fail to capture long-range dependencies for small distant ships and cannot model geometric asymmetry; its static upsampling in FPN loses fine-grained edge information; bounding box regression is unstable for challenging marine targets.

#### Limitations

The critique lacks empirical validation and quantitative comparisons to support the claims.

---

### 14. 

**Year:** 2025

**Source:** https://jestec.taylors.edu.my/Vol%2020%20Issue%201%20February%202025/20_1_11.pdf

#### Summary

The study evaluates YOLOv8 and Faster-RCNN on maritime datasets SeaShip and SMD through intra-domain and cross-domain evaluations over 50 epochs, analyzing precision, recall, and mAP metrics.

#### Methodology

Intra-domain and cross-domain evaluation of YOLOv8 and Faster-RCNN models over 50 training epochs.

#### Key Results

YOLOv8x excels on SMD with 98.3% precision and 96.1% recall, YOLOv8m performs better on SeaShip, and Faster R-CNN X101-FPN demonstrates cross-domain improvement with mAP(50) increases of 47.9% for SMD and 4.48% for SeaShip, indicating substantial performance degradation in cross-domain scenarios.

#### Metrics

- **precision_SMD_YOLOv8x:** 98.3
- **recall_SMD_YOLOv8x:** 96.1
- **mAP50_increase_SMD_FasterRCNN:** 47.9
- **mAP50_increase_SeaShip_FasterRCNN:** 4.48

**Datasets:** SeaShip, Sea Maritime Dataset

#### Limitations

Maritime environmental variability leads to performance degradation in cross-domain settings, highlighting the need for robust domain adaptation and dataset-specific model selection.

---

### 15. 

**Year:** Unknown

**Source:** https://arxiv.org/html/2509.08490v1

#### Summary

Traditional bounding box-based detection methods struggle in underwater environments due to overlapping and occluded objects, especially small clustered ones like fish schools, leading to misclassification and undercounting. The fine-tuned Florence-2 model demonstrates strong localization capabilities for small underwater objects (e.g., starfish, echinus), showing potential to address these challenges, though some limitations remain.

#### Methodology

Fine-tuning the Florence-2 model for 20 epochs on underwater object detection tasks.

#### Key Results

The fine-tuned Florence-2 model achieved strong localization performance for small underwater objects such as starfish and echinus, indicating its potential to overcome challenges in underwater detection.

#### Limitations

Some limitations remain, but they are not specified in the provided excerpt.

---

### 16. 

**Year:** Unknown

**Source:** https://media.sciltp.com/articles/2504000037/2504000037.pdf

#### Summary

This paper reviews existing underwater object detection (UOD) and salient object detection (USOD) datasets and introduces a novel Underwater Object Multitask (UOMT) dataset, which provides both COCO-format bounding boxes and pixel-wise masks for multitask learning in underwater scenes.

#### Methodology

The UOMT dataset creation involves specific annotation rules: (1) overlapping objects of the same category are labeled as a single instance, while different categories are labeled separately with overlapping parts treated as edges; (2) complex boundaries are labeled meticulously; (3) fuzzy or difficult objects undergo mutual review by 20 annotators to ensure accuracy and consistency.

#### Key Results

The key result is the release of the UOMT dataset, which supports both object detection and salient object detection tasks with high-quality annotations for various underwater objects like sea cucumbers, sea urchins, scallops, starfish, and fish.

**Datasets:** URPC2021, DUO, UODD, UDD, OUC-Vision, MUED, UFO-120, USOD, USOD10K, UOMT

---

### 17. YOLOv8-CPG: An Enhanced Model for Underwater Object Detection

**Year:** Unknown

**Source:** https://www.mdpi.com/2077-1312/12/11/1991

#### Summary

The paper introduces YOLOv8-CPG, an enhanced deep learning model for underwater object detection aimed at overcoming low accuracy challenges through architectural modifications like C2f backbone integration, larger convolutional kernels, PSA attention, and Gold-YOLO neck for improved multi-scale feature fusion.

#### Methodology

Key methodology involves enhancing the YOLOv8 backbone by integrating the C2f module and employing larger convolutional kernels in deeper layers to increase receptive field, while the neck is improved with the PSA attention mechanism and Gold-YOLO low-level collection-distribution mechanism to strengthen multi-scale feature fusion, particularly for small underwater targets.

#### Key Results

Claims improved detection accuracy and efficiency for underwater object detection, especially for small targets, but no specific quantitative results are provided in the excerpt.

#### Limitations

Not specified in the provided summary.

---

### 18. 

**Year:** 2024

**Source:** https://www.frontiersin.org/journals/marine-science/articles/10.3389/fmars.2024.1513740/full

#### Summary

LFN-YOLO is a lightweight model for underwater object detection that achieves high accuracy and robustness in challenging conditions like low contrast, dense clustering of small objects, and complex backgrounds with occlusions. Evaluated on the TrashCan dataset, it achieved a mAP@0.5 of 66.2%, outperforming other algorithms. Compared to YOLOv8, it improved precision by 2.6%, recall by 1.2%, and mAP@0.5 by 2.1%, while reducing model parameters by 15.6% and GFLOPs by 19.1%. Future work includes multi-source information fusion and end-to-end optimization for real-time performance.

#### Methodology

Development of LFN-YOLO, an enhanced YOLO-based model specifically designed for underwater object detection, addressing challenges such as low contrast, small object density, and occlusions.

#### Key Results

LFN-YOLO achieved a mAP@0.5 of 66.2% on the TrashCan dataset, surpassing other methods. It demonstrated superior efficiency with a 2.6% precision increase, 1.2% recall increase, and 2.1% mAP@0.5 improvement over YOLOv8, alongside a 15.6% reduction in parameters and 19.1% reduction in GFLOPs.

#### Metrics

- **mAP@0.5:** 0.662

**Datasets:** TrashCan

#### Limitations

Limitations not explicitly detailed; future work suggests challenges in low-light conditions and the need for real-time optimization through multi-source sensor fusion.

---

### 19. 

**Year:** Unknown

**Source:** https://www.mdpi.com/2077-1312/12/5/697

#### Summary

This paper proposes a lightweight method for edge computing environments to address challenges like limited computing power, low accuracy, high model complexity, and latency. Using YOLOv8 as a baseline, it compresses the backbone network with the Once For All neural architecture search algorithm and applies a mixed distillation method combining Channel-wise Distillation (CWD) and Knowledge Distillation (KD) to recover accuracy. The approach is applied to underwater object detection and deployed on a Jetson Xavier NX edge platform with TensorRT acceleration for improved detection speed.

#### Methodology

Once For All neural architecture search for backbone compression and mixed distillation (Channel-wise Distillation and Knowledge Distillation) for accuracy recovery through intermediate knowledge synchronization.

#### Key Results

The method aims to reduce model complexity and improve detection speed on edge devices while maintaining accuracy for underwater object detection, but no specific quantitative results are reported in the provided excerpt.

#### Limitations

The paper does not provide specific quantitative performance metrics or name the datasets used, which limits the evaluation of generalizability and effectiveness; deployment is specific to the Jetson Xavier NX platform.

---

### 20. SPMamba-YOLO: An Underwater Object Detection Network Based on Multi-Scale Feature Enhancement and Global Context Modeling

**Authors:** Guanghao Liao, Zhen Liu, Liyuan Cao, Yonghui Yang, Qi Li

**Year:** 2026

**Source:** https://arxiv.org/pdf/2602.22674v1

#### Summary

SPMamba-YOLO is a novel underwater object detection framework built on YOLOv8, designed to address challenges like light attenuation, color distortion, and small target sizes. It integrates three key modules: SPPELAN for multi-scale feature aggregation and expanded receptive field, PSA (Pyramid Split Attention) for emphasizing salient regions and suppressing noise, and a Mamba-based state space model for efficient global context modeling. Evaluated on the URPC2022 dataset, it achieves a 4.9 percentage point improvement in mAP@0.5 over the baseline, with enhanced performance for small and densely distributed objects while maintaining a favorable accuracy-efficiency trade-off.

#### Methodology

The methodology enhances the YOLOv8 architecture with three integrated components: (1) SPPELAN module combines spatial pyramid pooling with cascaded max-pooling and concatenation to aggregate multi-scale features and expand receptive field; (2) PSA (Pyramid Split Attention) mechanism uses multi-scale spatial feature extraction via SPC and channel-wise attention via SE-weight to improve feature discrimination; (3) Mamba-based state space modeling leverages selective scanning for long-range dependencies and adaptive feature perception. The backbone features a Simple Stem with stride-2 convolutions, downsampling via ODSSBlock and Vision Clue Merge (VCM) modules, and a neck based on PAFPN where C2f is replaced with ODSSBlock. Theoretical foundations include structured state space models (SSMs) and Mamba's input-adaptive discretization.

#### Key Results

On the URPC2022 dataset, SPMamba-YOLO achieves mAP@0.5 of 0.825, a 4.9 percentage point gain over the YOLOv8n baseline (0.776), and mAP@0.5:0.95 of 0.484. It significantly outperforms other underwater detectors like Faster R-CNN (0.459), SSD (0.53), and RT-DETR (0.731). Ablation studies show each module contributes to performance, with the Mamba module providing the largest single gain (mAP@0.5 from 0.776 to 0.806). PSA insertion at the deepest feature level (P5) yields optimal results (mAP@0.5 of 0.790), particularly for small categories like echinus and starfish. The model demonstrates improved precision in high-recall regions and more discriminative feature activations in qualitative analyses.

#### Metrics

- **mAP@0.5:** 0.825
- **mAP@0.5:0.95:** 0.484
- **GFLOPs:** 13.9
- **parameters_M:** 6.4
- **model_size_MB:** 13.1

**Datasets:** URPC2022

#### Limitations

The integration of multiple modules increases computational complexity and model size compared to the baseline, with GFLOPs rising from 8.1 to 13.9 and parameters from 3.01M to 6.4M, reflecting a trade-off for accuracy gains.

#### DOIs / References

- `10.3390/rs16071163.`
- `10.1109/ICMEW53276.2021.9455997.`
- `10.3390/jmse13091683.`
- `10.1109/CVPR.2016.90.`
- `10.1371/journal.pone.`
- `10.1007/s44295-024-00023-6.`

---

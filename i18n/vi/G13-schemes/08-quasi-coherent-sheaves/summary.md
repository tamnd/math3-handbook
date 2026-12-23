---
title: "Tóm tắt"
source: content/G13-schemes/08-quasi-coherent-sheaves/summary.md
source_hash: "4c02e33d"
translator: agent
reviewed_by: ""
---

- Một bó môđun trên $X$ có một $\mathcal{O}_X(U)$-môđun các lát cắt với mỗi tập mở $U$. Hạt nhân, đối hạt nhân, tích tensor và kéo lùi có thể được tính trên các thớ của bó (@prop:qcoh-abelian, @eq:qcoh-pullback-stalk).
- Một $A$-môđun $M$ cho bó $\widetilde{M}$ trên $\operatorname{Spec} A$, với các lát cắt $M_f$ trên $D(f)$ (@thm:qcoh-tilde).
- Một bó là tựa mạch lạc nếu một cách địa phương nó là đối hạt nhân của một ánh xạ giữa các bó tự do. Trên $\operatorname{Spec} A$, các bó tựa mạch lạc là các bó $\widetilde{M}$ (@thm:qcoh-affine).
- Ảnh trực tiếp qua một cấu xạ tựa compact và tựa tách là tựa mạch lạc (@thm:qcoh-direct-image). Trên một lược đồ Noether, một bó mạch lạc mở rộng được từ một tập mở (@prop:qcoh-extend-coherent).
- Các lược đồ con đóng cũng chính là các bó iđêan tựa mạch lạc, và các cấu xạ afin cũng chính là các bó đại số tựa mạch lạc (@thm:qcoh-closed, @thm:qcoh-relative-spec).
- Với kiểu hữu hạn, các phần tử sinh của một thớ thặng dư sinh ra bó ở gần điểm đó (@prop:qcoh-nakayama), và hạng nhảy lên trên các tập đóng (@thm:qcoh-semicontinuous). Trên một lược đồ rút gọn, hạng hằng cho một bó tự do địa phương (@thm:qcoh-constant-rank).
- Với $n \ge 1$, các lát cắt của $\mathcal{O}(d)$ trên $\mathbb{P}^n_A$ là các dạng bậc $d$ (@thm:qcoh-sections). Mỗi bó tựa mạch lạc trên $\mathbb{P}^n_A$ đến từ một môđun phân bậc (@thm:qcoh-gamma-star).
- Trên một vành Noether, một bó mạch lạc trên một lược đồ con đóng của $\mathbb{P}^n_A$ là sinh bởi các lát cắt toàn cục sau mỗi phép xoắn bậc đủ lớn (@thm:qcoh-serre).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{H}om(\mathcal{F}, \mathcal{G})$ | bó các đồng cấu | @sec:qcoh-modules |
| $f^\ast\mathcal{G}$, $f_\ast\mathcal{F}$ | kéo lùi và ảnh trực tiếp của một bó môđun | @sec:qcoh-modules |
| $\widetilde{M}$ | bó liên kết với một môđun hoặc với một môđun phân bậc | @sec:qcoh-tilde, @sec:qcoh-proj |
| $\mathcal{I}_Z$ | bó iđêan của một lược đồ con đóng $Z$ | @sec:qcoh-ideals |
| $\operatorname{Spec}_X \mathcal{A}$ | phổ tương đối của một bó đại số | @sec:qcoh-ideals |
| $\operatorname{rk}_x \mathcal{F}$ | số chiều của thớ thặng dư của $\mathcal{F}$ tại $x$ | @sec:qcoh-fibres |
| $\operatorname{Supp} \mathcal{F}$ | các điểm mà tại đó thớ của bó khác $0$ | @sec:qcoh-fibres |
| $M(e)$ | môđun phân bậc $M$ với các bậc được dịch đi $e$ | @sec:qcoh-proj |
| $M_{(x_i)}$ | phần bậc $0$ của $M_{x_i}$ | @sec:qcoh-proj |
| $\mathcal{O}(d)$, $\mathcal{F}(m)$ | bó xoắn Serre, và phép xoắn của một bó | @sec:qcoh-proj |
| $\Gamma_\ast(\mathcal{F})$ | tổng trực tiếp của các lát cắt của mọi $\mathcal{F}(d)$ | @sec:qcoh-proj |

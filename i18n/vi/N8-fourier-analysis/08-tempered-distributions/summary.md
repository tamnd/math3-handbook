---
title: "Tóm tắt"
source: content/N8-fourier-analysis/08-tempered-distributions/summary.md
source_hash: "9fff5f54"
translator: agent
reviewed_by: ""
---

- Một phân bố ôn hòa là một phiếm hàm tuyến tính trên $\mathcal{S}(\mathbb{R}^n)$ bị chặn bởi một $q_N$ (@def:tdis-tempered). Các hàm có cận đa thức, các độ đo và $\operatorname{pv} \frac1x$ là các ví dụ (@prop:tdis-examples), còn $e^x$ thì không.
- Đạo hàm, tích và tịnh tiến được chuyển sang hàm thử (@prop:tdis-operations), và $T * \varphi$ là một hàm tăng ôn hòa (@prop:tdis-convolution-smooth).
- Biến đổi $\hat T(\varphi) = T(\hat \varphi)$ trùng với các biến đổi trên $L^1$ và $L^2$ (@prop:tdis-agreement). Phép biến đổi này là một phép đồng phôi yếu-sao của $\mathcal{S}'(\mathbb{R}^n)$ (@thm:tdis-isomorphism), và unita trên $L^2$ (@thm:tdis-l2-restriction).
- $\hat \delta_a = e^{-2\pi i a \cdot \xi}$ và $\hat 1 = \delta$ (@prop:tdis-delta-transform), và $\widehat{\operatorname{sgn}} = \frac{1}{\pi i} \operatorname{pv} \frac1\xi$ (@prop:tdis-principal-value).
- Lược của $L$ có biến đổi $\frac{1}{\operatorname{vol}(L)} \delta_{L^*}$ (@thm:tdis-comb). Các phân bố tuần hoàn là các chuỗi Fourier có hệ số với độ tăng đa thức (@prop:tdis-periodic).
- $H^s(\mathbb{R}^n)$ được định nghĩa bởi trọng số $(1 + |\xi|^2)^s$. Nó chứa $\delta$ khi và chỉ khi $s < -\frac n2$ (@prop:tdis-delta-sobolev), và các phần tử của nó thuộc lớp $C^k$ khi $s > \frac n2 + k$ (@thm:tdis-sobolev-embedding).
- Phép chia cho $P(\xi)$ cho các nghiệm cơ bản, chẳng hạn $\frac{e^{-|x|}}{4\pi|x|}$ cho $1 - \Delta$ trên $\mathbb{R}^3$ (@prop:tdis-helmholtz). Mọi phân bố ôn hòa là một đạo hàm của một hàm liên tục có độ tăng đa thức (@thm:tdis-structure).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{S}'(\mathbb{R}^n)$ | không gian các phân bố ôn hòa | @sec:tdis-definition |
| $q_N$ | tổng của các nửa chuẩn Schwartz đến $N$ | @sec:tdis-definition |
| $T * \varphi$ | tích chập với một hàm Schwartz | @sec:tdis-operations |
| $\hat T$ | biến đổi Fourier của $T$ | @sec:tdis-fourier |
| $\delta_L$ | lược Dirac của dàn $L$ | @sec:tdis-comb |
| $c_n(T)$ | hệ số Fourier của một phân bố tuần hoàn | @sec:tdis-comb |
| $H^s(\mathbb{R}^n)$ | không gian Sobolev cấp $s$ | @sec:tdis-sobolev |

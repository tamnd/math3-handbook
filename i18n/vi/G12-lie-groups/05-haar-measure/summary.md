---
title: "Tóm tắt"
source: content/G12-lie-groups/05-haar-measure/summary.md
source_hash: "4abd2590"
translator: agent
reviewed_by: ""
---

- Mỗi nhóm Lie có một độ đo Haar trái, cho bởi một dạng bất biến trái, và nó là duy nhất sai khác một hằng số nhân (@thm:lhaa-haar).
- $\Delta_G(g) = |\det\operatorname{Ad}(g^{-1})|$ so sánh bên trái và bên phải (@prop:lhaa-modular). Các nhóm compact, nửa đơn, lũy linh liên thông và rời rạc là đơn modula (@prop:lhaa-unimodular).
- Trong tọa độ loại một, mật độ là $|\det\beta(\operatorname{ad} X)|$ với $\beta(z) = (1 - e^{-z})/z$ (@prop:lhaa-exp-density).
- $G/H$ có một độ đo bất biến đúng khi $\Delta_G = \Delta_H$ trên $H$. Khi đó $\int_G = \int_{G/H}\int_H$ (@thm:lhaa-quotient-measure).
- Một biểu diễn của một nhóm compact có một tích vô hướng bất biến (@thm:lhaa-averaging), và nó là tổng của các biểu diễn bất khả quy (@cor:lhaa-complete-reducibility). Một nhóm ma trận compact liên hợp với một nhóm các ma trận trực giao (@prop:lhaa-orthogonal).
- Các đại số của các nhóm compact là các đại số có một tích vô hướng bất biến: một tâm cộng với một iđêan có dạng Killing xác định âm (@thm:lhaa-compact-algebra).
- Quá trình Gram-Schmidt với các phần tử chuẩn tắc cho $\mu_{O(n)}$ (@prop:lhaa-qr), và một chuỗi các phép phản xạ cũng vậy (@alg:lhaa-subgroup). Một vectơ chuẩn tắc trong $\mathbb{R}^4$ cho một phép quay ngẫu nhiên (@alg:lhaa-random-rotation).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $R(\mathbf{n}, \theta)$ | phép xoay quanh $\mathbf{n}$ một góc $\theta$ | @sec:lhaa-opening |
| $\lvert\omega\rvert$ | độ đo của một dạng $\omega$ có bậc cao nhất | @sec:lhaa-existence |
| $\mu_G$, $dg$ | một độ đo Haar trái trên $G$ | @sec:lhaa-existence |
| $\Delta_G$ | hàm modula của $G$ | @sec:lhaa-modular |
| $j(X)$ | mật độ của $\mu_G$ trong tọa độ loại một | @sec:lhaa-formulas |
| $f^H$ | tích phân của $f$ trên các lớp kề $gH$ | @sec:lhaa-quotients |
| $\ell(p, \varphi)$ | đường thẳng $x_1\cos\varphi + x_2\sin\varphi = p$ | @sec:lhaa-quotients |
| $V^G$ | các vectơ bất biến của một biểu diễn $V$ của $G$ | @sec:lhaa-averaging |

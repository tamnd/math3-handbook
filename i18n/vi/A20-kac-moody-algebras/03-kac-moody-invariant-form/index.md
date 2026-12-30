---
title: "Dạng song tuyến bất biến"
source: content/A20-kac-moody-algebras/03-kac-moody-invariant-form/index.md
source_hash: "0f763272"
translator: agent
reviewed_by: ""
---

Một đại số Kac-Moody có chiều vô hạn không có dạng Killing. Với một ma trận đối xứng hóa được, ta dựng một dạng thay thế: một dạng bất biến đối xứng, cố định trên $\mathfrak{h}$ và bị tính bất biến xác định ở từng bậc. Từ dạng ấy ta được một toán tử Casimir.

::: figure fig:ivbf-opening {fig=a20-ivbf-opening width=0.8}
Các bậc $\beta = (k_1, k_2)$ của $\mathfrak{g}(A)$ với $A = (2, -2; -2, 2)$ và $|k_i| \le 3$. Một đoạn thẳng qua $0$ nối mỗi nghiệm $\beta$ với $-\beta$, vì dạng ghép cặp $\mathfrak{g}_\beta$ chỉ với $\mathfrak{g}_{-\beta}$. Các số là $(\beta \mid \beta)$ với $\varepsilon = (1, 1)$.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- dựng dạng trên $\mathfrak{h}$ và trên $\mathfrak{g}(A)$, và chứng minh rằng dạng ấy duy nhất và không suy biến;
- tìm một bản sao của $\mathfrak{sl}_2$ hoặc của một đại số Heisenberg tại mỗi nghiệm;
- tính dạng bất biến chuẩn hóa của một đại số afin;
- chứng minh rằng toán tử Casimir giao hoán với $\mathfrak{g}(A)$, và tính giá trị của nó.

## Kiến thức cần có

Từ Chương 1 bạn cần các ma trận đối xứng hóa được (@def:gcmx-symmetrizable) và các nhãn (@def:gcmx-marks). Từ Chương 2 bạn cần thể hiện (@def:kmal-realization), đại số $\mathfrak{g}(A)$ (@def:kmal-kac-moody), tâm của nó (@prop:kmal-centre) và đại số dẫn xuất của nó (@prop:kmal-derived). Từ A9 bạn cần [[invariant-bilinear-form|các dạng bất biến]], [[killing-form|dạng Killing]], [[casimir-element|phần tử Casimir]], [[weyl-vector|vectơ Weyl]], [[heisenberg-lie-algebra|đại số Heisenberg]] và [[universal-enveloping-algebra|đại số bao]]. Từ A2 bạn cần [[dual-basis|các cơ sở đối ngẫu]].

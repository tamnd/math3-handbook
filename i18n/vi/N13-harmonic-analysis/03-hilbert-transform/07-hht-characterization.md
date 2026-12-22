---
title: "Điều gì làm cho biến đổi Hilbert đặc biệt"
source: content/N13-harmonic-analysis/03-hilbert-transform/07-hht-characterization.md
source_hash: "dbdfe612"
translator: agent
reviewed_by: ""
---

Biến đổi $H$ giao hoán với các phép tịnh tiến và với các phép co giãn $f \mapsto f(r \, \cdot)$, $r > 0$, và nó phản giao hoán với phép phản xạ $f \mapsto f(- \, \cdot)$. Ba sự kiện này xác định $H$ sai khác một thừa số hằng.

::: proposition prop:hht-characterization (Đặc trưng bằng các đối xứng) {lean="none: Mathlib has no Hilbert transform"}
Cho $T$ là một toán tử tuyến tính bị chặn trên không gian phức $L^2(\mathbb{R})$ giao hoán với mọi phép tịnh tiến và với mọi phép co giãn theo $r > 0$.

1. Có $a, b \in \mathbb{C}$ sao cho $T = aI + bH$.
2. Nếu $T(f(- \, \cdot)) = -(Tf)(- \, \cdot)$ với mọi $f$, thì $T = bH$.
:::

Chứng minh là @exr:hht-characterization. Một toán tử bị chặn giao hoán với các phép tịnh tiến là phép nhân $\hat f$ với một hàm bị chặn $m$. Các phép co giãn buộc $m(r \xi) = m(\xi)$ với $r > 0$. Vậy $m$ là hằng trên mỗi nửa đường thẳng, và chỉ còn hai hằng số tự do.

::: example ex:hht-half-line (Phép chiếu lên các tần số dương)
Toán tử $P$ có ký hiệu $1_{(0, \infty)}$ giao hoán với các phép tịnh tiến và các phép co giãn. Vậy nó có dạng $aI + bH$. Các giá trị của ký hiệu trên hai nửa đường thẳng cho $a - ib = 1$ và $a + ib = 0$. Vậy $a = \frac12$, $b = \frac i2$, và $P = \frac12 (I + iH)$. Do đó $P$ bị chặn trên $L^p(\mathbb{R})$ với $1 < p < \infty$. Nó không bị chặn theo chuẩn của $L^1$, vì $H$ không bị chặn theo chuẩn đó.
:::

Trong $\mathbb{R}^n$ với $n \ge 2$ các ánh xạ trực giao thay thế phép phản xạ. Lấy $n$ toán tử bị chặn trên $L^2(\mathbb{R}^n)$ giao hoán với các phép tịnh tiến và các phép co giãn. Giả sử dưới các ánh xạ trực giao chúng biến đổi như các tọa độ của một vectơ. Khi đó chúng là một bội của họ các phép biến đổi Riesz. Chương 4 nghiên cứu các biến đổi này.

::: check chk:hht-characterization
1. Những toán tử nào giao hoán với các phép tịnh tiến, với các phép co giãn theo $r > 0$ và với phép phản xạ?
2. Phép tịnh tiến $f \mapsto f(\cdot - 1)$ giao hoán với mọi phép tịnh tiến. Giả thiết nào của @prop:hht-characterization không được thỏa mãn?
:::

---
title: "Bài tập"
source: content/F14-monoidal-categories/12-deligne-theorem/exercises.md
source_hash: "109834b1"
translator: agent
reviewed_by: ""
---

::: exercise exr:dlgn-shapes-of-three {level=1}
Cho $\dim X = 4$ trong đặc số 0. Tính $\dim S_\lambda(X)$ với $\lambda = (3)$, $(2, 1)$ và $(1^3)$, rồi kiểm tra @eq:dlgn-schur-decomposition bằng các số bạn tìm được.
:::

::: exercise exr:dlgn-powers-of-a-cycle {level=1}
Cho $c \in S_n$ là một chu trình có độ dài $n$, và cho $k \geq 1$. Tìm $\operatorname{tr}(P_{c^k})$ trên $X^{\otimes n}$ theo $t = \dim X$.
:::

::: exercise exr:dlgn-composites {level=1}
Cho $\pi$ từ 2 đến 3 có các khối $\{1, 1'\}, \{2\}, \{2', 3'\}$, trong đó $i'$ là một điểm dưới. Cho $\sigma_1$ và $\sigma_2$ từ 3 đến 1 lần lượt có các khối $\{1, 1'\}, \{2, 3\}$ và $\{1\}, \{2, 3, 1'\}$. Tính $\sigma_1 \circ \pi$ và $\sigma_2 \circ \pi$ trong $\mathsf{Par}(t)$.
:::

::: exercise exr:dlgn-rectangle {level=1}
Dùng quy tắc của @fig:dlgn-hook-shape. Phân hoạch $\lambda$ nhỏ nhất sao cho $S_\lambda$ triệt tiêu một siêu không gian có số chiều $p|q$ có bao nhiêu ô? Tìm mọi $\lambda$ có 7 ô sao cho $S_\lambda$ triệt tiêu một siêu không gian có số chiều $2|1$.
:::

::: exercise exr:dlgn-sum-of-dimensions {level=2}
Chỉ ra rằng $\sum_{\lambda \vdash n} f^\lambda \dim S_\lambda(X) = t^n$ trong tình huống của @thm:dlgn-dimension. Sau đó suy ra $\sum_{\lambda} (f^\lambda)^2 = n!$ từ đẳng thức này.
:::

::: exercise exr:dlgn-square-of-a-sum {level=2}
Cho $X$ và $Y$ là các vật của một phạm trù như trong @thm:dlgn-dimension, và cho $S^2$ là bình phương đối xứng. Chỉ ra rằng $S^2(X \oplus Y) \cong S^2 X \oplus S^2 Y \oplus (X \otimes Y)$. Đây là hằng đẳng thức đa thức nào?
:::

::: exercise exr:dlgn-transpose {level=2}
Cho $\lambda'$ là biểu đồ chuyển vị của $\lambda$. So sánh $\dim S_\lambda$ tại $-t$ với $\dim S_{\lambda'}$ tại $t$. Điều này nói gì về $K^d$ và một siêu không gian có số chiều $0|d$?
:::

::: exercise exr:dlgn-golden {level=2}
Cho $X$ là một vật với $X \otimes X \cong I \oplus X$ trong một phạm trù monoidal tuyến tính đóng compact có $\operatorname{End}(I) = K$ và có các tổng trực tiếp hữu hạn. Tìm một phương trình cho $\dim X$ và kiểm tra phương trình ấy với $L_3 \in \mathsf{Ver}_5$. Chỉ ra rằng trong đặc số 0 không có phạm trù hợp nhất đối xứng nào có một vật như thế.
:::

::: exercise exr:dlgn-two-points {level=2}
Cho $K$ có đặc số 0. Mô tả đại số $\operatorname{End}(X)$ trong $\operatorname{Rep}(S_t)$ với $t = 1$ và với $t = 0$. Trong cả hai trường hợp, tìm ảnh của $X$ trong $\operatorname{Rep}(S_t) / \mathcal{N}$.
:::

::: exercise exr:dlgn-six-points {level=2}
Cho $S_3$ tác động lên $V = K^3$, với $K$ có đặc số 0. Tìm số chiều của không gian các ánh xạ $V^{\otimes 3} \to V^{\otimes 3}$ giao hoán với $S_3$ theo hai cách: bằng các phân hoạch và bằng đặc trưng của $V$.
:::

::: exercise exr:dlgn-lean {level=2 lean=true}
Chứng minh @eq:dlgn-cycles trong trường hợp $w$ là phép chuyển vị hai nhân tử trong tích tensor của một không gian vectơ với chính nó. Ánh xạ `TensorProduct.comm K M M` là phép đổi chỗ.

```lean
import Mathlib.LinearAlgebra.Trace
import Mathlib.LinearAlgebra.TensorProduct.Basis
import Mathlib.LinearAlgebra.Dimension.Free
import Mathlib.LinearAlgebra.FiniteDimensional.Basic

open TensorProduct

example {K M : Type*} [Field K] [AddCommGroup M] [Module K M] [FiniteDimensional K M] :
    LinearMap.trace K (M ⊗[K] M) (TensorProduct.comm K M M).toLinearMap =
      Module.finrank K M := by
  sorry
```
:::

::: exercise exr:dlgn-super-negligible {level=3}
Chỉ ra rằng trong $\mathsf{sVect}_K$ chỉ có $0$ là không đáng kể. Sau đó cho $F \colon \mathcal{C} \to \mathsf{sVect}_K$ là một hàm tử monoidal mạnh, đối xứng và $K$-tuyến tính, với $\mathcal{C}$ đóng compact và tuyến tính, có $\operatorname{End}(I) = K$. Chỉ ra rằng $F(f) = 0$ kéo theo $f$ là không đáng kể. Điều ngược lại có đúng không?
:::

::: exercise exr:dlgn-killed-powers {level=3}
Cho $K$ có đặc số 0 và $t = n$. Những $S_\lambda(X)$ nào là $0$ trong $\operatorname{Rep}(S_t)$, và những $S_\lambda(X)$ nào trở thành $0$ trong thương theo $\mathcal{N}$? Vì sao điều này không mâu thuẫn với @prop:dlgn-growth-schur?
:::

::: exercise exr:dlgn-temperley-lieb-one {level=3}
Cho $\mathcal{N}$ là iđêan của các cấu xạ không đáng kể trong phạm trù Temperley-Lieb (@def:rgpv-temperley-lieb) với $\delta = 1$ trên một trường $K$. Chỉ ra rằng một tổ hợp $\sum_i a_i D_i$ của các biểu đồ từ $n$ đến $m$ thuộc $\mathcal{N}$ khi và chỉ khi $\sum_i a_i = 0$. Mô tả phạm trù thương.
:::

::: exercise exr:dlgn-verlinde-products {level=3}
Chỉ ra rằng $J_2 \otimes J_p \cong J_p \oplus J_p$. Sau đó, với $1 \leq r, s < p$, chỉ ra rằng trong $\mathsf{Ver}_p$
$$ L_r \otimes L_s \cong \bigoplus_{i = 1}^{m} L_{\lvert r - s \rvert + 2 i - 1} , \qquad m = \min(r, s, p - r, p - s) . $$
:::

::: exercise exr:dlgn-jucys-murphy {level=4 source=okounkovvershik1996}
Cho $K$ có đặc số 0 và $\lambda \vdash n$.

1. Chỉ ra rằng các phần tử $J_1, \dots, J_n$ của $K[S_n]$ giao hoán với nhau.
2. Chỉ ra rằng $S^\lambda$ có một cơ sở $(v_T)$, đánh số bởi các bảng chuẩn $T$ có hình dạng $\lambda$, sao cho $J_i v_T = c_T(i) v_T$. Ở đây $c_T(i)$ là nội dung của ô của $T$ chứa số $i$.
3. Chỉ ra rằng vectơ $(c_T(1), \dots, c_T(n))$ xác định $T$ và hình dạng của nó.
:::

## Cùng trao đổi

- Hãy dạy lại: giải thích không dùng công thức vì sao có thể có một vật với $\frac{1}{2}$ điểm, và vì sao vật ấy không thể là một không gian.
- Dự án: dùng gói `partitions` để tính hạng của các ma trận vết $\operatorname{tr}(\sigma \pi)$ trên các biểu đồ từ 2 đến 2 với nhiều giá trị $t$. Hạng giảm tại những $t$ nào?

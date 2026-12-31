---
title: "Bài tập"
source: content/A18-noncommutative-rings/06-cyclic-algebras-crossed-products/exercises.md
source_hash: "dbd97434"
translator: agent
reviewed_by: ""
---

::: exercise exr:divr-cubic-product {level=1}
Trong đại số $A = (K/\mathbb{Q}, \sigma, 2)$ của @sec:divr-degree-three, hãy viết $(1 + u)(1 + \theta)$ dưới dạng $a_0 + a_1 u + a_2 u^2$ với $a_i \in K$.
:::

::: exercise exr:divr-center {level=1}
Cho $A = (K/F, \sigma, b)$. Tìm tâm của $A$ trực tiếp từ các quy tắc @eq:divr-cyclic-rules. Gợi ý: một phần tử của tâm giao hoán với mỗi $a \in K$ và với $u$.
:::

::: exercise exr:divr-three-squares {level=1}
Chỉ ra rằng $3$ không có dạng $x^2 + y^2$ với $x, y \in \mathbb{Q}$. Gợi ý: hãy khử mẫu số và xét các số chính phương theo môđulô $3$.
:::

::: exercise exr:divr-u-invertible {level=1}
Chỉ ra rằng $u$ là một phần tử khả nghịch của $(K/F, \sigma, b)$, và viết $u^{-1}$ trong cơ sở $1, u, \dots, u^{n-1}$.
:::

::: exercise exr:divr-norm-change {level=2}
Cho $a \in K^\times$, cho $A = (K/F, \sigma, b)$ với phần tử sinh $u$, và cho $A' = (K/F, \sigma, b N(a))$ với phần tử sinh $u'$. Chỉ ra rằng $\sum_i x_i u'^i \mapsto \sum_i x_i (a u)^i$ là một đẳng cấu từ $A'$ lên $A$.
:::

::: exercise exr:divr-opposite {level=2}
Chỉ ra rằng đại số đối của $(K/F, \sigma, b)$ đẳng cấu với $(K/F, \sigma, b^{-1})$. Gợi ý: trong đại số đối, hãy xét $u^{-1}$.
:::

::: exercise exr:divr-seventh-roots {level=2}
Cho $\zeta = e^{2\pi i/7}$ và $\theta_j = \zeta^j + \zeta^{-j} = 2 \cos(2\pi j/7)$. Chỉ ra rằng $\theta_1, \theta_2, \theta_3$ là ba nghiệm của $X^3 + X^2 - 2X - 1$, và rằng $\theta_j^2 - 2 = \theta_{2j}$, trong đó $\theta_{2j}$ nghĩa là $\theta_{2j \bmod 7}$ và $\theta_{7 - j} = \theta_j$.
:::

::: exercise exr:divr-eight {level=2}
Trong $(K/\mathbb{Q}, \sigma, 8)$, với $K = \mathbb{Q}(\theta)$ của @sec:divr-degree-three, hãy tìm hai phần tử khác không có tích bằng $0$. Dùng @thm:divr-norm-criterion để giải thích vì sao đại số này đẳng cấu với $M_3(\mathbb{Q})$.
:::

::: exercise exr:divr-fixed-field {level=2}
Cho $F \subseteq K$ là các trường với $[K : F] = n$ hữu hạn, và cho $G$ là một nhóm gồm $n$ tự đẳng cấu của $K$ giữ cố định mọi phần tử của $F$. Chỉ ra rằng $F = K^G$. Như vậy, các kết quả của chương này áp dụng được cho chính $K$, $G$ và $F$; ta không cần một trường lớn hơn chứa $K$, chẳng hạn một bao đóng chuẩn tắc.
:::

::: exercise exr:divr-no-quaternions {level=2}
Cho $D = \mathbb{C}((t; \sigma))$, trong đó $\sigma$ là phép liên hợp phức, và cho $Z = \mathbb{R}((s))$, với $s = t^2$, là tâm của $D$. Chỉ ra rằng $D$ không chứa một bản sao nào của $\mathbb{H}$: không có $I, J \in D$ với $I^2 = J^2 = -1$ và $IJ = -JI$. Gợi ý: dùng định lý Skolem-Noether trên $Z$ để lấy $I = i$, rồi chỉ ra rằng $J = \beta t$ với $\beta \in \mathbb{C}((s))$, và so sánh cấp của hai vế của $J^2 = -1$.
:::

::: exercise exr:divr-square-element {level=2}
Cho $F$ là một trường có đặc số $\neq 2$, và cho $D = (a, b)_F$ với cơ sở $1, i, j, ij$. Chỉ ra rằng một phần tử $y \in D$ với $y \notin F$ có $y^2 \in F$ khi và chỉ khi $y$ là một phần tử khác không của $F i + F j + F ij$. Tìm $y^2$ với các $y$ như vậy.
:::

::: exercise exr:divr-zero-divisor-search {level=2 compute=true}
Hãy viết một chương trình cho $(\mathbb{Q}(i)/\mathbb{Q}, \sigma, b)$, với $\sigma$ là phép liên hợp phức, hoặc dùng các hàm `NewCyclic`, `Mul` và `IsZeroDivisor` trong `examples/A18/cyclic`.

1. Tìm một ước của không trong đại số với $b = 5$.
2. Bằng cách tìm kiếm, chỉ ra rằng trong đại số với $b = 3$, không phần tử $x_0 + x_1 i + (x_2 + x_3 i) u \neq 0$ nào với các số nguyên $x_k$ từ $-2$ đến $2$ là ước của không.
3. Giải thích vì sao phép tìm kiếm trong phần 2 không thể thay thế @ex:divr-gaussian.
:::

::: exercise exr:divr-tensor {level=3}
Cho $A = (K/F, \sigma, b)$ và $A' = (K/F, \sigma, b')$ với các phần tử sinh $u$ và $u'$, cho $G = \{1, \sigma, \dots, \sigma^{n-1}\}$, và cho $R = A \otimes_F A'$. Chỉ ra rằng $R$ tương đương Brauer với $C = (K/F, \sigma, b b')$, theo các bước sau.

1. Chỉ ra rằng $\varphi : K \otimes_F K \to \prod_{\tau \in G} K$, $x \otimes y \mapsto (x \, \tau(y))_\tau$, là một đẳng cấu $F$-đại số.
2. Cho $e = \varphi^{-1}(1, 0, \dots, 0)$, với số $1$ tại $\tau = 1$. Chỉ ra rằng $e^2 = e$ và $(x \otimes 1) e = (1 \otimes x) e$ với $x \in K$.
3. Cho $w = u \otimes u'$. Chỉ ra rằng $w e = e w$, và rằng $e \, (u^i \otimes u'^j) \, e = 0$ với $i \neq j$ trong $\{0, \dots, n-1\}$.
4. Chỉ ra rằng $e R e$ được sinh trên $(K \otimes 1) e$ bởi $e, e w, \dots, e w^{n-1}$, và rằng $C \to e R e$, $x \mapsto (x \otimes 1) e$, $v \mapsto e w$ là một đẳng cấu, trong đó $v$ là phần tử sinh của $C$.
5. Chỉ ra rằng nếu $R \cong M_r(D)$, thì $e R e \cong M_k(D)$ với một $k \geq 1$ nào đó, và rút ra kết luận.
:::

::: exercise exr:divr-finite-field {level=3}
Cho $K$ là một trường hữu hạn, $G$ là một nhóm các tự đẳng cấu của $K$ với $n = \lvert G \rvert$, $F = K^G$, và $c$ là một hệ nhân tử. Chỉ ra rằng $(K, G, c) \cong M_n(F)$. Gợi ý: dùng định lý nhỏ Wedderburn (A6, @thm:csa-little-wedderburn).
:::

::: exercise exr:divr-reduced-norm {level=3}
Cho $A = (K/F, \sigma, b)$ với $n = 3$. Với $x \in A$, ánh xạ $R_x : y \mapsto y x$ là tuyến tính trên $K$ đối với cấu trúc $K$-không gian trái của $A$. Ta định nghĩa chuẩn rút gọn $\operatorname{Nrd}(x)$ là định thức của $R_x$ trong cơ sở $1, u, u^2$ trên $K$.

1. Cho $x = a + p u + q u^2$ với $a, p, q \in K$. Tìm ma trận của $R_x$.
2. Chỉ ra rằng $\operatorname{Nrd}(x) = N(a) + b N(p) + b^2 N(q) - b \operatorname{Tr}\bigl( a \, \sigma(p) \, \sigma^2(q) \bigr)$, nên $\operatorname{Nrd}(x) \in F$.
3. Chỉ ra rằng $x$ là một phần tử khả nghịch khi và chỉ khi $\operatorname{Nrd}(x) \neq 0$.
4. Với $K = \mathbb{Q}(\theta)$ và $b = 2$, hãy kết luận rằng $N(a) + 2N(p) + 4N(q) = 2 \operatorname{Tr}(a \, \sigma(p) \, \sigma^2(q))$ chỉ đúng với $a = p = q = 0$.
:::

::: exercise exr:divr-lean {level=2 lean=true}
Trong Lean 4 với Mathlib, hãy điền chứng minh mà không dùng cấu trúc vành chia có sẵn của `Quaternion ℝ`. Hãy dùng chuẩn `Quaternion.normSq`, chuẩn này có tính nhân, và sự kiện `Quaternion.normSq_eq_zero`.

```lean
example (x y : Quaternion ℝ) (h : x * y = 0) : x = 0 ∨ y = 0 := by
  sorry
```
:::

## Cùng trao đổi

- Trong @thm:divr-crossed-product, ta không bao giờ cần biết rằng $F$ là trường cố định của một nhóm Galois theo nghĩa của A5. Bước nào của chứng minh sẽ không còn đúng nếu $G$ chỉ là một tập các tự đẳng cấu, không phải là một nhóm?
- @thm:divr-norm-criterion biến một câu hỏi về một vành không giao hoán thành một câu hỏi về một trường. Vì sao chỉ ra rằng $2$ không phải là chuẩn lại dễ hơn chỉ ra rằng mọi phần tử khác không của $A$ đều có nghịch đảo?
- Đại số $\mathbb{C}((t; \sigma))$ có bậc $2$ trên $\mathbb{R}((t^2))$, giống như $\mathbb{H}$ trên $\mathbb{R}$, nhưng nó không chứa $\mathbb{H}$ (@exr:divr-no-quaternions). Điều này cho bạn biết gì về tâm?
- *Dạy lại cho người khác.* Giải thích cho một người bạn vì sao $(c u)^n = N(c) \, b$ trong một đại số cyclic, và vì sao điều này chỉ ra rằng một đại số cyclic với $b$ là một chuẩn có ước của không.
- Dự án: mở rộng `examples/A18/cyclic` cho trường $\mathbb{Q}(\zeta_9 + \zeta_9^{-1})$ bậc $3$, tìm tự đẳng cấu của trường này, và dùng phương pháp của @prop:divr-degree-three để thử xem số nào trong các số $2, 3, 5, 7$ là chuẩn.

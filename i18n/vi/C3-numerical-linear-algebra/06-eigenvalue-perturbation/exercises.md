---
title: Bài tập
source: content/C3-numerical-linear-algebra/06-eigenvalue-perturbation/exercises.md
source_hash: "7b90fbeb"
translator: agent
reviewed_by: ""
---

::: exercise exr:ept-kappa-2x2 {level=1}
Cho $A$ có các hàng $(1, c)$ và $(0, 2)$.

1. Tìm các vectơ riêng phải và trái cho cả hai trị riêng, và chứng minh rằng cả hai số điều kiện đều bằng $\sqrt{1 + c^{2}}$.
2. Với khối Jordan $J_2$, chứng minh rằng các vectơ riêng trái và phải thỏa mãn $y^{*} x = 0$.
:::

::: exercise exr:ept-field-diagonal {level=1}
1. Chứng minh rằng $W(\operatorname{diag}(1, 2)) = [1, 2]$.
2. Tìm $W(\operatorname{diag}(1, i, -1))$.
:::

::: exercise exr:ept-diagonal-pseudospectra {level=1}
Cho $A = \operatorname{diag}(0, 1)$. Mô tả $\Lambda_\varepsilon(A)$ với mọi $\varepsilon > 0$. Với những $\varepsilon$ nào thì nó liên thông?
:::

::: exercise exr:ept-dep-2x2 {level=2}
1. Chứng minh rằng ma trận có các hàng $(1, c)$ và $(0, 2)$ có $\operatorname{dep}(A) = \lvert c \rvert$, và rằng $\operatorname{dep}(J_n) = \sqrt{n - 1}$.
2. Chứng minh rằng ma trận thực có các hàng $(p, q)$ và $(r, s)$ chuẩn tắc khi và chỉ khi $q = r$, hoặc $q = -r$ và $p = s$.
:::

::: exercise exr:ept-elliptical {level=2}
1. Dùng @prop:ept-elliptical-range để tìm $W(A)$ với ma trận có các hàng $(1, 2)$ và $(0, 3)$, và kiểm tra phương trình trong @fig:ept-field.
2. Chứng minh rằng $W(A)$ là hình tròn đơn vị đóng với ma trận có các hàng $(0, 2)$ và $(0, 0)$.
3. Bán kính số là $r(A) = \max \{ \lvert z \rvert : z \in W(A) \}$. Chứng minh rằng $\lVert A \rVert / 2 \le r(A) \le \lVert A \rVert$, với dấu bằng ở vế trái cho ma trận của phần 2.
:::

::: exercise exr:ept-field-basic {level=2}
Chứng minh phần thứ hai và phần thứ ba của @prop:ept-spectrum-in-field.
:::

::: exercise exr:ept-nonnormal {level=2}
Cho $A$ có các hàng $(0, t)$ và $(0, 0)$ với $t > 0$.

1. Cho $E$ có một phần tử duy nhất $\delta > 0$ ở vị trí $(2, 1)$. Chứng minh rằng @eq:ept-hw không đúng, với các trị riêng được ghép theo bất kỳ thứ tự nào, khi $2 t > \delta$.
2. Cho $x = (\cos \varphi, \sin \varphi)$ và $\theta = x^{*} A x$. Chứng minh rằng $\lVert A x - \theta x \rVert = t \sin^{2} \varphi$, trong khi $\theta = t \cos \varphi \sin \varphi$ cách trị riêng duy nhất 0 đúng một khoảng như thế. Vậy @prop:ept-residual có thể sai với một thừa số tùy ý.
:::

::: exercise exr:ept-canonical-svd {level=2}
Tìm các góc chính tắc và các vectơ chính giữa $\operatorname{span}(e_1, e_2)$ và không gian căng bởi $(1, 1, 1, 1) / 2$ và $(1, -1, 1, -1) / 2$ trong $\mathbb{R}^4$.
:::

::: exercise exr:ept-kato-temple-2x2 {level=2}
Cho $A = \operatorname{diag}(1, 3)$ và $x = (\cos \varphi, \sin \varphi)$ với $0 < \varphi < \pi / 4$. Tính $\theta$ và $\lVert r \rVert$, và chứng minh rằng cận dưới của @eq:ept-kato-temple với $\beta = 3$ bằng đúng 1.
:::

::: exercise exr:ept-wilkinson {level=2}
Cho $A$ có các hàng $(1, c)$ và $(0, 2)$ với $c > 0$. Tìm phần tử $e$ ở vị trí $(2, 1)$ làm cho các trị riêng của $A + e \, e_2 e_1^{\mathsf T}$ bằng nhau. So sánh $\lvert e \rvert$ với cận @eq:ept-wilkinson khi $c = 100$.
:::

::: exercise exr:ept-henrici-2x2 {level=3}
1. Đi theo chứng minh của @thm:ept-henrici với $n = 2$, và chứng minh rằng mọi trị riêng của $A + E$ cách một trị riêng của $A$ không quá $\lVert E \rVert + (\nu \lVert E \rVert)^{1/2}$.
2. Với $J_n$, $\nu = \lVert N \rVert = 1$ và nhiễu loạn ở góc có cỡ $\varepsilon$, so sánh cận của định lý với $\varepsilon^{1/n}$ khi $\varepsilon \to 0$.
:::

::: exercise exr:ept-davis-kahan-residual {level=3}
Cho $A$ Hermite, cho $\hat{X}$ có $k$ cột trực chuẩn, và cho $M = \hat{X}^{*} A \hat{X}$ và $R = A \hat{X} - \hat{X} M$. Giả sử các trị riêng của $M$ nằm trong $[a, b]$, và các trị riêng của $A$ trong $\Lambda_2$ nằm ngoài $(a - \delta, b + \delta)$. Chứng minh rằng $\lVert \sin \Theta(X_1, \hat{X}) \rVert \le \lVert R \rVert / \delta$, trong đó $X_1$ như trong @thm:ept-davis-kahan.
:::

::: exercise exr:ept-pseudospectra-components {level=3}
1. Chứng minh rằng $\Lambda_\varepsilon(A)$ mở và nằm trong hình tròn $\lvert z \rvert < \lVert A \rVert + \varepsilon$.
2. Chứng minh rằng $\Lambda_\varepsilon(A^{*})$ là liên hợp phức của $\Lambda_\varepsilon(A)$.
3. Chứng minh rằng mọi thành phần liên thông của $\Lambda_\varepsilon(A)$ chứa một trị riêng của $A$. Gợi ý: áp dụng nguyên lý cực đại cho $u^{*} (z I - A)^{-1} v$ với các vectơ đơn vị $u$ và $v$ cố định.
:::

::: exercise exr:ept-support {level=3}
Cho $H_\phi = (e^{-i \phi} A + e^{i \phi} A^{*}) / 2$.

1. Chứng minh rằng $\max \{ \operatorname{Re} (e^{-i \phi} z) : z \in W(A) \} = \lambda_1(H_\phi)$, đạt được tại $x^{*} A x$ với một vectơ riêng đơn vị $x$ của $H_\phi$.
2. Dùng @thm:ept-toeplitz-hausdorff để chứng minh rằng $W(A)$ là giao của các nửa mặt phẳng $\operatorname{Re}(e^{-i \phi} z) \le \lambda_1(H_\phi)$ trên mọi $\phi$. Điều này biện minh cho @alg:ept-field-boundary.
:::

::: exercise exr:ept-kreiss {level=4 source=trefethen2005}
1. Viết $A^k$ thành tích phân Cauchy của $z^k (z I - A)^{-1}$ trên đường tròn $\lvert z \rvert = 1 + 1 / (k + 1)$, và chứng minh $\lVert A^k \rVert \le e (k + 1) K(A)$.
2. Đọc trong sách của Trefethen và Embree cách một bổ đề của Spijker thay $k + 1$ bằng $n$.
:::

::: exercise exr:ept-gershgorin {level=4 source=gershgorin1931}
Đọc bài báo của Gershgorin. Dùng định lý của ông cho $V^{-1} (A + E) V$, như trong @fig:ept-bauer-fike, để ghép một đối một các trị riêng của $A + E$ với các trị riêng của $A$ khi $\lVert V^{-1} E V \rVert_\infty$ nhỏ hơn một nửa khoảng cách nhỏ nhất giữa chúng. Giải thích vì sao một phép đồng dạng đường chéo có thể thu nhỏ một hình tròn với cái giá là các hình tròn khác.
:::

::: exercise exr:ept-convection {level=3 compute=true}
Sai phân trung tâm cho $- \nu u'' + u'$ trên $(0, 1)$ với $u(0) = u(1) = 0$, $\nu = 0.02$ và $h = 1 / 41$ cho ma trận ba đường chéo $A$ cấp 40 với $2 \nu / h^{2}$ trên đường chéo, $- \nu / h^{2} - 1 / (2 h)$ ở dưới nó và $- \nu / h^{2} + 1 / (2 h)$ ở trên nó.

1. Chứng minh rằng các trị riêng là thực, và tìm chúng bằng một phép đồng dạng đường chéo đưa về một ma trận đối xứng.
2. Vẽ $\Lambda_\varepsilon(A)$ với $\varepsilon = 10^{-1}, 10^{-2}, 10^{-3}$ bằng `Grid`, và so sánh với các trị riêng.
3. Tìm $\kappa(D)$ của phép đồng dạng đường chéo ở phần 1, và giải thích các hình vẽ.
:::

::: exercise exr:ept-lean {level=2 lean=true}
Ma trận có các hàng $(4, 1)$ và $(2, 5)$ là chéo trội ngặt. Chứng minh trong Lean rằng nó không suy biến, dùng `det_ne_zero_of_sum_row_lt_diag`.

```lean
import Mathlib

theorem ept_nonsingular : (!![(4 : ℝ), 1; 2, 5]).det ≠ 0 := by
  sorry
```
:::

::: lean exr:ept-lean
:::

## Cùng trao đổi

- Một chương trình báo các trị riêng của một ma trận không chuẩn tắc tới 16 chữ số. Bạn sẽ tin những chữ số nào, và bạn sẽ tính gì để quyết định?
- Các trị riêng, miền giá trị số và các giả phổ là ba tập trong mặt phẳng phức. Với những câu hỏi nào về $A^k$ và $e^{tA}$ thì mỗi tập là tập đúng để xét?
- Vì sao một thư viện nên tính không gian con bất biến của một cụm trị riêng thay vì các vectơ riêng riêng lẻ?

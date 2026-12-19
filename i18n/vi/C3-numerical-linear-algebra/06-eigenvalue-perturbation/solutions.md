---
title: Lời giải
source: content/C3-numerical-linear-algebra/06-eigenvalue-perturbation/solutions.md
source_hash: "1cf2a429"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ept-opening
1. Đa thức đặc trưng là $z^{8} - 10^{-16}$, nên các trị riêng là $10^{-2} e^{2 \pi i k / 8}$, có môđun $0.01$.
2. $T$ đối xứng, nên ma trận vectơ riêng của nó trực giao và $\kappa(V) = 1$.
3. Không. Mọi điểm của hình tròn bán kính khoảng $0.1$ là trị riêng của một ma trận cách $J_{16}$ không quá $10^{-16}$.
:::

::: answer chk:ept-left-right
1. $y = e_2$ và $x = (c, 1)$, nên $\lvert y^{*} x \rvert = 1$ và $\kappa(2) = \lVert x \rVert = \sqrt{1 + c^{2}}$.
2. $A x = \lambda x$ với $\lambda$ thực cho $x^{*} A = \lambda x^{*}$, nên $y = x$.
3. Khoảng $\lVert E \rVert$ chia cho khoảng cách $0.001$, tức là $10^{-3}$ radian.
:::

::: answer chk:ept-normality
1. $A$ tam giác với hai số một trong $N$, nên $\operatorname{dep}(A) = \sqrt{2}$.
2. Khi đó $A = Q D Q^{*}$ với $D$ đường chéo, và $D$ giao hoán với $D^{*}$.
3. $\theta = 2 \cdot 10^{-8}$, và chặn là $\theta^{1/2} = 1.4 \cdot 10^{-4}$.
:::

::: answer chk:ept-hermitian
1. Các trị riêng của $A + E$ là $1.6 \pm 0.51$, tức là $1.090$ và $2.110$. Các độ dịch chuyển $0.090$ và $0.110$ nhỏ hơn $\lVert E \rVert = 0.2$, và tổng bình phương của chúng là $0.020 \le \lVert E \rVert_F^{2} = 0.04$.
2. Các phần tử không âm, và mỗi hàng và mỗi cột của $W$ là một vectơ đơn vị.
3. $\lvert \lambda - 2 \rvert \le 10^{-4} / 1 = 10^{-4}$.
:::

::: answer chk:ept-subspaces
1. $X^{\mathsf T} Y = \operatorname{diag}(1, 0)$, nên các góc là 0 và $\pi / 2$.
2. Theo Weyl, các trị riêng của $A + E$ gần 1 và 2 nằm trong $[0.9, 2.1]$, nên $\delta = 7.9$ và sin nhiều nhất là $0.1 / 7.9 = 0.013$.
3. Trị riêng bị nhiễu loạn nằm trong $[0.99, 1.01]$, nên khoảng cách $\delta$ của nó tới $1.001$ nhiều nhất là $0.011$. Vậy chặn ít nhất khoảng 0.9 và không nói được gì.
:::

::: answer chk:ept-pseudospectra
1. Hợp của các hình tròn mở bán kính $0.6$ quanh 0 và 1 (@prop:ept-normal-pseudospectra), tập này liên thông.
2. $E = 10^{-16} e_{16} e_1^{\mathsf T}$, theo @eq:ept-corner.
3. $z I - U^{*} A U = U^{*} (z I - A) U$ có các giá trị kỳ dị của $z I - A$.
:::

::: answer chk:ept-field
1. Đoạn thẳng từ 1 tới $i$, và $\omega(A) = 1$.
2. Phần Hermite có các hàng $(0, 1)$ và $(1, 0)$, nên $\omega(A) = 1$, và $\lVert e^{tA} \rVert = \lVert I + t A \rVert$ bắt đầu tăng với độ dốc 1.
3. $\lVert \sum_k A^k / z^{k + 1} \rVert \le \sum_k \lVert A \rVert^{k} / \lvert z \rvert^{k + 1} = 1 / (\lvert z \rvert - \lVert A \rVert)$. Vậy $\Lambda_\varepsilon(A)$ nằm trong hình tròn $\lvert z \rvert < \lVert A \rVert + \varepsilon$.
:::

## Bài tập

::: solution exr:ept-kappa-2x2
1. Với 1: $x = e_1$ và $y = (1, -c)$. Với 2: $x = (c, 1)$ và $y = e_2$. Trong cả hai trường hợp $\lvert y^{*} x \rvert = 1$ và $\kappa = \sqrt{1 + c^{2}}$.
2. $J_2 x = 0$ cho $x = e_1$, và $y^{*} J_2 = 0$ cho $y = e_2$.
:::

::: solution exr:ept-field-diagonal
1. $x^{*} A x = \lvert x_1 \rvert^{2} + 2 \lvert x_2 \rvert^{2}$ với $\lvert x_1 \rvert^{2} + \lvert x_2 \rvert^{2} = 1$ nhận mọi giá trị trong $[1, 2]$.
2. $\lvert x_1 \rvert^{2} + i \lvert x_2 \rvert^{2} - \lvert x_3 \rvert^{2}$ chạy khắp tam giác đóng có các đỉnh 1, $i$ và $-1$.
:::

::: solution exr:ept-diagonal-pseudospectra
Hợp của các hình tròn mở bán kính $\varepsilon$ quanh 0 và 1 (@prop:ept-normal-pseudospectra). Nó liên thông khi và chỉ khi $\varepsilon > 1/2$.
:::

::: solution exr:ept-dep-2x2
1. Theo @eq:ept-dep, $\operatorname{dep}(A)^{2} = 1 + c^{2} + 4 - 1 - 4 = c^{2}$. $J_n$ là dạng Schur của chính nó với $\lVert N \rVert_F^{2} = n - 1$.
2. Trong $A A^{\mathsf T} = A^{\mathsf T} A$, các phần tử $(1, 1)$ cho $q^{2} = r^{2}$, và các phần tử $(1, 2)$ cho $(p - s)(r - q) = 0$. Ngược lại, cả hai loại đều giao hoán với chuyển vị của chúng.
:::

::: solution exr:ept-elliptical
1. Các tiêu điểm là 1 và 3, bán trục nhỏ là $\operatorname{dep}(A) / 2 = 1$, và bán trục lớn là $\sqrt{1 + 1}$. Vậy $(u - 2)^{2} / 2 + v^{2} \le 1$.
2. Cả hai tiêu điểm là 0 và trục nhỏ bằng 2. Trực tiếp, $x^{*} A x = 2 \bar{x}_1 x_2$ nhận mọi giá trị có môđun nhiều nhất 1.
3. $r(A) \le \lVert A \rVert$ là hiển nhiên. Viết $A = H + i K$ với $H$, $K$ Hermite. Khi đó $x^{*} H x = \operatorname{Re} x^{*} A x$, nên $\lVert H \rVert \le r(A)$, và tương tự $\lVert K \rVert \le r(A)$, nên $\lVert A \rVert \le 2 r(A)$. Ở phần 2, $\lVert A \rVert = 2$ và $r(A) = 1$.
:::

::: solution exr:ept-field-basic
$W(A)$ là ảnh liên tục của mặt cầu đơn vị compact. $x \mapsto U x$ ánh xạ mặt cầu lên chính nó, và $x^{*} (\alpha A + \beta I) x = \alpha x^{*} A x + \beta$. Nếu $A = U \Lambda U^{*}$, thì $x^{*} A x = \sum_i \lvert c_i \rvert^{2} \lambda_i$ với $c = U^{*} x$, và các trọng số $\lvert c_i \rvert^{2}$ chạy khắp mọi bộ trọng số lồi.
:::

::: solution exr:ept-nonnormal
1. $A + E$ có các trị riêng $\pm \sqrt{t \delta}$, nên tổng bình phương các độ dịch chuyển là $2 t \delta$, lớn hơn $\lVert E \rVert_F^{2} = \delta^{2}$ khi $2 t > \delta$.
2. $A x - \theta x = t \sin^{2} \varphi \, (\sin \varphi, -\cos \varphi)$. Tỉ số của $\lvert \theta \rvert$ với phần dư là $\lvert \cot \varphi \rvert$, không bị chặn khi $\varphi \to 0$.
:::

::: solution exr:ept-canonical-svd
$X^{\mathsf T} Y$ có các hàng $(1/2, 1/2)$ và $(1/2, -1/2)$, tức là $1 / \sqrt{2}$ nhân với một ma trận trực giao. Cả hai góc đều là 45 độ. Mọi vectơ đơn vị của $\operatorname{span}(e_1, e_2)$ là một vectơ chính, chẳng hạn $e_1$ cùng với $(1, 0, 1, 0) / \sqrt{2}$.
:::

::: solution exr:ept-kato-temple-2x2
Với $s = \sin \varphi$ và $c = \cos \varphi$, $\theta = 1 + 2 s^{2}$ và $r = (-2 s^{2} c, 2 c^{2} s)$, nên $\lVert r \rVert = 2 s c = \sin 2 \varphi$. Khi đó $\beta - \theta = 2 c^{2}$ và $\theta - \lVert r \rVert^{2} / (\beta - \theta) = 1 + 2 s^{2} - 2 s^{2} = 1$.
:::

::: solution exr:ept-wilkinson
Đa thức đặc trưng $z^{2} - 3 z + 2 - c e$ có biệt thức $1 + 4 c e$, biệt thức này bằng không khi $e = -1 / (4 c) = -0.0025$. Chặn @eq:ept-wilkinson vào khoảng $\lVert A \rVert / c \approx 1$, lớn hơn 400 lần.
:::

::: solution exr:ept-henrici-2x2
1. Với $n = 2$, chứng minh cho $\delta^{2} \le \lVert E \rVert \delta + \nu \lVert E \rVert$. Nghiệm dương của phương trình bậc hai này nhiều nhất là $\lVert E \rVert + (\nu \lVert E \rVert)^{1/2}$.
2. $\theta = n \varepsilon$, nên chặn là $n^{1/n} \varepsilon^{1/n}$, quá lớn một thừa số $n^{1/n} < 1.45$.
:::

::: solution exr:ept-davis-kahan-residual
Với $S = X_2^{*} \hat{X}$, $X_2^{*} R = \Lambda_2 S - S M$. Như trong chứng minh của @thm:ept-davis-kahan, với $c = (a + b) / 2$ và $\rho = (b - a) / 2$, ta có $\lVert (\Lambda_2 - c I) S \rVert \ge (\rho + \delta) \lVert S \rVert$ và $\lVert S (M - c I) \rVert \le \rho \lVert S \rVert$, vì $M - c I$ Hermite với các trị riêng trong $[-\rho, \rho]$. Vậy $\delta \lVert S \rVert \le \lVert R \rVert$.
:::

::: solution exr:ept-pseudospectra-components
1. $\sigma_{\min}(z I - A)$ liên tục theo $z$, và $\sigma_{\min}(z I - A) \ge \lvert z \rvert - \lVert A \rVert$.
2. $\bar{z} I - A^{*} = (z I - A)^{*}$.
3. Cho $\Omega$ là một thành phần không chứa trị riêng nào. Trên biên của nó, $\lVert (z I - A)^{-1} \rVert \le 1 / \varepsilon$. Khi đó, theo nguyên lý cực đại, hàm giải tích $u^{*} (z I - A)^{-1} v$ có môđun nhiều nhất $1 / \varepsilon$ trên $\Omega$. Lấy cực đại trên các vectơ đơn vị $u$, $v$ cho $\lVert (z I - A)^{-1} \rVert \le 1 / \varepsilon$ trên $\Omega$, một mâu thuẫn.
:::

::: solution exr:ept-support
1. $\operatorname{Re}(e^{-i \phi} x^{*} A x) = x^{*} H_\phi x$, và cực đại của nó trên các vectơ đơn vị $x$ là $\lambda_1(H_\phi)$.
2. Theo phần 1, $W(A)$ nằm trong mỗi nửa mặt phẳng. Một điểm nằm ngoài tập lồi compact $W(A)$ được tách chặt khỏi nó bởi một đường thẳng, nên nằm ngoài một trong các nửa mặt phẳng.
:::

::: solution exr:ept-kreiss
1. Với $r > 1$, đường tròn có độ dài $2 \pi r$, và $\lVert (z I - A)^{-1} \rVert \le K(A) / (r - 1)$ trên nó. Vậy $\lVert A^k \rVert \le r^{k + 1} K(A) / (r - 1)$. Với $r = 1 + 1 / (k + 1)$, đại lượng này nhiều nhất là $e (k + 1) K(A)$.
2. Tích phân từng phần cho $A^k = -\frac{1}{2 \pi i (k + 1)} \oint z^{k + 1} R'(z) \, dz$ với $R(z) = (z I - A)^{-1}$. Với $u$ và $v$ đơn vị, $f = u^{*} R v$ là hàm hữu tỉ bậc $n$, và $\oint \lvert f' \rvert \lvert dz \rvert$ là độ dài cung của ảnh của đường tròn qua $f$. Bổ đề Spijker chặn nó bởi $2 \pi n$ nhân với môđun lớn nhất của hàm trên đường tròn [@spijker1991], ở đây là $K(A) / (r - 1)$. Vậy $\lvert u^{*} A^k v \rvert \le n r^{k + 1} K(A) / ((k + 1)(r - 1)) \le e n K(A)$ với cùng $r$ đó.
:::

::: solution exr:ept-gershgorin
Cho $F = V^{-1} E V$. Hình tròn thứ $i$ của $\Lambda + F$ nằm trong hình tròn bán kính $\lVert F \rVert_\infty$ quanh $\lambda_i$. Nếu các hình tròn này rời nhau, mỗi hình tròn chứa đúng một trị riêng theo @thm:man-gershgorin. Trong $D^{-1} (\Lambda + F) D$, một $d_i$ lớn chia các phần tử ngoài đường chéo của hàng $i$ cho $d_i$ nhưng nhân cột $i$ với $d_i$, nên các hình tròn khác lớn lên.
:::

::: solution exr:ept-convection
1. Ở đây $a = -54.12$ ở dưới, $c = -13.12$ ở trên và $d = 67.24$. Vì $a c > 0$, $D = \operatorname{diag}((a / c)^{j / 2})$ làm cho $D^{-1} A D$ đối xứng. Các trị riêng $d - 2 \sqrt{a c} \cos(k \pi / 41)$ chạy từ $14.10$ tới $120.38$.
2. Tại $z = 67.24$, $\sigma_{\min}(z I - A) \approx 2.5 \cdot 10^{-11}$, và tại $67.24 + 20 i$ nó vào khoảng $3 \cdot 10^{-5}$. Vậy $\Lambda_{0.001}(A)$ vươn ra xa trục 20 đơn vị. Các tập này lấp đầy phần lớn hình elip vạch bởi $d + a e^{i t} + c e^{-i t}$.
3. $\kappa(D) = 4.125^{19.5} \approx 10^{12}$. Ma trận này rất xa tính chuẩn tắc, và các trị riêng thực của nó nói rất ít về $A + E$.
:::

::: solution exr:ept-lean
Tổng các phần tử ngoài đường chéo trên các hàng là $1 < 4$ và $2 < 5$. Bổ đề đưa khẳng định về các bất đẳng thức này, `fin_cases` tách các hàng, và `simp` cùng `norm_num` tính các tổng.

```lean
import Mathlib

theorem ept_nonsingular : (!![(4 : ℝ), 1; 2, 5]).det ≠ 0 := by
  apply det_ne_zero_of_sum_row_lt_diag
  intro k
  rw [Finset.sum_erase_eq_sub (Finset.mem_univ _)]
  fin_cases k <;> simp [Fin.sum_univ_two] <;> norm_num
```
:::

---
title: Miền giá trị số và tăng trưởng tạm thời
source: content/C3-numerical-linear-algebra/06-eigenvalue-perturbation/07-ept-field.md
source_hash: "6cf625c6"
translator: agent
reviewed_by: ""
---

Các trị riêng quyết định $A^k$ và $e^{tA}$ khi $k$ và $t$ lớn, nhưng với một ma trận không chuẩn tắc, chúng nói được rất ít về $k$ và $t$ vừa phải. Miền giá trị số kiểm soát $e^{tA}$ khi $t$ nhỏ, và định lý Kreiss nối các lũy thừa với các giả phổ.

## Miền giá trị số

::: definition def:ept-field-of-values (Miền giá trị số)
**Miền giá trị số**, hay vùng số, của $A$ là tập
$$ W(A) = \{ x^{*} A x : x \in \mathbb{C}^n, \ \lVert x \rVert = 1 \} . $$
:::

::: lean def:ept-field-of-values
:::

::: proposition prop:ept-spectrum-in-field (Các tính chất cơ bản)
Cho $A$ là một ma trận $n \times n$.

1. Mọi trị riêng của $A$ nằm trong $W(A)$.
2. $W(A)$ compact, $W(U^{*} A U) = W(A)$ với $U$ unita, và $W(\alpha A + \beta I) = \alpha W(A) + \beta$ với $\alpha$ và $\beta$ phức.
3. Nếu $A$ chuẩn tắc, $W(A)$ là bao lồi của các trị riêng. Nếu $A$ Hermite, $W(A) = [\lambda_n, \lambda_1]$.
:::

::: proof
Với một vectơ riêng đơn vị $x$ có $A x = \lambda x$, ta được $x^{*} A x = \lambda$, điều này chứng minh khẳng định thứ nhất. Các khẳng định còn lại là @exr:ept-field-basic.
:::

::: lean prop:ept-spectrum-in-field
:::

Với một ma trận $2 \times 2$, $W(A)$ có một mô tả chính xác.

::: proposition prop:ept-elliptical-range (Định lý miền elip) {lean="none: mô tả miền giá trị số của một ma trận 2 nhân 2 như một đĩa elip cần một phép tính dài trong mặt phẳng, và Mathlib không có đĩa elip"}
Cho $A$ cỡ $2 \times 2$ với các trị riêng $\lambda_1$ và $\lambda_2$. Khi đó $W(A)$ là hình elip đóng có các tiêu điểm $\lambda_1$ và $\lambda_2$ và trục nhỏ có độ dài $\operatorname{dep}(A)$. Nếu $\operatorname{dep}(A) = 0$, nó là đoạn thẳng từ $\lambda_1$ tới $\lambda_2$.
:::

::: proof
Một dạng Schur unita cho $A = Q \begin{pmatrix} \lambda_1 & c \\ 0 & \lambda_2 \end{pmatrix} Q^{*}$ với $\lvert c \rvert = \operatorname{dep}(A)$. Phép dịch, phép quay và một phép đồng dạng unita đường chéo di chuyển các tiêu điểm và $W(A)$ như nhau (@prop:ept-spectrum-in-field), nên ta có thể giả sử $A = \begin{pmatrix} a & b \\ 0 & -a \end{pmatrix}$ với $a, b \ge 0$.

Sai khác một thừa số có môđun 1, mọi vectơ đơn vị có dạng $x = (\cos t, e^{i \varphi} \sin t)$ với $0 \le t \le \pi / 2$. Với $s = 2 t$ và $B = b / 2$,
$$ x^{*} A x = a \cos s + B \sin s \, e^{i \varphi} , \qquad 0 \le s \le \pi . $$ {#eq:ept-2x2-field}
Cho $u + i v$ là điểm này và $R^{2} = a^{2} + B^{2}$. Ta khẳng định rằng $W(A)$ là tập $\mathcal{E}$ cho bởi $u^{2} / R^{2} + v^{2} / B^{2} \le 1$, có các tiêu điểm $\pm a$ và trục nhỏ $2 B = \operatorname{dep}(A)$.

$W(A) \subseteq \mathcal{E}$: theo bất đẳng thức Cauchy-Schwarz, $u^{2} = (a \cos s + B \sin s \cos \varphi)^{2} \le R^{2} (\cos^{2} s + \sin^{2} s \cos^{2} \varphi)$. Vậy $u^{2} / R^{2} \le 1 - \sin^{2} s \sin^{2} \varphi = 1 - v^{2} / B^{2}$.

$\mathcal{E} \subseteq W(A)$: với $s$ cố định, các điểm @eq:ept-2x2-field tạo thành đường tròn tâm $a \cos s$ bán kính $B \sin s$. Một điểm $(u, v)$ nằm trên đường tròn đó khi $h = u^{2} + v^{2} - B^{2} - 2 a u \gamma + R^{2} \gamma^{2}$ bằng không, với $\gamma = \cos s$. Tại $\gamma = \pm 1$, $h = (u \mp a)^{2} + v^{2} \ge 0$. Tại $\gamma = a u / R^{2}$, $h = B^{2} (u^{2} / R^{2} + v^{2} / B^{2} - 1) \le 0$ trên $\mathcal{E}$. Vậy $h$ có một không điểm. Nếu $b = 0$, các điểm lấp đầy đoạn $[-a, a]$.
:::

::: theorem thm:ept-toeplitz-hausdorff (Toeplitz và Hausdorff) {lean="none: chứng minh quy về định lý miền giá trị elip cho các phép nén cấp 2, prop:ept-elliptical-range, cũng chưa được phát biểu"}
Miền giá trị số của mọi ma trận vuông là lồi.
:::

::: proof
Cho $z_1 = x_1^{*} A x_1$ và $z_2 = x_2^{*} A x_2$ với $x_1$, $x_2$ đơn vị, không là bội của nhau. Cho ma trận $P$ cỡ $n \times 2$ có các cột trực chuẩn căng $x_1$ và $x_2$. Các vectơ đơn vị của không gian căng là $P w$ với $\lVert w \rVert = 1$, và $(P w)^{*} A (P w) = w^{*} P^{*} A P w$. Vậy $W(P^{*} A P)$ là một tập con của $W(A)$ chứa $z_1$ và $z_2$. Theo @prop:ept-elliptical-range, nó lồi, nên nó chứa đoạn thẳng từ $z_1$ tới $z_2$.
:::

## Tính biên

Vì $\operatorname{Re} x^{*} A x = x^{*} H x$ với $H = (A + A^{*}) / 2$, phần thực lớn nhất trên $W(A)$ là $\lambda_1(H)$, đạt được tại một vectơ riêng đơn vị $x$ của $H$. Quay $A$ một góc bằng cách nhân với $e^{-i \phi}$ cho các hướng còn lại (@exr:ept-support).

::: algorithm alg:ept-field-boundary (Biên của miền giá trị số)
1. với $\phi = 2 \pi k / m$, $k = 0, \dots, m - 1$:
2. | $H \leftarrow (e^{-i \phi} A + e^{i \phi} A^{*}) / 2$
3. | $x \leftarrow$ một vectơ riêng đơn vị của $H$ ứng với trị riêng lớn nhất của nó
4. | $z_k \leftarrow x^{*} A x$
5. trả về các điểm $z_0, \dots, z_{m - 1}$, theo thứ tự ngược kim đồng hồ
:::

`FieldBoundary` trong `examples/C3/pspec/` viết $H = P + i Q$ thành ma trận đối xứng thực với các khối $P$, $-Q$, $Q$ và $P$, ma trận này có cùng các trị riêng, mỗi trị riêng lặp hai lần, và dùng một bộ giải Jacobi. @fig:ept-field cho thấy hai miền giá trị số.

::: figure fig:ept-field {fig=c3-ept-field width=0.9}
(a) $W(A)$ với các hàng $(1, 2)$ và $(0, 3)$: hình elip đóng $(u - 2)^{2} / 2 + v^{2} \le 1$ (màu nhấn) với các tiêu điểm 1 và 3 (màu đen). Các chấm xám là $x^{*} A x$ với 400 vectơ đơn vị ngẫu nhiên $x$. (b) Một ma trận thực ngẫu nhiên $R$ cấp 8: biên của $W(R)$ từ 180 hướng và các trị riêng. Hoành độ số là $0.548$ (nét đứt), so với $0.427$ của các trị riêng. Bán kính số là $0.723$, và $\lVert R \rVert = 0.954$.
:::

## Hoành độ số và hàm mũ

**Hoành độ số** $\omega(A) = \max \operatorname{Re} W(A) = \lambda_1(H)$ kiểm soát phần đầu của $e^{tA}$:
$$ \lVert e^{tA} \rVert \le e^{t \omega(A)} \quad (t \ge 0) , \qquad \frac{d}{dt} \lVert e^{tA} \rVert \Big|_{t = 0^{+}} = \omega(A) . $$ {#eq:ept-omega}
Với cận, $x(t) = e^{tA} x_0$ có $\frac{d}{dt} \lVert x \rVert^{2} = 2 \operatorname{Re} x^{*} A x \le 2 \omega(A) \lVert x \rVert^{2}$. Với độ dốc, trị riêng lớn nhất của $(I + t A)^{*} (I + t A) = I + 2 t H + t^{2} A^{*} A$ là $1 + 2 t \omega(A) + O(t^{2})$.

Hoành độ phổ $\alpha(A) = \max \operatorname{Re} \lambda_i \le \omega(A)$ kiểm soát $e^{tA}$ khi $t \to \infty$. Nếu $\alpha(A) < 0 < \omega(A)$, chuẩn thoạt đầu tăng rồi sau đó giảm, hiện tượng này gọi là **tăng trưởng tạm thời**. Một ma trận chuẩn tắc không có hiện tượng này, vì $\lVert e^{tA} \rVert = e^{t \alpha(A)}$ và $\lVert A^k \rVert = \rho(A)^k$.

## Lũy thừa và định lý ma trận Kreiss

Với các lũy thừa, $\lVert A^k \rVert \to 0$ khi [[spectral-radius|bán kính phổ]] $\rho(A)$ nhỏ hơn 1. Mức mà $\lVert A^k \rVert$ có thể tăng lên trước đó (@fig:ept-transient) được đo bằng hằng số Kreiss
$$ K(A) = \sup_{\lvert z \rvert > 1} (\lvert z \rvert - 1) \, \lVert (z I - A)^{-1} \rVert . $$ {#eq:ept-kreiss}
Theo ngôn ngữ giả phổ, $K(A) > \eta / \varepsilon$ khi $\Lambda_\varepsilon(A)$ chứa một điểm với $\lvert z \rvert > 1 + \eta$.

::: theorem thm:ept-kreiss (Định lý ma trận Kreiss) {lean="none: cận trên cần một tích phân đường của giải thức và một cận cho độ dài cung của các đường cong hữu tỉ, và Mathlib không có ước lượng như vậy"}
Với mọi ma trận $A$ cỡ $n \times n$,
$$ K(A) \le \sup_{k \ge 0} \lVert A^k \rVert \le e \, n \, K(A) . $$
:::

Với cận dưới, cho $M = \sup_k \lVert A^k \rVert < \infty$. Với $\lvert z \rvert > 1$, chuỗi Neumann $(z I - A)^{-1} = \sum_{k \ge 0} A^k / z^{k + 1}$ có chuẩn nhiều nhất $M / (\lvert z \rvert - 1)$. Cận trên khó hơn (@exr:ept-kreiss).

::: figure fig:ept-transient {fig=c3-ept-transient width=0.9}
(a) $\lVert A^k \rVert$ với các hàng $(0.9, 5)$ và $(0, 0.8)$. Nó tăng tới $13.48$ tại $k = 6$, rồi giảm. Đường cong nét đứt là $0.9^{k}$, tốc độ của bán kính phổ. Đường thẳng nét đứt là $K(A) = 8.61$. (b) $\lVert e^{tB} \rVert$ với $B = A - I$, có hoành độ phổ $-0.1$. Nó bắt đầu với độ dốc $\omega(B) = 2.35$ (đoạn màu đen) và đạt đỉnh $12.5$ gần $t = 6.9$.
:::

Trong hình (a), các cận của @thm:ept-kreiss đọc là $8.61 \le 13.48 \le 46.8$. Các trị riêng không hề gợi ý một sự tăng trưởng gấp 13 lần. Miền giá trị số dự đoán phần đầu của $\lVert e^{tB} \rVert$, và các giả phổ chặn độ lớn của nó.

::: check chk:ept-field
1. Tìm $W(A)$ và $\omega(A)$ với $A = \operatorname{diag}(1, i)$.
2. $\omega(A)$ bằng bao nhiêu với ma trận có các hàng $(0, 2)$ và $(0, 0)$, và nó nói gì về $\lVert e^{tA} \rVert$ khi $t$ nhỏ?
3. Từ chuỗi Neumann, chứng minh rằng $\lVert (z I - A)^{-1} \rVert \le 1 / (\lvert z \rvert - \lVert A \rVert)$ khi $\lvert z \rvert > \lVert A \rVert$. Điều này nói gì về $\Lambda_\varepsilon(A)$?
:::

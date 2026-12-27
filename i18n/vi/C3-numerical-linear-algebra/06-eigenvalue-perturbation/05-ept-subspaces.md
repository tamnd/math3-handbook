---
title: Không gian con bất biến và góc
source: content/C3-numerical-linear-algebra/06-eigenvalue-perturbation/05-ept-subspaces.md
source_hash: "933c934e"
translator: agent
reviewed_by: ""
---

Khi hai trị riêng gần nhau, các vectơ riêng của chúng có thể quay đi xa (@eq:ept-eigenvector-condition), nhưng mặt phẳng mà chúng căng có thể ổn định. Để nói điều này, ta cần góc giữa các không gian con.

## Các góc chính tắc

Cho $\mathcal{X}$ và $\mathcal{Y}$ là các không gian con số chiều $k$ của $\mathbb{C}^n$, với các cơ sở trực chuẩn nằm trong các cột của $X$ và $Y$.

::: definition def:ept-canonical-angles (Các góc chính tắc)
Cho $\cos \theta_1 \ge \dots \ge \cos \theta_k$ là các giá trị kỳ dị của $X^{*} Y$, với $0 \le \theta_1 \le \dots \le \theta_k \le \pi / 2$. Các số $\theta_i$ là **các góc chính tắc** giữa $\mathcal{X}$ và $\mathcal{Y}$. Ta viết $\Theta(\mathcal{X}, \mathcal{Y}) = \operatorname{diag}(\theta_1, \dots, \theta_k)$.
:::

::: lean def:ept-canonical-angles
:::

Chúng không phụ thuộc vào cách chọn cơ sở. Với $k = 1$, $\cos \theta_1 = \lvert x^{*} y \rvert$. Nếu $X^{*} Y = P \cos \Theta \, R^{*}$ là một SVD, các cột của $X P$ và $Y R$ là các vectơ chính, từng cặp tạo với nhau các góc $\theta_i$. @fig:ept-angles cho thấy hai mặt phẳng.

::: figure fig:ept-angles {fig=c3-ept-angles width=0.75}
Các mặt phẳng $\operatorname{span}(e_1, e_2)$ và $\operatorname{span}(e_1, \cos 35^\circ e_2 + \sin 35^\circ e_3)$, với các cơ sở được xoay sao cho không vectơ cơ sở nào của mặt phẳng này nằm trong mặt phẳng kia. Các góc chính tắc là 0 và 35 độ. Các vectơ chính là $e_1$ với $e_1$, và $e_2$ với vectơ nghiêng (màu nhấn).
:::

Góc lớn nhất đo khoảng cách giữa các không gian con. Cho $X_\perp$ là một cơ sở trực chuẩn của phần bù của $\mathcal{X}$. Vì $[X, X_\perp]$ unita, $Y^{*} Y = I$ cho
$$ (X_\perp^{*} Y)^{*} (X_\perp^{*} Y) = I - (X^{*} Y)^{*} (X^{*} Y) , $$
ma trận này có các trị riêng $1 - \cos^{2} \theta_i = \sin^{2} \theta_i$. Do đó
$$ \lVert \sin \Theta(\mathcal{X}, \mathcal{Y}) \rVert = \sin \theta_k = \lVert X_\perp^{*} Y \rVert . $$ {#eq:ept-sin-theta}
Nó cũng là khoảng cách $\lVert X X^{*} - Y Y^{*} \rVert$ giữa các phép chiếu trực giao.

## Định lý sin theta

Cho $A$ và $A + E$ Hermite, với $(A + E) \hat{X} = \hat{X} \hat{\Lambda}_1$ cho một ma trận trực chuẩn $\hat{X}$ cỡ $n \times k$ và một ma trận đường chéo $\hat{\Lambda}_1$ có các phần tử trong $[a, b]$. Cho $A = [X_1, X_2] \operatorname{diag}(\Lambda_1, \Lambda_2) [X_1, X_2]^{*}$ là một phép chéo hóa unita, với $X_1$ cỡ $n \times k$.

::: theorem thm:ept-davis-kahan (Davis và Kahan, định lý sin theta) {lean="none: phát biểu dùng bối cảnh của bài, một không gian con bất biến chính xác và một không gian con bất biến xấp xỉ, và chứng minh giải một phương trình Sylvester với các phổ tách rời, mà Mathlib không xử lý"}
Trong bối cảnh này, cho $\delta > 0$ và giả sử mọi trị riêng trong $\Lambda_2$ nằm ngoài khoảng $(a - \delta, b + \delta)$. Khi đó
$$ \lVert \sin \Theta(X_1, \hat{X}) \rVert \le \frac{\lVert E \hat{X} \rVert}{\delta} \le \frac{\lVert E \rVert}{\delta} . $$ {#eq:ept-davis-kahan}
:::

::: proof
Nhân $(A + E) \hat{X} = \hat{X} \hat{\Lambda}_1$ bên trái với $X_2^{*}$ và dùng $X_2^{*} A = \Lambda_2 X_2^{*}$. Với $S = X_2^{*} \hat{X}$, ta được
$$ \Lambda_2 S - S \hat{\Lambda}_1 = - X_2^{*} E \hat{X} . $$
Đặt $c = (a + b) / 2$ và $\rho = (b - a) / 2$, và viết vế trái thành $(\Lambda_2 - c I) S - S (\hat{\Lambda}_1 - c I)$. Các phần tử đường chéo của $\Lambda_2 - c I$ có môđun ít nhất $\rho + \delta$, và của $\hat{\Lambda}_1 - c I$ nhiều nhất $\rho$. Vậy $(\rho + \delta) \lVert S \rVert - \rho \lVert S \rVert \le \lVert E \hat{X} \rVert$. Vì $X_2$ căng phần bù của $X_1$, @eq:ept-sin-theta cho $\lVert S \rVert = \lVert \sin \Theta(X_1, \hat{X}) \rVert$.
:::

Theo định lý Weyl, khoảng cách $\delta$ ít nhất bằng khoảng cách của $A$ trừ đi $\lVert E \rVert$. Số hạng ở giữa của @eq:ept-davis-kahan là chuẩn của phần dư $A \hat{X} - \hat{X} \hat{\Lambda}_1 = - E \hat{X}$, nên định lý chặn góc của một không gian con tính được bằng một phần dư tính được (@exr:ept-davis-kahan-residual).

## Các trị riêng gần nhau

Trong hình (a) của @fig:ept-davis-kahan, sin đo được nằm giữa $0.13$ và $0.63$ lần cận. Trong hình (b), vectơ riêng của trị riêng gần 1 có khoảng cách $0.001$. Sin của nó vượt quá $0.3$ với một số $\lVert E \rVert \le 10^{-2}$. Mặt phẳng của hai vectơ riêng gần 1 có khoảng cách $\delta \approx 2$, và sin của nó ở dưới $\lVert E \rVert / \delta$.

::: figure fig:ept-davis-kahan {fig=c3-ept-davis-kahan width=0.9}
Sin của góc giữa các không gian con bất biến của $A$ và $A + E$ với $E$ đối xứng có chuẩn $\eta$. (a) $A = \operatorname{diag}(0, 1, 1.5, 2, 2.5, 3)$ và vectơ riêng của 0, so với cận $\eta / \delta$ với 40 độ lớn $\eta$. Mọi điểm nằm dưới đường chéo nét đứt. (b) $A = \operatorname{diag}(1, 1.001, 3, 4, 5, 6)$. Vectơ riêng đơn lẻ của trị riêng gần 1 (màu nhấn) quay đi xa khi $\eta$ vượt quá $10^{-3}$. Mặt phẳng của hai vectơ riêng gần 1 (màu đen) tuân theo cận với $\delta \approx 2$.
:::

Vậy các vectơ riêng của một cụm có điều kiện xấu, trong khi không gian con bất biến của cụm có điều kiện tốt khi cụm nằm xa phần còn lại.

::: check chk:ept-subspaces
1. Tìm các góc chính tắc giữa $\operatorname{span}(e_1, e_2)$ và $\operatorname{span}(e_1, e_3)$ trong $\mathbb{R}^3$.
2. Cho $A = \operatorname{diag}(1, 2, 10)$ và $\lVert E \rVert = 0.1$. Chặn góc giữa các mặt phẳng căng bởi hai vectơ riêng đầu tiên của $A$ và của $A + E$.
3. Vì sao @thm:ept-davis-kahan không nói gì về vectơ riêng đơn lẻ của trị riêng 1 của $\operatorname{diag}(1, 1.001, 3)$ khi $\lVert E \rVert = 10^{-2}$?
:::

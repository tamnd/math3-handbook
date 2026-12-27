---
title: "Tiêu chuẩn nâng"
source: content/G5-algebraic-topology/04-covering-spaces/03-covr-criterion.md
source_hash: "6739e3e1"
translator: agent
reviewed_by: ""
---

Một đường luôn nâng được, nhưng ánh xạ đồng nhất của $S^1$ không có phép nâng lên $\mathbb{R}$, vì phép nâng của $\omega_1$ không phải là một vòng. Mục này đưa ra một phép thử theo các nhóm cơ bản.

## Tiêu chuẩn

Nhắc lại từ G1 rằng một không gian là liên thông đường địa phương khi mỗi lân cận của mỗi điểm chứa một lân cận mở liên thông đường của điểm đó (@def:tcon-locally-path-connected). Một không gian phủ của một không gian liên thông đường địa phương thì liên thông đường địa phương, vì mỗi lá đồng phôi với một tập con mở của không gian đáy.

::: theorem thm:covr-lifting-criterion (Tiêu chuẩn nâng)
Cho $p \colon (\tilde{X}, \tilde{x}_0) \to (X, x_0)$ là một ánh xạ phủ, và cho $f \colon (Y, y_0) \to (X, x_0)$ là một ánh xạ với $Y$ liên thông đường và liên thông đường địa phương. Một phép nâng $\tilde{f} \colon (Y, y_0) \to (\tilde{X}, \tilde{x}_0)$ của $f$ tồn tại khi và chỉ khi
$$ f_* \pi_1(Y, y_0) \subseteq p_* \pi_1(\tilde{X}, \tilde{x}_0) . $$ {#eq:covr-criterion}
Nếu nó tồn tại, thì nó là duy nhất.
:::

::: proof
Nếu $\tilde{f}$ tồn tại, thì $f_* = p_* \tilde{f}_*$, theo quy tắc hàm tử @eq:fgrp-functor, và do đó ảnh của $f_*$ nằm trong ảnh của $p_*$. Tính duy nhất suy ra từ @prop:covr-unique-lift, vì $Y$ liên thông.

Bây giờ giả sử @eq:covr-criterion, và viết $H = p_* \pi_1(\tilde{X}, \tilde{x}_0)$. *Định nghĩa của $\tilde{f}$.* Cho $y \in Y$. Lấy một đường $\gamma$ trong $Y$ từ $y_0$ tới $y$, và cho $\tilde{f}(y)$ là điểm cuối của phép nâng của $f \circ \gamma$ từ $\tilde{x}_0$. Ta chứng tỏ rằng $\tilde{f}(y)$ không phụ thuộc vào $\gamma$. Cho $\gamma'$ là một đường thứ hai từ $y_0$ tới $y$. Vòng $\gamma \cdot \bar{\gamma}'$ tại $y_0$ có một lớp trong $\pi_1(Y, y_0)$, nên lớp của $(f \circ \gamma) \cdot (f \circ \bar{\gamma}')$ nằm trong $H$. Theo @prop:covr-injective, phép nâng của vòng này từ $\tilde{x}_0$ là một vòng. Phép nâng này là phép nâng của $f \circ \gamma$ từ $\tilde{x}_0$, kết thúc tại một điểm $e$, nối tiếp bởi một phép nâng $\lambda$ của $f \circ \bar{\gamma}'$ từ $e$, kết thúc tại $\tilde{x}_0$. Đường ngược $\bar{\lambda}$ nâng $f \circ \gamma'$ và bắt đầu tại $\tilde{x}_0$, nên nó là phép nâng của $f \circ \gamma'$ từ $\tilde{x}_0$, và nó kết thúc tại $e$. Vậy cả hai đường đều cho điểm $e$. Nếu $y = y_0$, đường hằng cho $\tilde{f}(y_0) = \tilde{x}_0$, và trong mọi trường hợp $p(\tilde{f}(y)) = f(y)$.

*Tính liên tục.* Cho $y \in Y$, cho $U$ là một lân cận được phủ đều của $f(y)$, và cho $V$ là lá trên $U$ chứa $\tilde{f}(y)$. Vì $f$ liên tục và $Y$ liên thông đường địa phương, có một lân cận mở liên thông đường $N$ của $y$ với $f(N) \subseteq U$. Cho $y' \in N$, lấy một đường $\gamma$ từ $y_0$ tới $y$ và một đường $\eta$ trong $N$ từ $y$ tới $y'$, và dùng đường $\gamma \cdot \eta$ để tính $\tilde{f}(y')$. Phép nâng của $f \circ (\gamma \cdot \eta)$ là phép nâng của $f \circ \gamma$, kết thúc tại $\tilde{f}(y)$, nối tiếp bởi phép nâng của $f \circ \eta$ từ $\tilde{f}(y)$. Đường $f \circ \eta$ nằm trong $U$, nên phép nâng của nó từ $\tilde{f}(y)$ là $(p|_V)^{-1} \circ f \circ \eta$. Vậy $\tilde{f}(y') = (p|_V)^{-1}(f(y'))$. Như thế $\tilde{f} = (p|_V)^{-1} \circ f$ trên $N$, và $\tilde{f}$ liên tục tại $y$.
:::

::: lean thm:covr-lifting-criterion
:::

Định lý này là **tiêu chuẩn nâng**. Tính liên thông đường địa phương chỉ được dùng cho tính liên tục, và @exr:covr-warsaw đưa ra một không gian liên thông đường $Y$ với $\pi_1(Y)$ tầm thường và một ánh xạ $Y \to S^1$ không có phép nâng lên $\mathbb{R}$.

::: corollary cor:covr-simply-connected-lift (Các ánh xạ đi ra từ một không gian đơn liên)
Cho $p \colon (\tilde{X}, \tilde{x}_0) \to (X, x_0)$ là một ánh xạ phủ, và cho $Y$ đơn liên và liên thông đường địa phương. Mỗi ánh xạ $f \colon (Y, y_0) \to (X, x_0)$ có đúng một phép nâng $\tilde{f}$ với $\tilde{f}(y_0) = \tilde{x}_0$.
:::

::: proof
Nhóm $\pi_1(Y, y_0)$ tầm thường, nên @eq:covr-criterion đúng.
:::

::: lean cor:covr-simply-connected-lift
:::

Chẳng hạn, cho $n \ge 2$. Khi đó $S^n$ đơn liên (@prop:fgrp-sphere), nên mỗi ánh xạ $f \colon S^n \to S^1$ nâng được thành một ánh xạ $\tilde{f} \colon S^n \to \mathbb{R}$. Đường thẳng co rút được, nên $\tilde{f}$ và $f = p \circ \tilde{f}$ đồng luân không.

## Ba ứng dụng

::: example ex:covr-roots (Căn của các ánh xạ đường tròn)
Cho $f \colon S^1 \to S^1$ là một ánh xạ với $f(1) = 1$ và bậc $d$, và cho $n \ge 1$. Ta hỏi khi nào $f$ có một căn bậc $n$: một ánh xạ $g \colon S^1 \to S^1$ với $g(1) = 1$ và $g(z)^n = f(z)$ với mọi $z$. Một $g$ như vậy là một phép nâng của $f$ qua phủ $p_n(z) = z^n$. Theo @ex:covr-sheets-examples, $(p_n)_* \pi_1(S^1)$ là $n \mathbb{Z}$, và $f_* \pi_1(S^1)$ là $d \mathbb{Z}$. Theo @thm:covr-lifting-criterion, $g$ tồn tại đúng khi $d \mathbb{Z} \subseteq n \mathbb{Z}$, tức là khi $n$ chia hết $d$. Khi đó $g$ là duy nhất và có bậc $d / n$.
:::

::: example ex:covr-logarithm (Một hàm lôgarit liên tục)
Ánh xạ $\exp \colon \mathbb{C} \to \mathbb{C} \setminus \{ 0 \}$ là một ánh xạ phủ. Qua $\mathbb{C} \setminus \{ 0 \} \cong (0, \infty) \times S^1$, nó là tích của phép đồng phôi $x \mapsto e^x$ và phủ $y \mapsto e^{i y}$. Cho $\Omega \subseteq \mathbb{C} \setminus \{ 0 \}$ là một tập mở đơn liên và cho $z_0 \in \Omega$. Theo @cor:covr-simply-connected-lift, phép nhúng của $\Omega$ có một phép nâng $L \colon \Omega \to \mathbb{C}$ với $L(z_0)$ là một lôgarit bất kỳ đã chọn của $z_0$. Khi đó $e^{L(z)} = z$ trên $\Omega$, nên $L$ là một hàm lôgarit liên tục trên $\Omega$.
:::

Ứng dụng thứ ba dùng sự kiện $\pi_1(\mathbb{R}P^2)$ có cấp $2$, theo @prop:svk-surfaces.

::: proposition prop:covr-rp2-circle (Các ánh xạ từ mặt phẳng xạ ảnh vào đường tròn) {lean="none: chứng minh cần nhóm cơ bản của mặt phẳng xạ ảnh, mà thư viện này chưa phát biểu"}
Mỗi ánh xạ $f \colon \mathbb{R}P^2 \to S^1$ đều đồng luân không.
:::

::: proof
Không gian $\mathbb{R}P^2$ liên thông đường, vì là ảnh của $S^2$, và liên thông đường địa phương, vì $S^2 \to \mathbb{R}P^2$ là một phép đồng phôi địa phương (@ex:covr-sphere-projective). Chọn một điểm gốc $y_0$, và quay đường tròn sao cho $f(y_0) = (1, 0)$. Ảnh $f_* \pi_1(\mathbb{R}P^2, y_0)$ là một nhóm con của $\mathbb{Z}$ có nhiều nhất $2$ phần tử. Nhóm con duy nhất như vậy là $0$, vì $\mathbb{Z}$ không có phần tử cấp $2$. Vậy @eq:covr-criterion đúng với phủ $p \colon \mathbb{R} \to S^1$, và $f$ có một phép nâng $\tilde{f} \colon \mathbb{R}P^2 \to \mathbb{R}$. Đồng luân $(y, t) \mapsto p((1 - t) \tilde{f}(y))$ đi từ $f$ tới một ánh xạ hằng.
:::

Vòng của @fig:covr-sphere-rp2 không đồng luân không. Phép nâng của nó từ cực bắc kết thúc tại cực nam, nên theo @prop:covr-injective lớp của nó không nằm trong ảnh tầm thường của $p_*$.

## Các không gian phủ đẳng cấu

Hai không gian phủ $p_1 \colon \tilde{X}_1 \to X$ và $p_2 \colon \tilde{X}_2 \to X$ là đẳng cấu khi có một phép đồng phôi $\varphi \colon \tilde{X}_1 \to \tilde{X}_2$ với $p_2 \circ \varphi = p_1$. Ánh xạ $z \mapsto z^2$ và ánh xạ $S^1 \to \mathbb{R}P^1$ của @ex:covr-sphere-projective là đẳng cấu, qua một phép đồng phôi $\mathbb{R}P^1 \cong S^1$.

::: proposition prop:covr-isomorphic (Khi nào hai không gian phủ đẳng cấu) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $X$ liên thông đường và liên thông đường địa phương, và cho $p_1 \colon (\tilde{X}_1, \tilde{x}_1) \to (X, x_0)$ và $p_2 \colon (\tilde{X}_2, \tilde{x}_2) \to (X, x_0)$ là các ánh xạ phủ với $\tilde{X}_1$ và $\tilde{X}_2$ liên thông đường. Có một đẳng cấu $\varphi$ với $\varphi(\tilde{x}_1) = \tilde{x}_2$ khi và chỉ khi
$$ p_{1*} \pi_1(\tilde{X}_1, \tilde{x}_1) = p_{2*} \pi_1(\tilde{X}_2, \tilde{x}_2) . $$ {#eq:covr-same-subgroup}
Không kể các điểm gốc, $\tilde{X}_1$ và $\tilde{X}_2$ đẳng cấu khi và chỉ khi hai nhóm con liên hợp với nhau trong $\pi_1(X, x_0)$.
:::

::: proof
Các không gian $\tilde{X}_1$ và $\tilde{X}_2$ liên thông đường địa phương, vì là các không gian phủ của $X$. Nếu $\varphi$ tồn tại, thì $p_{1*} = p_{2*} \varphi_*$ và $p_{2*} = p_{1*} (\varphi^{-1})_*$, nên hai ảnh bằng nhau. Ngược lại, giả sử @eq:covr-same-subgroup. Theo @thm:covr-lifting-criterion, $p_1$ có một phép nâng $\varphi \colon \tilde{X}_1 \to \tilde{X}_2$ qua $p_2$ với $\varphi(\tilde{x}_1) = \tilde{x}_2$, và $p_2$ có một phép nâng $\psi \colon \tilde{X}_2 \to \tilde{X}_1$ qua $p_1$ với $\psi(\tilde{x}_2) = \tilde{x}_1$. Ánh xạ $\psi \circ \varphi$ là một phép nâng của $p_1$ qua $p_1$ giữ cố định $\tilde{x}_1$, và ánh xạ đồng nhất của $\tilde{X}_1$ là một phép nâng khác như vậy. Theo @prop:covr-unique-lift, $\psi \circ \varphi$ là ánh xạ đồng nhất. Tương tự, $\varphi \circ \psi$ là ánh xạ đồng nhất, nên $\varphi$ là một phép đồng phôi.

Với khẳng định thứ hai, một đẳng cấu $\varphi$ gửi $\tilde{x}_1$ tới một điểm nào đó của thớ $p_2^{-1}(x_0)$. Theo @lem:covr-conjugate, các nhóm con tại các điểm của thớ này tạo thành lớp liên hợp của $p_{2*} \pi_1(\tilde{X}_2, \tilde{x}_2)$. Vậy $\tilde{X}_1 \cong \tilde{X}_2$ đúng khi nhóm con của $\tilde{X}_1$ là một trong các nhóm con này.
:::

Vậy một không gian phủ liên thông đường được xác định, sai khác một đẳng cấu, bởi một nhóm con của $\pi_1(X, x_0)$ sai khác một phép liên hợp. Mục 4.5 chỉ ra rằng mọi nhóm con đều xuất hiện, với thêm một điều kiện nhẹ trên $X$.

::: check chk:covr-criterion
1. Những ánh xạ $f \colon S^1 \to S^1$ nào với $f(1) = 1$ nâng được qua $z \mapsto z^4$ thành một ánh xạ gửi $1$ tới $i$?
2. Cho $f \colon S^1 \to S^1 \times S^1$ là $f(z) = (z^2, z^3)$. $f$ có nâng được lên $\mathbb{R}^2$ không? Ánh xạ $S^2 \to S^1 \times S^1$ có giá trị hằng có nâng được không?
3. Hãy giải thích vì sao ánh xạ $z \mapsto z^2$ của đường tròn và phủ $2$ lá tầm thường $S^1 \times \{ 0, 1 \} \to S^1$ không đẳng cấu.
:::

---
title: "Các nhóm đồng luân"
source: content/G10-homotopy-theory/01-higher-homotopy-groups/02-hhgp-groups.md
source_hash: "9ea0d602"
translator: agent
reviewed_by: ""
---

Lấy một ánh xạ $f$ từ hình vuông $I^2$ vào một không gian $X$ gửi toàn bộ biên thành một điểm $x_0$. Dán biên của hình vuông lại thành một điểm, ta được một mặt cầu. Vậy $f$ là một ánh xạ từ $S^2$ gửi một điểm thành $x_0$. Hai ánh xạ như vậy từ hình vuông nằm cạnh nhau trong một hình chữ nhật rộng hơn, và ép hình chữ nhật trở lại thành hình vuông thì cho một ánh xạ mới. Đó là tổng của hai ánh xạ, và đó là điểm khởi đầu của nhóm $\pi_2(X, x_0)$.

## Các ánh xạ từ hình lập phương

Cho $n \ge 1$. Hình lập phương $I^n$ gồm các điểm $s = (s_1, \ldots, s_n)$ với $0 \le s_i \le 1$, và biên $\partial I^n$ của nó là tập các điểm có một $s_i \in \{ 0, 1 \}$ nào đó. Ta viết $s = (s_1, s')$ với $s' = (s_2, \ldots, s_n)$. Một ánh xạ $f \colon (I^n, \partial I^n) \to (X, x_0)$ là một ánh xạ $f \colon I^n \to X$ với $f(\partial I^n) = x_0$. Một đồng luân giữa các ánh xạ như vậy là một đồng luân $F \colon I^n \times I \to X$ với $F(s, t) = x_0$ với mọi $s \in \partial I^n$ và mọi $t$. Ánh xạ hằng nhận giá trị $x_0$ là $c$.

::: definition def:hhgp-homotopy-group (Các nhóm đồng luân) {lean="none: Mathlib định nghĩa HomotopyGroup, nhưng math3-lean chưa gắn với nhãn này"}
Cho $X$ là một không gian với một điểm $x_0$, và cho $n \ge 1$. **Nhóm đồng luân** thứ $n$, ký hiệu $\pi_n(X, x_0)$, là tập các lớp đồng luân $[f]$ của các ánh xạ $f \colon (I^n, \partial I^n) \to (X, x_0)$, với tổng $[f] + [g] = [f + g]$ cho bởi
$$ (f + g)(s_1, s') = \begin{cases} f(2 s_1, s') & \text{nếu } s_1 \le \frac{1}{2} , \\ g(2 s_1 - 1, s') & \text{nếu } s_1 \ge \frac{1}{2} . \end{cases} $$ {#eq:hhgp-sum}
Tập $\pi_0(X, x_0)$ là tập các thành phần liên thông đường của $X$, với thành phần chứa $x_0$ làm điểm gốc.
:::

Hai dòng của @eq:hhgp-sum trùng nhau tại $s_1 = \frac{1}{2}$, nơi cả hai đều cho $x_0$. Vậy $f + g$ liên tục theo bổ đề dán (@thm:tmap-pasting), và nó gửi $\partial I^n$ thành $x_0$. Nếu $F$ là một đồng luân từ $f$ đến $f'$ và $G$ là một đồng luân từ $g$ đến $g'$, hãy áp dụng cùng công thức cho $F_t$ và $G_t$ với mỗi $t$. Điều này cho một đồng luân từ $f + g$ đến $f' + g'$. Vậy tổng của các lớp được định nghĩa tốt. @fig:hhgp-sum vẽ tổng này với $n = 2$.

::: figure fig:hhgp-sum {fig=g10-hhgp-sum width=0.8}
Tổng $f + g$ với $n = 2$. Nửa trái của hình vuông mang $f$, bị ép còn một nửa bề rộng, và nửa phải mang $g$. Biên của hình vuông và đường giữa $s_1 = \frac{1}{2}$ được gửi thành $x_0$.
:::

Với $n = 1$, hình lập phương là đoạn thẳng, một ánh xạ $(I, \partial I) \to (X, x_0)$ là một vòng tại $x_0$, và @eq:hhgp-sum là tích các vòng của G5. Vậy $\pi_1(X, x_0)$ là nhóm cơ bản, và @thm:fgrp-group nói rằng nó là một nhóm.

## Hình lập phương và mặt cầu

Thương $I^n / \partial I^n$ là một mặt cầu. Ta cố định một phép đồng phôi một lần cho tất cả, vì bậc của một ánh xạ cần đến nó.

Cho $S^n \subseteq \mathbb{R}^{n+1}$ có các tọa độ $(y_0, \ldots, y_n)$, và cho $s_0 = (1, 0, \ldots, 0)$ là điểm gốc của nó. Với $s \in I^n$, đặt $u = 2 s - (1, \ldots, 1)$, sao cho $u \in [-1, 1]^n$. Gọi $|u|$ là chuẩn Euclid và $\| u \|_\infty = \max_i |u_i|$. Đặt $v = (\| u \|_\infty / |u|) \, u$ với $u \ne 0$ và $v = 0$ với $u = 0$. Khi đó đặt
$$ \varphi_n(s) = \Bigl( - \cos \pi |v| , \; - \sin(\pi |v|) \, \frac{v}{|v|} \Bigr) \in S^n , $$ {#eq:hhgp-phi}
với $\varphi_n(s) = (-1, 0, \ldots, 0)$ khi $v = 0$. Với $n = 1$, ánh xạ này là $\varphi_1(s) = (\cos 2 \pi s, \sin 2 \pi s)$.

::: lemma lem:hhgp-cube-sphere (Hình lập phương và mặt cầu) {lean="none: phát biểu dùng một phép đồng phôi cố định của văn bản này, mà math3-lean chưa phát biểu"}
Cho $n \ge 1$.

1. Ánh xạ $\varphi_n$ gửi $\partial I^n$ thành $s_0$, và nó cảm sinh một phép đồng phôi $\bar{\varphi}_n \colon I^n / \partial I^n \to S^n$.
2. Quy tắc $f \mapsto f \circ \varphi_n$ cho một song ánh từ tập các lớp đồng luân bảo toàn điểm gốc của các ánh xạ $(S^n, s_0) \to (X, x_0)$ lên $\pi_n(X, x_0)$.
:::

::: proof
1. Ánh xạ $u \mapsto v$ liên tục với $u \ne 0$, và $|v| = \| u \|_\infty$ dần tới $0$ khi $u \to 0$, nên nó liên tục tại $0$. Nó là một song ánh từ $[-1, 1]^n$ lên đĩa $D^n$, với ánh xạ ngược $v \mapsto (|v| / \| v \|_\infty) \, v$, và $|v| = 1$ khi và chỉ khi $s \in \partial I^n$. Ánh xạ $\psi(v) = (- \cos \pi |v|, - \sin(\pi |v|) \, v / |v|)$ liên tục trên $D^n$, kể cả tại $0$, vì $\sin(\pi |v|) \to 0$. Nó gửi mặt cầu đơn vị $S^{n-1}$ thành $s_0$. Nó đơn ánh trên đĩa mở, vì $|v| \in [0, 1)$ được xác định bởi tọa độ thứ nhất và $v / |v|$ bởi các tọa độ còn lại. Nó là toàn ánh: với $x \in S^n$ mà $x \ne s_0$, chọn $r \in [0, 1)$ với $- \cos \pi r = y_0$, và lấy hướng từ các tọa độ còn lại. Vậy $\varphi_n$ cảm sinh một song ánh liên tục $\bar{\varphi}_n \colon I^n / \partial I^n \to S^n$ theo @thm:spq-quotient-universal. Thương này compact vì là ảnh của $I^n$, và $S^n$ là Hausdorff, nên $\bar{\varphi}_n$ là một phép đồng phôi theo @thm:tcpt-homeomorphism.
2. Cho $q \colon I^n \to I^n / \partial I^n$ là ánh xạ thương. Theo @thm:spq-quotient-universal, một ánh xạ $f \colon (I^n, \partial I^n) \to (X, x_0)$ cũng chính là một ánh xạ bảo toàn điểm gốc $I^n / \partial I^n \to X$, và theo phần 1, cũng chính là một ánh xạ bảo toàn điểm gốc từ $S^n$. Một đồng luân $F \colon I^n \times I \to X$ là hằng trên $\partial I^n \times I$ thì phân tích qua $(I^n / \partial I^n) \times I$, theo @cor:htpy-quotient-homotopy. Ngược lại, một đồng luân bảo toàn điểm gốc giữa các ánh xạ từ $S^n$, hợp với $\varphi_n \times \mathrm{id}$, là một đồng luân giữa các ánh xạ từ hình lập phương. Vậy các lớp trùng nhau.
:::

Vậy $\pi_n(X, x_0)$ cũng là tập $[S^n, X]_*$ các lớp đồng luân bảo toàn điểm gốc của các ánh xạ bảo toàn điểm gốc $S^n \to X$. Ta viết $\iota_n \in \pi_n(S^n, s_0)$ cho lớp của $\varphi_n$, cũng là lớp của ánh xạ đồng nhất của $S^n$.

## Các luật nhóm

Một đường theo tọa độ thứ nhất có thể được tham số hóa lại, như với các vòng trong G5. Cho $\rho \colon I \to I$ là một ánh xạ với $\rho(0) = 0$ và $\rho(1) = 1$. Khi đó
$$ F_t(s_1, s') = f\bigl( (1 - t) \rho(s_1) + t s_1 , \, s' \bigr) $$ {#eq:hhgp-reparam}
là một đồng luân từ $f \circ (\rho \times \mathrm{id})$ đến $f$. Nó gửi $\partial I^n$ thành $x_0$ tại mọi thời điểm: nếu một $s_j$ nào đó với $j \ge 2$ bằng $0$ hoặc $1$, thì điểm vẫn nằm trong $\partial I^n$, và nếu $s_1 \in \{ 0, 1 \}$, thì $(1 - t) \rho(s_1) + t s_1 = s_1$.

Với $2 \le i \le n$, gọi $f +_i g$ là tổng @eq:hhgp-sum với tọa độ $s_i$ thay cho $s_1$, sao cho $+ = +_1$. Năm khung của @fig:hhgp-commute minh họa chứng minh tiếp theo với $n = 2$.

::: proposition prop:hhgp-abelian (Các luật nhóm) {lean="none: Mathlib chứng minh cả hai phần với tên HomotopyGroup.group và HomotopyGroup.commGroup, nhưng math3-lean chưa gắn với nhãn này"}
Cho $n \ge 1$.

1. $\pi_n(X, x_0)$ là một nhóm. Phần tử đơn vị của nó là $[c]$, và nghịch đảo của $[f]$ là lớp của $\bar{f}(s_1, s') = f(1 - s_1, s')$.
2. Cho $n \ge 2$. Với mỗi $i$, tổng $+_i$ cho cùng một luật nhóm trên $\pi_n(X, x_0)$, và nhóm này là nhóm abel.
:::

::: proof
1. *Tính kết hợp.* Cho $\rho$ là ánh xạ tuyến tính trên $[0, \frac14]$, $[\frac14, \frac12]$ và $[\frac12, 1]$, với $\rho(\frac14) = \frac12$ và $\rho(\frac12) = \frac34$. Trên ba mảnh này, $(f + g) + h$ là $f(4 s_1, s')$, $g(4 s_1 - 1, s')$ và $h(2 s_1 - 1, s')$. Với $r = \rho(s_1)$, ánh xạ $f + (g + h)$ cho $f(2 r, s')$, $g(4 r - 2, s')$ và $h(4 r - 3, s')$, và đó là cùng ba ánh xạ trên. Vậy $(f + g) + h = (f + (g + h)) \circ (\rho \times \mathrm{id})$, và ánh xạ này đồng luân với $f + (g + h)$ theo @eq:hhgp-reparam.

    *Phần tử đơn vị.* $f + c = f \circ (\rho \times \mathrm{id})$ với $\rho(s_1) = \min(2 s_1, 1)$, vì $f(1, s') = x_0$. Cũng có $c + f = f \circ (\rho \times \mathrm{id})$ với $\rho(s_1) = \max(0, 2 s_1 - 1)$. Cả hai đều đồng luân với $f$.

    *Nghịch đảo.* Ánh xạ $f + \bar{f}$ là $f(2 s_1, s')$ với $s_1 \le \frac12$ và $f(2 - 2 s_1, s')$ với $s_1 \ge \frac12$. Cho $H_t$ là $f(2 s_1 (1 - t), s')$ với $s_1 \le \frac12$ và $f((2 - 2 s_1)(1 - t), s')$ với $s_1 \ge \frac12$. Hai dòng trùng nhau tại $s_1 = \frac12$. Tại $s_1 = 0$ và $s_1 = 1$, giá trị là $f(0, s') = x_0$, và với $s' \in \partial I^{n-1}$, giá trị là $x_0$. Vậy $H$ là một đồng luân giữa các ánh xạ từ hình lập phương, từ $f + \bar{f}$ đến $H_1 = c$. Vì $\bar{\bar{f}} = f$, cùng đồng luân đó cho $\bar{f}$ cho ta $\bar{f} + f \simeq c$.

2. Các chứng minh của phần 1 vẫn đúng cho $+_i$ với tọa độ $s_i$, nên mỗi $+_i$ là một luật nhóm với phần tử đơn vị $[c]$. Với bốn ánh xạ $a, b, d, e$, ta có luật đổi chỗ
$$ (a +_2 b) +_1 (d +_2 e) = (a +_1 d) +_2 (b +_1 e) . $$ {#eq:hhgp-interchange}
Cả hai vế đều là $a(2 s_1, 2 s_2, \ldots)$ tại nơi $s_1, s_2 \le \frac12$, $b(2 s_1, 2 s_2 - 1, \ldots)$ tại nơi $s_1 \le \frac12 \le s_2$, $d(2 s_1 - 1, 2 s_2, \ldots)$ tại nơi $s_2 \le \frac12 \le s_1$, và $e(2 s_1 - 1, 2 s_2 - 1, \ldots)$ tại nơi $s_1, s_2 \ge \frac12$. Bây giờ
$$ f +_1 g \simeq (f +_2 c) +_1 (c +_2 g) = (f +_1 c) +_2 (c +_1 g) \simeq f +_2 g , $$
nên $+_1$ và $+_2$ cho cùng một tổng trên các lớp. Cũng có
$$ \begin{aligned} f +_1 g & \simeq (f +_2 c) +_1 (c +_2 g) = (f +_1 c) +_2 (c +_1 g) \\ & \simeq (c +_1 f) +_2 (g +_1 c) = (c +_2 g) +_1 (f +_2 c) \simeq g +_1 f , \end{aligned} $$
theo @eq:hhgp-interchange dùng hai lần và các luật đơn vị của phần 1. Vậy nhóm là nhóm abel. Với $i \ge 3$, cùng hai chuỗi đó với các tọa độ $s_1$ và $s_i$ chỉ ra rằng $+_i$ và $+_1$ trùng nhau.
:::

::: figure fig:hhgp-commute {fig=g10-hhgp-commute width=0.95}
Tại sao $f + g \simeq g + f$ với $n = 2$. (a) Tổng $f + g$. (b) Thu nhỏ $f$ và $g$ vào hai hình vuông nhỏ hơn, với $x_0$ trên phần còn lại. (c) Trượt $f$ xuống dưới và $g$ lên trên. (d) Di chuyển chúng vượt qua nhau. (e) Đưa chúng trở lại giữa và phóng to chúng thành $g + f$. Mỗi bước là một đồng luân giữa các ánh xạ từ hình vuông, giữ biên tại $x_0$.
:::

Với $n = 1$ thì không có tọa độ thứ hai, và $\pi_1$ không nhất thiết là nhóm abel: hình số tám có nhóm tự do trên hai chữ cái. Với $n \ge 2$, ta viết luật nhóm của $\pi_n$ dưới dạng tổng.

## Các đồng cấu cảm sinh

Một ánh xạ bảo toàn điểm gốc $\varphi \colon (X, x_0) \to (Y, y_0)$ gửi một ánh xạ $f$ từ hình lập phương thành $\varphi \circ f$.

::: proposition prop:hhgp-induced (Các đồng cấu cảm sinh) {lean="none: math3-lean chưa gắn với nhãn này"}
Cho $n \ge 1$ và cho $\varphi, \psi \colon (X, x_0) \to (Y, y_0)$ là các ánh xạ bảo toàn điểm gốc.

1. Quy tắc $\varphi_*[f] = [\varphi \circ f]$ cho một đồng cấu $\varphi_* \colon \pi_n(X, x_0) \to \pi_n(Y, y_0)$.
2. Nếu $\varphi$ và $\psi$ đồng luân tương đối với $x_0$, thì $\varphi_* = \psi_*$.
3. $\mathrm{id}_* = \mathrm{id}$, và $(\chi \circ \varphi)_* = \chi_* \circ \varphi_*$ với một ánh xạ bảo toàn điểm gốc $\chi \colon (Y, y_0) \to (Z, z_0)$.
:::

::: proof
1. Một đồng luân $F$ từ $f$ đến $f'$ cho đồng luân $\varphi \circ F$ từ $\varphi \circ f$ đến $\varphi \circ f'$, nên $\varphi_*$ được định nghĩa tốt. Theo @eq:hhgp-sum, $\varphi \circ (f + g) = (\varphi \circ f) + (\varphi \circ g)$ như các ánh xạ.
2. Cho $H$ là một đồng luân tương đối với $x_0$ từ $\varphi$ đến $\psi$. Khi đó $(s, t) \mapsto H(f(s), t)$ gửi $\partial I^n \times I$ thành $H(x_0, t) = y_0$, nên nó là một đồng luân từ $\varphi \circ f$ đến $\psi \circ f$.
3. Cả hai đẳng thức đều đúng cho các ánh xạ từ hình lập phương, trước khi lấy lớp.
:::

Với $n = 0$, cùng quy tắc đó cho một ánh xạ giữa các tập có điểm gốc $\pi_0(X, x_0) \to \pi_0(Y, y_0)$, với cùng ba tính chất.

## Các ánh xạ từ mặt cầu vào mặt cầu

Một ánh xạ từ một mặt cầu là đồng luân không theo nghĩa bảo toàn điểm gốc khi và chỉ khi nó là đồng luân không theo nghĩa tự do. Điều này cho phép ta dùng các kết quả về đồng luân tự do.

::: lemma lem:hhgp-based-null (Tính đồng luân không theo nghĩa bảo toàn điểm gốc và theo nghĩa tự do) {lean="none: math3-lean chưa gắn với nhãn này"}
Cho $i \ge 0$ và cho $g \colon (S^i, s_0) \to (X, x_0)$ là một ánh xạ bảo toàn điểm gốc. Nếu $g$ đồng luân với một ánh xạ hằng, thì $g$ đồng luân tương đối với $s_0$ với ánh xạ hằng nhận giá trị $x_0$.
:::

::: proof
Theo @prop:htpy-nullhomotopic-extends, $g$ mở rộng được thành một ánh xạ $G \colon D^{i+1} \to X$. Đặt $H(x, t) = G((1 - t) x + t s_0)$ với $x \in S^i$. Đoạn thẳng từ $x$ đến $s_0$ nằm trong tập lồi $D^{i+1}$, nên $H$ được xác định và liên tục. Ta có $H_0 = g$, $H_1$ là hằng với giá trị $G(s_0) = x_0$, và $H(s_0, t) = x_0$ với mọi $t$.
:::

Với một ánh xạ bảo toàn điểm gốc $f \colon (I^n, \partial I^n) \to (S^n, s_0)$, gọi $\hat{f} \colon S^n \to S^n$ là ánh xạ với $\hat{f} \circ \varphi_n = f$, lấy từ @lem:hhgp-cube-sphere. Bậc của nó (@def:cell-degree) chỉ phụ thuộc vào lớp của $f$, theo phần 2 của @thm:cell-degree-properties. Ta viết $\deg [f] = \deg \hat{f}$. Vậy $\deg \iota_n = 1$.

::: proposition prop:hhgp-spheres (Các nhóm đồng luân của mặt cầu ở bậc thấp) {lean="none: phát biểu dùng bậc của một ánh xạ giữa các mặt cầu, mà Mathlib không có"}
Cho $n \ge 1$.

1. Với $0 \le i < n$, tập $\pi_i(S^n, s_0)$ có một phần tử.
2. Bậc là một đồng cấu $\deg \colon \pi_n(S^n, s_0) \to \mathbb{Z}$, và nó là toàn ánh.
:::

::: proof
1. Với $i = 0$, điều này đúng vì $S^n$ liên thông đường. Cho $1 \le i < n$ và cho $a \in \pi_i(S^n, s_0)$. Theo @lem:hhgp-cube-sphere, $a$ là lớp của một ánh xạ bảo toàn điểm gốc $g \colon S^i \to S^n$. Theo @cor:cell-spheres-homotopy, $g$ đồng luân với một ánh xạ hằng, nên theo @lem:hhgp-based-null nó đồng luân tương đối với $s_0$ với ánh xạ hằng. Vậy $a = 0$.

2. Cho $W = I^n / \partial I^n$, với điểm gốc $*$, mà ta đồng nhất với $S^n$ qua $\bar{\varphi}_n$. Cho $p \colon W \to W \vee W$ gửi lớp của $s$ thành lớp của $(2 s_1, s')$ trong bản sao thứ nhất nếu $s_1 \le \frac12$, và thành lớp của $(2 s_1 - 1, s')$ trong bản sao thứ hai nếu $s_1 \ge \frac12$. Tại $s_1 = \frac12$ cả hai đều cho điểm gốc, nên $p$ liên tục. Theo @eq:hhgp-sum, $\widehat{f + g} = (\hat{f} \vee \hat{g}) \circ p$.

    Cho $i_1, i_2 \colon W \to W \vee W$ là các phép nhúng và $r_1, r_2 \colon W \vee W \to W$ là các ánh xạ co bản sao còn lại về một điểm. Cho $q \colon I^n \to W$ là ánh xạ thương. Khi đó $r_1 \circ p \circ q = q + c$ và $r_2 \circ p \circ q = c + q$ như các ánh xạ $(I^n, \partial I^n) \to (W, *)$. Theo chứng minh phần 1 của @prop:hhgp-abelian, cả hai đều đồng luân với $q$ như các ánh xạ loại đó, và theo @cor:htpy-quotient-homotopy các đồng luân này chuyển xuống $W$. Vậy $r_1 \circ p$ và $r_2 \circ p$ đồng luân với ánh xạ đồng nhất của $W$. Theo @eq:exc-wedge, $i_{1*} + i_{2*} \colon H_n(W) \oplus H_n(W) \to H_n(W \vee W)$ là một đẳng cấu, và $(r_{1*}, r_{2*})$ là nghịch đảo của nó, vì $r_j i_j = \mathrm{id}$ và $r_j i_k$ là hằng với $j \ne k$. Vậy với $x \in H_n(W)$,
$$ p_* x = i_{1*} r_{1*} p_* x + i_{2*} r_{2*} p_* x = i_{1*} x + i_{2*} x . $$
Vì $(\hat{f} \vee \hat{g}) \circ i_1 = \hat{f}$ và $(\hat{f} \vee \hat{g}) \circ i_2 = \hat{g}$, ta được $\widehat{f + g}_* x = \hat{f}_* x + \hat{g}_* x = (\deg \hat{f} + \deg \hat{g}) \, x$. Vậy $\deg$ là một đồng cấu. Nó gửi $\iota_n$ thành $1$, nên nó gửi $k \iota_n$ thành $k$ với mỗi số nguyên $k$, và nó là toàn ánh.
:::

Mục 3.5 chứng minh rằng $\deg$ là một đẳng cấu, nên $\pi_n(S^n) \cong \mathbb{Z}$. Phần 1 là dấu hiệu đầu tiên cho thấy $\pi_i(X)$ thấy số chiều của $X$ theo một cách mà $\pi_1$ không thấy.

::: check chk:hhgp-groups
1. Viết $f + g + h$ cho ba ánh xạ từ đoạn thẳng với cách đặt ngoặc $(f + g) + h$, và tìm ba đoạn mà trên đó nó dùng $f$, $g$ và $h$.
2. Tại sao chứng minh phần 2 của @prop:hhgp-abelian không đúng với $n = 1$?
3. Cho $f \colon (I^2, \partial I^2) \to (X, x_0)$. Chỉ ra rằng $f(1 - s_1, s_2)$ và $f(s_1, 1 - s_2)$ cho cùng một lớp trong $\pi_2(X, x_0)$.
:::

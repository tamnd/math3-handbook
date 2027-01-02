---
title: "Điểm gốc"
source: content/G10-homotopy-theory/01-higher-homotopy-groups/03-hhgp-basepoint.md
source_hash: "ec083879"
translator: agent
reviewed_by: ""
---

Lấy một ánh xạ $f$ từ $S^2$ vào một không gian $X$, với $f$ có điểm gốc tại $x_1$, và một đường $\gamma$ từ $x_0$ đến $x_1$. Thu nhỏ mặt cầu một chút, và lấp chỗ trống bằng một cái cổ mảnh chạy dọc $\gamma$ trở về $x_0$. Kết quả là một ánh xạ có điểm gốc tại $x_0$. Mục này chỉ ra rằng cái cổ cho một đẳng cấu giữa các nhóm đồng luân, và rằng các vòng tại $x_0$ tác động lên $\pi_n(X, x_0)$ theo cách này.

## Kéo một ánh xạ dọc một đường

Cho $n \ge 1$, cho $c = (\frac12, \ldots, \frac12)$ là tâm của $I^n$, và cho $m(s) = 2 \| s - c \|_\infty$. Vậy $m(s) \in [0, 1]$, và $m(s) = 1$ khi và chỉ khi $s \in \partial I^n$. Cho $\gamma$ là một đường từ $x_0$ đến $x_1$, và cho $f \colon (I^n, \partial I^n) \to (X, x_1)$. Đặt
$$ (\gamma f)(s) = \begin{cases} f(c + 2 (s - c)) & \text{nếu } m(s) \le \frac12 , \\ \gamma(2 - 2 m(s)) & \text{nếu } m(s) \ge \frac12 . \end{cases} $$ {#eq:hhgp-drag}
Tại $m(s) = \frac12$, điểm $c + 2(s - c)$ nằm trong $\partial I^n$, nên cả hai dòng đều cho $x_1 = \gamma(1)$. Trên $\partial I^n$, giá trị là $\gamma(0) = x_0$. Vậy $\gamma f$ là một ánh xạ $(I^n, \partial I^n) \to (X, x_0)$, như @fig:hhgp-basepoint minh họa.

::: figure fig:hhgp-basepoint {fig=g10-hhgp-basepoint width=0.7}
Ánh xạ $\gamma f$ với $n = 2$. (a) Hình vuông bên trong mang $f$, thu nhỏ còn một nửa kích thước. Trên mỗi vành vuông nằm giữa hình vuông bên trong và biên, ánh xạ là hằng. (b) Đường $\gamma$. Chấm của mỗi màu là giá trị trên vành có màu đó, và các giá trị chạy từ $x_1$ trên hình vuông bên trong đến $x_0$ trên biên.
:::

Bổ đề tiếp theo nói rằng mỗi đồng luân có biên chạy ngược lại dọc $\gamma$ đều cho cùng kết quả như @eq:hhgp-drag.

::: lemma lem:hhgp-track (Các đồng luân dọc một đường) {lean="none: math3-lean chưa gắn với nhãn này"}
Cho $F \colon I^n \times I \to X$ là một ánh xạ với $F(s, t) = \gamma(1 - t)$ với mọi $s \in \partial I^n$ và mọi $t$. Khi đó $[F_1] = [\gamma F_0]$ trong $\pi_n(X, x_0)$.
:::

::: proof
Đặt $H(s, u) = F(c + 2(s - c), u)$ tại nơi $m(s) \le \frac12$, và $H(s, u) = \gamma((1 - u)(2 - 2 m(s)))$ tại nơi $m(s) \ge \frac12$. Tại $m(s) = \frac12$ cả hai đều cho $\gamma(1 - u)$, và trên $\partial I^n$ giá trị là $x_0$. Vậy $H$ là một đồng luân giữa các ánh xạ từ hình lập phương, từ $H_0 = \gamma F_0$ đến $H_1$, trong đó $H_1$ là $F_1(c + 2(s - c))$ ở bên trong và $x_0$ ở bên ngoài. Bây giờ cho $\mu = \frac{1 + v}{2}$ và đặt $K(s, v) = F_1(c + (s - c)/\mu)$ tại nơi $m(s) \le \mu$, và $K(s, v) = x_0$ tại nơi $m(s) \ge \mu$. Tại $m(s) = \mu$, điểm $c + (s - c)/\mu$ nằm trong $\partial I^n$, nên $K$ liên tục. Nó là một đồng luân giữa các ánh xạ từ hình lập phương, từ $K_0 = H_1$ đến $K_1 = F_1$.
:::

Với mỗi đường $\lambda$ kết thúc tại một điểm $x$ và mỗi $f \colon (I^n, \partial I^n) \to (X, x)$, có một đồng luân như vậy từ $f$ đến $\lambda f$. Với $\mu = 1 - \frac{t}{2}$, đặt
$$ \Phi^{\lambda, f}(s, t) = \begin{cases} f(c + (s - c)/\mu) & \text{nếu } m(s) \le \mu , \\ \lambda(3 - 2 m(s) - t) & \text{nếu } m(s) \ge \mu . \end{cases} $$ {#eq:hhgp-standard-drag}
Cả hai dòng đều cho $x = \lambda(1)$ tại $m(s) = \mu$. Trên $\partial I^n$, giá trị là $\lambda(1 - t)$. Tại $t = 0$ ánh xạ là $f$, và tại $t = 1$ nó là $\lambda f$.

::: definition def:hhgp-change-basepoint (Đổi điểm gốc) {lean="none: math3-lean chưa gắn với nhãn này"}
Với một đường $\gamma$ từ $x_0$ đến $x_1$ và $n \ge 1$, cho $\beta_\gamma \colon \pi_n(X, x_1) \to \pi_n(X, x_0)$ là $\beta_\gamma [f] = [\gamma f]$.
:::

Ánh xạ $\beta_\gamma$ đi từ điểm cuối của $\gamma$ về điểm đầu của nó. Đây là chiều ngược với ánh xạ $\beta_h$ của @thm:fgrp-basepoint, mà với $n = 1$ chính là $\beta_{\bar{h}}$ của ta.

::: proposition prop:hhgp-change-basepoint (Đổi điểm gốc) {lean="none: math3-lean chưa gắn với nhãn này"}
Cho $n \ge 1$, cho $\gamma$ là một đường từ $x_0$ đến $x_1$, và cho $\delta$ là một đường từ $x_1$ đến $x_2$.

1. $\beta_\gamma$ được định nghĩa tốt, và nó chỉ phụ thuộc vào lớp đường của $\gamma$.
2. $\beta_\gamma$ là một đồng cấu.
3. $\beta_{\gamma \cdot \delta} = \beta_\gamma \circ \beta_\delta$, và $\beta_c = \mathrm{id}$ với đường hằng $c$.
4. $\beta_\gamma$ là một đẳng cấu, với nghịch đảo $\beta_{\bar{\gamma}}$.
5. Với $n = 1$, $\beta_\gamma [f] = [\gamma \cdot f \cdot \bar{\gamma}]$.

Vậy $\gamma \cdot a = \beta_\gamma a$ là một tác động của $\pi_1(X, x_0)$ lên $\pi_n(X, x_0)$, và với $n = 1$ đó là tác động bằng phép liên hợp.
:::

::: proof
1. Một đồng luân $G$ từ $f$ đến $f'$ cho đồng luân $\gamma G_t$ từ $\gamma f$ đến $\gamma f'$. Một đồng luân $\Gamma$ tương đối với hai đầu mút từ $\gamma$ đến $\gamma'$ cho đồng luân $\Gamma_u f$ từ $\gamma f$ đến $\gamma' f$, và biên của nó luôn ở tại $\Gamma_u(0) = x_0$.
2. Cho $F$ là $\Phi^{\gamma, f} + \Phi^{\gamma, g}$, tổng @eq:hhgp-sum theo biến $s$ với mỗi $t$. Hai phần trùng nhau trên đường thẳng $s_1 = \frac12$, nơi cả hai đều cho $\gamma(1 - t)$, và $F(s, t) = \gamma(1 - t)$ trên $\partial I^n$. Ngoài ra $F_0 = f + g$ và $F_1 = \gamma f + \gamma g$. Theo @lem:hhgp-track, $[\gamma f + \gamma g] = [\gamma (f + g)]$.
3. Cho $f$ có điểm gốc tại $x_2$. Đặt $F(s, t) = \Phi^{\delta, f}(s, 2t)$ với $t \le \frac12$ và $F(s, t) = \Phi^{\gamma, \delta f}(s, 2t - 1)$ với $t \ge \frac12$. Cả hai đều cho $\delta f$ tại $t = \frac12$. Trên $\partial I^n$, giá trị là $\delta(1 - 2t)$ với $t \le \frac12$ và $\gamma(2 - 2t)$ với $t \ge \frac12$, và đó là $(\gamma \cdot \delta)(1 - t)$. Theo @lem:hhgp-track, $[\gamma(\delta f)] = [(\gamma \cdot \delta) f]$. Với $\beta_c$, áp dụng @lem:hhgp-track cho $F(s, t) = f(s)$.
4. Theo @prop:fgrp-path-laws, $\gamma \cdot \bar{\gamma} \simeq_p c$ và $\bar{\gamma} \cdot \gamma \simeq_p c$. Theo phần 1 và phần 3, $\beta_\gamma \beta_{\bar{\gamma}} = \mathrm{id}$ và $\beta_{\bar{\gamma}} \beta_\gamma = \mathrm{id}$.
5. Với $n = 1$, @eq:hhgp-drag là $\gamma(4s)$ trên $[0, \frac14]$, $f(2s - \frac12)$ trên $[\frac14, \frac34]$ và $\bar{\gamma}(4s - 3)$ trên $[\frac34, 1]$. Vòng $\gamma \cdot (f \cdot \bar{\gamma})$ chạy qua cùng ba đường đó trên $[0, \frac12]$, $[\frac12, \frac34]$ và $[\frac34, 1]$. Vậy $\gamma f$ là vòng này hợp với một ánh xạ tăng $\rho$ của $I$ giữ cố định $0$ và $1$, và hai vòng đồng luân với nhau theo @eq:hhgp-reparam.

Theo phần 3 và phần 4, một lớp vòng tác động bằng một tự đẳng cấu, và $(\gamma \cdot \delta) \cdot a = \gamma \cdot (\delta \cdot a)$. Với $n = 1$, phần 5 cho $\gamma \cdot [f] = [\gamma] [f] [\gamma]^{-1}$.
:::

Vậy với một không gian liên thông đường, nhóm $\pi_n(X, x_0)$ không phụ thuộc vào $x_0$, sai khác đẳng cấu, và ta thường viết $\pi_n(X)$. Đẳng cấu này phụ thuộc vào đường, trừ khi $\pi_1$ tác động như ánh xạ đồng nhất.

## Tính bất biến đồng luân

Một đồng luân giữa các ánh xạ làm dời điểm gốc, và phép đổi điểm gốc bù lại điều đó.

::: proposition prop:hhgp-homotopy-invariance (Tính bất biến đồng luân) {lean="none: math3-lean chưa gắn với nhãn này"}
Cho $n \ge 1$.

1. Cho $H \colon X \times I \to Y$ là một đồng luân từ $\varphi$ đến $\psi$, và cho $\gamma(t) = H(x_0, t)$. Khi đó $\varphi_* = \beta_\gamma \circ \psi_*$ như các ánh xạ $\pi_n(X, x_0) \to \pi_n(Y, \varphi(x_0))$.
2. Một tương đương đồng luân $\varphi \colon X \to Y$ cảm sinh một đẳng cấu $\varphi_* \colon \pi_n(X, x_0) \to \pi_n(Y, \varphi(x_0))$ với mỗi $x_0 \in X$, và một song ánh $\pi_0(X) \to \pi_0(Y)$.
:::

::: proof
1. Với $f \colon (I^n, \partial I^n) \to (X, x_0)$, đặt $F(s, t) = H(f(s), 1 - t)$. Trên $\partial I^n$ nó bằng $H(x_0, 1 - t) = \gamma(1 - t)$, và $F_0 = \psi \circ f$, $F_1 = \varphi \circ f$. Theo @lem:hhgp-track, $[\varphi \circ f] = \beta_\gamma [\psi \circ f]$.
2. Cho $\psi$ là một nghịch đảo đồng luân. Theo phần 1 áp dụng cho một đồng luân từ $\psi \varphi$ đến $\mathrm{id}_X$, ánh xạ $\psi_* \varphi_* = (\psi \varphi)_*$ từ $\pi_n(X, x_0)$ đến $\pi_n(X, \psi \varphi(x_0))$ là $\beta_\gamma$ với một đường $\gamma$ nào đó, nên nó là một đẳng cấu. Vậy $\psi_*$ đi từ $\pi_n(Y, \varphi(x_0))$ là toàn ánh. Tương tự, $\varphi_* \psi_*$ đi từ $\pi_n(Y, \varphi(x_0))$ là một đẳng cấu, nên $\psi_*$ này là đơn ánh. Vậy $\psi_*$ là một đẳng cấu, và do đó $\varphi_* = \psi_*^{-1} (\psi \varphi)_*$ cũng vậy. Với $\pi_0$, một đồng luân từ $\psi \varphi$ đến $\mathrm{id}$ nối mỗi $x$ với $\psi \varphi(x)$ bằng một đường, nên $\psi_* \varphi_* = \mathrm{id}$ trên $\pi_0(X)$. Tương tự, $\varphi_* \psi_* = \mathrm{id}$ trên $\pi_0(Y)$.
:::

Một không gian co rút được $X$ có $\pi_n(X, x_0) = 0$ với mọi $n$ và mọi $x_0$, vì nó tương đương đồng luân với một điểm.

::: definition def:hhgp-abelian-space (Không gian abel) {lean="none: math3-lean chưa gắn với nhãn này"}
Một không gian liên thông đường $X$ được gọi là một **không gian abel** nếu $\pi_1(X, x_0)$ tác động như ánh xạ đồng nhất lên $\pi_n(X, x_0)$ với mỗi $n \ge 1$.
:::

Với $n = 1$, điều kiện này đòi hỏi $\pi_1$ là nhóm abel. Theo phần 3 của @prop:hhgp-change-basepoint, điều kiện đúng tại một điểm khi và chỉ khi nó đúng tại mọi điểm. Một không gian đơn liên là không gian abel. Mục 1.4 chỉ ra rằng $\mathbb{R}P^2$ không phải là không gian abel.

## Các lớp tự do và các lớp bảo toàn điểm gốc

Một đồng luân tự do giữa các ánh xạ bảo toàn điểm gốc cho phép điểm gốc chạy quanh một vòng. Các quỹ đạo của tác động của $\pi_1$ ghi lại điều này. Cho $[Z, X]$ là tập các lớp đồng luân tự do của các ánh xạ $Z \to X$.

::: proposition prop:hhgp-free-classes (Các lớp tự do và các lớp bảo toàn điểm gốc) {lean="none: chứng minh dùng tính chất mở rộng đồng luân của các cặp CW, mà Mathlib không có"}
Cho $Z$ là một phức CW với một ô $0$ chiều $z_0$ làm điểm gốc, và cho $X$ là một không gian liên thông đường với một điểm $x_0$.

1. Với một ánh xạ bảo toàn điểm gốc $f$ và một vòng $\gamma$ tại $x_0$, có một đồng luân $F \colon Z \times I \to X$ với $F_0 = f$ và $F(z_0, t) = \gamma(1 - t)$. Quy tắc $\gamma \cdot [f] = [F_1]$ là một tác động được định nghĩa tốt của $\pi_1(X, x_0)$ lên $[Z, X]_*$.
2. Ánh xạ $[Z, X]_* \to [Z, X]$ quên điểm gốc cảm sinh một song ánh từ tập các quỹ đạo lên $[Z, X]$.
3. Với $Z = S^n$, tác động này là tác động của @prop:hhgp-change-basepoint. Vậy nếu $X$ đơn liên, thì $[S^n, X] = \pi_n(X, x_0)$.
:::

::: proof
Chứng minh dùng tính chất mở rộng đồng luân của hai cặp CW. Cặp $(Z, z_0)$ là một cặp như vậy, theo @thm:cw-hep. Với cặp kia, $Z \times I$ là một phức CW với các ô tích [@hatcher2002, Theorem A.6], và $Z \times \partial I \cup z_0 \times I$ là một phức con.

*Một bổ đề về vết.* Cho $L \colon Z \times I \to X$ là một đồng luân giữa hai ánh xạ bảo toàn điểm gốc $g_0$ và $g_1$, với vết $\tau(t) = L(z_0, t)$. Cho $\Gamma \colon I \times I \to X$ là một đồng luân tương đối với hai đầu mút từ $\tau$ đến vòng hằng, với $\Gamma(t, 0) = \tau(t)$ và $\Gamma(t, 1) = x_0$. Ta khẳng định $g_0 \simeq g_1$ tương đối với $z_0$. Trên cặp $(Z \times I, Z \times \partial I \cup z_0 \times I)$, lấy ánh xạ $L$ tại thời điểm $0$ và đồng luân $(z, 0, u) \mapsto g_0(z)$, $(z, 1, u) \mapsto g_1(z)$, $(z_0, t, u) \mapsto \Gamma(t, u)$. Các ánh xạ này trùng nhau tại nơi chúng gặp nhau. Theo @thm:cw-hep, chúng mở rộng được thành $K \colon Z \times I \times I \to X$. Khi đó $(z, t) \mapsto K(z, t, 1)$ là một đồng luân từ $g_0$ đến $g_1$ với vết $\Gamma(t, 1) = x_0$.

1. Tính chất mở rộng đồng luân của $(Z, z_0)$, áp dụng cho $f$ và đường $t \mapsto \gamma(1 - t)$, cho ta $F$. Cho $F'$ là một lựa chọn khác cho $f'$ và $\gamma'$, với $f \simeq f'$ tương đối với $z_0$ qua $G$ và $\gamma \simeq_p \gamma'$. Chạy $F$ theo chiều ngược, rồi $G$, rồi $F'$. Đó là một đồng luân từ $F_1$ đến $F'_1$ với vết $\gamma \cdot c \cdot \bar{\gamma}'$, mà theo @prop:fgrp-path-laws đồng luân tương đối với hai đầu mút với vòng hằng. Theo bổ đề về vết, $[F_1] = [F'_1]$. Đồng luân hằng chỉ ra rằng $c \cdot [f] = [f]$. Nếu $F$ có vết $\delta(1 - t)$ và $F'$ bắt đầu tại $F_1$ với vết $\gamma(1 - t)$, thì $F$ nối tiếp bởi $F'$ có vết $(\gamma \cdot \delta)(1 - t)$. Vậy $(\gamma \cdot \delta) \cdot [f] = \gamma \cdot (\delta \cdot [f])$.
2. Đồng luân $F$ là một đồng luân tự do từ $f$ đến $F_1$, nên cả một quỹ đạo được gửi thành một lớp tự do. Ánh xạ này là toàn ánh: với một ánh xạ $g \colon Z \to X$, chọn một đường $\lambda$ từ $g(z_0)$ đến $x_0$, và mở rộng $g$ và $\lambda$ thành một đồng luân theo @thm:cw-hep. Đồng luân này kết thúc tại một ánh xạ bảo toàn điểm gốc đồng luân tự do với $g$. Ánh xạ này đơn ánh trên các quỹ đạo: cho $H$ là một đồng luân tự do giữa hai ánh xạ bảo toàn điểm gốc $f_0$ và $f_1$, với vết $\tau$, là một vòng tại $x_0$. Khi đó $H$ là một đồng luân như trong phần 1 cho vòng $\bar{\tau}$, nên $[f_1] = \bar{\tau} \cdot [f_0]$.
3. Cho $S^n$ các ô $s_0$ và $e^n$. Một đồng luân $F$ của phần 1, hợp với $\varphi_n \times \mathrm{id}$, thỏa mãn @lem:hhgp-track, nên $\gamma \cdot [f] = \beta_\gamma [f]$. Nếu $\pi_1(X, x_0) = 1$, mỗi quỹ đạo là một điểm, và phần 2 cho $[S^n, X] = [S^n, X]_* = \pi_n(X, x_0)$.
:::

Chẳng hạn, $[S^2, S^2] = \pi_2(S^2)$, vì $S^2$ đơn liên. Các lớp tự do của các ánh xạ $S^n \to X$ là các lớp liên hợp của $\pi_1(X)$ khi $n = 1$, và là các quỹ đạo của $\pi_1$ trên $\pi_n$ trong trường hợp tổng quát.

::: check chk:hhgp-basepoint
1. Cho $\gamma$ là đường hằng tại $x_0$. Dùng @lem:hhgp-track để chỉ ra rằng $[\gamma f] = [f]$.
2. Cho $X$ liên thông đường với $\pi_1(X) \cong \mathbb{Z}$, và giả sử phần tử sinh tác động lên $\pi_2(X) \cong \mathbb{Z}$ bằng $-1$. Những tập con nào của $\pi_2(X)$ là các quỹ đạo, và có bao nhiêu lớp tự do của các ánh xạ $S^2 \to X$?
3. Tại sao phần 2 của @prop:hhgp-homotopy-invariance không cần nghịch đảo đồng luân gửi $\varphi(x_0)$ thành $x_0$?
:::

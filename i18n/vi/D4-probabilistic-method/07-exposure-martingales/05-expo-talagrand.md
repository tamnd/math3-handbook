---
title: Bất đẳng thức Talagrand
source: content/D4-probabilistic-method/07-exposure-martingales/05-expo-talagrand.md
source_hash: "4ff903b9"
translator: agent
reviewed_by: ""
---

Bất đẳng thức hiệu bị chặn cho các cửa sổ cỡ $\sqrt{N}$ với $N$ biến. Bất đẳng thức Talagrand đặt trọng số lên các tọa độ, và với các hàm có chứng chỉ, nó cho các cửa sổ cỡ căn bậc hai của giá trị.

## Khoảng cách lồi

Cho $\Omega = \Omega_1 \times \cdots \times \Omega_N$ với các tập hữu hạn $\Omega_i$. Với $x, y \in \Omega$, gọi $u(x, y) \in \{0, 1\}^N$ là vectơ có $u(x, y)_i = 1$ khi $x_i \ne y_i$ và $u(x, y)_i = 0$ khi $x_i = y_i$. Ta viết $|v|$ cho độ dài Euclid của $v \in \mathbb{R}^N$.

::: definition def:expo-convex-distance (Khoảng cách lồi)
Cho $A \subseteq \Omega$ khác rỗng và $x \in \Omega$. Đặt $U_A(x) = \{u(x, y) : y \in A\}$, và gọi $V_A(x)$ là tập các tổ hợp lồi của các vectơ trong $U_A(x)$. **Khoảng cách lồi** từ $x$ tới $A$ là
$$ d_T(x, A) = \min\{ |v| : v \in V_A(x) \} . $$
:::

::: lean def:expo-convex-distance
:::

Tập $V_A(x)$ compact, nên giá trị nhỏ nhất tồn tại. Nó còn được gọi là **khoảng cách lồi Talagrand**. Nếu $x \in A$ thì $0 \in U_A(x)$ và $d_T(x, A) = 0$. Mỗi vectơ của $V_A(x)$ nằm trong $[0, 1]^N$, nên $d_T(x, A) \le \sqrt{N}$.

::: example ex:expo-convex-two (Một điểm và ba điểm trong một lưới)
Cho $\Omega = \{1, \dots, 5\}^2$, $A = \{(1, 3), (3, 1), (5, 5)\}$ và $x = (3, 3)$. Các điểm của $A$ cho các vectơ $(1, 0)$, $(0, 1)$ và $(1, 1)$. Điểm gần 0 nhất của bao lồi của chúng là $(1/2, 1/2)$, nên $d_T(x, A) = 1/\sqrt{2}$, còn $d_H(x, A) = 1$. @fig:expo-convex-distance cho thấy cả hai bức tranh.
:::

::: figure fig:expo-convex-distance {fig=d4-expo-convex-distance width=1}
(a) Tích của hai không gian, mỗi không gian có 5 điểm, tập $A = \{(1, 3), (3, 1), (5, 5)\}$ và điểm $x = (3, 3)$. (b) Các vectơ $(1, 0)$, $(0, 1)$, $(1, 1)$ chỉ các tọa độ mà tại đó các điểm của $A$ khác $x$, bao lồi của chúng, và đoạn ngắn nhất từ 0 tới bao lồi đó, có độ dài $1/\sqrt{2} \approx 0.7071$. Khoảng cách Hamming từ $x$ tới $A$ bằng 1.
:::

Khoảng cách lồi lớn đúng khi có một cách đặt trọng số lên các tọa độ, tức một vectơ có độ dài 1, để $x$ ở xa $A$. Bổ đề sau chứng minh một chiều của điều này.

::: lemma lem:expo-weights (Trọng số cho cận dưới) {lean="none: Cauchy-Schwarz on the convex hull; the proof is long with the API of Mathlib"}
Cho $A \subseteq \Omega$ khác rỗng, $x \in \Omega$, và cho $a \in \mathbb{R}^N$ thỏa $a_i \ge 0$ với mỗi $i$ và $|a| = 1$. Khi đó
$$ d_T(x, A) \ge \min_{y \in A} \sum_{i : x_i \ne y_i} a_i . $$
:::

::: proof
Cho $v = \sum_{y \in A} \mu_y u(x, y)$ với $\mu_y \ge 0$ và $\sum_y \mu_y = 1$. Tích trong của $a$ và $u(x, y)$ là $\sum_{i : x_i \ne y_i} a_i$, nên tích trong của $a$ và $v$ ít nhất bằng vế phải $r$ của bổ đề. Theo bất đẳng thức Cauchy-Schwarz, $|v| = |a| \, |v| \ge r$. Điều này đúng với mỗi $v \in V_A(x)$.
:::

## Bất đẳng thức

Cho $\xi = (\xi_1, \dots, \xi_N)$ là một điểm ngẫu nhiên của $\Omega$ có các tọa độ độc lập. Với $A \subseteq \Omega$, ta viết $\mathbb{P}(A)$ thay cho $\mathbb{P}(\xi \in A)$. Định lý sau là **bất đẳng thức Talagrand**.

::: theorem thm:expo-talagrand (Bất đẳng thức Talagrand) {lean="none: Talagrand's inequality is not in Mathlib; the induction is long"}
Cho $A \subseteq \Omega$ với $\mathbb{P}(A) > 0$. Khi đó
$$ \mathbb{E}\big[ e^{d_T(\xi, A)^2/4} \big] \le \frac{1}{\mathbb{P}(A)} , $$ {#eq:expo-talagrand-moment}
và với mỗi $t \ge 0$,
$$ \mathbb{P}(A) \, \mathbb{P}\big( d_T(\xi, A) \ge t \big) \le e^{-t^2/4} . $$ {#eq:expo-talagrand}
:::

Chứng minh cần một sự kiện từ giải tích.

::: lemma lem:expo-exponent (Một cận cho phép quy nạp) {lean="none: a real inequality whose proof is a case study of a function; the proof is long"}
Với $0 \le r \le 1$, có một $\lambda \in [0, 1]$ thỏa $r^{-\lambda} e^{(1 - \lambda)^2/4} \le 2 - r$, trong đó ta quy ước $r^{-0} = 1$ cả khi $r = 0$.
:::

::: proof
Nếu $r \le e^{-1/2}$, ta lấy $\lambda = 0$. Khi đó $e^{1/4} \approx 1.2840$ và $2 - r \ge 2 - e^{-1/2} \approx 1.3935$. Nếu $e^{-1/2} < r \le 1$, ta viết $r = e^{-y}$ với $0 \le y < 1/2$ và lấy $\lambda = 1 - 2y$. Khi đó $r^{-\lambda} e^{(1 - \lambda)^2/4} = e^{y - 2y^2 + y^2} = e^{y - y^2}$, và ta phải chứng minh $h(y) = \ln(2 - e^{-y}) - y + y^2 \ge 0$. Ở đây $h(0) = 0$ và $h'(y) = e^{-y}/(2 - e^{-y}) - 1 + 2y$, nên $h'(0) = 0$. Với $w = e^{-y} \in (0, 1]$,
$$ h''(y) = 2 - \frac{2w}{(2 - w)^2} = \frac{2 \big( (2 - w)^2 - w \big)}{(2 - w)^2} = \frac{2 (1 - w)(4 - w)}{(2 - w)^2} \ge 0 . $$
Vậy $h'$ tăng từ $h'(0) = 0$, và $h \ge h(0) = 0$ với $y \ge 0$.
:::

::: proof
Ta chứng minh @eq:expo-talagrand-moment bằng quy nạp theo $N$. Khi đó bất đẳng thức Markov cho @eq:expo-talagrand, vì
$$ \mathbb{P}\big( d_T(\xi, A) \ge t \big) = \mathbb{P}\big( e^{d_T(\xi, A)^2/4} \ge e^{t^2/4} \big) \le e^{-t^2/4} \, \mathbb{E}\big[ e^{d_T(\xi, A)^2/4} \big] . $$

Cho $N = 1$ và $q = \mathbb{P}(A)$. Khi đó $d_T(x, A)$ bằng 0 với $x \in A$ và bằng 1 với $x \notin A$. Vì $e^{1/4} \le 2$ và $(1 - q)^2 \ge 0$,
$$ \mathbb{E}\big[ e^{d_T(\xi, A)^2/4} \big] = q + (1 - q) e^{1/4} \le 2 - q \le \frac{1}{q} . $$

Cho $N \ge 1$, giả sử khẳng định đúng với $N$, và cho $\Omega = \Omega' \times \Omega_{N+1}$ với $\Omega' = \Omega_1 \times \cdots \times \Omega_N$. Ta viết $x = (x', \omega)$ và $\xi = (\xi', \xi_{N+1})$, và gọi $\mathbb{P}'$ là phân phối của $\xi'$. Với $\omega \in \Omega_{N+1}$, đặt $A_\omega = \{y' : (y', \omega) \in A\}$, và đặt $B = \bigcup_\omega A_\omega$, hình chiếu của $A$ lên $\Omega'$.

Trước hết ta so sánh các khoảng cách. Cho $y' \in B$, với $(y', \omega'') \in A$. Khi đó $u(x, (y', \omega''))$ bằng $u(x', y')$ nối thêm 0 hoặc 1, nên mỗi tọa độ của nó không vượt quá tọa độ tương ứng của $(u(x', y'), 1)$. Nếu $y' \in A_\omega$ thì $u(x, (y', \omega)) = (u(x', y'), 0)$. Cho $s \in V_B(x')$ và, nếu $A_\omega \ne \emptyset$, cho $t \in V_{A_\omega}(x')$, và cho $0 \le \lambda \le 1$. Lấy các tổ hợp lồi, ta thấy $V_A(x)$ chứa một vectơ $v$ với $0 \le v_i \le w_i$ ở mọi tọa độ, trong đó $w = ((1 - \lambda) s + \lambda t, \, 1 - \lambda)$. Vì $|\cdot|^2$ lồi,
$$ d_T(x, A)^2 \le |w|^2 \le (1 - \lambda)^2 + (1 - \lambda) |s|^2 + \lambda |t|^2 . $$
Với $s$ và $t$ tốt nhất,
$$ d_T(x, A)^2 \le (1 - \lambda)^2 + (1 - \lambda) \, d_T(x', B)^2 + \lambda \, d_T(x', A_\omega)^2 , $$ {#eq:expo-talagrand-step}
và với $\lambda = 0$ điều này cũng đúng khi $A_\omega = \emptyset$.

Bây giờ cố định $\omega$ và đặt $r = \mathbb{P}'(A_\omega)/\mathbb{P}'(B)$, số này nằm trong $[0, 1]$ vì $A_\omega \subseteq B$ và $\mathbb{P}'(B) \ge \mathbb{P}(A) > 0$. Chọn $\lambda$ theo @lem:expo-exponent, với $\lambda = 0$ khi $r = 0$. Ta lấy mũ của @eq:expo-talagrand-step chia cho 4 rồi lấy trung bình theo $\xi'$. Với $0 < \lambda < 1$, bất đẳng thức Hölder (N6, @thm:lsp-holder) với các số mũ $1/(1 - \lambda)$ và $1/\lambda$ cho
$$ \mathbb{E}\big[ e^{d_T((\xi', \omega), A)^2/4} \big] \le e^{(1 - \lambda)^2/4} \, \mathbb{E}\big[ e^{d_T(\xi', B)^2/4} \big]^{1 - \lambda} \, \mathbb{E}\big[ e^{d_T(\xi', A_\omega)^2/4} \big]^{\lambda} , $$
và điều này cũng đúng với $\lambda = 0$ và $\lambda = 1$ mà không cần bất đẳng thức Hölder. Theo khẳng định cho $N$, vế phải không quá
$$ e^{(1 - \lambda)^2/4} \, \mathbb{P}'(B)^{-(1 - \lambda)} \, \mathbb{P}'(A_\omega)^{-\lambda} = \frac{r^{-\lambda} e^{(1 - \lambda)^2/4}}{\mathbb{P}'(B)} \le \frac{1}{\mathbb{P}'(B)} \Big( 2 - \frac{\mathbb{P}'(A_\omega)}{\mathbb{P}'(B)} \Big) . $$
Tọa độ $\xi_{N+1}$ độc lập với $\xi'$, và $\mathbb{P}(A) = \sum_\omega \mathbb{P}(\xi_{N+1} = \omega) \, \mathbb{P}'(A_\omega)$. Vậy lấy trung bình theo $\omega$ ta được
$$ \mathbb{E}\big[ e^{d_T(\xi, A)^2/4} \big] \le \frac{1}{\mathbb{P}'(B)} \Big( 2 - \frac{\mathbb{P}(A)}{\mathbb{P}'(B)} \Big) = \frac{q (2 - q)}{\mathbb{P}(A)} \le \frac{1}{\mathbb{P}(A)} , $$
với $q = \mathbb{P}(A)/\mathbb{P}'(B) \in (0, 1]$, vì $q (2 - q) = 1 - (1 - q)^2$.
:::

Bất đẳng thức nói rằng với một tập có xác suất $1/2$, hầu như mọi điểm đều ở trong một khoảng cách lồi bị chặn tới tập đó: $\mathbb{P}(d_T(\xi, A) \ge t) \le 2 e^{-t^2/4}$. Cận này không chứa $N$. Khoảng cách Hamming cần bán kính $\sqrt{N}$ cho cùng khẳng định đó (@thm:expo-cube).

## Hàm có chứng chỉ

Khoảng cách lồi phát huy tác dụng với những hàm mà các giá trị lớn có bằng chứng nhỏ.

::: definition def:expo-certifiable (Hàm có chứng chỉ)
Một hàm $f \colon \Omega \to \{0, 1, 2, \dots\}$ là một **hàm có chứng chỉ** nếu với mọi $y \in \Omega$ và mọi số nguyên $s \ge 1$ với $f(y) \ge s$, có một tập $I \subseteq [N]$ với $|I| \le s$ sao cho $f(z) \ge s$ với mọi $z \in \Omega$ thỏa $z_i = y_i$ với mọi $i \in I$.
:::

::: lean def:expo-certifiable
:::

Các tọa độ của $y$ trong $I$ chứng nhận rằng $f \ge s$, bất kể các tọa độ khác ra sao. Độ dài của một dãy con tăng dài nhất là một hàm có chứng chỉ: $s$ số hạng của một dãy con tăng chứng nhận rằng độ dài ít nhất là $s$. Số cạnh của $G(n, p)$ là một hàm có chứng chỉ, với chứng chỉ là $s$ cặp của $s$ cạnh.

::: theorem thm:expo-certifiable (Sự tập trung của hàm có chứng chỉ) {lean="none: rests on thm:expo-talagrand"}
Cho $f$ là một hàm có chứng chỉ, với $|f(x) - f(x')| \le 1$ mỗi khi $x$ và $x'$ khác nhau ở một tọa độ, và đặt $X = f(\xi)$. Với mỗi số nguyên $b \ge 1$ và mỗi $t > 0$,
$$ \mathbb{P}\big( X \le b - t\sqrt{b} \big) \, \mathbb{P}(X \ge b) \le e^{-t^2/4} . $$ {#eq:expo-certifiable}
:::

::: proof
Đặt $A = \{x : f(x) \le b - t\sqrt{b}\}$. Nếu $\mathbb{P}(A) = 0$ thì không có gì phải chứng minh, nên ta giả sử $\mathbb{P}(A) > 0$. Ta chứng minh rằng $f(y) \ge b$ kéo theo $d_T(y, A) \ge t$. Khi đó $\mathbb{P}(X \ge b) \le \mathbb{P}(d_T(\xi, A) \ge t)$, và @thm:expo-talagrand cho @eq:expo-certifiable.

Cho $f(y) \ge b$, và cho $I$ là một chứng chỉ với $s = b$. Nếu $I = \emptyset$ thì $f \ge b$ ở mọi nơi và $A = \emptyset$, điều này sai. Vậy $I \ne \emptyset$. Đặt $a_i = 1/\sqrt{|I|}$ với $i \in I$ và $a_i = 0$ với $i \notin I$, sao cho $|a| = 1$. Cho $z \in A$, và gọi $z'$ là điểm trùng với $y$ trên $I$ và trùng với $z$ ngoài $I$. Khi đó $f(z') \ge b$. Hai điểm $z'$ và $z$ khác nhau ở $k$ tọa độ $i \in I$ có $y_i \ne z_i$, nên $f(z') \le f(z) + k$. Do đó $k \ge b - f(z) \ge t\sqrt{b}$, và
$$ \sum_{i : y_i \ne z_i} a_i = \frac{k}{\sqrt{|I|}} \ge \frac{t \sqrt{b}}{\sqrt{b}} = t , $$
vì $|I| \le b$. Điều này đúng với mỗi $z \in A$, nên @lem:expo-weights cho $d_T(y, A) \ge t$.
:::

Nhắc lại rằng một [[median|trung vị]] của $X$ là một số $m$ thỏa $\mathbb{P}(X \le m) \ge 1/2$ và $\mathbb{P}(X \ge m) \ge 1/2$. Một biến $X$ nhận giá trị nguyên có một trung vị nguyên, đó là số nguyên nhỏ nhất $m$ thỏa $\mathbb{P}(X \le m) \ge 1/2$. Với số này, $\mathbb{P}(X \ge m) = 1 - \mathbb{P}(X \le m - 1) > 1/2$.

::: corollary cor:expo-median (Sự tập trung quanh trung vị) {lean="none: rests on thm:expo-certifiable"}
Cho $f$ và $X$ như trong @thm:expo-certifiable, cho $m$ là một trung vị nguyên của $X$, và cho $t > 0$.

1. Nếu $m \ge 1$ thì $\mathbb{P}(X \le m - t\sqrt{m}) \le 2 e^{-t^2/4}$.
2. Nếu $b \ge 1$ là một số nguyên với $b - t\sqrt{b} \ge m$ thì $\mathbb{P}(X \ge b) \le 2 e^{-t^2/4}$.
:::

::: proof
1. Lấy $b = m$ trong @eq:expo-certifiable rồi chia cho $\mathbb{P}(X \ge m) \ge 1/2$.
2. Ở đây $\mathbb{P}(X \le b - t\sqrt{b}) \ge \mathbb{P}(X \le m) \ge 1/2$. Ta chia @eq:expo-certifiable cho đại lượng này.
:::

Cả hai đuôi đều có thang đo $\sqrt{m}$, không phải $\sqrt{N}$. Cửa sổ không đối xứng: phần 2 với $b = m + u$ cần $u \ge t\sqrt{m + u}$, nên đuôi trên có thang đo $\sqrt{m + u}$.

::: check chk:expo-talagrand
1. Cho $A = \{y\}$ chỉ gồm một điểm. Hãy chứng minh rằng $d_T(x, A) = \sqrt{d_H(x, y)}$.
2. Số đỉnh cô lập của $G(n, p)$, xem như một hàm của $N$ biến chỉ báo của các cặp, có phải là một hàm có chứng chỉ không?
3. Gọi $X$ là số lần ra mặt ngửa trong $N$ lần tung một đồng xu cân đối, xem như một hàm của các lần tung. Hàm này có phải là hàm có chứng chỉ không, và @cor:expo-median cho gì với nó?
:::

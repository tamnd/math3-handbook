---
title: "Điều kiện $A_p$"
source: content/N13-harmonic-analysis/09-weights/02-hwt-condition.md
source_hash: "b657976e"
translator: agent
reviewed_by: ""
---

## Điều kiện và hàm trọng đối ngẫu

::: definition def:hwt-ap (Trọng $A_p$) {lean="none: new; Mathlib has no classes of weights"}
Cho $1 < p < \infty$ và cho $w$ là một hàm trọng. Đặc trưng $A_p$ của $w$ là
$$ [w]_{A_p} = \sup_Q \Big( \frac{1}{|Q|} \int_Q w \, dx \Big) \Big( \frac{1}{|Q|} \int_Q w^{-1/(p - 1)} \, dx \Big)^{p - 1} , $$ {#eq:hwt-ap}
ở đó $Q$ chạy qua mọi hình lập phương. Nếu $[w]_{A_p} < \infty$, thì $w$ là một trọng $A_p$, hay một **trọng Muckenhoupt** với số mũ $p$. Ta viết $w \in A_p$.
:::

Hàm $v = w^{-1/(p-1)}$ là *hàm trọng đối ngẫu*. Vì $p' - 1 = \frac{1}{p-1}$, ta có $v = w^{1 - p'}$. Cho $w \in A_p$. Thừa số thứ nhất $w_Q$ dương, nên $v_Q$ hữu hạn với mỗi hình lập phương. Do đó $v$ khả tích địa phương, và nó là một hàm trọng. Viết theo $v$, điều kiện là $w_Q \, (v_Q)^{p-1} \le [w]_{A_p}$. Vì $(p - 1)(p' - 1) = 1$, ta có $v^{1 - p} = w$, và do đó
$$ [v]_{A_{p'}} = \sup_Q \, v_Q \, (w_Q)^{p' - 1} = [w]_{A_p}^{p' - 1} . $$ {#eq:hwt-dual}
Vậy $w \in A_p$ khi và chỉ khi $v \in A_{p'}$. Với $p = 2$ hàm trọng đối ngẫu là $\frac1w$, với cùng đặc trưng.

Bất đẳng thức Hölder cho $1 = w^{1/p} w^{-1/p}$ cho $1 \le w_Q \, (v_Q)^{p-1}$. Vậy $[w]_{A_p} \ge 1$. Điều kiện này đảo ngược bất đẳng thức đó, với một hằng số chung cho mọi hình lập phương. Trong @fig:hwt-means có một ví dụ.

::: figure fig:hwt-means {fig=n13-hwt-means width=0.95}
Hàm trọng $|x|^{1/2}$ (trái) và hàm trọng đối ngẫu $|x|^{-1/2}$ của nó với $p = 2$ (phải) trên $[0, 1]$. Các đường nét đứt cho thấy các trung bình $\frac23$ và $2$. Tích của các trung bình là $\frac43$.
:::

::: example ex:hwt-half (Hàm trọng $|x|^{1/2}$ trên đường thẳng)
Cho $p = 2$. Trên $[0, 1]$ các trung bình của $w = |x|^{1/2}$ và $\frac1w$ là $\frac23$ và $2$, với tích $\frac43$. Nhờ phép đổi tỉ lệ, điều này đúng với mỗi khoảng có một đầu mút tại $0$. Với khoảng $[-s, 1]$ mà $0 \le s \le 1$, tích là
$$ \frac43 \cdot \frac{(1 + s^{3/2})(1 + s^{1/2})}{(1 + s)^2} = \frac43 \, (1 + t - 2t^2) , \qquad t = \frac{\sqrt s}{1 + s} \in \Big[0, \frac12\Big] . $$ {#eq:hwt-half}
Giá trị lớn nhất đạt tại $t = \frac14$. Nó là $\frac43 \cdot \frac98 = \frac32$, với $\sqrt s = 2 - \sqrt3$ và $s = 7 - 4 \sqrt3 = 0.0718$. Với khoảng $[r, 1]$ mà $0 < r < 1$, và với $u = \sqrt r$, tích là $\frac43 \cdot \frac{1 + u + u^2}{(1 + u)^2} < \frac43$. Mỗi khoảng là một trong các khoảng này, sai khác một phép đổi tỉ lệ và một phép phản xạ. Vậy $[|x|^{1/2}]_{A_2} = \frac32$ (@fig:hwt-half).
:::

::: figure fig:hwt-half {fig=n13-hwt-half width=0.8}
Tích của các trung bình của $|x|^{1/2}$ và $|x|^{-1/2}$ trên $[-s, 1]$ theo $s$. Giá trị lớn nhất là $\frac32$, tại $s = 0.0718$.
:::

::: example ex:hwt-jump (Một bước nhảy)
Cho $w = 1$ với $x < 0$ và $w = t > 0$ với $x > 0$, và cho $p = 2$. Nếu tỉ phần $\theta$ của một khoảng nằm trong $x > 0$, tích của các trung bình là $(1 - \theta + \theta t) (1 - \theta + \frac\theta t) = 1 + \theta (1 - \theta) (t + \frac1t - 2)$. Giá trị lớn nhất đạt tại $\theta = \frac12$, nên $[w]_{A_2} = \frac{(1 + t)^2}{4t}$. Giá trị này như nhau với $t$ và $\frac1t$, và nó tăng như $\frac t4$ khi $t \to \infty$.
:::

## Lớp $A_1$

Khi $p \to 1$ thừa số $(v_Q)^{p-1}$ trong @eq:hwt-ap dần tới cận trên cốt yếu của $\frac1w$ trên $Q$. Điều này cho định nghĩa với $p = 1$.

::: definition def:hwt-a1 (Trọng $A_1$) {lean="none: new; Mathlib has no classes of weights"}
Một hàm trọng $w$ là một **trọng $A_1$** nếu có một hằng số $C$ sao cho với mỗi hình lập phương $Q$
$$ w_Q \le C \, w(x) \qquad \text{với hầu hết mọi } x \in Q . $$ {#eq:hwt-a1}
Số $C$ nhỏ nhất như vậy là đặc trưng $[w]_{A_1}$.
:::

Cho $w \in A_1$. Các hình lập phương có tâm và cạnh hữu tỉ là đếm được. Vì vậy có một tập có độ đo không sao cho ở ngoài tập đó @eq:hwt-a1 đúng với mọi hình lập phương như vậy. Vì $w_Q$ liên tục theo $Q$, ở đó bất đẳng thức đúng với mọi hình lập phương mở có $x \in Q$. Một hình cầu nằm trong hình lập phương có cùng tâm và có cạnh bằng hai lần bán kính của nó. Vậy cận thứ nhất dưới đây đúng hầu khắp nơi, và cận thứ hai suy ra từ @eq:hwt-lower:
$$ Mw \le \frac{2^n}{\omega_n} \, [w]_{A_1} \, w , \qquad\quad Mw \le C w \ \text{ hầu khắp nơi kéo theo } \ [w]_{A_1} \le \omega_n n^{n/2} \, C . $$ {#eq:hwt-a1-maximal}

Nếu $w \in A_1$ và $p > 1$, thì $v \le ([w]_{A_1} / w_Q)^{1/(p-1)}$ trên $Q$. Vậy $A_1 \subseteq A_p$ và $[w]_{A_p} \le [w]_{A_1}$. Cũng như vậy, $A_p \subseteq A_q$ với $p < q$ (@exr:hwt-nested).

::: example ex:hwt-log-weight (Một lôgarit trong $A_1$)
Cho $w(x) = \max(1, \log \frac{1}{|x|})$ trên đường thẳng. Cho $Q$ có các đầu mút $a$ và $b$ với $|a| \le b$. Hàm $w$ giảm theo $|x|$, nên $w \ge w(b)$ trên $Q$. Trung bình của nó trên $[0, c]$ giảm theo $c$. Nếu $a \ge 0$, thì $w_Q$ không quá trung bình trên $[0, b]$. Nếu $a < 0$, thì $W(c) = \int_0^c w \, dx$ lõm, và $W(|a|) + W(b) \le 2 W(\frac{|a| + b}{2})$. Vậy trong cả hai trường hợp $w_Q$ không quá trung bình trên $[0, \frac b2]$. Với $b \le \frac1e$ trung bình này là $1 + \log \frac2b \le (2 + \log 2) \, w(b)$. Với $b > \frac1e$ nó không quá $1 + \log 2e = 2 + \log 2$. Do đó $w \in A_1$ với $[w]_{A_1} \le 2 + \log 2 < 2.7$.
:::

::: theorem thm:hwt-coifman-rochberg (Các lũy thừa của hàm cực đại) {lean="none: new; Mathlib has no classes of weights"}
Cho $f \in L^1_{\mathrm{loc}}(\mathbb{R}^n)$ không bằng $0$ hầu khắp nơi, với $Mf < \infty$ hầu khắp nơi. Cho $0 < s < 1$. Khi đó $(Mf)^s$ là một trọng $A_1$ với $[(Mf)^s]_{A_1} \le \frac{C}{1 - s}$, ở đó $C$ chỉ phụ thuộc vào $n$.
:::

Chứng minh chia $f$ thành một phần ở gần $Q$ và một phần ở xa nó. Với phần ở gần, cận yếu của $M$ trên $L^1$ là đủ, vì $s < 1$. Với phần ở xa, $M$ có các giá trị gần như không đổi trên $Q$.

::: proof
Cho $Q$ là một hình lập phương có cạnh $\ell$, và cho $x \in Q$. Đặt $f_1 = f 1_{3Q}$ và $f_2 = f - f_1$. Khi đó $Mf \le Mf_1 + Mf_2$. Vì $0 < s < 1$, ta cũng có $(Mf)^s \le (Mf_1)^s + (Mf_2)^s$.

*Phần ở gần.* Theo @thm:ldiff-maximal-inequality, $\lVert Mf_1 \rVert_{1,\infty} \le 3^n \lVert f_1 \rVert_1$. Khi dùng @prop:hmx-kolmogorov với các số mũ $s < 1$ ta được
$$ \frac{1}{|Q|} \int_Q (Mf_1)^s \, dy \le \frac{1}{1 - s} \Big( \frac{3^n}{|Q|} \int_{3Q} |f| \, dy \Big)^s . $$
Hình lập phương $3Q$ nằm trong hình cầu đóng có tâm $x$ và bán kính $2 \sqrt n \, \ell$. Vậy vế phải không quá $\frac{1}{1 - s} \big( 3^n \omega_n (2 \sqrt n)^n \, Mf(x) \big)^s$.

*Phần ở xa.* Cho $y \in Q$, và cho $B_r(y)$ là một hình cầu mà trong đó $f_2$ không bằng $0$ hầu khắp nơi. Khi đó $r > \ell$, vì $3Q$ chứa mọi điểm có khoảng cách tới $Q$ nhỏ hơn $\ell$. Vì $|x - y| \le \sqrt n \, \ell \le \sqrt n \, r$, hình cầu $B_{(1 + \sqrt n) r}(x)$ chứa $B_r(y)$. Vậy trung bình của $|f_2|$ trên $B_r(y)$ không quá $(1 + \sqrt n)^n Mf(x)$. Lấy cận trên đúng theo $r$ ta được $Mf_2(y) \le (1 + \sqrt n)^n Mf(x)$ với mọi $y \in Q$.

*Tổng.* Với mỗi $x \in Q$ trung bình của $(Mf)^s$ trên $Q$ không quá $\frac{C}{1 - s} (Mf(x))^s$. Ở đây ta đã dùng $c^s \le c$ với các hằng số $c \ge 1$. Vì $Mf(x) < \infty$ với một $x \in Q$ nào đó, trung bình hữu hạn, và $(Mf)^s$ khả tích địa phương. Nó dương ở mọi nơi, vì $f$ không bằng $0$ hầu khắp nơi. Vậy nó là một hàm trọng, và @eq:hwt-a1 đúng.
:::

Với $f = 1_{[0, 1]}$ trên đường thẳng định lý nói rằng $(1 + |x|)^{-s}$ là một trọng $A_1$ với $0 < s < 1$, vì các thương của hàm này và $(Mf)^s$ bị chặn. Số mũ $s = 1$ không dùng được: trung bình của $\frac{1}{1 + |x|}$ trên $[0, r]$ là $\frac{\log(1 + r)}{r}$, và số này vượt $\frac{C}{1 + r}$ với $r$ đủ lớn.

::: check chk:hwt-condition
1. Số $[5w]_{A_p}$ bằng bao nhiêu, tính theo $[w]_{A_p}$?
2. Dùng @eq:hwt-dual và ví dụ để tìm $[|x|^{-1/2}]_{A_2}$. Hàm trọng này có thuộc $A_1$ không?
3. Trong chứng minh của @thm:hwt-coifman-rochberg, chỗ nào hỏng với $s = 1$?
:::

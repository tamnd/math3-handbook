---
title: "Lời giải"
source: content/N13-harmonic-analysis/09-weights/solutions.md
source_hash: "9f3f0c01"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hwt-opening
1. Ở đây $n = 2$ và $p = 3$. Vậy $M$ bị chặn khi và chỉ khi $-2 < a < 4$.
2. Với $f = 1_{[1, 2]}$ vế phải là $0$. Trên $[0, 1]$ ta có $Mf \ge \frac16$, nên vế trái dương.
3. Ở phép chia cho $f_Q$. Nếu $f_Q$ có thể vô hạn, hãy lấy $f = (w + \varepsilon)^{-1/(p-1)}$ trên $Q$, là một hàm bị chặn. Khi đó $f^p w \le f$, và ta cho $\varepsilon \to 0$ sau phép chia.
:::

::: answer chk:hwt-condition
1. Vẫn là số đó. Thừa số thứ nhất được nhân với $5$, và thừa số thứ hai với $(5^{-1/(p-1)})^{p-1} = \frac15$.
2. Nó là $\frac32$, vì $p = p' = 2$. Hàm trọng này thuộc $A_1$. Như trong @ex:hwt-log-weight, cho $|a| \le b$. Trung bình trên $[a, b]$ không quá trung bình $2 (\frac b2)^{-1/2}$ trên $[0, \frac b2]$, và số này là $2 \sqrt2 \, w(b)$.
3. Trong phần ở gần. Bất đẳng thức Kolmogorov có thừa số $\frac{1}{1-s}$. Hàm $Mf_1$ chỉ thuộc $L^1$ yếu, và tích phân của nó trên $Q$ có thể vô hạn.
:::

::: answer chk:hwt-weak
1. Theo @eq:hwt-share, $\frac14 \le 4 \, \frac{w(E)}{w(Q)}$. Vậy tỉ phần ít nhất là $\frac{1}{16}$.
2. Với các hình cầu có tâm tại điểm đang xét, @thm:hmx-radon đúng cho mỗi độ đo Radon với một hằng số chỉ phụ thuộc vào $n$. Ta không có định lý như vậy cho mọi hình cầu chứa $x$, nên hằng số có thể phụ thuộc vào $w$ theo một cách nữa.
3. Với $p > 2$. Khi đó $M$ bị chặn trên $L^p(|x| \, dx)$ theo @prop:hwt-power, nên cận yếu đúng. Với $1 < p \le 2$ trung bình của $|x|^{-1/(p-1)}$ trên $[0, 1]$ là vô hạn, nên $|x|$ không thuộc $A_p$. Với $p = 1$ điều kiện @eq:hwt-a1 cũng không đúng, vì $|x|$ có cận dưới cốt yếu $0$ trên $[0, 1]$.
:::

::: answer chk:hwt-reverse-holder
1. Chỉ với $\varepsilon < 1$, vì $w^{1 + \varepsilon} = |x|^{-(1 + \varepsilon)/2}$ phải khả tích ở gần $0$.
2. Với $2^{nk}$ cận của $|Q_j \cap U_{k+1}|$ sẽ là $\frac{2^n \alpha_k}{\alpha_{k+1}} |Q_j| = |Q_j|$, và điều này không cho thông tin gì. Thương của hai độ cao phải lớn hơn $2^n$.
3. Trên $L^4(w)$ thì có, vì $A_3 \subseteq A_4$. Trên $L^{2.9}(w)$ điều này phụ thuộc vào $w$. Ta biết rằng $w \in A_q$ với một $q < 3$ nào đó, nhưng $q$ có thể lớn hơn $2.9$. Một ví dụ là $|x|^{1.95}$, hàm này chỉ thuộc $A_q$ với $q > 2.95$.
:::

::: answer chk:hwt-factors
1. Với $S = 0$ nó cho $\mathcal{R} h = h$. Với $Sh = h$ và $B = 1$ nó cho $\mathcal{R} h = \sum_k 2^{-k} h = 2h$, nên thừa số $2$ trong tính chất 2 đạt được.
2. Đó là $|x|^{1/2} = \frac{1}{|x|^{-1/2}}$, với $w_1 = 1$ và $w_2 = |x|^{-1/2}$.
3. Với $h = 0$ cũng có $g = \mathcal{R} h = 0$. Khi đó $w_1$ và $w_2$ bằng $0$, và chúng không phải là hàm trọng.
:::

::: answer chk:hwt-singular
1. Chứng minh dùng hai điều: tập $\{T^* f > \alpha\}$ mở, và mọi tích phân bị cắt tại cùng một điểm $z$ không quá $\alpha$. Hàm $Tf$ chỉ được xác định hầu khắp nơi, và $|Tf(z)| \le \alpha$ sẽ không nói gì về các tích phân bị cắt.
2. Điều kiện $A_p$ được dùng trong @thm:hwt-muckenhoupt: để có $I_N < \infty$, và cho bất đẳng thức cuối của @eq:hwt-t-by-m. Với @eq:hwt-good-lambda lớp $A_\infty$ là đủ.
3. Không. Hàm trọng $|x|$ không thuộc $A_2$, và @prop:hwt-necessary áp dụng được.
:::

::: answer chk:hwt-extrapolation
1. Đó là $W = w \cdot (\mathcal{R}' h) (\mathcal{R} k)^{-1} = w$.
2. Nếu $f = 0$ trên một tập lớn hoặc ở mọi nơi, chứng minh vẫn cần một hàm $\mathcal{R} k$ dương. Nếu không, thừa số $(\mathcal{R} k)^{1 - r}$ của $W$ là vô hạn.
3. Không. Gọi $\mathcal{F}$ là họ mọi cặp với $\lVert g \rVert_r \le \lVert f \rVert_r$. Với $p > r$ nó chứa một cặp có $f \in L^p$ và $g \notin L^p$, chẳng hạn $f = c \, 1_{[0, 1]^n}$ và $g = |x|^{-b} \, 1_{\{|x| < 1\}}$ với $\frac np < b < \frac nr$.
:::

::: answer chk:hwt-sharp
1. Các lũy thừa $\frac12$ và $2$.
2. Không. Các khoảng có cùng một độ dài có tổng độ dài $1$, nên $\sum_Q |Q| = \infty$. Nhưng các tập rời nhau $E_Q \subseteq [0, 1)$ với $|E_Q| \ge \eta |Q|$ sẽ cho $\eta \sum_Q |Q| \le 1$.
3. Trong các cận của $M_w^\tau$ và $M_v^\tau$. Theo @thm:hmx-dyadic các chuẩn của chúng không quá $p$ và $p'$ với mọi độ đo. Lý do là các hình lập phương nhị phân tối đại rời nhau.
:::

::: answer chk:hwt-computing
1. Một ô cho tích $1$. Cả hai ô cho $\frac52 \cdot \frac58 = \frac{25}{16}$, và đây là kết quả.
2. Mỗi khối ô cũ cũng là một khối ô mới, với cùng các trung bình. Vậy giá trị lớn nhất được lấy trên nhiều khối hơn.
3. Các số hạng nhỏ đi, nên $g$ gần $h$ hơn, và các tính chất 1 và 2 vẫn đúng. Nhưng tính chất 3 có thừa số $2B$, nên nó yếu đi.
:::

## Bài tập

::: solution exr:hwt-two-values
Với $p = 2$ tích là $\frac{a + b}{2} \cdot \frac12 \big( \frac1a + \frac1b \big) = \frac{(a + b)^2}{4ab}$. Với $p$ tổng quát nó là
$$ \frac{a + b}{2} \, \Big( \frac{a^{-1/(p-1)} + b^{-1/(p-1)}}{2} \Big)^{p-1} . $$
Chỉ thương $\frac ba$ là quan trọng. Nếu thương này dần tới $0$ hoặc tới $\infty$, thì tích dần tới $\infty$.
:::

::: solution exr:hwt-dual
Đặt $v = w^{1-p'}$. Vì $(1 - p')(1 - p) = 1$, ta có $v^{-1/(p'-1)} = v^{1-p} = w$. Vậy tích của các trung bình với $v$ và $p'$ là $v_Q \, (w_Q)^{p'-1} = \big( w_Q \, (v_Q)^{p-1} \big)^{p'-1}$, vì $(p-1)(p'-1) = 1$. Cận trên đúng theo $Q$ là $[w]_{A_p}^{p'-1}$. Số này hữu hạn. Hàm $v$ là một hàm trọng, vì $w_Q > 0$ và do đó $v_Q < \infty$.

Với $w = |x|$ và $p = 3$ ta có $p' = \frac32$ và $v = |x|^{-1/2}$. Các trung bình trên $[0, 1]$ là $\frac12$ và $2$. Hai tích là $\frac12 \cdot 2^2 = 2$ và $2 \cdot (\frac12)^{1/2} = \sqrt2 = 2^{p'-1}$.
:::

::: solution exr:hwt-constant
Bất đẳng thức Cauchy-Schwarz cho $1 = w^{1/2} w^{-1/2}$ cho $1 \le w_Q \, (\frac1w)_Q$ với mỗi hình lập phương $Q$, ở đó trung bình thứ hai có thể vô hạn. Vậy $[w]_{A_2} \ge 1$. Cho $[w]_{A_2} = 1$. Khi đó đẳng thức xảy ra với mỗi hình lập phương, và $w^{1/2}$ là một bội hằng số của $w^{-1/2}$ hầu khắp nơi trên $Q$. Vậy $w$ là hằng số hầu khắp nơi trên $Q$. Với các hình lập phương $[-i, i]^n$, $i = 1, 2, \dots$, các hằng số này trùng nhau, nên $w$ là hằng số hầu khắp nơi.
:::

::: solution exr:hwt-dilation
Tập $\{rx : x \in Q\}$ là một hình lập phương. Phép thế $y = rx$ cho thấy các trung bình của $W$ và $W^{-1/(p-1)}$ trên $Q$ là các trung bình của $w$ và $w^{-1/(p-1)}$ trên hình lập phương này. Nếu $Q$ chạy qua mọi hình lập phương, thì hình lập phương này cũng vậy. Do đó $[W]_{A_p} = [w]_{A_p}$.
:::

::: solution exr:hwt-power
*Điều kiện cần, $a \le -n$.* Cho $f$ là hàm chỉ thị của $\{1 < |x| < 2\}$. Khi đó $\int |f|^p \, |x|^a \, dx < \infty$. Với $|x| < 1$ hình cầu $B_3(x)$ chứa $\{1 < |y| < 2\}$, nên $Mf(x) \ge c > 0$. Vì $\int_{|x| < 1} |x|^a \, dx = \infty$, hàm $Mf$ không thuộc $L^p(|x|^a \, dx)$.

*Điều kiện cần, $a \ge n(p - 1)$.* Cho $f(x) = \frac{1}{|x|^n \log(1/|x|)}$ với $|x| < \frac12$ và $f = 0$ ở nơi khác. Với $|x| < \frac12$ ta có $|x|^a \le |x|^{n(p-1)}$. Trong tọa độ cực
$$ \int f^p \, |x|^a \, dx \le n \omega_n \int_0^{1/2} \frac{dr}{r \log^p (1/r)} = \frac{n \omega_n}{(p-1) (\log 2)^{p-1}} , \qquad \int f \, dx = n \omega_n \int_0^{1/2} \frac{dr}{r \log(1/r)} = \infty . $$
Vậy $f \in L^p(|x|^a \, dx)$ và $Mf = \infty$ ở mọi nơi.

*Các lũy thừa thuộc $A_1$.* Cho $0 \le b < n$ và $u = |x|^{-b}$, là một hàm khả tích địa phương. Cho $Q$ là một hình lập phương có đường kính $d = \sqrt n \, \ell(Q)$, và cho $x \in Q$, $x \ne 0$. Nếu $|y| \ge d$ với mọi $y \in Q$, thì $|x| \le |y| + d \le 2 |y|$ và $u(y) \le 2^b u(x)$ với các $y$ này. Vậy $u_Q \le 2^b u(x)$. Trong trường hợp còn lại $Q$ nằm trong hình cầu $\{|y| < 2d\}$. Khi đó $u(x) \ge (2d)^{-b}$, và
$$ u_Q \le \frac{1}{\ell(Q)^n} \int_{|y| < 2d} |y|^{-b} \, dy = \frac{n \omega_n}{n - b} \cdot \frac{(2d)^{n-b}}{\ell(Q)^n} \le \frac{n \omega_n (2 \sqrt n)^n}{n - b} \, u(x) . $$
Vậy $u \in A_1$, và $[u]_{A_1}$ không quá số lớn hơn trong hai số $2^b$ và hằng số cuối.

*Điều kiện đủ.* Cho $-n < a < n(p-1)$. Theo @ex:hwt-factor-power, $|x|^a = w_1 w_2^{1-p}$, trong đó một thừa số là $1$ và thừa số kia là một lũy thừa $|x|^{-b}$ với $0 \le b < n$. Cả hai thuộc $A_1$, và do đó $|x|^a \in A_p$ theo @eq:hwt-jones. Khi đó @thm:hwt-muckenhoupt cho cận của $M$.
:::

::: solution exr:hwt-nested
Đặt $\theta = \frac{q-1}{p-1} > 1$ và $u = w^{-1/(q-1)}$. Khi đó $u^\theta = w^{-1/(p-1)}$. Theo bất đẳng thức Jensen $(u_Q)^\theta \le (u^\theta)_Q$. Ta nâng lên lũy thừa $p - 1$, và được $(u_Q)^{q-1} \le \big( (w^{-1/(p-1)})_Q \big)^{p-1}$. Nhân với $w_Q$ và lấy cận trên đúng theo $Q$.

Theo @prop:hwt-power và @thm:hwt-muckenhoupt, $|x|^{1/2}$ thuộc $A_q$ với $\frac12 < q - 1$, tức là với $q > \frac32$. Với $1 < q \le \frac32$ thì không.
:::

::: solution exr:hwt-doubling
Dùng @eq:hwt-share cho tập $E = Q$ trong hình lập phương $rQ$. Vì $\frac{|Q|}{|rQ|} = r^{-n}$, ta được $r^{-np} \le [w]_{A_p} \, \frac{w(Q)}{w(rQ)}$. Đây là khẳng định thứ nhất.

Cho $Q$ là một hình lập phương. Hình lập phương $3Q$ chứa một ảnh tịnh tiến $Q'$ của $Q$ rời với $Q$, sai khác một tập có độ đo không. Theo @eq:hwt-share $w(Q') \ge c \, w(3Q)$ với $c = \frac{3^{-np}}{[w]_{A_p}}$, và $0 < c < 1$. Vậy $w(3Q) \ge w(Q) + w(Q') \ge w(Q) + c \, w(3Q)$, và $w(3Q) \ge \frac{w(Q)}{1 - c}$. Bằng quy nạp $w(3^k Q) \ge (1 - c)^{-k} \, w(Q)$, và số này dần tới $\infty$.
:::

::: solution exr:hwt-jump-general
Cho tỉ phần $\theta$ của một khoảng nằm trong $x > 0$. Nếu $0 < \theta < 1$, thì trung bình là $1 - \theta + \theta t$ và cận dưới cốt yếu là $1$. Khi $\theta \to 1$ thương dần tới $t$, và nó không bao giờ vượt $t$. Nếu $\theta = 0$ hoặc $\theta = 1$, thương là $1$. Vậy $[w]_{A_1} = t$.

Vì $[w]_{A_p} \le [w]_{A_1}$, cận trên suy ra từ đó. Để có cận dưới, lấy $\theta = \frac12$. Trung bình của $w$ ít nhất là $\frac t2$. Hàm $w^{-1/(p-1)}$ là $1$ trên một nửa, nên trung bình của nó ít nhất là $\frac12$. Tích ít nhất là $\frac t2 \cdot 2^{-(p-1)} = 2^{-p} \, t$.
:::

::: solution exr:hwt-small-power
Vì $0 < s < 1$, bất đẳng thức Jensen cho hàm lõm $y^s$ cho $(w^s)_Q \le (w_Q)^s$. Với $v = w^{-1/(p-1)}$ nó cho $(v^s)_Q \le (v_Q)^s$. Ở đây $v^s = (w^s)^{-1/(p-1)}$. Vậy
$$ (w^s)_Q \, \big( (v^s)_Q \big)^{p-1} \le \big( w_Q \, (v_Q)^{p-1} \big)^s \le [w]_{A_p}^s . $$
Hàm $w^s$ dương hầu khắp nơi, và bất đẳng thức thứ nhất cho thấy nó khả tích địa phương. Vậy nó là một hàm trọng.
:::

::: solution exr:hwt-log
*Phần 1.* Đặt $b = \log w$. Vì $|b| \le w + \frac1w$, hàm $b$ khả tích địa phương. Theo bất đẳng thức Jensen cho hàm mũ, ta có $e^{b_Q} \le w_Q$ và $e^{-b_Q} \le (\frac1w)_Q$. Vậy
$$ (e^{b - b_Q})_Q = w_Q \, e^{-b_Q} \le w_Q \Big( \frac1w \Big)_Q \le [w]_{A_2} , \qquad (e^{b_Q - b})_Q = \Big( \frac1w \Big)_Q e^{b_Q} \le [w]_{A_2} . $$
Vì $e^{|y|} \le e^y + e^{-y}$, trung bình của $e^{|b - b_Q|}$ trên $Q$ không quá $2 [w]_{A_2}$. Lại theo bất đẳng thức Jensen, $\exp \big( \frac{1}{|Q|} \int_Q |b - b_Q| \, dx \big) \le 2 [w]_{A_2}$. Lấy lôgarit rồi lấy cận trên đúng theo $Q$.

*Phần 2.* Nếu $\lVert b \rVert_{\mathrm{BMO}} = 0$, thì $b$ là hằng số hầu khắp nơi, và $[e^{cb}]_{A_2} = 1$. Trong trường hợp còn lại @eq:hbm-exponential áp dụng được. Các trung bình của $e^{c(b - b_Q)}$ và $e^{-c(b - b_Q)}$ trên $Q$ đều không quá $1 + \frac{ea}{1-a}$. Trong tích của các trung bình của $e^{cb}$ và $e^{-cb}$ các thừa số $e^{c b_Q}$ và $e^{-c b_Q}$ triệt tiêu nhau. Vậy tích này không quá $\big( 1 + \frac{ea}{1-a} \big)^2$.
:::

::: solution exr:hwt-necessary
Cho $I$ và $J$ là các khoảng kề nhau có độ dài $\ell$, và cho $f \ge 0$ bị chặn với $f = 0$ ở ngoài $I$. Với hầu hết mọi $x \in J$ ta có $Hf(x) = \frac1\pi \int_I \frac{f(y)}{x - y} \, dy$. Số $x - y$ có cùng một dấu với mọi $y \in I$, và $|x - y| \le 2 \ell$. Vậy
$$ |Hf(x)| \ge \frac{1}{2 \pi \ell} \int_I f \, dy = \frac{f_I}{2\pi} \qquad \text{với hầu hết mọi } x \in J . $$
Giả thiết cho
$$ (f_I)^p \, w(J) \le (2\pi B)^p \int_I f^p \, w \, dx . $$
Với $f = 1_I$ đây là $w(J) \le (2\pi B)^p \, w(I)$. Ta đổi chỗ $I$ và $J$ và được $w(I) \le (2\pi B)^p \, w(J)$.

Bây giờ cho $\varepsilon > 0$ và $f = (w + \varepsilon)^{-1/(p-1)} 1_I$. Hàm này bị chặn, và $f^p w \le f$. Vậy bất đẳng thức từ giả thiết cho $(f_I)^p \, w(J) \le (2\pi B)^p \, \ell f_I$. Ta chia cho $\ell f_I$, và $\varepsilon \to 0$ cho $w_J \, (v_I)^{p-1} \le (2\pi B)^p$ với $v = w^{-1/(p-1)}$. Vì $w_I \le (2\pi B)^p \, w_J$, ta có $w_I \, (v_I)^{p-1} \le (2\pi B)^{2p}$. Khoảng $I$ là tùy ý.
:::

::: solution exr:hwt-riesz
Cho $j = 1$; với các $j$ khác hãy đổi chỗ các tọa độ. Cho $f(x) = \frac{1}{|x|^n \log (1/|x|)}$ với $|x| < \frac12$ và $f = 0$ ở nơi khác. Theo lời giải của @exr:hwt-power, $f \in L^p(w)$ và $\int f \, dx = \infty$. Với $i \ge 3$ đặt $f_i = f$ ở nơi $|x| > \frac1i$, và $f_i = 0$ ở nơi khác. Các hàm này bị chặn và có giá compact. Ngoài ra $\lVert f_i \rVert_{L^p(w)} \le \lVert f \rVert_{L^p(w)}$ và $\lVert f_i \rVert_1 \to \infty$.

Đặt $G = \{x : 2 < |x| < 3, \ x_1 > \frac12 |x|\}$. Với $x \in G$ và $|y| < \frac12$ ta có $x_1 - y_1 \ge 1 - \frac12 = \frac12$ và $|x - y| \le 4$. Vậy
$$ R_1 f_i(x) = c_n \int \frac{x_1 - y_1}{|x - y|^{n+1}} \, f_i(y) \, dy \ge \frac{c_n}{2 \cdot 4^{n+1}} \, \lVert f_i \rVert_1 \qquad (x \in G) . $$
Do đó $\lVert R_1 f_i \rVert_{L^p(w)} \ge \frac{c_n}{2 \cdot 4^{n+1}} \, w(G)^{1/p} \, \lVert f_i \rVert_1 \to \infty$. Các chuẩn của $f_i$ vẫn bị chặn, nên không có hằng số $C$ nào.
:::

::: solution exr:hwt-fefferman-stein
Theo @thm:hwt-buckley các toán tử $T_j = M$ thỏa mãn giả thiết của @cor:hwt-vector với $\varphi(t) = C t$. Hàm trọng $w = 1$ thuộc $A_p$ với $[w]_{A_p} = 1$. Vậy @eq:hlp-fefferman-stein đúng với mọi dãy các hàm bị chặn có giá compact.

Bây giờ cho các hàm $f_j$ đo được. Vì $M f_j$ chỉ phụ thuộc vào $|f_j|$, cho $f_j \ge 0$. Đặt $f_{j,i} = \min(f_j, i)$ với $|x| \le i$, và $f_{j,i} = 0$ ở nơi khác. Khi $i \to \infty$ các hàm này tăng tới $f_j$. Theo định lý hội tụ đơn điệu các trung bình của chúng trên mỗi hình cầu tăng tới trung bình của $f_j$. Vậy $M f_{j,i}$ tăng tới $M f_j$ tại mỗi điểm. Với mỗi $i$ bất đẳng thức đúng với các hàm $f_{j,i}$, và vế phải của nó không quá vế phải với $f_j$. Định lý hội tụ đơn điệu ở vế trái cho bất đẳng thức với các $f_j$.
:::

::: solution exr:hwt-sharp-exponent
Cho $0 < \delta < 1$. Ta có $w = 1 \cdot u^{1-p}$ với $u = |x|^{-(1-\delta)}$. Theo lời giải của @exr:hwt-power với $n = 1$ và $b = 1 - \delta$, $[u]_{A_1} \le \frac4\delta$. Vậy $[w]_{A_p} \le \big( \frac4\delta \big)^{p-1}$ theo @eq:hwt-jones.

Trên $(0, 1)$ ta có $f^p w = x^{(\delta - 1) p + (1 - \delta)(p-1)} = x^{\delta - 1}$. Vậy $\lVert f \rVert_{L^p(w)}^p = \frac1\delta < \infty$. Với $0 < x < 1$ hình cầu $(0, 2x)$ có tâm $x$ cho
$$ Mf(x) \ge \frac{1}{2x} \int_0^x y^{\delta - 1} \, dy = \frac{x^{\delta - 1}}{2 \delta} = \frac{f(x)}{2 \delta} . $$
Do đó $\lVert Mf \rVert_{L^p(w)} \ge \frac{1}{2\delta} \lVert f \rVert_{L^p(w)}$. Vì $[w]_{A_p} \ge 1$, ta có thể giả sử $s \ge 0$. Cận đã giả sử nói rằng $\frac{1}{2 \delta} \le C \big( \frac4\delta \big)^{s(p-1)}$ với mọi $\delta$ nhỏ. Vậy $s(p-1) \ge 1$.
:::

::: solution exr:hwt-rubio-de-francia
*Phần 1, từ hàm trọng sang dãy.* Đặt $F = (\sum_j |f_j|^2)^{1/2}$ và $G = (\sum_j |T_j f_j|^2)^{1/2}$. Vì $s$ là số mũ liên hợp của $\frac p2$, $\lVert G \rVert_p^2 = \lVert G^2 \rVert_{p/2}$ là cận trên đúng của $\int G^2 u \, dx$ theo $u \ge 0$ với $\lVert u \rVert_s = 1$. Với hàm $U$ ứng với $u$ ta có
$$ \int G^2 \, u \, dx = \sum_j \int |T_j f_j|^2 \, u \, dx \le B^2 \sum_j \int |f_j|^2 \, U \, dx = B^2 \int F^2 \, U \, dx \le B^2 \, \lVert F \rVert_p^2 . $$

*Phần 1, từ dãy sang hàm trọng.* Cho $u \ge 0$ với $\lVert u \rVert_s = 1$. Với các hàm $u \ne 0$ khác, kết quả suy ra nhờ một thừa số, và với $u = 0$ ta lấy $U = 0$. Tập $E = \{U \in L^s : U \ge 0, \ \lVert U \rVert_s \le 1\}$ lồi và đóng theo chuẩn, nên nó đóng yếu. Nó nằm trong hình cầu đơn vị của $L^s$, và hình cầu này compact yếu theo @prop:refl-ellp và @thm:wtop-reflexive-ball. Vậy $E$ compact yếu. Với $T \in \mathcal{T}$ và $f \in L^p$ hàm
$$ \Lambda_{T, f}(U) = \int |Tf|^2 \, u \, dx - B^2 \int |f|^2 \, U \, dx $$
liên tục yếu trên $E$, vì $|f|^2 \in L^{p/2}$. Ta tìm một $U \in E$ với $\Lambda_{T, f}(U) \le 0$ với mọi $T$ và $f$. Các tập $\{U \in E : \Lambda_{T, f}(U) \le 0\}$ đóng yếu. Nhờ tính compact, chỉ cần tìm $U$ cho hữu hạn cặp $(T_1, f_1), \dots, (T_N, f_N)$.

Giả sử không có $U$ như vậy cho các cặp này. Đặt $\Lambda = (\Lambda_{T_1, f_1}, \dots, \Lambda_{T_N, f_N})$. Tập $\Lambda(E) \subset \mathbb{R}^N$ compact, và nó lồi, vì mỗi thành phần là affine. Nó không cắt tập lồi đóng $(-\infty, 0]^N$. Theo @thm:hahn-separation-strict có $\lambda \in \mathbb{R}^N$ với
$$ \sup \Big\{ \sum_j \lambda_j y_j : y \in (-\infty, 0]^N \Big\} < \min_{U \in E} \sum_j \lambda_j \Lambda_{T_j, f_j}(U) . $$
Cận trên đúng hữu hạn, nên mọi $\lambda_j \ge 0$, và cận trên đúng là $0$. Đặt $g_j = \lambda_j^{1/2} f_j$, $F = (\sum_j |g_j|^2)^{1/2}$ và $G = (\sum_j |T_j g_j|^2)^{1/2}$. Vì $|T_j g_j|^2 = \lambda_j |T_j f_j|^2$, ta được
$$ \int G^2 \, u \, dx > B^2 \int F^2 \, U \, dx \qquad \text{với mọi } U \in E . $$
Chọn $U \in E$ với $\int F^2 U \, dx = \lVert F^2 \rVert_{p/2}$. Với $F \ne 0$ đây là một bội của $F^{p-2}$, và với $F = 0$ lấy $U = 0$. Khi đó $\lVert G^2 \rVert_{p/2} \ge \int G^2 u \, dx > B^2 \lVert F^2 \rVert_{p/2}$. Điều này mâu thuẫn với khẳng định thứ nhất.

*Phần 2.* Đặt $u_0 = u$, và gọi $u_{k+1}$ là hàm $U$ ứng với $u_k$. Khi đó $\lVert u_k \rVert_s \le \lVert u \rVert_s$. Đặt $W = \sum_{k \ge 0} 2^{-k} u_k$. Vậy $W \ge u$ và $\lVert W \rVert_s \le 2 \lVert u \rVert_s$. Theo định lý hội tụ đơn điệu
$$ \int |Tf|^2 \, W \, dx = \sum_{k=0}^\infty 2^{-k} \int |Tf|^2 \, u_k \, dx \le B^2 \sum_{k=0}^\infty 2^{-k} \int |f|^2 \, u_{k+1} \, dx \le 2 B^2 \int |f|^2 \, W \, dx . $$
Cho $\mathcal{T} = \{H\}$, và giả sử cận với các dãy đúng trên $L^p(\mathbb{R})$. Nếu $u > 0$, thì $W$ là một hàm trọng, vì $L^s \subset L^1_{\mathrm{loc}}$. Theo @prop:hwt-necessary, $W \in A_2$. Vậy mỗi $u > 0$ trong $L^s$ có một hàm trội thuộc $A_2$ với chuẩn không quá $2 \lVert u \rVert_s$, và $[W]_{A_2}$ có một cận chỉ phụ thuộc vào $B$.

Bài báo [@rubiodefrancia1984] xây dựng lý thuyết về các thừa số và về ngoại suy trên những sự tương đương như vậy. Bước chuyển sang $L^p(w)$ với mọi $p$ và mọi $w \in A_p$ nằm trong bài, theo phương pháp ngắn hơn của @thm:hwt-extrapolation.
:::

::: solution exr:hwt-a2-theorem
*Phần 1.* Với $k \in \mathbb{Z}$ đặt $\alpha_k = 2^{(n+1)k}$, và gọi $U_k$ là hợp của các hình lập phương nhị phân tối đại $Q$ với $f_Q > \alpha_k$. Chúng tồn tại, vì $f_Q \le \frac{\lVert f \rVert_1}{|Q|}$ nhỏ với các hình lập phương lớn. Chúng thỏa mãn $\alpha_k < f_Q \le 2^n \alpha_k < \alpha_{k+1}$ như trong @eq:hwt-stopping. Vậy một hình lập phương được chọn cho nhiều nhất một $k$. Gọi $\mathcal{S}$ là họ tất cả các hình lập phương này. Với một hình lập phương $Q$ của $U_k$ đặt $E_Q = Q \setminus U_{k+1}$. Như trong chứng minh của @thm:hwt-reverse-holder, với $f$ thay cho $w$, $|Q \cap U_{k+1}| \le \frac12 |Q|$. Vậy $|E_Q| \ge \frac12 |Q|$. Các hình lập phương của cùng một $U_k$ rời nhau, và $E_Q \subseteq U_k \setminus U_{k+1}$. Vậy mọi tập $E_Q$ rời nhau, và $\mathcal{S}$ là họ thưa.

Cho $M_d f(x) > 0$. Số này hữu hạn, vì $f$ bị chặn. Chọn $k$ với $\alpha_k < M_d f(x) \le \alpha_{k+1}$. Khi đó $x$ nằm trong một hình lập phương $Q$ của $U_k$, và $M_d f(x) \le \alpha_{k+1} = 2^{n+1} \alpha_k < 2^{n+1} f_Q \le 2^{n+1} \mathcal{A}_{\mathcal{S}} f(x)$.

*Phần 2.* Cho $f$ bị chặn có giá compact. Theo @thm:hwt-sparse, áp dụng cho $|f|$, mỗi chuẩn ở vế phải của @eq:hwt-domination không quá $\frac4\eta [w]_{A_2} \lVert f \rVert_{L^2(w)}$. Điều này cho @eq:hwt-a2-theorem với các $f$ này. Chúng trù mật trong $L^2(w)$, và thác triển trong @thm:hwt-singular có cùng cận. Bất đẳng thức @eq:hwt-domination là phần mà ta trích dẫn. Chứng minh của nó trong [@lerner2013] trước hết chặn $Tf$ bằng các dao độ trên các hình lập phương của một họ thưa.

*Phần 3.* Lấy $w = |x|^{1 - \delta}$ và $f = |x|^{\delta - 1} 1_{[0, 1]}$ như trong @exr:hwt-sharp-exponent với $p = 2$. Khi đó $[w]_{A_2} \le \frac4\delta$ và $f \in L^2(w)$. Với $0 < x < 1$ và $0 < y < x$ ta có $x + y < 2x$, và do đó
$$ |Hf(-x)| = \frac1\pi \int_0^1 \frac{y^{\delta - 1}}{x + y} \, dy \ge \frac{1}{2 \pi x} \int_0^x y^{\delta - 1} \, dy = \frac{x^{\delta - 1}}{2 \pi \delta} . $$
Vì $w$ chẵn, $\lVert Hf \rVert_{L^2(w)} \ge \frac{1}{2 \pi \delta} \lVert f \rVert_{L^2(w)}$. Các hàm bị cắt $\min(f, i)$ bị chặn, và ảnh của chúng tại $-x$ tăng tới $Hf(-x)$, không kể dấu. Vì $[w]_{A_2} \ge 1$, ta có thể giả sử $s \ge 0$. Vậy cận với các hàm bị chặn cho $\frac{1}{2 \pi \delta} \le C \big( \frac4\delta \big)^s$ với mọi $\delta$ nhỏ. Do đó $s \ge 1$.
:::

::: solution exr:hwt-compute-hilbert
Đặt $y_i = w_i^{1/2} x_i$. Khi đó chuẩn này là chuẩn của ma trận $\frac1\pi w_i^{1/2} \frac{1}{i - j} w_j^{-1/2}$ trên $\ell^2$, với $0$ trên đường chéo. Phương pháp lũy thừa cho tích của ma trận với chuyển vị của nó cho các cận dưới sau $40$ bước (`HilbertNorm`):

| $a$ | $\frac{1}{1 - a^2}$ | $N = 100$ | $N = 200$ | $N = 400$ |
|---|---|---|---|---|
| $0$ | $1$ | $0.984$ | $0.990$ | $0.993$ |
| $\pm 0.5$ | $1.333$ | $1.456$ | $1.533$ | $1.602$ |
| $0.8$ | $2.778$ | $1.935$ | $2.103$ | $2.263$ |
| $0.9$ | $5.263$ | $2.144$ | $2.359$ | $2.569$ |

Các giá trị với $a$ và $-a$ là như nhau. Ma trận với $-a$ là chuyển vị của ma trận với $a$ nhân với $-1$.

Với $a = 0.9$ mỗi lần gấp đôi $N$ cộng thêm khoảng $0.21$, nên các số này còn xa chuẩn. Trên đường thẳng $H$ ánh xạ $|x|^{-b}$ với $b = \frac{1 + a}{2}$ thành một bội của $\operatorname{sgn}(x) \, |x|^{-b}$ với thừa số $\tan \frac{\pi b}{2}$. Tích phân của $|x|^{-2b} |x|^a = \frac{1}{|x|}$ phân kỳ như một lôgarit. Vậy ta phải cắt hàm này, và một bảng với $N$ ô ở mỗi phía chỉ thấy khoảng $\log N$ của nó. Điều này gợi ý rằng chuẩn với $a = 0.9$ ít nhất là $\tan \frac{\pi \cdot 0.95}{2} = 12.7$. Số này gấp $2.4$ lần $\frac{1}{1 - a^2}$, đúng như định lý $A_2$ cho phép.
:::

::: solution exr:hwt-lean
Tổng kép $\sum_{i,j} \frac{(w_i - w_j)^2}{w_i w_j}$ là $2 \big( \sum_i w_i \big) \big( \sum_i \frac{1}{w_i} \big) - 2n^2$, vì mỗi số hạng là $\frac{w_i}{w_j} + \frac{w_j}{w_i} - 2$. Các số hạng của nó $\ge 0$, và tổng là $0$ khi và chỉ khi mọi $w_i$ bằng nhau.

```lean
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic

theorem one_le_mean_mul_mean_inv {ι : Type*} {s : Finset ι} (hs : s.Nonempty)
    {w : ι → ℝ} (hw : ∀ i ∈ s, 0 < w i) :
    1 ≤ (∑ i ∈ s, w i) / s.card * ((∑ i ∈ s, (w i)⁻¹) / s.card) ∧
    ((∑ i ∈ s, w i) / s.card * ((∑ i ∈ s, (w i)⁻¹) / s.card) = 1 ↔
      ∀ i ∈ s, ∀ j ∈ s, w i = w j) := by
  have key : ∑ i ∈ s, ∑ j ∈ s, (w i - w j) ^ 2 / (w i * w j) =
      2 * ((∑ i ∈ s, w i) * ∑ i ∈ s, (w i)⁻¹) - 2 * (s.card * s.card) := by
    have h1 : ∀ i ∈ s, ∀ j ∈ s, (w i - w j) ^ 2 / (w i * w j) =
        w i * (w j)⁻¹ + (w i)⁻¹ * w j - 2 := by
      intro i hi j hj
      have := (hw i hi).ne'
      have := (hw j hj).ne'
      field_simp
      ring
    rw [Finset.sum_congr rfl fun i hi => Finset.sum_congr rfl (h1 i hi)]
    simp only [Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum,
      ← Finset.sum_mul, Finset.sum_const, nsmul_eq_mul]
    ring
  have h0 : ∀ i ∈ s, ∀ j ∈ s, 0 ≤ (w i - w j) ^ 2 / (w i * w j) := fun i hi j hj =>
    div_nonneg (sq_nonneg _) (mul_pos (hw i hi) (hw j hj)).le
  have hn : (0 : ℝ) < s.card := by exact_mod_cast hs.card_pos
  have hS := Finset.sum_nonneg fun i hi => Finset.sum_nonneg (h0 i hi)
  rw [div_mul_div_comm, one_le_div (mul_pos hn hn), div_eq_one_iff_eq (mul_pos hn hn).ne']
  refine ⟨by linarith, fun h i hi j hj => ?_, fun h => ?_⟩
  · have h2 := (Finset.sum_eq_zero_iff_of_nonneg fun i hi =>
      Finset.sum_nonneg (h0 i hi)).1 (by linarith) i hi
    have h3 := (Finset.sum_eq_zero_iff_of_nonneg (h0 i hi)).1 h2 j hj
    have h4 := (div_eq_zero_iff.1 h3).resolve_right (mul_pos (hw i hi) (hw j hj)).ne'
    linarith [pow_eq_zero_iff two_ne_zero |>.1 h4]
  · have h2 : ∑ i ∈ s, ∑ j ∈ s, (w i - w j) ^ 2 / (w i * w j) = 0 :=
      Finset.sum_eq_zero fun i hi => Finset.sum_eq_zero fun j hj => by simp [h i hi j hj]
    linarith
```

Đoạn mã đã được kiểm tra bằng Lean 4.36.0 và Mathlib.
:::

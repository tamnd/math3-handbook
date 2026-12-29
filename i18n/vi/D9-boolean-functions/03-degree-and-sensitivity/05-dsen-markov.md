---
title: "Một biến và bất đẳng thức của anh em Markov"
source: content/D9-boolean-functions/03-degree-and-sensitivity/05-dsen-markov.md
source_hash: "26bcbf4a"
translator: agent
reviewed_by: ""
---

Lấy $\mathrm{OR}_n$ và tính trung bình của nó trên mỗi lớp của hình lập phương, tức là tập các điểm có đúng $k$ tọa độ bằng $-1$. Lớp $k = 0$ là điểm $(1, \dots, 1)$ với giá trị $1$, và mọi lớp khác có giá trị $-1$. Giả sử một đa thức thực $P$ có $n + 1$ giá trị này tại $k = 0, 1, \dots, n$. Khi đó $P + 1$ có $n$ nghiệm $1, \dots, n$ và giá trị $2$ tại $0$, nên $P$ có bậc ít nhất bằng $n$. Bổ đề dưới đây chỉ ra rằng $\deg P \le \deg \mathrm{OR}_n$ với một cách chọn $P$ thích hợp. Vậy $\deg \mathrm{OR}_n \ge n$, và không hàm nào của $n$ bit có bậc lớn hơn, nên $\deg \mathrm{OR}_n = n$. Ở đây ta cũng có $s = \mathrm{bs} = n$, theo @sec:dsen-sensitivity.

Với một hàm $f$ tổng quát, đa thức không nhất thiết có nhiều nghiệm như vậy. Thay vào đó, ta dùng độ dốc của nó. Một đa thức bậc thấp nằm giữa $-1$ và $1$ trên một khoảng thì không thể quá dốc, và anh em Markov đã cho điều này một dạng chính xác.

## Trung bình trên các lớp

Với $y \in \{-1, 1\}^b$, gọi $|y|$ là số tọa độ bằng $-1$ của $y$.

::: lemma lem:dsen-symmetrization (Trung bình trên các lớp là một đa thức) {lean="none: planned for Math3/D9/Ch03Sensitivity.lean, which is not written yet"}
Cho $g \colon \{-1, 1\}^b \to \mathbb{R}$ có bậc không quá $d$. Khi đó có một đa thức thực $P$ bậc không quá $d$ sao cho, với $k = 0, 1, \dots, b$, số $P(k)$ là trung bình của $g(y)$ trên $\binom{b}{k}$ điểm có $|y| = k$.
:::

::: proof
Trung bình trên một lớp là tuyến tính theo $g$, nên chỉ cần xét một đặc trưng $\chi_T$ với $|T| = t \le d$. Đặt $w_i = \frac{1}{2}(1 - y_i)$, số này bằng $1$ khi $y_i = -1$. Khi đó $y_i = 1 - 2 w_i$, và

$$ \chi_T(y) = \prod_{i \in T} (1 - 2 w_i) = \sum_{U \subseteq T} (-2)^{|U|} \prod_{i \in U} w_i . $$

Tích $\prod_{i \in U} w_i$ bằng $1$ khi và chỉ khi mọi tọa độ trong $U$ đều bằng $-1$. Trong lớp $k$, tỉ lệ của các điểm như vậy là $\binom{b - u}{k - u} / \binom{b}{k}$ với $u = |U|$, tức là

$$ \frac{k (k - 1) \cdots (k - u + 1)}{b (b - 1) \cdots (b - u + 1)} . $$

Đây là một đa thức theo $k$ bậc $u$, và nó cũng đúng với $k < u$, khi cả hai vế bằng $0$. Vậy trung bình của $\chi_T$ trên lớp $k$ là một đa thức theo $k$ bậc không quá $t \le d$.
:::

## Bất đẳng thức của anh em Markov

::: theorem thm:dsen-markov (Bất đẳng thức của anh em Markov) {lean="none: planned for Math3/D9/Ch03Sensitivity.lean; Mathlib has Polynomial.Chebyshev.eval_iterate_derivative_le_of_forall_abs_le_one, which bounds the derivatives at points x with 1 <= x"}
Cho $p$ là một đa thức thực bậc không quá $d$ thỏa mãn $|p(x)| \le 1$ với mọi $x \in [-1, 1]$. Khi đó $|p'(x)| \le d^2$ với mọi $x \in [-1, 1]$.
:::

Đa thức Chebyshev $T_d$ là đa thức có $T_d(\cos \theta) = \cos d\theta$. Nó tồn tại, vì $T_0 = 1$, $T_1 = x$ và $T_{d+1} = 2x T_d - T_{d-1}$, theo $\cos(d+1)\theta + \cos(d-1)\theta = 2 \cos \theta \cos d\theta$. Với $d \ge 1$, nó có hệ số cao nhất $2^{d-1}$. Nó nằm giữa $-1$ và $1$ trên $[-1, 1]$, và @fig:dsen-markov cho thấy $T_5$ đạt độ dốc $25$ tại $x = 1$. Bước 4 của chứng minh chỉ ra $T_d'(1) = d^2$ với mọi $d \ge 1$, nên cận này là chặt.

::: figure fig:dsen-markov {fig=d9-dsen-markov width=0.7}
Đa thức Chebyshev $T_5(x) = 16x^5 - 20x^3 + 5x$ trên $[-1, 1]$, với dải $-1 \le y \le 1$ được tô màu. Nó chạm các biên của dải sáu lần. Đoạn thẳng ngắn tại $x = 1$ là tiếp tuyến của nó, với độ dốc $T_5'(1) = 25 = 5^2$.
:::

::: proof
Kế hoạch: trước hết chứng minh một cận cho một đa thức lượng giác bằng cách đếm các không điểm của nó. Đặt $x = \cos \theta$; ta được $\sqrt{1 - x^2} \, |p'(x)| \le d$, cận này tốt khi $x$ xa $\pm 1$. Gần $\pm 1$, ta viết $p'$ bằng phép nội suy tại các không điểm của $T_d$.

Một *đa thức lượng giác* bậc không quá $d$ là $t(\theta) = a_0 + \sum_{k=1}^d (a_k \cos k\theta + b_k \sin k\theta)$ với các hệ số thực. Đạo hàm của nó cũng là một đa thức lượng giác bậc không quá $d$.

*Bước 1: các không điểm.* Một $t$ khác không có không quá $2d$ không điểm trong mỗi khoảng $[\alpha, \alpha + 2\pi)$. Đặt $z = e^{i\theta}$. Khi đó $\cos k\theta = \frac{1}{2}(z^k + z^{-k})$ và $\sin k\theta = \frac{1}{2i}(z^k - z^{-k})$, nên $t(\theta) = z^{-d} Q(z)$ với một đa thức $Q$ bậc không quá $2d$. Nếu $Q = 0$ thì $t = 0$; vậy $Q \ne 0$, và $Q$ có không quá $2d$ nghiệm. Các $\theta$ khác nhau trong khoảng cho các $z$ khác nhau.

*Bước 2: bất đẳng thức Bernstein.* Nếu $|t| \le 1$ tại mọi điểm thì $|t'| \le d$ tại mọi điểm. Với $d = 0$, $t$ là hàm hằng và $t' = 0$, nên cho $d \ge 1$. Giả sử $|t'(\tau)| > d$ tại một điểm $\tau$ nào đó. Nhân $t$ với một số $\lambda < 1$ gần $1$, và với $-1$ nếu cần. Bây giờ $|t| < 1$ tại mọi điểm và $t'(\tau) > d$. Vì $|t(\tau)| < 1$, ta có thể chọn $\alpha$ với $d(\tau - \alpha) = -\arccos t(\tau)$, và đặt $S(\theta) = \cos d(\theta - \alpha)$. Khi đó $S(\tau) = t(\tau)$ và $S'(\tau) = d \sqrt{1 - t(\tau)^2} \le d < t'(\tau)$.

Đặt $R = S - t$, một đa thức lượng giác bậc không quá $d$ với $R(\tau) = 0$ và $R'(\tau) < 0$. Vì $S$ không đổi khi $\alpha$ dịch đi $2\pi/d$, ta có thể giả sử $\alpha < \tau < \alpha + 2\pi$. Khi đó $d(\tau - \alpha)$ nằm trong $(j\pi, (j+1)\pi)$ với một $j$ lẻ, vì sin của nó âm. Nó không phải là bội của $\pi$, vì $|S(\tau)| < 1$. Tại $2d + 1$ điểm $\theta_i = \alpha + i\pi/d$ với $i = 0, \dots, 2d$, ta có $S(\theta_i) = (-1)^i$ và $|t| < 1$, nên $R(\theta_i)$ có dấu $(-1)^i$. Vậy $R$ có một không điểm trong mỗi khoảng trong $2d$ khoảng $(\theta_i, \theta_{i+1})$ với $0 \le i < 2d$. Bây giờ xét khoảng $(\theta_j, \theta_{j+1})$ chứa $\tau$, với $j$ lẻ ở trên. Vì $j$ lẻ, $R < 0$ tại đầu mút trái và $R > 0$ tại đầu mút phải của nó. Nhưng $R > 0$ ngay bên trái $\tau$ và $R < 0$ ngay bên phải $\tau$, vì $R'(\tau) < 0$. Vậy khoảng này chứa ba không điểm: một ở mỗi phía của $\tau$, và chính $\tau$. Tổng cộng $R$ có ít nhất $2d + 2$ không điểm trong $(\alpha, \alpha + 2\pi)$, và $R \ne 0$ vì $R'(\tau) \ne 0$. Điều này mâu thuẫn với Bước 1.

*Bước 3: cận khi $x$ xa các đầu mút.* Đặt $t(\theta) = p(\cos \theta)$. Mỗi lũy thừa $\cos^k \theta$ là một tổ hợp của các $\cos j\theta$ với $j \le k$, theo $2 \cos a \cos b = \cos(a + b) + \cos(a - b)$ và quy nạp. Vậy $t$ là một đa thức lượng giác bậc không quá $d$ với $|t| \le 1$. Đạo hàm của nó là $t'(\theta) = -\sin \theta \, p'(\cos \theta)$, và Bước 2 cho

$$ \sqrt{1 - x^2} \, |p'(x)| \le d \qquad \text{với } x \in [-1, 1] . $$ {#eq:dsen-bernstein}

*Bước 4: gần các đầu mút.* Cho $d \ge 1$; với $d = 0$ ta có $p' = 0$. Các không điểm của $T_d$ là $t_j = \cos \theta_j$ với $\theta_j = (2j - 1)\pi/(2d)$ với $j = 1, \dots, d$, tất cả đều nằm trong $(-1, 1)$, nên $T_d = 2^{d-1} \prod_j (x - t_j)$. Từ $T_d(\cos \theta) = \cos d\theta$ ta được $T_d'(\cos \theta) \sin \theta = d \sin d\theta$. Tại $\theta_j$, đẳng thức này cho $|T_d'(t_j)| = d / \sin \theta_j$, và khi $\theta \to 0$ nó cho $T_d'(1) = d^2$.

Đa thức $q = p'$ có bậc không quá $d - 1$, nên nó bằng đa thức nội suy của nó tại $d$ nút $t_j$:

$$ q(x) = \sum_{j=1}^d q(t_j) \, \frac{T_d(x)}{(x - t_j) \, T_d'(t_j)} . $$

Theo @eq:dsen-bernstein, $|q(t_j)| \le d / \sin \theta_j = |T_d'(t_j)|$. Ở đây $T_d(x)/(x - t_j)$ là đa thức $2^{d-1} \prod_{k \ne j} (x - t_k)$. Vậy

$$ |p'(x)| \le \sum_{j=1}^d \Big| 2^{d-1} \prod_{k \ne j} (x - t_k) \Big| . $$

Với $x \ge t_1$, trong đó $t_1$ là nút lớn nhất, mọi thừa số đều không âm. Khi đó tổng bằng $T_d'(x)$, theo quy tắc tích. Không tích nào giảm trên $[t_1, \infty)$, nên $|p'(x)| \le T_d'(1) = d^2$ trên $[t_1, 1]$. Với $x \le -t_1$, áp dụng điều này cho $p(-x)$. Với $|x| < t_1$, ta có $\sqrt{1 - x^2} > \sin \frac{\pi}{2d} \ge \frac{1}{d}$, vì $\sin u \ge 2u/\pi$ với $0 \le u \le \pi/2$ theo tính lõm của hàm sin. Khi đó @eq:dsen-bernstein cho $|p'(x)| < d^2$.
:::

## Độ nhạy theo khối và bậc

::: theorem thm:dsen-degree-bs (Nisan và Szegedy) {lean="none: planned for Math3/D9/Ch03Sensitivity.lean, which is not written yet"}
Mọi hàm Boole $f$ đều thỏa mãn $\mathrm{bs}(f) \le 2 (\deg f)^2$.
:::

::: proof
Kế hoạch: từ một điểm có $b$ khối nhạy rời nhau, ta dựng một hàm của $b$ bit mới có bậc không quá $d$. Lấy trung bình của nó trên các lớp để được một đa thức $P$ bị chặn tại các số nguyên $0, \dots, b$ và giảm $2$ đơn vị từ $0$ đến $1$. Chặn $P$ trên cả khoảng $[0, b]$ theo độ dốc lớn nhất $c$ của nó. Khi đó bất đẳng thức Markov chặn $c$ bằng chính $c$, và ta giải ra $c$.

Đặt $d = \deg f$ và $b = \mathrm{bs}(f)$. Nếu $b = 0$ thì không có gì phải chứng minh. Trong trường hợp ngược lại, chọn $x$ và các khối nhạy rời nhau $B_1, \dots, B_b$ tại $x$. Với $y \in \{-1, 1\}^b$, gọi $z(y)$ là điểm có $z_j = x_j y_i$ với $j \in B_i$, và $z_j = x_j$ với $j$ không thuộc khối nào. Đặt $g(y) = f(x) f(z(y))$. Trong mỗi $\chi_S(z(y))$, các tọa độ của $S$ nằm trong $B_i$ cho một lũy thừa của $y_i$ nhân với các dấu, và $y_i^2 = 1$. Vậy mỗi số hạng có bậc không quá $|S| \le d$, và $g$ là một đa thức theo các $y_i$ có bậc không quá $d$. Hơn nữa $g(1, \dots, 1) = f(x)^2 = 1$, và $g = -1$ tại mỗi điểm có đúng một tọa độ bằng $-1$, vì điểm đó cho $z = x^{\oplus B_i}$.

Theo @lem:dsen-symmetrization, có một đa thức $P$ bậc không quá $d$ với $|P(k)| \le 1$ với $k = 0, \dots, b$, $P(0) = 1$ và $P(1) = -1$. Vậy $d \ge 1$. Gọi $c$ là giá trị lớn nhất của $|P'|$ trên $[0, b]$. Theo định lý giá trị trung bình, $P'(\xi) = P(1) - P(0) = -2$ với một $\xi$ nào đó trong $(0, 1)$, nên $c \ge 2$.

Mỗi $u \in [0, b]$ cách một số nguyên $k \in \{0, \dots, b\}$ không quá $\frac{1}{2}$. Theo định lý giá trị trung bình, $|P(u)| \le |P(k)| + \frac{c}{2} \le 1 + \frac{c}{2}$. Bây giờ đổi thang đo: $Q(v) = P\big( \frac{b}{2}(1 + v) \big) / (1 + \frac{c}{2})$ có bậc không quá $d$ và $|Q| \le 1$ trên $[-1, 1]$. Đạo hàm của nó là $Q'(v) = \frac{b}{2} P'(u) / (1 + \frac{c}{2})$ với $u = \frac{b}{2}(1 + v)$. Lấy $u$ tại đó $|P'(u)| = c$. Khi đó @thm:dsen-markov cho

$$ \frac{b}{2} \cdot \frac{c}{1 + c/2} \le d^2 , \qquad \text{tức là} \qquad c \le \frac{2d^2}{b} + \frac{d^2}{b} \, c . $$

Độ dốc $c$ có mặt ở cả hai vế, nên ta giải ra $c$. Giả sử $b > 2d^2$. Khi đó $d^2/b < \frac{1}{2}$, và

$$ c \Big( 1 - \frac{d^2}{b} \Big) \le \frac{2d^2}{b} \quad \text{cho} \quad c \le \frac{2d^2}{b - d^2} < \frac{2d^2}{d^2} = 2 , $$

vì $b - d^2 > d^2$. Điều này mâu thuẫn với $c \ge 2$. Do đó $b \le 2d^2$.
:::

Với $\mathrm{OR}_n$, định lý cho $n \le 2 (\deg \mathrm{OR}_n)^2$, yếu hơn nhiều so với giá trị thật $\deg \mathrm{OR}_n = n$. A. Tal đã cải thiện cận thành $\mathrm{bs}(f) \le (\deg f)^2$ [@tal2013]; cuốn sách này không chứng minh kết quả đó.

::: corollary cor:dsen-depth-degree (Mọi số đo đều gần với bậc) {lean="none: planned for Math3/D9/Ch03Sensitivity.lean, which is not written yet"}
Mọi hàm Boole $f$ đều thỏa mãn $\mathrm{bs}(f) \le C(f) \le D(f) \le 16 (\deg f)^8$ và $\deg f \le D(f)$.
:::

::: proof
Theo @prop:dsen-certificates và @eq:dsen-chain, $D \le C^0 C^1 \le C^2 \le (s \cdot \mathrm{bs})^2 \le \mathrm{bs}^4$. Theo @thm:dsen-degree-bs, $\mathrm{bs}^4 \le 16 (\deg f)^8$. Các bất đẳng thức còn lại nằm trong @prop:dsen-certificates và @prop:dsen-block.
:::

Số mũ 8 còn xa giá trị thật. N. Nisan và R. Smolensky đã chứng minh $D \le 2 (\deg f)^4$ [@buhrmandewolf2002], và G. Midrijānis đã chứng minh $D \le 2 (\deg f)^3$ [@midrijanis2004]. Chỉ có độ nhạy là vẫn còn nằm ngoài nhóm này.

::: check chk:dsen-markov

1. Tìm đa thức $P$ của @lem:dsen-symmetrization cho $\mathrm{Maj}_3$, từ các giá trị của nó tại $k = 0, 1, 2, 3$.
2. Tìm $T_2$ và $T_3$ từ công thức truy hồi, và kiểm tra $T_d'(1) = d^2$ cho cả hai.
3. @thm:dsen-degree-bs cho cận nào với một hàm bậc 2? So sánh với @thm:dsen-nisan-szegedy.
:::

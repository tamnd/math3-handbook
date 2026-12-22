---
title: Xấp xỉ tốt nhất trong không gian định chuẩn
source: content/C1-numerical-analysis/04-best-approximation/01-bap-normed.md
source_hash: "c53a3e50"
translator: agent
reviewed_by: ""
---

Đường thẳng nào gần $e^{x}$ nhất trên $[-1, 1]$? Câu hỏi này không có câu trả lời cho đến khi ta nói cách đo khoảng cách giữa hai hàm. @fig:bap-norms cho thấy sai số của ba đường thẳng, mỗi đường là đường tốt nhất cho một chuẩn khác nhau.

::: figure fig:bap-norms {fig=c1-bap-norms width=0.9}
Các sai số $e^{x} - p(x)$ trên $[-1, 1]$ của ba đường thẳng $p$. Đường thứ nhất là đường tốt nhất theo chuẩn max, $1.2643 + 1.1752 x$ (màu nhấn, có nhãn $\infty$). Hai đường kia là đường tốt nhất theo chuẩn 2, $\sinh 1 + (3/e) x$ (có nhãn 2), và đường tốt nhất theo chuẩn 1, $1.1276 + 1.0422 x$ (nét đứt, có nhãn 1). Các sai số lớn nhất là $0.2788$, $0.4394$ và $0.5485$. Các chấm đánh dấu ba điểm nơi sai số thứ nhất đạt $\pm 0.2788$.
:::

Đường thẳng theo chuẩn max có sai số lớn nhất nhỏ nhất. Đường bình phương tối thiểu có tích phân của bình phương sai số nhỏ nhất, và đường thứ ba có tích phân của $\lvert e^{x} - p \rvert$ nhỏ nhất, $0.2660$ so với $0.2766$ của đường bình phương tối thiểu. Mỗi đường thắng theo chuẩn của nó và thua theo các chuẩn kia.

## Ba chuẩn trên C[a, b]

Trên không gian $C[a, b]$ các hàm thực liên tục, ta dùng ba chuẩn:
$$ \lVert f \rVert_1 = \int_a^b \lvert f(x) \rvert \, dx , \qquad \lVert f \rVert_2 = \Bigl( \int_a^b f(x)^2 \, dx \Bigr)^{1/2} , \qquad \lVert f \rVert_\infty = \max_{a \le x \le b} \lvert f(x) \rvert . $$ {#eq:bap-norms}
Mỗi chuẩn thỏa mãn các tiên đề của một [[norm|chuẩn]] (@def:rn-norm); với chuẩn 2, bất đẳng thức tam giác là bất đẳng thức Cauchy-Schwarz của tích trong $\langle f, g \rangle = \int_a^b f g \, dx$. Chuẩn max là [[uniform-norm|chuẩn đều]] của N1. Bất đẳng thức Cauchy-Schwarz và cận $\lvert f \rvert \le \lVert f \rVert_\infty$ cho
$$ \lVert f \rVert_1 \le \sqrt{b - a} \, \lVert f \rVert_2 \le (b - a) \lVert f \rVert_\infty . $$
Không có bất đẳng thức theo chiều ngược lại. Một phản ví dụ: hàm hình lều cao 1 trên một khoảng độ dài $\varepsilon$ có $\lVert f \rVert_\infty = 1$ và $\lVert f \rVert_1 = \varepsilon/2$. Vậy trên không gian vô hạn chiều $C[a, b]$, ba chuẩn này không tương đương, trái với @thm:norms-equivalent trên $\mathbb{R}^{m}$. Một sai số nhỏ theo chuẩn 2 vẫn cho phép một sai số lớn tại một số điểm.

## Xấp xỉ tốt nhất

::: definition def:bap-best (Xấp xỉ tốt nhất)
Cho $V$ là một không gian định chuẩn, $W$ là một không gian con tuyến tính của $V$ và $f \in V$. Khoảng cách từ $f$ đến $W$ là $\operatorname{dist}(f, W) = \inf_{w \in W} \lVert f - w \rVert$. Một phần tử $w^* \in W$ với $\lVert f - w^* \rVert = \operatorname{dist}(f, W)$ là một **xấp xỉ tốt nhất từ một không gian con** $W$ cho $f$. Với $V = C[a, b]$ cùng chuẩn max và $W = \mathcal{P}_n$, ta viết
$$ E_n(f) = \min_{p \in \mathcal{P}_n} \lVert f - p \rVert_\infty . $$
:::

::: lean def:bap-best
:::

Vì $\mathcal{P}_n \subseteq \mathcal{P}_{n + 1}$, các số $E_n(f)$ giảm khi $n$ tăng. Theo định lý xấp xỉ Weierstrass (@thm:weierstrass-approximation), chúng tiến đến $0$ với mỗi hàm liên tục $f$. Định lý không nói gì về tốc độ; @sec:bap-series liên hệ tốc độ với độ trơn của $f$. Định lý tiếp theo nói rằng giá trị nhỏ nhất trong định nghĩa của $E_n(f)$ đạt được.

::: theorem thm:bap-existence (Sự tồn tại của xấp xỉ tốt nhất)
Cho $W$ là một không gian con hữu hạn chiều của một không gian định chuẩn $V$. Khi đó mỗi $f \in V$ có một xấp xỉ tốt nhất từ $W$.
:::

::: proof
Cho $\varphi_1, \dots, \varphi_m$ là một cơ sở của $W$ và đặt $\nu(c) = \lVert c_1 \varphi_1 + \dots + c_m \varphi_m \rVert$ với $c \in \mathbb{R}^{m}$. Vì các $\varphi_i$ độc lập, $\nu$ là một chuẩn trên $\mathbb{R}^{m}$, nên nó tương đương với chuẩn Euclid (@thm:norms-equivalent). Hàm $g(c) = \lVert f - \sum c_i \varphi_i \rVert$ thỏa mãn $\lvert g(c) - g(d) \rvert \le \nu(c - d)$, nên nó liên tục. Tập $K = \{ c : \nu(c) \le 2 \lVert f \rVert \}$ là đóng, và bị chặn theo sự tương đương của các chuẩn, nên nó compact (@thm:heine-borel). Do đó $g$ đạt giá trị nhỏ nhất trên $K$ tại một $c^*$ nào đó. Với $c \notin K$,
$$ g(c) \ge \nu(c) - \lVert f \rVert > \lVert f \rVert = g(0) \ge g(c^*) , $$
vì $0 \in K$. Vậy $c^*$ cho giá trị nhỏ nhất trên toàn bộ $\mathbb{R}^{m}$.
:::

::: lean thm:bap-existence
:::

Chứng minh dùng số chiều hữu hạn ở một chỗ: các tập đóng và bị chặn là compact. Không có điều này, định lý sai; có những không gian con đóng vô hạn chiều không có điểm gần nhất với một $f$ nào đó.

## Tính duy nhất

Trong một không gian tích trong, câu trả lời là duy nhất, và nó là phép chiếu trực giao.

::: proposition prop:bap-unique-2-norm (Tính duy nhất theo chuẩn 2)
Cho $V$ là một không gian tích trong và $W$ là một không gian con hữu hạn chiều. Khi đó mỗi $f \in V$ có đúng một xấp xỉ tốt nhất $w^*$ từ $W$. Nó là [[orthogonal-projection|phép chiếu trực giao]] của $f$ lên $W$, nên $\langle f - w^*, w \rangle = 0$ với mọi $w \in W$.
:::

::: proof
Cho $w_1$ và $w_2$ là các xấp xỉ tốt nhất, với $\lVert f - w_1 \rVert = \lVert f - w_2 \rVert = d$. Đẳng thức hình bình hành cho $u = f - w_1$ và $v = f - w_2$ cho
$$ \Bigl\lVert f - \frac{w_1 + w_2}{2} \Bigr\rVert^2 = \frac{2 \lVert u \rVert^2 + 2 \lVert v \rVert^2 - \lVert u - v \rVert^2}{4} = d^2 - \frac{\lVert w_1 - w_2 \rVert^2}{4} . $$
Vì $(w_1 + w_2)/2 \in W$, vế trái ít nhất bằng $d^2$, nên $w_1 = w_2$. Theo Gram-Schmidt, $W$ có một cơ sở trực chuẩn, nên phép chiếu tồn tại, và theo @thm:best-approximation, nó gần $f$ hơn mọi điểm khác của $W$.
:::

::: lean prop:bap-unique-2-norm
:::

Với đường thẳng của @fig:bap-norms, các điều kiện $\langle e^{x} - a - bx, 1 \rangle = 0$ và $\langle e^{x} - a - bx, x \rangle = 0$ trên $[-1, 1]$ cho $2a = e - e^{-1}$ và $\frac{2}{3} b = 2 e^{-1}$, nên $a = \sinh 1 = 1.1752$ và $b = 3/e = 1.1036$.

Theo chuẩn 1 và chuẩn max, tính duy nhất có thể không còn. Lấy $f = 1$ trên $[-1, 1]$ và $W = \operatorname{span}\{x\}$. Với $\lvert c \rvert \le 1$, hàm $1 - cx$ không âm, nên
$$ \lVert 1 - cx \rVert_1 = \int_{-1}^{1} (1 - cx) \, dx = 2 , $$
còn với $\lvert c \rvert > 1$, tích phân của $\lvert 1 - cx \rvert$ lớn hơn tích phân của $1 - cx$, nên lớn hơn 2. Mọi $cx$ với $\lvert c \rvert \le 1$ là một xấp xỉ tốt nhất. Một bài tập cho một ví dụ tương tự với chuẩn max và cùng $W$.

Điều sai ở đây là $x$ triệt tiêu bên trong khoảng. Một không gian con $W \subseteq C[a, b]$ có số chiều $m$ thỏa mãn điều kiện Haar nếu mỗi $w \in W$ khác không có nhiều nhất $m - 1$ không điểm trong $[a, b]$. Không gian $\mathcal{P}_n$ thỏa mãn điều kiện này với $m = n + 1$; $\operatorname{span}\{x\}$ trên $[-1, 1]$ thì không. A. Haar chứng minh năm 1918 rằng xấp xỉ tốt nhất theo chuẩn max từ $W$ là duy nhất với mọi $f$ khi và chỉ khi $W$ thỏa mãn điều kiện Haar [@haar1918]. Với $\mathcal{P}_n$, @sec:bap-minimax chứng minh tính duy nhất một cách trực tiếp.

::: pitfall pit:bap-not-projection
Theo chuẩn max, xấp xỉ tốt nhất không phải là một phép chiếu, và nó không tuyến tính theo $f$: đường thẳng tốt nhất cho $f + g$ không phải là tổng của các đường thẳng tốt nhất cho $f$ và $g$. Không có hệ phương trình chuẩn nào để giải. @sec:bap-minimax đưa ra một phép lặp thay thế.
:::

::: check chk:bap-normed
1. Tính $\lVert x \rVert_1$, $\lVert x \rVert_2$ và $\lVert x \rVert_\infty$ trên $[-1, 1]$, và kiểm tra chuỗi bất đẳng thức ở trên.
2. Vì sao chứng minh của @thm:bap-existence không còn đúng nếu $W$ không hữu hạn chiều?
3. Tìm xấp xỉ tốt nhất của $x^2$ từ $\operatorname{span}\{1\}$ trên $[-1, 1]$ theo chuẩn 2.
:::

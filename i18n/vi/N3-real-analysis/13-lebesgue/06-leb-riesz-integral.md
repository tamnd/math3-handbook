---
title: Tích phân Lebesgue theo phương pháp của Riesz
source: content/N3-real-analysis/13-lebesgue/06-leb-riesz-integral.md
source_hash: "8a1f9c56"
translator: agent
reviewed_by: ""
---

Tích phân Riemann đến từ các hàm bậc thang trên và dưới kẹp lấy một hàm. Tích phân của mục này chỉ dùng một phía: các dãy tăng của hàm bậc thang, với giới hạn lấy hầu khắp nơi. Đây là phương pháp của Frigyes Riesz. Nó cần hai bổ đề về hàm bậc thang, và cả hai đều dựa trên tính compact của $[a, b]$. Trong mục này mọi hàm đều xác định trên một khoảng cố định $[a, b]$, và $\varphi_n \uparrow f$ h.k.n. có nghĩa là $\varphi_1 \le \varphi_2 \le \dots$ tại mỗi điểm và $\varphi_n(x) \to f(x)$ với hầu hết mọi $x$.

## Hai bổ đề về hàm bậc thang

::: theorem thm:leb-monotone-lemmas (Các dãy đơn điệu của hàm bậc thang)
Cho $(\varphi_n)$ là một dãy hàm bậc thang trên $[a, b]$.

1. Nếu $\varphi_1 \ge \varphi_2 \ge \dots \ge 0$ và $\varphi_n \to 0$ hầu khắp nơi, thì $\int_a^b \varphi_n \to 0$.
2. Nếu $\varphi_1 \le \varphi_2 \le \dots$ và các tích phân $\int_a^b \varphi_n$ bị chặn trên, thì $(\varphi_n(x))$ hội tụ tới một số thực với hầu hết mọi $x$.
:::

::: proof
Với phần 1, đặt $B = \sup \varphi_1$, để $0 \le \varphi_n \le B$ với mọi $n$. Cho $E$ là tập các điểm mà $\varphi_n(x) \not\to 0$, cùng với các điểm chia của phân hoạch của mọi $\varphi_n$. Nó là hợp của một tập có độ đo không và một tập đếm được, nên nó có độ đo không. Cho $\varepsilon > 0$, và phủ $E$ bởi các khoảng mở $I_1, I_2, \dots$ có tổng độ dài nhỏ hơn $\varepsilon$.

Cho $x \in [a, b] \setminus E$. Có một $n_x$ cho $\varphi_{n_x}(x) < \varepsilon$. Điểm $x$ nằm trong một mảnh mở của phân hoạch của $\varphi_{n_x}$, nên $\varphi_{n_x} < \varepsilon$ trên một khoảng mở $J_x$ quanh $x$. Dãy giảm, nên $\varphi_n < \varepsilon$ trên $J_x$ với mọi $n \ge n_x$. Các khoảng $I_j$ và $J_x$ tạo thành một phủ mở của $[a, b]$. Theo @thm:cpt-heine-borel, hữu hạn trong số chúng phủ $[a, b]$, chẳng hạn $I_1, \dots, I_p$ và $J_{x_1}, \dots, J_{x_q}$. Cho $N$ là số lớn nhất trong các số $n_{x_1}, \dots, n_{x_q}$, và đặt $G = I_1 \cup \dots \cup I_p$. Với $n \ge N$ ta có $\varphi_n < \varepsilon$ ngoài $G$ và $\varphi_n \le B$ trên $G$. Vậy $\varphi_n \le \varepsilon + B \mathbf 1_G$, và
$$ \int_a^b \varphi_n \le \varepsilon (b - a) + B \varepsilon . $$
Điều này đúng với mọi $n \ge N$, nên $\int_a^b \varphi_n \to 0$.

Với phần 2, thay $\varphi_n$ bởi $\varphi_n - \varphi_1$. Khi đó $\varphi_n \ge 0$, và $\int_a^b \varphi_n \le M$ với một $M > 0$ nào đó và mọi $n$. Dãy $(\varphi_n(x))$ tăng, nên nó hội tụ trừ khi nó tiến tới $\infty$. Cho $E$ là tập các điểm mà nó tiến tới $\infty$, và cho $\varepsilon > 0$. Cho $E_n$ là tập mà $\varphi_n > M / \varepsilon$. Nó là hợp của hữu hạn khoảng, một số trong đó là các điểm đơn, và tổng độ dài $|E_n|$ của nó thỏa mãn
$$ \frac{M}{\varepsilon} |E_n| \le \int_a^b \varphi_n \le M , $$ {#eq:leb-chebyshev}
nên $|E_n| \le \varepsilon$. Các tập $E_n$ tăng theo $n$, và $E$ nằm trong hợp của chúng. Hợp này là hợp của $E_1$ và các hiệu $E_{n+1} \setminus E_n$. Mỗi tập này lại là hợp của hữu hạn khoảng, và độ dài của tất cả các khoảng này cộng lại bằng $\lim |E_n| \le \varepsilon$. Mở rộng khoảng thứ $j$ trong số này thành một khoảng mở dài hơn $\varepsilon / 2^j$. Các khoảng mở này phủ $E$, với tổng độ dài nhiều nhất là $2 \varepsilon$. Vậy $E$ có độ đo không.
:::

Chặn @eq:leb-chebyshev là bất đẳng thức Chebyshev cho hàm bậc thang: một hàm không âm có tích phân nhỏ chỉ lớn trên một tập ngắn.

## Hàm trên

::: definition def:leb-upper-function (Hàm trên)
Một hàm $f \colon [a, b] \to \mathbb{R}$ là một **hàm trên** nếu có các hàm bậc thang $\varphi_n$ với $\varphi_n \uparrow f$ hầu khắp nơi và với các tích phân $\int_a^b \varphi_n$ bị chặn. Tích phân của nó là
$$ \int_a^b f = \lim_{n \to \infty} \int_a^b \varphi_n . $$ {#eq:leb-upper-integral}
:::

Các tích phân $\int_a^b \varphi_n$ tăng và bị chặn, nên giới hạn tồn tại. Theo phần 2 của @thm:leb-monotone-lemmas, một dãy tăng các hàm bậc thang có tích phân bị chặn luôn có giới hạn hầu khắp nơi, nên các hàm trên rất nhiều. Mỗi hàm bậc thang là một hàm trên, với dãy hằng. Mỗi hàm bằng $0$ hầu khắp nơi là một hàm trên có tích phân $0$, với $\varphi_n = 0$.

::: theorem thm:leb-well-defined (Tích phân của một hàm trên được định nghĩa tốt)
Cho $\varphi_n \uparrow f$ và $\psi_n \uparrow g$ hầu khắp nơi, với các hàm bậc thang $\varphi_n$ và $\psi_n$ có tích phân bị chặn. Nếu $f \le g$ hầu khắp nơi, thì $\lim \int_a^b \varphi_n \le \lim \int_a^b \psi_n$. Nói riêng, tích phân @eq:leb-upper-integral không phụ thuộc vào cách chọn dãy $(\varphi_n)$.
:::

::: proof
Cố định $k$. Với mỗi $n$ đặt $\chi_n = \max(\varphi_k - \psi_n, 0)$. Đây là một hàm bậc thang, $\chi_n \ge 0$, và $\chi_n$ giảm khi $n$ tăng. Hầu khắp nơi ta có $\varphi_k \le f \le g$ và $\psi_n \to g$, nên $\chi_n \to \max(\varphi_k - g, 0) = 0$ hầu khắp nơi. Theo phần 1 của @thm:leb-monotone-lemmas, $\int_a^b \chi_n \to 0$. Vì $\varphi_k \le \psi_n + \chi_n$,
$$ \int_a^b \varphi_k \le \int_a^b \psi_n + \int_a^b \chi_n \le \lim_{m \to \infty} \int_a^b \psi_m + \int_a^b \chi_n , $$
và cho $n \to \infty$ ta được $\int_a^b \varphi_k \le \lim_m \int_a^b \psi_m$. Bây giờ cho $k \to \infty$. Nếu $f$ và $g$ là hai tên gọi của cùng một hàm trên, bất đẳng thức đúng theo cả hai chiều, nên hai giới hạn bằng nhau.
:::

Nếu $f$ và $g$ là các hàm trên, thì $f + g$, $c f$ với một hằng số $c \ge 0$, $\max(f, g)$ và $\min(f, g)$ cũng vậy: áp dụng cùng phép toán cho các hàm bậc thang. Tích phân có tính cộng tính, và $f \le g$ hầu khắp nơi cho $\int_a^b f \le \int_a^b g$. Nhưng $-f$ không nhất thiết là một hàm trên (@exr:leb-upper-not-symmetric). Các hàm trên đóng với phép cộng nhưng không đóng với phép trừ, nên ta lấy hiệu.

## Hàm khả tích Lebesgue

::: definition def:leb-integrable (Hàm khả tích Lebesgue)
Một hàm $f \colon [a, b] \to \mathbb{R}$ là **khả tích Lebesgue** nếu có các hàm trên $u$ và $v$ với $f = u - v$ hầu khắp nơi.
:::

::: definition def:leb-integral (Tích phân Lebesgue)
**Tích phân Lebesgue** của một hàm khả tích Lebesgue $f = u - v$ là $\int_a^b f = \int_a^b u - \int_a^b v$.
:::

Giá trị này không phụ thuộc vào $u$ và $v$. Nếu $u - v = u' - v'$ hầu khắp nơi, thì $u + v' = u' + v$ hầu khắp nơi, và đây là các hàm trên có tích phân bằng nhau theo @thm:leb-well-defined. Khi đó tính cộng tính của tích phân các hàm trên cho $\int u - \int v = \int u' - \int v'$. Theo cùng cách, các hàm khả tích Lebesgue tạo thành một không gian vectơ, tích phân là tuyến tính, và $f \ge 0$ hầu khắp nơi cho $\int_a^b f \ge 0$. Với $f = u - v$, hàm $|f|$ bằng hầu khắp nơi $\max(u, v) - \min(u, v)$, nên $|f|$ cũng khả tích Lebesgue. Hai hàm bằng nhau hầu khắp nơi có cùng tích phân Lebesgue.

::: theorem thm:leb-riemann-agree (Hai tích phân trùng nhau)
Mỗi hàm khả tích Riemann $f$ trên $[a, b]$ là một hàm trên, và do đó nó khả tích Lebesgue. Tích phân Lebesgue của nó bằng tích phân Riemann của nó.
:::

::: proof
Cho $P_n$ là phân hoạch của $[a, b]$ thành $2^n$ mảnh bằng nhau. Mỗi $P_{n+1}$ mịn hơn $P_n$. Cho $s_n(x)$ là cận dưới đúng của $f$ trên mảnh của $P_n$ có phần trong chứa $x$, và đặt $s_n(x) = f(x)$ tại các điểm chia của $P_n$. Khi đó $s_n$ là một hàm bậc thang với $s_n \le f$ và $\int_a^b s_n = L(f, P_n)$. Một mảnh của $P_{n+1}$ nằm trong một mảnh của $P_n$, và cận dưới đúng trên một tập nhỏ hơn thì lớn hơn. Vậy $s_n \le s_{n+1}$, kể cả tại các điểm chia của các phân hoạch.

Cho $x$ là một điểm mà $f$ liên tục và không là điểm chia của $P_n$ nào. Cho $\varepsilon > 0$, và chọn $\delta > 0$ với $f(y) > f(x) - \varepsilon$ khi $|y - x| < \delta$. Khi $(b - a)/2^n < \delta$, mảnh của $P_n$ chứa $x$ nằm trong $(x - \delta, x + \delta)$, nên $f(x) - \varepsilon \le s_n(x) \le f(x)$. Vậy $s_n(x) \to f(x)$. Theo @thm:leb-criterion, các điểm mà điều này có thể sai tạo thành một tập có độ đo không cùng với một tập đếm được. Vậy $s_n \uparrow f$ hầu khắp nơi.

Các tích phân $L(f, P_n)$ bị chặn bởi $U(f, P_0)$, nên $f$ là một hàm trên. Đường kính của $P_n$ tiến tới $0$, nên $U(f, P_n) - L(f, P_n) \to 0$ theo @thm:riemann-sums-converge, và @cor:ri-sequence-of-partitions cho $L(f, P_n) \to \int_a^b f$. Giới hạn này là tích phân Lebesgue của $f$ theo @eq:leb-upper-integral.
:::

Vậy ký hiệu $\int_a^b f$ là an toàn: khi cả hai tích phân tồn tại, chúng bằng nhau. Tích phân mới đi xa hơn.

::: example ex:leb-unbounded (Một hàm không bị chặn)
Cho $f(x) = x^{-1/2}$ với $0 < x \le 1$ và $f(0) = 0$. Hàm này không bị chặn, nên nó không có tích phân Riemann trên $[0, 1]$. Cho $s_n$ là hàm bậc thang bằng cận dưới đúng $(k/2^n)^{-1/2}$ của $f$ trên mảnh $((k-1)/2^n, k/2^n)$ với $k = 1, \dots, 2^n$, và bằng $f(x)$ tại các điểm $x = k/2^n$ và tại $x = 0$. Như trong chứng minh của @thm:leb-riemann-agree, $s_n \le s_{n+1}$. Hơn nữa $s_n(x) \to f(x)$ tại mỗi $x > 0$, vì $f$ liên tục trên $(0, 1]$. Các tích phân là
$$ \int_0^1 s_n = 2^{-n/2} \sum_{k=1}^{2^n} k^{-1/2} . $$
Với $n = 1, \dots, 6$ chúng bằng $1.2071$, $1.3922$, $1.5455$, $1.6660$, $1.7574$ và $1.8253$. Từ $k^{-1/2} \le \int_{k-1}^{k} t^{-1/2} \, dt$ và $k^{-1/2} \ge \int_{k}^{k+1} t^{-1/2} \, dt$ ta được
$$ 2 \big( \sqrt{1 + 2^{-n}} - 2^{-n/2} \big) \le \int_0^1 s_n \le 2 . $$
Vậy $f$ là một hàm trên, và tích phân Lebesgue của nó bằng $2$. Đây cũng là giá trị của tích phân Riemann suy rộng của N1.
:::

@fig:leb-upper-functions cho thấy các hàm bậc thang đầu tiên của ví dụ này. Tập Cantor béo cho một ví dụ thứ hai. Cho $G = [0, 1] \setminus S$ là hợp của các khoảng mở bị bỏ đi, và cho $G_k$ là hợp của các khoảng bị bỏ đi trong $k$ bước đầu. Các hàm bậc thang $\mathbf 1_{G_k}$ tăng tới $\mathbf 1_G$ tại mỗi điểm, với tích phân $\frac12 - 2^{-k-1}$. Vậy $\mathbf 1_G$ là một hàm trên có tích phân $\frac12$. Khi đó $\mathbf 1_S = 1 - \mathbf 1_G$ khả tích Lebesgue, với tích phân $\frac12$. Đây là giá trị mà @prop:leb-l1-not-complete đòi hỏi, và nó là giới hạn của các tích phân của các $\mathbf 1_{S_k}$. Hàm Dirichlet bằng $0$ hầu khắp nơi, nên tích phân Lebesgue của nó bằng $0$.

::: figure fig:leb-upper-functions {fig=n3-leb-upper-functions width=0.85}
Hàm $x^{-1/2}$ trên $(0, 1]$ và các hàm bậc thang $s_2$ và $s_3$ nằm dưới nó, với $4$ và $8$ mảnh. Chúng tăng tới hàm này, và các tích phân $1.3922$ và $1.5455$ của chúng tăng tới $2$. Gần $0$ các bậc lớn lên không bị chặn, nhưng diện tích dưới chúng vẫn nhỏ hơn $2$.
:::

::: check chk:leb-riesz-integral
1. Chứng minh rằng hàm chỉ tiêu của các số hữu tỉ trong $[0, 1]$ là một hàm trên. Tích phân của nó bằng bao nhiêu?
2. Cho $f$ là một hàm trên và $\varphi$ là một hàm bậc thang. $f - \varphi$ có phải là một hàm trên không?
3. Trong @ex:leb-unbounded, hàm bậc thang $s_n$ nhận giá trị $f(x)$ tại các điểm $x = k/2^n$. Điều gì hỏng với thứ tự $s_n \le s_{n+1}$ nếu nó nhận giá trị $0$ tại đó?
:::

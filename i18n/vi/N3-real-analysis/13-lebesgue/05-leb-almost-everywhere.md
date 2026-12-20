---
title: Hầu khắp nơi và khoảng cách $L^1$
source: content/N3-real-analysis/13-lebesgue/05-leb-almost-everywhere.md
source_hash: "805e97d6"
translator: agent
reviewed_by: ""
---

Tiêu chuẩn Lebesgue nói rằng một hàm khả tích thì liên tục trừ trên một tập có độ đo không. Các tập có độ đo không không làm thay đổi tích phân, nên có một tên gọi ngắn cho các tính chất chỉ sai trên một tập như vậy là điều có lợi. Với tên gọi này, ta cũng phát biểu được điều gì trục trặc với giới hạn của các hàm bậc thang.

## Các tính chất đúng hầu khắp nơi

::: definition def:leb-almost-everywhere (Hầu khắp nơi)
Một tính chất của các điểm $x$ của $[a, b]$ đúng **hầu khắp nơi**, viết tắt là h.k.n., nếu tập các điểm mà tại đó nó không đúng có độ đo không.
:::

::: lean def:leb-almost-everywhere
:::

Chẳng hạn, hàm Dirichlet và hàm Thomae đều bằng $0$ hầu khắp nơi, vì tập các số hữu tỉ có độ đo không. Hai hàm $f$ và $g$ bằng nhau hầu khắp nơi nếu $\{x : f(x) \ne g(x)\}$ có độ đo không. Với ngôn ngữ này, @thm:leb-criterion nói rằng một hàm bị chặn trên $[a, b]$ khả tích Riemann khi và chỉ khi nó liên tục hầu khắp nơi.

::: pitfall pit:leb-ae-continuity
Mệnh đề $f$ liên tục hầu khắp nơi không phải là mệnh đề $f$ bằng hầu khắp nơi một hàm liên tục. Hàm Dirichlet bằng hầu khắp nơi hàm $0$, nhưng nó không liên tục tại điểm nào. Hàm bậc thang $\mathbf 1_{[1/2, 1]}$ trên $[0, 1]$ liên tục tại mọi điểm trừ $\frac12$, nhưng không có hàm liên tục nào bằng nó hầu khắp nơi.
:::

::: proposition prop:leb-ae-zero-integral (Thay đổi trên một tập có độ đo không)
Cho $f$ khả tích Riemann trên $[a, b]$, và cho $f = 0$ hầu khắp nơi. Khi đó $\int_a^b f = 0$. Vậy hai hàm khả tích bằng nhau hầu khắp nơi có cùng tích phân.
:::

::: proof
Cho $P$ là một phân hoạch. Mỗi mảnh của $P$ có độ dài dương, nên nó không có độ đo không (@thm:leb-interval-not-null). Vậy nó chứa một điểm mà $f = 0$, và cận dưới đúng và cận trên đúng của $f$ trên mảnh đó thỏa mãn $m_i \le 0 \le M_i$. Khi đó $L(f, P) \le 0 \le U(f, P)$ với mọi $P$, và tích phân, vốn nằm giữa mọi tổng dưới và tổng trên, bằng $0$. Với mệnh đề thứ hai, áp dụng mệnh đề thứ nhất cho $f - g$.
:::

::: lean prop:leb-ae-zero-integral
:::

Không thể bỏ giả thiết $f$ khả tích: hàm Dirichlet bằng $0$ hầu khắp nơi, và nó không có tích phân Riemann. Tích phân Riemann nhìn thấy các tập có độ đo không qua tính khả tích của hàm số, mặc dù nó bỏ qua chúng trong giá trị.

## Hàm bậc thang và khoảng cách $L^1$

Các hàm dùng để xây dựng tích phân Lebesgue là các hàm bậc thang của N1 (@exr:ri-step-functions).

::: definition def:leb-step-function (Hàm bậc thang trên một khoảng)
Một **hàm bậc thang trên một khoảng** $[a, b]$ là một hàm $\varphi \colon [a, b] \to \mathbb{R}$ cùng với một phân hoạch $a = x_0 < \dots < x_m = b$ và các số $c_1, \dots, c_m$ sao cho $\varphi(x) = c_i$ với mọi $x$ trong mảnh mở $(x_{i-1}, x_i)$. Các giá trị $\varphi(x_i)$ là tùy ý.
:::

::: lean def:leb-step-function
:::

Một hàm bậc thang thì khả tích, với $\int_a^b \varphi = \sum_i c_i (x_i - x_{i-1})$. Tổng, tích, giá trị lớn nhất $\varphi \vee \psi$ và giá trị nhỏ nhất $\varphi \wedge \psi$ của hai hàm bậc thang là các hàm bậc thang: dùng một phân hoạch mịn hơn chung của hai phân hoạch. Hai hàm bậc thang bằng nhau hầu khắp nơi chỉ khác nhau tại hữu hạn điểm, vì một tập có độ đo không không chứa mảnh mở nào.

Với các hàm khả tích $f$ và $g$ trên $[a, b]$, đặt
$$ d_1(f, g) = \int_a^b |f - g| . $$ {#eq:leb-d1}
Đây là khoảng cách của @prop:cmpl-l1-incomplete, giờ trên tập $\mathcal R[a, b]$ của mọi hàm khả tích Riemann. Nó đối xứng và thỏa mãn bất đẳng thức tam giác, nhưng $d_1(f, g) = 0$ không bắt buộc $f = g$. Theo @prop:leb-ae-zero-integral, $d_1(f, g) = 0$ khi $f = g$ hầu khắp nơi. Điều ngược lại cũng đúng (@exr:leb-zero-integral). Vậy $d_1$ là một mêtric trên các lớp hàm bằng nhau hầu khắp nơi.

Không gian $C[0, 1]$ không đầy đủ đối với $d_1$. Các giới hạn của nó dẫn ra ngoài $C[0, 1]$, nhưng giới hạn trong chứng minh của @prop:cmpl-l1-incomplete là một hàm bậc thang, vẫn còn khả tích. Tập Cantor béo cho thấy chính các hàm khả tích cũng không đầy đủ.

::: proposition prop:leb-l1-not-complete (Các hàm khả tích Riemann không đầy đủ)
Đặt $\varphi_k = \mathbf 1_{S_k}$, trong đó $S_k$ là các bước của tập Cantor béo. Khi đó $(\varphi_k)$ là một dãy Cauchy đối với $d_1$ trên $[0, 1]$, và không có hàm khả tích Riemann $g$ nào với $d_1(\varphi_k, g) \to 0$.
:::

::: proof
Với $l > k$ ta có $\varphi_l \le \varphi_k$, nên theo @eq:leb-fat-length
$$ d_1(\varphi_k, \varphi_l) = \int_0^1 (\varphi_k - \varphi_l) = 2^{-k-1} - 2^{-l-1} < 2^{-k-1} . $$
Vậy dãy là một dãy Cauchy.

Giả sử $g$ khả tích và $d_1(\varphi_k, g) \to 0$. Cho $I$ là một trong các khoảng mở bị bỏ đi khi dựng $S$, và cho $[c, d] \subseteq I$. Với $k$ lớn, hàm $\varphi_k$ bằng $0$ trên $I$, nên $\int_c^d |g| \le d_1(\varphi_k, g) \to 0$. Khi đó $g = 0$ tại mỗi điểm của $(c, d)$ mà $g$ liên tục: nếu $g(x) \ne 0$ tại một điểm như vậy, thì $|g| > |g(x)|/2$ trên một khoảng quanh $x$, và $\int_c^d |g| > 0$. Vậy $g = 0$ tại mỗi điểm của $[0, 1] \setminus S$ mà $g$ liên tục.

Bây giờ cho $x \in S$ là một điểm mà $g$ liên tục. Mỗi khoảng quanh $x$ gặp một khoảng bị bỏ đi, vì $S$ không chứa khoảng nào. Một khoảng bị bỏ đi không có độ đo không, nên nó chứa những điểm mà $g$ liên tục, và $g = 0$ tại các điểm đó. Vậy $g(x)$ là giới hạn của các số không, và $g(x) = 0$.

Vậy $g = 0$ tại mỗi điểm mà $g$ liên tục, tức là hầu khắp nơi theo @thm:leb-criterion. Hàm $|g|$ khả tích và bằng $0$ hầu khắp nơi, nên $\int_0^1 |g| = 0$ theo @prop:leb-ae-zero-integral. Khi đó
$$ d_1(\varphi_k, g) \ge \int_0^1 \varphi_k - \int_0^1 |g| = \frac12 + 2^{-k-1} \ge \frac12 $$
với mọi $k$, mâu thuẫn với $d_1(\varphi_k, g) \to 0$.
:::

@fig:leb-l1-not-complete minh họa dãy này. Giới hạn tự nhiên là $\mathbf 1_S$, và tích phân của nó lẽ ra phải là $\lim \int \varphi_k = \frac12$. Hàm này không khả tích Riemann (@prop:leb-fat-cantor). Tích phân Lebesgue của mục tiếp theo lấp đầy các giới hạn như vậy, theo cùng cách mà các số thực lấp đầy giới hạn của các dãy Cauchy số hữu tỉ.

::: figure fig:leb-l1-not-complete {fig=n3-leb-l1-not-complete width=0.85}
(a) Hàm bậc thang $\varphi_2 = \mathbf 1_{S_2}$ và, được tô đậm, miền giữa $\varphi_2$ và $\varphi_3$. Diện tích $d_1(\varphi_2, \varphi_3) = 2^{-3} - 2^{-4}$ của miền này là độ dài bị bỏ đi ở bước $3$. (b) Các tích phân $\int_0^1 \varphi_k = \frac12 + 2^{-k-1}$ với $k = 0, \dots, 8$. Chúng giảm tới $\frac12$, nhưng không có hàm khả tích Riemann nào có tích phân $\frac12$ là giới hạn theo khoảng cách $d_1$.
:::

::: check chk:leb-almost-everywhere
1. Hàm $x \mapsto \sin(1/x)$, với giá trị $0$ tại $0$, có bằng hầu khắp nơi một hàm liên tục trên $[0, 1]$ không?
2. Cho $\varphi$ là một hàm bậc thang với $\varphi \ge 0$ và $\int_a^b \varphi = 0$. Chứng minh rằng $\varphi = 0$ trừ tại hữu hạn điểm.
3. Tính $d_1(\varphi_0, \varphi_k)$ cho dãy của @prop:leb-l1-not-complete.
:::

---
title: "Tính duy nhất và tích"
source: content/T3-analytic-number-theory/01-dirichlet-series/04-ands-uniqueness.md
source_hash: "a2234e1a"
translator: agent
reviewed_by: ""
---

Ta muốn tính với các hàm rồi đọc kết quả như một mệnh đề về các dãy. Muốn vậy, mỗi hàm chỉ được có một dãy hệ số. Với $\sigma$ lớn, số hạng đầu của một chuỗi Dirichlet lớn hơn nhiều so với các số hạng khác: $\zeta(20) = 1.00000095\ldots$ Vậy giới hạn khi $\sigma \to \infty$ cho $a_1$. Trừ đi $a_1$, nhân với $2^\sigma$, và giới hạn cho $a_2$.

::: theorem thm:ands-uniqueness (Tính duy nhất của các hệ số)
Cho $F(s) = \sum a_n n^{-s}$ và $G(s) = \sum b_n n^{-s}$ là hai chuỗi Dirichlet, mỗi chuỗi hội tụ tại một điểm nào đó. Nếu $F(\sigma) = G(\sigma)$ với mọi $\sigma$ thực đủ lớn, thì $a_n = b_n$ với mọi $n$.
:::

::: proof
Đặt $c_n = a_n - b_n$. Chuỗi $H(s) = \sum c_n n^{-s}$ hội tụ ở đâu đó, nên theo @prop:ands-abscissas nó hội tụ tuyệt đối tại một số thực $\sigma_1$. Giả sử không phải mọi $c_n$ đều bằng 0, và gọi $m$ là chỉ số nhỏ nhất với $c_m \ne 0$. Với $\sigma \ge \sigma_1$
$$ \big\lvert m^\sigma H(\sigma) - c_m \big\rvert \le \sum_{n > m} \lvert c_n \rvert \Big( \frac mn \Big)^\sigma \le \Big( \frac{m}{m + 1} \Big)^{\sigma - \sigma_1} \sum_{n > m} \lvert c_n \rvert \Big( \frac mn \Big)^{\sigma_1} . $$
Tổng cuối cùng không phụ thuộc vào $\sigma$, nên vế phải tiến tới 0 khi $\sigma \to \infty$. Nhưng $H(\sigma) = 0$ với $\sigma$ đủ lớn, nên vế trái là $\lvert c_m \rvert$. Điều này vô lý.
:::

Một giả thiết yếu hơn cũng đủ. Theo định lý đồng nhất (@thm:cif-identity), chỉ cần $F$ và $G$ bằng nhau trên một tập có một điểm tụ nằm trong một nửa mặt phẳng mà ở đó cả hai hội tụ.

## Tích

Hai chuỗi $\sum f(n) n^{-s}$ và $\sum g(n) n^{-s}$ nhân với nhau như trong @eq:ands-tau-series. Tích của $f(a) a^{-s}$ và $g(b) b^{-s}$ thuộc về $n = ab$. Tất cả các cặp với $ab = n$ cộng lại cho tích chập Dirichlet $(f * g)(n) = \sum_{ab = n} f(a) g(b)$ của @def:arf-convolution.

::: theorem thm:ands-product (Tích của hai chuỗi Dirichlet)
Cho $F(s) = \sum f(n) n^{-s}$ và $G(s) = \sum g(n) n^{-s}$ cùng hội tụ tuyệt đối tại $s$. Khi đó chuỗi Dirichlet của $f * g$ hội tụ tuyệt đối tại $s$, và tổng của nó là $F(s)\, G(s)$.
:::

::: proof
Đặt $f_1(n) = \lvert f(n) \rvert n^{-\sigma}$ và $g_1(n) = \lvert g(n) \rvert n^{-\sigma}$. Với mỗi $N$
$$ \sum_{n \le N} \frac{\lvert (f * g)(n) \rvert}{n^\sigma} \le \sum_{ab \le N} f_1(a)\, g_1(b) \le \sum_{a = 1}^\infty f_1(a) \sum_{b = 1}^\infty g_1(b) , $$
nên chuỗi của $f * g$ hội tụ tuyệt đối. Để tìm giá trị của nó, hãy so sánh các tổng riêng:
$$ \sum_{a \le N} \frac{f(a)}{a^s} \sum_{b \le N} \frac{g(b)}{b^s} - \sum_{n \le N} \frac{(f * g)(n)}{n^s} = \sum_{\substack{a, b \le N \\ ab > N}} \frac{f(a) g(b)}{(ab)^s} . $$
Trong mỗi số hạng ở vế phải, $a > \sqrt N$ hoặc $b > \sqrt N$. Vậy giá trị tuyệt đối của vế phải không vượt quá $\sum_{a > \sqrt N} f_1(a) \sum_b g_1(b) + \sum_a f_1(a) \sum_{b > \sqrt N} g_1(b)$, và biểu thức này tiến tới 0 khi $N \to \infty$.
:::

Định lý nói về hội tụ tuyệt đối. Khi $F$ và $G$ chỉ hội tụ có điều kiện tại $s$, chứng minh hỏng ngay ở dòng đầu. Nhưng đẳng thức $F(s) G(s) = \sum (f * g)(n) n^{-s}$ vẫn đúng tại mỗi $s$ nằm bên phải hoành độ $\sigma_c$ của cả ba chuỗi. Ở đó ba hàm đều chỉnh hình, và đẳng thức đúng với $\sigma$ lớn.

## Ba chuỗi từ một chuỗi

Dãy hằng $\mathbf{1}$ có chuỗi $\zeta(s)$. Phần tử đơn vị $\varepsilon$ của tích chập, với $\varepsilon(1) = 1$ và $\varepsilon(n) = 0$ khi $n > 1$, có chuỗi 1. Nhờ định lý, mỗi đồng nhất thức của T1 trở thành một đẳng thức giữa các hàm.

::: proposition prop:ands-first-series (Các chuỗi của μ, Λ và φ)
Với $\sigma > 1$ ta có $\zeta(s) \ne 0$ và
$$ \sum_{n = 1}^\infty \frac{\mu(n)}{n^s} = \frac{1}{\zeta(s)} , \qquad \sum_{n = 1}^\infty \frac{\Lambda(n)}{n^s} = -\frac{\zeta'(s)}{\zeta(s)} . $$ {#eq:ands-mu-lambda}
Với $\sigma > 2$
$$ \sum_{n = 1}^\infty \frac{\varphi(n)}{n^s} = \frac{\zeta(s - 1)}{\zeta(s)} . $$ {#eq:ands-phi-series}
Cả ba chuỗi hội tụ tuyệt đối trong các nửa mặt phẳng này.
:::

::: proof
Vì $\lvert \mu(n) \rvert \le 1$, chuỗi thứ nhất hội tụ tuyệt đối với $\sigma > 1$. Theo @prop:arf-mobius-sum, $\mu * \mathbf{1} = \varepsilon$, nên tích của chuỗi thứ nhất với $\zeta(s)$ bằng 1. Nói riêng, $\zeta(s) \ne 0$.

Theo @ex:arf-mangoldt-inversion, $\Lambda * \mathbf{1} = \log$. Ta có $0 \le \Lambda(n) \le \log n$, và $\log n = O_\varepsilon(n^\varepsilon)$, nên chuỗi của $\Lambda$ hội tụ tuyệt đối với $\sigma > 1$. Theo @thm:ands-convergence, chuỗi của $\log n$ là $-\zeta'(s)$. Vậy chuỗi của $\Lambda$ nhân với $\zeta(s)$ là $-\zeta'(s)$.

Theo @prop:arf-phi-mobius, $\varphi = \mu * \mathrm{id}$. Chuỗi của $\mathrm{id}(n) = n$ là $\sum n^{1 - s} = \zeta(s - 1)$ với $\sigma > 2$.
:::

Tại $s = 2$, công thức thứ nhất nói rằng $\sum \frac{\mu(n)}{n^2} = \frac{6}{\pi^2} = 0.6079$. Mười số hạng đầu của tổng này cho $0.6163$. Bây giờ hãy nhìn công thức thứ hai từ phía hàm số. Thương $-\zeta'/\zeta$ có một cực điểm tại mỗi không điểm và tại mỗi cực điểm của $\zeta$. Còn một tổng của $\Lambda(n)$ là một phép đếm có trọng số các số nguyên tố. Đây là cây cầu giữa các số nguyên tố và các không điểm, và các Chương 3, 6 và 7 đi qua nó.

::: check chk:ands-uniqueness
1. Dãy nào có hàm $\zeta(s)^2 \cdot \frac{1}{\zeta(s)}$, và đây là đồng nhất thức nào của T1?
2. Tìm bốn hệ số đầu tiên của chuỗi Dirichlet của $\frac{1}{\zeta(s)^2}$.
3. $\sin s$ có thể là tổng của một chuỗi Dirichlet với $\sigma > 1$ không? Hãy xét $s$ thực.
:::

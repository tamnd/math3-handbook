---
title: "Định lý của Shannon, McMillan và Breiman"
source: content/N16-ergodic-theory/08-entropy/06-kse-smb.md
source_hash: "4ad1343e"
translator: agent
reviewed_by: ""
---

Entropy $h_\mu(T, \xi)$ là một giới hạn của các trung bình trên mọi điểm. Mục 8.1 hỏi về từng từ riêng lẻ: một từ điển hình có độ dài $n$ phải có xác suất $e^{-hn}$, sai khác một sai số nhỏ trong số mũ. Với một phép dịch Bernoulli, đây là luật mạnh số lớn, vì $-\log \mu(\xi_0^{n-1}(x))$ là tổng của các số hạng độc lập $-\log p_{x_j}$. Trong trường hợp tổng quát nó cũng là một tổng, nhưng các số hạng phụ thuộc vào $n$. Ta cần một hàm chặn tất cả các số hạng đó.

::: lemma lem:kse-maximal (Cận trên đúng của thông tin)
Cho $H(\xi) < \infty$, cho $\mathcal{A}_1 \subseteq \mathcal{A}_2 \subseteq \dots$ là các σ-đại số trong $\mathcal{B}$, và gọi $\mathcal{A}_\infty$ là σ-đại số mà chúng sinh ra. Khi đó
$$ \int \sup_n I(\xi \mid \mathcal{A}_n) \, d\mu \le H(\xi) + 1 , $$ {#eq:kse-chung}
và $I(\xi \mid \mathcal{A}_n) \to I(\xi \mid \mathcal{A}_\infty)$ hầu khắp nơi và trong $L^1(\mu)$.
:::

::: proof
Cho $A \in \xi$ và đặt $f_n = -\log \mu(A \mid \mathcal{A}_n)$. Trên $A$ hàm này là $I(\xi \mid \mathcal{A}_n)$. Với $t \ge 0$, gọi $B_n$ là tập các điểm mà $f_n > t$ và $f_1, \dots, f_{n-1} \le t$. Khi đó $B_n \in \mathcal{A}_n$, và
$$ \mu(A \cap B_n) = \int_{B_n} \mu(A \mid \mathcal{A}_n) \, d\mu \le e^{-t} \mu(B_n) . $$
Các tập $B_1, B_2, \dots$ rời nhau, và hợp của chúng là $\{ \sup_n f_n > t \}$. Vậy $\mu(A \cap \{ \sup_n f_n > t \})$ không quá $e^{-t}$, và nó cũng không quá $\mu(A)$. Với $a = \mu(A)$ ta có
$$ \int_A \sup_n f_n \, d\mu = \int_0^\infty \mu\big( A \cap \{ \sup_n f_n > t \} \big) \, dt \le \int_0^\infty \min(a, e^{-t}) \, dt = -a \log a + a . $$
Tổng theo $A$ là @eq:kse-chung.

Theo định lý Lévy (@thm:mconv-levy-upward) ta có $\mu(A \mid \mathcal{A}_n) \to \mu(A \mid \mathcal{A}_\infty)$ hầu khắp nơi, và giới hạn này dương hầu khắp nơi trên $A$. Vậy các lôgarit hội tụ hầu khắp nơi trên $A$. Cận trên đúng này khả tích, và hội tụ bị trội cho giới hạn trong $L^1(\mu)$.
:::

::: theorem thm:kse-smb (Shannon, McMillan và Breiman)
Cho $(X, \mathcal{B}, \mu, T)$ là một hệ ergodic và $\xi$ là một phân hoạch với $H(\xi) < \infty$. Khi đó
$$ -\frac1n \log \mu\big( \xi_0^{n-1}(x) \big) \to h_\mu(T, \xi) $$ {#eq:kse-smb}
với hầu mọi $x$, và trong $L^1(\mu)$. Đây là **định lý Shannon-McMillan-Breiman**.
:::

::: proof
Đặt $g_0 = I(\xi)$, $g_k = I(\xi \mid \xi_1^k)$ với $k \ge 1$, và $g = I(\xi \mid \xi_1^\infty)$. Theo @lem:kse-maximal ta có $g_k \to g$ hầu khắp nơi, và $\sup_k g_k$ khả tích. Tích phân của $g$ là $h_\mu(T, \xi)$ theo phần 2 của @prop:kse-rate. Quy tắc dây chuyền cho thông tin cho ta
$$ I(\xi_0^{n-1}) = I(\xi \mid \xi_1^{n-1}) + I(\xi_1^{n-1}) = g_{n-1} + I(\xi_0^{n-2}) \circ T , $$
trong đó phần 6 của @thm:kse-entropy-rules cho số hạng cuối. Lặp lại điều này, ta được
$$ -\log \mu\big( \xi_0^{n-1}(x) \big) = \sum_{j=0}^{n-1} g_{n-1-j}(T^j x) = \sum_{j=0}^{n-1} g(T^j x) + \sum_{j=0}^{n-1} (g_{n-1-j} - g)(T^j x) . $$ {#eq:kse-breiman}
Tổng thứ nhất chia cho $n$ dần tới $h_\mu(T, \xi)$ hầu khắp nơi và trong $L^1(\mu)$, theo @thm:bkh-birkhoff. Ta chứng minh rằng tổng thứ hai chia cho $n$ dần tới $0$.

Đặt $G_N = \sup_{k \ge N} \lvert g_k - g \rvert$. Các hàm này khả tích và giảm tới $0$ hầu khắp nơi, nên $\int G_N \, d\mu \to 0$. Với $n > N$ ta tách tổng tại $j = n - N$. Trong phần đầu, chỉ số $n - 1 - j$ không nhỏ hơn $N$, nên
$$ \frac1n \sum_{j=0}^{n-1} \lvert g_{n-1-j} - g \rvert \circ T^j \le \frac1n \sum_{j=0}^{n-N-1} G_N \circ T^j + \frac1n \sum_{j=n-N}^{n-1} G_0 \circ T^j . $$ {#eq:kse-breiman-split}
Tổng thứ nhất ở vế phải dần tới $\int G_N \, d\mu$ hầu khắp nơi. Tổng thứ hai có $N$ số hạng, và mỗi số hạng $\frac1n G_0(T^{n-i}x)$ dần tới $0$ hầu khắp nơi (@exr:bkh-next-term). Vậy giới hạn trên của vế trái không quá $\int G_N \, d\mu$ với mỗi $N$, và số này dần tới $0$. Tích phân của vế phải không quá $\int G_N \, d\mu + \frac Nn \int G_0 \, d\mu$, và điều này cho sự hội tụ trong $L^1(\mu)$.
:::

@fig:kse-smb cho thấy giới hạn này với một phép dịch Markov. Nếu $T$ không ergodic, cùng chứng minh đó cho giới hạn $\mathbb{E}[g \mid \mathcal{I}]$, trong đó $\mathcal{I}$ là [[invariant-sigma-algebra|σ-đại số bất biến]]. Giới hạn này có thể phụ thuộc vào $x$.

::: figure fig:kse-smb {fig=n16-kse-smb width=0.85}
Lượng thông tin trên mỗi ký hiệu, $-\frac1n \log_2 \mu(\xi_0^{n-1}(x))$, với $n \ge 32$, dọc theo mười dãy ngẫu nhiên của phép dịch Markov trong @ex:kse-rate. Một trong mười đường cong được vẽ đậm. Đường nằm ngang là entropy, $0.5575$ bit.
:::

::: corollary cor:kse-typical (Các từ điển hình)
Cho hệ là ergodic và $H(\xi) < \infty$. Đặt $h = h_\mu(T, \xi)$ và cho $0 < \varepsilon < 1$. Gọi một ô $C$ của $\xi_0^{n-1}$ là điển hình nếu
$$ e^{-n(h + \varepsilon)} \le \mu(C) \le e^{-n(h - \varepsilon)} . $$ {#eq:kse-typical}

1. Nếu $n$ lớn, các ô điển hình cùng nhau có độ đo lớn hơn $1 - \varepsilon$. Số các ô đó không nhỏ hơn $(1 - \varepsilon) \, e^{n(h - \varepsilon)}$ và không quá $e^{n(h + \varepsilon)}$.
2. Nếu $n$ lớn, bất kỳ họ nào gồm không quá $e^{n(h - 2\varepsilon)}$ ô cũng có tổng độ đo nhỏ hơn $2\varepsilon$.
:::

@exr:kse-typical yêu cầu chứng minh hệ quả này. Gọi $N_n$ là số từ ít nhất có độ dài $n$ với tổng khối lượng không nhỏ hơn $0.99$. Khi đó $\frac1n \log N_n \to h$, và điều này cũng đúng với mỗi khối lượng nằm giữa $0$ và $1$. Vậy khoảng $nh / \log 2$ bit là đủ để đánh số các từ điển hình, và ít bit hơn thì không đủ.

::: check chk:kse-smb
1. Với đồng xu $(0.9, 0.1)$, hãy viết $-\frac1n \log \mu(\xi_0^{n-1}(x))$ theo tỉ lệ các chữ số một trong từ $x_0 \dots x_{n-1}$. Luật nào cho giới hạn?
2. Cho $\mu$ là trung bình của các độ đo Bernoulli của $(\frac12, \frac12)$ và $(0.9, 0.1)$. Giới hạn trong @eq:kse-smb với một $x$ ngẫu nhiên là gì?
:::

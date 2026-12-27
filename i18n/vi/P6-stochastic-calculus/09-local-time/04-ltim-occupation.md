---
title: "Công thức thời gian lưu trú"
source: content/P6-stochastic-calculus/09-local-time/04-ltim-occupation.md
source_hash: "fb7e02a1"
translator: agent
reviewed_by: ""
---

Các thời gian địa phương tại mọi mức cùng nhau cho biết đồng hồ $\langle X \rangle$ được phân bổ ra sao dọc theo các mức.

::: theorem thm:ltim-occupation (Công thức thời gian lưu trú)
Cho $X$ là một semimartingale liên tục. Hầu chắc chắn, với mọi $t \ge 0$ và mọi hàm Borel $g \ge 0$ hoặc hàm Borel bị chặn $g$,
$$ \int_0^t g(X_s) \, d\langle X \rangle_s = \int_{\mathbb{R}} g(a) \, L^a_t \, da . $$ {#eq:ltim-occupation}
:::

::: proof
Cho $g \ge 0$ liên tục và có giá compact, và đặt $F(x) = \int_0^x \int_0^y g(u) \, du \, dy$. Khi đó $F \in C^2$ là hàm lồi, $F'_- = F'$ và $\mu(da) = g(a) \, da$. Công thức Itô (@thm:itof-ito) và @thm:ltim-ito-tanaka đều đúng hầu chắc chắn với mọi $t$, và so sánh hai công thức, ta được
$$ \frac12 \int_0^t g(X_s) \, d\langle X \rangle_s = \frac12 \int_{\mathbb{R}} g(a) \, L^a_t \, da \quad \text{với mọi } t . $$
Gọi $\mathcal{G}$ là họ đếm được các hàm lều $g_{q,r}(x) = (1 - \lvert x - q \rvert/r)^+$ với $q$ và $r > 0$ hữu tỉ. Tồn tại một tập có độ đo không $N$ sao cho ở ngoài $N$, đẳng thức đúng với mọi $g \in \mathcal{G}$ và mọi $t$.

Cố định $\omega \notin N$ và $t$, và so sánh hai độ đo $\nu_1(E) = \int_0^t \mathbf{1}_E(X_s) \, d\langle X \rangle_s$ và $\nu_2(E) = \int_E L^a_t \, da$ trên $\mathbb{R}$. Với $c < d$ hữu tỉ và $m \ge 1$, các hàm lều có độ rộng $r = (d - c)/2^m$ và tâm tại $c + jr$, $j = 1, \ldots, 2^m - 1$, cộng lại thành một hàm hình thang bằng $1$ trên $[c + r, d - r]$ và bằng $0$ ở ngoài $(c, d)$. Khi $m$ tăng, các hàm hình thang này tăng tới $\mathbf{1}_{(c, d)}$. Theo hội tụ đơn điệu (@thm:mct-monotone), $\nu_1((c, d)) = \nu_2((c, d))$. Cho $(c, d)$ tăng tới $\mathbb{R}$, ta được $\nu_2(\mathbb{R}) = \nu_1(\mathbb{R}) = \langle X \rangle_t < \infty$. Các khoảng mở có hai đầu hữu tỉ lập thành một π-hệ sinh ra các tập Borel, nên $\nu_1 = \nu_2$ theo @thm:salg-pi-lambda. Đó là @eq:ltim-occupation cho các hàm chỉ thị, và từ đó cho các hàm đơn giản, cho các hàm Borel $g \ge 0$ theo hội tụ đơn điệu, và cho các hàm Borel bị chặn $g$ bằng cách tách $g = g^+ - g^-$.
:::

Ta gọi @eq:ltim-occupation là **công thức thời gian lưu trú**. Có ngay hai hệ quả. Với $g = \mathbf{1}_{\{a\}}$, vế phải bằng $0$, nên
$$ \int_0^t \mathbf{1}\{X_s = a\} \, d\langle X \rangle_s = 0 . $$ {#eq:ltim-level-set}
Vậy martingale địa phương $\int \mathbf{1}\{X_s = a\} \, dM_s$ có móc bằng $0$, nên nó đồng nhất bằng không, theo @cor:qvs-bracket-zero. Thay đổi giá trị của $\operatorname{sgn}$ tại $0$ chỉ làm $\int \operatorname{sgn}(X - a) \, dX$ thay đổi một bội của $\int \mathbf{1}\{X = a\} \, dA$. Với một martingale địa phương, quy ước này không có ảnh hưởng gì; với một quá trình có độ trôi thì có thể có ảnh hưởng (Mục 9.5).

Với chuyển động Brown, $\langle B \rangle_t = t$, và @eq:ltim-occupation nói rằng $a \mapsto L^a_t$ là một mật độ của độ đo lưu trú, tức là thời gian ở trong mỗi tập Borel $E$ cho đến $t$:
$$ \int_0^t \mathbf{1}_E(B_s) \, ds = \int_E L^a_t \, da . $$
@fig:ltim-density cho thấy mật độ này cho quỹ đạo của @ex:ltim-one-path. Với $g = 1$, $\int L^a_t \, da = t$. Trên lưới, các tổng của @alg:ltim-tanaka tại các mức $a = 0.01 j$ cho $\sum_j L^a_1 \cdot 0.01 = 0.9970$, so với $1$. Theo định lý Fubini (@thm:fub-fubini), cũng có $\int \mathbb{E} L^a_t \, da = t$. Với $g = \mathbf{1}_{(a - \varepsilon, a + \varepsilon)}$, ước lượng bằng dải của Mục 9.1 là một trung bình của các thời gian địa phương:
$$ \frac{1}{2 \varepsilon} \int_0^t \mathbf{1}\{\lvert B_s - a \rvert < \varepsilon\} \, ds = \frac{1}{2 \varepsilon} \int_{a - \varepsilon}^{a + \varepsilon} L^b_t \, db . $$ {#eq:ltim-band-average}
Nó dần tới $L^a_t$ khi $\varepsilon \to 0$ nếu $b \mapsto L^b_t$ liên tục tại $a$. Đó là chủ đề của mục sau.

::: figure fig:ltim-density {fig=p6-ltim-density width=0.75}
Các thời gian địa phương $a \mapsto L^a_1$ của quỹ đạo của @ex:ltim-one-path tại các mức $a = 0.01 j$ (nét liền), và thời gian mà quỹ đạo ở trong mỗi khoảng có độ dài $0.05$, chia cho $0.05$ (đường bậc thang). Thời gian địa phương lớn nhất là $2.0199$, tại $a = -0.15$.
:::

::: check chk:ltim-occupation
1. Cho $\sigma > 0$ và $X = \sigma B$. Dùng @eq:ltim-occupation cho $X$ và cho $B$ để chứng tỏ rằng $L^a_t(\sigma B) = \sigma L^{a/\sigma}_t(B)$ với hầu hết mọi $a$. Kiểm tra lại bằng công thức Tanaka.
2. Cho $C \subset \mathbb{R}$ là tập Cantor. $B$ ở trong $C$ bao lâu?
:::

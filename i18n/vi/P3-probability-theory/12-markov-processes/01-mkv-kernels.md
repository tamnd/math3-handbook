---
title: Hạch
source: content/P3-probability-theory/12-markov-processes/01-mkv-kernels.md
source_hash: "1cb1a283"
translator: agent
reviewed_by: ""
---

Trong xích AR(1), trạng thái kế tiếp là $aX_n + \varepsilon_{n+1}$, với nhiễu độc lập với quá khứ. Vậy khi biết $X_0, \ldots, X_n$, phân phối của $X_{n+1}$ là $\mathcal{N}(aX_n, 1)$, và nó chỉ phụ thuộc vào $X_n$. Quy tắc “từ $x$, đi tới một điểm rút từ $\mathcal{N}(ax, 1)$” là một hạch xác suất từ $\mathbb{R}$ đến $\mathbb{R}$ (@def:cexp-kernel). Nó đóng vai trò của ma trận chuyển.

::: definition def:mkv-kernel (Hạch Markov)
Cho $(E, \mathcal{E})$ là một không gian đo được. Một **hạch Markov** trên $E$ là một hạch xác suất $P$ từ $E$ đến $E$. Một dãy $(X_n)_{n \ge 0}$ nhận giá trị trong $E$, thích nghi với một bộ lọc $(\mathcal{F}_n)$, là một xích Markov với hạch $P$ nếu
$$ \mathbb{P}(X_{n+1} \in B \mid \mathcal{F}_n) = P(X_n, B) \quad \text{hầu chắc chắn, với mỗi } n \ge 0 \text{ và } B \in \mathcal{E} . $$ {#eq:mkv-chain}
Phân phối của $X_0$ là phân phối ban đầu.
:::

::: lean def:mkv-kernel
:::

Trên một tập đếm được $S$ với mọi tập con đều đo được, một hạch là một ma trận chuyển: $P(x, y) = P(x, \{y\})$, và $P(x, B) = \sum_{y \in B} P(x, y)$. Với $\mathcal{F}_n = \sigma(X_0, \ldots, X_n)$, @eq:mkv-chain là tính chất Markov của P1, @def:markov-chain.

Một hạch tác động lên các hàm đo được bị chặn $f$ từ bên phải và lên các phân phối $\mu$ từ bên trái:
$$ Pf(x) = \int_E f(y) \, P(x, dy) , \qquad \mu P(B) = \int_E P(x, B) \, \mu(dx) . $$
Ở đây $Pf(x)$ là trung bình của $f$ sau một bước từ $x$, và $\mu P$ là phân phối sau một bước từ phân phối $\mu$. Trên một tập đếm được, đây là vectơ cột $Pf$ và vectơ hàng $\mu P$. Hai hạch hợp thành theo
$$ PQ(x, B) = \int_E Q(y, B) \, P(x, dy) , $$
tức là một bước theo $P$ rồi một bước theo $Q$. Trên một tập đếm được, $PQ$ là tích ma trận.

::: example ex:mkv-ar1 (Hạch của xích AR(1))
Với $P(x, \cdot) = \mathcal{N}(ax, 1)$ và $f(y) = y$, ta có $Pf(x) = ax$. Với $f(y) = y^2$, $Pf(x) = a^2 x^2 + 1$, mômen bậc hai của $\mathcal{N}(ax, 1)$. Từ $x$, xích ở tại $a^n x + \sum_{k=1}^{n} a^{n-k} \varepsilon_k$ sau $n$ bước, nên
$$ P^n(x, \cdot) = \mathcal{N}\Big( a^n x, \, \frac{1 - a^{2n}}{1 - a^2} \Big) \quad \text{với } a^2 \ne 1 . $$
Với $\lvert a \rvert < 1$, phân phối này tiến tới $\pi = \mathcal{N}\big(0, \frac{1}{1 - a^2}\big)$ với mỗi $x$. Với $a = 0.5$, phương sai của $\pi$ là $\frac43$, giá trị trong bảng mở đầu. Phân phối $\pi$ là dừng: nếu $X_0 \sim \pi$ thì $aX_0 + \varepsilon_1$ có phân phối chuẩn với trung bình $0$ và phương sai $\frac{a^2}{1 - a^2} + 1 = \frac{1}{1 - a^2}$. Vậy $\pi P = \pi$.
:::

@fig:mkv-kernel vẽ hạch này và các lũy thừa của nó.

::: figure fig:mkv-kernel {fig=p3-mkv-kernel width=1.0 panels=2}
Hạch của xích AR(1) với $a = 0.5$. (a) Các hàm mật độ của $P(x, \cdot) = \mathcal{N}(x / 2, 1)$ với $x = -4, -2, 0, 2, 4$. (b) Các phân phối $\delta_3 P^n$ của $X_n$ xuất phát từ $X_0 = 3$, với $n = 1, 2, 4, 8$, cùng phân phối dừng $\mathcal{N}(0, \frac43)$ vẽ nét đứt. Đến $n = 8$, hai đường cong chênh nhau ít hơn $0.01$.
:::

::: proposition prop:mkv-kernel-compose (Hợp thành các hạch)
Cho $P$ và $Q$ là các hạch Markov trên $E$, cho $f$ bị chặn và đo được, và cho $\mu$ là một phân phối trên $E$.

1. $Pf$ bị chặn và đo được, và $PQ$ là một hạch Markov.
2. $(PQ) f = P(Qf)$, $\mu(PQ) = (\mu P) Q$, và $\int Pf \, d\mu = \int f \, d(\mu P)$.
3. Nếu $(X_n)$ là một xích Markov với hạch $P$, thì $\mathbb{E}[f(X_{n+m}) \mid \mathcal{F}_n] = P^m f(X_n)$ với $m \ge 0$.
:::

::: proof
Với phần 1, $P\mathbf{1}_B(x) = P(x, B)$ đo được theo định nghĩa của hạch. Theo tính tuyến tính, $Pf$ đo được với mỗi $f$ đơn giản. Một hàm đo được bị chặn $f \ge 0$ là giới hạn tăng của các hàm đơn giản (N6, @thm:mfn-simple-approx), nên $Pf$ đo được theo hội tụ đơn điệu (N6, @thm:mct-monotone). Viết $f = f^+ - f^-$ cho trường hợp tổng quát. Bây giờ $PQ(x, B) = P(Q\mathbf{1}_B)(x)$ đo được theo $x$, và nó cộng tính đếm được theo $B$ nhờ hội tụ đơn điệu, với $PQ(x, E) = 1$.

Với phần 2, hai vế của mỗi đẳng thức đều tuyến tính theo $f$ và chuyển qua các giới hạn tăng. Vậy chỉ cần kiểm tra chúng với $f = \mathbf{1}_B$, khi đó $(PQ)\mathbf{1}_B = P(Q\mathbf{1}_B)$ chính là định nghĩa của $PQ$. Đẳng thức $\int Pf \, d\mu = \int f \, d(\mu P)$ suy ra theo cùng cách, và với $f = Q(\cdot, B)$ nó cho $\mu(PQ) = (\mu P)Q$.

Với phần 3, @eq:mkv-chain nói rằng $\mathbb{E}[\mathbf{1}_B(X_{n+1}) \mid \mathcal{F}_n] = P\mathbf{1}_B(X_n)$. Các hàm đơn giản và hội tụ đơn điệu cho kỳ vọng có điều kiện mở rộng nó thành $\mathbb{E}[f(X_{n+1}) \mid \mathcal{F}_n] = Pf(X_n)$. Khi đó, theo quy tắc tháp và quy nạp theo $m$,
$$ \mathbb{E}[f(X_{n+m+1}) \mid \mathcal{F}_n] = \mathbb{E}\big[ \mathbb{E}[f(X_{n+m+1}) \mid \mathcal{F}_{n+m}] \bigm| \mathcal{F}_n \big] = \mathbb{E}[Pf(X_{n+m}) \mid \mathcal{F}_n] = P^m (Pf)(X_n) . $$
Theo phần 2, $P^m(Pf) = P^{m+1} f$.
:::

::: lean prop:mkv-kernel-compose
:::

Phần 3 với $f = \mathbf{1}_{\{y\}}$ trên một tập đếm được cho $\mathbb{P}(X_{n+m} = y \mid X_n = x) = P^m(x, y)$, và $P^{m+k} = P^m P^k$ là phương trình Chapman-Kolmogorov (P1, @thm:chapman-kolmogorov). Các hàm Go `KernelApply`, `MeasureApply` và `Compose` tác động trên một tập hữu hạn. Với bước ngẫu nhiên có ma trận dưới đây và $f = (1, 2, 4)$, chúng cho $Pf = (1.5, 2.25, 3)$ và $P^2 f = P(Pf) = (1.875, 2.25, 2.625)$:
$$ P = \begin{pmatrix} 0.5 & 0.5 & 0 \\ 0.25 & 0.5 & 0.25 \\ 0 & 0.5 & 0.5 \end{pmatrix} , \qquad P^2 = \begin{pmatrix} 0.375 & 0.5 & 0.125 \\ 0.25 & 0.5 & 0.25 \\ 0.125 & 0.5 & 0.375 \end{pmatrix} . $$

::: check chk:mkv-kernels
1. Với hạch AR(1) với $a = 0.5$, hãy tìm $P^2 f(x)$ với $f(y) = y^2$ theo hai cách: bằng cách áp dụng $P$ hai lần, và từ phân phối $P^2(x, \cdot)$.
2. Với ma trận $P$ ở trên, hãy kiểm tra rằng $\pi = (\frac14, \frac12, \frac14)$ thỏa mãn $\pi P = \pi$.
3. Vì sao hạch $P(x, \cdot) = \delta_{2x}$ trên $\mathbb{R}$ là một hạch Markov? Nó cho xích nào?
:::

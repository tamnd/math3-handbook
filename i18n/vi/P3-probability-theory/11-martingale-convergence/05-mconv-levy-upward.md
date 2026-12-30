---
title: Định lý đi lên của Lévy
source: content/P3-probability-theory/11-martingale-convergence/05-mconv-levy-upward.md
source_hash: "fd2f387a"
translator: agent
reviewed_by: ""
---

Cho $U$ có phân phối đều trên $[0, 1)$, và cho $\mathcal{D}_n$ là σ-đại số của $2^n$ khoảng nhị phân $[j 2^{-n}, (j + 1) 2^{-n})$, để $\mathcal{D}_n$ chứa $n$ chữ số nhị phân đầu tiên của $U$. Với một hàm khả tích $f$, dự đoán $\mathbb{E}[f(U) \mid \mathcal{D}_n]$ là trung bình của $f$ trên khoảng nhị phân có độ dài $2^{-n}$ chứa $U$. Lấy $f(u) = u^2$ và $U = 0.7$. Hàm Go `DyadicMean` cho các trung bình này:

| $n$ | $0$ | $1$ | $2$ | $4$ | $8$ |
|---|---|---|---|---|---|
| trung bình của $u^2$ | $0.333333$ | $0.583333$ | $0.395833$ | $0.516927$ | $0.491643$ |

Chúng tiến tới $f(0.7) = 0.49$. Với $f = 1_{[0, 1/3)}$, trung bình bằng $1$ trên các khoảng nằm trong $[0, \frac13)$ và bằng $0$ trên các khoảng nằm trong $[\frac13, 1)$. Vì $\frac13$ không là một số hữu tỉ nhị phân, mỗi $u \ne \frac13$ nằm trong một trong các khoảng này với mỗi $n$ đủ lớn, nên các trung bình dần tới $f(u)$. @fig:mconv-levy-upward minh họa cả hai hiện tượng. Các dự đoán tạo thành một martingale đóng, và định lý cho biết nó đi về đâu.

::: figure fig:mconv-levy-upward {fig=p3-mconv-levy-upward width=1.0 panels=2}
Các trung bình nhị phân của $f = 1_{[0, 1/3)}$. (a) $f$ và các trung bình của nó trên $4$, $16$ và $64$ khoảng. Chỉ khoảng chứa $\frac13$ có giá trị nằm giữa $0$ và $1$. (b) $\mathbb{E}[f(U) \mid \mathcal{D}_n]$ theo $n$ cho hai mươi điểm đều $U$ với hạt giống numpy $4$. Mỗi quỹ đạo đạt tới $0$ hoặc $1$ và ở lại đó.
:::

::: theorem thm:mconv-levy-upward (Định lý đi lên của Lévy)
Cho $X$ khả tích, cho $(\mathcal{F}_n)$ là một bộ lọc, và cho $\mathcal{F}_\infty = \sigma\big(\bigcup_n \mathcal{F}_n\big)$. Khi đó
$$ \mathbb{E}[X \mid \mathcal{F}_n] \to \mathbb{E}[X \mid \mathcal{F}_\infty] \qquad \text{hầu chắc chắn và trong } L^1 . $$
:::

::: proof
Viết $X = X^+ - X^-$, và chứng minh khẳng định cho từng phần. Vậy giả sử $X \ge 0$. Martingale $X_n = \mathbb{E}[X \mid \mathcal{F}_n]$ đóng bởi $X$, nên theo @thm:mconv-ui nó hội tụ hầu chắc chắn và trong $L^1$ tới một giới hạn $X_\infty$. Mỗi $X_n$ đều $\mathcal{F}_\infty$-đo được, nên $X_\infty$ cũng $\mathcal{F}_\infty$-đo được. Cố định $n$ và $A \in \mathcal{F}_n$. Như trong chứng minh của @thm:mconv-ui, sự hội tụ trong $L^1$ cho
$$ \mathbb{E}[X_\infty ; A] = \mathbb{E}[X_n ; A] = \mathbb{E}[X ; A] . $$
Vậy các độ đo hữu hạn $A \mapsto \mathbb{E}[X_\infty ; A]$ và $A \mapsto \mathbb{E}[X ; A]$ trùng nhau trên $\bigcup_n \mathcal{F}_n$. Lớp này chứa $\Omega$, và nó là một π-hệ, vì các $\mathcal{F}_n$ tăng. Theo định lý π-λ (N6, @thm:salg-pi-lambda), hai độ đo trùng nhau trên $\mathcal{F}_\infty$. Do đó $X_\infty = \mathbb{E}[X \mid \mathcal{F}_\infty]$.
:::

::: lean thm:mconv-levy-upward
:::

Tên gọi **định lý đi lên của Lévy** nói đến các σ-đại số tăng. @sec:mconv-backward xét các σ-đại số giảm. Nếu $X$ là $\mathcal{F}_\infty$-đo được thì giới hạn chính là $X$: khi có đủ thông tin, các dự đoán trở nên chính xác.

::: proposition prop:mconv-dyadic (Các trung bình nhị phân hội tụ) {lean="none: thư viện này chưa định nghĩa lọc nhị phân của khoảng đơn vị"}
Cho $f$ khả tích trên $[0, 1)$, và cho $f_n(u)$ là trung bình của $f$ trên khoảng nhị phân có độ dài $2^{-n}$ chứa $u$. Khi đó $f_n(u) \to f(u)$ với hầu hết $u$, và $\int_0^1 \lvert f_n - f \rvert \, du \to 0$. Nếu $f \in L^2$ thì cũng có $\int_0^1 (f_n - f)^2 \, du \to 0$.
:::

::: proof
Trên $\big([0, 1), \text{Lebesgue}\big)$ với $U(u) = u$, ta có $f_n = \mathbb{E}[f \mid \mathcal{D}_n]$. Mỗi khoảng mở trong $[0, 1)$ là một hợp đếm được của các khoảng nhị phân, nên $\sigma\big(\bigcup_n \mathcal{D}_n\big)$ là σ-đại số Borel, và $f$ đo được đối với nó. @thm:mconv-levy-upward cho hai khẳng định đầu. Với $f \in L^2$, $(f_n)$ bị chặn trong $L^2$ (@sec:mconv-ui), nên nó hội tụ trong $L^2$ theo @prop:mconv-lp, và giới hạn lại là $f$.
:::

Đây là một dạng nhị phân của định lý vi phân Lebesgue (N6, @thm:ldiff-lebesgue-differentiation), định lý này dùng mọi khoảng quanh $u$ thay cho các khoảng nhị phân. Nó thực hiện lời hứa của Chương 9: sai số trong bảng ở phần mở đầu của Chương 9 dần tới $0$ với mỗi $X \in L^2$, chứ không chỉ với $X(\omega) = \omega + \frac12 \sin(4\pi\omega)$. Định lý không nói gì về tốc độ. Bảng đó cho thấy một sai số gần $1.3146 \cdot 2^{-k}$ từ $k = 4$ trở đi với một $X$ trơn, và với $f = 1_{[0, 1/3)}$, sai số $L^1$ không quá $2^{-n}$.

Bình Pólya cho một ví dụ thứ hai. Cho $\mathcal{F}_n$ chứa $n$ lần rút đầu tiên. Giới hạn $M_\infty$ là $\mathcal{F}_\infty$-đo được, nên @thm:mconv-levy-upward cho $\mathbb{E}[g(M_\infty) \mid \mathcal{F}_n] \to g(M_\infty)$ với mỗi hàm đo được bị chặn $g$. Với $g(x) = x$, đây lại là $M_n \to M_\infty$. Với một hàm chỉ thị $g$, nó nói rằng xác suất có điều kiện của một biến cố về giới hạn dần tới $0$ hoặc $1$. Mục tiếp theo đi theo ý tưởng này.

::: check chk:mconv-levy-upward
1. Tính $\mathbb{E}[U^2 \mid \mathcal{D}_1]$ như một hàm của $U$, và kiểm tra giá trị $0.583333$ tại $U = 0.7$.
2. Cho $\mathcal{F}_n = \mathcal{F}_0$ với mỗi $n$. Khi đó @thm:mconv-levy-upward nói gì?
3. Với những $f$ nào thì $f_n = f$ với mỗi $n \ge N$?
:::

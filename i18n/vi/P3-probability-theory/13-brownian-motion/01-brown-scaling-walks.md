---
title: Bước ngẫu nhiên nhìn từ xa
source: content/P3-probability-theory/13-brownian-motion/01-brown-scaling-walks.md
source_hash: "a2a1724e"
translator: agent
reviewed_by: ""
---

Cho $\xi_1, \xi_2, \ldots$ độc lập với $\mathbb{P}(\xi_k = 1) = \mathbb{P}(\xi_k = -1) = \frac12$, cho $S_0 = 0$ và $S_k = \xi_1 + \cdots + \xi_k$. Với $n \ge 1$ bước ngẫu nhiên co giãn là
$$ W_n(t) = \frac{S_{\lfloor nt \rfloor}}{\sqrt{n}} \qquad (t \ge 0) . $$ {#eq:brown-rescaled}
Thời gian chạy nhanh hơn $n$ lần, và không gian co lại $\sqrt{n}$ lần. Chỉ có hệ số $\sqrt{n}$ giữ cho phương sai $\operatorname{Var} W_n(1) = 1$ cố định. Một hệ số $n^{-a}$ với $a > \frac12$ đưa $W_n(1)$ về $0$, còn một hệ số với $a < \frac12$ làm phương sai của nó tăng không bị chặn.

Hàm Go `RescaledWalk` chạy $100\,000$ bước ngẫu nhiên với $n = 100$ từ hạt giống $1$. Các phương sai mẫu của $W_n(0.3)$ và $W_n(0.7)$ là $0.3004$ và $0.6998$, và hiệp phương sai mẫu của chúng là $0.3016$. Chính xác, với $j \le k$,
$$ \operatorname{Cov}(S_j, S_k) = \operatorname{Var}(S_j) + \operatorname{Cov}(S_j, S_k - S_j) = j , $$
vì $S_k - S_j$ độc lập với $S_j$. Vậy $\operatorname{Cov}(S_j, S_k) = \min(j, k)$, và $\operatorname{Cov}\big(W_n(s), W_n(t)\big) = \min(s, t)$ khi $ns$ và $nt$ là số nguyên. Trong trường hợp tổng quát nó bằng $\min(\lfloor ns \rfloor, \lfloor nt \rfloor)/n$, sai khác $\min(s, t)$ ít hơn $1/n$.

## Giới hạn của các phân phối hữu hạn chiều

Với một thời điểm $t$, định lý giới hạn trung tâm cho $W_n(t) \Rightarrow N(0, t)$: $S_{\lfloor nt \rfloor} / \sqrt{\lfloor nt \rfloor}$ dần tới $N(0, 1)$, và $\sqrt{\lfloor nt \rfloor / n} \to \sqrt{t}$. Với nhiều thời điểm ta dùng phương pháp Cramér-Wold của Chương 6.

::: proposition prop:brown-walk-fdd (Các giới hạn hữu hạn chiều của bước ngẫu nhiên)
Cho $0 \le t_1 < t_2 < \cdots < t_m$. Khi đó
$$ \big(W_n(t_1), \ldots, W_n(t_m)\big) \Rightarrow N(0, \Sigma) , \qquad \Sigma_{ij} = \min(t_i, t_j) . $$
:::

::: proof
Cho $t_0 = 0$, và cho $D_n = (D_{n,1}, \ldots, D_{n,m})$ với $D_{n,i} = W_n(t_i) - W_n(t_{i-1})$. Số gia $D_{n,i}$ là tổng của $m_i = \lfloor nt_i \rfloor - \lfloor nt_{i-1} \rfloor$ bước, chia cho $\sqrt{n}$, và $m$ khối bước này rời nhau. Vậy các $D_{n,i}$ độc lập, và với $u \in \mathbb{R}^m$,
$$ \mathbb{E}\big[e^{i \langle u, D_n \rangle}\big] = \prod_{i=1}^{m} \cos\Big(\frac{u_i}{\sqrt{n}}\Big)^{m_i} . $$
Khi $n \to \infty$, $m_i / n \to t_i - t_{i-1}$ và $\log \cos x = -\frac{x^2}{2} + O(x^4)$. Vậy $m_i \log \cos(u_i / \sqrt{n}) \to -\frac12 u_i^2 (t_i - t_{i-1})$, và tích dần tới $\exp\big(-\frac12 \sum_i u_i^2 (t_i - t_{i-1})\big)$. Đây là hàm đặc trưng của một vectơ $D$ có các tọa độ độc lập $D_i \sim N(0, t_i - t_{i-1})$. Theo phần 3 của phương pháp Cramér-Wold (@thm:chf-cramer-wold), $D_n \Rightarrow D$.

Vectơ $\big(W_n(t_i)\big)_i$ là $A D_n$, trong đó $A$ là ma trận tam giác dưới gồm các số một. Ánh xạ $x \mapsto Ax$ liên tục, nên $A D_n \Rightarrow AD$ theo định lý ánh xạ liên tục (@thm:wconv-mapping). Theo phần 2 của @prop:lind-gaussian-linear, $AD \sim N(0, A \Lambda A^{\mathsf T})$ với $\Lambda = \operatorname{diag}(t_i - t_{i-1})$, và
$$ (A \Lambda A^{\mathsf T})_{ij} = \sum_{k \le \min(i, j)} (t_k - t_{k-1}) = \min(t_i, t_j) . $$
:::

::: lean prop:brown-walk-fdd
:::

Chứng minh chỉ dùng kỳ vọng $0$ và phương sai $1$ của các bước, qua $\log \cos x \approx -x^2/2$. Nếu thay phép tính này bằng định lý giới hạn trung tâm của Chương 6, cùng giới hạn đó đúng cho mọi dãy bước có kỳ vọng $0$ và phương sai $1$. Giới hạn quên phân phối của các bước. Tính phổ quát này là một lý do khiến đối tượng giới hạn quan trọng.

## Bachelier và Einstein

Giới hạn này được phát hiện hai lần một cách độc lập. Năm 1900 Bachelier mô hình hóa giá của một trái phiếu trên sở giao dịch Paris như giới hạn của một trò chơi công bằng. Ông tìm ra phân phối chuẩn với phương sai tỉ lệ với $t$ cho các số gia của nó, và công thức $2\,\mathbb{P}(X_t \ge a)$ cho xác suất để giá đạt $a$ không muộn hơn thời điểm $t$ [@bachelier1900]. Năm 1905 Einstein giải thích chuyển động của các hạt phấn hoa trong nước, mà Brown đã quan sát năm 1827, bằng các va chạm của phân tử. Ông suy ra phương trình nhiệt cho hàm mật độ của một hạt, nên độ dời của nó tại thời điểm $t$ có phân phối chuẩn với phương sai $2Dt$ [@einstein1905]. Perrin đo $D$ năm 1908 và từ đó đo số Avogadro. Cả hai người đều làm việc với các phân phối tại hữu hạn thời điểm. Một mô hình của quỹ đạo liên tục ngẫu nhiên chỉ đến với Wiener năm 1923.

@prop:brown-walk-fdd cố định các phân phối tại hữu hạn thời điểm. Nó không nói gì về quỹ đạo như một tổng thể. Bảng mở đầu hỏi về $\max_{t \le 1} W_n(t)$, đại lượng phụ thuộc vào mọi thời điểm cùng lúc. @sec:brown-paths và @sec:brown-martingales quay lại với cực đại.

::: check chk:brown-scaling-walks
1. Tìm $\operatorname{Cov}\big(W_n(0.25), W_n(0.75)\big)$ với $n = 100$ và với $n = 10$.
2. Vì sao $\big(W_n(\frac12), W_n(1) - W_n(\frac12)\big)$ dần tới một cặp biến độc lập có phân phối $N(0, \frac12)$?
3. Cho các bước $\xi_k$ có phân phối $N(0, 1)$. Khi đó phân phối của $\big(W_n(t_1), \ldots, W_n(t_m)\big)$ có đúng là Gauss với mọi $n$ không? Hiệp phương sai của nó có đúng bằng $\min(t_i, t_j)$ không?
:::

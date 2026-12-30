---
title: Sự tồn tại nhờ phép chiếu
source: content/P3-probability-theory/09-conditional-expectations/02-cexp-projection.md
source_hash: "f1759956"
translator: agent
reviewed_by: ""
---

N6 đã thu được $\mathbb{E}[X \mid \mathcal{G}]$ từ định lý Radon-Nikodym. Với một biến có mômen cấp hai hữu hạn, có một cách ngắn hơn, cách này cũng giải thích tên gọi “dự đoán tốt nhất”: chiếu $X$ lên các biến mà thông tin xác định. Sau đó các giới hạn đơn điệu đạt tới mọi $X$ khả tích.

## Không gian các biến đã biết

Cho $L^2 = L^2(\Omega, \mathcal{F}, \mathbb{P})$, với tích trong $\langle X, Z \rangle = \mathbb{E}[XZ]$. Nó là một không gian Hilbert theo định lý Riesz-Fischer (N6, @thm:lsp-riesz-fischer). Cho $L^2(\mathcal{G})$ là tập các lớp trong $L^2$ chứa một biến $\mathcal{G}$-đo được. Nó là một không gian con, và nó đóng. Cho $Z_n \in L^2(\mathcal{G})$ là $\mathcal{G}$-đo được và hội tụ tới $Z$ trong $L^2$. Khi đó $Z_n \to Z$ theo xác suất, và một dãy con hội tụ hầu chắc chắn (@prop:pexp-subsequence). Biến $Z' = \limsup_k Z_{n_k}$, được đặt bằng $0$ ở nơi nó vô hạn, là $\mathcal{G}$-đo được và bằng $Z$ hầu chắc chắn. Vậy lớp của $Z$ nằm trong $L^2(\mathcal{G})$.

Trong ví dụ mở đầu, $L^2(\mathcal{G}_k)$ là không gian các hàm bậc thang trên $2^k$ khoảng nhị phân, có số chiều $2^k$. Giá trị trung bình trên mỗi khoảng là phép chiếu trực giao lên không gian này. P1 đã vẽ cùng hình ảnh đó cho $\sigma(Z)$ trong @fig:ce-projection.

::: theorem thm:cexp-l2-projection (Kỳ vọng có điều kiện như một phép chiếu)
Cho $X \in L^2$, và cho $Y$ là phép chiếu trực giao của $X$ lên $L^2(\mathcal{G})$. Khi đó $Y$ là một phiên bản của $\mathbb{E}[X \mid \mathcal{G}]$.
:::

::: proof
Theo định lý phép chiếu (N6, @thm:lsp-projection, phần 3), $Y \in L^2(\mathcal{G})$, nên ta có thể chọn $Y$ là $\mathcal{G}$-đo được, và $X - Y$ trực giao với $L^2(\mathcal{G})$. Với $G \in \mathcal{G}$, hàm chỉ thị $\mathbf{1}_G$ nằm trong $L^2(\mathcal{G})$, nên $\mathbb{E}[(X - Y) \mathbf{1}_G] = 0$, và đó chính là @eq:cexp-defining. Cuối cùng $Y \in L^2 \subseteq L^1$, vì $\mathbb{E}\lvert Y \rvert \le (\mathbb{E}[Y^2])^{1/2}$.
:::

::: lean thm:cexp-l2-projection
:::

Định lý phép chiếu cũng nói rằng $Y$ là điểm của $L^2(\mathcal{G})$ gần $X$ nhất. Theo ngôn ngữ dự đoán:

::: proposition prop:cexp-best-predictor (Dự đoán tốt nhất theo bình phương trung bình)
Cho $X \in L^2$. Với mỗi $Z$ là $\mathcal{G}$-đo được với $\mathbb{E}[Z^2] < \infty$,
$$ \mathbb{E}\big[(X - Z)^2\big] = \mathbb{E}\big[(X - \mathbb{E}[X \mid \mathcal{G}])^2\big] + \mathbb{E}\big[(\mathbb{E}[X \mid \mathcal{G}] - Z)^2\big] . $$
Vậy $\mathbb{E}[X \mid \mathcal{G}]$ có sai số bình phương trung bình nhỏ nhất trong số các $Z$ như vậy, và nó là biến duy nhất như vậy, sai khác một tập có độ đo không.
:::

::: proof
Đặt $Y = \mathbb{E}[X \mid \mathcal{G}]$. Khi đó $X - Y$ trực giao với $Y - Z \in L^2(\mathcal{G})$, và công thức là định lý Pythagore cho $X - Z = (X - Y) + (Y - Z)$. Số hạng cuối bằng $0$ chỉ khi $Z = Y$ hầu chắc chắn.
:::

::: lean prop:cexp-best-predictor
:::

Với $\mathcal{G} = \sigma(W)$, đây là @thm:best-predictor của P1. Bảng ở phần mở đầu cho các sai số nhỏ nhất với các σ-đại số $\mathcal{G}_k$. Khi $\mathcal{G}_k$ lớn lên, $L^2(\mathcal{G}_k)$ lớn lên, nên sai số chỉ có thể giảm.

## Biến khả tích

::: theorem thm:cexp-existence-l1 (Sự tồn tại cho biến khả tích)
Cho $X$ khả tích. Khi đó $\mathbb{E}[X \mid \mathcal{G}]$ tồn tại. Nếu $X \ge 0$, thì $\mathbb{E}[X \mid \mathcal{G}] \ge 0$ hầu chắc chắn.
:::

::: proof
Trước hết cho $X \in L^2$ với $X \ge 0$, và cho $Y$ là phép chiếu. Tập $G = \{Y < 0\}$ thuộc $\mathcal{G}$, và $\mathbb{E}[Y \mathbf{1}_G] = \mathbb{E}[X \mathbf{1}_G] \ge 0$. Một biến âm trên $G$ có tích phân âm trên $G$ trừ khi $\mathbb{P}(G) = 0$. Vậy $Y \ge 0$ hầu chắc chắn. Áp dụng cho các hiệu, phép chiếu bảo toàn thứ tự: nếu $X \le X'$ trong $L^2$, thì $Y \le Y'$ hầu chắc chắn.

Tiếp theo cho $X \ge 0$ khả tích. Các biến $X_n = \min(X, n)$ bị chặn, nên chúng nằm trong $L^2$, và chúng tăng tới $X$. Cho $Y_n$ là các phép chiếu của chúng. Theo bước thứ nhất, $0 \le Y_1 \le Y_2 \le \cdots$ bên ngoài một tập có độ đo không $N$. Đặt $Y = \lim_n Y_n$ bên ngoài $N$ và $Y = 0$ trên $N$. Vì $N \in \mathcal{G}$, biến $Y$ là $\mathcal{G}$-đo được. Với $G \in \mathcal{G}$, định lý hội tụ đơn điệu (N6, @thm:mct-monotone), dùng hai lần, cho
$$ \mathbb{E}[Y \mathbf{1}_G] = \lim_n \mathbb{E}[Y_n \mathbf{1}_G] = \lim_n \mathbb{E}[X_n \mathbf{1}_G] = \mathbb{E}[X \mathbf{1}_G] . $$
Với $G = \Omega$, điều này cho thấy $\mathbb{E}[Y] = \mathbb{E}[X] < \infty$. Vậy $Y$ khả tích, và $Y$ là một phiên bản của $\mathbb{E}[X \mid \mathcal{G}]$.

Với $X$ khả tích tổng quát, viết $X = X^+ - X^-$ và đặt $Y = \mathbb{E}[X^+ \mid \mathcal{G}] - \mathbb{E}[X^- \mid \mathcal{G}]$. Cả hai số hạng đều thỏa mãn @eq:cexp-defining, nên hiệu của chúng cũng vậy.
:::

::: lean thm:cexp-existence-l1
:::

Phép chứng minh này chỉ dùng định lý phép chiếu và các giới hạn đơn điệu. Nó là một phép chứng minh thứ hai cho @thm:radn-conditional-exists của N6 trong trường hợp các xác suất, và cho @thm:conditional-expectation-exists của P1. John von Neumann đã đi theo lập luận này theo chiều ngược lại, và thu được định lý Radon-Nikodym từ một phép chiếu trong $L^2$.

::: check chk:cexp-projection
1. Cho $\mathcal{G}$ được sinh bởi một biến cố $A$ với $0 < \mathbb{P}(A) < 1$. Tìm một cơ sở trực chuẩn của $L^2(\mathcal{G})$, và viết phép chiếu của $X$ theo cơ sở này.
2. Dùng @prop:cexp-best-predictor để chứng minh $\mathbb{E}\big[\mathbb{E}[X \mid \mathcal{G}]^2\big] \le \mathbb{E}[X^2]$ với $X \in L^2$.
3. Trong phép chứng minh của @thm:cexp-existence-l1, vì sao tập có độ đo không $N$ thuộc $\mathcal{G}$?
:::

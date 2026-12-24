---
title: "Thành phần chính thứ nhất"
source: content/P8-high-dimensional-probability/11-applications/04-aps-components.md
source_hash: "54c91f5b"
translator: agent
reviewed_by: ""
---

Phân tích thành phần chính tìm hướng mà theo đó dữ liệu phân tán nhiều nhất. Cho $X$ có kỳ vọng $0$. Khi đó hướng này là một vectơ riêng đơn vị $v$ của $\Sigma$ ứng với giá trị riêng lớn nhất. Từ mẫu, ta tính một vectơ riêng $v_N$ của $\Sigma_N$. Hai vectơ này gần nhau nếu sai số của $\Sigma_N$ nhỏ so với khe đứng sau giá trị riêng thứ nhất của $\Sigma$.

::: proposition prop:aps-components (Sai số của thành phần thứ nhất) {lean="none: không có trong Mathlib"}
Cho $n \ge 2$, và cho $\lambda_1 \ge \lambda_2 \ge \cdots$ là các giá trị riêng của $\Sigma$, với $\gamma = \lambda_1 - \lambda_2 > 0$. Cho $v$ là một vectơ riêng đơn vị của $\Sigma$ ứng với $\lambda_1$. Với mỗi vectơ riêng đơn vị $v_N$ của $\Sigma_N$ ứng với giá trị riêng lớn nhất của ma trận này, ta có
$$ \min_{\sigma \in \{-1, 1\}} \lvert v - \sigma v_N \rvert \le \frac{2 \sqrt2}{\gamma} \, \lVert \Sigma_N - \Sigma \rVert . $$ {#eq:aps-components}
Nếu $X$ thỏa mãn @eq:aps-relative thì giá trị lớn nhất của vế trái trên mọi cách chọn $v_N$ có kỳ vọng không vượt quá $C K^2 \frac{\lVert \Sigma \rVert}{\gamma} \big( \sqrt{n/N} + n/N \big)$.
:::

Chứng minh là @exr:aps-components. Ma trận $\Sigma_N$ có thể có giá trị riêng lớn nhất với nhiều vectơ riêng, và cận này đúng cho tất cả các vectơ đó. Nhân tử $\lVert \Sigma \rVert/\gamma$ cho biết rằng một khe nhỏ thì cần nhiều mẫu hơn.

::: example ex:aps-groups (Hai nhóm trong một đám điểm)
Cho $u \in \mathbb{R}^n$ là một vectơ và $X = \varepsilon_0 u + g$, trong đó $\varepsilon_0$ là một dấu ngẫu nhiên và $g$ là một vectơ Gauss chuẩn tắc độc lập với $\varepsilon_0$. Các điểm đến từ hai nhóm có tâm là $u$ và $-u$. Ta thấy các điểm nhưng không thấy các dấu. Ở đây
$$ \Sigma = I + u u^{\mathsf T} , \qquad \lambda_1 = 1 + \lvert u \rvert^2 , \quad \lambda_2 = \cdots = \lambda_n = 1 , \quad v = u/\lvert u \rvert . $$
Thành phần thứ nhất là hướng của các tâm, và khe là $\lvert u \rvert^2$. Chuẩn $\psi_2$ của $\langle X, x \rangle$ không vượt quá $\frac{\lvert \langle u, x \rangle \rvert}{\sqrt{\log 2}} + \sqrt{\frac83} \lvert x \rvert$, nên theo bất đẳng thức Cauchy-Schwarz, $K = 2.1$ thỏa mãn @eq:aps-relative. Hình chiếu $\langle X, v \rangle = \varepsilon_0 \lvert u \rvert + \langle g, v \rangle$ tách được hai nhóm nếu $\lvert u \rvert$ lớn. Vậy ta chia các điểm theo dấu của $\langle X_i, v_N \rangle$. @fig:aps-components cho thấy một trường hợp trong mặt phẳng.

Trong $\mathbb{R}^{50}$ với $\lvert u \rvert = 2$, một mẫu gồm $N = 400$ điểm cho $\lvert \langle v, v_N \rangle \rvert = 0.978$, và dấu bị sai với $9$ điểm. Với $v$ chính xác, mỗi điểm có dấu sai với xác suất $\mathbb{P}(g_1 > 2) = 0.023$, tức là trung bình có $9.1$ điểm sai.
:::

::: figure fig:aps-components {fig=p8-aps-components width=0.6}
Một mẫu gồm $200$ điểm trong mặt phẳng với $u = (2, 1)$. Các chấm tô đặc có dấu $\varepsilon_0 = 1$, và các chấm rỗng có $\varepsilon_0 = -1$. Nét liền: thành phần thứ nhất $v_N$ của mẫu. Nét đứt: hướng của $u$. Nét chấm: các điểm $x$ thỏa mãn $\langle x, v_N \rangle = 0$, là đường thẳng ngăn cách hai nhóm sau khi chia.
:::

Nếu $X$ phân tán chủ yếu theo một số ít hướng thì toàn bộ số chiều trong @eq:aps-covariance là quá lớn. Khi đó số thích hợp là hạng hữu hiệu.

::: theorem thm:aps-effective-rank (Cận với hạng hữu hiệu) {lean="none: không có trong Mathlib"}
Cho $X$ thỏa mãn @eq:aps-relative và $\Sigma \ne 0$, và cho $r = r(\Sigma)$ là hạng hữu hiệu. Khi đó
$$ \mathbb{E} \lVert \Sigma_N - \Sigma \rVert \le C K^4 \Big( \sqrt{\frac rN} + \frac rN \Big) \lVert \Sigma \rVert . $$ {#eq:aps-effective-rank}
:::

Cận này không còn chứa số chiều, kể cả trong một lôgarit. Chứng minh cần một phương pháp tinh tế hơn so với việc dùng một lưới cho toàn bộ mặt cầu, vì ellipsoid $\Sigma^{1/2} S^{n-1}$ rất mỏng theo hầu hết các hướng. Ở đây ta phát biểu kết quả mà không chứng minh, và Chương 12 chứng minh kết quả này trong Mục 12.7 bằng phương pháp xâu chuỗi tổng quát.

::: example ex:aps-decay (Các giá trị riêng giảm dần)
Cho $\Sigma = \operatorname{diag}(1, \frac14, \frac19, \ldots, \frac1{n^2})$. Khi đó $r(\Sigma) < \frac{\pi^2}{6} < 1.65$ với mọi $n$. Một số mẫu cố định cho cùng một độ chính xác tương đối trong mọi số chiều. Với $\Sigma = I + uu^{\mathsf T}$, hạng hữu hiệu là $(n + \lvert u \rvert^2)/(1 + \lvert u \rvert^2)$. Số này chỉ nhỏ nếu $\lvert u \rvert^2$ có cỡ $n$ hoặc lớn hơn.
:::

::: check chk:aps-components
1. Vì sao @eq:aps-components có một giá trị nhỏ nhất trên hai dấu?
2. Điều gì xảy ra trong @ex:aps-groups với $u = 0$?
3. Hãy so sánh @eq:aps-covariance và @eq:aps-effective-rank với một ma trận $\Sigma$ có hạng $k$.
:::

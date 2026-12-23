---
title: "Ma trận Gauss với hằng số đúng"
source: content/P8-high-dimensional-probability/08-gaussian-comparison/06-gcp-matrices.md
source_hash: "61b4a853"
translator: agent
reviewed_by: ""
---

Cho $G$ là một ma trận $m \times n$ có các phần tử độc lập với phân phối $N(0, 1)$. Chương 6 chặn các giá trị kỳ dị của $G$ bằng lưới, với các hằng số như $6$ và $12$. Phép so sánh cho hằng số $1$. Giá trị kỳ dị lớn nhất và giá trị kỳ dị nhỏ nhất là (@eq:rmn-extreme)
$$ s_1(G) = \max_{\lvert x \rvert = 1} \max_{\lvert y \rvert = 1} \langle G x, y \rangle , \qquad s_n(G) = \min_{\lvert x \rvert = 1} \max_{\lvert y \rvert = 1} \langle G x, y \rangle \quad (m \ge n) , $$ {#eq:gcp-minmax}
với $x \in \mathbb{R}^n$ và $y \in \mathbb{R}^m$. Các biến $\langle Gx, y \rangle$ dùng $mn$ số Gauss, và ta so sánh chúng với các biến chỉ dùng $n + m$ số Gauss.

::: lemma lem:gcp-product (Hai quá trình trên các cặp) {lean="none: một phép tính cho hai định lý bên dưới"}
Cho $G$, $\gamma \sim N(0, 1)$ và các vectơ Gauss chuẩn tắc $g$ trong $\mathbb{R}^n$ và $h$ trong $\mathbb{R}^m$ độc lập với nhau. Với $x \in \mathbb{R}^n$ và $y \in \mathbb{R}^m$, đặt
$$ A_{xy} = \langle G x, y \rangle + \lvert x \rvert \lvert y \rvert \gamma , \qquad B_{xy} = \lvert y \rvert \langle g, x \rangle + \lvert x \rvert \langle h, y \rangle . $$ {#eq:gcp-product}
Khi đó $\mathbb{E} A_{xy}^2 = \mathbb{E} B_{xy}^2$ với mọi $(x, y)$. Với hai cặp bất kỳ $(x, y)$ và $(x', y')$, ta có $\mathbb{E} A_{xy} A_{x'y'} \ge \mathbb{E} B_{xy} B_{x'y'}$, và dấu bằng xảy ra nếu $x = x'$ hoặc $y = y'$.
:::

::: proof
Các phần tử của $G$ cho $\mathbb{E} \langle Gx, y \rangle \langle G x', y' \rangle = \sum_{i,j} y_i x_j y'_i x'_j = \langle x, x' \rangle \langle y, y' \rangle$. Vậy
$$ \mathbb{E} A_{xy} A_{x'y'} - \mathbb{E} B_{xy} B_{x'y'} = \big( \lvert x \rvert \lvert x' \rvert - \langle x, x' \rangle \big) \big( \lvert y \rvert \lvert y' \rvert - \langle y, y' \rangle \big) . $$
Cả hai nhân tử không âm theo bất đẳng thức Cauchy-Schwarz. Nhân tử thứ nhất bằng $0$ khi $x = x'$, và nhân tử thứ hai bằng $0$ khi $y = y'$.
:::

Ta viết $a_k = \mathbb{E} \lvert g^{(k)} \rvert$ cho kỳ vọng của độ dài của một vectơ Gauss chuẩn tắc $g^{(k)}$ trong $\mathbb{R}^k$. Theo @eq:rvd-mean-length, $a_k = \sqrt2 \, \Gamma(\frac{k+1}2) / \Gamma(\frac k2)$. Ta có $a_k \le \sqrt k$, và hiệu $\sqrt k - a_k$ giảm khi $k$ tăng (@exr:gcp-mean-length).

::: theorem thm:gcp-gaussian-matrix (Giá trị kỳ dị của một ma trận Gauss) {lean="none: không có trong Mathlib"}
Cho $G$ là một ma trận $m \times n$ có các phần tử độc lập với phân phối $N(0, 1)$. Khi đó $\mathbb{E} s_1(G) \le a_m + a_n \le \sqrt m + \sqrt n$. Nếu $m \ge n$ thì
$$ \sqrt m - \sqrt n \le a_m - a_n \le \mathbb{E} s_n(G) \le \mathbb{E} s_1(G) \le \sqrt m + \sqrt n . $$ {#eq:gcp-gaussian-matrix}
Với $\tau \ge 0$, biến cố $s_1(G) \ge \sqrt m + \sqrt n + \tau$ có xác suất không vượt quá $e^{-\tau^2/2}$, và khi $m \ge n$ thì biến cố $s_n(G) \le \sqrt m - \sqrt n - \tau$ cũng vậy.
:::

::: proof
Cho $E \subseteq S^{n-1}$ và $F \subseteq S^{m-1}$ hữu hạn và khác rỗng. Theo @lem:gcp-product và @thm:gcp-slepian, ta có
$$ \mathbb{E} \max_{x \in E, y \in F} \langle Gx, y \rangle = \mathbb{E} \max_{x \in E, y \in F} A_{xy} \le \mathbb{E} \max_{x \in E, y \in F} B_{xy} \le \mathbb{E} \lvert g \rvert + \mathbb{E} \lvert h \rvert = a_n + a_m . $$
Trong bước đầu tiên, ta đã bỏ số hạng chung $\gamma$, vì số hạng này có kỳ vọng $0$. Cho $E$ và $F$ lớn dần đến các tập con đếm được trù mật của hai mặt cầu. Theo @prop:gcp-suprema, vế trái tiến tới $\mathbb{E} s_1(G)$.

Để có cận dưới, ta dùng @thm:gcp-gordon với các hàng $x \in E$ và các cột $y \in F$. Bảng $B$ có vai trò của $X$ trong định lý đó, và $A$ có vai trò của $Y$. Các phương sai bằng nhau. Trong cùng một hàng, ta có $x = x'$, và các khoảng cách bằng nhau. Với hai hàng khác nhau, hiệp phương sai của $A$ ít nhất bằng hiệp phương sai của $B$, nên khoảng cách của $B$ ít nhất bằng khoảng cách của $A$. Đây là giả thiết 3. Do đó
$$ \mathbb{E} \min_{x \in E} \langle g, x \rangle + \mathbb{E} \max_{y \in F} \langle h, y \rangle = \mathbb{E} \min_{x \in E} \max_{y \in F} B_{xy} \le \mathbb{E} \min_{x \in E} \max_{y \in F} \langle Gx, y \rangle . $$ {#eq:gcp-gordon-finite}
Cho $E$ và $F$ lớn dần như trước. Với mỗi ma trận $G$, hàm $(x, y) \mapsto \langle Gx, y \rangle$ liên tục đều trên tập compact $S^{n-1} \times S^{m-1}$, nên các biến ngẫu nhiên hội tụ đến các biến ứng với toàn bộ hai mặt cầu. Giá trị tuyệt đối của các biến này không vượt quá $\lVert G \rVert_F$, $\lvert g \rvert$ và $\lvert h \rvert$, và định lý hội tụ bị trội cho $-a_n + a_m \le \mathbb{E} s_n(G)$. Vì $\sqrt k - a_k$ giảm nên $\sqrt m - a_m \le \sqrt n - a_n$, và đây là bất đẳng thức đầu tiên trong @eq:gcp-gaussian-matrix.

Với các đuôi, ta dùng $\lvert s_i(G) - s_i(G') \rvert \le \lVert G - G' \rVert \le \lVert G - G' \rVert_F$ (@lem:weyl-singular). Vậy $s_1$ và $s_n$ là các hàm $1$-Lipschitz của $mn$ phần tử, và theo @thm:lsi-herbst, các xác suất $\mathbb{P}(s_1 \ge \mathbb{E} s_1 + \tau)$ và $\mathbb{P}(s_n \le \mathbb{E} s_n - \tau)$ không vượt quá $e^{-\tau^2/2}$.
:::

@fig:gcp-matrices cho thấy các giá trị kỳ dị nằm gần hai cận. Với $m = 1000$ và $n = 100$, đoạn từ $21.6$ đến $41.6$, được nới thêm $3$ về mỗi phía, chứa mọi giá trị kỳ dị với xác suất ít nhất là $1 - 2 e^{-9/2} \ge 0.97$.

::: figure fig:gcp-matrices {fig=p8-gcp-matrices width=0.85}
Các chấm là giá trị kỳ dị lớn nhất và nhỏ nhất của một ma trận Gauss $m \times 100$, với mỗi giá trị trong $13$ giá trị của $m$ từ $100$ đến $1300$. Các đường nét liền là $\sqrt m + \sqrt{100}$ và $\sqrt m - \sqrt{100}$, đường nét đứt là $\sqrt m$.
:::

## Bất đẳng thức Chevet {#sec:gcp-chevet}

Chứng minh của cận trên chỉ dùng độ dài của các điểm. Vì vậy, chứng minh này cũng dùng được cho các tập khác. Với một tập bị chặn khác rỗng $S$, ta viết $r(S) = \sup_{y \in S} \lvert y \rvert$.

::: theorem thm:gcp-chevet (Bất đẳng thức Chevet) {lean="none: không có trong Mathlib"}
Cho $T \subseteq \mathbb{R}^n$ và $S \subseteq \mathbb{R}^m$ bị chặn và khác rỗng. Giả sử cả hai tập chứa điểm $0$, hoặc mỗi tập nằm trên một mặt cầu tâm $0$. Khi đó
$$ \mathbb{E} \sup_{x \in T, \, y \in S} \langle Gx, y \rangle \le r(S) \, \mathbb{E} \sup_{x \in T} \langle g, x \rangle + r(T) \, \mathbb{E} \sup_{y \in S} \langle h, y \rangle . $$ {#eq:gcp-chevet}
:::

Đây là **bất đẳng thức Chevet**. Với các hình cầu đơn vị của hai chuẩn, bất đẳng thức này chặn kỳ vọng của chuẩn của một ánh xạ tuyến tính ngẫu nhiên. Với các tập khác, một cận trên đúng ở vế phải có thể âm, và khi đó đánh giá cuối cùng trong chứng minh không còn đúng.

::: proof
Với các tập hữu hạn $E \subseteq T$ và $F \subseteq S$, đặt $M = \max_{E \times F} \langle Gx, y \rangle$, và cho $(x^*, y^*)$ là cặp đầu tiên đạt giá trị này trong một danh sách cố định gồm mọi cặp của $E \times F$. Cặp này là một hàm của $G$, nên độc lập với $\gamma$. Do đó $\mathbb{E} \lvert x^* \rvert \lvert y^* \rvert \gamma = 0$ và
$$ \mathbb{E} M = \mathbb{E} \big( \langle G x^*, y^* \rangle + \lvert x^* \rvert \lvert y^* \rvert \gamma \big) \le \mathbb{E} \max_{E \times F} A_{xy} \le \mathbb{E} \max_{E \times F} B_{xy} $$
theo @lem:gcp-product và @thm:gcp-slepian. Tiếp theo, $B_{xy} \le \lvert y \rvert \sup_T \langle g, x \rangle + \lvert x \rvert \sup_S \langle h, y \rangle$. Nếu $0 \in T$ và $0 \in S$ thì cả hai cận trên đúng không âm, và vế phải không vượt quá $r(S) \sup_T \langle g, x \rangle + r(T) \sup_S \langle h, y \rangle$. Nếu các tập nằm trên các mặt cầu thì $\lvert x \rvert = r(T)$ và $\lvert y \rvert = r(S)$, và cận này vẫn đúng. Lấy kỳ vọng, rồi lấy cận trên đúng theo $E$ và $F$ (@eq:gcp-sup-finite).
:::

::: check chk:gcp-matrices
1. Với những tập $T$ và $S$ nào thì @thm:gcp-chevet cho kỳ vọng của phần tử lớn nhất của $G$, và ta được cận nào?
2. Vì sao cận trên trong @thm:gcp-gaussian-matrix không cần $m \ge n$?
:::

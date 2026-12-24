---
title: "Độ rộng Gauss và các không gian con ngẫu nhiên"
source: content/P8-high-dimensional-probability/08-gaussian-comparison/08-gcp-width.md
source_hash: "c09e1cd5"
translator: agent
reviewed_by: ""
---

Kỳ vọng $\mathbb{E} \sup_{t \in T} \langle g, t \rangle$ là một cách đo độ lớn của tập $T$, giống như đường kính hay thể tích. Số này có tên riêng và có các quy tắc riêng.

::: definition def:gcp-width (Độ rộng Gauss) {lean="none: không có trong Mathlib"}
Cho $T \subseteq \mathbb{R}^n$ khác rỗng, và cho $g$ là một vectơ Gauss chuẩn tắc trong $\mathbb{R}^n$. Số
$$ w(T) = \mathbb{E} \sup_{t \in T} \langle g, t \rangle \in [0, \infty] $$ {#eq:gcp-width}
được gọi là **độ rộng Gauss** của $T$.
:::

Với một vectơ đơn vị $\nu$, số $\sup_{s, t \in T} \langle \nu, s - t \rangle$ là khoảng cách giữa hai siêu phẳng tựa của $T$ có vectơ pháp tuyến $\nu$, như trong @fig:gcp-width. Theo quy tắc 3 bên dưới, $w(T)$ bằng một nửa kỳ vọng của khoảng cách này với $\nu = g/\lvert g \rvert$, có trọng số $\lvert g \rvert$.

::: figure fig:gcp-width {fig=p8-gcp-width width=0.7}
Một tập lồi và độ rộng của tập này theo phương $\nu$, tức là độ dài của mũi tên hai đầu. Các đường nét đứt vuông góc với $\nu$. Các đường này chạm vào tập tại một điểm $t$ có $\langle \nu, t \rangle$ lớn nhất và tại một điểm $s$ có $\langle \nu, s \rangle$ nhỏ nhất.
:::

::: proposition prop:gcp-width (Các quy tắc cho độ rộng) {lean="none: không có trong Mathlib"}
Cho $S, T \subseteq \mathbb{R}^n$ khác rỗng, và cho $\Delta(T)$ là đường kính của $T$.

1. Nếu $S \subseteq T$ thì $w(S) \le w(T)$. Bao đóng và bao lồi của $T$ có độ rộng $w(T)$.
2. Ta có $w(UT + y) = w(T)$ với mỗi ma trận trực giao $U$ và mỗi $y \in \mathbb{R}^n$. Ngoài ra, $w(S + T) = w(S) + w(T)$, và $w(aT) = \lvert a \rvert w(T)$ với $a \in \mathbb{R}$.
3. $w(T) = \frac12 \mathbb{E} \sup_{s, t \in T} \langle g, s - t \rangle$.
4. $\frac1{\sqrt{2\pi}} \Delta(T) \le w(T) \le \frac{\sqrt n}2 \Delta(T)$. Vậy $w(T)$ hữu hạn khi và chỉ khi $T$ bị chặn.
5. Nếu $\psi : T \to \mathbb{R}^k$ thỏa mãn $\lvert \psi(s) - \psi(t) \rvert \le \lvert s - t \rvert$ với mọi $s, t \in T$ thì $w(\psi(T)) \le w(T)$.
:::

Chứng minh là @exr:gcp-width-rules. Quy tắc 5 chính là bất đẳng thức Sudakov-Fernique.

::: proposition prop:gcp-width-table (Độ rộng của một số tập) {lean="none: không có trong Mathlib"}
1. Mặt cầu đơn vị và hình cầu đơn vị của $\mathbb{R}^n$ có độ rộng $a_n = \mathbb{E} \lvert g \rvert$, và $\sqrt{n - 1} \le a_n \le \sqrt n$.
2. Hình lập phương $[-1, 1]^n$ có độ rộng $n \sqrt{2/\pi}$.
3. Hình cầu $\{ x : \sum_i \lvert x_i \rvert \le 1 \}$ của $\ell^1$ có độ rộng $\mathbb{E} \max_i \lvert g_i \rvert \le \sqrt{2 \log(2n)}$. Tập gồm $2n$ đỉnh của hình cầu này có cùng độ rộng.
4. Với $1 \le s \le n$, tập các vectơ đơn vị có nhiều nhất $s$ tọa độ khác $0$ có độ rộng không vượt quá $\sqrt s + \sqrt{2 s \log(en/s)}$.
5. Một tập gồm $N$ điểm trong một hình cầu bán kính $r$ có độ rộng không vượt quá $r \sqrt{2 \log N}$.
:::

::: proof
1. Cận trên đúng là $\lvert g \rvert$. Về cận dưới, xem @exr:gcp-mean-length.
2. Cận trên đúng là $\sum_i \lvert g_i \rvert$, và $\mathbb{E} \lvert g_i \rvert = \sqrt{2/\pi}$.
3. Với $\sum_i \lvert x_i \rvert \le 1$, ta có $\langle g, x \rangle \le \max_i \lvert g_i \rvert$, và dấu bằng đạt được tại một đỉnh $\pm e_i$. Cận này là @prop:sgv-maximum với $\sigma = 1$.
4. Đây là @exr:gcp-sparse.
5. Theo quy tắc 2, ta có thể lấy tâm của hình cầu là $0$. Khi đó $\langle g, t \rangle \sim N(0, \lvert t \rvert^2)$ với $\lvert t \rvert \le r$, và @prop:sgv-maximum áp dụng được.
:::

Nếu đo bằng độ rộng thì hình cầu của $\ell^1$ là một tập nhỏ. Độ rộng của hình cầu này có cỡ $\sqrt{\log n}$, mặc dù đường kính bằng $2$.

## Không gian con ngẫu nhiên không cắt một tập {#sec:gcp-escape}

Cho $E$ là một không gian con ngẫu nhiên của $\mathbb{R}^n$ và $T$ là một tập trên mặt cầu $S^{n-1}$. Khi nào $E$ không cắt $T$? Hạt nhân của một ma trận Gauss $G$ kích thước $m \times n$ với $m \le n$ cho một không gian con như vậy. Số chiều của hạt nhân hầu chắc chắn là $n - m$, vì mỗi hàng của $G$ hầu chắc chắn nằm ngoài không gian sinh bởi các hàng ở phía trên. Với một ma trận trực giao $Q$, ma trận $GQ$ có cùng phân phối với $G$, và hạt nhân của $GQ$ là $Q^{\mathsf T} \ker G$. Vậy phân phối của $\ker G$ bất biến dưới các phép quay, như trong Mục 3.7.

::: theorem thm:gcp-escape (Định lý thoát Gordon) {lean="none: không có trong Mathlib"}
Cho $T \subseteq S^{n-1}$ đóng và khác rỗng, cho $G$ là một ma trận $m \times n$ có các phần tử độc lập với phân phối $N(0, 1)$, và cho $a_m = \mathbb{E} \lvert g^{(m)} \rvert$. Khi đó
$$ \mathbb{E} \min_{x \in T} \lvert Gx \rvert \ge a_m - w(T) . $$ {#eq:gcp-escape-mean}
Nếu $w(T) < a_m$ thì
$$ \mathbb{P}( \ker G \cap T \ne \emptyset ) \le \exp\Big( - \frac{(a_m - w(T))^2}2 \Big) . $$ {#eq:gcp-escape}
:::

Đây là **định lý thoát Gordon**. Điều kiện của định lý là một điều kiện đối với số đối chiều $m$, vì $a_m$ xấp xỉ $\sqrt m$. @fig:gcp-escape cho thấy trường hợp nhỏ nhất.

::: figure fig:gcp-escape {fig=p8-gcp-escape width=0.55}
Một tập đóng $T$ trên mặt cầu đơn vị của $\mathbb{R}^3$, và một đường thẳng qua $0$ không cắt tập này. Ở đây $m = 2$. Phần nét đứt của đường thẳng nằm bên trong hoặc phía sau mặt cầu, và đường nét chấm là nửa sau của đường xích đạo.
:::

::: proof
Bất đẳng thức @eq:gcp-gordon-finite đúng với mỗi tập hữu hạn $E \subseteq T$ và mỗi tập hữu hạn $F \subseteq S^{m-1}$. Cho $E$ và $F$ lớn dần đến các tập con đếm được trù mật của $T$ và $S^{m-1}$. Như trong chứng minh của @thm:gcp-gaussian-matrix, ta được
$$ \mathbb{E} \min_{x \in T} \langle g, x \rangle + a_m \le \mathbb{E} \min_{x \in T} \lvert Gx \rvert . $$
Số hạng đầu tiên là $-w(T)$, vì $-g$ có cùng phân phối với $g$.

Hàm $\Psi(G) = \min_{x \in T} \lvert Gx \rvert$ thỏa mãn $\lvert \Psi(G) - \Psi(G') \rvert \le \lVert G - G' \rVert \le \lVert G - G' \rVert_F$. Tập $T$ compact, nên $\ker G$ cắt $T$ khi và chỉ khi $\Psi(G) = 0$. Biến cố này nằm trong $\{ \Psi - \mathbb{E} \Psi \le -(a_m - w(T)) \}$, và @thm:lsi-herbst cho @eq:gcp-escape.
:::

Nếu $T$ không đóng, hãy dùng định lý cho bao đóng của $T$, vì bao đóng có cùng độ rộng. Với một mặt cầu $T = S^{n-1} \cap L$ trong một không gian con $L$ có số chiều $k$, điều kiện này gần như là cần thiết. Ở đây $w(T) = a_k$, và $a_k < a_m$ có nghĩa là $k < m$. Với $k > m$, mọi không gian con có số chiều $n - m$ đều cắt $T$.

::: example ex:gcp-cap (Một mặt phẳng không cắt một chỏm cầu trong $\mathbb{R}^{100}$)
Cho $T$ là chỏm cầu gồm mọi $x \in S^{99}$ tạo với $e_1$ một góc không vượt quá $45^\circ$. Một điểm của $T$ có dạng $x = x_1 e_1 + x'$ với $x_1 \in [\frac{1}{\sqrt2}, 1]$ và $\lvert x' \rvert \le \frac1{\sqrt2}$. Vậy với $g = g_1 e_1 + g'$, ta có
$$ w(T) \le \mathbb{E} \max\big( g_1, \tfrac{1}{\sqrt2} g_1 \big) + \tfrac1{\sqrt2} \, \mathbb{E} \lvert g' \rvert = \Big( 1 - \frac1{\sqrt2} \Big) \frac1{\sqrt{2\pi}} + \frac{a_{99}}{\sqrt2} = 7.13 . $$
Một mặt phẳng ngẫu nhiên là hạt nhân của một ma trận $98 \times 100$, và $a_{98} = 9.87$. Vậy xác suất để mặt phẳng này cắt chỏm cầu không vượt quá $e^{-2.73^2/2} \le 0.025$. Xác suất thật là $2^{-49}$. Thật vậy, bình phương độ dài của hình chiếu của $e_1$ lên mặt phẳng có cùng phân phối với $E_1/(E_1 + \cdots + E_{50})$, trong đó $E_k$ là các biến độc lập có phân phối mũ với kỳ vọng $1$. Xác suất để số này lớn hơn $\frac12$ là $\mathbb{P}(E_1 > E_2 + \cdots + E_{50}) = (\mathbb{E} e^{-E_2})^{49} = 2^{-49}$.
:::

::: check chk:gcp-width
1. Vì sao một phép tịnh tiến không làm thay đổi $w(T)$, nhưng lại làm thay đổi $\mathbb{E} \sup_T \lvert \langle g, t \rangle \rvert$?
2. Một tập đóng $T \subseteq S^{n-1}$ có $w(T) \le 5$. Với những $m$ nào thì @eq:gcp-escape chứng tỏ rằng $\ker G$ không cắt $T$ với xác suất ít nhất là $0.99$?
:::

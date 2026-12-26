---
title: "Phép giảm số chiều"
source: content/N20-geometric-measure-theory/11-minimizing-hypersurfaces/06-mnsr-dimension-reduction.md
source_hash: "ce04c50b"
translator: agent
reviewed_by: ""
---

Các nón trong số chiều thấp cho biết gì về các điểm kỳ dị trong số chiều cao? Câu trả lời đến từ những nón không thay đổi theo một hướng. Ở đó ta có thể bỏ đi một biến.

## Tích với một đường thẳng

::: lemma lem:mnsr-product (Tích) {lean="none: Mathlib has no sets of finite perimeter"}
Cho $E \subset \mathbb{R}^n$ có chu vi hữu hạn địa phương, $n \ge 2$. Khi đó $E \times \mathbb{R}$ là một tập cực tiểu hóa trong $\mathbb{R}^{n+1}$ khi và chỉ khi $E$ là một tập cực tiểu hóa trong $\mathbb{R}^n$. Trong trường hợp này $\operatorname{sing}(E \times \mathbb{R}) = \operatorname{sing}(E) \times \mathbb{R}$.
:::

::: proof
Ta viết các điểm của $\mathbb{R}^{n+1}$ dưới dạng $(y, t)$. Cho $B \subset \mathbb{R}^n$ là một hình cầu mở và $I \subset \mathbb{R}$ là một khoảng mở bị chặn. Với một tập Borel $F \subset \mathbb{R}^{n+1}$, đặt $F_t = \{ y : (y, t) \in F \}$.

*Các lát cắt.* Ta khẳng định rằng
$$ \int_I P(F_t; B) \, dt \le P(F; B \times I) , \qquad P(E \times \mathbb{R}; B \times I) = |I| \, P(E; B) . $$ {#eq:mnsr-slices}
Hàm $t \mapsto P(F_t; B)$ là đo được, vì nó là cận trên đúng của các tích phân $\int_{F_t} \operatorname{div} X \, dy$ trên đếm được trường $X$, trù mật theo chuẩn $C^1$ trong các trường được phép. Cho $P(F; B \times I) < \infty$, và cho $u_h$ là các hàm của @thm:fper-approximation cho $1_F$ trong $B \times I$. Với một dãy con, $u_h(\cdot, t) \to 1_{F_t}$ trong $L^1(B)$ với hầu hết mọi $t$. Vậy @prop:fper-semicontinuous và @thm:mct-fatou cho
$$ \int_I P(F_t; B) \, dt \le \liminf_{h \to \infty} \int_I \int_B |\nabla_y u_h| \, dy \, dt \le \lim_{h \to \infty} \int_{B \times I} |\nabla u_h| = P(F; B \times I) . $$
Với $F = E \times \mathbb{R}$, đây là một nửa của khẳng định thứ hai. Với nửa kia, lấy $u_h$ cho $1_E$ trong $B$ và dùng @prop:fper-semicontinuous cho $(y, t) \mapsto u_h(y)$.

*Từ $E$ tới $E \times \mathbb{R}$.* Cho $F$ là một tập so sánh cho $E \times \mathbb{R}$. Theo @eq:mnsr-compact-form, ta có thể lấy $W = B \times I$. Với hầu hết mọi $t \in I$, lát cắt $F_t$ là một tập so sánh cho $E$ trong $B$. Vậy $P(F; B \times I) \ge \int_I P(F_t; B) \, dt \ge |I| \, P(E; B) = P(E \times \mathbb{R}; B \times I)$.

*Từ $E \times \mathbb{R}$ tới $E$.* Cho $F$ là một tập so sánh cho $E$ trong $B$ với $P(F; B) < \infty$. Với $T > 0$, cho $F_T$ là tập trùng với $F \times \mathbb{R}$ khi $|t| < T$ và trùng với $E \times \mathbb{R}$ khi $|t| \ge T$. Cho $X = (X', X_{n+1})$ là một trường trong $C_c^1(B \times (-T-1, T+1); \mathbb{R}^{n+1})$ với $|X| \le 1$. Ta lấy tích phân phần $X'$ theo $y$ trước, và $\partial_t X_{n+1}$ theo $t$ trước. Trên các mặt đáy $t = \pm T$, chỉ các điểm của $E \Delta F$ là không triệt tiêu nhau. Vậy ta có
$$ P\big( F_T; B \times (-T-1, T+1) \big) \le 2T \, P(F; B) + 2 P(E; B) + 2 |E \Delta F| . $$ {#eq:mnsr-caps}
Vế trái ít nhất là $(2T + 2) \, P(E; B)$. Ta chia cho $2T$ và cho $T \to \infty$: $P(E; B) \le P(F; B)$.

*Các tập kỳ dị.* Ta có $\partial(E \times \mathbb{R}) = \partial E \times \mathbb{R}$, và nếu $y$ là chính quy đối với $E$ thì $(y, t)$ là chính quy đối với $E \times \mathbb{R}$. Ngược lại, cho $(y, t)$ là chính quy đối với $E \times \mathbb{R}$, và cho $C$ là một nón phóng to của $E$ tại $y$. Khi đó $C \times \mathbb{R}$ là một nón phóng to của $E \times \mathbb{R}$ tại $(y, t)$. Theo @cor:mnsr-regular-cone, nó là một nửa không gian, và nó không thay đổi theo hướng $e_{n+1}$. Vậy $C$ là một nửa không gian, và $y$ là chính quy.
:::

::: lemma lem:mnsr-split (Phóng to ở ngoài đỉnh) {lean="none: Mathlib has no sets of finite perimeter"}
Cho $C \subset \mathbb{R}^n$ là một nón cực tiểu hóa, $p \in \partial C$ và $p \ne 0$. Cho $C^*$ là một nón phóng to của $C$ tại $p$.

1. Nếu $n = 2$ thì $C^*$ là một nửa mặt phẳng. Vậy $p$ là một điểm chính quy.
2. Nếu $n \ge 3$, hãy chọn các tọa độ trong đó $p$ là một bội dương của $e_n$. Khi đó $C^* = C' \times \mathbb{R}$ sai khác một tập có độ đo không, trong đó $C'$ là một nón cực tiểu hóa trong $\mathbb{R}^{n-1}$. Nón $C'$ là kỳ dị khi và chỉ khi $p \in \operatorname{sing}(C)$. Hơn nữa $\operatorname{sing}(C^*) = \operatorname{sing}(C') \times \mathbb{R}$.
:::

::: proof
Cho $C_{p,r_j} \to C^*$ và $s \in \mathbb{R}$. Vì $C$ là một nón, với $1 + r_j s > 0$ và hầu hết mọi $z$ ta có
$$ z + sp \in C_{p,r_j} \iff (1 + r_j s) \, p + r_j z \in C \iff p + \frac{r_j z}{1 + r_j s} \in C \iff \frac{z}{1 + r_j s} \in C_{p,r_j} . $$ {#eq:mnsr-translate}
Khi $j \to \infty$, vế trái hội tụ tới $1_{C^*}(z + sp)$ trong $L^1_{\mathrm{loc}}$. Vế phải hội tụ tới $1_{C^*}(z)$, vì $C^*$ bất biến dưới các phép vị tự. Vậy $1_{C^*}(z + sp) = 1_{C^*}(z)$ với mỗi $s$ và hầu hết mọi $z$. Theo định lý Fubini, hầu hết mọi đường thẳng song song với $p$ có một điểm $z$ mà tại đó đẳng thức này đúng với hầu hết mọi $s$. Vậy $1_{C^*}$ là hằng hầu khắp nơi trên đường thẳng đó. Do đó $C^* = C' \times \mathbb{R}$ sai khác một tập có độ đo không, và $C'$ là một nón trong $\mathbb{R}^{n-1}$.

Nếu $n = 2$ thì $C'$ là một trong các tập $\emptyset$, $\mathbb{R}$, $(0, \infty)$ và $(-\infty, 0)$, sai khác một tập có độ đo không. Hai tập đầu không thể xảy ra, vì $0 \in \partial C^*$. Vậy $C^*$ là một nửa mặt phẳng, và $p$ là chính quy theo @cor:mnsr-regular-cone.

Nếu $n \ge 3$ thì $C'$ là một tập cực tiểu hóa và $\operatorname{sing}(C^*) = \operatorname{sing}(C') \times \mathbb{R}$ theo @lem:mnsr-product. Điểm $p$ là kỳ dị khi và chỉ khi $C^*$ không phải là một nửa không gian. Điều này xảy ra khi và chỉ khi $C'$ không phải là một nửa không gian, tức là khi $C'$ là kỳ dị.
:::

Nón trong @fig:mnsr-reduction là một hình vẽ minh họa cơ chế này. Trong $\mathbb{R}^3$, một nón cực tiểu hóa không có tia kỳ dị nào, như Mục 11.7 cho thấy.

::: figure fig:mnsr-reduction {fig=n20-mnsr-reduction width=0.95}
(a) Một nón với một tia kỳ dị. (b) Phép phóng to tại một điểm $p$ của tia. Ở giới hạn, nón trở thành một tích với đường thẳng qua $p$. Lát cắt trực giao với đường thẳng này là một nón kỳ dị với số chiều ít hơn một.
:::

## Kích thước của tập kỳ dị

::: lemma lem:mnsr-content (Dung tích không giảm ở giới hạn) {lean="none: Mathlib has no sets of finite perimeter"}
Cho $E_j \to E$ trong $L^1_{\mathrm{loc}}(U)$ như trong @thm:mnsr-compactness, cho $K \subset U$ là compact và $s > 0$. Khi đó
$$ \limsup_{j \to \infty} \mathcal{H}^s_\infty\big( \operatorname{sing}(E_j) \cap K \big) \le \mathcal{H}^s_\infty\big( \operatorname{sing}(E) \cap K \big) . $$
Nếu $E$ là một tập cực tiểu hóa trong $U$ với $\mathcal{H}^s(\operatorname{sing}(E)) > 0$ thì $\mathcal{H}^s$-hầu hết mọi điểm của $\operatorname{sing}(E)$ có một nón phóng to $C$ với $\mathcal{H}^s(\operatorname{sing}(C)) > 0$.
:::

::: proof
Cho $\varepsilon > 0$. Phủ $\operatorname{sing}(E) \cap K$ bằng đếm được tập mà với chúng, tổng trong @eq:hcov-hausdorff lớn hơn dung tích không quá $\varepsilon$. Vì $s > 0$, ta có thể làm mỗi tập lớn lên một chút, sao cho nó mở và tổng tăng không quá $\varepsilon$. Gọi $O$ là hợp của chúng. Khi đó $\operatorname{sing}(E_j) \cap K \subset O$ với mọi $j$ lớn. Nếu không, có các điểm $x_j \in \operatorname{sing}(E_j) \cap K \setminus O$ với vô hạn $j$, có một điểm giới hạn $x \in K \setminus O$. Theo @lem:mnsr-singular-limits, $x \in \operatorname{sing}(E) \cap K \subset O$, một mâu thuẫn. Điều này chứng minh khẳng định thứ nhất.

Theo @prop:hcov-content-density, hầu hết mọi $x \in \operatorname{sing}(E)$ có các bán kính $r_j \to 0$ với
$$ \mathcal{H}^s_\infty\big( \operatorname{sing}(E) \cap \overline{B}(x, r_j) \big) \ge 2^{-s-1} \omega_s r_j^s . $$ {#eq:mnsr-content-point}
Một dãy con của $E_{x,r_j}$ hội tụ tới một nón phóng to $C$. Các tập $\operatorname{sing}(E_{x,r_j}) \cap \overline{B}(0, 1)$ có dung tích ít nhất là $2^{-s-1} \omega_s$. Theo khẳng định thứ nhất, $\operatorname{sing}(C) \cap \overline{B}(0, 1)$ cũng vậy, và $\mathcal{H}^s \ge \mathcal{H}^s_\infty$.
:::

Độ đo $\mathcal{H}^s$ không có tính chất thứ nhất: các đường răng cưa gồm những đoạn thẳng với tổng độ dài $1$ có thể tiến gần tới một đoạn thẳng ngắn hơn. Dung tích chỉ nhìn thấy các phủ, và một phủ mở của giới hạn phủ mọi tập ở cuối dãy.

::: theorem thm:mnsr-dimension-reduction (Phép giảm số chiều) {lean="none: Mathlib has no sets of finite perimeter"}
Cho $N \ge 2$ là một số sao cho $\mathbb{R}^k$ không chứa nón cực tiểu hóa kỳ dị nào với $2 \le k < N$. Cho $E$ là một tập cực tiểu hóa trong một tập mở $U \subset \mathbb{R}^n$, $n \ge 2$.

1. Nếu $n < N$ thì $\operatorname{sing}(E) = \emptyset$.
2. Nếu $n = N$ thì $\operatorname{sing}(E)$ không có điểm giới hạn nào trong $U$.
3. Nếu $n > N$ thì $\mathcal{H}^s(\operatorname{sing}(E)) = 0$ với mọi $s > n - N$. Vậy số chiều Hausdorff của $\operatorname{sing}(E)$ không quá $n - N$.
:::

Phương pháp này là **phép giảm số chiều Federer**.

::: proof
*Phần 1.* Một nón phóng to tại một điểm $x \in \operatorname{sing}(E)$ là một nón cực tiểu hóa trong $\mathbb{R}^n$, và nó là kỳ dị theo @lem:mnsr-singular-limits. Nhưng không có nón nào như vậy.

*Phần 2.* Cho $x_j \in \operatorname{sing}(E)$ với $x_j \ne x$ và $x_j \to x \in U$. Khi đó $x \in \operatorname{sing}(E)$. Đặt $r_j = |x_j - x|$. Với một dãy con, $E_{x,r_j}$ hội tụ tới một nón cực tiểu hóa $C$ trong $\mathbb{R}^N$, và các điểm $\frac{x_j - x}{r_j}$ của mặt cầu đơn vị hội tụ tới một điểm $p$. Theo @lem:mnsr-singular-limits, $p \in \operatorname{sing}(C)$, và $p \ne 0$. Với $N = 2$, điều này mâu thuẫn với phần 1 của @lem:mnsr-split. Với $N \ge 3$, phần 2 của bổ đề đó cho một nón cực tiểu hóa kỳ dị trong $\mathbb{R}^{N-1}$, một mâu thuẫn.

*Phần 3.* Trước hết cho $k \ge 3$ và $\sigma > 1$, và cho $C$ là một nón cực tiểu hóa trong $\mathbb{R}^k$ với $\mathcal{H}^\sigma(\operatorname{sing}(C)) > 0$. Ta khẳng định rằng có một nón cực tiểu hóa $C'$ trong $\mathbb{R}^{k-1}$ với $\mathcal{H}^{\sigma - 1}(\operatorname{sing}(C')) > 0$. Điểm $0$ có độ đo $\mathcal{H}^\sigma$ bằng không. Vậy theo @lem:mnsr-content có một điểm $p \ne 0$ trong $\operatorname{sing}(C)$ với một nón phóng to $C^*$ thỏa mãn $\mathcal{H}^\sigma(\operatorname{sing}(C^*)) > 0$. Theo @lem:mnsr-split, $\operatorname{sing}(C^*) = \operatorname{sing}(C') \times \mathbb{R}$. Giả sử $\mathcal{H}^{\sigma-1}(\operatorname{sing}(C')) = 0$. Khi đó $\operatorname{sing}(C')$ có một phủ bởi các tập $A_i$ có đường kính không quá $d_i$, trong đó $0 < d_i \le 1$ và $\sum_i d_i^{\sigma-1} < \varepsilon$. Với mỗi $i$, không quá $2 / d_i$ tập $A_i \times J$ với các khoảng $J$ có độ dài $d_i$ phủ $A_i \times [0, 1]$, và đường kính của chúng không quá $\sqrt2 \, d_i$. Bây giờ ta có
$$ \sum_i \frac{2}{d_i} \big( \sqrt2 \, d_i \big)^\sigma = 2^{1 + \sigma/2} \sum_i d_i^{\sigma-1} < 2^{1 + \sigma/2} \, \varepsilon . $$ {#eq:mnsr-product-cover}
Vậy $\operatorname{sing}(C') \times [0, 1]$ có độ đo $\mathcal{H}^\sigma$ bằng không, và $\operatorname{sing}(C') \times \mathbb{R}$ cũng vậy. Đây là một mâu thuẫn.

Bây giờ giả sử $\mathcal{H}^s(\operatorname{sing}(E)) > 0$ với một $s > n - N$ nào đó. Theo @lem:mnsr-content, có một nón cực tiểu hóa trong $\mathbb{R}^n$ mà tập kỳ dị có độ đo $\mathcal{H}^s$ dương. Ta áp dụng khẳng định này $n - N$ lần, với $k = n, n - 1, \dots, N + 1$. Số mũ $\sigma$ trong các bước này ít nhất là $s - (n - N) + 1 > 1$. Cuối cùng ta có một nón cực tiểu hóa $C$ trong $\mathbb{R}^N$ với $\mathcal{H}^\sigma(\operatorname{sing}(C)) > 0$ cho $\sigma = s - (n - N) > 0$. Vậy $\operatorname{sing}(C)$ chứa một điểm $p \ne 0$, và cùng với nó mọi điểm $\frac1j p$. Các điểm này có điểm giới hạn $0$, và điều đó mâu thuẫn với phần 2.
:::

*Cận này có phải là tốt nhất không?* Giả sử $\mathbb{R}^N$ có một nón cực tiểu hóa kỳ dị $C$. Theo phần 2, tập kỳ dị của nó là $\{ 0 \}$. Khi đó $C \times \mathbb{R}^m$ là một tập cực tiểu hóa trong $\mathbb{R}^{N+m}$ theo @lem:mnsr-product, và tập kỳ dị của nó là mặt phẳng $\{ 0 \} \times \mathbb{R}^m$ có số chiều $m$. Vậy phần 3 là tốt nhất có thể theo $N$. Chứng minh chỉ dùng bốn điều: tính compact, một thương đơn điệu, tính chính quy tại các điểm có nón phóng to phẳng, và sự tách trong @eq:mnsr-translate. Nó áp dụng theo cùng một cách cho những bài toán biến phân khác có bốn điều này.

::: check chk:mnsr-dimension-reduction
1. Vì sao phần 2 của @thm:mnsr-dimension-reduction không phải là một trường hợp của phần 3 với $n - N = 0$?
2. Chứng minh phần 3 dùng ở đâu việc $s - (n - N)$ là dương, chứ không chỉ là không âm?
3. Giả sử có người tìm ra một nón cực tiểu hóa kỳ dị trong $\mathbb{R}^k$. Điều này nói gì về $N$?
:::

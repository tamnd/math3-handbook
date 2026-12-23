---
title: "Chính quy hầu khắp nơi"
source: content/N11-elliptic-equations/12-elliptic-systems/07-esy-partial.md
source_hash: "b9740026"
translator: agent
reviewed_by: ""
---

## Năng lượng chuẩn hóa

Cho $u \in H^1(U; \mathbb{R}^N)$ và $B_r(x) \subset U$. Ta đo năng lượng trong các hình cầu nhỏ bằng
$$ E(x, r) = r^{2 - n} \int_{B_r(x)} |\nabla u|^2 \, dy . $$ {#eq:esy-scaled-energy}
Số này không phụ thuộc vào đơn vị độ dài: với $v(y) = u(x + ry)$, nó bằng $\int_{B_1} |\nabla v|^2 \, dy$. Theo bất đẳng thức Poincaré, nó chặn trung bình cấp $2$ của $u - u_{x,r}$, trong đó $u_{x,r}$ là giá trị trung bình của $u$ trên $B_r(x)$:
$$ \frac{1}{|B_r|} \int_{B_r(x)} |u - u_{x,r}|^2 \, dy \le C_P \, E(x, r) , \qquad C_P = C_P(n) . $$ {#eq:esy-poincare}
Với con nhím, $E(0, r) = 8\pi$ với mọi $r$. Tại mọi điểm khác, $E(x, r) \to 0$. Trong trường hợp tổng quát cũng vậy. Nếu $E(x, r)$ nhỏ với *một* bán kính, thì nó tiến tới $0$ như một lũy thừa của bán kính, và nó chỉ có thể không tiến tới $0$ trên một tập nhỏ.

Trong mục này, $A(x, z)$ phụ thuộc vào $x \in U$ và $z \in \mathbb{R}^N$. Ta giả sử điều kiện Legendre với $a_0$, cận $a_1$, và các hệ số liên tục đều trên $U \times \mathbb{R}^N$. Khi đó tồn tại một hàm lõm tăng $\chi \colon [0, \infty) \to [0, 2 a_1]$ với $\chi(t) \to 0$ khi $t \to 0$ và
$$ |A(x, z) - A(y, w)| \le \chi \big( |x - y|^2 + |z - w|^2 \big) . $$ {#eq:esy-modulus}
Để dựng hàm này, gọi $\chi_0(t)$ là cận trên đúng của vế trái trên mọi cặp điểm với $|x - y|^2 + |z - w|^2 \le t$. Hàm này tăng, không vượt quá $2 a_1$, và tiến tới $0$ khi $t \to 0$. Gọi $\chi$ là cận dưới đúng của mọi hàm $\alpha + \beta t$ với $\alpha, \beta \ge 0$ nằm trên $\chi_0$. Nếu $\chi_0 \le \alpha$ trên $[0, \delta]$, thì $\alpha + \frac{2 a_1}{\delta} t$ là một hàm trong số đó. Vậy $\chi(t) \to 0$.

## Chỉ cần năng lượng nhỏ

::: lemma lem:esy-meyers (Tính khả tích cao hơn cho hệ)
Cho $A$ đo được trên $B_R$, thỏa mãn điều kiện Legendre, với các hằng số $a_0$, $a_1$. Tồn tại $p > 2$ và $C$ chỉ phụ thuộc vào $n$, $N$, $a_0$ và $a_1$ sao cho với mỗi nghiệm yếu $u \in H^1(B_R; \mathbb{R}^N)$ của $\operatorname{div}(A \nabla u) = 0$ trong $B_R$
$$ \Big( \frac{1}{|B_{R/2}|} \int_{B_{R/2}} |\nabla u|^p \, dx \Big)^{1/p} \le C \Big( \frac{1}{|B_R|} \int_{B_R} |\nabla u|^2 \, dx \Big)^{1/2} . $$ {#eq:esy-meyers}
:::

::: proof
Như với @thm:ecz-meyers, ta có thể lấy $R = 1$. Với một hình cầu $B_{2r}(x) \subset B_1$, dùng @lem:esy-caccioppoli (a), trong đó $m$ là giá trị trung bình của $u$ trên $B_{2r}(x)$. Sau đó áp dụng @cor:esm-sobolev-poincare cho từng thành phần, với $s = \frac{2n}{n+2}$. Kết quả là bất đẳng thức Hölder ngược @eq:ecz-meyers-reverse với $f = 0$, và @lem:ecz-gehring với $g = |\nabla u|^s$, $q = \frac2s$ và $h = 0$ cho khẳng định.
:::

::: lemma lem:esy-small-energy (Năng lượng nhỏ thì giảm)
Cho $A(x, z)$ như trên, cho $u \in H^1(U; \mathbb{R}^N)$ là một nghiệm yếu của $\operatorname{div}(A(x, u) \nabla u) = 0$ trong $U$, và cho $0 < \gamma < 1$. Tồn tại $\varepsilon > 0$, $R_0 \in (0, 1]$ và $C$ chỉ phụ thuộc vào $n$, $N$, $a_0$, $a_1$, $\chi$ và $\gamma$ với tính chất sau. Nếu $B_R(x_0) \subset U$, $R \le R_0$ và $E(x_0, R) \le \varepsilon$, thì
$$ E(x_0, r) \le C \Big( \frac rR \Big)^{2\gamma} E(x_0, R) \qquad \text{với } 0 < r \le R . $$ {#eq:esy-small-energy}
:::

*Kế hoạch.* Đóng băng hệ số tại $x_0$ và tại giá trị trung bình của $u$. Sai số chỉ lớn ở nơi $u$ xa giá trị trung bình của nó, và theo @eq:esy-poincare, điều này chỉ xảy ra trên một phần nhỏ của hình cầu. Một hàm khả tích bình phương vẫn có thể tập trung toàn bộ năng lượng ở đó. Nhưng $|\nabla u|$ thuộc $L^p$ với $p > 2$, và điều này loại trừ khả năng ấy.

::: proof
Mọi hình cầu có tâm $x_0$, và $E(r) = E(x_0, r)$. Các hệ số $\tilde A(x) = A(x, u(x))$ đo được. Gọi $m$ là giá trị trung bình của $u$ trên $B_R$, và đặt $A_0 = A(x_0, m)$. Khi đó $-\operatorname{div}(A_0 \nabla u) = -\operatorname{div} F$ với $F = (A_0 - \tilde A) \nabla u$.

*Sai số.* Đặt $g(x) = |x - x_0|^2 + |u(x) - m|^2$. Theo @eq:esy-modulus, $|F| \le \chi(g) |\nabla u|$. Lấy $p$ từ @lem:esy-meyers. Theo bất đẳng thức Hölder với các số mũ $\frac p2$ và $\frac{p}{p-2}$,
$$ \int_{B_{R/2}} |F|^2 \, dx \le \Big( \int_{B_{R/2}} |\nabla u|^p \, dx \Big)^{\frac2p} \Big( \int_{B_{R/2}} \chi(g)^{\frac{2p}{p-2}} \, dx \Big)^{\frac{p-2}{p}} . $$
Theo @eq:esy-meyers, thừa số thứ nhất không vượt quá $C R^{n (\frac2p - 1)} \int_{B_R} |\nabla u|^2 \, dx$. Trong thừa số thứ hai, $\chi^{\frac{2p}{p-2}} \le C \chi$, vì $\chi \le 2 a_1$ và số mũ lớn hơn $1$. Hàm $\chi$ lõm, và $g > 0$ với $x \ne x_0$. Theo bất đẳng thức Jensen (@prop:lsp-jensen) cho $-\chi$ và theo @eq:esy-poincare,
$$ \frac{1}{|B_R|} \int_{B_R} \chi(g) \, dx \le \chi \Big( \frac{1}{|B_R|} \int_{B_R} g \, dx \Big) \le \chi \big( R^2 + C_P E(R) \big) . $$
Các lũy thừa của $R$ triệt tiêu nhau. Với $\kappa = \chi \big( R^2 + C_P E(R) \big)^{\frac{p-2}{p}}$ ta có
$$ \int_{B_{R/2}} |F|^2 \, dx \le C \kappa \int_{B_R} |\nabla u|^2 \, dx . $$ {#eq:esy-small-error}
*Một bước.* Theo @eq:esy-comparison-size trên $B_{R/2}$ và @eq:esy-small-error, tồn tại một hằng số $K \ge 1$ sao cho
$$ \int_{B_r} |\nabla u|^2 \, dx \le K \Big( \Big( \frac rR \Big)^n + \kappa \Big) \int_{B_R} |\nabla u|^2 \, dx \qquad \text{với } r \le R . $$
Với $r > \frac R2$, điều này là tầm thường nếu $K \ge 2^n$. Nhân với $r^{2-n}$, trong đó $r = \tau R$, ta được $E(\tau R) \le K ( \tau^2 + \tau^{2-n} \kappa ) \, E(R)$. Trước hết chọn $\tau \in (0, \frac12)$ với $2K \tau^2 \le \tau^{2\gamma}$. Ta chọn được vì $\gamma < 1$. Sau đó chọn $\varepsilon$ và $R_0$ nhỏ đến mức $\chi(R_0^2 + C_P \varepsilon)^{\frac{p-2}{p}} \le \tau^n$. Bây giờ $E(R) \le \varepsilon$ và $R \le R_0$ kéo theo
$$ E(\tau R) \le 2 K \tau^2 E(R) \le \tau^{2\gamma} E(R) . $$
*Mọi bán kính.* Vế phải vẫn không vượt quá $\varepsilon$. Vậy ta có thể lặp lại bước này cho $\tau R$, $\tau^2 R$, v.v., và $E(\tau^k R) \le \tau^{2\gamma k} E(R)$. Với $\tau^{k+1} R < r \le \tau^k R$ ta có $E(r) \le \tau^{2 - n} E(\tau^k R) \le \tau^{2 - n - 2\gamma} (\frac rR)^{2\gamma} E(R)$.
:::

## Tập các điểm có mật độ lớn

::: lemma lem:esy-density-set (Tập các điểm có mật độ lớn)
Cho $g \in L^1(U)$ không âm và $0 \le s < n$. Khi đó
$$ S = \Big\{ x \in U : \limsup_{r \to 0} \, r^{-s} \int_{B_r(x)} g \, dy > 0 \Big\} \qquad \text{thỏa mãn} \quad \mathcal{H}^s(S) = 0 . $$ {#eq:esy-density-set}
:::

Ở đây $\mathcal{H}^s$ là [[hausdorff-measure|độ đo Hausdorff]] của N6. Với $s = 0$, tập $S$ rỗng.

::: proof
Thác triển $g$ bằng $0$ ra $\mathbb{R}^n$. Với $\eta > 0$, gọi $S_\eta$ là tập các điểm mà tại đó giới hạn trên lớn hơn $\eta$. Theo định lý Lebesgue (@thm:ldiff-lebesgue-differentiation), với hầu khắp $x$, tích phân không vượt quá $C_x r^n$ khi $r$ nhỏ. Vì $s < n$, các điểm này không thuộc $S$. Vậy $|S_\eta| = 0$.

Lấy $\delta, \kappa > 0$. Vì $|S_\eta| = 0$, tồn tại một tập mở $V$ với $S_\eta \subset V \subset U$ và $\int_V g \, dx < \kappa$. Với mỗi $x \in S_\eta$, tồn tại một hình cầu $B_r(x) \subset V$ với $10 r \le \delta$ và $\int_{B_r(x)} g \, dy > \eta r^s$. Theo bổ đề Vitali (phần 2 của @thm:ldiff-vitali-lemma), có một họ đếm được các hình cầu $B_{r_k}(x_k)$ trong số này rời nhau, sao cho các hình cầu $B_{5 r_k}(x_k)$ phủ $S_\eta$. Vậy
$$ \mathcal{H}^s_\delta(S_\eta) \le \sum_k (10 r_k)^s \le \frac{10^s}{\eta} \sum_k \int_{B_{r_k}(x_k)} g \, dy \le \frac{10^s}{\eta} \int_V g \, dy \le \frac{10^s \kappa}{\eta} . $$
Cho $\kappa \to 0$ rồi cho $\delta \to 0$, ta được $\mathcal{H}^s(S_\eta) = 0$. Tập $S$ là hợp của các tập $S_{1/j}$, $j = 1, 2, \dots$
:::

## Định lý

::: theorem thm:esy-partial (Tính chính quy từng phần)
Cho $U \subset \mathbb{R}^n$ là một tập mở. Giả sử $A(x, z)$ thỏa mãn điều kiện Legendre với $a_0$, và các hệ số của nó bị chặn và liên tục đều trên $U \times \mathbb{R}^N$. Cho $u \in H^1(U; \mathbb{R}^N)$ là một nghiệm yếu của $\operatorname{div}(A(x, u) \nabla u) = 0$ trong $U$, và đặt
$$ S = \Big\{ x \in U : \limsup_{r \to 0} \, r^{2 - n} \int_{B_r(x)} |\nabla u|^2 \, dy > 0 \Big\} . $$ {#eq:esy-singular-set}
Khi đó $S$ đóng trong $U$, và $\mathcal{H}^{n-2}(S) = 0$. Sau khi thay đổi trên một tập có độ đo không, $u$ liên tục Hölder trên mỗi tập con compact của $U \setminus S$, với mọi số mũ $\gamma < 1$.
:::

::: proof
*Độ lớn của tập.* Đây là @lem:esy-density-set với $g = |\nabla u|^2$ và $s = n - 2$.

*Phần còn lại.* Cho $x_0 \in U \setminus S$ và $0 < \gamma < 1$, và lấy $\varepsilon$ và $R_0$ từ @lem:esy-small-energy. Vì $E(x_0, r) \to 0$, tồn tại $R \le R_0$ với $\bar B_R(x_0) \subset U$ và $E(x_0, R) < \varepsilon$. Với $R$ cố định, tích phân của $|\nabla u|^2$ trên $B_R(y)$ liên tục theo $y$, theo @thm:mct-dominated. Vậy tồn tại $\rho > 0$ sao cho $B_R(y) \subset U$ và $E(y, R) < \varepsilon$ với mọi $y \in B_\rho(x_0)$. Bổ đề cho
$$ E(y, r) \le C \varepsilon \Big( \frac rR \Big)^{2\gamma} \qquad \text{với mọi } y \in B_\rho(x_0) , \ 0 < r \le R . $$
Nói riêng, không điểm nào của $B_\rho(x_0)$ thuộc $S$, và do đó $S$ đóng trong $U$. Theo @eq:esy-poincare,
$$ \int_{B_r(y)} |u - u_{y,r}|^2 \, dx \le \omega_n r^n \, C_P \, E(y, r) \le C \varepsilon R^{-2\gamma} \, r^{n + 2\gamma} . $$
Đây là giả thiết của @thm:esc-campanato cho từng thành phần, với $V = B_\rho(x_0)$. Vậy $u$ liên tục Hölder với số mũ $\gamma$ ở gần $x_0$. Một tập con compact của $U \setminus S$ được phủ bởi hữu hạn hình cầu như vậy.
:::

Loại kết quả này được gọi là **tính chính quy từng phần**: nghiệm chính quy ở ngoài một tập đóng nhỏ. Tập $S$ là **tập kỳ dị** của $u$. Nó cũng là tập các điểm không có lân cận nào mà $u$ liên tục trên đó. Thật vậy, nếu $u$ liên tục ở gần $x$, thì @lem:esy-caccioppoli (a) với $m = u(x)$ cho $E(x, r) \le C \sup_{B_{2r}(x)} |u - u(x)|^2 \to 0$. @fig:esy-density so sánh các điểm chính quy và các điểm kỳ dị.

::: figure fig:esy-density {fig=n11-esy-density width=0.95}
Năng lượng chuẩn hóa với $n = 3$, hai trục theo thang lôgarit. (a) Con nhím $\frac{x}{|x|}$: tại điểm kỳ dị, $E(0, r) = 8\pi$ với mọi $r$, còn tại một điểm $x$ với $|x| = 1$, năng lượng này giảm như $r^2$. (b) Trường của De Giorgi $x |x|^{-\gamma}$ tại $0$: ở đây $E(0, r) = 34.86 \, r^{2 - 2\gamma}$ tăng khi $r \to 0$.
:::

Với con nhím, $S = \{0\}$, và $\mathcal{H}^{n-2}(\{0\}) = 0$ khi $n \ge 3$. Trường của De Giorgi cũng có $S = \{0\}$, nhưng định lý không bao gồm hệ của nó, vì $A(x)$ không liên tục. Với một hệ tuyến tính có hệ số liên tục, $g$ không có số hạng nào chứa $u$, việc $\kappa$ nhỏ chỉ là một điều kiện về $R$, và $S$ rỗng.

::: remark rem:esy-partial-better (Các kết quả tinh hơn)
1. Nếu $u$ bị chặn, thì chỉ cần $U$ bị chặn và $A$ liên tục trên $\bar U \times \mathbb{R}^N$. Các giá trị của $A$ khi $|z|$ lớn không có vai trò gì.
2. Nếu các hệ số liên tục Hölder theo $x$ và $z$, thì $A(x, u(x))$ liên tục Hölder trên các tập con compact của $U \setminus S$. Theo @thm:esy-linear, $\nabla u$ liên tục Hölder ở đó. Nếu $A$ trơn, thì từng bước một ta được $u$ trơn trong $U \setminus S$.
3. Tập này nhỏ hơn một chút so với điều định lý nói. Với $p$ từ @lem:esy-meyers, bất đẳng thức Hölder cho $E(x, r) \le C \big( r^{p - n} \int_{B_r(x)} |\nabla u|^p \, dy \big)^{2/p}$, và $|\nabla u|^p$ khả tích trên các tập con compact. Nếu $p < n$, thì $\mathcal{H}^{n-p}(S) = 0$ theo @lem:esy-density-set. Nếu $p \ge n$, thì $S$ rỗng.
:::

::: check chk:esy-partial
1. Lấy $n = 3$. Tập $S$ có thể là một đường cong độ dài $1$ không? Nó có thể là một tập Cantor có số chiều $\frac12$ không?
2. Tính $E(0, r)$ với $u(x) = Mx$, trong đó $M$ là một ma trận hằng.
3. Chứng minh của @lem:esy-small-energy dùng $p > 2$ ở đâu?
4. Vì sao ta cần tính liên tục đều của $A$ theo $z$, chứ không chỉ tính liên tục?
:::

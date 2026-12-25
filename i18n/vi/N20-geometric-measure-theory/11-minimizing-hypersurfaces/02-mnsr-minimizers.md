---
title: "Tập cực tiểu hóa chu vi"
source: content/N20-geometric-measure-theory/11-minimizing-hypersurfaces/02-mnsr-minimizers.md
source_hash: "1c31e822"
translator: agent
reviewed_by: ""
---

Từ đây trở đi $n \ge 2$, và $U \subset \mathbb{R}^n$ là mở. Một tập $E \subset \mathbb{R}^n$ có chu vi hữu hạn địa phương trong $U$ có pháp tuyến ngoài $\nu_E$ và biên rút gọn $\partial^*E \subset U$ của @def:fper-reduced-boundary.

## Biên cần xét

Chu vi không nhìn thấy các tập có độ đo không, nhưng biên tôpô thì có. Vì vậy trước hết ta chọn một tập tốt trong lớp mọi tập trùng với $E$ hầu khắp nơi. Gọi $U_1$ là tập mọi $x \in U$ với $|B(x, r) \setminus E| = 0$ với một $r > 0$ nào đó, và gọi $U_0$ là tập mọi $x \in U$ với $|B(x, r) \cap E| = 0$ với một $r > 0$ nào đó. Hai tập này mở và rời nhau, còn $U_1 \setminus E$ và $U_0 \cap E$ là các tập có độ đo không. Ta thêm $U_1$ vào $E$ và bỏ $U_0$ đi. Với tập mới, mà ta lại gọi là $E$, ta có
$$ U \cap \partial E = \{ x \in U : 0 < |E \cap B(x, r)| < |B(x, r)| \text{ với mọi } r > 0 \} . $$ {#eq:mnsr-boundary}
Đây là giá của $|D1_E|$ trong $U$. Thật vậy, nếu $|D1_E|(B) = 0$ với một hình cầu $B \subset U$ thì $|E \cap B| = 0$ hoặc $|B \setminus E| = 0$ theo @thm:fper-relative. Ngược lại, $D1_E = 0$ trong $U_0$ và trong $U_1$. *Mọi tập trong chương này đều là tập Borel thỏa mãn* @eq:mnsr-boundary. Luôn có thể chọn một tập Borel, vì mỗi tập đo được trùng với một tập Borel sai khác một tập có độ đo không.

::: definition def:mnsr-minimizer (Tập cực tiểu hóa chu vi) {lean="none: Mathlib has no sets of finite perimeter"}
Cho $E$ có chu vi hữu hạn địa phương trong $U$. Tập $E$ là một **tập cực tiểu hóa chu vi** trong $U$ nếu
$$ P(E; W) \le P(F; W) $$ {#eq:mnsr-minimizer}
với mỗi tập mở $W \Subset U$ và mỗi tập đo được $F$ mà bao đóng của $E \Delta F$ là một tập con compact của $W$. Một tập $F$ như vậy được gọi là một *tập so sánh* trong $W$.
:::

Ta nói ngắn gọn là *tập cực tiểu hóa*. Giá trị $P(F; W) = \infty$ được cho phép. Nếu nó hữu hạn thì $F$ có chu vi hữu hạn địa phương trong $U$, vì $F$ chính là $E$ ở ngoài tập compact $A = \overline{E \Delta F}$. Trên $U \setminus A$, các độ đo $|D1_E|$ và $|D1_F|$ trùng nhau. Vậy @eq:mnsr-minimizer nói rằng
$$ P(E; A) \le P(F; A) , $$ {#eq:mnsr-compact-form}
và cách chọn $W \supset A$ không quan trọng. Tập rỗng và $\mathbb{R}^n$ là các tập cực tiểu hóa. Một nửa không gian là một tập cực tiểu hóa trong $\mathbb{R}^n$ (@exr:mnsr-half-space), và nếu $E$ là một tập cực tiểu hóa thì phần bù của nó cũng vậy. Các tập của Mục 11.1 thì không.

::: example ex:mnsr-strip (Một dải)
Cho $E = \{ 0 < x_2 < d \}$ trong mặt phẳng. Bỏ hình chữ nhật $[0, L] \times (0, d)$ khỏi $E$. Biên mất hai cạnh có độ dài $L$ và được thêm hai cạnh có độ dài $d$. Vậy dải này không phải là một tập cực tiểu hóa trong $U$ nếu $U$ chứa một hình chữ nhật đóng $[p, p + L] \times [0, d]$ với $L > d$. Mỗi đường thẳng trong hai đường thẳng là biên của một tập cực tiểu hóa, nhưng hợp của chúng thì không. *Chu vi nhỏ nhất là một tính chất của toàn bộ biên, không phải của các mảnh nhỏ của nó.*
:::

## Các cận trong những hình cầu nhỏ

Cho $x \in U$ và $\overline{B}(x, R) \subset U$. Với $r < R$, ta viết $B_r = B(x, r)$. Ta cần chu vi của $E \setminus B_r$. Cho $r$ là một trong các bán kính của @lem:fper-cut, tức hầu hết mọi bán kính. Cho $X$ là một trường lớp $C^1$ với giá compact trong một tập mở $W$, trong đó $\overline{B}_r \subset W \Subset U$, và cho $|X| \le 1$. Ta trừ @eq:fper-cut khỏi công thức @eq:fper-normal cho $E$:
$$ \int_{E \setminus B_r} \operatorname{div} X \, dy = \int_{W \setminus B_r} X \cdot \nu_E \, d|D1_E| - \int_{E \cap \partial B_r} X \cdot \frac{y - x}{r} \, d\mathcal{H}^{n-1} . $$
Cận trên đúng theo $X$ cho
$$ P(E \setminus B_r; W) \le P(E; W \setminus B_r) + \mathcal{H}^{n-1}(E \cap \partial B_r) . $$ {#eq:mnsr-outside}
Nếu $E$ là một tập cực tiểu hóa thì $E \setminus B_r$ là một tập so sánh, và ta được
$$ P(E; B_r) \le \mathcal{H}^{n-1}(E \cap \partial B_r) . $$ {#eq:mnsr-cap-bound}
Nói bằng lời: phần của biên ở trong hình cầu có diện tích không quá diện tích của phần mặt cầu đóng kín lỗ thủng (@fig:mnsr-density).

::: figure fig:mnsr-density {fig=n20-mnsr-density width=0.95}
(a) Một tập $E$ và một hình cầu quanh một điểm biên. (b) Tập so sánh $E \setminus B_r$. Nó mất phần biên ở trong hình cầu và được thêm cung $E \cap \partial B_r$. (c) Thể tích $|E \cap B_r|$ của một nửa mặt phẳng và cận dưới $r^2/2$ của @prop:mnsr-density.
:::

::: proposition prop:mnsr-density (Các cận mật độ) {lean="none: Mathlib has no sets of finite perimeter"}
Cho $E$ là một tập cực tiểu hóa trong $U$, và cho $\overline{B}(x, r) \subset U$.

1. Ta có $P(E; B(x, r)) \le n \omega_n r^{n-1}$.
2. Nếu $x \in \partial E$ thì $|E \cap B(x, r)| \ge c_n r^n$ và $|B(x, r) \setminus E| \ge c_n r^n$ với $c_n = n^{-n/2}$.
3. Nếu $x \in \partial E$ thì $P(E; B(x, r)) \ge c'_n r^{n-1}$, trong đó $c'_n > 0$ chỉ phụ thuộc vào $n$.
:::

::: proof
*Phần 1.* Lấy $R > r$ với $\overline{B}(x, R) \subset U$. Theo @eq:mnsr-cap-bound, ta có $P(E; B_\rho) \le \mathcal{H}^{n-1}(\partial B_\rho) = n \omega_n \rho^{n-1}$ với hầu hết mọi $\rho \in (r, R)$. Cho $\rho \to r$.

*Phần 2.* Đặt $m(\rho) = |E \cap B_\rho|$ với $0 < \rho \le r$. Hàm này là Lipschitz, và $m'(\rho) = \mathcal{H}^{n-1}(E \cap \partial B_\rho)$ với hầu hết mọi $\rho$. Theo @eq:mnsr-boundary, $m(\rho) > 0$. Với hầu hết mọi $\rho$, bất đẳng thức đẳng chu (@cor:fper-isoperimetric), @lem:fper-cut và @eq:mnsr-cap-bound cho
$$ m^{(n-1)/n} \le \frac{P(E \cap B_\rho)}{2\sqrt n} = \frac{P(E; B_\rho) + m'}{2\sqrt n} \le \frac{m'}{\sqrt n} . $$ {#eq:mnsr-volume-ode}
Vậy $\big( m^{1/n} \big)' = \frac1n m^{1/n - 1} m' \ge \frac{1}{\sqrt n}$. Hàm $m^{1/n}$ là Lipschitz trên mỗi đoạn $[\rho_0, r]$ với $\rho_0 > 0$, và nó tiến tới $0$ khi $\rho \to 0$. Do đó $m(r)^{1/n} \ge \frac{r}{\sqrt n}$. Phần bù của $E$ là một tập cực tiểu hóa với cùng biên, nên nó có cùng cận.

*Phần 3.* Theo phần 2 và @thm:fper-relative, ta có $(c_n r^n)^{(n-1)/n} \le C(n) \, P(E; B(x, r))$.
:::

Hằng số đẳng chu tốt nhất, mà Chương 7 tìm ra, cho trong phần 2 cận $2^{-n} \omega_n$ thay cho $n^{-n/2}$. Với $n = 2$, số này là $0.785$ chứ không phải $0.5$. Ta chỉ cần các cận này dương.

::: example ex:mnsr-half-space (Các hằng số cho một nửa không gian)
Cho $E$ là một nửa không gian và $x \in \partial E$. Khi đó $|E \cap B(x, r)| = \frac{\omega_n}{2} r^n$ và $P(E; B(x, r)) = \omega_{n-1} r^{n-1}$.

| $n$ | $n^{-n/2}$ | $\omega_n / 2$ | $\omega_{n-1}$ | $n \omega_n$ |
| --- | --- | --- | --- | --- |
| $2$ | $0.50000$ | $1.57080$ | $2.00000$ | $6.28319$ |
| $3$ | $0.19245$ | $2.09440$ | $3.14159$ | $12.56637$ |
| $4$ | $0.06250$ | $2.46740$ | $4.18879$ | $19.73921$ |
| $8$ | $0.00024$ | $2.02936$ | $4.72477$ | $32.46970$ |

Các cận của @prop:mnsr-density ở xa các giá trị này. Trong Mục 11.5 ta tìm cận dưới tốt nhất cho chu vi: đó là $\omega_{n-1} r^{n-1}$. @exr:mnsr-upper-bound cải thiện cận trên theo hệ số $\frac12$.
:::

::: corollary cor:mnsr-boundary (Mọi biên trùng nhau)
Cho $E$ là một tập cực tiểu hóa trong $U$. Khi đó $\mathcal{H}^{n-1}\big( (U \cap \partial E) \setminus \partial^*E \big) = 0$ và $|D1_E| = \mathcal{H}^{n-1} \llcorner (U \cap \partial E)$.
:::

::: proof
Theo phần 2 của @prop:mnsr-density, không điểm nào của $U \cap \partial E$ có mật độ $0$ hoặc $1$ đối với $E$. Vậy $U \cap \partial E \subset \partial^eE$, và @thm:fper-federer cho khẳng định thứ nhất. Cùng với @thm:fper-degiorgi, nó kéo theo khẳng định thứ hai.
:::

Với một tập tổng quát có chu vi hữu hạn, điều này sai. Tập của @ex:fper-dense có một biên tôpô với diện tích vô hạn.

## Giới hạn của các tập cực tiểu hóa

Ta nói rằng $E_j \to E$ trong $L^1_{\mathrm{loc}}(U)$ nếu $|(E_j \Delta E) \cap K| \to 0$ với mỗi tập compact $K \subset U$. Các tập này có thể là tập cực tiểu hóa trong những tập mở khác nhau. Điều này quan trọng với các hình phóng to, khi cửa sổ lớn dần.

::: theorem thm:mnsr-compactness (Tính compact của các tập cực tiểu hóa) {lean="none: Mathlib has no sets of finite perimeter"}
Cho $U_j$ và $U$ là các tập mở sao cho mỗi tập con compact của $U$ nằm trong $U_j$ với mọi $j$ đủ lớn. Cho $E_j$ là một tập cực tiểu hóa trong $U_j$.

1. Một dãy con của $E_j$ hội tụ trong $L^1_{\mathrm{loc}}(U)$ tới một tập $E$.

Bây giờ giả sử $E_j \to E$ trong $L^1_{\mathrm{loc}}(U)$.

2. Tập $E$ là một tập cực tiểu hóa trong $U$.
3. Ta có $D1_{E_j} \to D1_E$ và $|D1_{E_j}| \to |D1_E|$ yếu-sao như các độ đo trên $U$. Vậy $P(E_j; B) \to P(E; B)$ với mỗi hình cầu $B \Subset U$ có $P(E; \partial B) = 0$.
4. Nếu $x_j \in \partial E_j$ và $x_j \to x \in U$ thì $x \in \partial E$. Mỗi điểm của $U \cap \partial E$ là giới hạn của các điểm $x_j \in \partial E_j$. Với một tập compact $K \subset U$ và $\varepsilon > 0$, với mọi $j$ đủ lớn ta có: mỗi điểm của $K \cap \partial E_j$ có khoảng cách nhỏ hơn $\varepsilon$ tới $\partial E$, và mỗi điểm của $K \cap \partial E$ có khoảng cách nhỏ hơn $\varepsilon$ tới $\partial E_j$.
:::

Các trường hợp quan trọng nhất là $U_j = U$, và $U = \mathbb{R}^n$ với $U_j = B(0, R_j)$ và $R_j \to \infty$.

::: proof
*Phần 1.* Một tập compact $K \subset U$ có một phủ hữu hạn bởi các hình cầu $B(x, r)$ với $\overline{B}(x, r) \subset U$. Theo phần 1 của @prop:mnsr-density, các số $P(E_j; B(x, r))$ bị chặn với $j$ lớn. Vậy phần 2 của @thm:fper-compactness, cùng một dãy con đường chéo cho các tập compact lớn dần, cho một giới hạn $E$ có chu vi hữu hạn địa phương.

*Phép so sánh.* Cho $F$ là một tập có chu vi hữu hạn địa phương trong $U$ mà $A = \overline{E \Delta F}$ là một tập con compact của $U$. Cho $W \Subset U$ là mở với $A \subset W$. Lấy $\eta \in C_c^\infty(W)$ với $0 \le \eta \le 1$ và $\eta = 1$ trong một lân cận của $A$. Ta dán các hàm, không dán các tập:
$$ u_j = \eta \, 1_F + (1 - \eta) \, 1_{E_j} , \qquad |Du_j| \le \eta \, |D1_F| + (1 - \eta) \, |D1_{E_j}| + |\nabla\eta| \, |1_F - 1_{E_j}| \, dx . $$ {#eq:mnsr-glue}
Công thức thứ hai suy ra từ quy tắc tích $D(\eta v) = \eta \, Dv + v \nabla\eta \, dx$. Ta có $0 \le u_j \le 1$. Theo @thm:fper-coarea, $|Du_j|(W) = \int_0^1 P(\{ u_j > t \}; W) \, dt$. Với $0 < t < 1$, tập $\{ u_j > t \}$ trùng với $E_j$ ở ngoài giá của $\eta$, nên nó là một tập so sánh cho $E_j$ trong $W$ khi $\overline{W} \subset U_j$. Do đó $P(E_j; W) \le |Du_j|(W)$. Số $P(E_j; W)$ hữu hạn. Ta trừ $\int_W (1 - \eta) \, d|D1_{E_j}|$ và được
$$ \int \eta \, d|D1_{E_j}| \le \int \eta \, d|D1_F| + \sup |\nabla\eta| \cdot \big| (E_j \Delta E) \cap \operatorname{supp} \eta \big| . $$ {#eq:mnsr-comparison}
Trong số hạng cuối, ta đã dùng $F = E$ ở ngoài $A$ và $\nabla\eta = 0$ trên $A$. Số hạng này tiến tới $0$.

*Phần 3.* Lấy $F = E$ và $A = \emptyset$. Khi đó @eq:mnsr-comparison đúng với mỗi $\eta \in C_c^\infty(U)$ có $0 \le \eta \le 1$, và $\limsup_j \int \eta \, d|D1_{E_j}| \le \int \eta \, d|D1_E|$. Mặt khác, các tập $\{ \eta > t \}$ là mở. Vậy @prop:fper-semicontinuous và bổ đề Fatou (@thm:mct-fatou) cho
$$ \int \eta \, d|D1_E| = \int_0^1 |D1_E|(\{ \eta > t \}) \, dt \le \liminf_{j \to \infty} \int \eta \, d|D1_{E_j}| . $$
Do đó các tích phân hội tụ với các hàm trơn $\eta \ge 0$. Các khối lượng bị chặn trên các tập compact, và mỗi hàm trong $C_c(U)$ là một giới hạn đều của các hiệu của những hàm $\eta$ như vậy với giá trong một tập compact chung. Vậy $|D1_{E_j}| \to |D1_E|$ yếu-sao, và $D1_{E_j} \to D1_E$ theo @prop:fper-semicontinuous. Phát biểu về các hình cầu là @prop:hcov-weak-limits.

*Phần 2.* Cho $F$ là một tập so sánh cho $E$ với $P(F; W) < \infty$. Trong @eq:mnsr-comparison, cho $j \to \infty$. Theo phần 3, ta được $\int \eta \, d|D1_E| \le \int \eta \, d|D1_F|$. Ở ngoài $A$, hai độ đo trùng nhau, và $\eta = 1$ trên $A$. Vậy $P(E; A) \le P(F; A)$, và đó là @eq:mnsr-compact-form.

*Phần 4.* Cho $x_j \in \partial E_j$ và $x_j \to x \in U$. Lấy $r > 0$ với $\overline{B}(x, 2r) \subset U$. Với $j$ lớn, hình cầu $B(x_j, r)$ nằm trong $B(x, 2r)$. Vậy $|E_j \cap B(x, 2r)| \ge c_n r^n$ và $|B(x, 2r) \setminus E_j| \ge c_n r^n$ theo @prop:mnsr-density. Ở giới hạn, $E$ có cùng các cận này. Điều này đúng với mọi $r$ nhỏ, và do đó $x \in \partial E$. Bây giờ cho $x \in U \cap \partial E$, và giả sử một hình cầu $B(x, r) \Subset U$ không chứa điểm nào của $\partial E_j$ với vô hạn $j$. Khi đó $P(E_j; B(x, r)) = 0$ với các $j$ này, và $P(E; B(x, r)) = 0$ theo @prop:fper-semicontinuous. Nhưng $x$ thuộc giá của $|D1_E|$. Các phát biểu đều suy ra từ đó, vì $K \cap \partial E$ và $K$ là compact: một dãy điểm vi phạm một trong hai phát biểu có một điểm giới hạn trong $K$, và điều này mâu thuẫn với những gì ta đã chứng minh.
:::

Giới hạn của các tập có chu vi hữu hạn có thể mất chu vi, như các đường răng cưa của @ex:vrfd-zigzag. *Các tập cực tiểu hóa không mất gì khi qua giới hạn*. Gần như mọi chứng minh của chương này đều dùng phần 3.

::: check chk:mnsr-minimizers
1. Một hình tròn trong mặt phẳng có phải là một tập cực tiểu hóa trong $\mathbb{R}^2$ không? Nó có phải là một tập cực tiểu hóa trong một hình tròn nhỏ quanh một điểm biên của nó không?
2. Cho $E$ là một tập cực tiểu hóa trong $U$ và $V \subset U$ là mở. Tập $E$ có phải là một tập cực tiểu hóa trong $V$ không?
3. Chứng minh phần 4 của @thm:mnsr-compactness dùng tính cực tiểu ở đâu? Hãy đưa ra các tập $E_j$ có chu vi hữu hạn với $E_j \to \emptyset$ trong $L^1_{\mathrm{loc}}(\mathbb{R}^2)$ và $0 \in \partial E_j$ với mọi $j$.
:::

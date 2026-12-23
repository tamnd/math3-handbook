---
title: "Nguyên lý cực đại Alexandrov"
source: content/N11-elliptic-equations/10-krylov-safonov/02-eks-abp.md
source_hash: "5b5e0d36"
translator: agent
reviewed_by: ""
---

## Các mặt phẳng đặt từ phía trên

::: definition def:eks-contact (Tập tiếp xúc trên)
Giả sử $U \subset \mathbb{R}^n$ mở và $u \colon U \to \mathbb{R}$. **Tập tiếp xúc trên** của $u$ là
$$ \Gamma^+ = \big\{ y \in U : \text{có } p \in \mathbb{R}^n \text{ sao cho } u(x) \le u(y) + p \cdot (x - y) \text{ với mọi } x \in U \big\} . $$ {#eq:eks-contact-set}
:::

Tại một điểm của $\Gamma^+$ có một mặt phẳng chạm vào đồ thị từ phía trên, và mặt phẳng này nằm phía trên toàn bộ đồ thị (một mặt phẳng tựa). Nếu $U$ lồi, đó là các điểm mà tại đó $u$ trùng với [[concave-function|hàm lõm]] nhỏ nhất nằm phía trên nó (@fig:eks-contact). Nếu $u$ khả vi tại $y \in \Gamma^+$, thì $u(x) - p \cdot x$ đạt cực đại tại $y$, nên $p = \nabla u(y)$. Nếu $u$ thuộc lớp $C^2$ ở gần $y$, thì ta còn có $D^2 u(y) \le 0$, nghĩa là không giá trị riêng nào dương.

::: figure fig:eks-contact {fig=n11-eks-contact width=0.9}
Hàm $u = 0.8 \sin \pi x + 0.33 \sin 5 \pi x - 0.25 \sin 2 \pi x$ trên $(0, 1)$. Đường nét đứt là hàm lõm nhỏ nhất nằm phía trên $u$. Các phần tô đậm của đồ thị và của trục là tập tiếp xúc trên. Đường mảnh là một tiếp tuyến tại một điểm tiếp xúc.
:::

Ý tưởng của Alexandrov là: một hàm có đỉnh cao phải có nhiều điểm tiếp xúc, vì có nhiều mặt phẳng tựa lên nó.

::: lemma lem:eks-contact (Độ dốc của các mặt phẳng)
Giả sử $U$ mở và bị chặn, có đường kính $d$, và $u \in C(\bar U) \cap C^1(U)$. Giả sử $m \ge 0$, $u \le m$ trên $\partial U$, và $M = \max_{\bar U} u - m > 0$. Khi đó
$$ B_{M/d}(0) \subset \nabla u \big( \{ y \in \Gamma^+ : u(y) > m \} \big) . $$ {#eq:eks-slopes}
:::

::: proof
Lấy $x_0 \in U$ với $u(x_0) = m + M$, và lấy $p$ với $|p| < \frac Md$. Hàm $v(x) = u(x) - p \cdot (x - x_0)$ đạt cực đại trên $\bar U$ tại một điểm $y$. Ta có
$$ u(y) = v(y) + p \cdot (y - x_0) \ge v(x_0) - |p| \, d > m + M - M = m . $$
Vậy $y \notin \partial U$. Trong $U$, bất đẳng thức $v(x) \le v(y)$ nói rằng $u(x) \le u(y) + p \cdot (x - y)$. Do đó $y \in \Gamma^+$, và $\nabla u(y) = p$.
:::

Bằng hình ảnh: lấy một mặt phẳng có độ dốc $p$ nhỏ, bắt đầu ở rất cao phía trên đồ thị, rồi hạ nó xuống. Lần đầu tiên nó chạm vào đồ thị là ở phía trên một điểm của $U$, không phải ở phía trên biên, vì độ dốc quá nhỏ để mặt phẳng xuống tới mép.

## Thể tích của tập các độ dốc

Vế trái của @eq:eks-slopes có thể tích $\omega_n (M/d)^n$. Vế phải là ảnh của một tập qua ánh xạ $\nabla u$. Một ảnh như vậy có thể lớn đến đâu?

Với $\varphi \in C^1(U; \mathbb{R}^n)$, một tập đo được $E \subseteq U$ và một hàm liên tục $g \colon \mathbb{R}^n \to [0, \infty)$, ta có
$$ \int_{\varphi(E)} g(p) \, dp \le \int_E g(\varphi(x)) \, |\det D\varphi(x)| \, dx . $$ {#eq:eks-area}
Để thấy điều này, đặt $U_0 = \{ \det D\varphi \ne 0 \}$. Theo @thm:cvar-sard, ảnh của tập các điểm nằm ngoài $U_0$ có độ đo $0$. Theo @thm:inverse-function, mỗi điểm của $U_0$ có một hình cầu mà trên đó $\varphi$ là một vi phôi lên ảnh của nó, và có một họ đếm được các hình cầu như vậy $V_1, V_2, \dots$ phủ $U_0$. Chia $E \cap U_0$ thành các phần đo được rời nhau $E_k \subset V_k$. Trên mỗi phần, @thm:cvar-change-of-variables cho đẳng thức, và $\varphi(E)$ là hợp của các ảnh, sai khác một tập có độ đo không. Các ảnh này đo được theo @cor:cvar-c1-measurable. Chúng có thể chồng lên nhau, nên khi lấy tổng ta chỉ được một bất đẳng thức.

Ta dùng @eq:eks-area với $\varphi = \nabla u$ và $D \varphi = D^2 u$. Phương trình được dùng đến qua một bất đẳng thức giữa định thức và vết. Với các ma trận đối xứng $A$ và $M$ thỏa mãn $A > 0$ và $M \ge 0$, ta có
$$ \det A \, \det M \le \Big( \frac{\operatorname{tr}(AM)}{n} \Big)^n . $$ {#eq:eks-det-trace}
Thật vậy, ma trận $A^{1/2} M A^{1/2} \ge 0$ có định thức $\det A \det M$ và vết $\operatorname{tr}(AM)$. Định thức là tích của các giá trị riêng, vết là tổng của chúng, và trung bình nhân không vượt quá trung bình cộng.

::: theorem thm:eks-abp (Nguyên lý cực đại Alexandrov)
Giả sử $U$ mở và bị chặn, có đường kính $d$. Giả sử $A$ đo được với các cận $a_0$ và $a_1$, và $c \ge 0$ đo được. Giả sử $u \in W^{2,n}_{\mathrm{loc}}(U) \cap C(\bar U)$ và $f_+ \in L^n(U)$ thỏa mãn
$$ -A : D^2 u + cu \le f \qquad \text{hầu khắp nơi trong } U . $$ {#eq:eks-subsolution}
Đặt $m = \max_{\partial U} u_+$. Khi đó
$$ \max_{\bar U} u \le m + C_n \, \frac{d}{a_0} \, \Big( \int_{\{ u > m \}} f_+^n \, dx \Big)^{1/n} , \qquad C_n = \frac{1}{n \, \omega_n^{1/n}} . $$ {#eq:eks-abp}
Nếu $u$ thuộc lớp $C^2$ trong $U$, thì chỉ cần lấy tích phân trên $\{ y \in \Gamma^+ : u(y) > m \}$.
:::

Đây là **nguyên lý cực đại Alexandrov**, còn được gắn với tên của Bakelman và Pucci. Trong cận này không có $a_1$ và cũng không có môđun liên tục của $A$, vì chứng minh không bao giờ so sánh $A$ tại hai điểm.

::: proof
Giả sử $M = \max u - m > 0$, vì nếu không thì không có gì phải chứng minh. Tại những điểm mà $u > m \ge 0$, ta có $cu \ge 0$, nên $-A : D^2 u \le f_+$ tại đó.

*Các hàm thuộc lớp $C^2$.* Đặt $E = \{ y \in \Gamma^+ : u(y) > m \}$. Tập này đo được, vì $\Gamma^+$ đóng trong $U$: nếu $y_k \to y$ trong $U$ với các độ dốc $p_k = \nabla u(y_k)$, thì $p_k \to \nabla u(y)$, và các bất đẳng thức vẫn đúng khi lấy giới hạn. Trên $E$, ta có $-D^2 u \ge 0$. Theo @lem:eks-contact, @eq:eks-area với $g = 1$, và @eq:eks-det-trace với $\det A \ge a_0^n$, ta được
$$ \omega_n \Big( \frac Md \Big)^n \le \int_E |\det D^2 u| \, dx \le \int_E \frac{1}{\det A} \Big( \frac{-A : D^2 u}{n} \Big)^n dx \le \frac{1}{(n a_0)^n} \int_E f_+^n \, dx . $$ {#eq:eks-abp-chain}
Lấy căn bậc $n$ hai vế.

*Các hàm thuộc $W^{2,n}$ bên trong $U$.* Lấy $0 < \delta < \frac M4$. Tập $K = \{ u \ge m + \delta \}$ là một tập con compact của $U$, vì $u \le m$ trên $\partial U$. Chọn một tập mở $V$ với $K \subset V \Subset U$. Các bản làm trơn $u_\varepsilon = u * \rho_\varepsilon$ hội tụ tới $u$ đều trên $\bar V$ và trong $W^{2,n}(V)$ (@prop:esb-local-approximation). Lấy $\varepsilon$ đủ nhỏ để $|u_\varepsilon - u| \le \delta$ trên $\bar V$. Trên $\partial V$ ta có $u < m + \delta$, nên $u_\varepsilon \le m + 2\delta$. Cực đại của $u$ đạt được trong $K$, nên $\max_{\bar V} u_\varepsilon - (m + 2\delta) \ge M - 3\delta > 0$. Ta dùng phần thứ nhất cho $u_\varepsilon$ trong $V$, tập có đường kính không vượt quá $d$, với $m + 2\delta$ thay cho $m$. Tại các điểm của tập mới $E_\varepsilon$ ta có $u_\varepsilon > m + 2\delta$, nên $u > m + \delta$. Vậy hầu khắp nơi trên $E_\varepsilon$
$$ 0 \le -A : D^2 u_\varepsilon \le f_+ + |A : D^2 (u - u_\varepsilon)| \le f_+ + C \, |D^2 u - D^2 u_\varepsilon| $$
với $C = \sqrt n \, a_1$. Từ @eq:eks-abp-chain và bất đẳng thức Minkowski ta được
$$ \omega_n^{1/n} \, \frac{M - 3\delta}{d} \le \frac{1}{n a_0} \Big( \lVert f_+ \rVert_{L^n(\{ u > m \})} + C \, \lVert D^2 u - D^2 u_\varepsilon \rVert_{L^n(V)} \Big) . $$
Trước hết cho $\varepsilon \to 0$, rồi cho $\delta \to 0$.
:::

Phần cuối cho thấy vì sao không gian cần dùng là $W^{2,n}$: sai số của phép làm trơn phải tiến tới $0$ trong $L^n$. Nó cũng cho thấy điều gì là không cần. Ta không giả sử $D^2 u$ thuộc $L^n$ cho tới biên, và biên của $U$ là tùy ý.

::: example ex:eks-ball (Hình cầu)
Lấy $u = 1 - |x|^2$ trong $U = B_1$. Hàm này lõm, nên mọi điểm đều là điểm tiếp xúc. Các độ dốc $\nabla u = -2x$ lấp đầy hình cầu $B_2$, có thể tích $2^n \omega_n$. Mặt khác, $|\det D^2 u| = 2^n$, và tích phân của nó trên $B_1$ cũng bằng số đó. Trong khi đó, @eq:eks-slopes chỉ bảo đảm hình cầu bán kính $\frac Md = \frac12$. Vậy @eq:eks-abp không chặt với hàm này: với $A = I$ và $f = 2n$, vế phải của nó là $C_n \cdot 2 \cdot 2n \, \omega_n^{1/n} = 4$, còn giá trị lớn nhất là $1$. Khi số chiều là $1$, hằng số có thể giảm đi một nửa (@exr:eks-one-dimension).
:::

Một hàm có hai cực đại cho thấy tập tiếp xúc có thể có một lỗ hổng (@fig:eks-slopes).

::: figure fig:eks-slopes {fig=n11-eks-slopes width=0.9}
Hàm $u = (1 - |x|^2)(1 + 2.2 \, x_1^2)$ trong đĩa đơn vị có hai cực đại. (a) Tập tiếp xúc trên của hàm là đĩa bỏ đi hình elip trắng, nơi không mặt phẳng nào chạm vào đồ thị từ phía trên. Hai sắc độ đánh dấu nửa trái và nửa phải của tập này. (b) Các độ dốc $\nabla u$ trên hai nửa đó, với cùng hai sắc độ. Đường tròn nhỏ có bán kính $\frac Md$ như trong @lem:eks-contact.
:::

::: example ex:eks-bumps (Không có cận với số mũ nhỏ)
Một chuẩn khác của $f$ có thể thay cho chuẩn $L^n$ không? Lấy $\varphi \in C_c^\infty(B_1)$ với $0 \le \varphi \le 1$ và $\varphi(0) = 1$, và đặt $u_\varepsilon(x) = \varphi(x / \varepsilon)$. Khi đó $\max u_\varepsilon = 1$, nhưng
$$ \lVert \Delta u_\varepsilon \rVert_{L^p(B_1)} = \varepsilon^{\frac np - 2} \, \lVert \Delta \varphi \rVert_{L^p(B_1)} \to 0 \qquad \text{với } p < \tfrac n2 . $$
Vậy ngay cả với toán tử Laplace cũng không có cận nào khi $p < \frac n2$. Với $-\Delta$, mỗi $p > \frac n2$ đều đủ, vì khi đó $W^{2,p}$ nằm trong $C(\bar U)$ (@thm:esm-embedding và @thm:ecz-solvability). Nếu ta muốn một hằng số chỉ phụ thuộc vào $A$ qua $a_0$ và $a_1$, thì số mũ không thể nhỏ hơn $n$ một lượng cố định: @prop:eks-nonuniqueness loại trừ mỗi $p < n$ khi $\frac{a_1}{a_0}$ lớn.
:::

## Khi có số hạng trôi

::: proposition prop:eks-abp-drift (Số hạng trôi bị chặn)
Giả sử $U$, $A$, $c$, $u$ và $m$ như trong @thm:eks-abp, $b \colon U \to \mathbb{R}^n$ đo được và bị chặn, và $-A : D^2 u + b \cdot \nabla u + cu \le f$ hầu khắp nơi trong $U$ với $f_+ \in L^n(U)$. Khi đó
$$ \max_{\bar U} u \le m + C d \, \lVert f_+ \rVert_{L^n(U)} , $$ {#eq:eks-abp-drift}
trong đó $C$ chỉ phụ thuộc vào $n$, $a_0$ và $\lVert b \rVert_{L^n(U)}$.
:::

Chứng minh là @exr:eks-drift. Nó dùng @eq:eks-area với $g(p) = (|p|^n + \mu^n)^{-1}$. Với trọng số này, các độ dốc lớn chỉ đóng góp ít, và đây là chỗ dạng tổng quát của @eq:eks-area có ích.

::: check chk:eks-abp
1. Tìm $\Gamma^+$ của $u(x) = |x|^2$ trong $B_1$, và của $u(x) = x_1$.
2. Chứng minh của @thm:eks-abp dùng $c \ge 0$ ở đâu?
3. Dùng @thm:eks-abp cho $-u$ để tìm một cận dưới của $u$ nếu $-A : D^2 u + cu \ge f$.
4. Giả sử $-A : D^2 u \le f$ với $u = 0$ trên $\partial U$, và $f > 0$ chỉ trên một tập $E$, với $f \le 1$. Tìm một cận trên của $u$ theo $|E|$.
:::

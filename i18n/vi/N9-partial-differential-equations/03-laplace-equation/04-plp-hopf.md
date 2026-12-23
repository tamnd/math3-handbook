---
title: "Điểm biên"
source: content/N9-partial-differential-equations/03-laplace-equation/04-plp-hopf.md
source_hash: "2806dd1a"
translator: agent
reviewed_by: ""
---

## Bổ đề Hopf

Cho $u$ điều hòa trên $U$ và không là hằng, và cho hàm này đạt cực đại trên $\bar U$ tại một điểm biên $z$. Khi ta đi từ $z$ vào trong $U$, hàm giảm. Vậy đạo hàm của nó theo hướng $\nu$ lớn hơn hay bằng $0$. Bổ đề Hopf nói nhiều hơn: đạo hàm đó dương.

::: theorem thm:plp-hopf (Bổ đề điểm biên của Hopf) {lean="none: Mathlib has no Hopf boundary point lemma and no interior ball condition"}
Cho $B = B(c, R)$, cho $z \in \partial B$ và $\nu = (z - c)/R$. Cho $u$ lớp $C^2$ trên $B$ và liên tục trên $B \cup \{z\}$, với $\Delta u \ge 0$ trên $B$ và
$$ u(x) < u(z) \quad \text{với mọi } x \in B . $$
Khi đó
$$ \liminf_{t \to 0^+} \frac{u(z) - u(z - t\nu)}{t} > 0 . $$ {#eq:plp-hopf}
Đặc biệt, nếu $u$ có đạo hàm $\partial_\nu u(z)$ từ phía trong thì đạo hàm này dương.
:::

::: proof
Kế hoạch có ba bước. Thu nhỏ hình cầu, để $u$ liên tục đến tận toàn bộ mặt cầu. Dựng một hàm $v$ trên một vành khăn, bằng $0$ trên mặt cầu ngoài, có $\Delta v > 0$ và giảm ra phía ngoài với một tốc độ dương. Sau đó so sánh $u - u(z)$ với một bội của $-v$.

*Bước 1.* Hình cầu tâm $\frac12(c + z)$ bán kính $\frac{R}{2}$ có $z$ nằm trên biên, với cùng vectơ $\nu$. Bao đóng của nó nằm trong $B \cup \{z\}$. Vậy ta có thể thay $B$ bằng hình cầu này. Khi đó $u$ liên tục trên $\bar B$, và $u < u(z)$ trên $\bar B$ trừ tại $z$. Ta lại viết $R$ cho bán kính mới và dời tâm về $0$.

*Bước 2.* Đặt $A = \{ x : \frac{R}{2} < |x| < R \}$, và với $\alpha > 0$ đặt
$$ v(x) = e^{-\alpha |x|^2} - e^{-\alpha R^2} . $$ {#eq:plp-barrier}
Khi đó $v = 0$ khi $|x| = R$ và $v > 0$ trong $A$. Từ $\partial v/\partial x_j = -2\alpha x_j e^{-\alpha |x|^2}$ ta được
$$ \Delta v = e^{-\alpha |x|^2} \big( 4\alpha^2 |x|^2 - 2n\alpha \big) . $$
Trên $A$ ta có $4\alpha^2 |x|^2 \ge \alpha^2 R^2$. Vậy với $\alpha = 4n/R^2$, biểu thức trong ngoặc ít nhất bằng $\alpha (\alpha R^2 - 2n) = 2n\alpha > 0$, và $\Delta v > 0$ trên $A$.

*Bước 3.* Mặt cầu $|x| = \frac{R}{2}$ là compact, và $u < u(z)$ trên mặt cầu đó. Vậy có một số $m > 0$ với $u \le u(z) - m$ ở đó. Chọn $\eta > 0$ đủ nhỏ để $\eta v \le m$ trên mặt cầu này, và đặt
$$ w = u - u(z) + \eta v $$
trên $\bar A$. Trên mặt cầu trong, $w \le -m + m = 0$. Trên mặt cầu ngoài, $v = 0$ và $w = u - u(z) \le 0$. Hơn nữa $\Delta w \ge \eta \Delta v > 0$ trên $A$. Theo @lem:plp-weak-maximum, $w \le 0$ trên $A$. Với $t > 0$ nhỏ, tại điểm $z - t\nu \in A$ điều này cho
$$ \frac{u(z) - u(z - t\nu)}{t} \ge \eta \, \frac{v(z - t\nu)}{t} \longrightarrow -\eta \, \partial_\nu v(z) = 2\eta \alpha R e^{-\alpha R^2} > 0 \qquad (t \to 0^+) . $$
Vậy giới hạn dưới ít nhất bằng $2 \eta \alpha R e^{-\alpha R^2}$.
:::

Đây là **bổ đề điểm biên của Hopf**, và @fig:plp-hopf minh họa chứng minh của nó. Một hàm như $v$, kiểm soát một hàm khác gần một điểm biên, được gọi là một hàm chắn. Chương 4 lại dùng các hàm chắn. Vành là quan trọng: tại tâm hình cầu $\Delta v = -2n\alpha < 0$.

::: figure fig:plp-hopf {fig=n9-plp-hopf width=0.95}
Chứng minh bổ đề Hopf. (a) Vành $A$ giữa hai mặt cầu bán kính $\frac{R}{2}$ và $R$, và điểm biên $z$ với pháp tuyến $\nu$. (b) Dọc theo bán kính đi tới $z$, với $u = x_1$ trong mặt phẳng và $R = 1$: đồ thị của $u - u(z)$ nằm dưới $-\eta v$, một hàm đi tới $z$ với độ dốc dương. Ở đây $\alpha = 4.5$ và $\eta = 1.59$. Mỗi $\alpha > 4$ đều làm cho $\Delta v > 0$ trên vành khăn này, nên giá trị nhỏ hơn này cũng dùng được.
:::

::: example ex:plp-hopf-hypotheses (Vai trò của các giả thiết)
Với $u = x_1$ trên hình cầu đơn vị, $z = (1, 0, \dots, 0)$ là điểm cực đại, và $\partial_\nu u(z) = 1$. Với hàm $u = -(1 - x_1)^2$ trên cùng hình cầu đó, đạo hàm tại $z$ bằng $0$, mặc dù $u < u(z)$ ở bên trong. Bổ đề không áp dụng được, vì $\Delta u = -2 < 0$. Tại một góc của $U$, không có hình cầu nào trong $U$ chạm vào góc. Ở đó một hàm điều hòa có thể có cực đại với đạo hàm bằng $0$ (@exr:plp-corner).
:::

## Bài toán Neumann

::: definition def:plp-neumann (Bài toán Neumann)
Cho $U$ bị chặn và mở, với biên lớp $C^1$. **Bài toán Neumann cho phương trình Laplace** với dữ kiện $f$ trên $U$ và $h$ trên $\partial U$ là bài toán tìm $u$ với
$$ -\Delta u = f \ \text{ trên } U , \qquad \partial_\nu u = h \ \text{ trên } \partial U . $$ {#eq:plp-neumann}
Ở đây $u$ thuộc lớp $C^2$ trên $U$ và lớp $C^1$ đến tận biên: $u$ và các đạo hàm cấp một của nó thác triển liên tục được lên $\bar U$. Đạo hàm $\partial_\nu u$ là $\nabla u \cdot \nu$ với gradient đã thác triển.
:::

::: lean def:plp-neumann
:::

Với một nhiệt độ dừng, $h = 0$ có nghĩa là biên không cho nhiệt đi qua. Nếu $u$ là một nghiệm thì $u + C$ là một nghiệm với mỗi hằng số $C$. Và dữ kiện phải tương thích với nhau. Nếu $\partial U$ trơn và $u$ trơn đến tận biên thì định lý divergence cho $\int_{\partial U} h \, dS = -\int_U f \, dx$ (@ex:pcl-neumann xét trường hợp $f = 0$). Có những nghiệm sai khác nhau nhiều hơn một hằng số không?

Ta nói $U$ có một hình cầu trong tại $z \in \partial U$ nếu có một hình cầu $B \subseteq U$ với $z \in \partial B$. Nếu $\partial U$ thuộc lớp $C^1$ thì các mặt phẳng tiếp xúc của $\partial B$ và $\partial U$ tại $z$ trùng nhau. Vậy các pháp tuyến hướng ra ngoài của $B$ và $U$ tại $z$ cũng trùng nhau. Một biên lớp $C^2$ có một hình cầu trong tại mỗi điểm [@gilbargtrudinger2001, Section 3.2].

::: corollary cor:plp-neumann (Tính duy nhất sai khác một hằng số) {lean="none: needs the Green identities on a domain with a normal derivative, which Mathlib does not have"}
Cho $U$ bị chặn, mở và liên thông, với biên lớp $C^1$ và một hình cầu trong tại mỗi điểm biên. Cho $u_1$ và $u_2$ là nghiệm của bài toán Neumann @eq:plp-neumann với cùng dữ kiện $f$ và $h$. Khi đó $u_1 - u_2$ là hằng.
:::

::: proof
Hàm $w = u_1 - u_2$ điều hòa trên $U$ và thuộc lớp $C^1$ đến tận biên, với $\partial_\nu w = 0$. Giả sử $w$ không là hằng. Hàm này đạt cực đại trên tập compact $\bar U$, và theo phần 1 của @thm:plp-strong-maximum, không điểm nào của $U$ là điểm cực đại. Vậy có một điểm cực đại $z \in \partial U$, và $w(x) < w(z)$ với mọi $x \in U$.

Cho $B \subseteq U$ là một hình cầu trong tại $z$. Theo @thm:plp-hopf, giới hạn dưới của $\frac1t \big( w(z) - w(z - t\nu) \big)$ dương. Nhưng thương này có giới hạn $\partial_\nu w(z)$. Thật vậy
$$ \frac{w(z) - w(z - t\nu)}{t} = \frac1t \int_0^t \nabla w(z - s\nu) \cdot \nu \, ds , $$
và $\nabla w$ liên tục trên $\bar U$. Vậy $\partial_\nu w(z) > 0$, mâu thuẫn.
:::

Nếu $U$ không liên thông, ta được một hằng số trên mỗi thành phần, và các hằng số này có thể khác nhau.

Với dữ kiện trơn tương thích và một tập $U$ trơn liên thông thì có một nghiệm. Các phương pháp của Chương 8 dẫn tới chứng minh.

::: check chk:plp-hopf
1. Cho $u$ điều hòa ở gần hình cầu đơn vị đóng và không là hằng, với cực tiểu trên hình cầu đạt tại điểm biên $z$. Dấu của $\partial_\nu u(z)$ là gì?
2. Với $f = \text{hằng}$ nào thì bài toán $-\Delta u = f$ trên hình cầu đơn vị của $\mathbb{R}^n$, $\partial_\nu u = 1$, có thể có nghiệm? Tìm một nghiệm.
3. Vì sao chứng minh của @thm:plp-hopf không dùng $v$ trên toàn hình cầu?
:::

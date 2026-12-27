---
title: "Giới hạn của các ánh xạ symplectic"
source: content/G16-symplectic-geometry/11-capacities-hofer/05-hofr-rigidity.md
source_hash: "50f5d946"
translator: agent
reviewed_by: ""
---

Các đạo hàm của một dãy ánh xạ hội tụ đều không nhất thiết hội tụ. Mục này chứng minh rằng dù vậy điều kiện symplectic vẫn còn lại sau khi qua giới hạn: một vi phôi là giới hạn đều của các vi phôi symplectic thì là symplectic. Chứng minh thay đạo hàm bằng dung lượng của các ellipsoid nhỏ, đại lượng mà ta thấy được qua một giới hạn đều.

## Các phép đồng phôi symplectic

Cho $M$ là một đa tạp. Nó thỏa tiên đề đếm được thứ hai, và nó chính quy, vì nó là Hausdorff và compact địa phương. Vậy theo định lý Urysohn (@thm:metz-urysohn) có một khoảng cách $d$ trên $M$ cho tôpô của $M$. Một dãy ánh xạ $\varphi_k \colon M \to M$ *hội tụ đều trên các tập compact* đến $\varphi$ nếu
$$ \sup_{x \in C} d(\varphi_k(x), \varphi(x)) \to 0 \qquad \text{với mỗi tập compact } C \subseteq M . $$ {#eq:hofr-uniform}

Điều này không phụ thuộc vào cách chọn $d$, nếu $\varphi$ liên tục. Cho $d'$ là một khoảng cách khác như vậy. Tập $\varphi(C)$ là compact, nên nó có một lân cận compact $C'$. Khoảng cách theo $d$ từ nó đến phần bù của phần trong của $C'$ là một số $r > 0$ nào đó, nên $\varphi_k(C) \subseteq C'$ với $k$ lớn. Ánh xạ đồng nhất từ $(C', d)$ đến $(C', d')$ liên tục đều, vì $C'$ là compact. Vậy sự hội tụ theo $d$ trên $C$ cho sự hội tụ theo $d'$.

::: definition def:hofr-symplectic-homeomorphism (Phép đồng phôi symplectic) {lean="none: Mathlib has no symplectic manifolds"}
Cho $(M, \omega)$ là một đa tạp symplectic. Một phép đồng phôi $\varphi$ của $M$ là một **phép đồng phôi symplectic** nếu có các vi phôi symplectic $\varphi_k$ của $M$ hội tụ đều đến $\varphi$ trên các tập compact.
:::

Các phép trượt của @fig:hofr-limit cho thấy ánh xạ đồng nhất là giới hạn của những ánh xạ có đạo hàm không hội tụ. @exr:hofr-twist cho một phép đồng phôi symplectic của mặt phẳng không khả vi tại một điểm. Định lý của mục này là về các phép đồng phôi symplectic mà là vi phôi.

## Các ánh xạ gần một ánh xạ tuyến tính

Bổ đề thứ nhất so sánh một ánh xạ với một ánh xạ tuyến tính $A$ trên một ellipsoid. Nếu hai ánh xạ này gần nhau một cách đều, thì ảnh của mỗi ánh xạ chứa một bản sao hơi nhỏ hơn của ảnh kia. Một quan hệ bao hàm suy ra từ khoảng cách. Quan hệ kia cần việc ánh xạ là mở, và một lập luận về tính liên thông.

::: lemma lem:hofr-cover (Các ánh xạ gần một ánh xạ tuyến tính) {lean="none: Mathlib has no symplectic capacities"}
Cho $E \subset \mathbb{R}^{2n}$ là một ellipsoid mở có tâm $0$, cho $A$ là một ánh xạ tuyến tính khả nghịch, cho $0 < \delta < 1$, và cho $K = A((1 - \delta)\overline E)$. Có $\eta > 0$ với tính chất sau. Cho $O \supseteq \overline E$ là tập mở, và cho $\chi \colon O \to \mathbb{R}^{2n}$ là một đơn ánh trơn có đạo hàm khả nghịch tại mỗi điểm và có $|\chi(z) - Az| < \eta$ với $z \in \overline E$. Khi đó
$$ \chi((1 - \delta)\overline E) \subseteq A(E) \qquad \text{và} \qquad K \subseteq \chi(E) . $$ {#eq:hofr-cover}
:::

::: proof
Tập $K$ là compact và nằm trong tập mở $A(E)$. Cho $\eta_1 > 0$ là khoảng cách từ nó đến phần bù của $A(E)$. Điểm $0$ nằm trong tập mở $A((1 - \delta)E) \subseteq K$, nên có một hình cầu $B^{2n}(\eta_0)$ nằm trong $K$. Đặt $\eta = \min(\eta_1, \eta_0)$.

*Quan hệ bao hàm thứ nhất.* Cho $z \in (1 - \delta)\overline E$. Khi đó $Az \in K$ và $|\chi(z) - Az| < \eta_1$. Vậy $\chi(z)$ nằm trong $A(E)$.

*Quan hệ bao hàm thứ hai.* Cho $V = \chi(E)$. Theo định lý hàm ngược, $\chi$ biến các tập mở thành các tập mở, nên $V$ là mở. Tập $\chi(\overline E)$ là compact và chứa $V$, nên bao đóng của $V$ nằm trong $\chi(E) \cup \chi(\partial E)$. Cho $z \in \partial E$. Khi đó $Az \notin A(E)$, nên $Az$ cách $K$ một khoảng ít nhất là $\eta_1$, và $|\chi(z) - Az| < \eta_1$ cho $\chi(z) \notin K$. Vậy $K$ không cắt $\chi(\partial E)$, và $K \cap \overline V = K \cap V$.

Do đó $K \cap V$ vừa mở vừa đóng trong $K$. Tập $K$ là lồi và do đó liên thông. Điểm $\chi(0)$ nằm trong $V$, và $|\chi(0)| < \eta_0$ cho $\chi(0) \in K$. Vậy $K \cap V$ khác rỗng, và $K \cap V = K$.
:::

::: lemma lem:hofr-derivative (Đạo hàm của một giới hạn) {lean="none: Mathlib has no symplectic capacities"}
Cho $U \subseteq \mathbb{R}^{2n}$ là tập mở, và cho $\varphi_k \colon U \to \mathbb{R}^{2n}$ là các phép nhúng symplectic hội tụ đều trên các tập con compact của $U$ đến một ánh xạ $\varphi$. Giả sử $\varphi$ khả vi tại $x_0 \in U$ và đạo hàm $A$ của nó tại đó khả nghịch. Khi đó $A^*\omega_0 = \omega_0$ hoặc $A^*\omega_0 = -\omega_0$.
:::

::: proof
Bổ đề giả thiết rằng $A$ khả nghịch. Trong @thm:hofr-eliashberg-gromov điều này đúng, vì ở đó $\varphi$ là một vi phôi.

*Rút gọn.* Các ánh xạ $z \mapsto \varphi_k(x_0 + z) - \varphi(x_0)$ là các phép nhúng symplectic của $U - x_0$, và chúng hội tụ đến $z \mapsto \varphi(x_0 + z) - \varphi(x_0)$. Vậy ta có thể giả sử $x_0 = 0$ và $\varphi(0) = 0$. Cho $c = w_G$, là một dung lượng theo @prop:hofr-equivalent.

*Đổi tỉ lệ.* Cố định một ellipsoid mở $E$ có tâm $0$ và một số $0 < \delta < 1$. Lấy $\eta$ từ @lem:hofr-cover, và cho $|z| \le b$ trên $E$. Vì $\varphi$ khả vi tại $0$, có $\lambda > 0$ với $\lambda \cdot 2\overline E \subseteq U$ và
$$ |\varphi(\lambda z) - \lambda Az| < \tfrac13\lambda\eta \qquad \text{với } z \in \overline E . $$ {#eq:hofr-rescale}
Sau đó chọn $k$ với $|\varphi_k - \varphi| < \frac13\lambda\eta$ trên tập compact $\lambda\overline E$, tập này chứa $0$. Trên tập mở $O = 2E$ cho
$$ \chi(z) = \frac{\varphi_k(\lambda z) - \varphi_k(0)}{\lambda} . $$ {#eq:hofr-chi}
Ánh xạ này là đơn ánh, và nó kéo lùi $\omega_0$ thành $\lambda^{-2} \cdot \lambda^2\omega_0 = \omega_0$. Vậy nó là một phép nhúng symplectic, và đạo hàm của nó khả nghịch. Với $z \in \overline E$ ba ước lượng cho
$$ |\chi(z) - Az| \le \frac{|\varphi_k(\lambda z) - \varphi(\lambda z)| + |\varphi(\lambda z) - \lambda Az| + |\varphi_k(0) - \varphi(0)|}{\lambda} < \eta . $$ {#eq:hofr-chi-close}

*Các dung lượng.* Theo quan hệ bao hàm thứ nhất của @lem:hofr-cover ánh xạ $\chi$ đặt $(1 - \delta)E$ vào $A(E)$. Vậy $(1 - \delta)^2c(E) \le c(A(E))$. Theo quan hệ bao hàm thứ hai $A((1 - \delta)E) \subseteq \chi(E)$. Tập $\chi(E)$ nhúng được vào $E$ bằng $\chi^{-1}$, ánh xạ xác định trên tập mở $\chi(O)$. Vậy $(1 - \delta)^2c(A(E)) \le c(\chi(E)) \le c(E)$. Số $c(E)$ là hữu hạn và dương theo @prop:hofr-ellipsoid. Cho $\delta \to 0$. Khi đó $c(A(E)) = c(E)$.

*Định lý tuyến tính.* Tập $A(E)$ lại là một ellipsoid mở có tâm $0$. Theo @cor:hofr-ellipsoid-width dung lượng $c$ là bề rộng tuyến tính $w_L$ trên các ellipsoid như vậy. Vậy $w_L(A(E)) = w_L(E)$ với mỗi ellipsoid mở $E$ có tâm $0$, và @cor:slin-width-rigidity cho $A^*\omega_0 = \pm\omega_0$.
:::

@fig:hofr-derivative cho thấy hai bước này. Các ánh xạ đã đổi tỉ lệ hội tụ đến $A$, và ở gần $A$ ảnh của một ellipsoid bị kẹp giữa hai bản sao của $A(E)$.

::: figure fig:hofr-derivative {fig=g16-hofr-derivative width=0.95}
(a) Các ảnh đã đổi tỉ lệ $(\varphi(x_0 + \lambda z) - \varphi(x_0))/\lambda$ của đường tròn đơn vị với ánh xạ $\varphi(q, p) = (q + p^2, p)$ tại điểm $x_0 = (0, \frac12)$, với $\lambda = 1$, $\frac12$ và $\frac18$, nét đứt, và ảnh của đường tròn dưới đạo hàm $A$, nét liền. (b) Biên của $\chi(E)$, nét liền, nằm giữa biên của $A(E)$ và biên của $A((1 - \delta)E)$, nét đứt, với một ánh xạ $\chi$ gần $A$ và $\delta = .2$.
:::

## Định lý của Eliashberg và Gromov

::: theorem thm:hofr-eliashberg-gromov (Eliashberg và Gromov) {lean="none: Mathlib has no symplectic manifolds"}
Cho $(M, \omega)$ là một đa tạp symplectic, và cho $\varphi_k$ là các vi phôi symplectic của $M$ hội tụ đều trên các tập compact đến một vi phôi $\varphi$. Khi đó $\varphi^*\omega = \omega$. Vậy một phép đồng phôi symplectic mà là vi phôi thì là symplectic.
:::

::: proof
*Bước 1: dạng, sai khác một dấu.* Cho $x_0 \in M$. Theo @thm:darb-darboux có các bản đồ Darboux $\Phi \colon W \to \mathbb{R}^{2n}$ tại $x_0$ và $\Phi' \colon W' \to \mathbb{R}^{2n}$ tại $\varphi(x_0)$, với $\Phi(x_0) = 0$. Chọn một lân cận compact $D \subseteq W \cap \varphi^{-1}(W')$ của $x_0$ với $\Phi(D) = \overline{B^{2n}(\rho)}$ với một $\rho > 0$ nào đó. Tập $\varphi(D)$ là compact và nằm trong $W'$. Vậy nó có một lân cận compact $C' \subseteq W'$, và khoảng cách từ nó đến phần bù của phần trong của $C'$ là một số $r > 0$ nào đó.

Với $k$ lớn ta có $d(\varphi_k, \varphi) < r$ trên $D$, nên $\varphi_k(D) \subseteq C' \subseteq W'$. Với các $k$ này các ánh xạ $g_k = \Phi' \circ \varphi_k \circ \Phi^{-1}$ là các phép nhúng symplectic của $B^{2n}(\rho)$ vào $\mathbb{R}^{2n}$. Ánh xạ $\Phi'$ liên tục đều trên $C'$, nên $g_k$ hội tụ đều trên $\overline{B^{2n}(\rho)}$ đến $g = \Phi' \circ \varphi \circ \Phi^{-1}$. Đạo hàm của $g$ tại $0$ khả nghịch. Theo @lem:hofr-derivative nó giữ nguyên $\omega_0$, sai khác một dấu. Vì $\Phi$ và $\Phi'$ chuyển $\omega$ thành $\omega_0$, điều này nói rằng $(\varphi^*\omega)_{x_0} = \pm\omega_{x_0}$.

*Bước 2: dấu là hằng địa phương.* Cho $M_+$ và $M_-$ là tập các điểm mà $\varphi^*\omega = \omega$ và tập các điểm mà $\varphi^*\omega = -\omega$. Cả hai dạng đều liên tục, nên cả hai tập đều đóng. Chúng rời nhau, vì $\omega_x \ne 0$ tại mỗi điểm. Theo Bước 1 chúng phủ $M$. Vậy mỗi tập vừa mở vừa đóng.

*Bước 3: dấu là $+$.* Cho $\hat M = M \times \mathbb{R}^2$ với dạng $\hat\omega = \omega + dq \wedge dp$ và khoảng cách $d((x, v), (y, w)) + |v - w|$. Mỗi tập compact của $\hat M$ nằm trong một tích của hai tập compact. Vậy các vi phôi symplectic $\varphi_k \times \mathrm{id}$ hội tụ đều trên các tập compact đến vi phôi $\varphi \times \mathrm{id}$. Giả sử $x \in M_-$. Khi đó tại điểm $(x, 0)$
$$ (\varphi \times \mathrm{id})^*\hat\omega = -\omega_x + dq \wedge dp . $$ {#eq:hofr-product-sign}
Đây không phải là $\hat\omega$, vì $\omega_x \ne 0$, và cũng không phải là $-\hat\omega$, vì $dq \wedge dp \ne 0$. Điều này mâu thuẫn với Bước 1 cho $\hat M$. Vậy $M_- = \emptyset$, và $\varphi^*\omega = \omega$.
:::

Mẹo dùng tích có tác dụng vì một dấu phải đúng cùng một lúc trên toàn bộ $T_x M \oplus \mathbb{R}^2$. Một ánh xạ đổi dấu $\omega$ không phải là giới hạn của bất kỳ ánh xạ symplectic nào, và $\varphi \times \mathrm{id}$ đổi dấu một nhân tử và giữ nguyên nhân tử kia.

Eliashberg công bố một lập luận năm 1987. Lập luận này dựa trên một định lý cấu trúc cho các mặt sóng, mà bài báo phát biểu không kèm chứng minh đầy đủ [@eliashberg1987]. Chứng minh của ta theo con đường dùng dung lượng của Ekeland và Hofer [@ekelandhofer1989], cũng là chứng minh trong cuốn sách của Hofer và Zehnder [@hoferzehnder1994]. Định lý làm cho các phép đồng phôi symplectic trở thành một lớp tự nhiên. Chúng có cư xử giống các vi phôi symplectic ở những khía cạnh khác hay không là chủ đề của tôpô symplectic $C^0$, mà chương này không trình bày.

::: check chk:hofr-rigidity
1. Cho $A = \operatorname{diag}(2, \frac12, 1, 1)$ trong các tọa độ $(q_1, p_1, q_2, p_2)$. Có đúng là $A^*\omega_0 = \pm\omega_0$ không? Tính $w_L(A(B^4(1)))$.
2. Vì sao Bước 3 của chứng minh không dùng được với $\varphi \times \varphi$ thay cho $\varphi \times \mathrm{id}$?
3. Các ánh xạ symplectic tuyến tính $A_k$ có thể hội tụ đều trên các tập compact đến một ánh xạ tuyến tính không khả nghịch không?
:::

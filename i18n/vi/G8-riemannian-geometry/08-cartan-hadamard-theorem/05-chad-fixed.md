---
title: "Điểm bất động"
source: content/G8-riemannian-geometry/08-cartan-hadamard-theorem/05-chad-fixed.md
source_hash: "2c5221c1"
translator: agent
reviewed_by: ""
---

Một nhóm hữu hạn các phép đẳng cự của mặt phẳng có một điểm bất động, chẳng hạn trung bình cộng của một quỹ đạo. Trong một đa tạp không có phép cộng các điểm, nhưng có một hình cầu nhỏ nhất.

::: proposition prop:chad-ball (Hình cầu nhỏ nhất)
Cho $A \subseteq H$ bị chặn và khác rỗng. Với $z \in H$, đặt $F(z) = \sup_{a \in A} d(z, a)^2$, và cho $r \ge 0$ với $r^2 = \inf F$. Có đúng một điểm $c \in H$ với $F(c) = r^2$. Với mọi $z \in H$,
$$ F(z) \ge r^2 + d(z, c)^2 . $$ {#eq:chad-centre}
:::

Vậy hình cầu đóng quanh $c$ có bán kính $r$ chứa $A$, và không hình cầu nào khác có bán kính không quá $r$ có tính chất này. Ta gọi $c$ là *tâm* của $A$. Chương này chỉ dùng tâm này. Chương 11 nghiên cứu một tâm khác, điểm có trung bình cộng của các bình phương khoảng cách nhỏ nhất. Nói chung, hai điểm này khác nhau (@exr:chad-finite-motions).

::: proof
Hàm $\sqrt{F}$ hữu hạn, và $|\sqrt{F(z)} - \sqrt{F(w)}| \le d(z, w)$. Vậy $F$ liên tục. Cho $z, w \in H$ có trung điểm $m$. Với mỗi $a \in A$, ta dùng @eq:chad-cat0 với $t = \frac{1}{2}$, rồi lấy supremum:
$$ r^2 \le F(m) \le \tfrac{1}{2} F(z) + \tfrac{1}{2} F(w) - \tfrac{1}{4} d(z, w)^2 . $$
Cho $F(z_i) \to r^2$. Khi đó $d(z_i, z_j)^2 \le 2(F(z_i) - r^2) + 2(F(z_j) - r^2)$, nên $(z_i)$ là một dãy Cauchy. Giới hạn $c$ của nó có $F(c) = r^2$. Cũng bất đẳng thức đó cho thấy rằng $c$ là duy nhất. Bây giờ cho $c_z$ là đường trắc địa từ $c$ đến $z$. Theo cùng cách đó, với $0 < t < 1$,
$$ r^2 \le F(c_z(t)) \le (1 - t) r^2 + t F(z) - t(1 - t) \, d(c, z)^2 . $$
Trừ đi $(1 - t)r^2$, chia cho $t$, rồi cho $t \to 0$.
:::

Trong @fig:chad-centre, ba điểm của $A$ xác định hình cầu.

::: figure fig:chad-centre {fig=g8-chad-centre width=1.0}
(a) Năm điểm của $\mathbb{H}^2$, hình cầu nhỏ nhất chứa chúng, và tâm $c$ của nó. Ba điểm trong số đó nằm trên biên. Đường gấp khúc cho thấy $40$ bước đầu tiên của quy tắc điểm xa nhất trong Mục 8.9. (b) Khoảng cách $d(c_i, c)$ với quy tắc này và cận $r/\sqrt{i}$, trong đó $r = 1.797$. Cả hai trục đều có thang lôgarit.
:::

::: theorem thm:chad-cartan-fixed-point (Định lý điểm bất động của Cartan)
Cho một nhóm $G$ tác động lên một đa tạp Hadamard $H$ bằng các phép đẳng cự, và giả sử một quỹ đạo của $G$ bị chặn. Khi đó có một điểm $c \in H$ với $gc = c$ với mọi $g \in G$. Nói riêng, điều này đúng nếu $G$ compact và tác động liên tục.
:::

::: proof
Cho $A = Gx$ là một quỹ đạo bị chặn, có tâm $c$. Với $g \in G$ ta có $gA = A$. Phép đẳng cự $g$ biến hình cầu nhỏ nhất của $A$ thành hình cầu nhỏ nhất của $gA = A$. Hình cầu này là duy nhất, nên $gc = c$. Nếu $G$ compact và tác động liên tục, thì quỹ đạo $Gx$ là ảnh của $G$ dưới $g \mapsto gx$. Vậy nó compact, và do đó bị chặn.
:::

Đây là **định lý điểm bất động của Cartan**.

::: corollary cor:chad-torsion-free (Không có cấp hữu hạn)
Cho $M$ đầy đủ và liên thông với $K \le 0$. Mỗi phần tử của $\pi_1(M)$ khác $1$ đều có cấp vô hạn.
:::

::: proof
Nhóm $\pi_1(M)$ tác động lên phủ phổ dụng, vốn là một đa tạp Hadamard, bằng các phép biến đổi phủ, và chúng là các phép đẳng cự. Một phần tử có cấp hữu hạn sinh ra một nhóm hữu hạn. Nhóm này có một điểm bất động theo @thm:chad-cartan-fixed-point. Nhưng một phép biến đổi phủ có một điểm bất động thì phải là ánh xạ đồng nhất.
:::

::: example ex:chad-compact-subgroups (Các nhóm ma trận compact)
Cho $G \subset \mathrm{SL}(2, \mathbb{R})$ là một nhóm con compact. Nó tác động lên nửa mặt phẳng trên $\mathbb{H}^2$ bởi $z \mapsto \frac{az + b}{cz + d}$, bằng các phép đẳng cự. Vậy có một điểm $z_0$ mà $G$ cố định. Chọn $h \in \mathrm{SL}(2, \mathbb{R})$ với $h z_0 = i$. Khi đó $hGh^{-1}$ cố định $i$, và các ma trận cố định $i$ là các ma trận của $\mathrm{SO}(2)$. Vậy mỗi nhóm con compact của $\mathrm{SL}(2, \mathbb{R})$ liên hợp với một nhóm con của $\mathrm{SO}(2)$. Chương 11 làm điều này cho $\mathrm{SL}(n, \mathbb{R})$.
:::

::: pitfall pit:chad-sphere-fixed (Độ cong dương)
Trên $S^n$, nhóm gồm hai phần tử $\mathrm{id}$ và $-\mathrm{id}$ không có điểm bất động. Chứng minh không còn đúng ở bước hình cầu nhỏ nhất. Một tập gồm hai điểm xuyên tâm đối có bán kính $\frac{\pi}{2}$, và mỗi điểm của mặt cầu $S^{n-1}$ ở giữa chúng là một tâm.
:::

::: check chk:chad-fixed
1. Tâm và bán kính của một tập gồm hai điểm $x, y \in H$ là gì?
2. Nhóm $\mathbb{Z}$ tác động lên $\mathbb{R}$ bằng các phép tịnh tiến. Giả thiết nào của @thm:chad-cartan-fixed-point không đúng?
3. Đa tạp $\mathbb{R}P^3$ bỏ đi một điểm có thể có một mêtric đầy đủ với $K \le 0$ không?
:::

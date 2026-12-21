---
title: Phép đồng phôi
source: content/G1-topology/02-maps-and-homeomorphisms/03-tmap-homeomorphisms.md
source_hash: "150f45c2"
translator: agent
reviewed_by: ""
---

Hai không gian là như nhau về mặt tôpô khi có một song ánh khớp các tập mở của chúng với nhau. N3 định nghĩa điều này cho các không gian mêtric (@def:mcont-homeomorphism), và định nghĩa chỉ cần đến tính liên tục.

::: definition def:tmap-homeomorphism (Phép đồng phôi)
Một **phép đồng phôi** $f \colon X \to Y$ là một song ánh sao cho $f$ và ánh xạ ngược $f^{-1}$ của nó đều liên tục. Khi đó $X$ và $Y$ là **đồng phôi**, và ta viết $X \cong Y$.
:::

::: lean def:tmap-homeomorphism
:::

Một song ánh $f$ là phép đồng phôi đúng khi, với mỗi $U \subseteq X$, tập $f(U)$ mở trong $Y$ đúng khi $U$ mở trong $X$: nghịch ảnh của $U$ qua $f^{-1}$ là $f(U)$. Vậy $f$ chuyển tôpô của $X$ thành tôpô của $Y$. Ánh xạ ngược của một phép đồng phôi và hợp của hai phép đồng phôi là các phép đồng phôi, theo @prop:tmap-composition, nên $\cong$ có tính phản xạ, đối xứng và bắc cầu. Giờ đây một [[topological-property]] là một tính chất của các không gian mà mọi phép đồng phôi đều giữ nguyên, chẳng hạn tính rời rạc, việc có một cơ sở đếm được, hay tính mêtric hóa được.

::: example ex:tmap-interval-line (Một khoảng và đường thẳng)
Ánh xạ $t \mapsto \tan(\pi (t - \tfrac12))$ là một song ánh liên tục từ $(0, 1)$ lên $\mathbb{R}$, với ánh xạ ngược liên tục $x \mapsto \tfrac12 + \tfrac1\pi \arctan x$. Vậy $(0, 1) \cong \mathbb{R}$. Nhờ các ánh xạ afin $t \mapsto a + (b - a) t$, mỗi khoảng mở $(a, b)$ đồng phôi với $\mathbb{R}$. Tính bị chặn không phải là một tính chất tôpô.
:::

Đường tròn $S^1 = \{ (u, v) \in \mathbb{R}^2 : u^2 + v^2 = 1 \}$ bỏ đi một điểm thì đồng phôi với đường thẳng. Ánh xạ kẻ một đường thẳng từ cực bắc $N = (0, 1)$ qua $p$ và lấy điểm mà đường thẳng đó cắt trục $v = 0$, như trong @fig:tmap-stereographic.

::: proposition prop:tmap-stereographic (Phép chiếu nổi)
Ánh xạ $\sigma(u, v) = u / (1 - v)$ là một phép đồng phôi từ $S^1 \setminus \{ N \}$ lên $\mathbb{R}$, với ánh xạ ngược
$$ \tau(t) = \Big( \frac{2t}{t^2 + 1}, \frac{t^2 - 1}{t^2 + 1} \Big) . $$
:::

::: proof
Cả hai ánh xạ đều liên tục, vì là thương của các đa thức với mẫu số khác không, do $v \ne 1$ trên $S^1 \setminus \{ N \}$. Điểm $\tau(t)$ nằm trên $S^1$, vì $(2t)^2 + (t^2 - 1)^2 = (t^2 + 1)^2$, và $\tau(t) \ne N$. Tiếp theo, $1 - (t^2 - 1)/(t^2 + 1) = 2/(t^2 + 1)$, nên $\sigma(\tau(t)) = t$. Với $(u, v)$ trên $S^1$ sao cho $v \ne 1$ và $t = u/(1 - v)$, ta được $t^2 = (1 - v^2)/(1 - v)^2 = (1 + v)/(1 - v)$. Vậy $t^2 + 1 = 2/(1 - v)$ và $t^2 - 1 = 2v/(1 - v)$, và $\tau(t) = (u, v)$. Vậy $\sigma$ và $\tau$ là hai song ánh ngược nhau.
:::

::: figure fig:tmap-stereographic {fig=g1-tmap-stereographic width=0.95}
Phép chiếu nổi. Đường thẳng từ $N$ qua một điểm $p$ của đường tròn cắt trục tại $\sigma(p)$. Các điểm gần $N$ đi ra xa trên trục, và nửa dưới của đường tròn đi lên $(-1, 1)$.
:::

Cùng công thức đó dùng được trên mặt cầu trong $\mathbb{R}^{n+1}$ (@exr:mcon-sphere). Một song ánh liên tục không nhất thiết là một phép đồng phôi, và N3 có cho một ví dụ (@ex:mcont-circle-bijection). Trong ngôn ngữ các tập mở, lý do rất ngắn gọn.

::: example ex:tmap-wrap (Quấn một khoảng quanh đường tròn)
Ánh xạ $w(t) = (\cos 2\pi t, \sin 2\pi t)$ là một song ánh liên tục từ $[0, 1)$ lên $S^1$. Tập $U = [0, \tfrac14)$ mở trong $[0, 1)$, vì nó bằng $(-1, \tfrac14) \cap [0, 1)$. Ảnh $w(U)$ của nó là một cung bắt đầu tại $w(0) = (1, 0)$ và chỉ đi về một phía. Mỗi tập mở của $S^1$ chứa $(1, 0)$ cũng chứa các điểm $w(t)$ với $t$ gần $1$, và các điểm này không nằm trong $w(U)$. Vậy $w(U)$ không mở, và $w^{-1}$ không liên tục (@fig:tmap-wrap).
:::

::: figure fig:tmap-wrap {fig=g1-tmap-wrap width=0.95}
Ánh xạ $w$ quấn $[0, 1)$ một vòng quanh đường tròn. Tập mở $U = [0, \tfrac14)$ đi tới một cung đậm kết thúc tại $w(0)$. Các điểm xám $w(t)$ với $t$ gần $1$ tiến sát $w(0)$ từ phía dưới, bên ngoài $w(U)$.
:::

Để chứng minh hai không gian không đồng phôi, ta tìm một tính chất tôpô mà không gian này có còn không gian kia không có. N3 đếm số mảnh còn lại khi bỏ đi một điểm (@def:mcon-cut-point), và @fig:tmap-letters phân loại các chữ cái in hoa theo cách đó. Các chữ cái trong cùng một ô đồng phôi với nhau; Chương 4 chứng minh các bất biến này cho các không gian tôpô.

::: figure fig:tmap-letters {fig=g1-tmap-letters width=1}
Các chữ cái in hoa, vẽ bằng nét mảnh, chia thành tám lớp. Một chấm đánh dấu một điểm mà tại đó ba nét trở lên gặp nhau. Các chữ cái trong một ô đồng phôi với nhau, và các chữ cái ở những ô khác nhau thì không.
:::

Thường thì một không gian nằm trong một không gian khác như một bản sao.

::: definition def:tmap-embedding (Phép nhúng)
Một ánh xạ $f \colon X \to Y$ là một **phép nhúng** khi nó là đơn ánh liên tục, và song ánh $f \colon X \to f(X)$ là một phép đồng phôi, với tôpô con trên $f(X)$.
:::

::: lean def:tmap-embedding
:::

Phép bao hàm của một tập con $A \subseteq X$ là một phép nhúng. Với một ánh xạ liên tục $g \colon \mathbb{R} \to \mathbb{R}$, ánh xạ $x \mapsto (x, g(x))$ là một phép nhúng của $\mathbb{R}$ lên đồ thị của $g$, vì ánh xạ ngược của nó là thu hẹp của phép chiếu $(x, y) \mapsto x$. Ánh xạ $w$ của @ex:tmap-wrap là đơn ánh liên tục, nhưng không phải là một phép nhúng.

::: check chk:tmap-homeomorphisms
1. Tìm một phép đồng phôi từ $(0, 1)$ lên $(0, \infty)$.
2. Ánh xạ đồng nhất từ $\mathbb{R}$ với tôpô rời rạc vào $\mathbb{R}$ với tôpô thông thường có phải là một phép đồng phôi không?
3. Chứng minh rằng một phép đồng phôi biến bao đóng của mỗi tập $A$ thành bao đóng của $f(A)$.
:::

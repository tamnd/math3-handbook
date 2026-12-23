---
title: "Nón tiệm cận"
source: content/G17-geometric-group-theory/02-quasi-isometries/07-qiso-cones.md
source_hash: "fbb17c7d"
translator: agent
reviewed_by: ""
---

Với một không gian mêtric $(X, d)$, không gian $(X, \frac1n d)$ là $X$ nhìn từ khoảng cách $n$, như trong @fig:qiso-opening. Ta muốn có một giới hạn của các không gian này, nhưng các số $\frac1n d(x_n, y_n)$ không nhất thiết hội tụ. Một siêu lọc chọn một giới hạn cho mỗi dãy bị chặn.

Cho $\omega$ là một [[set-ultrafilter|siêu lọc]] trên $\{1, 2, 3, \dots\}$ chứa mọi tập có phần bù hữu hạn. Theo @thm:club-ultrafilter-exists có một siêu lọc như vậy. Cho $(a_n)$ là một dãy số thực bị chặn. Khi đó có đúng một $a \in \mathbb{R}$ sao cho $\{ n : |a_n - a| < \epsilon \} \in \omega$ với mọi $\epsilon > 0$. Ta viết $a = \lim_\omega a_n$. Để tìm $a$, hãy chia đôi một đoạn chứa mọi $a_n$. Với một trong hai nửa, tập các $n$ mà $a_n$ nằm trong nửa này thuộc $\omega$. Tiếp tục với nửa này. Các đoạn co lại về một điểm $a$. Chỉ có một $a$, vì hai tập không giao nhau không thể cùng thuộc $\omega$. Tập $\omega$ đóng đối với phép giao hữu hạn, nên các quy tắc thông thường đúng cho tổng, bội, giá trị tuyệt đối và $\leq$. Nếu $a_n$ hội tụ, thì $\lim_\omega a_n$ là giới hạn thông thường.

::: definition def:qiso-asymptotic-cone (Nón tiệm cận)
Cho $(X, d)$ là một không gian mêtric và $p \in X$. Lấy mọi dãy $(x_n)$ trong $X$ mà các số $\frac1n d(p, x_n)$ bị chặn, và đặt
$$ d_\omega\big( (x_n), (y_n) \big) = \lim_\omega \frac{d(x_n, y_n)}{n} . $$ {#eq:qiso-cone-metric}
Đồng nhất hai dãy nếu số này là $0$. Tập các lớp $[x_n]$ với mêtric $d_\omega$ là **nón tiệm cận** $\operatorname{Cone}_\omega(X)$.
:::

Một điểm $p$ khác cho cùng các dãy đó và cùng nón đó. Nón có thể phụ thuộc vào $\omega$ [@drutukapovich2018, Chapter 10]. Nón của một không gian bị chặn là một điểm.

::: theorem thm:qiso-cone-invariant (Nón của các không gian tựa đẳng cự với nhau)
Cho $f \colon X \to Y$ là một phép nhúng tựa đẳng cự với các hằng số $(L, C)$. Khi đó $\hat f[x_n] = [f(x_n)]$ xác định một ánh xạ $\hat f \colon \operatorname{Cone}_\omega(X) \to \operatorname{Cone}_\omega(Y)$ với
$$ \frac1L d_\omega(\xi, \eta) \leq d_\omega(\hat f(\xi), \hat f(\eta)) \leq L \, d_\omega(\xi, \eta) . $$ {#eq:qiso-cone-map}
Nếu $f$ là một tựa đẳng cự, thì $\hat f$ là một phép đồng phôi.
:::

::: proof
Chia @eq:qiso-embedding cho $n$. Ta được
$$ \frac1L \frac{d(x_n, y_n)}{n} - \frac{C}{n} \leq \frac{d(f(x_n), f(y_n))}{n} \leq L \frac{d(x_n, y_n)}{n} + \frac{C}{n} . $$
Với $y_n = p$, điều này cho thấy $(f(x_n))$ là một trong các dãy cho $Y$ và điểm gốc $f(p)$. Giới hạn $\lim_\omega$ cho @eq:qiso-cone-map, vì $\frac{C}{n} \to 0$. Vậy $\hat f$ được định nghĩa tốt, liên tục và là đơn ánh, và ánh xạ ngược của nó trên ảnh là liên tục. Nếu $f$ là một tựa đẳng cự, hãy lấy $g$ là tựa nghịch đảo của @prop:qiso-inverse, và cho $[y_n] \in \operatorname{Cone}_\omega(Y)$. Khi đó $x_n = g(y_n)$ cho một điểm của $\operatorname{Cone}_\omega(X)$, và $d(f(x_n), y_n) \leq C$. Vậy $\hat f[x_n] = [y_n]$.
:::

Sai số $C$ đã mất, và chỉ còn lại nhân tử $L$. @fig:qiso-cone cho thấy các hình cầu của $\mathbb{Z}^2$ trên đường đi đến nón.

::: figure fig:qiso-cone {fig=g17-qiso-cone width=1.0}
Hình cầu bán kính $n$ quanh $0$ trong $\mathbb{Z}^2$ đối với mêtric từ, vẽ theo tỉ lệ $\frac1n$. (a) $n = 1$ với $5$ điểm. (b) $n = 4$ với $41$ điểm. (c) $n = 16$ với $545$ điểm. Đường vẽ là mặt cầu đơn vị $|u_1| + |u_2| = 1$ trong nón.
:::

::: example ex:qiso-cone-lattice (Nón của $\mathbb{Z}^k$)
Cho $\mathbb{Z}^k$ có mêtric từ đối với cơ sở chính tắc, $d(x, y) = \|x - y\|_1$ với $\|u\|_1 = |u_1| + \dots + |u_k|$. Với một dãy có $\frac1n \|x_n\|_1$ bị chặn, đặt $\Phi[x_n] = \lim_\omega \frac{x_n}{n} \in \mathbb{R}^k$, theo từng tọa độ. Theo các quy tắc cho $\lim_\omega$, ta có
$$ d_\omega([x_n], [y_n]) = \lim_\omega \Big\| \frac{x_n}{n} - \frac{y_n}{n} \Big\|_1 = \big\| \Phi[x_n] - \Phi[y_n] \big\|_1 . $$
Vậy $\Phi$ được định nghĩa tốt và bảo toàn khoảng cách. Nó là toàn ánh: với $v \in \mathbb{R}^k$, làm tròn xuống mỗi tọa độ của $nv$ để được $x_n$. Vậy $\operatorname{Cone}_\omega(\mathbb{Z}^k)$ là $\mathbb{R}^k$ với chuẩn $\|\cdot\|_1$, với mỗi $\omega$ (@fig:qiso-cone).
:::

::: corollary cor:qiso-dimension (Số chiều của một lưới)
Nếu $\mathbb{Z}^m$ và $\mathbb{Z}^n$ tựa đẳng cự với nhau, thì $m = n$.
:::

::: proof
Theo @thm:qiso-cone-invariant và @ex:qiso-cone-lattice, $\mathbb{R}^m$ và $\mathbb{R}^n$ đồng phôi với nhau. Theo @cor:exc-invariance-dimension, $m = n$.
:::

::: check chk:qiso-cones
1. Cho $\omega$ chứa tập các số chẵn. Giới hạn $\lim_\omega (-1)^n$ là gì?
2. Điểm nào của $\operatorname{Cone}_\omega(\mathbb{Z}^2)$ được cho bởi $x_n = (\lfloor \sqrt n \rfloor, 3n)$?
3. Nón của nửa đường thẳng $[0, \infty)$ là gì?
:::

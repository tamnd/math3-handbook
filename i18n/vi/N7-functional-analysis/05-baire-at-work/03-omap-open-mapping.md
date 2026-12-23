---
title: Định lý ánh xạ mở
source: content/N7-functional-analysis/05-baire-at-work/03-omap-open-mapping.md
source_hash: "ed62a838"
translator: agent
reviewed_by: ""
---

Một ánh xạ liên tục kéo các tập mở về thành các tập mở. Một [[open-map|ánh xạ mở]] làm điều ngược lại: nó biến các tập mở thành các tập mở. Phép chiếu $(x, y) \mapsto x$ của $\mathbb{R}^2$ lên $\mathbb{R}$ là mở, và một ánh xạ tuyến tính từ $\mathbb{R}^n$ lên $\mathbb{R}^m$ là mở. Phần ghi chú của N3 đã hứa rằng định lý Baire mở rộng điều này cho các không gian Banach. Trong cả mục này, $B_X$ là hình cầu đơn vị mở của $X$, và $B(y, r)$ là hình cầu mở trong $Y$ có tâm $y$ và bán kính $r$.

::: theorem thm:omap-open-mapping (Định lý ánh xạ mở)
Cho $X$ và $Y$ là các không gian Banach, và cho $T \in B(X, Y)$ là toàn ánh.

1. $T$ biến mỗi tập mở của $X$ thành một tập mở của $Y$.
2. Có một hằng số $c$ sao cho mỗi $y \in Y$ bằng $T x$ với một $x$ nào đó thỏa $\lVert x \rVert \le c \lVert y \rVert$.
:::

::: lean thm:omap-open-mapping
:::

Đây là **định lý ánh xạ mở cho không gian Banach**. Chứng minh có ba bước. Bước thứ nhất dùng tính đầy đủ của $Y$ và định lý Baire. Bước thứ hai dùng tính đầy đủ của $X$.

::: proof
*Bước 1: bao đóng của $T(B_X)$ chứa một hình cầu.* Gọi $K$ là bao đóng của $T(B_X)$. Tập $T(B_X)$ lồi và đối xứng, tức $-y \in T(B_X)$ với mỗi $y \in T(B_X)$, và bao đóng $K$ của nó cũng vậy. Vì $T$ là toàn ánh, $Y = \bigcup_n T(n B_X) \subseteq \bigcup_n n K$. Mỗi $n K$ đều đóng, và $Y$ đầy đủ. Theo phần 3 của @cor:baire-category, có một $n K$ chứa một hình cầu $B(y_0, r)$. Do tính đối xứng, $n K$ chứa $B(-y_0, r)$. Mỗi $y$ với $\lVert y \rVert < r$ là trung điểm $\frac12 (y_0 + y) + \frac12 (-y_0 + y)$ của hai điểm thuộc $n K$, nên $y \in n K$ do tính lồi. Với $\delta = r/n$, ta được $B(0, \delta) \subseteq K$, như trong @fig:omap-baire-step. Bằng phép co giãn, bao đóng của $T(t B_X)$ chứa $B(0, t \delta)$ với mỗi $t > 0$.

*Bước 2: xấp xỉ liên tiếp.* Cho $\lVert y \rVert < \delta$. Theo bước 1, có $x_1$ với $\lVert x_1 \rVert < 1$ và $\lVert y - T x_1 \rVert < \delta/2$. Theo bước 1 với $t = \frac12$, có $x_2$ với $\lVert x_2 \rVert < \frac12$ và $\lVert y - T x_1 - T x_2 \rVert < \delta/4$. Bằng quy nạp, ta được các $x_k$ với
$$ \lVert x_k \rVert < 2^{1-k} , \qquad \lVert y - T s_k \rVert < \delta \, 2^{-k} , \qquad s_k = x_1 + \dots + x_k , $$ {#eq:omap-approximation}
như trong @fig:omap-approximation. Chuỗi $\sum_k x_k$ hội tụ tuyệt đối, nên nó hội tụ tới một $x$ nào đó trong không gian Banach $X$ (@thm:nsp-absolute-series). Khi đó $\lVert x \rVert \le \sum_k \lVert x_k \rVert < 2$, và $T x = \lim_k T s_k = y$. Điều này chứng tỏ $B(0, \delta) \subseteq T(2 B_X)$, nên $B(0, \delta/2) \subseteq T(B_X)$.

*Bước 3: các tập mở.* Cho $U \subseteq X$ là một tập mở, và cho $x \in U$ với $x + \varepsilon B_X \subseteq U$. Theo bước 2, $T(U)$ chứa $T x + \varepsilon T(B_X) \supseteq B(T x, \varepsilon \delta / 2)$. Vậy $T(U)$ mở. Với phần 2, cho $y \ne 0$ và $y' = \frac{\delta}{4 \lVert y \rVert} y$. Bước 2 cho $x' \in B_X$ với $T x' = y'$, và $x = \frac{4 \lVert y \rVert}{\delta} x'$ thỏa $T x = y$ và $\lVert x \rVert \le \frac{4}{\delta} \lVert y \rVert$.
:::

::: figure fig:omap-baire-step {fig=n7-omap-baire-step width=0.95}
Bước 1 của chứng minh. Trái: các tập lồi đóng $n K$ phủ $Y$, nên một trong số chúng chứa một hình cầu. Phải: nhờ tính đối xứng và tính lồi, hình cầu được dời về gốc tọa độ.
:::

::: figure fig:omap-approximation {fig=n7-omap-approximation width=0.95}
Bước 2 của chứng minh, với $T(a, b) = (a, 0.8 \, b)$ trên $\mathbb{R}^2$. Mỗi số hạng hiệu chỉnh $x_k$ dài bằng một nửa số hạng trước nó, các tổng riêng $s_k$ hội tụ tới $x$, và $T s_k$ hội tụ tới $y$.
:::

Bước 1 chỉ tìm được một hình cầu trong bao đóng của $T(B_X)$, vì định lý Baire làm việc với các tập đóng, và bước 2 loại bỏ bao đóng. Ảnh của hình cầu đơn vị đóng không nhất thiết đóng. Với $T a = \sum_k (1 - \frac1k) a_k$ trên $\ell^1$, mỗi $a$ với $\lVert a \rVert_1 \le 1$ có $|T a| \le \sum_k (1 - \frac1k) |a_k| < 1$, trong khi $T e_k = 1 - \frac1k \to 1$. Vậy ảnh của hình cầu đơn vị đóng là $(-1, 1)$.

Bước 2 chỉ dùng hai sự kiện: bao đóng của $T(B_X)$ chứa một hình cầu tâm $0$, và $X$ đầy đủ. Mục 5.4 dùng lại bước 2 một lần nữa mà không cần đến Baire.

Một ánh xạ tuyến tính $T$ với $T(B_X) \supseteq B(0, \delta)$ là toàn ánh, vì ảnh của nó là một không gian con chứa một hình cầu tâm $0$. Vậy một ánh xạ tuyến tính mở là toàn ánh, và điều kiện của định lý là cần thiết. Không có tính đầy đủ thì định lý sai: ánh xạ đồng nhất của $C[0, 1]$ từ chuẩn max sang chuẩn $\lVert f \rVert_1 = \int_0^1 |f|$ bị chặn và là toàn ánh, và Mục 5.4 chỉ ra rằng nó không mở.

## Nghiệm có kiểm soát

Phần 2 nói rằng phương trình $T x = y$ có một nghiệm với chuẩn được kiểm soát bởi chuẩn của $y$. Định lý cho một hằng số $c$, nhưng không cho công thức của nó. Trong các ví dụ đơn giản, ta có thể tìm hằng số tốt nhất. Cho $X = C^1[0, 1]$ với chuẩn $\lVert f \rVert_{C^1} = \lVert f \rVert_\infty + \lVert f' \rVert_\infty$. Đây là một không gian Banach, như Mục 5.5 chỉ ra. Toán tử $D f = f'$ từ $X$ vào $C[0, 1]$ bị chặn với $\lVert D \rVert \le 1$. Nó là toàn ánh, vì $D(V g) = g$ với $(V g)(x) = \int_0^x g$.

Các nghiệm của $f' = g$ là các hàm $V g + C$ với một hằng số $C$. Gọi $m$ và $M$ là giá trị nhỏ nhất và giá trị lớn nhất của $V g$. Khi đó $M - m \le \lVert g \rVert_\infty$, vì $|V g(x) - V g(t)| \le |x - t| \, \lVert g \rVert_\infty$. Với $C = -\frac12 (m + M)$, ta được $\lVert V g + C \rVert_\infty \le \frac12 \lVert g \rVert_\infty$. Vậy phần 2 đúng với $c = \frac32$. Không hằng số nào nhỏ hơn thỏa mãn điều này. Với $g = 1$, mỗi nghiệm có dạng $f(x) = x + C$, và $\lVert x + C \rVert_\infty \ge \frac12$, nên $\lVert f \rVert_{C^1} \ge \frac32 \lVert g \rVert_\infty$.

Phần 1 nói cùng điều đó ở gần mỗi điểm. Nếu $g$ gần $f_0'$, thì $g = f'$ với một hàm $f$ gần $f_0$, chẳng hạn $f = f_0 + V(g - f_0')$, với $\lVert f - f_0 \rVert_{C^1} \le 2 \lVert g - f_0' \rVert_\infty$.

::: check chk:omap-open-mapping
1. Phép chiếu $(x, y) \mapsto x$ của $\mathbb{R}^2$ có đóng không, tức là nó có biến các tập đóng thành các tập đóng không? Hãy xét tập $x y = 1$.
2. Trong bước 2, vì sao $x$ nằm trong $2 B_X$ chứ không chỉ nằm trong bao đóng của nó?
3. Cho $T(a, b) = (a, 0.5 \, b)$ trên $\mathbb{R}^2$ với chuẩn Euclid. Tìm $\delta$ lớn nhất với $B(0, \delta) \subseteq T(B_X)$. So sánh hằng số $c = 4/\delta$ của chứng minh với $c$ nhỏ nhất có thể.
:::

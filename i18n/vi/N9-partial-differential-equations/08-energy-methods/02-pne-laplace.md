---
title: "Phương trình Laplace và nguyên lý Dirichlet"
source: content/N9-partial-differential-equations/08-energy-methods/02-pne-laplace.md
source_hash: "1c93dc8b"
translator: agent
reviewed_by: ""
---

## Ba điều kiện biên

::: definition def:pne-dirichlet-integral (Tích phân Dirichlet)
Với một hàm $v$ lớp $C^1$ trên một tập mở $U$, **tích phân Dirichlet** của nó là
$$ D(v) = \int_U |\nabla v|^2 \, dx \in [0, \infty] . $$ {#eq:pne-dirichlet-integral}
:::

::: lean def:pne-dirichlet-integral
:::

Cho $u$ là nhiệt độ trong một vật $U$ ở trạng thái cân bằng, với một nguồn nhiệt $f$. Ta có thể cố định nhiệt độ của bề mặt (Dirichlet), hoặc lượng nhiệt chảy vào qua bề mặt (Neumann). Cũng có thể bề mặt mất nhiệt vào không khí, và chỗ nào nóng hơn thì mất nhiều hơn. Với một hệ số $a \ge 0$ cho sự mất nhiệt này, ta được điều kiện Robin.

::: proposition prop:pne-elliptic (Tính duy nhất cho các bài toán Dirichlet, Neumann và Robin) {lean="none: needs the Green identity with the normal derivative on a bounded domain, which Mathlib does not have"}
Cho $U$ bị chặn với biên trơn, và cho $u_1$ và $u_2$ thuộc lớp $C^2$ trên $\bar U$ với $-\Delta u_1 = -\Delta u_2$ trong $U$.

1. (Dirichlet) Nếu $u_1 = u_2$ trên $\partial U$ thì $u_1 = u_2$.
2. (Neumann) Nếu $\partial_\nu u_1 = \partial_\nu u_2$ trên $\partial U$ thì $u_1 - u_2$ là hằng số trên mỗi thành phần liên thông của $U$.
3. (Robin) Cho $U$ liên thông, và cho $a \ge 0$ là một hàm liên tục trên $\partial U$ không đồng nhất bằng $0$. Nếu $\partial_\nu u_1 + a u_1 = \partial_\nu u_2 + a u_2$ trên $\partial U$ thì $u_1 = u_2$.
:::

::: proof
Đặt $w = u_1 - u_2$. Khi đó $\Delta w = 0$. Trong phần 1 và phần 2, tích phân biên trong @eq:pne-laplace-energy bằng $0$. Vậy $\nabla w = 0$, và $w$ là hằng số trên mỗi thành phần liên thông. Trong phần 1, mỗi thành phần liên thông có một điểm biên, tại đó $w = 0$. Vậy các hằng số đều bằng $0$. @exr:pne-robin yêu cầu chứng minh phần 3.
:::

Với bài toán Dirichlet, nguyên lý cực đại cho kết quả mạnh hơn, với mọi tập mở bị chặn và với các hàm chỉ liên tục trên $\bar U$ (@cor:plp-uniqueness). Chứng minh bằng năng lượng dùng định lý divergence và $\partial_\nu w$, nên nó cần biên trơn và các hàm lớp $C^2$ trên $\bar U$. Đổi lại, nó xử lý cả ba điều kiện bằng cùng một dòng lập luận. Nó không chứng minh được gì về sự tồn tại. Bài toán Neumann chỉ có nghiệm nếu dữ kiện của nó cân bằng (@ex:pcl-neumann, @exr:pne-neumann-condition).

Điều kiện $a \ge 0$ là cần thiết. Trên $(-1, 1)$, hàm $w = x$ có $w'' = 0$, và $\partial_\nu w - w = 0$ tại cả hai đầu. Vậy tính duy nhất không còn đúng khi $a = -1$.

## Tích phân Dirichlet nhỏ nhất

Nội dung của **nguyên lý Dirichlet cho phương trình Laplace** như sau: trong mọi hàm có giá trị biên cho trước, hàm điều hòa có tích phân Dirichlet nhỏ nhất.

::: theorem thm:pne-dirichlet (Nguyên lý Dirichlet) {lean="none: needs the Green identity on a bounded domain and the solution of the Dirichlet problem, which Mathlib does not have"}
Cho $U$ bị chặn với biên trơn, và cho $u$ thuộc lớp $C^2$ trên $\bar U$. Gọi $\mathcal{A}$ là tập mọi hàm $v$ lớp $C^1$ trên $\bar U$ với $v = u$ trên $\partial U$.

1. Nếu $\Delta u = 0$ trong $U$ thì với mọi $v \in \mathcal{A}$
$$ D(v) = D(u) + D(v - u) . $$ {#eq:pne-pythagoras}
Vậy $D(v) \ge D(u)$, và dấu bằng chỉ xảy ra khi $v = u$.
2. Ngược lại, nếu $D(u) \le D(v)$ với mọi $v \in \mathcal{A}$ thì $\Delta u = 0$ trong $U$.
:::

::: proof
Kế hoạch: khai triển $D(u + \varphi)$ và lấy tích phân từng phần số hạng hỗn hợp.

*Phần 1.* Đặt $\varphi = v - u$. Khi đó $\varphi = 0$ trên $\partial U$, và
$$ D(u + \varphi) = D(u) + 2 \int_U \nabla u \cdot \nabla\varphi \, dx + D(\varphi) . $$ {#eq:pne-expand}
Trường $\varphi \nabla u$ thuộc lớp $C^1$ trên $\bar U$, vì $u$ thuộc lớp $C^2$. Theo định lý divergence
$$ \int_U \nabla u \cdot \nabla\varphi \, dx = \int_{\partial U} \varphi \, \partial_\nu u \, dS - \int_U \varphi \, \Delta u \, dx = 0 . $$
Đây là @eq:pne-pythagoras. Nếu $D(v) = D(u)$ thì $D(\varphi) = 0$. Vậy $\varphi$ là hằng số trên mỗi thành phần liên thông của $U$, và hằng số đó bằng $0$ vì $\varphi = 0$ trên $\partial U$.

*Phần 2.* Cho $\varphi \in C_c^\infty(U)$ và $s \in \mathbb{R}$. Khi đó $u + s\varphi \in \mathcal{A}$, và theo @eq:pne-expand
$$ 0 \le D(u + s\varphi) - D(u) = 2s \int_U \nabla u \cdot \nabla\varphi \, dx + s^2 D(\varphi) . $$
Chia cho $s > 0$ và cho $s < 0$, rồi cho $s \to 0$. Vậy tích phân bằng $0$, và theo định lý divergence, $\int_U \varphi \, \Delta u \, dx = 0$ với mọi $\varphi \in C_c^\infty(U)$. Nếu $\Delta u$ khác $0$ tại một điểm thì nó có một dấu cố định trên một hình cầu quanh điểm đó. Khi đó một hàm $\varphi \ge 0$ trong hình cầu này với $\varphi \ne 0$ sẽ cho một mâu thuẫn.
:::

Công thức @eq:pne-pythagoras là định lý Pythagoras cho dạng $\int \nabla u \cdot \nabla v \, dx$. Chứng minh cần $\partial_\nu u$ trên $\partial U$. Một hàm điều hòa với giá trị biên liên tục không nhất thiết có đạo hàm này, và @sec:pne-counterexample cho thấy khi đó điều gì không còn đúng.

::: example ex:pne-disc (Các hàm thử nghiệm trên đĩa)
Cho $U$ là đĩa đơn vị trong mặt phẳng, với tọa độ cực $r, \theta$, và cho $m \ge 1$ là một số nguyên. Trong tọa độ cực, $|\nabla v|^2 = v_r^2 + r^{-2} v_\theta^2$. Với $p > 1$, hoặc $p = m = 1$, hàm $v = r^p \cos m\theta$ thuộc lớp $C^1$ trên $\bar U$, với
$$ D(v) = \pi \int_0^1 (p^2 + m^2) \, r^{2p - 1} \, dr = \frac\pi2 \Big( p + \frac{m^2}{p} \Big) . $$
Mọi hàm này đều có giá trị biên $\cos m\theta$. Giá trị nhỏ nhất theo $p$ đạt tại $p = m$, khi đó $v = r^m \cos m\theta$ là hàm điều hòa, và $D(v) = \pi m$. @fig:pne-dirichlet cho thấy trường hợp $m = 2$: các số mũ $p = 1.2$, $2$ và $5$ cho $2.267 \pi$, $2\pi$ và $2.9 \pi$.
:::

::: figure fig:pne-dirichlet {fig=n9-pne-dirichlet width=0.95}
Các hàm thử nghiệm $v = r^p \cos 2\theta$ trên đĩa đơn vị. (a) Biên dạng $r^p$ với $p = 1.2$, $2$ và $5$. (b) Số $D(v)/\pi = \frac12 \big( p + \frac4p \big)$ theo $p$, với ba hàm trên được đánh dấu bằng các chấm. Hàm điều hòa, ứng với $p = 2$, có giá trị nhỏ nhất, bằng $2$.
:::

Một nguồn không phải là trở ngại. @exr:pne-source chỉ ra rằng nghiệm của $-\Delta u = f$ làm cho $\frac12 D(v) - \int_U f v \, dx$ nhỏ nhất có thể.

::: check chk:pne-laplace
1. Bài toán Neumann trên hai đĩa rời nhau có nghiệm. Nghiệm tổng quát có bao nhiêu hằng số tự do?
2. Với $U = (0, 1)$, hàm nào với $v(0) = 0$ và $v(1) = 1$ có $\int_0^1 v'^2 \, dx$ nhỏ nhất? Hãy chứng tỏ rằng $v = x^2$ thỏa mãn @eq:pne-pythagoras.
3. Cho $u$ điều hòa và thuộc lớp $C^2$ trên $\bar U$, và cho $v \in \mathcal{A}$ với $D(v) \le D(u) + \varepsilon$. Bạn có thể nói gì về $\nabla v - \nabla u$?
:::

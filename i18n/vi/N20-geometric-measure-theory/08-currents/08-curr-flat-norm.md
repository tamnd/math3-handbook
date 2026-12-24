---
title: "Chuẩn phẳng và đối chiều 1"
source: content/N20-geometric-measure-theory/08-currents/08-curr-flat-norm.md
source_hash: "f839d69e"
translator: agent
reviewed_by: ""
---

Hai tấm song song ở khoảng cách nhỏ gần như bằng nhau đối với mọi dạng, nhưng khối lượng của hiệu của chúng là tổng hai diện tích. Ta cần một khoảng cách khác. Trong mục này, mọi dòng đều ở trên $\mathbb{R}^n$ và có giá compact.

## Chuẩn phẳng

::: definition def:curr-flat-norm (Chuẩn phẳng)
Cho $T \in \mathcal{D}_m(\mathbb{R}^n)$ có giá compact và khối lượng hữu hạn. **Chuẩn phẳng** của $T$ là
$$ \mathbf{F}(T) = \inf \big\{ \mathbf{M}(A) + \mathbf{M}(B) : T = A + \partial B \big\} , $$ {#eq:curr-flat-norm}
lấy trên mọi dòng $A$ có số chiều $m$ và $B$ có số chiều $m + 1$ với khối lượng hữu hạn và giá compact. Với một dòng nguyên $T$, số $\mathbf{F}_{\mathbb{Z}}(T)$ là cận dưới đúng lấy trên mọi dòng nguyên $A$ và $B$ thỏa mãn $T = A + \partial B$.
:::

Ta có thể lấp $T$ bằng $B$ và trả chi phí cho thể tích, hoặc để lại một phần $A$ và trả chi phí cho diện tích của nó. Cách chọn $B = 0$ cho $\mathbf{F}(T) \le \mathbf{M}(T)$. Với $T$ nguyên, ta có $\mathbf{F}(T) \le \mathbf{F}_{\mathbb{Z}}(T) \le \mathbf{M}(T)$. Cả hai số đều thỏa mãn bất đẳng thức tam giác. Nếu $T$ là chuẩn tắc thì $\partial B = T - A$ và $\partial A = \partial T$ có khối lượng hữu hạn, nên $A$ và $B$ là chuẩn tắc.

Với $T = A + \partial B$ và $\omega \in \mathcal{D}^m(\mathbb{R}^n)$, ta có $T(\omega) = A(\omega) + B(d\omega)$. Vậy
$$ |T(\omega)| \le \mathbf{F}(T) \, \max \big( \sup \lVert \omega \rVert, \ \sup \lVert d\omega \rVert \big) . $$ {#eq:curr-flat-bound}
Hai điều suy ra từ đây. Nếu $\mathbf{F}(T) = 0$ thì $T = 0$, nên $\mathbf{F}$ là một chuẩn trên các dòng có khối lượng hữu hạn và giá compact. Nếu $\mathbf{F}(T_j - T) \to 0$ thì $T_j \to T$ theo nghĩa yếu. Một dạng có $\sup \lVert \omega \rVert \le 1$ và $\sup \lVert d\omega \rVert \le 1$ cũng chứng minh một cận dưới cho $\mathbf{F}(T)$, và @exr:curr-flat-duality nói rằng các cận này là tối ưu. Chương 9 chứng minh điều ngược lại cho các dòng nguyên trong một hình cầu cố định với $\mathbf{M}(T_j) + \mathbf{M}(\partial T_j)$ bị chặn: khi đó hội tụ yếu kéo theo $\mathbf{F}_{\mathbb{Z}}(T_j - T) \to 0$. Phép lấy biên là liên tục. Thật vậy, đẳng thức $\partial T = \partial A$ với $T = A + \partial B$ cho $\mathbf{F}(\partial T) \le \mathbf{M}(A)$ với $T$ chuẩn tắc, nên $\mathbf{F}(\partial T) \le \mathbf{F}(T)$.

Với $k$ đường tròn của @fig:curr-opening, các hình tròn là một phần lấp, nên chuẩn phẳng của tổng của chúng không quá $\frac{\pi}{k}$. Với các xúc tu, phần lấp có thể tích $\frac{\pi}{k^3}$.

::: example ex:curr-parallel (Hai đoạn thẳng song song)
Cho $T = [\![(0, 0), (1, 0)]\!] - [\![(0, h), (1, h)]\!]$ với $h > 0$. Để lại tất cả: chi phí là $2$. Hoặc lấy $B$ là hình chữ nhật giữa hai đoạn thẳng. Khi đó $A$ gồm hai cạnh ngắn (@fig:curr-flat), và chi phí là $h + 2h$. Vậy $\mathbf{F}_{\mathbb{Z}}(T) \le \min(2, 3h)$, trong khi $\mathbf{M}(T) = 2$ với mỗi $h$.

Số $3h$ không phải là giá trị chính xác. Với $h < 1$, thay mỗi cạnh ngắn bằng một cung của một đường tròn bán kính $1$ uốn vào trong hình chữ nhật. Góc của một cung là $\varphi = 2 \arcsin \frac h2$. Hai cung có độ dài $2\varphi$, và diện tích của $B$ giảm $\varphi - \sin \varphi$. Chi phí là $h + \varphi + \sin \varphi$. Với $h = \frac12$, chi phí này là $1.489$, nhỏ hơn $3h = 1.5$.
:::

::: figure fig:curr-flat {fig=n20-curr-flat width=0.95}
(a) Hai đoạn thẳng song song có hướng ngược nhau. Phần $B$ là hình chữ nhật, và $A$ là cặp cạnh ngắn. (b) Cũng như vậy với các cung bán kính $1$.
:::

## Đối chiều 1

::: theorem thm:curr-codim-one (Dòng nguyên có đối chiều 1) {lean="none: Mathlib has no currents and no sets of finite perimeter"}
Cho $n \ge 2$ và cho $T \in \mathcal{D}_{n-1}(\mathbb{R}^n)$ là một dòng nguyên có $\partial T = 0$. Khi đó có đúng một $u \in BV(\mathbb{R}^n)$ có giá compact và nhận giá trị trong $\mathbb{Z}$ sao cho $T = \partial \big( [\![\mathbb{R}^n]\!] \llcorner u \big)$. Đặt $E_j = \{u \ge j\}$ với $j \in \mathbb{Z}$. Các tập này lồng nhau và có chu vi hữu hạn địa phương, và
$$ T = \sum_{j \in \mathbb{Z}} \partial [\![E_j]\!] , \qquad \lVert T \rVert = \sum_{j \in \mathbb{Z}} |D\mathbf{1}_{E_j}| , \qquad \mathbf{M}(T) = \sum_{j \in \mathbb{Z}} P(E_j) . $$ {#eq:curr-layers}
:::

::: proof
*Hàm.* Nón $S = C_0(T)$ là một dòng nguyên có $\partial S = T$ (@cor:curr-integral-cone). Nó có số chiều $n$, nên $S = [\![\mathbb{R}^n]\!] \llcorner u$ với $u \in BV(\mathbb{R}^n)$ theo @thm:curr-top-dimension. Vì $S$ khả trường nên $u = \pm \theta$ trên tập ứng với nó và $u = 0$ ở ngoài, nên $u$ nhận giá trị nguyên và có giá compact. Nếu $u'$ là một hàm khác như vậy thì $\partial([\![\mathbb{R}^n]\!] \llcorner (u - u')) = 0$. Theo @cor:curr-constancy, $u - u'$ là hằng số, và hằng số đó bằng $0$ vì các giá là compact.

*Các lớp.* Tại mỗi điểm, $u = \sum_{j \ge 1} \mathbf{1}_{E_j} - \sum_{j \le 0} (1 - \mathbf{1}_{E_j})$, và các tổng hội tụ trong $L^1$ vì $u \in L^1(\mathbb{R}^n)$. Biên của $[\![\mathbb{R}^n]\!]$ bằng $0$, nên $-\partial([\![\mathbb{R}^n]\!] \llcorner (1 - \mathbf{1}_{E_j})) = \partial [\![E_j]\!]$. Điều này cho công thức thứ nhất trong @eq:curr-layers.

*Khối lượng.* Theo @thm:curr-top-dimension, $\lVert T \rVert = |Du|$. Với $j - 1 \le t < j$, ta có $\{u > t\} = E_j$. Vậy công thức đối diện tích @thm:fper-coarea nói rằng với mỗi tập Borel $B$ ta có
$$ |Du|(B) = \int_{-\infty}^\infty |D\mathbf{1}_{\{u > t\}}|(B) \, dt = \sum_{j \in \mathbb{Z}} |D\mathbf{1}_{E_j}|(B) . $$
Với $B = \mathbb{R}^n$, đây là công thức cho khối lượng. Tổng này hữu hạn, nên mỗi $E_j$ có chu vi hữu hạn.
:::

Vậy các lớp không triệt tiêu nhau, mặc dù biên của chúng có thể chồng lên nhau. Với một đường cong kín trong mặt phẳng, $u$ là số vòng quấn (@fig:curr-codim-one).

::: figure fig:curr-codim-one {fig=n20-curr-codim-one width=0.95}
(a) Một đường cong kín có một vòng nhỏ ở bên trong. Số vòng quấn là $1$ ở giữa hai vòng và là $2$ trong vòng nhỏ. (b) Các tập $E_1$ và $E_2$.
:::

Chuẩn phẳng cũng trở thành một bài toán cho các hàm. Cho $T$ như trong định lý. Nếu $T = A + \partial B$ với $B = [\![\mathbb{R}^n]\!] \llcorner v$ thì chi phí là $|D(u - v)|(\mathbb{R}^n) + \int |v| \, dx$. Vậy $\mathbf{F}(T)$ là cận dưới đúng của tổng này trên các hàm $v \in BV(\mathbb{R}^n)$ có giá compact.

::: check chk:curr-flat-norm
1. Chứng minh rằng $\mathbf{F}_{\mathbb{Z}}(\partial [\![D]\!]) \le \min(\pi r^2, 2 \pi r)$ với một hình tròn $D$ có bán kính $r$. Với $r$ nào thì hình tròn là lựa chọn tốt hơn?
2. Đặt $T_j = [\![S]\!] - [\![S + \frac1j e_1]\!]$ với một đường tròn $S$. Chứng minh rằng $\mathbf{F}(T_j) \to 0$. Giới hạn $\lim \mathbf{M}(T_j)$ là gì?
3. Một đường cong kín trong mặt phẳng quấn một lần quanh một điểm $p$ và $-1$ lần quanh một điểm $q$. Các điểm $p$ và $q$ nằm trong những tập nào trong các tập $E_0$, $E_1$?
:::

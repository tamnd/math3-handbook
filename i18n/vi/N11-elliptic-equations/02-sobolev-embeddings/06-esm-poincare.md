---
title: "Các bất đẳng thức Poincaré"
source: content/N11-elliptic-equations/02-sobolev-embeddings/06-esm-poincare.md
source_hash: "88de4cdc"
translator: agent
reviewed_by: ""
---

Một hàm có gradient nhỏ hẳn phải gần như là hằng số. Nó cách một hằng số bao xa, và đó là hằng số nào? Với các hàm có giá trị biên bằng không, hằng số đó là $0$, và @prop:psv-poincare của N9 cho $\lVert u \rVert_{L^2} \le \frac d\pi \lVert \nabla u \rVert_{L^2}$. Khi không có điều kiện về giá trị biên, trung bình là ứng viên tự nhiên.

## Trung bình bằng không

::: theorem thm:esm-poincare-wirtinger (Bất đẳng thức Poincaré-Wirtinger)
Cho $U$ là một miền Lipschitz liên thông và $1 \le p < \infty$. Có một hằng số $C$ chỉ phụ thuộc vào $U$ và $p$, sao cho với mọi $u \in W^{1,p}(U)$, **bất đẳng thức Poincaré-Wirtinger** sau đúng:
$$ \lVert u - u_U \rVert_{L^p(U)} \le C \, \lVert \nabla u \rVert_{L^p(U)} . $$ {#eq:esm-poincare-wirtinger}
:::

::: proof
Kế hoạch: một dãy vi phạm bất đẳng thức sẽ hội tụ tới một hàm hằng có trung bình $0$ và chuẩn $1$.

Giả sử không có $C$ nào như vậy. Khi đó với mỗi $j$ có một $u_j$ với $\lVert u_j - (u_j)_U \rVert_{L^p} > j \lVert \nabla u_j \rVert_{L^p}$. Trừ đi trung bình rồi chia cho chuẩn ở vế trái. Các hàm mới $v_j$ thỏa mãn
$$ (v_j)_U = 0 , \qquad \lVert v_j \rVert_{L^p(U)} = 1 , \qquad \lVert \nabla v_j \rVert_{L^p(U)} < \frac1j . $$
Chúng bị chặn trong $W^{1,p}(U)$. Theo @thm:esm-rellich-kondrachov, một dãy con hội tụ trong $L^p(U)$ tới một hàm $v$, với $v_U = 0$ và $\lVert v \rVert_{L^p} = 1$. Với một hàm thử $\varphi$, ta có $\int_U v \, \partial_i \varphi \, dx = \lim_j \int_U v_j \, \partial_i \varphi \, dx = - \lim_j \int_U \partial_i v_j \, \varphi \, dx = 0$. Vậy $\nabla v = 0$ theo nghĩa yếu. Vì $U$ liên thông nên $v$ là hằng số (@prop:esb-constant). Trung bình của nó bằng $0$, nên $v = 0$, nhưng $\lVert v \rVert_{L^p} = 1$.
:::

Chứng minh này cần cả hai giả thiết. Nếu $U$ là hợp của hai hình cầu tách rời thì hàm bằng $1$ trên một hình cầu và bằng $-1$ trên hình cầu kia có gradient $0$ mà không phải là hằng số. Và khi không có toán tử thác triển, tính compact có thể mất.

::: example ex:esm-wirtinger (Hằng số tốt nhất trên một khoảng)
Cho $U = (0, \pi)$ và $p = 2$. Với $u \in C^1([0, \pi])$, đặt $f(\theta) = u(|\theta|) - u_U$ khi $|\theta| \le \pi$. Hàm này liên tục trên đường tròn, thuộc lớp $C^1$ từng khúc, và có trung bình $0$. Bất đẳng thức Wirtinger (@thm:fwrk-wirtinger) nói rằng $\int_{-\pi}^\pi f^2 \le \int_{-\pi}^\pi f'^2$. Mỗi tích phân gấp đôi tích phân tương ứng trên $(0, \pi)$, nên
$$ \int_0^\pi (u - u_U)^2 \, dx \le \int_0^\pi u'^2 \, dx , $$ {#eq:esm-wirtinger}
và nhờ tính trù mật, điều này đúng với mọi $u \in H^1(0, \pi)$. Với $u = \cos x$, cả hai vế đều bằng $\frac\pi2$. Vậy hằng số tốt nhất là $C = 1$.
:::

Với $p = 2$, hằng số tốt nhất có một ý nghĩa. Số $C^{-2}$ là cận dưới đúng của $\int_U |\nabla u|^2 / \int_U u^2$ trên các hàm có trung bình $0$. Chương 8 chứng tỏ rằng cận dưới đúng này là trị riêng thứ hai của $-\Delta$ với điều kiện biên $\frac{\partial u}{\partial \nu} = 0$, trong đó trị riêng thứ nhất là $0$. Trên $(0, \pi)$, nó bằng $1$, với hàm riêng $\cos x$.

## Hằng số phụ thuộc vào hình dạng

Chứng minh bằng phản chứng cho biết $C$ hữu hạn. Nó không nói $C$ lớn bao nhiêu, và @fig:esm-dumbbell cho thấy $C$ có thể lớn trên một miền trông vô hại.

::: figure fig:esm-dumbbell {fig=n11-esm-dumbbell width=0.95}
Hai hình vuông đơn vị nối với nhau bằng một hành lang có chiều dài $1$ và chiều rộng $w = \frac18$. (a) Hàm $u$ bằng $-1$ trong phòng bên trái, bằng $1$ trong phòng bên phải, và tuyến tính trong hành lang. (b) Đồ thị của $u$ dọc theo đường giữa. Ở đây $\int |\nabla u|^2 = 4w = 0.5$ và $\int u^2 = 2 + \frac w3 = 2.0417$, nên thương là $0.245$ và $C \ge 2.02$.
:::

::: example ex:esm-dumbbell (Hai căn phòng và một hành lang)
Cho $U_w$ là miền trong hình với hành lang có chiều rộng $w$. Hàm $u$ có trung bình $0$ vì đối xứng. Trong hành lang, độ dốc của nó là $2$, nên $\int |\nabla u|^2 = 4w$. Ở đó $\int u^2 = w \int_0^1 (2t - 1)^2 \, dt = \frac w3$. Vậy
$$ C^2 \ge \frac{2 + w/3}{4 w} > \frac{1}{2w} . $$ {#eq:esm-dumbbell}
Hằng số tiến tới $\infty$ khi $w \to 0$, mặc dù đường kính và diện tích của $U_w$ vẫn bị chặn. Nhiệt cần một thời gian dài để truyền từ phòng này sang phòng kia.
:::

Vậy không thể có một hằng số chỉ phụ thuộc vào đường kính cho mọi miền. Trên các tập lồi thì có thể: @exr:esm-convex tìm được $C = 2^{n/p} d$. Với $p = 2$, hằng số tốt nhất chỉ phụ thuộc vào $d$ là $\frac d\pi$ [@payneweinberger1960; @bebendorf2003]. Trên các hình cầu, ta biết $C$ phụ thuộc vào bán kính như thế nào, và ta thậm chí có thể nâng số mũ ở vế trái.

::: corollary cor:esm-sobolev-poincare (Bất đẳng thức Sobolev-Poincaré trên các hình cầu)
Cho $1 \le p < n$. Có một hằng số $C$ chỉ phụ thuộc vào $n$ và $p$, sao cho với mỗi hình cầu $B = B_r(x_0)$ và mọi $u \in W^{1,p}(B)$
$$ \lVert u - u_B \rVert_{L^{p^*}(B)} \le C \, \lVert \nabla u \rVert_{L^p(B)} . $$ {#eq:esm-sobolev-poincare}
Với $1 \le p < \infty$ cũng có một $C$ chỉ phụ thuộc vào $n$ và $p$ sao cho $\lVert u - u_B \rVert_{L^p(B)} \le C r \, \lVert \nabla u \rVert_{L^p(B)}$.
:::

::: proof
Trước hết cho $B = B_1$. Theo @thm:esm-embedding và @thm:esm-poincare-wirtinger
$$ \lVert u - u_B \rVert_{L^{p^*}(B)} \le C \big( \lVert u - u_B \rVert_{L^p(B)} + \lVert \nabla u \rVert_{L^p(B)} \big) \le C \lVert \nabla u \rVert_{L^p(B)} . $$
Với $B = B_r(x_0)$, dùng điều này cho $v(y) = u(x_0 + ry)$ trên $B_1$. Như trong @eq:esm-scaling, vế trái có nhân tử $r^{-n/p^*}$ và vế phải có nhân tử $r^{1 - n/p}$. Hai nhân tử này bằng nhau. Trong bất đẳng thức thứ hai, các nhân tử là $r^{-n/p}$ và $r^{1 - n/p}$, và như vậy còn lại $r$.
:::

Hằng số thứ nhất không phụ thuộc vào $r$. Vì thế Chương 9 có thể dùng bất đẳng thức này trên các hình cầu nhỏ và so sánh các kết quả ở mọi tỉ lệ.

## Bằng không trên một tập lớn

::: proposition prop:esm-zero-set (Các hàm bằng không trên một tập lớn)
Cho $U$ là một miền Lipschitz liên thông, cho $1 \le p < \infty$, và cho $C$ là hằng số trong @eq:esm-poincare-wirtinger. Nếu $u \in W^{1,p}(U)$ bằng $0$ hầu khắp nơi trên một tập đo được $Z \subset U$ với $|Z| > 0$ thì
$$ \lVert u \rVert_{L^p(U)} \le C \Big( 1 + \Big( \frac{|U|}{|Z|} \Big)^{1/p} \Big) \, \lVert \nabla u \rVert_{L^p(U)} . $$ {#eq:esm-zero-set}
:::

Chứng minh nằm ở @exr:esm-zero-set. Ý tưởng: trên $Z$, ta biết rằng $|u - u_U| = |u_U|$. Vậy trung bình không thể lớn nếu $u - u_U$ nhỏ trong $L^p$. Các hàm cắt cụt như $(u - k)_+$ bằng $0$ trên những tập lớn, và Chương 9 dùng điều này cho nghiệm của các phương trình có hệ số thô.

::: check chk:esm-poincare
Hằng số tốt nhất khi $p = 2$ trên $(0, L)$ là gì? Giả thiết nào của @thm:esm-poincare-wirtinger bị vi phạm trên $(0, 1) \cup (2, 3)$?
:::

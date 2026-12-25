---
title: "Các ví dụ trong không gian pha"
source: content/C8-classical-mechanics/07-hamiltonian-mechanics/07-hmec-examples.md
source_hash: "cc8c9aa9"
translator: agent
reviewed_by: ""
---

Bây giờ ta đọc các hệ của những chương trước theo các biến $(q, p)$. Mỗi ví dụ dùng cùng các bước: tìm $p$, giải ra các vận tốc, viết $H$, và tìm những tọa độ mà $H$ không chứa.

## Con lắc

Theo @ex:hmec-pendulum các mức của $H$ trên hình trụ $T^*S^1$ là các quỹ đạo, vì các mức có số chiều $1$. Chỉ mức chứa điểm yên ngựa mới có nhiều hơn một quỹ đạo trong một mảnh. Theo các đơn vị của ví dụ, $H = 1$ tại điểm yên ngựa $q = \pi$, $p = 0$. Đường phân lưu là $\frac12p^2 = 1 + \cos q = 2\cos^2(q/2)$, tức là $p = \pm2\cos(q/2)$. Diện tích bên trong là
$$ \int_{-\pi}^{\pi}4\cos\frac q2\,dq = 8\Bigl[ \sin\frac q2 \Bigr]_{-\pi}^{\pi} = 16 , $$ {#eq:hmec-sixteen}
theo đơn vị $m\ell^2\nu$. Vậy một con lắc có khối lượng $m$ và độ dài $\ell$ có diện tích phân lưu $16m\ell^2\nu$, một tác dụng. Một miền trạng thái bên trong nó không bao giờ có thể lấp đầy một phần lớn hơn của nó, dù hình dạng của miền trở thành thế nào.

## Trường xuyên tâm và bài toán Kepler

Với một điểm có khối lượng $m$ trong mặt phẳng với thế năng $U(r)$, @ex:hmec-polar-momentum và @eq:hmec-natural cho
$$ H = \frac{p_r^2}{2m} + \frac{p_\theta^2}{2mr^2} + U(r) . $$ {#eq:hmec-central}
Góc $\theta$ không xuất hiện, nên $p_\theta$ không đổi. Với mỗi giá trị $M$ của $p_\theta$, cặp $(r, p_r)$ là một hệ có một bậc tự do với hàm Hamilton $p_r^2/(2m) + U_M(r)$, trong đó
$$ U_M(r) = \frac{M^2}{2mr^2} + U(r) $$
là thế năng hiệu dụng của @prop:nwtn-effective-potential. Trong $H$ ta có thể đặt hằng số $M$ vào chỗ của $p_\theta$. Nếu ta thay $\theta' = M/(mr^2)$ vào $L$, thì số hạng này có dấu sai, như @pit:hmec-express giải thích.

::: example ex:hmec-kepler (Bài toán Kepler)
Trong không gian, $Q = \mathbb{R}^3$ bỏ đi $0$, và với một hằng số $k > 0$
$$ H(x, p) = \frac{\lvert p\rvert^2}{2m} - \frac{k}{\lvert x\rvert} . $$ {#eq:hmec-kepler}
Các phương trình Hamilton là $x' = p/m$ và $p' = -kx/\lvert x\rvert^3$. Trong mặt phẳng của chuyển động, dạng cực là
$$ H = \frac{p_r^2}{2m} + \frac{p_\theta^2}{2mr^2} - \frac kr , \qquad r' = \frac{p_r}{m} , \quad \theta' = \frac{p_\theta}{mr^2} , \quad p_r' = \frac{p_\theta^2}{mr^3} - \frac{k}{r^2} , \quad p_\theta' = 0 . $$
Quỹ đạo xuyên suốt của Chương 1 có $m = k = 1$. Nó xuất phát ở khoảng cách $1$ với tốc độ $1.2$ theo góc vuông. Vậy $p_r = 0$ và $p_\theta = 1.2$, và
$$ H = \frac{1.44}{2} - 1 = -0.28 . $$
Ở khoảng cách lớn nhất lại có $p_r = 0$, nên $0.72/r^2 - 1/r = -0.28$. Các nghiệm là $r = 1$ và $r = 18/7 = 2.571429$, như trong Chương 1.

Tập $\{H < E\}$ không bị chặn, ngay cả khi $E < 0$: gần $x = 0$ nó chứa các động lượng lớn tùy ý. Vậy @cor:hmec-recurrence-energy không nói gì ở đây. Các chuyển động có $E < 0$ và $p_\theta \ne 0$ vẫn quay lại, vì mỗi chuyển động như vậy là tuần hoàn.
:::

## Một điện tích trong từ trường

::: proposition prop:hmec-magnetic (Hàm Hamilton của một điện tích)
Cho một điểm có khối lượng $m$ và điện tích $e$ chuyển động trong các trường với các thế $\phi$ và $\mathbf{A}$ của @eq:lagm-potentials, có thể phụ thuộc $t$.

1. Lagrangian của @prop:lagm-lorentz là siêu chính quy, với $p = m\mathbf{v} + e\mathbf{A}$ và
    $$ H(t, x, p) = \frac{\lvert p - e\mathbf{A}(t, x)\rvert^2}{2m} + e\phi(t, x) . $$ {#eq:hmec-magnetic}
2. Cho $\chi(t, x)$ trơn. Các thế $\mathbf{A} + \nabla\chi$ và $\phi - \partial\chi/\partial t$ cho cùng các trường. Với mỗi $t$ ánh xạ $(x, p) \mapsto (x, p + e\nabla\chi)$ giữ nguyên $\omega$, và nó đưa các chuyển động ứng với các thế thứ nhất sang các chuyển động ứng với các thế thứ hai.
:::

::: proof
1. Lagrangian là $L = \frac12m\lvert\mathbf{v}\rvert^2 + e\mathbf{A} \cdot \mathbf{v} - e\phi$. Vậy $p = m\mathbf{v} + e\mathbf{A}$, và ánh xạ này có nghịch đảo trơn $\mathbf{v} = (p - e\mathbf{A})/m$ tại mỗi $t$. Khi đó $H = p \cdot \mathbf{v} - L = m\lvert\mathbf{v}\rvert^2 + e\mathbf{A} \cdot \mathbf{v} - L = \frac12m\lvert\mathbf{v}\rvert^2 + e\phi$, và đó là @eq:hmec-magnetic.
2. Các trường là như nhau vì $\nabla \times \nabla\chi = 0$ và $-\nabla(-\partial\chi/\partial t) - \partial(\nabla\chi)/\partial t = 0$. Kéo lùi của $\omega$ là
    $$ \sum_i dx^i \wedge \Bigl( dp_i + e\sum_j\frac{\partial^2\chi}{\partial x^i\partial x^j}\,dx^j \Bigr) = \omega , $$
    vì các đạo hàm cấp hai đối xứng theo $i$ và $j$ còn các tích $dx^i \wedge dx^j$ đổi dấu. Theo @prop:lagm-lorentz các chuyển động $x(t)$ là các nghiệm của một phương trình chỉ chứa các trường. Vậy hai Lagrangian có cùng các chuyển động $x(t)$. Dọc theo một chuyển động như vậy các động lượng là $m\mathbf{v} + e\mathbf{A}$ và $m\mathbf{v} + e\mathbf{A} + e\nabla\chi$.
:::

::: lean prop:hmec-magnetic
:::

Vậy $m\mathbf{v}$ có thể đo được, còn động lượng chính tắc $p$ phụ thuộc vào cách chọn $\mathbf{A}$. Một từ trường không sinh công, và @eq:hmec-magnetic cho thấy điều đó: $H$ là động năng cộng $e\phi$.

::: example ex:hmec-magnetic (Ba đường cong cho một chuyển động)
Cho $e = m = 1$, cho từ trường là hằng số $1$ theo hướng của trục thứ ba, và $\mathbf{A} = \frac12(-y, x, 0)$ như trong @ex:lagm-magnetic. Điện tích với $x = 1 + \cos t$ và $y = -\sin t$ chạy theo chiều kim đồng hồ trên một đường tròn có bán kính $1$ quanh $(1, 0)$. Vận tốc của nó là $m\mathbf{v} = (y, 1 - x)$, chạy trên đường tròn đơn vị quanh $0$. Động lượng chính tắc của nó là $p = \frac12(y, 2 - x)$. Nó chạy trên đường tròn quanh $(0, \frac12)$ với bán kính $\frac12$. Với $\chi = \frac12xy$ thế mới là $(0, x, 0)$, và động lượng chính tắc mới là $(y, 1)$. Nó chạy qua lại trên một đoạn thẳng. @fig:hmec-magnetic cho thấy tất cả các đường này. Ở đây $\lvert p\rvert$ không phải là hằng số, nhưng $\lvert p - e\mathbf{A}\rvert = 1$ thì là hằng số.
:::

::: figure fig:hmec-magnetic {fig=c8-hmec-magnetic panels=2 width=1.0}
Một điện tích trong một từ trường không đổi hướng về phía người đọc. (a) Quỹ đạo trong mặt phẳng của $x$ và $y$. (b) Các đường cong của $m\mathbf{v}$ và của động lượng chính tắc $p$ trong cùng một mặt phẳng động lượng. Đường cong của $p$ phụ thuộc vào thế: nó là đường tròn nhỏ khi $\mathbf{A} = \frac12(-y, x)$ và là đoạn thẳng đứt nét khi $\mathbf{A} = (0, x)$. Các chấm thuộc về cùng một thời điểm.
:::

## Con lắc cầu

Một điểm có khối lượng $m$ trên một mặt cầu có bán kính $\ell$, với góc $\theta$ tính từ điểm thấp nhất và góc $\varphi$ quanh trục thẳng đứng, có $T = \frac12m\ell^2(\theta'^2 + \sin^2\theta\,\varphi'^2)$ (@ex:lagm-spherical-pendulum). Vậy $p_\theta = m\ell^2\theta'$, $p_\varphi = m\ell^2\sin^2\theta\,\varphi'$ và
$$ H = \frac{p_\theta^2}{2m\ell^2} + \frac{p_\varphi^2}{2m\ell^2\sin^2\theta} - m\ell^2\nu^2\cos\theta , $$ {#eq:hmec-spherical}
trong đó $\ell\nu^2$ là gia tốc trọng trường. Góc $\varphi$ không xuất hiện, nên $p_\varphi$ không đổi. Nó là mômen động lượng quanh trục thẳng đứng. Với $p_\varphi \ne 0$ chuyển động tránh xa hai cực, vì số hạng thứ hai của $H$ bị chặn dọc theo nó. Hai cực là các điểm của $S^2$ như mọi điểm khác. Chỉ bản đồ $(\theta, \varphi)$ là hỏng ở đó. Không gian pha $T^*S^2$ có số chiều $4$, và các miền $\{H < E\}$ của nó bị chặn. Vậy trong mỗi tập mở của một miền như vậy có những trạng thái quay lại, theo lập luận của @thm:hmec-poincare-recurrence với thể tích của $T^*S^2$.

Chương 8 của tập này nghiên cứu các hàm không đổi như $p_\theta$ và $p_\varphi$, và Chương 10 dùng diện tích của các miền bên trong các quỹ đạo kín làm tọa độ.

::: check chk:hmec-examples
1. Một con lắc có khối lượng $1$ kg và độ dài $1$ m, và $\nu = 3.13$ trên giây. Tìm diện tích bên trong đường phân lưu cùng với đơn vị của nó.
2. Viết $H$ cho một điểm tự do có khối lượng $m$ trong không gian theo tọa độ cầu $r$, $\theta$, $\varphi$ với $\theta$ tính từ trục thứ ba.
3. Chứng tỏ rằng trong @ex:hmec-magnetic với $\mathbf{A} = (0, x, 0)$ động lượng $p_y$ không đổi. Nó nói gì về quỹ đạo?
:::

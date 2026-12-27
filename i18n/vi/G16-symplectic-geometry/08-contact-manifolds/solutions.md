---
title: "Lời giải"
source: content/G16-symplectic-geometry/08-contact-manifolds/solutions.md
source_hash: "877abb84"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cntc-opening
1. Ta có $\cos\theta \, dx + \sin\theta \, dy = 1$ trên $V$ và $0$ trên $S$, và $d\theta(S) = 1$, $d\theta(V) = 0$. Vậy $d\alpha(S, V) = 1$. Với công thức thứ hai, $\sin\theta \, dx \wedge \sin\theta \, d\theta \wedge dy = -\sin^2\theta \, dx \wedge dy \wedge d\theta$, và $-\cos\theta \, dy \wedge \cos\theta \, d\theta \wedge dx = -\cos^2\theta \, dy \wedge d\theta \wedge dx = -\cos^2\theta \, dx \wedge dy \wedge d\theta$. Hai số hạng còn lại bằng $0$.
2. Theo @eq:cntc-sideways, nó kết thúc tại $4i$. Mỗi cung có độ dài $\frac\pi2$, nên đường đi có độ dài $2\pi$.
3. Chiếc giày luôn chuyển động theo hướng $\pm(\cos\theta, \sin\theta)$ của lưỡi giày, và $\theta$ liên tục. Vậy đường tiếp tuyến không nhảy. Chỉ dấu của vận tốc thay đổi, và điều này tạo ra một điểm lùi.
:::

::: answer chk:cntc-forms
1. Với $\alpha = dz \mp p \, dq$ ta có $d\alpha = \pm dq \wedge dp$ và $\alpha \wedge d\alpha = \pm dq \wedge dp \wedge dz$.
2. Theo @eq:cntc-reeb với $\alpha = e^z\alpha_0$: vectơ $e^{-z}(\partial_z - p\,\partial_p)$ có $\alpha = 1$. Hơn nữa $d\alpha = e^z(dz \wedge \alpha_0 + dq \wedge dp) = e^z(-p \, dz \wedge dq + dq \wedge dp)$. Trên $\partial_z - p\,\partial_p$, dạng này cho $e^z(-p \, dq + p \, dq) = 0$. Vậy đây là trường Reeb. Nó là một bội của $\partial_z$ đúng tại những nơi mà $p = 0$.
3. Các độ dài là $\sqrt{a^2 + b^2} < 2$ với các số nguyên $a$, $b$ không có ước chung. Vậy các hướng là $(\pm1, 0)$ và $(0, \pm1)$ với độ dài $1$, và $(\pm1, \pm1)$ với độ dài $\sqrt2$.
4. Khi đó $d\alpha = 0$, và $\alpha \wedge (d\alpha)^n = 0$ với $n \ge 1$.
:::

::: answer chk:cntc-symplectization
1. Với $n = 1$, $\omega^2 = e^{2s}(ds \wedge \alpha + d\alpha)^2 = e^{2s}\big(2 \, ds \wedge \alpha \wedge d\alpha + (d\alpha)^2\big)$, vì $(ds \wedge \alpha)^2 = 0$. Dạng $(d\alpha)^2$ có bậc $4$ trên đa tạp $N$ có số chiều $3$, nên nó bằng $0$.
2. Hai đường tròn có các chu kỳ nhỏ nhất $2$ và $3$. Nếu cả hai tọa độ khác $0$ thì thời gian phải là một bội của $2$ và của $3$, nên chu kỳ nhỏ nhất là $6$. Mọi quỹ đạo là đóng.
3. Trường $Z + X_K$ là một trường Liouville, vì $L_{X_K}\omega = 0$. Nó chứng minh kiểu tiếp xúc nếu nó hoành với $S$, chẳng hạn nếu $K$ và đạo hàm của nó nhỏ ở gần $S$. Nói chung nó có thể tiếp xúc với $S$ tại một số điểm. Nhưng có kiểu tiếp xúc là một tính chất của $S$: một trường tốt là đủ, và $Z$ là một trường như vậy.
4. Một trường như vậy sẽ làm cho $\omega = d(i_Z\omega)$ khớp. Một đa tạp symplectic đóng có số chiều dương không có dạng symplectic khớp nào, như thể tích $\int\omega^n$ cho thấy theo định lý Stokes.
:::

::: answer chk:cntc-darboux
1. Với $h = q$, các phương trình @eq:cntc-hamilton-coordinates là $q' = 0$, $p' = 1$, $z' = q$. Dòng là $(q, p + t, z + tq)$. Với $h = p$, chúng là $q' = -1$, $p' = 0$, $z' = p - p = 0$, và dòng là $(q - t, p, z)$.
2. Nếu $dh(R) = 0$ thì theo @eq:cntc-factor dòng $\varphi_t$ của $X_h$ giữ nguyên $\alpha$. Vậy nó cũng giữ nguyên trường mà $\alpha$ xác định, tức là $R$. Một vi phôi giữ nguyên một trường thì giao hoán với dòng của trường đó.
3. Không, vì $\alpha(R) = 1$ tại mỗi điểm.
:::

::: answer chk:cntc-gray
1. Viết $C = \cos(2\pi z)$ và $S = \sin(2\pi z)$. Khi đó $d\alpha_t = 2\pi \, dz \wedge (-S \, dx + C \, dy)$. Với trường $X_t = \frac{1}{2\pi}(-S \, \partial_x + C \, \partial_y)$ ta được $i_{X_t}d\alpha_t = -(S^2 + C^2) \, dz = -dz = -\alpha_t'$, và $g_t = 0$. Ngoài ra $\alpha_t(X_t) = \frac{1}{2\pi}(-CS + SC) = 0$.
2. Ở đây $\alpha_t' = \alpha_0$ bằng $0$ trên $\xi_t$, nên $X_t = 0$. Trường Reeb là $R_t = R_0/(1 + t)$, nên $g_t = \frac{1}{1 + t}$ và $f_t = \exp\int_0^t\frac{ds}{1 + s} = 1 + t$.
3. Trong bước 2: phương trình cho $X_t$ có một nghiệm với mỗi $\alpha_t'$ chỉ vì $d\alpha_t$ không suy biến trên $\xi_t$. Trường Reeb $R_t$ cũng cần điều này.
:::

::: answer chk:cntc-legendrian
1. Ta có $z' = -2\sin^2t\cos t$ và $pq' = 2\sin t\cos t \cdot (-\sin t)$, và chúng bằng nhau. Đạo hàm $q' = -\sin t$ bằng $0$ tại $t = 0$ và $t = \pi$, tại đó $q'' = \mp1$. Vậy các điểm lùi ở $(q, z) = (1, 0)$ và $(-1, 0)$.
2. Trên một đường cong đóng, hàm $q$ có một cực đại, và ở đó $q' = 0$. Đây là một điểm lùi trong các hình chiếu front mà ta cho phép, vì $q'' \ne 0$.
3. Có sáu điểm lùi và không có điểm bắt chéo, nên $\operatorname{tb} = -3$. Mỗi đoạn răng cưa thay đổi $\operatorname{rot}$ một lượng $\pm1$ (@exr:cntc-stabilize), và hình chiếu front (a) có $\operatorname{rot} = 0$. Vậy $\operatorname{rot}$ là $-2$, $0$ hoặc $2$, và cả ba đều xảy ra.
:::

::: answer chk:cntc-overtwisted
1. $d\eta = -\sin r \, dr \wedge dz + (\sin r + r\cos r) \, dr \wedge d\theta$. Vậy $\eta \wedge d\eta$ là tổng của $\cos r(\sin r + r\cos r) \, dz \wedge dr \wedge d\theta$ và $-r\sin^2r \, d\theta \wedge dr \wedge dz$. Với $dz \wedge dr \wedge d\theta = dr \wedge d\theta \wedge dz$ và $d\theta \wedge dr \wedge dz = -dr \wedge d\theta \wedge dz$, thừa số là $\sin r\cos r + r$.
2. Trên các đường tròn này $\eta(\partial_\theta) = r\sin r$. Với $r = 2\pi$ giá trị này là $0$, nên đường tròn là Legendre. Với $r = \frac\pi2$ nó là $\frac\pi2$, nên đường tròn hoành với các mặt phẳng.
3. Với $r < \frac\pi2$, dạng $\eta/\cos r = dz + r\tan r \, d\theta$ có cùng hạt nhân. Hàm $\rho(r) = \sqrt{r\tan r} = r\sqrt{\tan r/r}$ là $r$ nhân với một hàm trơn dương của $r^2$. Nó tăng từ $0$ đến $\infty$ với đạo hàm dương. Vậy $(r, \theta, z) \mapsto (\rho(r), \theta, z)$ là một vi phôi từ miền này lên $\mathbb{R}^3$, và nó đưa các mặt phẳng đến các mặt phẳng của $dz + \rho^2 \, d\theta$. Đây là cấu trúc chuẩn. Theo @prop:cntc-overtwisted-disc, nó không có đĩa xoắn quá mức nào, nếu thừa nhận bất đẳng thức Bennequin.
:::

::: answer chk:cntc-weinstein
1. Trên mức đó, $\omega$ hạn chế thành một dạng không khớp. Vậy mức không có kiểu tiếp xúc, và trường $X_H$ không phải là một bội của một trường Reeb đến từ một trường Liouville.
2. Trên một tia $z = cu$ với $|u| = 1$ và $c > 0$ ta có $H = \pi c^2 + \varepsilon\pi^2c^4u_1^2u_2^2$, trong đó $u_1$, $u_2$ là các giá trị của $q_1$, $q_2$ tại $u$. Hàm này tăng từ $0$ đến $\infty$ với đạo hàm dương theo $c$. Vậy mỗi tia gặp $S_\varepsilon$ tại một điểm $\rho(u)u$, và $\rho$ trơn theo định lý hàm ẩn.
3. Trên $S^3$, dạng của @ex:cntc-sphere có quỹ đạo đóng $(e^{2it}, 0)$. Trên $T^3$, dạng $\alpha_1$ có quỹ đạo đóng $(t, 0, 0)$. Trường hợp $\partial E(a, b)$ lại là đa tạp $S^3$, với một dạng khác.
:::

## Bài tập

::: solution exr:cntc-first-form
Ở đây $d\alpha = dx \wedge dy$ và $\alpha \wedge d\alpha = dz \wedge dx \wedge dy = dx \wedge dy \wedge dz \ne 0$. Trường Reeb là $\partial_z$. Ánh xạ $q = y$, $p = -x$, $z = z$ là tuyến tính và khả nghịch, và nó kéo lùi $dz - p \, dq$ thành $dz + x \, dy$.
:::

::: solution exr:cntc-torus-reeb
Trường Reeb trên mặt xuyến $z = c$ là vectơ đơn vị hằng $(\cos 2\pi c, \sin 2\pi c)$. Một quỹ đạo là đóng với chu kỳ $T$ đúng khi $T(\cos 2\pi c, \sin 2\pi c)$ là một vectơ nguyên. Với $c = 0$ vectơ là $(1, 0)$, và chu kỳ nhỏ nhất là $1$. Với $c = \frac18$ nó là $\frac{1}{\sqrt2}(1, 1)$, và chu kỳ nhỏ nhất là $\sqrt2$. Với $c = \frac{1}{2\pi}$ độ dốc là $\tan 1$. Số này là vô tỉ, một định lý của Lambert mà ta dùng không chứng minh. Vậy không có quỹ đạo nào trên mặt xuyến này là đóng.
:::

::: solution exr:cntc-constant-factor
Hạt nhân $\xi$ không đổi. Trường $\frac1fR$ có $f\alpha(\frac1fR) = 1$ và $i_{R/f}d(f\alpha) = i_Rd\alpha = 0$, nên nó là trường Reeb của $f\alpha$. Các quỹ đạo của nó là các quỹ đạo của $R$, được chạy với vận tốc nhân với $1/f$. Vậy các chu kỳ được nhân với $|f|$, và với $f < 0$ chiều thay đổi. Theo @eq:cntc-rescale, dạng $\alpha \wedge (d\alpha)^n$ được nhân với $f^{n+1}$.
:::

::: solution exr:cntc-two-points
Cho các điểm là $(q_0, p_0, z_0)$ và $(q_1, p_1, z_1)$. Có đúng một đa thức $g$ có bậc nhiều nhất là $3$ với $g(q_i) = z_i$ và $g'(q_i) = p_i$ với $i = 0, 1$. Ánh xạ đưa một đa thức có bậc nhiều nhất là $3$ đến bốn số này là tuyến tính giữa các không gian có số chiều $4$. Nó là đơn ánh, vì một đa thức có bậc nhiều nhất là $3$ với hai không điểm kép là $0$. Đường cong $(q, g'(q), g(q))$ là Legendre và nối hai điểm. Nếu $q_0 = q_1$ thì hình chiếu front phải quay ngược lại. Với $0 \le t \le 1$ và $s = 1$ hoặc $s = -1$, đặt
$$ q = q_0 + st(1 - t) , \qquad p = p_0 + (p_1 - p_0)t + ct(1 - t)(1 - 2t) , $$
và cho $z$ là tích phân của $pq'$ xuất phát từ $z_0$. Giá trị cuối của nó là $z_0 + s\big(\frac{c}{30} - \frac{p_1 - p_0}{6}\big)$, nên với một $c$ nó là $z_1$. Đạo hàm của $q$ chỉ bằng $0$ tại $t = \frac12$. Ở đó $p' = -\frac32(p_1 - p_0) - 15s(z_1 - z_0)$. Nếu hai điểm khác nhau thì số này khác $0$ với ít nhất một dấu $s$. Vậy đường cong là Legendre, và hình chiếu front của nó có một điểm lùi.
:::

::: solution exr:cntc-orientable
Cho $n = 2k + 1$. Nếu $\alpha$ và $\alpha'$ là hai trong các dạng địa phương thì $\alpha' = f\alpha$ trên miền chung, với một hàm $f$ không có không điểm. Theo @eq:cntc-rescale, các dạng thể tích khác nhau thừa số $f^{n+1} = f^{2k+2}$, thừa số này dương, kể cả khi $f < 0$. Vậy các dạng thể tích địa phương xác định cùng một định hướng ở nơi chúng gặp nhau, và cùng nhau chúng định hướng đa tạp.
:::

::: solution exr:cntc-exact
Dạng là $\omega = d(e^s\alpha)$. Cho $M$ là một đa tạp con symplectic đóng có số chiều $2m > 0$. Hạn chế của $\omega^m$ lên $M$ là một dạng thể tích, nên tích phân của nó trên $M$ với định hướng của $\omega^m$ là dương. Nhưng $\omega^m = d(e^s\alpha \wedge \omega^{m-1})$, và tích phân bằng $0$ theo @thm:stk-stokes. Đây là một mâu thuẫn.

Phép dời $s \mapsto s + 1$ kéo lùi $\omega$ thành $e\,\omega$ chứ không phải thành $\omega$. Vậy $\omega$ không phải là một dạng kéo lùi từ thương $S^1 \times N$.
:::

::: solution exr:cntc-jet
Tập này là ảnh của phép nhúng $\sigma(x) = (x, \beta_x, u(x))$, và nó có số chiều $n = \dim Q$. Dạng $dz - \lambda$ là dạng tiếp xúc của $J^1Q$. Ta có $\sigma^*dz = du$ và $\sigma^*\lambda = \beta$, theo tính chất của dạng chính tắc rằng một 1-dạng kéo lùi $\lambda$ thành chính nó. Vậy $\sigma^*(dz - \lambda) = du - \beta$. Đa tạp con là Legendre đúng khi dạng này bằng $0$.
:::

::: solution exr:cntc-sphere-field
1. Dạng là $\alpha_z(v) = \frac12\langle iz, v\rangle$. Với $R = \frac{2}{r^2}iz$ ta có $\alpha(R) = \frac{1}{r^2}|z|^2 = 1$, và $\omega_0(R, v) = \langle iR, v\rangle = -\frac{2}{r^2}\langle z, v\rangle = 0$ với $v$ tiếp xúc với $S$. Dòng là $z \mapsto e^{2it/r^2}z$. Mỗi quỹ đạo có chu kỳ nhỏ nhất $\pi r^2$, là diện tích của một đĩa có bán kính $r$.
2. Với $Z' = \sum_j p_j\partial_{p_j}$ ta có $i_{Z'}\omega_0 = -\sum_j p_j \, dq_j$, và đạo hàm của dạng này là $\sum_j dq_j \wedge dp_j = \omega_0$. Vậy $Z'$ là một trường Liouville. Đạo hàm của $|z|^2$ dọc theo $Z'$ là $2|p|^2$. Nó bằng $0$ tại các điểm với $p = 0$, nên $Z'$ không hoành với $S$ ở đó. Dạng $-\sum_jp_j \, dq_j$ không phải là một dạng tiếp xúc trên $S$.
:::

::: solution exr:cntc-tube
Trên $S$ ta có $|J| \le \rho < c$, nên $\pi|z_1|^2 > 0$ và góc $\theta_1 \in \mathbb{R}/\mathbb{Z}$ được xác định. Ánh xạ $z_1 \mapsto (J, \theta_1)$ là một vi phôi từ $\{0 < \pi|z_1|^2 < 2c\}$ lên $(-c, c) \times \mathbb{R}/\mathbb{Z}$. Vậy $S$ là tích của đường tròn của $\theta_1$ và mặt cầu $J^2 + q_2^2 + p_2^2 = \rho^2$.

Với $r_1 = |z_1|$ và góc $2\pi\theta_1$ ta được $dq_1 \wedge dp_1 = r_1 \, dr_1 \wedge 2\pi \, d\theta_1 = dJ \wedge d\theta_1$. Vậy $\omega_0 = dJ \wedge d\theta_1 + dq_2 \wedge dp_2$ ở gần $S$. Cho
$$ Z = J\partial_J + \tfrac12(q_2\partial_{q_2} + p_2\partial_{p_2}) . $$
Khi đó $i_Z\omega_0 = J \, d\theta_1 + \frac12(q_2 \, dp_2 - p_2 \, dq_2)$, và đạo hàm của nó là $\omega_0$. Đạo hàm của $J^2 + |z_2|^2$ dọc theo $Z$ là $2J^2 + |z_2|^2$, và số này dương trên $S$. Vậy $S$ là một mức chính quy, và $Z$ hoành với nó.
:::

::: solution exr:cntc-friction
Từ @eq:cntc-hamilton-coordinates với $h_p = -p$, $h_q = -V'(q)$ và $h_z = -c$:
$$ q' = p , \qquad p' = -V'(q) - cp , \qquad z' = h + p^2 = \tfrac12p^2 - V(q) - cz . $$
Vậy $q'' = -V'(q) - cq'$, chuyển động của một khối lượng $1$ với một lực ma sát tỉ lệ với tốc độ. Với $V = -\cos q$, đây là con lắc tắt dần $q'' = -\sin q - cq'$. Năng lượng $\frac12p^2 + V$ có đạo hàm $-cp^2$.

Ở đây $dh(R) = h_z = -c$ là hằng số. Theo @eq:cntc-factor, $\varphi_t^*\alpha_0 = e^{-ct}\alpha_0$. Đạo hàm của $h$ dọc theo dòng là $dh(R)\,h = -ch$, nên $h \circ \varphi_t = e^{-ct}h$.
:::

::: solution exr:cntc-stabilize
Định hướng nút sao cho đoạn này chạy sang phải. Với đoạn răng cưa, đường cong chạy sang phải, quay ngược lại tại một điểm lùi ở đầu bên phải, chạy sang trái, và quay lại tại một điểm lùi ở đầu bên trái. Không có điểm bắt chéo mới nào, và có thêm hai điểm lùi. Theo @eq:cntc-tb-front, $\operatorname{tb}$ giảm $1$.

Giả sử đường cong rời điểm lùi thứ nhất dọc theo nhánh dưới, nên điểm lùi này được đi qua theo chiều xuống. Khi đó nhánh giữa kết thúc tại điểm lùi thứ hai. Ở đó nhánh cuối nằm ở phía trên hoặc phía dưới nhánh giữa. Nếu nó ở phía trên thì ở gần điểm lùi thứ hai nó sẽ nằm giữa nhánh thứ nhất và nhánh giữa, và nó chạy sang phải, vượt quá điểm lùi thứ nhất. Ở đó nhánh thứ nhất và nhánh giữa được nối với nhau, nên nhánh cuối sẽ cắt một trong hai nhánh này. Không có điểm bắt chéo nào, nên nhánh cuối ở phía dưới. Cả hai điểm lùi được đi qua theo chiều xuống, và $\operatorname{rot}$ tăng $1$. Cũng như vậy, nếu điểm lùi thứ nhất theo chiều lên thì điểm lùi thứ hai cũng theo chiều lên, và $\operatorname{rot}$ giảm $1$. Trên một đoạn chạy sang trái, hình được xoay nửa vòng, và một đoạn răng cưa với hai điểm lùi theo chiều xuống lại cho $+1$.
:::

::: solution exr:cntc-rot-one
Lấy hình chiếu front với hai điểm lùi, được định hướng sao cho nhánh dưới chạy sang phải. Đặt vào nhánh dưới một đoạn răng cưa với hai điểm lùi theo chiều xuống, sao cho đường cong chạy sang phải, quay lại sang trái ở phía dưới, và lại chạy sang phải ở phía dưới đoạn đó. Theo @exr:cntc-stabilize, điều này cho $\operatorname{rot} = 1$ và $\operatorname{tb} = -2$. Nút vẫn là một nút tầm thường, vì hình chiếu front không có điểm bắt chéo, nên nó là một đường cong đóng đơn trong mặt phẳng nếu không kể các điểm lùi của nó.

Một nút tầm thường Legendre với $\operatorname{rot} = 1$ có $\operatorname{tb} \le -1 - 1 = -2$ theo @eq:cntc-bennequin với $g = 0$. Vậy không thể có $\operatorname{tb} = -1$.
:::

::: solution exr:cntc-no-contact-type
Hạn chế của $\omega$ lên $S = T^3$ với các tọa độ $x_1$, $x_2$, $x_3$ là $dx_1 \wedge dx_2$. Hạt nhân của nó được sinh bởi $\partial_{x_3}$. Vậy các đường đặc trưng là các đường tròn mà trên đó $x_1$ và $x_2$ là hằng số.

Giả sử $S$ có kiểu tiếp xúc, với trường $Z$ ở gần $S$. Khi đó $\omega = d(i_Z\omega)$ ở gần $S$, nên $dx_1 \wedge dx_2$ khớp trên $S$. Theo @thm:stk-stokes, tích phân của nó trên mặt đóng $\{x_3 = 0\}$ trong $S$ bằng $0$. Nhưng tích phân này là $1$. Vậy không có trường nào như vậy. Mọi đường đặc trưng có thể đều đóng mà siêu mặt không có kiểu tiếp xúc.
:::

::: solution exr:cntc-rational
Theo @eq:cntc-ellipsoid-flow, dòng là $(e^{2\pi it}z_1, e^{\pi it}z_2)$. Tại thời gian $2$ nó là ánh xạ đồng nhất, nên mỗi quỹ đạo là đóng. Nếu $z_2 = 0$ thì chu kỳ nhỏ nhất là $1$, và đây là một đường tròn. Nếu $z_2 \ne 0$ thì $e^{\pi iT} = 1$ đúng lần đầu tại $T = 2$.

Trên tập $z_2 \ne 0$, hàm $w = z_1/z_2^2$ là hằng số dọc theo các quỹ đạo. Cho $w \in \mathbb{C}$. Các điểm của $\partial E(1, 2)$ có giá trị này thỏa mãn $z_1 = wz_2^2$ và $\pi|w|^2|z_2|^4 + \frac\pi2|z_2|^2 = 1$. Vế trái tăng theo $|z_2|$ từ $0$ đến $\infty$, nên có đúng một giá trị $|z_2| > 0$. Acgumen của $z_2$ là tùy ý, và dòng chạy qua mọi giá trị của nó. Vậy các điểm có giá trị $w$ là đúng một quỹ đạo, và ánh xạ là một song ánh.

Phần 2 của @thm:cntc-boothby-wang cần mọi quỹ đạo có cùng chu kỳ nhỏ nhất. Một thừa số hằng co giãn mọi chu kỳ theo cùng một cách, nên thương $2$ của các chu kỳ vẫn còn. Dòng là một tác động của $\mathbb{R}/2\mathbb{Z}$ không tự do, vì thời gian $1$ giữ cố định các điểm với $z_2 = 0$.
:::

::: solution exr:cntc-nondegenerate
Với dạng tròn, dòng là $\varphi_t(z) = e^{2it}z$. Mỗi chu kỳ $T$ của một quỹ đạo đóng là một bội của $\pi$, nên $\varphi_T$ là ánh xạ đồng nhất, và $d\varphi_T$ chỉ có giá trị riêng $1$. Vậy không có quỹ đạo đóng nào là không suy biến.

Cho $a = \pi$ và cho $b$ gần $\pi$ với $a/b$ vô tỉ. Theo @eq:cntc-sphere-forms, dạng $f\alpha$ với $f = 1/H_{a,b}$ trên $S^3$ tương ứng với ellipsoid $\partial E(a, b)$. Trên $S^3$, hàm $H_{a,b} = |z_1|^2 + \frac\pi b|z_2|^2$ nằm giữa $1$ và $\frac\pi b$. Vậy $|f - 1| < \varepsilon$ nếu $b$ đủ gần $\pi$.

Một vi phôi đưa dạng này đến dạng kia giữ nguyên các quỹ đạo không suy biến, nên ta xét $\partial E(a, b)$. Các quỹ đạo đóng của nó là hai đường tròn, với các chu kỳ $ka$ và $kb$ với $k \ge 1$. Tại một điểm $x = (z_1, 0)$, mặt phẳng $\xi_x$ gồm các vectơ $(0, w)$: chúng tiếp xúc với ellipsoid, và $\frac12\langle ix, (0, w)\rangle = 0$. Ở đó $d\varphi_{ka}$ là phép nhân với $e^{2\pi ika/b}$. Đây là một phép quay với các giá trị riêng $e^{\pm2\pi ika/b}$, và chúng khác $1$, vì $ka/b$ không phải là số nguyên. Cũng như vậy, trên đường tròn kia phép quay là nhân với $e^{2\pi ikb/a} \ne 1$. Vậy mọi quỹ đạo đóng là không suy biến, với mọi chu kỳ.
:::

::: solution exr:cntc-torus-covers
1. Trên $\mathbb{R}^3$ đặt $C = \cos(2\pi kz)$, $S = \sin(2\pi kz)$ và
$$ q = 2\pi kz , \qquad p = -Sx + Cy , \qquad u = Cx + Sy . $$
Khi đó $du = C \, dx + S \, dy + (-Sx + Cy) \, dq = \alpha_k + p \, dq$. Vậy $\alpha_k = du - p \, dq$. Ánh xạ $(x, y, z) \mapsto (q, p, u)$ là một vi phôi của $\mathbb{R}^3$: với mỗi $z$, cặp $(u, p)$ có được từ $(x, y)$ bằng một phép quay.
2. Ánh xạ $(x, y, z) \mapsto (x, y, kz)$ của $T^3$ là một phủ có $k$ lá, và nó kéo lùi $\alpha_1$ thành $\alpha_k$.
3. Một vi phôi với $\varphi^*\alpha_l = \alpha_k$ đưa các quỹ đạo Reeb đến các quỹ đạo Reeb với cùng chu kỳ. Với $\alpha_k$, một quỹ đạo có chu kỳ nhỏ nhất $1$ đúng khi $(C, S)$ là một vectơ nguyên, tức là một trong $(\pm1, 0)$, $(0, \pm1)$. Điều này xảy ra với $kz \in \frac14\mathbb{Z}$, tức là trên $4k$ mặt xuyến $z = c$. Vậy tập các điểm trên các quỹ đạo có chu kỳ nhỏ nhất $1$ có $4k$ thành phần, và $\varphi$ đưa tập của $\alpha_k$ lên tập của $\alpha_l$. Vậy $4k = 4l$.
4. Một vi phôi tiếp xúc chỉ cho $\varphi^*\alpha_l = f\alpha_k$ với một hàm $f$, và dạng $f\alpha_k$ có thể có một dòng Reeb khác. Vậy việc đếm các mặt xuyến không nói gì về điều đó. Bài tổng quan của Geiges phát biểu định lý và nêu tên Giroux và Kanda cho định lý này [@geiges2006].
:::

::: solution exr:cntc-closed-orbits
Giá trị trung bình là $m = \frac{3}{32}$ với $z_1 = z_2$ và $m = \frac{1}{32}$ với $z_2 = iz_1$.

| Xuất phát | $\varepsilon$ | Chu kỳ trừ $1 - \varepsilon m$ | Thương |
|---|---|---|---|
| $z_1 = z_2$ | $0.1$ | $3.25 \cdot 10^{-4}$ | |
| $z_1 = z_2$ | $0.05$ | $8.33 \cdot 10^{-5}$ | $3.90$ |
| $z_2 = iz_1$ | $0.1$ | $2.90 \cdot 10^{-5}$ | |
| $z_2 = iz_1$ | $0.05$ | $7.29 \cdot 10^{-6}$ | $3.98$ |

Các chênh lệch giảm theo một thừa số gần $4$ khi $\varepsilon$ giảm một nửa. Đây là điều mà một sai số cỡ $\varepsilon^2$ cho, và nó ủng hộ bậc nhất $1 - \varepsilon m$. Phép thử trong `examples/G16/contact` thực hiện phép tính này.
:::

::: solution exr:cntc-lean
Giá trị của $\alpha \wedge d\alpha$ trên ba vectơ là $a(u)b(v, w) - a(v)b(u, w) + a(w)b(u, v)$. Các số hạng có $p$ triệt tiêu, và phần còn lại là định thức của ma trận có các hàng $u$, $v$, $w$. Đây là công thức $\alpha \wedge d\alpha = dq \wedge dp \wedge dz$.

```lean
example (p : ℝ) (u v w : Fin 3 → ℝ)
    (h : (Matrix.of ![u, v, w]).det ≠ 0) :
    let a := fun x : Fin 3 → ℝ => x 2 - p * x 0
    let b := fun x y : Fin 3 → ℝ => x 0 * y 1 - x 1 * y 0
    a u * b v w - a v * b u w + a w * b u v ≠ 0 := by
  intro a b
  have e : a u * b v w - a v * b u w + a w * b u v = (Matrix.of ![u, v, w]).det := by
    rw [Matrix.det_fin_three]
    simp [a, b]
    ring
  rw [e]
  exact h
```
:::

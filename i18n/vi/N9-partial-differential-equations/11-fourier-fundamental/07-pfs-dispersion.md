---
title: "Sự tán sắc"
source: content/N9-partial-differential-equations/11-fourier-fundamental/07-pfs-dispersion.md
source_hash: "e312118c"
translator: agent
reviewed_by: ""
---

## Sóng phẳng

Thay $u(x, t) = e^{i(k \cdot x - \omega t)}$ vào một phương trình với hệ số hằng, với $k \in \mathbb{R}^n$ và $\omega \in \mathbb{C}$. Mỗi $\partial_{x_l}$ cho thừa số $ik_l$ và mỗi $\partial_t$ cho thừa số $-i\omega$.

::: definition def:pfs-dispersion (Hệ thức tán sắc)
Cho $P(\partial_x, \partial_t)$ là một toán tử với hệ số hằng trên $\mathbb{R}^n \times \mathbb{R}$. **Hệ thức tán sắc** của nó là phương trình $P(ik, -i\omega) = 0$ giữa vectơ sóng $k \in \mathbb{R}^n$ và tần số $\omega$. Cho $\omega(k)$ là một nghiệm thực và khả vi của phương trình này. Với $k \ne 0$, *tốc độ pha* là $\frac{\omega(k)}{|k|}$, và *vận tốc nhóm* là gradient $\nabla\omega(k)$. Khi $n = 1$, vận tốc nhóm là $\omega'(k)$.
:::

::: lean def:pfs-dispersion
:::

Các đỉnh sóng đi theo hướng của $k$ với tốc độ pha. Ở đây $k = 2\pi\xi$ theo cách viết của phép biến đổi. @fig:pfs-dispersion cho thấy năm phương trình trên đường thẳng:

| Phương trình | Hệ thức | Tốc độ pha | Vận tốc nhóm |
| --- | --- | --- | --- |
| Vận chuyển, $u_t + cu_x = 0$ | $\omega = ck$ | $c$ | $c$ |
| Sóng, $u_{tt} = u_{xx}$ | $\omega^2 = k^2$ | $\pm 1$ | $\pm 1$ |
| Klein-Gordon, $u_{tt} = u_{xx} - \mu^2 u$ | $\omega^2 = k^2 + \mu^2$ | $\frac{\omega}{k}$ | $\frac{k}{\omega}$ |
| Schrödinger, $iu_t + u_{xx} = 0$ | $\omega = k^2$ | $k$ | $2k$ |
| Korteweg-de Vries tuyến tính, $u_t + u_x + u_{xxx} = 0$ | $\omega = k - k^3$ | $1 - k^2$ | $1 - 3k^2$ |

Các tốc độ pha trong bảng là $\frac{\omega}{k}$, trong đó dấu cho biết hướng. Trong hai hàng đầu, chúng không phụ thuộc vào $k$. Trong các hàng khác, các sóng có $k$ khác nhau tách ra, và điều này được gọi là *sự tán sắc*. Với phương trình truyền nhiệt, $\omega = -ik^2$ không thực. Sóng nhỏ dần, và không có gì lan truyền.

::: figure fig:pfs-dispersion {fig=n9-pfs-dispersion width=0.75}
Nhánh $\omega \ge 0$ hoặc nhánh duy nhất của năm hệ thức: vận chuyển với $c = \frac12$, sóng, Klein-Gordon với $\mu = 1$, Schrödinger, và Korteweg-de Vries tuyến tính. Độ dốc của một đường cong là vận tốc nhóm, và độ dốc của đường thẳng từ gốc tọa độ đến điểm là tốc độ pha. Đường cong cuối có độ dốc $0$ tại $k = \frac{1}{\sqrt3} = 0.577$.
:::

## Vì sao bó sóng đi với vận tốc bằng đạo hàm

Xét một tổng các sóng có $k$ gần một $k_0$ cố định trên đường thẳng, $u(x, t) = \int_{\mathbb{R}} a(k) \, e^{i(kx - \omega(k)t)} \, dk$, trong đó $a$ và $k^2 a$ khả tích. Đặt $\omega_0 = \omega(k_0)$, $\omega_0' = \omega'(k_0)$ và $A(y) = \int a(k_0 + q) e^{iqy} \, dq$. Nếu thay $\omega(k_0 + q)$ bằng $\omega_0 + \omega_0' q$, ta được
$$ u(x, t) \approx e^{i(k_0 x - \omega_0 t)} \, A(x - \omega_0' t) . $$ {#eq:pfs-packet}
Các đỉnh sóng trong thừa số thứ nhất đi với tốc độ pha $\frac{\omega_0}{k_0}$. Đường bao $|A|$ đi với vận tốc nhóm $\omega_0'$ (@fig:pfs-packet). Đây là một phép xấp xỉ, và ta có thể chặn sai số của nó. Nếu $|\omega''| \le M$ thì công thức Taylor và $|e^{i\alpha} - 1| \le |\alpha|$ cho thấy hai vế khác nhau không quá $\frac{M|t|}{2} \int |a(k_0 + q)| \, q^2 \, dq$. Vậy công thức tốt trong một thời gian dài nếu $a$ tập trung gần $k_0$. Sau đó đường bao trải rộng ra (@ex:fpde-packet).

::: figure fig:pfs-packet {fig=n9-pfs-packet width=0.95}
Một bó sóng của phương trình Klein-Gordon với $\mu = 4$, $k_0 = 3$, $\omega_0 = 5$ và đường bao $e^{-x^2/8}$ tại $t = 0$, tức là $a(k) = \sqrt{2/\pi} \, e^{-2(k-3)^2}$. Các đường cong là $\operatorname{Re} u$ tại các thời điểm $0$, $4$ và $8$, được tính từ tích phân. Đường bao nét đứt là $|A(x - 0.6t)|$ của phép xấp xỉ @eq:pfs-packet. Dấu chấm đánh dấu một đỉnh sóng, đi với tốc độ xấp xỉ tốc độ pha $\frac53$ và chạy xuyên qua bó sóng. Tại $t = 8$, hàm $|u|$ chính xác có giá trị lớn nhất $0.984$ thay vì $1$.
:::

## Phương trình Klein-Gordon

Cho $\mu > 0$. **Phương trình Klein-Gordon** là
$$ u_{tt} = \Delta u - \mu^2 u . $$ {#eq:pfs-klein-gordon}
Nó mô tả một dây được các lò xo giữ về vị trí nghỉ. Trong vật lý lượng tử, nó mô tả một hạt tự do có khối lượng $\mu$, với tốc độ ánh sáng $1$. Ta đặt $\omega(k) = \sqrt{|k|^2 + \mu^2}$ với $k \in \mathbb{R}^n$.

::: proposition prop:pfs-klein-gordon (Phương trình Klein-Gordon) {lean="none: thư viện này chỉ có vận tốc pha và vận tốc nhóm, chưa có công thức nghiệm và năng lượng"}
1. Với $k \ne 0$, tốc độ pha $\frac{\omega(k)}{|k|}$ lớn hơn $1$. Vận tốc nhóm $\nabla\omega(k) = \frac{k}{\omega(k)}$ có độ dài nhỏ hơn $1$, và tích của hai tốc độ bằng $1$.
2. Cho $g, h \in \mathcal{S}(\mathbb{R}^n)$ và viết $\omega = \omega(2\pi\xi)$. Khi đó
$$ \hat u(\xi, t) = \cos(\omega t) \, \hat g(\xi) + \frac{\sin(\omega t)}{\omega} \, \hat h(\xi) $$ {#eq:pfs-klein-gordon-solution}
là biến đổi theo $x$ của một nghiệm trơn của @eq:pfs-klein-gordon với $u = g$ và $u_t = h$ tại $t = 0$. Đó là nghiệm duy nhất lớp $C^2$ trên $\mathbb{R}^n \times \mathbb{R}$ có dữ kiện này và có tính chất sau đây. Các hàm $u$, $u_t$, $u_{tt}$ và các đạo hàm của $u$ theo $x$ đến cấp $2$ giảm nhanh. Với mỗi $T$, chúng có môđun không vượt quá $C_T(1 + |x|)^{-n-1}$ khi $|t| \le T$, với một hằng số $C_T$.
3. Năng lượng $\frac12 \int_{\mathbb{R}^n} \big( |u_t|^2 + |\nabla u|^2 + \mu^2|u|^2 \big) \, dx$ của nghiệm này không phụ thuộc vào $t$.
:::

::: proof
*Phần 1.* Ta có $\omega > |k|$, và đạo hàm của $\sqrt{|k|^2 + \mu^2}$ là $\frac{k}{\omega}$.

*Phần 2.* Các hàm $\cos(\omega t)$ và $\frac{\sin(\omega t)}{\omega}$ cùng mọi đạo hàm của chúng theo $\xi$ và $t$ không vượt quá $C(1 + |\xi|)^N$ khi $|t| \le T$, với $C$ và $N$ phụ thuộc vào $T$ và vào đạo hàm. Vậy $\hat u(\cdot, t)$ và các đạo hàm của nó theo $t$ là các hàm Schwartz, có các nửa chuẩn bị chặn khi $|t| \le T$. Biến đổi ngược bảo toàn những cận như vậy (@thm:ftr-schwartz-invariant và @thm:ftr-inversion). Vậy điều tương tự đúng với $u(\cdot, t)$, và $u$ có tính chất trong phát biểu. Vì $\hat u_{tt} = -\omega^2 \hat u = -(4\pi^2|\xi|^2 + \mu^2)\hat u$, phương trình đúng.

Cho $u$ là một nghiệm bất kỳ có tính chất đó. Cận này khả tích trên $\mathbb{R}^n$. Vậy ta có thể lấy biến đổi của phương trình và lấy đạo hàm hai lần theo $t$ dưới dấu tích phân. Theo @prop:ftr-derivative, $\hat u_{tt} = -\omega^2\hat u$ với mỗi $\xi$, với $\hat u = \hat g$ và $\hat u_t = \hat h$ tại $t = 0$. Phương trình này có nghiệm duy nhất @eq:pfs-klein-gordon-solution, và $\hat u$ xác định $u$.

*Phần 3.* Theo định lý Plancherel (@thm:plch-plancherel), năng lượng là $\frac12 \int (|\hat u_t|^2 + \omega^2|\hat u|^2) \, d\xi$. Với mỗi $\xi$, hàm dưới dấu tích phân là hằng theo $t$: theo công thức, nó bằng $\omega^2|\hat g|^2 + |\hat h|^2$ tại mỗi thời điểm.
:::

Các đỉnh sóng đi nhanh hơn ánh sáng. Không tín hiệu nào làm được điều đó. Khi $n = 1$ và $n = 2$, đặt $v(x, y, t) = u(x, t) \cos \mu y$ với thêm một biến $y$. Khi đó $v_{tt} - v_{yy} - \Delta v = (u_{tt} - \Delta u + \mu^2 u) \cos \mu y = 0$. Vậy $v$ là nghiệm của phương trình sóng trong $n + 1$ chiều, và theo @prop:pwv-huygens, $u(x, t)$ chỉ phụ thuộc vào dữ kiện ở khoảng cách không quá $|t|$ tính từ $x$.

::: example ex:pfs-group-speed (Đỉnh sóng, bó sóng và năng lượng)
Cho $n = 1$, $\mu = 4$ và $k = 3$. Khi đó $\omega = 5$. Tốc độ pha là $\frac53$ và vận tốc nhóm là $\frac35$. Trong vật lý, $\omega$ là năng lượng và $k$ là động lượng, sai khác một hằng số, và $\frac k\omega$ là vận tốc của một hạt có khối lượng $\mu$.
:::

::: check chk:pfs-dispersion
1. Hãy tìm hệ thức tán sắc của thanh dầm, $u_{tt} + u_{xxxx} = 0$, và hai tốc độ của nó.
2. Với những $k$ nào thì một bó sóng của phương trình Korteweg-de Vries tuyến tính đi sang trái?
3. Vận tốc nhóm của phương trình Klein-Gordon là gì khi $k \to 0$ và khi $|k| \to \infty$?
:::

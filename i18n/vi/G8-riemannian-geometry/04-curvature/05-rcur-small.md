---
title: "Hình cầu nhỏ và đường tròn nhỏ"
source: content/G8-riemannian-geometry/04-curvature/05-rcur-small.md
source_hash: "dc711291"
translator: agent
reviewed_by: ""
---

## Mêtric trong tọa độ chuẩn tắc

Cho $x$ là tọa độ chuẩn tắc tại $p$ (@prop:rgeo-normal-coordinates). Đó là các tọa độ mà trong đó mỗi đường thẳng $t \mapsto tx$ là một đường trắc địa, và $g_{ij}(0) = \delta_{ij}$.

::: theorem thm:rcur-normal-expansion (Khai triển của mêtric)
Trong tọa độ chuẩn tắc tại $p$, với $R_{ijkl}$ và $\operatorname{Ric}_{kl}$ lấy tại $p$,
$$ g_{ij}(x) = \delta_{ij} - \tfrac{1}{3} R_{iklj} \, x^k x^l + O(|x|^3) , \qquad \sqrt{\det g(x)} = 1 - \tfrac{1}{6} \operatorname{Ric}_{kl} \, x^k x^l + O(|x|^3) . $$ {#eq:rcur-normal}
:::

::: proof
*Đồng nhất thức đầu tiên.* Đường thẳng $t \mapsto tx$ là một đường trắc địa, nên $\Gamma^k_{ij}(tx) \, x^i x^j = 0$. Khi hạ chỉ số, điều này trở thành
$$ \big( \partial_j g_{ik} - \tfrac{1}{2} \, \partial_i g_{jk} \big)(tx) \, x^j x^k = 0 . $$ {#eq:rcur-line}
Tích của nó với $x^i$ là $\frac{1}{2} \frac{d}{dt} \big( g_{jk}(tx) x^j x^k \big) = 0$. Vậy $g_{jk}(y) y^j y^k = |y|^2$ với mọi $y$. Lấy đạo hàm đẳng thức này theo $y^i$ rồi đặt $y = tx$. Khi đó $t \, \partial_i g_{jk}(tx) \, x^j x^k = 2 \big( x^i - g_{ik}(tx) x^k \big)$. Đặt $h_i(t) = g_{ik}(tx) x^k - x^i$. Theo @eq:rcur-line, đạo hàm $h_i'(t) = \partial_j g_{ik}(tx) \, x^j x^k$ bằng một nửa của $\partial_i g_{jk}(tx) x^j x^k$. Vậy $t h_i' = -h_i$, và $t h_i(t)$ là hằng. Nó bằng $0$ tại $t = 0$. Do đó $h_i = 0$, và
$$ g_{ik}(x) \, x^k = x^i \qquad \text{với mọi vectơ nhỏ } x . $$ {#eq:rcur-radial}

*Các hệ số Taylor.* Viết $g_{ij,k}$ và $g_{ij,kl}$ cho các đạo hàm cấp một và cấp hai tại $0$. Phần cấp $2$ của @eq:rcur-radial là $g_{ik,l} \, x^k x^l = 0$ với mọi $x$. Vậy $g_{ik,l}$ phản đối xứng theo $k, l$, và nó đối xứng theo $i, k$. Khi đó nó bằng $0$: ba lần đổi chỗ của mỗi loại đưa ta về biểu thức ban đầu với dấu $-1$. Phần cấp $3$ là $g_{ij,kl} \, x^j x^k x^l = 0$ với mọi $x$. Tổng trên các hoán vị của $j, k, l$ bằng $0$, nên
$$ g_{ij,kl} + g_{ik,lj} + g_{il,jk} = 0 . $$ {#eq:rcur-cyclic}

*Phần bậc hai.* Cố định $x$ và $i, j$, và viết chỉ số $x$ cho một tổng với $x^k$, chẳng hạn $g_{ij,xx} = g_{ij,kl} x^k x^l$. Đặt $a = g_{ij,xx}$. Theo @eq:rcur-cyclic với hai trong ba chỉ số cuối bằng $x$, ta có $a = -2 g_{ix,jx}$. Nếu đổi chỗ $i$ và $j$, ta được $a = -2 g_{jx,ix}$. Theo @eq:rcur-cyclic với chỉ số thứ nhất là $x$, ta có $g_{xi,jx} + g_{xj,xi} + g_{xx,ij} = 0$, nên $g_{xx,ij} = a$. Các đạo hàm cấp một triệt tiêu tại $0$, nên @eq:rcur-chart cho
$$ R_{ixxj} = \tfrac{1}{2} \big( g_{xj,ix} + g_{ix,xj} - g_{xx,ij} - g_{ij,xx} \big) = \tfrac{1}{2} \big( {-\tfrac{a}{2}} - \tfrac{a}{2} - a - a \big) = -\tfrac{3}{2} \, a . $$
Vậy phần bậc hai của $g_{ij}$ là $\frac{1}{2} a = -\frac{1}{3} R_{iklj} x^k x^l$. Phần dư trong công thức Taylor là $O(|x|^3)$, vì $g$ trơn.

*Định thức.* Với một ma trận nhỏ $A$, ta có $\sqrt{\det(1 + A)} = 1 + \frac{1}{2} \operatorname{tr} A + O(|A|^2)$. Ở đây $\operatorname{tr} A = -\frac{1}{3} \sum_i R_{ikli} x^k x^l + O(|x|^3)$, và $\sum_i R_{ikli} = \operatorname{Ric}_{kl}$.
:::

Vậy $R$ tại $p$ cho mọi đạo hàm cấp hai của mêtric trong tọa độ chuẩn tắc, và không còn số nào khác. Theo hướng của một vectơ đơn vị $v$, mật độ thể tích ở khoảng cách $t$ là $1 - \frac{1}{6} \operatorname{Ric}(v, v) t^2 + O(t^3)$.

## Thể tích và độ dài

Gọi $\omega_n$ là thể tích của hình cầu đơn vị của $\mathbb{R}^n$, và gọi $B_r(p)$ là hình cầu bán kính $r$ quanh $p$. Với $r$ nhỏ, nó là ảnh của $\{ |x| < r \}$ trong tọa độ chuẩn tắc (@thm:rgeo-locally-shortest).

::: corollary cor:rcur-small-balls (Hình cầu nhỏ và đường tròn nhỏ)
1. Khi $r \to 0$,
$$ \frac{\mathrm{vol}(B_r(p))}{\omega_n r^n} = 1 - \frac{\operatorname{scal}(p)}{6(n+2)} \, r^2 + O(r^4) . $$ {#eq:rcur-ball}
2. Cho $u, v$ trực chuẩn trong $T_pM$. Đường cong $c_r(\theta) = \exp_p(r \cos\theta \, u + r \sin\theta \, v)$, $0 \le \theta \le 2\pi$, có độ dài
$$ L(c_r) = 2\pi r \Big( 1 - \frac{K(u, v)}{6} \, r^2 + O(r^3) \Big) . $$ {#eq:rcur-circle}
:::

::: proof
Với 1, lấy tích phân của $\sqrt{\det g}$ trên $\{ |x| < r \}$. Tích phân của $x^k x^l$ bằng $0$ với $k \ne l$. Với $k = l$, nó bằng $\frac{1}{n} \int |x|^2 dx = \frac{\omega_n}{n+2} r^{n+2}$. Vậy số hạng bậc hai cho $-\frac{1}{6} \operatorname{scal}(p) \frac{\omega_n}{n+2} r^{n+2}$. Các số hạng Taylor cấp $3$ là lẻ, và tích phân của chúng bằng $0$. Phần dư là $O(|x|^4)$.

Với 2, lấy các tọa độ có $\partial_1 = u$ và $\partial_2 = v$ tại $p$. Tại $x = c_r(\theta)$, vận tốc là $r\tau$ với $\tau = -\sin\theta \, u + \cos\theta \, v$, và $x = r\xi$ với $\xi = \cos\theta \, u + \sin\theta \, v$. Theo @eq:rcur-normal, bình phương độ dài của vận tốc là $r^2 \big( 1 - \frac{1}{3} R(\tau, \xi, \xi, \tau) r^2 + O(r^3) \big)$. Cặp $\tau, \xi$ trực chuẩn trong mặt phẳng của $u, v$, nên $R(\tau, \xi, \xi, \tau) = K(u, v)$. Lấy căn bậc hai rồi lấy tích phân.
:::

::: example ex:rcur-balls (Các hình cầu trong ba không gian mô hình)
Trong $S^3$, hình cầu bán kính $r$ có thể tích $4\pi \int_0^r \sin^2 s \, ds = 2\pi (r - \sin r \cos r)$, theo @eq:rmet-warped-volume. Tỉ số của nó với $\frac{4\pi}{3} r^3$ là $\frac{3(r - \sin r \cos r)}{2r^3}$. Với $\operatorname{scal} = 6$ và $n = 3$, công thức dự đoán $1 - \frac{r^2}{5}$. Với $r = \frac{1}{2}$, tỉ số là $0.951174$ và dự đoán là $0.95$. Với $r = 1$, hai số là $0.818027$ và $0.8$. Trong $\mathbb{H}^3$, các tỉ số là $1.051207$ và $1.220145$, so với $1.05$ và $1.2$ (@fig:rcur-small-balls).
:::

::: figure fig:rcur-small-balls {fig=g8-rcur-small-balls width=1.0}
(a) Tỉ số giữa thể tích của một hình cầu bán kính $r$ và thể tích trong $\mathbb{R}^3$, với $\mathbb{H}^3$, $\mathbb{R}^3$ và $S^3$. Các parabol nét đứt là $1 + \frac{r^2}{5}$ và $1 - \frac{r^2}{5}$. (b) Hiệu giữa tỉ số và parabol, chia cho $r^4$. Hiệu này có giới hạn $\frac{2}{105}$ trong cả hai không gian, nên sai số có cấp $4$.
:::

Ngược lại, độ dài của các đường tròn nhỏ cho mọi độ cong thiết diện, và theo @prop:rcur-sectional-determines, cho cả tensor $R$.

::: check chk:rcur-small
1. Một đĩa nhỏ trên một mặt với $K = -1$ có bán kính $0.1$. Biên của nó dài hơn hay ngắn hơn $0.2\pi$, và chênh lệch khoảng bao nhiêu?
2. Đa tạp $S^2 \times \mathbb{H}^2$ có $\operatorname{scal} = 0$. Từ @cor:rcur-small-balls, bạn biết gì về các hình cầu nhỏ của nó?
3. Viết @eq:rcur-normal cho một mêtric có độ cong hằng $k$.
:::

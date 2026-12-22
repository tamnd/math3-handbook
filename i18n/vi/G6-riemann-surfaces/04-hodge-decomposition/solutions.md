---
title: "Lời giải"
source: content/G6-riemann-surfaces/04-hodge-decomposition/solutions.md
source_hash: "2a44ec4d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hodg-examples
1. Mọi góc trở thành một đỉnh $q$, vì một cạnh độ dài $1$ không bị cắt ở chỗ nào khác. Mỗi hình vuông trong $3$ hình vuông có $4$ cạnh, được dán theo từng cặp, nên có $6$ cạnh. Khi đó $\chi = 1 - 6 + 3 = -2$ và $g = 2$.
2. Ta có $2g - 2 = 2$. Dạng $dz$ không có không điểm ngoài $q$ và có một không điểm cấp $2$ tại $q$.
3. Ta có $J(\varphi) = \int_{-1}^1 x^2 / 4 \, dx = 1/6$. Với $\varepsilon = 0.1$, cận bằng $0.1 / (2 \arctan 10) \approx 0.034$.
:::

::: answer chk:hodg-harmonic
1. Theo @eq:hodg-harmonic-chart, dạng $x \, dx - y \, dy$ điều hòa, vì $P_y = Q_x = 0$ và $P_x = 1 = - Q_y$. Dạng $x \, dy$ không đóng. Dạng $y \, dx + x \, dy = d(xy)$ điều hòa.
2. Ta có $dx = \frac{1}{2} dz + \overline{\frac{1}{2} dz}$, nên $\alpha = \beta = \frac{1}{2} dz$.
3. Trong tọa độ cực, $\omega = dr/r$ và $\star \omega = d\theta$. Vậy $\omega^{1, 0} = \frac{1}{2} (dr/r + i \, d\theta) = \frac{1}{2} \, dz/z$.
:::

::: answer chk:hodg-l2
1. Bình phương chuẩn của $f \, dz$ là $2 \int |f|^2 \, dA$. Nó vô hạn với $dx$ và với $dz/z$. Với $dz/z^2$, nó bằng $4 \pi \int_1^\infty r^{-3} \, dr = 2 \pi$. Với $e^{-|z|^2} dz$, nó cũng hữu hạn.
2. Phần trong $E$ là $\cos 2 \pi x \, dx = d(\sin(2 \pi x) / 2 \pi)$. Phần trong $E^\star$ là $\cos 2 \pi y \, dx = \star dg$ với $g = - \sin(2 \pi y) / 2 \pi$. Phần điều hòa là $dx$.
3. Một không gian con chứa trung điểm $\frac{1}{2} (k_n + k_m)$ và các điểm $k + c k'$. Tính đóng cho $k \in K$ với giới hạn.
:::

::: answer chk:hodg-weyl
1. Khi đó ta chỉ suy ra được $\partial_u P_\varepsilon + \partial_v Q_\varepsilon = 0$. Các trung bình không nhất thiết điều hòa, và $\xi$ không nhất thiết trơn.
2. Định lý giá trị trung bình nói về các đường tròn. Trọng số phải là hằng trên mỗi đường tròn tâm $w$ thì mới cho @eq:hodg-reproduce.
3. Ta có $u(0) = \int_0^\infty s \log s \; \kappa(s) \, ds$. Với $0 < s < 1$, thừa số $\log s$ âm, nên $u(0) < 0$.
:::

::: answer chk:hodg-decomposition
1. Dạng $\cos 2 \pi x \, dx$ khớp, nên $h = dx + 2 \, dy$, với chuẩn $\sqrt{5}$.
2. Trên $\mathbb{D}$, mọi dạng đóng đều khớp, nên chỉ có một lớp. Lớp này chứa các vi phân điều hòa $0$ và $dz$. Với $\mathbb{P}^1$, cả ba phần đều đúng với $g = 0$, và mọi không gian trong đó đều bằng $0$.
3. Một hình lập phương có $8$ đỉnh, $12$ cạnh và $6$ hình vuông, nên số chiều là $12 - 7 - 5 = 0$.
:::

::: answer chk:hodg-singularities
1. Gần $p$, dạng $\theta$ có kiểu $(1, 0)$, nên ở đó $i \star \theta = \theta$ và $\eta = 0$.
2. Ta có $d(z^{-2}) = - 2 \, dz/z^3$. Bội $- \frac{1}{2} \sigma$ có phần chính $dz/z^3$.
3. Dạng cần tìm là $\frac{dz}{z} + \frac{dz}{z - 1}$. Với $w = 1/z$, nó bằng $- \frac{dw}{w} - \frac{dw}{w (1 - w)}$, có thặng dư $-2$ tại $w = 0$.
:::

::: answer chk:hodg-functions
1. Không gian $V$ có cơ sở $1$, $\wp$, $\wp'$. Từ một hàm trong $V$, trừ đi các bội của $\wp'$ và $\wp$ để bỏ các cực điểm cấp $3$ và $2$. Phần còn lại có một cực điểm cấp không quá $1$ tại một điểm, nên nó là hằng. Số chiều là $3 = 3 + 1 - 1$, tức là đẳng thức xảy ra trong @eq:hodg-riemann-inequality.
2. Hàm $x^2$ có một cực điểm cấp $4$ và $y$ có một cực điểm cấp $5$. Vậy $x^2/y$ có một không điểm đơn tại $\infty$.
3. Ta có $|\nabla u|^2 = |n z^{n-1}|^2$, nên $E(u) = 2 \pi n^2 \int_0^1 r^{2n - 1} \, dr = \pi n$.
:::

## Bài tập

::: solution exr:hodg-torus-forms
1. Các hệ số là hằng, nên $d(dx) = d(dy) = 0$. Ngoài ra $\star dx = dy$ và $\star dy = - dx$ đều đóng.
2. Với $dx = \frac{1}{2} (dz + d\bar z)$ và $dy = \frac{1}{2i} (dz - d\bar z)$, ta được $\omega^{1, 0} = \frac{1}{2} (a - ib) \, dz$ và $\omega^{0, 1} = \frac{1}{2} (a + ib) \, d\bar z$. Bình phương chuẩn là $\int (|a|^2 + |b|^2) \, dA = (|a|^2 + |b|^2) A$.
:::

::: solution exr:hodg-star-harmonic
1. Đẳng thức $d(\star \omega) = 0$ đúng vì $\omega$ điều hòa, và $d \star (\star \omega) = - d\omega = 0$.
2. Theo @eq:hodg-parts-star, $\star \omega = - i \omega$ nghĩa là $\omega^{0, 1} = \frac{1}{2} (\omega - i \star \omega) = 0$, tức là $\bar\beta = 0$ trong @prop:hodg-harmonic-split.
:::

::: solution exr:hodg-exact-coexact
1. Như trong @eq:hodg-by-parts, $df \wedge \star \overline{\star dg} = - df \wedge d\bar g = - d(f \, d\bar g)$. Theo định lý Stokes, tích phân của nó trên mặt compact bằng $0$.
2. Ta có $\star dy = - dx$, nên tích trong bằng $- \| dx \|^2 = - \pi$. Các hàm $x$ và $y$ không có giá compact trong $\mathbb{D}$, nên $dx$ và $\star dy$ không nhất thiết nằm trong $E$ và $E^\star$.
:::

::: solution exr:hodg-l-cover
1. Với $dz = dx + i \, dy$, hàm dưới dấu tích phân bằng $1 + 1 = 2$, nên $\| dz \|^2$ bằng hai lần diện tích, tức là $2 (1 + a + b)$.
2. Mọi phép tịnh tiến dùng để dán đều là tịnh tiến theo $1$, $1 + a$, $i$ hoặc $i (1 + b)$, và các số này nằm trong lưới. Vậy ánh xạ xác định tốt, và nó chỉnh hình trong các bản đồ $z$. Tại $q$, nó có dạng $w \mapsto w^3$. Một điểm tổng quát của xuyến có một nghịch ảnh trong mỗi hình vuông đơn vị trong $1 + a + b$ hình vuông đơn vị của $P$, nên bậc là $1 + a + b$. Điểm phân nhánh duy nhất là $q$ với $e_q = 3$, vì ở những chỗ khác $z$ là một bản đồ. Công thức trở thành $2 = (1 + a + b) \cdot 0 + 2$.
3. Hàm $\wp \circ f$ ứng với lưới $\mathbb{Z} + i \mathbb{Z}$.
:::

::: solution exr:hodg-split
1. Theo @prop:hodg-harmonic-split, $\alpha = 2 \omega^{1, 0}$ chỉnh hình. Vì $\omega$ và $\star \omega$ thực, $\operatorname{Re} \alpha = \omega$. Nếu cũng có $\operatorname{Re} \alpha' = \omega$, thì $\gamma = \alpha - \alpha'$ thỏa $\gamma = - \bar\gamma$, nên nó là một dạng có cả hai kiểu, và do đó $\gamma = 0$.
2. Ta có $\alpha = du + i \star du = f \, dz$ với $f$ chỉnh hình. Trên đĩa, $f$ có một nguyên hàm $F$. Khi đó $d \operatorname{Re} F = \operatorname{Re} \alpha = du$, và $F$ cộng với một hằng số thực thích hợp có phần thực là $u$.
:::

::: solution exr:hodg-parallelogram
1. Ta có $\| u \pm v \|^2 = \| u \|^2 \pm 2 \operatorname{Re} \langle u, v \rangle + \| v \|^2$. Cộng hai đẳng thức lại.
2. Với $u = (1, 0)$ và $v = (0, 1)$, vế trái bằng $1 + 1 = 2$, còn vế phải bằng $4$. Khoảng cách từ $(0, 1)$ đến $(t, 0)$ là $\max(|t|, 1)$. Nó bằng $1$ với mọi $|t| \le 1$.
:::

::: solution exr:hodg-sphere
Vì $\mathbb{P}^1$ đơn liên, dạng đóng $\omega$ chỉ có các chu kỳ bằng không, và $\omega = df$. Khi đó $d \star df = 0$, nên $f$ điều hòa, và theo @lem:hodg-harmonic-constant nó là hằng, do đó $\omega = 0$. Theo @prop:hodg-harmonic-split, mỗi $\alpha \in \Omega(\mathbb{P}^1)$ điều hòa, nên nó bằng $0$.
:::

::: solution exr:hodg-zero-periods
Phần 2 bao hàm phần 1. Dạng $\omega = \operatorname{Re} \alpha$ điều hòa, và các chu kỳ của nó là phần thực của các chu kỳ của $\alpha$. Vậy $\omega = dF$ với $F$ trơn, $F$ điều hòa, và theo @lem:hodg-harmonic-constant, $F$ là hằng. Do đó $\operatorname{Re} \alpha = 0$. Theo tính duy nhất trong @exr:hodg-split, $\alpha = 0$.
:::

::: solution exr:hodg-torus-parts
Đặt $\theta = 2 \pi (x + y)$, $f = \frac{1}{4 \pi} \sin \theta$ và $g = - f$. Khi đó $df = \frac{1}{2} \cos \theta \, (dx + dy)$, và $\star dg = - \frac{1}{2} \cos \theta \, (dy - dx) = \frac{1}{2} \cos \theta \, (dx - dy)$. Tổng của chúng là $\cos \theta \, dx = \omega$, nên $h = 0$. Trung bình của $\cos^2 \theta$ là $\frac{1}{2}$, nên $\| \omega \|^2 = \frac{1}{2}$ và $\| df \|^2 = \| \star dg \|^2 = \frac{1}{4} \cdot 2 \cdot \frac{1}{2} = \frac{1}{4}$.
:::

::: solution exr:hodg-disc
1. Ta có $\langle z^n \, dz, z^m \, dz \rangle = 2 \int_{\mathbb{D}} z^n \bar z^m \, dA = 2 \int_0^1 r^{n + m + 1} \, dr \int_0^{2 \pi} e^{i (n - m) \theta} \, d\theta$. Đại lượng này bằng $0$ khi $n \ne m$ và bằng $4 \pi / (2n + 2)$ khi $n = m$. Các phần tử khác không trực giao với nhau thì độc lập tuyến tính.
2. Cho $\omega = f \, dz + \overline{h \, dz} \in \mathcal{H}(\mathbb{C})$. Hai kiểu trực giao với nhau tại mỗi điểm, nên $2 \int |f|^2 \, dA \le \| \omega \|^2$. Giá trị $f(w)$ là trung bình của $f$ trên đĩa $D$ bán kính $R$ tâm $w$. Theo bất đẳng thức Cauchy-Schwarz, $|f(w)|^2 \le \frac{1}{\pi R^2} \int_D |f|^2 \, dA \le \| \omega \|^2 / (2 \pi R^2)$. Cho $R \to \infty$. Vậy $f = 0$, và tương tự $h = 0$.
:::

::: solution exr:hodg-convex
1. Trong chứng minh của @thm:hodg-projection, phần 1 chỉ dùng việc $C$ khác rỗng, đóng và chứa trung điểm $\frac{1}{2} (k_n + k_m)$.
2. Với $c \in C$ và $0 < t \le 1$, điểm $k + t (c - k)$ nằm trong $C$. Vậy $\| x - k \|^2 \le \| x - k \|^2 - 2t \operatorname{Re} \langle x - k, c - k \rangle + t^2 \| c - k \|^2$. Chia cho $t$ rồi cho $t \to 0$. Ngược lại, nếu $k$ có tính chất này thì $\| x - c \|^2 = \| x - k \|^2 - 2 \operatorname{Re} \langle x - k, c - k \rangle + \| c - k \|^2 \ge \| x - k \|^2$. Vậy $k$ là điểm gần nhất.
3. Một không gian con $K$ thì lồi và khác rỗng. Với $k' \in K$, lấy $c = k + s k'$ với một vô hướng $s$ bất kỳ. Khi đó $\operatorname{Re} (\bar s \langle x - k, k' \rangle) \le 0$ với mọi $s$. Với $s = \langle x - k, k' \rangle$, điều này cho $\langle x - k, k' \rangle = 0$. Ngược lại, $x - k \in K^\perp$ cho tính chất của phần 2.
:::

::: solution exr:hodg-weyl-functions
Đặt $u_\varepsilon(w) = \langle \xi, \rho_\varepsilon(z - w) \rangle$ với $w$ trong một đĩa $|w| < R - \varepsilon$ sao cho đĩa đóng $|w| \le R$ nằm trong $U$. Sự hội tụ đều với các giá nằm trong cùng một tập compact kéo theo sự hội tụ theo chuẩn, nên hai quy tắc của Mục 4.4 vẫn đúng. Hai đạo hàm theo $w$ bằng hai đạo hàm theo $z$, nên $\Delta u_\varepsilon(w) = \langle \xi, \Delta \rho_\varepsilon(z - w) \rangle = 0$. Vậy $u_\varepsilon$ điều hòa. Như trong Bước 2 của @thm:hodg-weyl, $u_\varepsilon = u_\delta$ ở chỗ cả hai cùng xác định, và điều này cho một hàm điều hòa $u$ trên $|w| < R$. Như trong Bước 3, $\int u \bar\varphi \, dA = \langle \xi, \varphi_\varepsilon \rangle \to \langle \xi, \varphi \rangle$ với $\varphi$ có giá trong đĩa. Nếu $u$ và $u'$ đến từ hai đĩa thì $\int (u - u') \bar\varphi \, dA = 0$ với mọi $\varphi$ có giá trong phần giao, nên ở đó $u = u'$. Một phân hoạch đơn vị cho khẳng định với mọi $\varphi \in C^\infty_c(U)$.
:::

::: solution exr:hodg-real-dimension
1. Cho $\omega$ là một dạng đóng thực, và $h$ là vi phân điều hòa trong lớp của nó. Khi đó $\omega - \bar h$ khớp và $\bar h$ điều hòa, nên $\bar h = h$. Vậy không gian các vi phân điều hòa thực đẳng cấu với $H^1(X)$, có số chiều thực $2g$. Theo @exr:hodg-split, ánh xạ tuyến tính thực $\omega \mapsto \omega + i \star \omega$ từ không gian này vào $\Omega(X)$ là đơn ánh, với ánh xạ ngược $\operatorname{Re}$. Phần thực của $\alpha \in \Omega(X)$ điều hòa, nên ánh xạ này là toàn ánh. Vậy $\dim_{\mathbb{R}} \Omega(X) = 2g$.
2. Ánh xạ $\Omega(X) \to \mathbb{R}^{2g}$ biến $\alpha$ thành các số $\operatorname{Re} \int_{c_j} \alpha$ là tuyến tính trên $\mathbb{R}$. Theo @exr:hodg-zero-periods, nó là đơn ánh. Hai vế có cùng số chiều $2g$, nên nó là song ánh.
:::

::: solution exr:hodg-genus-zero
1. Cho $\sigma$ là vi phân của @thm:hodg-singularities ứng với $p$ và $n = 1$, và viết $\sigma - d(1/z) = dG$ với $G$ chỉnh hình trên một đĩa quanh $p$. Lấy một hàm cắt $\chi$ có giá trong đĩa và $\chi = 1$ gần $p$. Dạng $\tilde\sigma = \sigma - d(\chi \cdot (1/z + G))$ bằng $0$ gần $p$, nên nó trơn và đóng trên $X$. Vì $H^1(X; \mathbb{C}) = 0$, ta có $\tilde\sigma = dS$. Khi đó $f = S + \chi \cdot (1/z + G)$ thỏa $df = \sigma$ ngoài $p$. Vậy $f$ chỉnh hình ở đó, và gần $p$ nó bằng $1/z$ cộng với một hàm chỉnh hình.
2. Đây là @cor:brc-simple-pole.
:::

::: solution exr:hodg-weyl1940
1. Đẳng thức $\nabla \cdot (v \times \nabla f) = \nabla f \cdot (\nabla \times v)$ và định lý divergence cho $\langle \nabla f, \nabla \times v \rangle = 0$. Vậy $E \perp S$, tổng $E \oplus S$ đóng như trong Mục 4.3, và $H = (E \oplus S)^\perp$ tồn tại theo @thm:hodg-projection.
2. Cho $\xi \in H$, cho $\rho_\varepsilon$ là một trọng số xuyên tâm trên $\mathbb{R}^3$ như trong Mục 4.4, và cho $e_1, e_2, e_3$ là cơ sở chuẩn tắc. Đặt $F_j(w) = \langle \xi, \rho_\varepsilon(z - w) \, e_j \rangle$ và $F = (F_1, F_2, F_3)$. Với $f = \rho_\varepsilon(z - w)$, ta được $0 = \langle \xi, \nabla f \rangle = - (\nabla \cdot F)(w)$. Các trường $v = f e_j$ có rot bằng $\nabla f \times e_j$, và $\langle \xi, \nabla f \times e_j \rangle = 0$ với $j = 1, 2, 3$ cho $\nabla \times F = 0$. Vậy $\Delta F = \nabla (\nabla \cdot F) - \nabla \times (\nabla \times F) = 0$, và mỗi $F_j$ điều hòa. Nhờ định lý giá trị trung bình trên các mặt cầu, các Bước 2 đến 4 của chứng minh @thm:hodg-weyl vẫn đúng khi thay các đĩa bằng các hình cầu.
3. Các thành phần $h_j$ của một trường $h \in H$ điều hòa trên $\mathbb{R}^3$, và $\int |h_j|^2 \le \| h \|^2$. Trung bình trên một hình cầu $B$ bán kính $R$ cùng bất đẳng thức Cauchy-Schwarz cho $|h_j(w)|^2 \le \| h \|^2 / \operatorname{vol}(B) \to 0$.
:::

::: solution exr:hodg-hilbert1900
1. Cho $\delta^2$ là cận dưới đúng, và viết $\| f' \|^2$ cho năng lượng. Hàm $\frac{1}{2} (f_n + f_m)$ chấp nhận được, nên $\| f_n' + f_m' \|^2 \ge 4 \delta^2$, và @eq:hodg-parallelogram cho $\| f_n' - f_m' \|^2 \le 2 \| f_n' \|^2 + 2 \| f_m' \|^2 - 4 \delta^2 \to 0$. Vì $f_n - f_m$ bằng $0$ tại $0$, bất đẳng thức Cauchy-Schwarz cho $|f_n(x) - f_m(x)| \le \int_0^1 |f_n' - f_m'| \le \| f_n' - f_m' \|$. Vậy dãy hội tụ đều. Với $\ell(x) = a + (b - a) x$ và một hàm chấp nhận được $f$, ta có $\int_0^1 \ell' (f' - \ell') \, dx = 0$, nên $\| f' \|^2 = \| \ell' \|^2 + \| f' - \ell' \|^2$. Cận dưới đúng là $(b - a)^2$, và $f_n \to \ell$.
2. Với $x > 0$, $\varphi_\varepsilon(x) \to 1$; với $x < 0$, nó tiến tới $0$; và $\varphi_\varepsilon(0) = \frac{1}{2}$. Giới hạn không liên tục, nên sự hội tụ không đều.
3. Với $\varepsilon < |z| < 1$, ta có $|\nabla u_\varepsilon| = 1 / (r \log(1/\varepsilon))$, và $u_\varepsilon = 1$ khi $|z| \le \varepsilon$. Năng lượng bằng $\frac{2 \pi}{\log(1/\varepsilon)^2} \int_\varepsilon^1 \frac{dr}{r} = \frac{2 \pi}{\log(1/\varepsilon)} \to 0$. Một hàm có năng lượng $0$ là hằng, điều này mâu thuẫn với $u = 0$ trên đường tròn và $u(0) = 1$.
:::

::: solution exr:hodg-compute-dirichlet
1. Các sai số là $1.06 \cdot 10^{-3}$, $2.76 \cdot 10^{-4}$, $7.07 \cdot 10^{-5}$ và $1.77 \cdot 10^{-5}$, sau khoảng $45$, $184$, $712$ và $2711$ lượt quét.
2. Sai số giảm theo một thừa số gần $4$. Bước lưới giảm một nửa, và phương trình trung bình có sai số bậc bốn theo bước lưới, cộng dồn lại thành sai số bậc hai. Số lượt quét tăng theo một thừa số gần $4$.
3. Với bước lưới $s$, trung bình của $x^2 - y^2$ trên bốn điểm lân cận là $\frac{1}{4} (4x^2 + 2s^2 - 4y^2 - 2s^2) = x^2 - y^2$. Vậy hàm này là nghiệm của bài toán rời rạc. Nghiệm là duy nhất, vì giá trị lớn nhất và nhỏ nhất của hiệu hai nghiệm đạt được trên biên.
:::

::: solution exr:hodg-lean-projection
Một không gian con đóng của một không gian đầy đủ thì đầy đủ, và khi đó Mathlib tìm được phép chiếu trực giao lên $K$.

```lean
import Mathlib.Analysis.InnerProductSpace.Projection.Submodule

example {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V] [CompleteSpace V]
    (K : Submodule ℝ V) (hK : IsClosed (K : Set V)) : K ⊔ Kᗮ = ⊤ := by
  have : CompleteSpace K := hK.completeSpace_coe
  exact Submodule.sup_orthogonal_of_hasOrthogonalProjection
```
:::

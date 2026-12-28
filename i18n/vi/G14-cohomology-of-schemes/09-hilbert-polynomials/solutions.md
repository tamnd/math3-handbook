---
title: "Lời giải"
source: content/G14-cohomology-of-schemes/09-hilbert-polynomials/solutions.md
source_hash: "ccf298e9"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hpol-opening

1. Trên một đường thẳng có $m + 1$ dạng bậc $m$ theo hai biến, nên dòng số là $1, 2, 3, 4, \dots$ Một đường conic trơn là $\mathbb{P}^1$ với các dạng bậc $2m$ theo $s, t$, nên dòng số là $2m + 1$: $1, 3, 5, 7, \dots$
2. Với $m = 1$, đơn thức $st^2$ bị thiếu, nên $j = 2$. Trên $C_a$, đó là tọa độ $z = ast^2$ chia cho $a$.
3. Không có tổ hợp nào của bốn dạng chứa một hạng tử $zw^{m-1}$, nên $zw^{m-1}$ không thuộc iđêan. Do đó $z$ không phải là hàm $0$ ở gần điểm $(0 : 0 : 0 : 1)$. Bình phương của $z$ bằng $0$, nên $z$ có giá trị $0$ tại mọi điểm.
:::

::: answer chk:hpol-polynomial

1. Ta có $\frac{1}{2}z(z + 1) = \binom{z}{2} + z$. Các hệ số là $0, 1, 1$.
2. Ta có $\chi(\mathcal{O}(3 + m)) + 1 = m + 4 + 1 = m + 5$.
3. Số chiều là $1$ và bậc là $7$. Từ $1 - p_a = -3$, ta được $p_a = 4$.
:::

::: answer chk:hpol-snapper

1. Theo @eq:hpol-plane-curve với $d = 3$, đa thức này là $\chi(\mathcal{O}_X(z_1 + z_2)) = 3z_1 + 3z_2$. Với một phân thớ đường, hệ số của $z_1$ là số giao $(\mathcal{O}_X(1)) = 3$, tức là bậc. Hệ số của $z_1z_2$ là $0$, vì $2 > \dim X$.
2. Số giao là $1 \cdot 1 + 2 \cdot 3 = 7$.
3. Theo tính cộng tính, tổng của hai số là số giao ứng với $\mathcal{L}_1 \otimes \mathcal{L}_1^{-1} = \mathcal{O}_X$. Phép xoắn với $\mathcal{O}_X$ không thay đổi gì, nên đa thức Snapper không chứa $z_1$, và số giao này bằng $0$.
:::

::: answer chk:hpol-flat

1. Hai đường thẳng chéo nhau có đa thức $2m + 2$. Hai đường thẳng cắt nhau là một đường conic phẳng, có đa thức $2m + 1$. Giới hạn phẳng có đa thức $2m + 2$, nên nó có một điểm nhúng tại chỗ hai đường thẳng cắt nhau.
2. Với $a = 0$, iđêan là $(xz, yz, z^2)$. Các đơn thức nằm ngoài iđêan này là các đơn thức theo $x, y, w$ và $zw^{m-1}$, nên đa thức là $\binom{m+2}{2} + 1$. Với $a \neq 0$, ba dạng bậc hai xác định đường bậc ba xoắn, vì $a(y^3 - x^2w)$ là một tổ hợp của chúng. Đa thức khi đó là $3m + 1$. Vậy họ này không phẳng.
3. Giả thiết này cho ta số chiều của $M_m \otimes_A K$. Nhờ đó ánh xạ $A^{P(m)} \to M_m$ là một đẳng cấu sau khi lấy tích tensor với $K$, và do đó hạt nhân của nó bằng $0$.
:::

::: answer chk:hpol-initial

1. Đơn thức cao nhất là $xw$ hoặc $yz$. Hai giới hạn là hợp $V_+(xw)$ của hai mặt phẳng và hợp $V_+(yz)$ của hai mặt phẳng. Số đơn thức không chia hết cho $xw$ là $\binom{m+3}{3} - \binom{m+1}{3} = (m + 1)^2$.
2. Chỉ các dạng thuần nhất mới xác định một lược đồ con của không gian xạ ảnh. Ngoài ra, phép thay các đơn thức phải ở nguyên trong một bậc, để $R_m$ là môđun tự do có hạng hữu hạn.
3. Các số $\deg = 3$ và $p_a = 0$ trùng nhau, vì chúng đến từ các hệ số của đa thức Hilbert. Số thành phần tăng từ $1$ lên $3$.
:::

::: answer chk:hpol-bounds

1. Không. Ở đây $1 - p_a = -6$, nên $p_a = 7$, nhưng cận với $d = 5$ là $6$.
2. Với $d = 2$ và $p_a = -1$, ta được $r = 2 + 0 + 1 = 3$. Phương thức cho ta $2z + 2$, rồi $z + 2$, rồi $1$, rồi $0$, vậy có ba số hạng $1, 1, 0$. Bó iđêan của hai đường thẳng chéo nhau đã là $2$-chính quy (@ex:sfin-regularities).
3. Khi đó thớ tại $\pi(x)$ chứa phương tiếp xúc tại $x$ và có độ dài ít nhất $2$. Vậy $\mathcal{O}_{X'} \to \pi_\ast\mathcal{O}_X$ không phải là toàn ánh tại $\pi(x)$. Ảnh có thể có một điểm lùi ở đó.
:::

::: answer chk:hpol-bounded

1. Hiệu là $2$, nên $m_1 = 2$ và $m_0 = 2 + P(1) = 5$. Đường conic có chỉ số chính quy $2$: iđêan của nó được sinh bởi một dạng tuyến tính và một dạng bậc hai, và $h^1(\mathcal{O}_X(-1)) = h^1(\mathbb{P}^1, \mathcal{O}(-2)) = 1$ cho thấy $\mathcal{I}_X$ không phải là $1$-chính quy.
2. Ta dùng điều này để có siêu phẳng tránh các điểm liên kết. Ta có thể thay $k$ bằng $k(u)$, vì việc này không làm thay đổi đa thức cũng như số chiều của các nhóm đối đồng điều.
3. Ở bước cuối cùng: $h^0(\mathcal{I}(m)) \leq h^0(\mathcal{O}_{\mathbb{P}^n}(m))$. Ta cũng dùng việc $\mathcal{I}_X$ là một bó iđêan khi đồng nhất $\mathcal{J}$ với một bó iđêan, để áp dụng được giả thiết quy nạp.
:::

## Bài tập

::: solution exr:hpol-conic
Cho $X \subset \mathbb{P}^3 \times \mathbb{A}^1$ xác định bởi $z = 0$ và $y^2 = axw$. Mỗi thớ là một đường cong phẳng bậc $2$ và có đa thức $2m + 1$ (@eq:hpol-plane-curve). Vậy $X$ phẳng theo @thm:hpol-flat. Thớ ứng với $a = 0$ là đường thẳng kép, và thớ ứng với $a = 1$ là một đường conic trơn.
:::

::: solution exr:hpol-veronese
Thu hẹp của bó $\mathcal{O}(1)$ của $\mathbb{P}^5$ là $\mathcal{O}_{\mathbb{P}^2}(2)$. Vậy
$$ P(m) = \chi(\mathcal{O}_{\mathbb{P}^2}(2m)) = \binom{2m + 2}{2} = 2m^2 + 3m + 1 , $$
và bậc là $2! \cdot 2 = 4$.
:::

::: solution exr:hpol-quintic
Số chiều là $1$ và bậc là $5$. Từ $1 - p_a = -1$, ta được $p_a = 2$. Theo @eq:hpol-gotzmann-curve, $r = 5 + 6 - 2 = 9$.
:::

::: solution exr:hpol-pair
Cặp thứ nhất có iđêan $(y - tx, \ x(x - t))$ với $t \neq 0$. Vành thương $k[t, x, y]/(y - tx, x^2 - tx)$ tự do trên $k[t]$ với cơ sở $1, x$, nên họ là phẳng. Tại $t = 0$, iđêan là $(y, x^2)$. Với cặp thứ hai, ta đổi chỗ $x$ và $y$ và được $(x, y^2)$. Giới hạn ghi nhớ phương mà theo đó hai điểm chập lại với nhau.
:::

::: solution exr:hpol-segre
Theo công thức Künneth (@thm:cech-kunneth), $\chi(\mathcal{L}) = (a + 1)(b + 1)(c + 1)$. Hệ số của $z^3$ trong $\chi(\mathcal{L}^z) = (az + 1)(bz + 1)(cz + 1)$ là $abc$. Theo @prop:hpol-intersection, $(\mathcal{L}^3) = 3! \, abc = 6abc$. Với $(a, b, c) = (-1, -1, 1)$, số này là $6$. Đường cong $Z = \mathbb{P}^1 \times p \times q$ với hai điểm hữu tỉ $p, q$ có $(\mathcal{L} \cdot Z) = -1$. Vậy $\mathcal{L}$ không dồi dào (@exr:hpol-ample).
:::

::: solution exr:hpol-double
Đặt $L = V_+(x, y)$, và gọi $\mathcal{N}$ là bó iđêan của $L$ trong $X_e$. Như trong @ex:sfin-double-line, $\mathcal{N}$ là một $\mathcal{O}_L$-môđun với các phần tử sinh $x, y$ và một hệ thức duy nhất $z^ex = w^ey$:
$$ 0 \to \mathcal{O}_L(-1 - e) \xrightarrow{(z^e, -w^e)} \mathcal{O}_L(-1)^2 \to \mathcal{N} \to 0 . $$
Các dạng $z^e$ và $w^e$ không có nghiệm chung trên $L$, nên $\mathcal{N}$ là một bó khả nghịch trên $L$. Nó là hạt nhân của $\mathcal{O}_{X_e} \to \mathcal{O}_L$, nên $X_e$ không có điểm nhúng. Ta được $\chi(\mathcal{N}(m)) = 2m - (m - e) = m + e$, và $P_{X_e}(m) = (m + 1) + (m + e) = 2m + 1 + e$. Do đó $p_a(X_e) = -e$. Không có cận dưới cho $p_a$, kể cả đối với các lược đồ bậc $2$ không có điểm nhúng mà lược đồ con rút gọn của chúng là một đường thẳng.
:::

::: solution exr:hpol-lines
Cho $J \subseteq k[t][x, y, z, w]$ được sinh bởi
$$ x(x - tz) , \quad x(y - tw) , \quad y(y - tw) , \quad xw - yz . $$
Vì $y(x - tz) = x(y - tw) + t(xw - yz)$, iđêan $J$ chứa cả bốn tích của một dạng của $L$ với một dạng của $L_t$. Ở nơi $t$ khả nghịch, phần tử sinh thứ tư là một tổ hợp của các tích này. Khi đó các dạng $x, y, x - tz, y - tw$ độc lập tuyến tính, và các tích sinh ra iđêan của hai đường thẳng chéo nhau (@ex:sfin-regularities). Vậy mọi thớ trên $t \neq 0$ có đa thức $2m + 2$.

Với $t = 0$, ta được $(x^2, xy, y^2, xw - yz)$. Sau khi đổi chỗ $z$ và $w$, đây là $X_1$ của @exr:hpol-double, với cùng đa thức $2m + 2$. Theo @cor:hpol-limit, đây là giới hạn phẳng: một đường thẳng kép có $p_a = -1$. Trong @ex:flm-lines, hai đường thẳng cắt nhau tại một điểm, và giới hạn có một điểm nhúng. Ở đây toàn bộ hai đường thẳng chập lại với nhau.
:::

::: solution exr:hpol-three-limits
Iđêan thứ nhất là thớ tại $t = 0$ của $(x^2 - tx, \ xy, \ y^2 - ty)$, với các điểm $(0, 0), (t, 0), (0, t)$. Iđêan thứ hai là thớ của $(x^2 - y, \ xy - t^2x, \ y^2 - t^2y)$, với các điểm $(0, 0), (t, t^2), (-t, t^2)$. Trong cả hai trường hợp, vành thương của $k[t][x, y]$ được sinh trên $k[t]$ bởi $1, x, y$. Với $t \neq 0$, nó có ba điểm, nên hạng của nó ít nhất là $3$. Do đó $1, x, y$ là một cơ sở, họ là phẳng, và thớ với $t \neq 0$ gồm ba điểm đó. Các họ này hữu hạn trên $\mathbb{A}^1_k$, nên chúng cũng đóng trong $\mathbb{P}^2 \times \mathbb{A}^1$.

Trong giới hạn thứ nhất, bình phương của iđêan tối đại bằng $0$. Trong giới hạn thứ hai, $x^2 = y \neq 0$. Vậy hai giới hạn không đẳng cấu với nhau.
:::

::: solution exr:hpol-type-ab
Từ $0 \to \mathcal{O}(m - a, m - b) \to \mathcal{O}(m, m) \to \mathcal{O}_C(m) \to 0$, ta được
$$ P_C(m) = (m + 1)^2 - (m - a + 1)(m - b + 1) = (a + b)(m + 1) - ab . $$
Vậy $p_a(C) = 1 - (a + b) + ab = (a - 1)(b - 1)$. Với tổng $d$ cố định, tích này lớn nhất khi $\lvert a - b\rvert \leq 1$. Với $d = 2e$, ta được $(e - 1)^2$, và với $d = 2e + 1$, ta được $e(e - 1)$.
:::

::: solution exr:hpol-ample
Một lũy thừa $\mathcal{L}^e$ nào đó, $e \geq 1$, là rất dồi dào (@thm:lbd-ample), và thu hẹp của nó lên $Z$ cũng vậy. Theo tính cộng tính, $e^d(\mathcal{L}^d \cdot Z) = ((\mathcal{L}^e)^d \cdot Z)$. Theo phần 5 của @prop:hpol-intersection, đây là bậc của $Z$ trong một không gian xạ ảnh, và số này dương.
:::

::: solution exr:hpol-from-point
Ta chọn các tọa độ với $x = (0 : \dots : 0 : 1)$. Vành địa phương tại $x$ là chính quy có số chiều $1$, nên bó iđêan $\mathcal{I}$ của $x$ trong $X$ là khả nghịch. Các lát cắt $x_0, \dots, x_{n-1}$ của $\mathcal{O}_X(1)$ triệt tiêu tại $x$. Vậy chúng là các lát cắt của $\mathcal{M} = \mathcal{I} \otimes \mathcal{O}_X(1)$. Chúng sinh ra $\mathcal{M}$: tại $x$, các hàm $x_i/x_n$ sinh ra iđêan tối đại, và ngoài $x$, chúng không có nghiệm chung. Điều này cho ta $\pi$ với $\pi^\ast\mathcal{O}(1) = \mathcal{M}$. Cấu xạ $\pi$ không phải là cấu xạ hằng, vì $X$ không phải là một đường thẳng. Vậy $\pi : X \to X'$ hữu hạn (@lem:rrcv-finite), và @prop:rrcv-pullback cho ta
$$ d - 1 = \deg\mathcal{M} = \deg\pi \cdot \deg X' . $$
Với một đường conic, ta có $1 = 1 \cdot 1$: đường conic được đưa đến một đường thẳng bởi một cấu xạ bậc $1$. Với đường bậc ba xoắn, ta có $2 = \deg\pi \cdot \deg X'$. Nếu $X'$ là một đường thẳng thì $X$ sẽ nằm trong một mặt phẳng. Vậy $X'$ là một đường conic và $\deg\pi = 1$.
:::

::: solution exr:hpol-table
Các con số đến từ các hàm `Of`, `Start` và `Gotzmann`, và phần kiểm thử của gói kiểm tra các con số này.

| $n$ | Iđêan | Đa thức | Số $m$ đầu tiên | Số Gotzmann |
|---|---|---|---|---|
| $3$ | $(x, y)$ | $m + 1$ | $0$ | $1$ |
| $3$ | $(xz, xw, yz, yw)$ | $2m + 2$ | $1$ | $3$ |
| $3$ | $(xz, xw, yw)$ | $3m + 1$ | $0$ | $4$ |
| $3$ | $(x^2, xy, y^2)$ | $3m + 1$ | $0$ | $4$ |
| $3$ | $(x, y^4)$ | $4m - 2$ | $2$ | $4$ |
| $3$ | $(x^2, y^2)$ | $4m$ | $1$ | $6$ |
| $3$ | $(xy)$ | $(m + 1)^2$ | $0$ | $2$ |
| $2$ | $(xy, xz, yz)$ | $3$ | $1$ | $3$ |
| $2$ | $(x^2, xy)$ | $m + 2$ | $1$ | $2$ |
| $2$ | $(x^2, xy, xz)$ | $m + 1$ | $2$ | $1$ |

Chỉ iđêan cuối cùng có số $m$ đầu tiên lớn hơn số Gotzmann trừ $1$. Điều này không mâu thuẫn với @thm:hpol-gotzmann. Iđêan này không bão hòa: sự bão hòa của nó là $(x)$, iđêan của một đường thẳng, và chính $x$ bị thiếu ở bậc $1$. Định lý nói về $\mathcal{I}_X$ và iđêan bão hòa.
:::

::: solution exr:hpol-surface
Giả sử $P_X = m^2 + 1$. Một trường lớn hơn không làm thay đổi gì, nên ta giả sử $k$ vô hạn. Gọi $H$ là một siêu phẳng tránh các điểm liên kết của $X$, và đặt $Y = X \cap H$. Như trong @eq:hpol-cut, ta được
$$ P_Y(m) = (m^2 + 1) - ((m - 1)^2 + 1) = 2m - 1 . $$
Cho $h$ là một dạng tuyến tính tránh các điểm liên kết của $Y$. Khi đó $\Gamma = Y \cap V_+(h)$ có đa thức $2$, nên nó có độ dài $2$. Iđêan $I_Y$ bão hòa, nên $h$ không phải là ước của không trên $S/I_Y$. Vành $S/(I_Y + hS)$ có một toàn ánh lên $S/I_\Gamma$. Do đó
$$ H_Y(m) - H_Y(m - 1) \geq H_\Gamma(m) . $$
Ở đây $H_\Gamma(0) = 1$. Nếu $H_\Gamma(1) = 1$ thì có $n$ dạng tuyến tính độc lập triệt tiêu trên $\Gamma$, và $\Gamma$ được chứa trong một điểm rút gọn. Điều này mâu thuẫn với độ dài $2$. Vậy $H_\Gamma(1) \geq 2$. Trường $k$ vô hạn, nên có một dạng tuyến tính tránh các điểm của $\Gamma$. Dạng này không phải là ước của không trên $S/I_\Gamma$, nên $H_\Gamma(m) \leq H_\Gamma(m + 1)$. Do đó $H_\Gamma(m) \geq 2$ với $m \geq 1$. Cộng lại, ta được $H_Y(m) \geq 2m + 1$. Với $m$ đủ lớn, điều này mâu thuẫn với $H_Y(m) = 2m - 1$.
:::

::: solution exr:hpol-nonreduced
Đặt $M_m = H^0(\mathcal{F}(m))$. Theo @lem:hpol-fibre-sections, $\dim_\kappa M_m \otimes_A \kappa = P_0(m)$ với $m$ đủ lớn. Bổ đề Nakayama cho ta một toàn ánh $A^{P_0(m)} \to M_m$. Vậy độ dài của $M_m$ nhiều nhất là $\ell P_0(m)$, và có đẳng thức khi và chỉ khi ánh xạ này là một đẳng cấu, tức là khi và chỉ khi $M_m$ tự do.

Nếu $M_m$ tự do với mọi $m$ đủ lớn thì $\mathcal{F}$ phẳng theo bước cuối cùng trong chứng minh của @thm:hpol-flat, và bước này dùng được cho mọi vành Noether $A$. Đảo lại, giả sử $\mathcal{F}$ phẳng. Với $m$ đủ lớn, mọi $H^i(\mathcal{F}(m))$ với $i > 0$ bằng $0$, và phức Čech cho ta một dãy khớp
$$ 0 \to M_m \to C^0 \to C^1 \to \dots \to C^n \to 0 $$
với các môđun phẳng $C^i$. Hạt nhân của một toàn ánh từ một môđun phẳng lên một môđun phẳng là phẳng. Đi từ phải sang trái, ta thấy $M_m$ phẳng. Một môđun phẳng hữu hạn sinh trên một vành Noether địa phương là tự do (@thm:flt-local-free).
:::

::: solution exr:hpol-points
Cho $h$ là một dạng tuyến tính tránh $\Gamma$, đặt $R = S/I_\Gamma$ và $B = R/hR$. Khi đó $h$ không phải là ước của không trên $R$, và $\dim_k B_m = H_\Gamma(m) - H_\Gamma(m - 1)$. Vành $B$ được sinh ở bậc $1$. Vậy nếu $B_m = 0$ thì $B_{m+1} = 0$, và cứ như thế. Do đó $H_\Gamma$ tăng nghiêm ngặt cho đến khi không đổi, và giá trị không đổi này là $r$.

Với $m \geq 0$ và $i \geq 2$, các nhóm $H^i(\mathcal{I}_\Gamma(m - i))$ bằng $0$, có lẽ chỉ trừ nhóm $H^n(\mathcal{O}_{\mathbb{P}^n}(m - n))$, nhưng nhóm này cũng bằng $0$ với $m \geq 0$. Với $n = 1$, lược đồ $\Gamma$ nằm trên một đường thẳng, và $\mathcal{I}_\Gamma = \mathcal{O}(-r)$ có chỉ số chính quy $r$. Giả sử $n \geq 2$. Khi đó với $m \geq 1$, bó $\mathcal{I}_\Gamma$ là $m$-chính quy khi và chỉ khi $H^1(\mathcal{I}_\Gamma(m - 1)) = 0$, tức là khi và chỉ khi $H_\Gamma(m - 1) = r$. Từ $H_\Gamma(0) = 1$, ta được $H_\Gamma(r - 1) = r$, nên $\mathcal{I}_\Gamma$ là $r$-chính quy.

Nếu $\Gamma$ nằm trên một đường thẳng thì $H_\Gamma(m) \leq m + 1$, nên $H_\Gamma(r - 2) < r$. Nếu $\Gamma$ không nằm trên một đường thẳng thì có nhiều nhất $n - 2$ dạng tuyến tính độc lập triệt tiêu trên $\Gamma$. Vậy $H_\Gamma(1) \geq 3$, và $H_\Gamma(m) \geq \min(m + 2, r)$ với $m \geq 1$. Với $m = r - 2 \geq 1$, điều này cho ta $H_\Gamma(r - 2) = r$, và $\mathcal{I}_\Gamma$ là $(r - 1)$-chính quy.
:::

::: solution exr:hpol-genus-equality
Với $n \leq 2$, không có gì phải chứng minh. Với $n \geq 3$, mọi phép chiếu trong chứng minh của @thm:hpol-genus-bound đều có $c = 0$. Vậy hợp thành của chúng là một đẳng cấu $\pi : X \to X'$ lên một đường cong phẳng bậc $d$ với $\pi^\ast\mathcal{O}_{X'}(1) = \mathcal{O}_X(1)$. Dãy $0 \to \mathcal{O}_{\mathbb{P}^2}(1 - d) \to \mathcal{O}_{\mathbb{P}^2}(1) \to \mathcal{O}_{X'}(1) \to 0$ với $d \geq 2$ cho ta $h^0(\mathcal{O}_X(1)) = h^0(\mathcal{O}_{X'}(1)) = 3$. Vậy có ít nhất $n + 1 - 3 = n - 2$ dạng tuyến tính độc lập của $\mathbb{P}^n$ triệt tiêu trên $X$. Do đó $X$ nằm trong một mặt phẳng.
:::

::: solution exr:hpol-castelnuovo
Đặt $\Gamma = X \cap H$.

*Bước 1: $H_\Gamma(l) \geq \min(d, 2l + 1)$.* Chọn $s = \min(d, 2l + 1)$ điểm trong số các điểm này. Gọi $p$ là một trong $s$ điểm đó. Có $s - 1 \leq 2l$ điểm còn lại, và chúng nằm trên $l$ đường thẳng của $H$ không chứa $p$, vì ta có thể ghép chúng thành từng cặp và không có ba điểm nào thẳng hàng. Tích của $l$ dạng tuyến tính xác định các đường thẳng này bằng $0$ tại $s - 1$ điểm còn lại, nhưng khác $0$ tại $p$. Vậy các dạng bậc $l$ nhận các giá trị tùy ý tại $s$ điểm.

*Bước 2.* Vành $S/I_X$ là một miền nguyên, và dạng của $H$ khác $0$ trong vành này. Như trong @exr:hpol-surface, ta được $H_X(l) - H_X(l - 1) \geq H_\Gamma(l)$.

*Bước 3.* Với $m$ đủ lớn, ta có $dm + 1 - p_a(X) = H_X(m) \geq \sum_{l=0}^{m}\min(d, 2l + 1)$. Do đó
$$ p_a(X) \leq 1 - d + \sum_{l \geq 0}\max(d - 2l - 1, 0) . $$
Với $d = 2e$, tổng là $(2e - 1) + (2e - 3) + \dots + 1 = e^2$, và cận là $e^2 - 2e + 1 = (e - 1)^2$. Với $d = 2e + 1$, tổng là $2e + (2e - 2) + \dots + 2 = e(e + 1)$, và cận là $e(e + 1) - 2e = e(e - 1)$.

*Đẳng thức.* Theo @exr:hpol-type-ab, một đường cong kiểu $(e, e)$ có $p_a = (e - 1)^2$, và một đường cong kiểu $(e, e + 1)$ có $p_a = (e - 1)e$. Các đường cong nguyên thuộc mỗi kiểu $(a, b)$ với $a, b \geq 1$ đều tồn tại. Theo các tọa độ afin $u, v$ của hai nhân tử, ta lấy bao đóng của $u + (u^a - 1)v^b = 0$. Đa thức này bất khả quy theo tiêu chuẩn Eisenstein cho phần tử nguyên tố $u$ của $k[u]$, và nó có bậc $a$ theo $u$ và bậc $b$ theo $v$.

Trong đặc số $0$, với mỗi đường cong nguyên không nằm trong mặt phẳng nào, có một mặt phẳng $H$ như trong giả thiết. Điều này cần một lập luận về các mặt phẳng tổng quát mà ta không trình bày. Petrakiev [@petrakiev2008, Mục 2.1] phát biểu cận này trong mọi $\mathbb{P}^n$ và phác thảo chứng minh.
:::

::: solution exr:hpol-lean
Ba giá trị tại $0, 1, 2$ xác định đa thức: với $q(x) = ax^2 + bx + c$, ta có $q(x) = q(0) + (q(1) - q(0))x + (q(2) - 2q(1) + q(0))\binom{x}{2}$. Chiến thuật cuối cùng kiểm tra đồng nhất thức này như một tổ hợp tuyến tính của ba phương trình.

```lean
import Mathlib.Data.Rat.Defs
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp

theorem exists_int_coefficients (a b c : ℚ)
    (h : ∀ n : ℕ, ∃ z : ℤ, a * (n : ℚ) ^ 2 + b * n + c = z) :
    ∃ u v w : ℤ, ∀ x : ℚ, a * x ^ 2 + b * x + c = u + v * x + w * (x * (x - 1) / 2) := by
  obtain ⟨z₀, h₀⟩ := h 0
  obtain ⟨z₁, h₁⟩ := h 1
  obtain ⟨z₂, h₂⟩ := h 2
  refine ⟨z₀, z₁ - z₀, z₂ - 2 * z₁ + z₀, fun x => ?_⟩
  push_cast at h₀ h₁ h₂ ⊢
  linear_combination (1 - x + x * (x - 1) / 2) * h₀ + (x - x * (x - 1)) * h₁
    + x * (x - 1) / 2 * h₂
```
:::

---
title: "Lời giải"
source: content/G6-riemann-surfaces/05-divisors-line-bundles/solutions.md
source_hash: "76a9234a"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:divl-examples
1. Ước là $2 [0] - [1] - \infty$, theo @eq:divl-rational-divisor. Hàm $(z - i)^2/z$ có ước $2 [i] - [0] - \infty$.
2. Ta có $\operatorname{div}(1/x) = 2 \infty - P_+ - P_-$, và $\operatorname{div}(x^2/y) = 2 P_+ + 2 P_- - Q_0 - \dots - Q_4 + \infty$, vì $x^2/y$ có cấp $-4 + 5 = 1$ tại $\infty$.
3. Ta có $\operatorname{div} x + \operatorname{div}(dx/y) = P_+ + P_- - 2 \infty + 2 \infty = P_+ + P_-$.
:::

::: answer chk:divl-divisors
1. Ta có $\deg D = 2 - 3 + 1 = 0$, và $f = (z - 1)^2/z^3$ có cấp $3 - 2 = 1$ tại $\infty$.
2. Theo @prop:divl-torus-classes, điều này đúng khi và chỉ khi $4a = 0$ trong $\mathbb{C}/\Lambda$. Các nghiệm là $a = \frac{1}{4} (m \omega_1 + n \omega_2)$ với $0 \leq m, n \leq 3$, nên có $16$ nghiệm.
3. Ta có $\operatorname{div}(x - 1) = 2 Q_0 - 2 \infty$, vì $x - 1$ có một không điểm kép tại $Q_0$ và có cực điểm của $x$ tại $\infty$. Nếu $Q_0 \sim \infty$ thì $X$ sẽ song chỉnh hình với $\mathbb{P}^1$, nhưng giống của nó là $2$.
:::

::: answer chk:divl-spaces
1. Cơ sở của $L(2 [0])$ là $1, 1/z, 1/z^2$. Một hàm trong $L(\infty - [1])$ là một đa thức bậc không quá $1$ có một không điểm tại $1$, nên $z - 1$ là một cơ sở.
2. Hàm đó là $1/(\wp - \wp(a))$. Theo @eq:divl-wp, ước của nó là $2 [0] - [a] - [-a]$, nên nó nằm trong không gian. Ước $[a] + [-a] - 2 [0]$ là ước chính, nên số chiều bằng $1$.
3. Các hàm trong $L(2 \infty)$ có dạng $\alpha + \beta x$. Giá trị tại $P_+$ là $\alpha$, nên $L(2 \infty - P_+)$ có cơ sở $x$. Vì $x$ cũng triệt tiêu tại $P_-$, nên $L(2 \infty - P_+ - P_-)$ là cùng không gian đó. Cả hai số chiều đều bằng $1$.
:::

::: answer chk:divl-bundles
1. Ta có $f_0 = z - 1$ trên $U_0$ và $f_1 = 1$ trên $U_1$, nên $g_{10} = 1/(z - 1)$. Hàm $f = 1/(z - 1)$ có $\operatorname{div} f + [1] = \infty$.
2. Các bản đồ $z$ của $\mathbb{C}/\Lambda$ sai khác nhau các hằng số, nên mọi $dz_j/dz_i$ đều bằng $1$. Hơn nữa $dz$ là một lát cắt không có không điểm và cực điểm, nên $K = 0$.
3. Ta có $t = f s$ với một hàm phân hình $f$, thương của các tọa độ. Vậy $\operatorname{div} t - \operatorname{div} s = \operatorname{div} f$.
:::

::: answer chk:divl-degree
1. Hằng số $\lambda_1 = 1/5$ trong @eq:divl-isomorphic biến nó thành $z^3$, chính là @eq:divl-on với $n = -3$. Bậc bằng $-3$.
2. Ước của $s$ là ước hữu hiệu bậc $0$, nên nó bằng $0$. Theo phần 2 của @thm:divl-bundle-divisor, $L \cong O(0)$, phân thớ tầm thường.
3. Các bản đồ $z$ có các hàm chuyển bằng $1$, nên $h = 1$ trong mọi bản đồ thỏa mãn @eq:divl-metric, và $|dz|^2 = 1$. Độ cong là $\bar{\partial} \partial \log 1 = 0$, phù hợp với bậc $0$.
:::

::: answer chk:divl-linear-systems
1. Không gian $L(2 \infty)$ gồm các đa thức $a + b z + c z^2$, nên $|2 \infty|$ là một mặt phẳng xạ ảnh với các tọa độ $(a : b : c)$. Các phần tử của nó là các cặp điểm của $\mathbb{P}^1$. Đa thức $z$ cho $\operatorname{div} z + 2 \infty = [0] + \infty$.
2. Một ước hữu hiệu bậc $0$ thì bằng $0$, và $0 \sim [p] - [q]$ sẽ có nghĩa là $p = q$ theo @prop:divl-torus-classes.
3. Tiếp tuyến có ước $3 [a]$, nên $3a = 0$. Có $9$ điểm như vậy, $a = \frac{1}{3} (m \omega_1 + n \omega_2)$ với $0 \leq m, n \leq 2$, và $a = 0$ là một trong số đó. Ngược lại, nếu $3a = 0$ thì $3 [a] \sim 3 [0]$, nên có một đường thẳng có ước $3 [a]$.
:::

## Bài tập

::: solution exr:divl-rational
1. Ta có $f = (z - 1)(z + 1)/z$, nên $\operatorname{div} f = [1] + [-1] - [0] - \infty$, có bậc $0$.
2. Ta có $df = (1 + z^{-2}) \, dz = \frac{z^2 + 1}{z^2} \, dz$. Nó có các không điểm đơn tại $\pm i$ và một cực điểm kép tại $0$. Tại $\infty$ hàm $f$ có một cực điểm đơn, nên $df$ có một cực điểm kép theo @eq:sdf-order-df. Vậy $\operatorname{div}(df) = [i] + [-i] - 2 [0] - 2 \infty$, có bậc $-2$.
:::

::: solution exr:divl-equivalence
1. Theo @eq:divl-div-product và $\operatorname{div} 1 = 0$, các ước chính lập thành một nhóm con của $\operatorname{Div}(X)$. Quan hệ $\sim$ là quan hệ đồng dư theo nhóm con này. Cụ thể, $D - D = \operatorname{div} 1$. Nếu $D - E = \operatorname{div} f$ thì $E - D = \operatorname{div}(1/f)$. Nếu thêm $E - F = \operatorname{div} g$ thì $D - F = \operatorname{div}(fg)$. Nếu $D - D' = \operatorname{div} f$ và $E - E' = \operatorname{div} g$ thì $(D + E) - (D' + E') = \operatorname{div}(fg)$.
2. Mọi hệ số đều lớn hơn hoặc bằng $0$ và tổng của chúng bằng $0$, nên mỗi hệ số đều bằng $0$.
:::

::: solution exr:divl-sphere-space
1. Cơ sở là $1, z, z^2$, và $l(D) = 3 = 2 + 1$.
2. Theo phép phân tích thành phân thức đơn giản, một hàm có nhiều nhất các cực điểm đơn tại $0$ và $1$ và không có cực điểm tại $\infty$ có dạng $a + b/z + c/(z - 1)$. Cơ sở là $1, 1/z, 1/(z - 1)$, và $l(D) = 3 = 2 + 1$.
3. Đây là các đa thức bậc không quá $3$ chia hết cho $(z - 1)^2$. Cơ sở là $(z - 1)^2, z (z - 1)^2$, và $l(D) = 2 = 1 + 1$.
:::

::: solution exr:divl-base-points
Điểm $\infty$ là một điểm cơ sở của $|n \infty|$ khi và chỉ khi $l((n - 1) \infty) = l(n \infty)$. Với $n = 0$ ta có $l(- \infty) = 0$ và $l(0) = 1$, nên nó không là điểm cơ sở. Theo @eq:divl-genus-two-dimensions, các giá trị với $n = 0, \dots, 6$ là $1, 1, 2, 2, 3, 4, 5$. Giá trị không đổi khi $n = 1$ và $n = 3$. Vậy $\infty$ là một điểm cơ sở với $n = 1$ và $n = 3$, và không là điểm cơ sở với $n = 0, 2, 4, 5, 6$. Hằng số $1 \in L(n \infty)$ cho ước $n \infty \in |n \infty|$, ước này không chứa điểm $p \neq \infty$ nào. Vậy không có $p$ nào như vậy là điểm cơ sở.
:::

::: solution exr:divl-sphere-bundle
1. Trên $U_0$, hàm $z (z - 1)$ có các không điểm đơn tại $0$ và $1$ và không có không điểm nào khác. Trên $U_1$, hàm $1 - w = (z - 1)/z$ chỉnh hình, có một không điểm đơn tại $w = 1$, tức là tại $z = 1$, và không có không điểm nào khác. Vậy cả hai đều là phương trình địa phương của $[0] + [1]$. Hàm chuyển là $g_{10} = f_1/f_0 = \frac{z - 1}{z} \cdot \frac{1}{z (z - 1)} = z^{-2}$, chính là @eq:divl-on với $n = 2$.
2. Ở đây $s_1 = w^2 s_0(1/w)$. Với $s_0 = z^2 + 1$, nó bằng $1 + w^2$, có giá trị $1$ tại $\infty$, nên ước là $[i] + [-i]$. Với $s_0 = z$, nó bằng $w$, nên ước là $[0] + \infty$. Với $s_0 = 1$, nó bằng $w^2$, nên ước là $2 \infty$. Tất cả đều có bậc $2$.
:::

::: solution exr:divl-torsion
1. Ta có $(y - i)(y + i) = y^2 + 1 = x^5$. Tại $P_+$, thừa số $y + i$ có giá trị $2i$, và $x$ là một bản đồ, nên $y - i$ có cấp $5$. Một không điểm của $y - i$ có $x = 0$ và $y = i$, nên không có không điểm nào khác. Cực điểm tại $\infty$ là cực điểm của $y$, có cấp $5$.
2. Theo phần 1, năm lần lớp đó bằng $0$. Vậy cấp của nó là $1$ hoặc $5$. Nếu cấp bằng $1$ thì $P_+ \sim \infty$, và $X$ sẽ song chỉnh hình với $\mathbb{P}^1$. Nhưng $X$ có giống $2$.
3. Hàm $x - 1$ có một không điểm kép tại $Q_0$, nên $\operatorname{div}(x - 1) = 2 Q_0 - 2 \infty$. Từ $2y \, dy = 5x^4 \, dx$ ta thấy: tại nơi $y \neq 0$, $x$ là một bản đồ và $dy = \frac{5 x^4}{2y} \, dx$ có các không điểm cấp $4$ tại $P_+$ và $P_-$. Tại $Q_k$, hàm $y$ là một bản đồ, nên $dy$ có cấp $0$. Tại $\infty$, cấp bằng $-5 - 1 = -6$. Vậy $\operatorname{div}(dy) = 4 P_+ + 4 P_- - 6 \infty$, có bậc $2 = 2g - 2$.
:::

::: solution exr:divl-degree-zero
1. Nếu $f \in L(D)$ khác $0$ thì $\operatorname{div} f + D$ là ước hữu hiệu bậc $0$, nên nó bằng $0$ theo @exr:divl-equivalence, và $D = \operatorname{div}(1/f)$ là ước chính. Vậy $l(D) = 0$ nếu $D$ không là ước chính. Nếu $D$ là ước chính thì $D \sim 0$ và $l(D) = l(0) = 1$.
2. Bậc của $K$ là $2g - 2 = 0$. Theo @prop:divl-canonical-bundle, $\dim \Omega(X) = l(K)$. Theo phần 1, số này bằng $1$ nếu $K$ là ước chính và bằng $0$ trong trường hợp ngược lại. Nếu $\omega \in \Omega(X)$ khác $0$ thì $\operatorname{div} \omega$ là ước hữu hiệu bậc $0$, nên nó bằng $0$, và $\omega$ không có không điểm.
:::

::: solution exr:divl-tensor
1. Lấy một phủ với các phương trình địa phương $f_i$ của $D$ và $e_i$ của $E$ trên cùng các tập $U_i$. Khi đó $f_i e_i$ là một phương trình địa phương của $D + E$. Hàm chuyển của $O(D + E)$ là $f_i e_i/(f_j e_j)$, tích của $f_i/f_j$ và $e_i/e_j$, và đây chính là hàm chuyển của $O(D) \otimes O(E)$.
2. Các lát cắt $f f_i$ và $g e_i$ có tích là $f g \, f_i e_i$. Vậy ánh xạ là $(f, g) \mapsto fg$. Với $D = - \infty$ và $E = \infty$ trên $\mathbb{P}^1$, ta có $L(D) = 0$, nên mọi tích đều bằng $0$, nhưng $L(D + E) = L(0) = \mathbb{C}$.
:::

::: solution exr:divl-torus-functions
1. Theo phần 3 của @thm:divl-dimension-bound, $l(n [0])$ bằng $l((n - 1) [0])$ hoặc lớn hơn một đơn vị. Nó lớn hơn một đơn vị khi và chỉ khi có một hàm có cực điểm cấp $n$ tại $[0]$ và không có cực điểm nào khác. Ta có $l(0) = 1$. Với $n = 1$, không có hàm nào như vậy (@cor:ell-no-order-one). Với $n = 2, 3, 4$, các hàm $\wp$, $\wp'$ và $\wp^2$ là các ví dụ. Vậy các giá trị với $n = 0, \dots, 4$ là $1, 1, 2, 3, 4$.
2. Lấy đạo hàm $\wp'^2 = 4 \wp^3 - g_2 \wp - g_3$ và chia cho $2 \wp'$. Ta được $\wp'' = 6 \wp^2 - \frac{g_2}{2}$. Vậy $\wp^2 = \frac{1}{6} \wp'' + \frac{g_2}{12}$.
3. Lấy
$$ f(z) = \det \begin{pmatrix} 1 & \wp(z) & \wp'(z) \\ 1 & \wp(a) & \wp'(a) \\ 1 & \wp(b) & \wp'(b) \end{pmatrix} . $$
Hàm này nằm trong $L(3 [0])$ và triệt tiêu tại $a$ và $b$, nơi hai hàng bằng nhau. Hệ số của $\wp'$ là $\wp(b) - \wp(a)$, khác $0$ vì $b \neq \pm a$. Vậy $f$ có một cực điểm cấp $3$, và $\operatorname{div} f = [a] + [b] + [c] - 3 [0]$ với $a + b + c = 0$ theo @prop:divl-torus-classes. Nếu $c$ bằng $a$ hoặc $b$ thì không điểm đó là không điểm kép.
:::

::: solution exr:divl-degree-two
1. Một ước hữu hiệu bậc $2$ có dạng $[p] + [q]$. Theo @prop:divl-torus-classes, nó tương đương với $D$ khi và chỉ khi $p + q = S(D)$.
2. Theo @prop:divl-torus-spaces, $l(D) = 2$, và $l(D - p) = 1$ với mỗi $p$, vì $D - p$ có bậc $1$. Vậy $|D|$ không có điểm cơ sở theo @eq:divl-base-point-free. Cho $f_0, f_1$ là một cơ sở của $L(D)$. Các ước $E_0 = \operatorname{div} f_0 + D$ và $E_1 = \operatorname{div} f_1 + D$ không có điểm chung, vì một điểm chung sẽ là một điểm cơ sở: một tổ hợp $a_0 f_0 + a_1 f_1$ sẽ nằm trong $L(D - p)$ với mọi $a_0, a_1$. Hàm $f_0/f_1$ có ước $E_0 - E_1$, nên nó có hai không điểm. Bậc của nó bằng $2$, và sai khác thứ tự các tọa độ, nó chính là $\varphi_D$.
3. Theo @thm:divl-linear-system-map, thớ phía trên một điểm của $\mathbb{P}^1$ là một ước $[p] + [q]$ trong $|D|$. Điểm $p$ là một điểm phân nhánh khi và chỉ khi $q = p$, tức là $2p = S(D)$. Phương trình này có bốn nghiệm trong $\mathbb{C}/\Lambda$, sai khác nhau các nửa chu kỳ.
:::

::: solution exr:divl-dimension-equality
Chọn một điểm $p$, và đặt $E = D - (d - 1) p$, một ước bậc $1$. Theo phần 3 của @thm:divl-dimension-bound, mỗi bước làm giảm số chiều nhiều nhất $1$, nên $l(E) \geq d + 1 - (d - 1) = 2$. Cho $f_0, f_1 \in L(E)$ độc lập tuyến tính. Các ước $\operatorname{div} f_j + E$ là ước hữu hiệu bậc $1$, nên chúng là các điểm $q_0$ và $q_1$. Hai điểm này khác nhau, vì $f_0$ và $f_1$ không tỉ lệ (@thm:divl-principal-degree). Hàm $f_0/f_1$ có ước $q_0 - q_1$. Vậy nó có đúng một cực điểm, cấp $1$, và $X$ song chỉnh hình với $\mathbb{P}^1$ theo @cor:brc-simple-pole.
:::

::: solution exr:divl-trivial-bundle
1. Một đẳng cấu từ phân thớ tầm thường vào $L$ mang lát cắt $1$ thành một lát cắt chỉnh hình không có không điểm. Ngược lại, cho $s$ là một lát cắt như vậy với các tọa độ $s_i$. Khi đó $g_{ij} = s_i s_j^{-1}$, chính là @eq:divl-isomorphic với $\lambda_i = s_i$ và các hàm chuyển tầm thường $1$. Vậy $L$ tầm thường.
2. Nếu $L$ tầm thường thì $L^{-1}$ cũng vậy, và cả hai đều có lát cắt $1$. Ngược lại, cho $s$ và $t$ là các lát cắt chỉnh hình khác không của $L$ và $L^{-1}$. Khi đó $s_i t_i = (g_{ij} s_j)(g_{ij}^{-1} t_j) = s_j t_j$, nên các tích này tạo thành một hàm chỉnh hình trên $X$. Hàm đó là hằng theo @thm:rsurf-compact-constant. Nó khác $0$, vì $s$ và $t$ có hữu hạn không điểm. Vậy $s$ không có không điểm, và ta áp dụng phần 1.
3. Một đẳng cấu từ $L$ vào chính nó được cho bởi các hàm chỉnh hình $\lambda_i$ không có không điểm với $g_{ij} = \lambda_i g_{ij} \lambda_j^{-1}$. Vậy $\lambda_i = \lambda_j$ trên các phần giao. Chúng tạo thành một hàm chỉnh hình trên $X$, và hàm này là hằng.
:::

::: solution exr:divl-canonical-metric
1. Từ $dw = - dz/z^2$ ta được $|dw|^2 = |z|^{-4} (1 + |z|^2)^2 = (1 + |z|^{-2})^2 = (1 + |w|^2)^2$. Biểu thức này trơn và dương tại $w = 0$.
2. Trong khung $dz$, mêtric là $h = (1 + |z|^2)^2$, nên $\log h = -2 \log h_0$ với $h_0$ của @prop:divl-fubini-study. Độ cong bằng $-2$ lần độ cong của $h_0$, nên tích phân bằng $-2 = 2 \cdot 0 - 2$.
3. Dạng $\alpha = \partial \log h_0 = - \bar{z} \, dz/(1 + |z|^2)$ trơn trên đĩa, và $d \alpha = \Theta$. Trên $|z| = R$ ta có $\bar{z} \, dz = R^2 \, dz/z$. Vậy
$$ \int_{|z| < R} \Theta = \oint_{|z| = R} \alpha = - \frac{R^2}{1 + R^2} \, 2 \pi i , \qquad \frac{i}{2 \pi} \int_{|z| < R} \Theta = \frac{R^2}{1 + R^2} . $$
:::

::: solution exr:divl-quartic
1. Các hàm này có cực điểm cấp $0, 2, 3, 4$ tại $[0]$ và không có cực điểm nào khác. Vậy chúng nằm trong $L(4 [0])$ và độc lập tuyến tính, và $l(4 [0]) = 4$ theo @prop:divl-torus-spaces.
2. Gần $0$, ta chia cho $\wp^2$. Ánh xạ có dạng $(1/\wp^2 : 1/\wp : \wp'/\wp^2 : 1)$, nên $\varphi(0) = (0 : 0 : 0 : 1)$. Tọa độ $\wp'/\wp^2 = -2z + \cdots$ có đạo hàm khác không tại $0$. Ngoài $[0]$, tọa độ đầu tiên bằng $1$, nên giá trị $\varphi(0)$ chỉ đạt được tại $0$. Ở đó, theo @prop:ell-torus-curve, các tọa độ $\wp$ và $\wp'$ tách các điểm, và một trong hai hàm $\wp'$, $\wp''$ khác $0$, như trong chứng minh của @prop:divl-torus-cubic. Vậy $\varphi$ là một phép nhúng.
3. Ảnh thỏa mãn cả hai phương trình theo @thm:ell-differential-equation. Ngược lại, cho $(X_0 : X_1 : X_2 : X_3)$ thỏa mãn chúng. Nếu $X_0 = 0$ thì $X_1 = 0$, rồi $X_2 = 0$, và điểm đó là $\varphi(0)$. Nếu $X_0 = 1$ thì $X_3 = X_1^2$ và $X_2^2 = 4 X_1^3 - g_2 X_1 - g_3$. Theo @prop:ell-torus-curve, có một $z \notin \Lambda$ với $\wp(z) = X_1$ và $\wp'(z) = X_2$.
:::

::: solution exr:divl-dedekind-weber
Ta dùng hai sự kiện. Nếu $v(a) < v(b)$ thì $v(a + b) = v(a)$, vì nếu không thì $v(a) \geq \min(v(a + b), v(-b)) > v(a)$. Và theo @prop:divl-hyperelliptic-basis, $\mathbb{C}[x, y]$ là vành các hàm trong $M$ không có cực điểm ngoài $\infty$. Mỗi $f \in M$ là một thương $q_1/q_2$ của các hàm như vậy với $q_2 \neq 0$. Thật vậy, một đa thức $q_2$ theo $x$ có các không điểm cấp cao tại các cực điểm hữu hạn của $f$ sẽ khử các cực điểm đó.

1. Từ $2 v(y) = v(h(x)) \geq 0$ ta được $v(y) \geq 0$. Vậy $v \geq 0$ trên các phần tử khác không của $\mathbb{C}[x, y]$. Giả sử $v(x - a) = 0$ với mọi $a \in \mathbb{C}$. Khi đó $v = 0$ trên các đa thức khác không theo $x$, do đó trên $\mathbb{C}(x)$, và $v(y) = 0$. Mỗi $f \in M$ có dạng $a + b y$ với $a, b \in \mathbb{C}(x)$, nên $v(f) \geq 0$ với mọi $f \neq 0$. Áp dụng cho $1/f$, ta cũng có $v(f) \leq 0$. Điều này mâu thuẫn với việc $v$ là toàn ánh. Vậy có một $a$ với $v(x - a) > 0$. Đặt $b^2 = h(a)$. Khi đó $(y - b)(y + b) = h(x) - h(a)$ là một bội của $x - a$, nên $v(y - b) > 0$ hoặc $v(y + b) > 0$. Chọn dấu của $b$ sao cho $v(y - b) > 0$, và đặt $P = (a, b)$. Mỗi $q \in \mathbb{C}[x, y]$ có dạng $q(P) + (x - a) q' + (y - b) q''$ với $q', q'' \in \mathbb{C}[x, y]$. Vậy $v(q) = 0$ nếu $q(P) \neq 0$, và $q \in I$ nếu $q(P) = 0$.
2. Viết $f = q_1/q_2$ như trên. Vì $\operatorname{ord}_P f = 0$, các hàm $q_1$ và $q_2$ có cùng cấp $m \geq 0$ tại $P$. Đặt $r = (y + b)/(x - a)$. Nếu $b \neq 0$ thì $r$ có cấp $-1$ tại $P$, và nó không có cực điểm tại $(a, -b)$, nơi $y + b$ triệt tiêu và $x - a$ có một không điểm đơn. Nếu $b = 0$ thì $r$ có cấp $1 - 2 = -1$ tại $P$. Trong cả hai trường hợp, $r$ không có cực điểm nào khác ngoài $\infty$. Vậy $q_1 r^m$ và $q_2 r^m$ nằm trong $\mathbb{C}[x, y]$, không có không điểm tại $P$, và có thương là $f$. Theo phần 1, $v(f) = 0$. Bây giờ đặt $t = x - a$ nếu $b \neq 0$ và $t = y$ nếu $b = 0$. Khi đó $\operatorname{ord}_P t = 1$ và $v(t) > 0$. Với $f \in M$ và $k = \operatorname{ord}_P f$, hàm $f t^{-k}$ có cấp $0$ tại $P$, nên $v(f) = k \, v(t)$. Vì $v$ là toàn ánh, $v(t) = 1$, và $v = \operatorname{ord}_P$.
3. Cho $v(x) = -m < 0$. Theo sự kiện thứ nhất, $v(h(x)) = -(2g + 1) m$, và số này bằng $2 v(y)$. Vậy $m = 2e$ với một số nguyên $e \geq 1$, và $v(x^i y^j) = - e (2i + (2g + 1) j) = e \operatorname{ord}_\infty(x^i y^j)$. Với $j \leq 1$, các số này khác nhau với các cặp $(i, j)$ khác nhau. Vậy theo sự kiện thứ nhất, $v(q) = e \operatorname{ord}_\infty q$ với mỗi $q \in \mathbb{C}[x, y]$ khác không, và do đó với mỗi $f \in M$. Vì $v$ là toàn ánh, $e = 1$. Các điểm khác nhau cho các định giá khác nhau: $\operatorname{ord}_\infty$ âm trên $x$, và $P = (a, b)$ là điểm duy nhất tại đó cả $x - a$ lẫn $y - b$ đều có cấp dương.
:::

::: solution exr:divl-brill-noether
1. Vi phân $f \omega_i$ có nhiều nhất các cực điểm đơn, và chỉ tại các điểm $p_k$. Tại đó $f \omega_i = (c_k/z_k + \cdots)(w_i(p_k) + \cdots) \, dz_k$, nên thặng dư của nó là $c_k B_{ik}$. Theo @thm:sdf-residue-theorem, tổng các thặng dư bằng $0$.
2. Ánh xạ $L(D) \to \mathbb{C}^d$, $f \mapsto (c_1, \dots, c_d)$, là tuyến tính. Hạt nhân của nó gồm các hàm chỉnh hình, tức là các hằng số, có số chiều $1$. Theo phần 1, ảnh của nó nằm trong không gian các $c$ với $B c = 0$, có số chiều $d - \operatorname{rank} B$. Vậy $l(D) \leq 1 + d - \operatorname{rank} B$.
3. Theo @prop:divl-canonical-bundle với $K = 2 \infty$, các vi phân $dx/y$ và $x \, dx/y$ lập thành một cơ sở của $\Omega(X)$. Nếu $x(p) = x(q)$ thì $q = \sigma(p)$, và $x - x(p)$ có ước $p + q - 2 \infty$. Vậy $D \sim 2 \infty$ và $l(D) = 2$. Cho $x(p) \neq x(q)$. Vi phân $dx/y$ không có không điểm ngoài $\infty$, nên các hệ số $e_1$ của nó tại $p$ và $e_2$ tại $q$ khác $0$. Ma trận là
$$ B = \begin{pmatrix} e_1 & e_2 \\ x(p) \, e_1 & x(q) \, e_2 \end{pmatrix} , \qquad \det B = e_1 e_2 (x(q) - x(p)) \neq 0 . $$
Vậy $\operatorname{rank} B = 2$ và $l(D) \leq 1$. Các hằng số nằm trong $L(D)$, nên $l(D) = 1$.
:::

::: solution exr:divl-compute
1. Các số chiều với $n = 0, 1, \dots, 10$ là $1, 1, 2, 2, 3, 4, 5, 6, 7, 8, 9$, và $n + 1 - g = n - 1$ nhận các giá trị $-1, 0, 1, \dots, 9$. Hai dãy số khác nhau với $n = 0, 1, 2$, khi đó $l(n \infty)$ lớn hơn lần lượt $2$, $1$ và $1$. Chúng trùng nhau với $3 \leq n \leq 10$. Với $n = 10$, cơ sở là $1, x, x^2, y, x^3, xy, x^4, x^2 y, x^5$, theo thứ tự cấp của cực điểm.
2. Chương trình in ra $P_+ + P_- - 2 \infty$ cho $x$, năm điểm $Q_k$ và $-5 \infty$ cho $y$. Với $x - 1 + y$, nó in ra điểm $Q_0$, bốn điểm $(r, 1 - r)$ với $r^4 + r^3 + r^2 + 2 = (r^2 - r + 1)(r^2 + 2r + 2) = 0$, và $-5 \infty$. Mọi bậc đều bằng $0$. Phép kiểm thử của gói kiểm tra điều này.
:::

::: solution exr:divl-lean
Hai định lý chính là hai phát biểu. Định lý thứ hai cần $c \neq 0$, vì với $c = 0$ tích là hàm không, và Mathlib gán cho hàm này ước $0$.

```lean
import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.Meromorphic.Divisor

open MeromorphicOn

example (c : ℂ) (U : Set ℂ) : divisor (fun _ : ℂ => c) U = 0 := by
  exact divisor_const c

example (c : ℂ) (hc : c ≠ 0) (f : ℂ → ℂ) (U : Set ℂ) :
    divisor (c • f) U = divisor f U := by
  exact divisor_const_smul hc
```
:::

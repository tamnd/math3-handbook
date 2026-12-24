---
title: Lời giải
source: content/G6-riemann-surfaces/01-riemann-surfaces/solutions.md
source_hash: "11913856"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rsurf-many-valued
1. Dọc đường đóng, $\log z$ tăng thêm $2 \pi i$, nên $z^{1/3} = e^{(\log z)/3}$ được nhân thêm thừa số $e^{2 \pi i/3}$. Sau ba vòng, thừa số là $e^{2 \pi i} = 1$.
2. Đó là đồ thị $z = w^3$ phía trên mặt phẳng $w$, gồm ba lá phía trên $z \neq 0$ gặp nhau phía trên $0$. Ánh xạ $(z, w) \mapsto w$ liên tục, với ánh xạ ngược liên tục $w \mapsto (w^3, w)$.
3. Đường đóng đồng luân với $\gamma^2$. Vậy $\sqrt{z}$ trở về chính nó, vì $(-1)^2 = 1$, còn $\log z$ tăng thêm $4 \pi i$.
:::

::: answer chk:rsurf-charts
1. Ánh xạ chuyển $z \mapsto 2z + 1$ chỉnh hình, với ánh xạ ngược chỉnh hình $(w - 1)/2$. Ánh xạ $f(z) = z |z|$ có $\partial f/\partial \bar{z} = z^2/(2|z|) \neq 0$ với $z \neq 0$, nên nó không chỉnh hình.
2. Ở đây $u = x^2 - y^2$ và $v = 2xy$, với định thức Jacobi $4x^2 + 4y^2 = 4|z|^2$. Tại $1 + i$ nó bằng $8$, và $|f'(z)|^2 = |2 + 2i|^2 = 8$.
3. Cho $\psi$ là một bản đồ như vậy và $\varphi'$ là một bản đồ của tập bản đồ tối đại. Gần một điểm, lấy một bản đồ $\varphi$ của $\mathcal{A}$. Khi đó tại đó $\psi \circ \varphi'^{-1} = (\psi \circ \varphi^{-1}) \circ (\varphi \circ \varphi'^{-1})$, một hợp thành của các ánh xạ chỉnh hình.
:::

::: answer chk:rsurf-first-examples
1. Miền xác định là $\varphi_1(\mathbb{P}^1 \setminus \{ 0, 1 \}) = \mathbb{C} \setminus \{ 1 \}$, và $\psi(\varphi_1^{-1}(w)) = 1/(1/w - 1) = w/(1 - w)$. Công thức này cũng đúng tại $w = 0$, tức điểm $\infty$. Đó là một ánh xạ Möbius, chỉnh hình với ánh xạ ngược $u/(1 + u)$.
2. Các vectơ ngắn nhất có độ dài $1$, nên $\varepsilon = 1/2$. Gần $0.45$ cả hai đĩa đều chứa điểm đó, và ánh xạ chuyển là $z \mapsto z$. Điểm $-0.45 + 0.2 i$ nằm trong $D(0, 1/2)$, và $0.55 + 0.2 i$ nằm trong $D(0.9, 1/2)$, nên tại đó ánh xạ là $z \mapsto z + 1$.
3. Hàm $[z] \mapsto \operatorname{Im} z$ được xác định tốt, liên tục và không bị chặn trên $\mathbb{C}/\mathbb{Z}$.
:::

::: answer chk:rsurf-functions
1. Các không điểm $\pm i$ có cấp $1$, cực điểm $0$ có cấp $-1$, và $\operatorname{ord}_\infty f = 1 - 2 = -1$. Tổng là $1 + 1 - 1 - 1 = 0$.
2. Hàm $f \circ \pi$ phân hình và tuần hoàn theo $\Lambda$, nên các tích phân trên các cạnh đối diện triệt tiêu nhau và tích phân bằng $0$. Theo định lý thặng dư, tích phân đó bằng $2 \pi i$ nhân với thặng dư tại cực điểm đơn duy nhất bên trong, và thặng dư này khác $0$. Đây là @cor:ell-no-order-one.
3. Hàm $z$ trên $\mathbb{D}$ chỉnh hình và không là hằng. Đĩa không compact.
:::

::: answer chk:rsurf-maps
1. Ta có $F(z) = (z + \frac{1}{2})^2 - \frac{1}{4}$. Với bản đồ $u = z + \frac{1}{2}$ tại $p$ và bản đồ $w = F + \frac{1}{4}$ tại $F(p) = -\frac{1}{4}$, ánh xạ có dạng $w = u^2$. Vì $F'(z) = 2z + 1$, ta có $k = 2$ tại $-\frac{1}{2}$ và $k = 1$ ở mọi nơi khác.
2. Ánh xạ là $T(z) = 1/(1 - z)$. Khi đó $T^2(z) = (z - 1)/z$ và $T^3(z) = z$, trong khi $T \neq \mathrm{id}$ và $T^2(0) = \infty$.
3. Đạo hàm $e^z$ của nó không bao giờ triệt tiêu, nên $k = 1$ ở mọi nơi, và $e^{z + 2 \pi i} = e^z$.
:::

::: answer chk:rsurf-affine-curves
1. Đa thức $F = xy - 1$ có $F_x = y$ và $F_y = x$, cùng triệt tiêu chỉ tại $(0, 0)$, nơi $F = -1$. Trên đường cong, $x \neq 0$ và $y = 1/x$, nên $(x, y) \mapsto x$ là một phép đồng phôi lên $\mathbb{C} \setminus \{ 0 \}$. Đường cong song chỉnh hình với $\mathbb{C} \setminus \{ 0 \}$.
2. Các đạo hàm $F_y = 2y$ và $F_x = -3x^2 + 3$ triệt tiêu tại $(\pm 1, 0)$. Vì $x^3 - 3x + 2 = (x - 1)^2 (x + 2)$, chỉ có $(1, 0)$ nằm trên đường cong, và đó là điểm kỳ dị duy nhất.
3. Ta có $dy/dx = 5x^4/(2y) = 40/\sqrt{31}$. Với $x = 1 + t$, đẳng thức $(1 + t)^5 - 1 = 5t + 10 t^2 + \cdots = y^2$ cho $x = 1 + y^2/5 - 2y^4/25 + O(y^6)$.
:::

::: answer chk:rsurf-projective-curves
1. Với đường cong Fermat, $z = 0$ cho $x^d + y^d = 0$, nên ta được $d$ điểm $(1 : \eta : 0)$ với $\eta^d = -1$. Với đường bậc bốn Klein, $z = 0$ cho $x^3 y = 0$, nên ta được các điểm $(1 : 0 : 0)$ và $(0 : 1 : 0)$.
2. Các đạo hàm riêng $y$, $x$ và $-2z$ cùng triệt tiêu chỉ tại $0$. Điểm $(t^2 : 1 : t)$ nằm trên đường cônic, và $z/y$ cho lại $t$. Một điểm với $y \neq 0$, khi chuẩn hóa về $y = 1$, là $(z^2 : 1 : z)$, và một điểm với $y = 0$ có $z = 0$, nên nó là $(1 : 0 : 0)$.
3. Trên $\mathbb{F}_2$, ta có $a^3 = a$ và $-1 = 1$, nên phương trình trở thành $x + y + z = 0$. Các điểm của nó là $(1 : 1 : 0)$, $(1 : 0 : 1)$ và $(0 : 1 : 1)$, tổng cộng ba điểm.
:::

::: answer chk:rsurf-genus
1. Ta có $g(\mathbb{P}^1) = 0$ với $H_1 = 0$, và hình xuyến có giống $1$ với $H_1 \cong \mathbb{Z}^2$.
2. Ta có $V - E + F = 6 - 12 + 8 = 2 = 2 - 2 \cdot 0$.
3. Các điểm rẽ nhánh là ba nghiệm và $\infty$, nên $\chi = 2 \cdot 2 - 4 = 0$ và giống bằng $1$.
:::

::: solution exr:rsurf-sphere-transition
1. Cả hai ảnh đều là $\mathbb{C} \setminus \{ 0 \}$, và ánh xạ chuyển là $z \mapsto 1/z$.
2. Nó chỉnh hình trên $\mathbb{C} \setminus \{ 0 \}$ và là ánh xạ ngược của chính nó.
3. Ánh xạ chuyển từ $\bar{z}$ sang $1/z$ là $w \mapsto 1/\bar{w}$, có $\partial/\partial \bar{w} = -1/\bar{w}^2 \neq 0$. Vậy nó không chỉnh hình.
:::

::: solution exr:rsurf-liouville
1. Hàm $|f|$ liên tục trên không gian compact $\mathbb{P}^1$, nên nó bị chặn.
2. Thu hẹp lên $\mathbb{C}$ là một hàm nguyên bị chặn, nên nó là một hằng số $c$ theo @thm:cif-liouville. Theo tính liên tục, ta cũng có $f(\infty) = c$.
:::

::: solution exr:rsurf-order-rational
1. Ta có $f = (z - 1)(z + 1)/z^3$, nên $\operatorname{ord}_1 f = \operatorname{ord}_{-1} f = 1$ và $\operatorname{ord}_0 f = -3$. Mọi điểm khác của $\mathbb{C}$ có cấp $0$.
2. Ta có $f(1/w) = (w^{-2} - 1) w^3 = w (1 - w^2)$, nên $\operatorname{ord}_\infty f = 1$, đúng bằng $3 - 2$, bậc của mẫu số trừ bậc của tử số.
3. Ta có $1 + 1 - 3 + 1 = 0$.
:::

::: solution exr:rsurf-torus-orders
1. Theo @prop:ell-wp-laurent, $\wp(z) = z^{-2} + O(z^2)$, nên $\operatorname{ord}_{[0]} \wp = -2$ và $\operatorname{ord}_{[0]} \wp' = -3$.
2. Hàm $\wp$ chẵn, nên $\wp'$ lẻ. Với một nửa chu kỳ $\omega/2$, ta có $\wp'(\omega/2) = -\wp'(-\omega/2) = -\wp'(\omega/2 - \omega) = -\wp'(\omega/2)$, nên $\wp'(\omega/2) = 0$. Theo @thm:ell-zeros-poles, $\wp'$ có ba không điểm trong một hình bình hành chu kỳ, tính cả cấp, bằng số cực điểm của nó. Ba nửa chu kỳ là ba điểm phân biệt của $\mathbb{C}/\Lambda$, nên mỗi điểm là một không điểm đơn.
3. Ta có $1 + 1 + 1 - 3 = 0$.
:::

::: solution exr:rsurf-circle
1. Các đạo hàm $F_x = 2x$ và $F_y = 2y$ cùng triệt tiêu chỉ tại $(0, 0)$, nơi $F = -1$.
2. Đặt $t = x + iy$. Khi đó $t (x - iy) = x^2 + y^2 = 1$, nên $t \neq 0$ và $x - iy = 1/t$. Giải ra ta được công thức cho $x$ và $y$. Ngược lại, các giá trị $x, y$ này thỏa $x^2 + y^2 = ((t + t^{-1})^2 - (t - t^{-1})^2)/4 = 1$.
3. Một đa thức theo $x$ và $y$ là chỉnh hình trên $C$, vì trong bản đồ $x$, tọa độ $y$ là một hàm chỉnh hình của $x$. Điều tương tự đúng trong bản đồ $y$. Vậy $x + iy$ chỉnh hình, và nó là song ánh, nên theo Mục 1.5 nó song chỉnh hình. Ở đây $C$ liên thông: ánh xạ ngược ở phần 2 liên tục, nên $C$ là ảnh liên tục của $\mathbb{C} \setminus \{ 0 \}$.
:::

::: solution exr:rsurf-fermat
1. Các đạo hàm riêng $d x^{d-1}$, $d y^{d-1}$ và $-d z^{d-1}$ cùng triệt tiêu chỉ tại $0$. Ở vô cực, $x^d + y^d = 0$ cho $d$ điểm $(1 : \eta : 0)$ với $\eta^d = -1$.
2. Số $y^d = 1 - x^d$ khác $0$, nên nó có $d$ căn phân biệt $\zeta^k y$.
3. Gần $x = 1$, ta có $1 - x^d = (1 - x) u(x)$ với $u(1) = d \neq 0$. Vậy $y = (1 - x)^{1/d} u(x)^{1/d}$, trong đó $u^{1/d}$ có một nhánh chỉnh hình trên một đĩa nhỏ. Dọc đường đóng, thừa số thứ nhất được nhân thêm $e^{2 \pi i/d}$, nên $y$ trở về thành $\zeta y$. Các điểm afin với $x^d \neq 1$ tạo thành một ánh xạ phủ $d$ lá của $\mathbb{C}$ bỏ đi các căn bậc $d$ của đơn vị, theo @thm:rsurf-affine-curve. Đường đóng hoán vị vòng quanh các lá, nên tập mở $C^\circ$ này liên thông. Ngoài tập mở đó, $C$ chỉ còn hữu hạn điểm. Mỗi điểm đó nằm trong một bản đồ mà trong đó $C^\circ$ là phần bù của một tập hữu hạn, nên nó nằm trong bao đóng của $C^\circ$. Vậy $C$ là bao đóng của một tập liên thông, nên nó liên thông.
:::

::: solution exr:rsurf-infinity
1. Cho $a$ là hệ số cao nhất của $h$. Khi đó $v^2 = h(x)/x^{2m} = u^{2m} h(1/u) = k(u)$, một đa thức. Với $n = 2m$, ta có $k(0) = a$. Với $n = 2m - 1$, ta có $k(u) = u (a + O(u))$. Các nghiệm khác không của $k$ là nghịch đảo của các nghiệm khác không của $h$, và $0$ là một nghiệm đơn khi $n$ lẻ. Vậy $k$ có các nghiệm phân biệt, và $v^2 = k(u)$ là một đường cong trơn $C'$ theo @prop:rsurf-hyperelliptic-chart.
2. Phía trên $u = 0$ ta cần $v^2 = k(0)$. Khi $n$ lẻ, điều này là $v = 0$, một điểm. Khi $n$ chẵn, nó là $v = \pm \sqrt{a}$, hai điểm.
3. Cả $C$ và $C'$ đều Hausdorff, nên chỉ còn phải tách một điểm thêm vào $P$ khỏi một điểm $Q$ của $C$ với $x(Q) = x_0$. Lấy $\{ |x - x_0| < 1 \}$ quanh $Q$ và $\{ |u| < r \}$ quanh $P$, với $r < 1/(|x_0| + 1)$. Trên tập thứ hai, $|x| > |x_0| + 1$, nên hai tập rời nhau. Hai điểm thêm vào đều nằm trong $C'$.
:::

::: solution exr:rsurf-compact-onto
1. Ánh xạ $F$ không là hằng gần bất kỳ điểm nào, vì một ánh xạ hằng địa phương trên $X$ liên thông là hằng (Mục 1.5). Vậy gần mỗi $p$, trong các bản đồ thích hợp nó có dạng $z \mapsto z^k$ với $k \ge 1$, và nó biến mỗi đĩa nhỏ quanh $p$ lên một đĩa quanh $F(p)$. Vậy $F(X)$ mở.
2. Tập $F(X)$ compact, nên nó đóng trong không gian Hausdorff $Y$. Nó mở và khác rỗng, và $Y$ liên thông, nên $F(X) = Y$, và $Y$ compact.
3. Theo @prop:rsurf-meromorphic-maps, hàm này là một ánh xạ chỉnh hình vào $\mathbb{P}^1$ khác hằng. Theo phần 2, nó nhận các giá trị $0$ và $\infty$.
:::

::: solution exr:rsurf-klein-points
1. Đường thẳng $z = 0$ cắt $C$ theo $x^3 y = 0$, tức các điểm $(1 : 0 : 0)$ và $(0 : 1 : 0)$. Đường thẳng $x = 0$ cho $(0 : 1 : 0)$ và $(0 : 0 : 1)$, và đường thẳng $y = 0$ cho $(1 : 0 : 0)$ và $(0 : 0 : 1)$.
2. Trên $\mathbb{F}_2$ và $\mathbb{F}_3$, ta có $a^3 = a$, nên trên các điểm hữu tỉ, $F$ nhận các giá trị của $xy + yz + zx$. Trên $\mathbb{F}_2$, ba điểm tọa độ cho $0$, còn $(1 : 1 : 0)$, $(1 : 0 : 1)$, $(0 : 1 : 1)$ và $(1 : 1 : 1)$ cho $1$. Vậy có $3$ điểm. Trên $\mathbb{F}_3$, các không điểm là ba điểm tọa độ và $(1 : 1 : 1)$, vì $3 = 0$. Một điểm có đúng một tọa độ bằng không cho một tích của hai phần tử khả nghịch, khác $0$. Một điểm $(1 : b : c)$ với $bc \neq 0$ cần $b + bc + c = 0$, và chỉ có $b = c = 1$ thỏa. Vậy có $4$ điểm, đúng như chương trình tìm được.
3. Ta có $F(y, z, x) = y^3 z + z^3 x + x^3 y = F(x, y, z)$.
:::

::: solution exr:rsurf-pole-orders
1. Trong bản đồ $y$, ta có $x - 1 = y^2/5 + O(y^4)$, nên $\operatorname{ord}_{(1, 0)} (x - 1) = 2$ và $\operatorname{ord}_{(1, 0)} y = 1$.
2. Tại $(u, v) = (0, 0)$, bản đồ là $v$, và $u = v^2 + O(v^{12})$, nên $\operatorname{ord}_\infty u = 2$. Khi đó $x = 1/u$ có cấp $-2$, và $y = v/u^3$ có cấp $1 - 6 = -5$.
3. Hàm $x^i$ có cực điểm cấp $2i$ và $x^i y$ có cực điểm cấp $2i + 5$. Các hàm này cho mọi cấp trừ $1$ và $3$.
:::

::: solution exr:rsurf-irreducible
1. Trên $C \cap U_z \cap U_x$, tỉ số $x/z = t$ khác $0$, và $z/x = 1/t$, một hàm chỉnh hình của $t$ tại đó.
2. Ta có $F_x = G_x H + G H_x$, và tương tự với $y$ và $z$. Mọi số hạng đều triệt tiêu tại nơi $G = H = 0$.
3. Chọn tọa độ sao cho $(0 : 0 : 1)$ không nằm trên đường cong nào trong hai đường cong. Khi đó $G$ và $H$ có các số hạng $c z^{\deg G}$ và $c' z^{\deg H}$ với $c, c' \neq 0$. Kết thức của chúng theo $z$ là một đa thức thuần nhất theo $x, y$ bậc $\deg G \deg H \ge 1$, hoặc bằng $0$. Trong cả hai trường hợp, nó có một không điểm $(a, b) \neq (0, 0)$. Khi đó $G(a, b, z)$ và $H(a, b, z)$ có một nghiệm chung $c$, vì các hệ số cao nhất của chúng khác $0$. Vậy $(a : b : c)$ là một không điểm chung, và theo phần 2 là một điểm kỳ dị của $C$. Do đó một $F$ trơn là bất khả quy.
:::

::: solution exr:rsurf-klein-mod-p
1. Nếu $x = 0$ thì $F_x = z^3$ cho $z = 0$, và $F_z = y^3$ cho $y = 0$. Phép dịch vòng xử lý các trường hợp $y = 0$ và $z = 0$. Nếu $xyz \neq 0$, nhân $z^3 = -3x^2 y$, $x^3 = -3y^2 z$ và $y^3 = -3z^2 x$ lại cho $28 (xyz)^3 = 0$. Điều này không thể xảy ra, trừ khi $p$ chia hết $28$.
2. Ta có $F = 2 + 32 + 64 = 98$, $F_x = 6 + 64 = 70$, $F_y = 1 + 48 = 49$ và $F_z = 8 + 48 = 56$, tất cả đều chia hết cho $7$.
3. Ta có $(2 : 4 : 1) = (2 : 4 : 8) = 2 \cdot (1 : 2 : 4)$ modulo $7$.
:::

::: solution exr:rsurf-aut-c
1. Ánh xạ $F^{-1}$ liên tục, nên $F^{-1}(\{ |w| \le R \})$ compact và nằm trong một đĩa $|z| \le R'$ nào đó. Với $|z| > R'$, ta có $|F(z)| > R$.
2. Với $w \neq 0$ nhỏ, theo phần 1 ta có $F(1/w) \neq 0$, nên $g(w) = 1/F(1/w)$ chỉnh hình, và $g(w) \to 0$ khi $w \to 0$. Theo @thm:laur-riemann-removable, $g$ mở rộng được với $g(0) = 0$. Vậy $F$, mở rộng bởi $F(\infty) = \infty$, là chỉnh hình trong bản đồ $1/z$.
3. Theo @prop:rsurf-meromorphic-maps, $F$ là một hàm phân hình trên $\mathbb{P}^1$, nên nó là hàm hữu tỉ theo @prop:rsurf-sphere-functions. Nó không có cực điểm trong $\mathbb{C}$, nên nó là một đa thức, và nó khác hằng. Nếu bậc của nó ít nhất là $2$, thì $F'$ sẽ có một không điểm $z_0$, và $F$ sẽ có bội ít nhất $2$ tại $z_0$. Theo @thm:rsurf-local-normal-form, khi đó $F$ sẽ không đơn ánh. Vậy $F(z) = a z + b$ với $a \neq 0$.
:::

::: solution exr:rsurf-triangulable
1. Một ánh xạ chỉnh hình là trơn khi xem như một ánh xạ của $\mathbb{R}^2$, nên tập bản đồ là trơn. Đạo hàm của ánh xạ ngược của một bản đồ là phép nhân với một số phức khác không, nên nó là đơn ánh.
2. Theo @thm:pou-triangulation, $X$ có một phép tam giác phân trơn. Phép tam giác phân này hữu hạn địa phương và $X$ compact, nên nó có hữu hạn tam giác.
3. Định hướng mỗi tam giác bằng một bản đồ dương. Hai tam giác có chung một cạnh cảm sinh trên cạnh đó hai hướng ngược nhau, vì định hướng của $X$ là như nhau ở cả hai phía. Vậy trong từ của các tam giác, mỗi chữ cái xuất hiện một lần với số mũ $1$ và một lần với số mũ $-1$, và phép dán vẫn bảo toàn tính chất này. Từ đó định hướng được, nên $X$ là $S^2$ hoặc $M_g$ theo @thm:cw-classification.
:::

::: solution exr:rsurf-rado
1. Cho $\mathcal{U}$ là họ các thành phần liên thông có cơ sở đếm được của các tập $f^{-1}(V)$, với $V$ chạy qua các đĩa hữu tỉ. Trước hết, $\mathcal{U}$ là một cơ sở. Cho $y$ và một lân cận $W$, lấy một đĩa tọa độ compact tương đối $W' \subseteq W$ quanh $y$ có biên không cắt thớ rời rạc $f^{-1}(f(y))$. Lấy một đĩa hữu tỉ $V \ni f(y)$ không cắt tập compact $f(\partial W')$. Thành phần của $f^{-1}(V)$ đi qua $y$ liên thông và không cắt $\partial W'$, nên nó nằm trong $W'$ và có một cơ sở đếm được. Thứ hai, một tập $U_0 \in \mathcal{U}$ chỉ cắt một số đếm được phần tử của $\mathcal{U}$. Với mỗi $V$, tập mở $U_0 \cap f^{-1}(V)$ của $U_0$ có một số đếm được thành phần. Vì $Y$ liên thông, mỗi phần tử của $\mathcal{U}$ được nối với một $U_0$ cố định bởi một dãy hữu hạn các phần tử lần lượt cắt nhau. Vậy $\mathcal{U}$ đếm được.
2. Điều này được thừa nhận.
3. Vì $X$ liên thông, $X \setminus D$ cũng liên thông. Một cách địa phương, $u = \operatorname{Re} h$ với $h$ chỉnh hình, và $\partial u = \frac{1}{2} h' \, dz$, nên $\partial u$ chỉnh hình. Nó khác $0$, vì $u$ không là hằng. Trên phủ phổ dụng $\tilde{Y}$ của $X \setminus D$, tích phân của nó từ một điểm gốc là một hàm chỉnh hình khác hằng. Theo định lý đồng nhất, các thớ của hàm này rời rạc. Theo phần 1, $\tilde{Y}$ có một cơ sở đếm được, và ảnh $X \setminus D$ của nó qua ánh xạ phủ mở cũng vậy. Thêm một đĩa tọa độ quanh $D$ ta được một cơ sở đếm được của $X$.
:::

::: solution exr:rsurf-polynomial-inverse
1. Hàm $F = P(w) - z$ có $F_z = -1 \neq 0$, nên $X$ trơn. Ánh xạ $(z, w) \mapsto w$ có ánh xạ ngược chỉnh hình $w \mapsto (P(w), w)$, và trên $X$ ta có $P(w) = z$.
2. Một nghiệm bội $w$ của $P(w) - z$ có $P'(w) = 0$, nên $z$ là một giá trị tới hạn. Ngược lại thì có $n$ nghiệm phân biệt.
3. Ta có $P(w) - P(w_0) = (w - w_0)^k g(w)$ với $g(w_0) \neq 0$. Khi đó $s = (w - w_0) g(w)^{1/k}$ là một tọa độ địa phương theo $w$, với $z - P(w_0) = s^k$. Lấy ngược lại, $w - w_0$ là một chuỗi lũy thừa theo $s$ có hệ số đầu tiên $g(w_0)^{-1/k}$, và $s$ là một căn bậc $k$ của $z - P(w_0)$.
4. Đạo hàm $P'(w) = 3w^2 - 3$ triệt tiêu tại $\pm 1$, với các giá trị tới hạn $P(1) = -2$ và $P(-1) = 2$. Phía trên $z = 2$, các nghiệm là $-1$, nghiệm kép, và $2$. Gần $-1$, hiệu $w + 1$ là một chuỗi theo $(z - 2)^{1/2}$, nên một đường đóng nhỏ quanh $2$ đổi chỗ hai giá trị gần $-1$ và giữ cố định giá trị gần $2$. Điều tương tự đúng tại $-2$.
:::

::: solution exr:rsurf-compute
1. Đường đóng $|x - 1| = 1/2$ chỉ bao quanh nghiệm $1$, vì các căn bậc năm khác của đơn vị cách nó một khoảng ít nhất $2 \sin(\pi/5) > 1/2$. Chương trình trả về $-y_0 = -i \sqrt{31/32}$, sai khác trong phạm vi dung sai.
2. Trên $|x| \ge 2$, ta có $y = x^{5/2} (1 - x^{-5})^{1/2}$, trong đó thừa số thứ hai có một nhánh đơn trị, vì $|x^{-5}| < 1$. Sau một vòng, $x^{5/2}$ được nhân thêm thừa số $e^{5 \pi i} = -1$. Chương trình trả về $-\sqrt{31}$.
3. Mỗi nghiệm là một nghiệm đơn của $x^5 - 1$, nên mỗi đường đóng nhỏ đổi chỗ hai giá trị. Đường đóng lớn là tích của năm đường đóng nhỏ, tức năm phép đổi chỗ, và kết quả là một phép đổi chỗ. Nó cũng là một đường đóng nhỏ quanh $\infty$, nên $\infty$ cũng là một điểm rẽ nhánh, đó là điểm duy nhất phía trên $x = \infty$ của Mục 1.7.
:::

::: solution exr:rsurf-lean
Bổ đề cho ta $c$ và một đẳng thức giữa $f$ và hàm hằng có giá trị $c$. Sau đó `congrFun` lấy giá trị của đẳng thức này tại mỗi điểm.

```lean
import Mathlib.Geometry.Manifold.Complex

open scoped Manifold

example {M : Type*} [TopologicalSpace M] [ChartedSpace ℂ M] [IsManifold 𝓘(ℂ) 1 M]
    [CompactSpace M] [ConnectedSpace M] (f : M → ℂ) (hf : MDifferentiable 𝓘(ℂ) 𝓘(ℂ) f) :
    ∃ c : ℂ, ∀ x, f x = c := by
  obtain ⟨c, hc⟩ := hf.exists_eq_const_of_compactSpace
  exact ⟨c, fun x => congrFun hc x⟩
```
:::

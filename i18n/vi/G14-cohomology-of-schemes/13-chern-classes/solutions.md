---
title: "Lời giải"
source: content/G14-cohomology-of-schemes/13-chern-classes/solutions.md
source_hash: "c1564e70"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:chrn-opening

1. Dạng này thu hẹp thành một dạng toàn phương theo $s, t$ với ba hệ số, nên có ba điều kiện. Ta chờ đợi một họ có số chiều $4 - 3 = 1$.
2. Có năm điều kiện trên một không gian có số chiều $4$. Vậy ta chờ đợi rằng không có đường thẳng nào trên một mặt tổng quát có bậc $4$.
3. Giả sử $a, b, c, d$ đều khác không. Hai phương trình ở giữa là $a^2c = -b^2d$ và $ac^2 = -bd^2$, nên $a/c = b/d = \lambda$. Khi đó $a^2c + b^2d = \lambda^2(c^3 + d^3) = -\lambda^2 \neq 0$, và điều này không thể xảy ra. Nếu $a = 0$ hoặc $d = 0$ thì các phương trình cho ta $a = d = 0$ và $b^3 = c^3 = -1$. Nếu $b = 0$ hoặc $c = 0$ thì chúng cho ta $b = c = 0$ và $a^3 = d^3 = -1$. Vậy có $9 + 9 = 18$ nghiệm. Chín đường thẳng còn lại là $x_0 = \omega x_1$, $x_2 = \omega'x_3$ với $\omega^3 = \omega'^3 = -1$. Chúng cắt đường thẳng $x_0 = x_1 = 0$, nên chúng không nằm trong mảnh này.
:::

::: answer chk:chrn-chern-classes

1. Tích của $1 + s_1 + s_2 + \dots$ và $1 + c_1 + c_2$ là $1$. Vậy $s_1 = -c_1$, $s_2 = c_1^2 - c_2$ và $s_3 = -s_2c_1 - s_1c_2 = -c_1^3 + 2c_1c_2$.
2. Ta có $c(\mathcal{T}_{\mathbb{P}^3}) = (1 + h)^4$. Vậy $c_3 = 4h^3$ có bậc $4$, và $c_2 \cap [\mathbb{P}^3] = 6h^2 \cap [\mathbb{P}^3] = 6[L_1]$.
3. Các nghiệm của $\operatorname{Sym}^2\mathcal{S}^\vee$ là $2a, a + b, 2b$. Vậy $c_3 = 4ab(a + b) = 4c_1c_2$, và $\deg(c_1c_3) = 4\deg(c_1^2c_2) = 4$. Các đường thẳng trên mặt bậc hai tạo thành hai họ, mỗi họ được tham số hóa bởi một $\mathbb{P}^1$. Lớp $c_1$ là một nhát cắt siêu phẳng của $G$ trong $\mathbb{P}^5$. Vậy đường cong gồm mọi đường thẳng có bậc $4$ trong $\mathbb{P}^5$. Mỗi họ là một đường conic có bậc $2$.
:::

::: answer chk:chrn-normal-cone

1. Dạng bậc thấp nhất của $y^2 - x^3$ là $y^2$. Vậy nón là $y^2 = 0$ trong mặt phẳng, với chu trình $2[y = 0]$.
2. Với $k = d$, nhóm $A_d(X)$ là $\mathbb{Z}[X]$, và $i^\ast[X] = [Z]$. Với $k < d$, nhóm $A_{k-d}(Z)$ là $0$, và với $k > d$, nhóm $A_k(X)$ là $0$. Vậy $i^\ast$ bằng $0$ trong các trường hợp này.
3. Theo công thức liên hợp, $K_S = \mathcal{O}_S(d - 4)$, và $-2 = \deg K_L = \deg K_S|_L + \deg\mathcal{N}$. Vậy bậc của $\mathcal{N}$ là $-2 - (d - 4) = 2 - d$. Theo công thức tự giao, đây là $\deg i^\ast i_\ast[L]$.
:::

::: answer chk:chrn-product

1. Theo định lý Bézout, tổng này là $2 \cdot 3 = 6$.
2. Tích $[P] \cdot [Q]$ nằm trong $A_{0+0-1}(X) = 0$, kể cả với $P = Q$. Còn $[X] \cdot [P] = [P]$.
3. Tích có tính cộng theo $[V] = [V_1] + [V_2] + [V_3]$. Mỗi số hạng cho ta bội $1$. Vậy $m_P = 3$.
:::

::: answer chk:chrn-riemann-roch

1. Dãy Euler cho ta $\operatorname{ch}(\mathcal{T}_{\mathbb{P}^2}) = 3e^h - 1 = 2 + 3h + \frac{3}{2}h^2$. Với $c_1 = 3h$ và $c_2 = 3h^2$, ta được $\operatorname{td} = 1 + \frac{3}{2}h + h^2$. Phần bậc $2$ của tích là $2 + \frac{9}{2} + \frac{3}{2} = 8$. Đây là số chiều của không gian mọi ma trận $3 \times 3$ modulo các ma trận vô hướng.
2. Với một bó tự do, mọi $c_i$ với $i \geq 1$ đều bằng $0$. Vậy con số này là $0$, và $\operatorname{td}(\mathcal{T}_X) = 1$. Do đó $\chi(\mathcal{O}_X(D)) = \frac{1}{2}D^2$.
3. Ở đây $\operatorname{ch} = e^{mh}$ và $\operatorname{td} = 1 + \frac{1}{12}c_2 = 1 + \frac{5}{6}h^2$, vì $c_1 = 0$. Với $\int_Xh^3 = 5$, ta được $\chi = 5\bigl(\frac{1}{6}m^3 + \frac{5}{6}m\bigr) = \frac{5}{6}(m^3 + 5m)$. Với $m = 1$, giá trị này là $5$, tức là số các tọa độ.
:::

## Bài tập

::: solution exr:chrn-quadric
Gọi $h_1, h_2$ là các kéo lùi của lớp $h$ qua hai phép chiếu. Theo @prop:smo-sheaf-rules, $\Omega_X$ là tổng trực tiếp của các kéo lùi của $\Omega_{\mathbb{P}^1}$. Điều này cũng đúng với $\mathcal{T}_X$. Theo @ex:chrn-tangent, $c(\mathcal{T}_{\mathbb{P}^1}) = (1 + h)^2 = 1 + 2h$. Vậy
$$ c(\mathcal{T}_X) = (1 + 2h_1)(1 + 2h_2) = 1 + 2h_1 + 2h_2 + 4h_1h_2 . $$
Lớp $h_1h_2 \cap [X]$ là một điểm hữu tỉ, nên bậc của $c_2(\mathcal{T}_X)$ là $4$.
:::

::: solution exr:chrn-segre-line
Đặt $h = c_1(\mathcal{O}(1))$. Khi đó $c = (1 + ah)(1 + bh) = 1 + (a + b)h$, vì $h^2 = 0$ trên $\mathbb{P}^1$. Vậy $s = 1 - (a + b)h$. Lớp $s_0$ là đồng nhất, $s_1 = -(a + b)h$, và mọi lớp khác bằng $0$.
:::

::: solution exr:chrn-twist
Gọi $x_1, x_2$ là các nghiệm của $\mathcal{E}$ và $l = c_1(\mathcal{L})$. Theo nguyên lý chẻ, các nghiệm của $\mathcal{E} \otimes \mathcal{L}$ là $x_1 + l$ và $x_2 + l$. Vậy
$$ c_1(\mathcal{E} \otimes \mathcal{L}) = c_1 + 2l , \qquad c_2(\mathcal{E} \otimes \mathcal{L}) = (x_1 + l)(x_2 + l) = c_2 + c_1l + l^2 . $$
Biểu thức $c_1^2 - 4c_2$ là $(x_1 - x_2)^2$, và hiệu của các nghiệm không thay đổi.
:::

::: solution exr:chrn-product-of-spaces
Cho $X = \mathbb{P}^n$ và $\mathcal{E} = \mathcal{O}^{m+1}$. Khi đó $P = \mathbb{P}^n \times \mathbb{P}^m$, và $\xi = h_2$ là kéo lùi của $c_1(\mathcal{O}(1))$ từ $\mathbb{P}^m$. Nhóm $A_\ast(\mathbb{P}^n)$ có cơ sở $[L_i]$. Theo @thm:chrn-projective-bundle, các lớp $h_2^b \cap p^\ast[L_i]$ với $0 \leq b \leq m$ là một cơ sở của $A_\ast(P)$. Ở đây $p^\ast[L_i] = [L_i \times \mathbb{P}^m]$, và một dạng tuyến tính cắt $L_i \times L_{j+1}$ theo $L_i \times L_j$. Vậy $h_2^b \cap p^\ast[L_i] = [L_i \times L_{m-b}]$.

Với lớp Chern thứ nhất $h_1$ từ $\mathbb{P}^n$, ta có $[L_i \times L_j] = h_1^{n-i}h_2^{m-j} \cap [P]$. Theo phần 2 của @thm:chrn-product, tích của hai lớp như vậy là lớp của tích của các đơn thức. Ta cũng có $h_1^{n+1} = 0$ và $h_2^{m+1} = 0$, vì các lớp này đến từ $\mathbb{P}^n$ và $\mathbb{P}^m$. Vậy vành cần tìm là $\mathbb{Z}[h_1, h_2]/(h_1^{n+1}, h_2^{m+1})$.
:::

::: solution exr:chrn-diagonal-class
Theo @exr:chrn-product-of-spaces, $[\Delta] = \sum_ja_j[L_j \times L_{n-j}]$ với các số nguyên $a_j$. Ta áp dụng $h_1^ih_2^{n-i}$ rồi lấy bậc. Ta có $h_1^ih_2^{n-i} \cap [L_j \times L_{n-j}] = [L_{j-i} \times L_{i-j}]$, và lớp này bằng $0$ với $i \neq j$ và là một điểm hữu tỉ với $i = j$. Vậy vế phải cho ta $a_i$.

Gọi $\delta : \mathbb{P}^n \to \mathbb{P}^n \times \mathbb{P}^n$ là đường chéo. Khi đó $[\Delta] = \delta_\ast[\mathbb{P}^n]$, và cả $h_1$ lẫn $h_2$ đều có kéo lùi là $h$. Theo công thức chiếu, vế trái cho ta $\deg(h^n \cap [\mathbb{P}^n]) = 1$. Vậy mọi $a_i$ đều bằng $1$.
:::

::: solution exr:chrn-euler-hypersurface
Theo @ex:chrn-hypersurfaces, $c(\mathcal{T}_X) = (1 + h)^{n+2}/(1 + dh)$. Hệ số của $h^n$ là $\sum_{i=0}^{n}\binom{n+2}{n-i}(-d)^i$, và $\int_Xh^n = d$. Vì $\binom{n+2}{n-i} = \binom{n+2}{i+2}$ nên ta được
$$ (1 - d)^{n+2} = 1 - (n + 2)d + d^2\sum_{i=0}^{n}\binom{n+2}{i+2}(-d)^i . $$
Vậy $\int_Xc_n(\mathcal{T}_X) = d\sum_i\binom{n+2}{i+2}(-d)^i = \frac{1}{d}\bigl((1 - d)^{n+2} - 1\bigr) + n + 2$.

Với $d = 2$, số hạng thứ nhất là $\frac{1}{2}((-1)^{n+2} - 1)$. Nó bằng $0$ với $n$ chẵn và bằng $-1$ với $n$ lẻ. Vậy một siêu mặt bậc hai trơn có số chiều $n$ cho ta $n + 2$ với $n$ chẵn và $n + 1$ với $n$ lẻ.
:::

::: solution exr:chrn-quintic
Gọi $a, b$ là các nghiệm của $\mathcal{S}^\vee$. Sáu nghiệm của $\operatorname{Sym}^5\mathcal{S}^\vee$ tạo thành ba cặp, với các tích
$$ 5a \cdot 5b = 25c_2 , \quad (4a + b)(a + 4b) = 4c_1^2 + 9c_2 , \quad (3a + 2b)(2a + 3b) = 6c_1^2 + c_2 . $$
Vậy $c_6 = 25c_2(4c_1^2 + 9c_2)(6c_1^2 + c_2) = 25(24c_1^4c_2 + 58c_1^2c_2^2 + 9c_2^3)$.

Như trong @ex:chrn-27, $c_2 \cap [G]$ là lớp của các đường thẳng trong một siêu phẳng, nên $c_2 \cap [\operatorname{Gr}(2, 5)] = [\operatorname{Gr}(2, 4)]$. Do đó ta cần ba bậc trên $\operatorname{Gr}(2, 4)$. Từ ví dụ đó, $\deg c_2^2 = \deg c_1^2c_2 = 1$. Thương $\mathcal{Q}$ của $\mathcal{O}^4$ theo $\mathcal{S}$ có hạng $2$ và $c(\mathcal{Q}) = c(\mathcal{S})^{-1} = (1 - c_1 + c_2)^{-1}$. Vậy $0 = c_3(\mathcal{Q}) = c_1^3 - 2c_1c_2$, và $\deg c_1^4 = 2\deg c_1^2c_2 = 2$. Con số cần tìm là $25(48 + 58 + 9) = 25 \cdot 115 = 2875$.

Một dạng $F$ có bậc $5$ cho ta một lát cắt của $\operatorname{Sym}^5\mathcal{S}^\vee$ có các không điểm là các đường thẳng trên $F = 0$. Giả sử $K$ đóng đại số. Nếu lược đồ không điểm hữu hạn thì lát cắt này chính quy, vì $G$ là Cohen-Macaulay có số chiều $6$. Khi đó số đường thẳng, mỗi đường được đếm với bội là độ dài của vành địa phương tương ứng, là $2875$ theo @prop:chrn-zeros. Trong mọi trường hợp, siêu mặt chứa một đường thẳng, vì lớp này khác $0$.
:::

::: solution exr:chrn-conics

1. Một đường conic trơn $C$ được cho bởi một ma trận đối xứng $A$. Tại điểm $p$, nó có tiếp tuyến với các tọa độ $Ap$. Vậy các tiếp tuyến là các điểm của đường conic $C^\vee$ với ma trận $A^{-1}$ trong mặt phẳng đối ngẫu. Ánh xạ $C \mapsto C^\vee$ là một song ánh giữa các đường conic trơn trong hai mặt phẳng. Các đường thẳng $L_1, \dots, L_5$ là năm điểm trong mặt phẳng đối ngẫu, và không có ba điểm nào trong số đó nằm trên một đường thẳng. Ta tìm các đường conic trơn đi qua năm điểm như vậy. Các đường conic tạo thành một $\mathbb{P}^5$, và mỗi điểm là một điều kiện tuyến tính, nên có một đường conic đi qua các điểm này. Không có đường conic nào đi qua chúng chứa một đường thẳng. Thật vậy, nếu có thì nó là hợp của hai đường thẳng, và mỗi đường thẳng chứa nhiều nhất hai điểm trong số đó. Vậy mỗi đường conic đi qua các điểm này là trơn. Nếu có hai đường như vậy thì chúng không có thành phần chung và có năm điểm chung, nhưng $2 \cdot 2 = 4$. Vậy có đúng một đường.
2. Thu hẹp của một dạng toàn phương $q$ vào một đường thẳng có một không điểm kép khi và chỉ khi biệt thức của nó bằng $0$. Đây là một phương trình bậc hai theo các hệ số của $q$. Thu hẹp vào một đường conic trơn, được tham số hóa bởi $\mathbb{P}^1$, là một dạng bậc $4$ theo hai biến. Biệt thức của nó có bậc $6$ theo các hệ số. Nhưng nếu $q = l^2$ là bình phương của một dạng tuyến tính thì mọi biệt thức này bằng $0$. Các đường thẳng kép tạo thành một mặt trong $\mathbb{P}^5$, và mặt này nằm trong cả mười siêu mặt. Vậy năm siêu mặt thuộc mỗi loại không bao giờ gặp nhau tại hữu hạn điểm, và các con số $2^5 = 32$ và $6^5 = 7776$ chứa một phần đóng góp của mặt này. Với các đường thẳng, con số đúng là $1$ theo phần 1.
:::

::: solution exr:chrn-double-points
Gọi $\delta$ là đường chéo của $\mathbb{P}^2$. Ta tính bậc của $\delta^![C \times C]$ cho $f \times f : C \times C \to \mathbb{P}^2 \times \mathbb{P}^2$ theo hai cách.

*Cách thứ nhất.* Các đồng cấu Gysin tương thích với phép đẩy tới riêng, nên bậc này là $\deg(f_\ast[C] \cdot f_\ast[C])$. Theo công thức chiếu, $f_\ast[C]$ có bậc $\deg f^\ast\mathcal{O}(1) = d$. Vậy ta được $d^2$ theo @cor:chrn-bezout.

*Cách thứ hai.* Gọi $\mathcal{I}$ là bó iđêan của đường chéo của $\mathbb{P}^2$, và $\mathcal{J}$ là bó iđêan của đường chéo $\Delta_C$ của $C \times C$. Ánh xạ $f^\ast\Omega_{\mathbb{P}^2} \to \Omega_C$ là toàn ánh theo giả thiết. Vậy kéo lùi của $\mathcal{I}$ được biến lên toàn bộ $\mathcal{J}/\mathcal{J}^2$, và theo bổ đề Nakayama, nó sinh ra $\mathcal{J}$ ở gần $\Delta_C$. Do đó nghịch ảnh của đường chéo là hợp rời của $\Delta_C$ và một lược đồ $R$ gồm các điểm $(P, Q)$, $P \neq Q$, $f(P) = f(Q)$. Có $2r$ điểm như vậy. Tại mỗi điểm trong số đó, hai tiếp tuyến khác nhau, nên các vi phân của hai phương trình của đường chéo độc lập trên $C \times C$. Vậy $R$ rút gọn, và mỗi điểm có bội $1$ theo @prop:chrn-multiplicity. Chứng minh của mệnh đề đó không thay đổi nếu ta thay $V \times W$ bằng một $C \times C$ trơn với một cấu xạ đến $\mathbb{P}^2 \times \mathbb{P}^2$.

Phần của lớp này trên $\Delta_C \cong C$ đến từ nón pháp tuyến của $\Delta_C$ trong $C \times C$. Đó là không gian toàn phần $T$ của $\mathcal{T}_C$ trong $\pi : N' \to C$, không gian toàn phần của $\mathcal{E} = f^\ast\mathcal{T}_{\mathbb{P}^2}$. Đặt $\mathcal{M} = \mathcal{E}/\mathcal{T}_C$, một bó khả nghịch. Bó $\pi^\ast\mathcal{E}$ có một lát cắt mà giá trị tại mỗi điểm của $N'$ là chính điểm đó. Ảnh của lát cắt này trong $\pi^\ast\mathcal{M}$ có lược đồ không điểm là $T$. Vậy $[T] = c_1(\pi^\ast\mathcal{M}) \cap [N'] = \pi^\ast(c_1(\mathcal{M}) \cap [C])$. Do đó phần trên $C$ là $c_1(\mathcal{M}) \cap [C]$, có bậc $\deg f^\ast\mathcal{T}_{\mathbb{P}^2} - \deg\mathcal{T}_C = 3d - (2 - 2g)$.

Cộng lại, ta được $d^2 = 3d - 2 + 2g + 2r$. Vậy $r = \frac{1}{2}(d^2 - 3d + 2) - g = \frac{1}{2}(d - 1)(d - 2) - g$.
:::

::: solution exr:chrn-grassmannian
Cho $G = \operatorname{Gr}(2, 4)$ và gọi $F$ là không gian các cặp gồm một đường thẳng trong $\mathbb{P}^3$ và một điểm trên đó. Đó là không gian các đường thẳng trong phân thớ $\mathcal{S}$ hạng $2$ trên $G$. Các cặp với một điểm $x$ cho trước tương ứng với các đường thẳng trong $K^4/x$. Vậy $F$ cũng là không gian các đường thẳng trong thương của $\mathcal{O}^4$ theo $\mathcal{O}(-1)$ trên $\mathbb{P}^3$, một phân thớ hạng $3$.

Theo @thm:chrn-projective-bundle, áp dụng cho $F \to \mathbb{P}^3$, nhóm $A_k(F)$ là $\bigoplus_{i=0}^{2}A_{k-2+i}(\mathbb{P}^3)$. Vậy nó tự do, có hạng $1, 2, 3, 3, 2, 1$ với $k = 0, \dots, 5$. Cũng theo định lý đó, áp dụng cho $F \to G$, ta có $A_k(F) \cong A_{k-1}(G) \oplus A_k(G)$. Vậy mỗi $A_k(G)$ tự do, vì nó là một nhóm con của một nhóm tự do. Với các hạng $r_k$ của $A_k(G)$, ta được $r_0 = 1$, $r_0 + r_1 = 2$, $r_1 + r_2 = 3$, $r_2 + r_3 = 3$ và $r_3 + r_4 = 2$. Vậy $r_1 = 1$, $r_2 = 2$, $r_3 = 1$ và $r_4 = 1$.
:::

::: solution exr:chrn-tor
Cho $R$ là vành địa phương của $\mathbb{A}^4$ tại gốc tọa độ, $I_1 = (x, y)$ và $I_2 = (z, w)$. Khi đó $\mathcal{O}_V = R/I_1 \cap I_2$ và $\mathcal{O}_W = R/(x - z, y - w)$. Dãy $x - z, y - w$ chính quy trên $R$, nên phức Koszul $R \to R^2 \to R$ của hai phần tử này là một giải thức tự do của $\mathcal{O}_W$ (@thm:exto-koszul-regular). Do đó, với mỗi $R$-môđun $M$, $\operatorname{Tor}_i(M, \mathcal{O}_W)$ là đồng điều của $M \to M^2 \to M$, và nó bằng $0$ với $i > 2$.

Với $M = R/I_1$, hai phần tử đó là $-z, -w$, một dãy chính quy với thương $K$. Vậy $\operatorname{Tor}_0 = K$, và các nhóm khác bằng $0$. Điều này cũng đúng với $R/I_2$. Với $M = K$, mọi ánh xạ bằng $0$, nên các độ dài là $1, 2, 1$. Ta dùng dãy khớp
$$ 0 \to R/(I_1 \cap I_2) \to R/I_1 \oplus R/I_2 \to R/(I_1 + I_2) = K \to 0 . $$
Dãy khớp dài của nó cho ta $\operatorname{Tor}_2(\mathcal{O}_V, \mathcal{O}_W) = 0$ và $\operatorname{Tor}_1(\mathcal{O}_V, \mathcal{O}_W) \cong \operatorname{Tor}_2(K, \mathcal{O}_W) = K$. Phần còn lại của dãy là
$$ 0 \to \operatorname{Tor}_1(K, \mathcal{O}_W) = K^2 \to \operatorname{Tor}_0(\mathcal{O}_V, \mathcal{O}_W) \to K \oplus K \to K \to 0 . $$
Vậy $\operatorname{Tor}_0$ có độ dài $2 + 2 - 1 = 3$. Tổng đan dấu là $3 - 1 + 0 = 2$, và đây là bội trong @ex:chrn-planes.
:::

::: solution exr:chrn-associative
Mọi lớp trên các lược đồ con đóng được so sánh sau khi đẩy tới vào lược đồ lớn hơn mà ta nêu tên.

1. Nếu $\lambda = 0$ trên $W$ thì nón pháp tuyến của $W \cap T_\lambda = W$ trong $W$ là lát cắt không của $W \times \mathbb{A}^1$. Theo @lem:chrn-zero-section, lớp của nó là $c_1$ của một bó tầm thường, nên $t_\lambda^![W] = 0$. Nếu $\lambda$ không đồng nhất bằng $0$ trên $W$ thì $W \cap T_\lambda$ là một ước Cartier hữu hiệu trên $W$ hoặc rỗng, và $t_\lambda^![W] = [W \cap T_\lambda]$ theo phần 2 của @thm:chrn-gysin. Trong trường hợp thứ hai, gọi $D$ là ước chính của $\lambda$ trên $W$. Khi đó $t_\lambda^![V] = D \cdot [V]$ với mỗi đa tạp con $V$ của $W$, trong đó tích là tích của @def:chgr-divisor-product. Với $V \subseteq T_\lambda$, cả hai vế bằng $0$, vì $\mathcal{O}(D)$ tầm thường.

   Bây giờ cho $\lambda, \mu$ là hai hàm. Nếu cả hai hàm đều không đồng nhất bằng $0$ trên $W$ thì khẳng định cho $[W]$ là phần 1 của @thm:chgr-commute cho hai ước trên $W$. Nếu $\lambda = 0$ trên $W$ thì $t_\lambda^![W] = 0$. Lớp $t_\mu^![W]$ là một tổng các đa tạp con của $W$, và $\lambda = 0$ trên chúng. Vậy ta cũng có $t_\lambda^!t_\mu^![W] = 0$.

2. Cho $i : Z \to X$ và $j : Y \to V$ là các phép nhúng chính quy, và cho $T$ có các cấu xạ đến $X$ và đến $V$. Gọi $T_Z$ và $T_Y$ là các nghịch ảnh của $Z$ và $Y$ trong $T$, và cho $\alpha \in A_k(T)$. Ta phải chỉ ra rằng $j^!i^!\alpha = i^!j^!\alpha$ trên $T_Z \cap T_Y$. Cho $M = M_{T_Z}T$ với hàm $\lambda$, và gọi $\pi' : N' \to T_Z$ là không gian toàn phần của kéo lùi của bó pháp của $i$. Khi đó $M_\lambda = C_{T_Z}T \subseteq N'$. Cho $\gamma \in A_{k+1}(M)$ là một lớp nâng của $\alpha$, nên nó có thu hẹp là $\operatorname{pr}^\ast\alpha$ với $\lambda \neq 0$. Theo cách dựng $i^!$, ta có $\pi'^\ast i^!\alpha = t_\lambda^!\gamma$ trên $N'$. Ở đây $t_\lambda^!$ là phép thu hẹp vào ước $\lambda = 0$ theo phần 3 của @thm:chrn-gysin.

   Nghịch ảnh của $Y$ trong $M$ là $M_Y = M \times_T T_Y$. Nó chứa $M' = M_{T_Z \cap T_Y}(T_Y)$ như một lược đồ con đóng, và hai lược đồ này bằng nhau với $\lambda \neq 0$. Cho $\gamma'$ là một lớp nâng của $j^!\alpha$ trên $M'$. Theo phần 1 của @thm:chrn-gysin, áp dụng cho các ánh xạ phẳng đến $T$ và $M$, lớp $j^!\gamma$ có thu hẹp là $\operatorname{pr}^\ast j^!\alpha$ với $\lambda \neq 0$. Lớp $\gamma'$ cũng vậy. Theo phép cắt bỏ, $j^!\gamma - \gamma'$ trên $M_Y$ đến từ lược đồ con đóng $\lambda = 0$. Theo phần 1 của bài tập này, $t_\lambda^!$ bằng $0$ trên các lớp như vậy. Vậy $t_\lambda^!j^!\gamma = t_\lambda^!\gamma'$.

   Trên nghịch ảnh của $T_Z \cap T_Y$ trong $N'$, vế phải là $\pi'^\ast i^!j^!\alpha$. Theo giả thiết, vế trái là $j^!t_\lambda^!\gamma = j^!\pi'^\ast i^!\alpha = \pi'^\ast j^!i^!\alpha$. Vì $\pi'^\ast$ là đơn ánh nên ta suy ra khẳng định.

3. Theo phần 1, ánh xạ $t_\mu^!$, ứng với $j : \{0\} \to \mathbb{A}^1$, giao hoán với mọi $t_\lambda^!$. Vậy theo phần 2, nó giao hoán với mọi $i^!$. Do đó mỗi đồng cấu Gysin $j^!$ giao hoán với mọi $t_\lambda^!$. Ta áp dụng phần 2 một lần nữa: $j^!$ giao hoán với mỗi $i^!$.

4. Cho $\omega = \alpha \times \beta \times \gamma$ trên $X \times X \times X$, và gọi $\delta$ là đường chéo của $X$. Ta viết $\delta_{12}^!$ cho đồng cấu Gysin của $\delta$ dọc theo phép chiếu $\operatorname{pr}_{12}$ lên hai nhân tử đầu, và $\delta_{23}^!$ cho hai nhân tử cuối.

   Ta chỉ ra rằng $(\alpha \cdot \beta) \times \gamma = \delta_{12}^!\omega$. Với $\gamma = [U]$, tích với $[U]$ là một phép kéo lùi phẳng dọc theo $X \times X \times U \to X \times X$, tiếp theo là một phép đẩy tới vào $X \times X \times X$. Vậy đây là phần 1 của @thm:chrn-gysin. Lớp $\delta_{12}^!\omega$ nằm trên lược đồ con gồm các điểm $(x, x, z)$. Ta đồng nhất nó với $X \times X$ qua $(x, z)$. Khi đó $\operatorname{pr}_{23}$ là đồng nhất trên đó, và $\delta_{23}^!$ là $\delta^\ast$. Vậy
   $$ (\alpha \cdot \beta) \cdot \gamma = \delta^\ast\bigl((\alpha \cdot \beta) \times \gamma\bigr) = \delta_{23}^!\delta_{12}^!\omega . $$
   Tương tự, $\alpha \cdot (\beta \cdot \gamma) = \delta_{12}^!\delta_{23}^!\omega$. Theo phần 3, hai lớp này bằng nhau.
:::

::: solution exr:chrn-lean
Lớp $h$ là lũy linh, vì $h^{n+1} = 0$. Với một phần tử lũy linh $h$, tổng $1 + h$ là một phần tử khả nghịch, với nghịch đảo $1 - h + h^2 - \cdots$.

```lean
import Mathlib.Algebra.Polynomial.Basic
import Mathlib.RingTheory.Ideal.Quotient.Operations
import Mathlib.RingTheory.Nilpotent.Basic

open Polynomial

theorem isUnit_one_add_class (n : ℕ) :
    IsUnit (1 + Ideal.Quotient.mk (Ideal.span {(X : ℤ[X]) ^ (n + 1)}) X) := by
  have h : IsNilpotent (Ideal.Quotient.mk (Ideal.span {(X : ℤ[X]) ^ (n + 1)}) X) := by
    refine ⟨n + 1, ?_⟩
    rw [← map_pow, Ideal.Quotient.eq_zero_iff_mem]
    exact Ideal.mem_span_singleton_self _
  exact h.isUnit_one_add
```
:::

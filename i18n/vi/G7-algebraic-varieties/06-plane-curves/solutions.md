---
title: "Lời giải"
source: content/G7-algebraic-varieties/06-plane-curves/solutions.md
source_hash: "61475648"
translator: agent
reviewed_by: ""
---


## Tự kiểm tra

::: answer chk:pcrv-opening
1. Phần thấp nhất của $x^3 + y^3 - 3xy$ là $-3xy$. Với đường cong thứ hai ta tính $(1 + x)^2 + (1 + y)^2 - 2 = 2x + 2y + x^2 + y^2$, vậy phần thấp nhất là $2x + 2y$.
2. Ta được $ty = t^2x^2 + t^3x^3$, tức là $y = tx^2 + t^2x^3$. Khi $t$ nhỏ ta thấy đường thẳng $y = 0$.
3. Trên $\mathbb{C}$ ta có $x^2 + y^2 = (y - ix)(y + ix)$. Đây là hai đường thẳng cắt nhau tại gốc tọa độ, và gốc tọa độ là điểm thực duy nhất của chúng.
:::

::: answer chk:pcrv-curves
1. Dạng này là $x^2z(y - z)(y + z)$. Thành phần $x$ có bội $2$, còn $z$, $y - z$ và $y + z$ có bội $1$. Trong đặc số $2$ dạng này là $x^2z(y + z)^2$. Khi đó có ba thành phần, và $x$ và $y + z$ có bội $2$.
2. Theo @eq:pcrv-dimension đó là $5 \cdot 8/2 = 20$.
3. Với $z = 0$ ta được $x^3 + y^3 = 0$. Vậy các điểm là $[1 : -\varepsilon : 0]$ với $\varepsilon^3 = 1$, ba điểm.
:::

::: answer chk:pcrv-multiplicity
1. Phần thấp nhất là $x^3 - xy^2 = x(x - y)(x + y)$. Bội là $3$, và các tiếp tuyến là $x = 0$, $y = x$ và $y = -x$. Chúng khác nhau vì $\operatorname{char} k \ne 2$. Vậy gốc tọa độ là một điểm bội ba thường.
2. Phần thấp nhất của $L^3$ là lũy thừa bậc ba của phương trình của $L$. Vậy bội là $3$, và $L$ là tiếp tuyến duy nhất, với bội $3$.
3. Đặt $p = [0 : 0 : 1]$. Đa thức $F(x, y, 1)$ khác $0$ và có bậc nhiều nhất $d$, vậy phần thấp nhất của nó có bậc nhiều nhất $d$. Ta có $m_p(F) = d$ khi và chỉ khi mọi số hạng của $F(x, y, 1)$ có bậc $d$. Điều này nghĩa là $F$ là một dạng chỉ theo $x$ và $y$, vậy nó là tích của $d$ đường thẳng đi qua $p$.
:::

::: answer chk:pcrv-order
1. Tiếp tuyến là $y = 0$ và $x$ là một phần tử đơn trị hóa. Trên parabol $y = x^2$, vậy $y$ có cấp $2$. Hàm $y - x = x(x - 1)$ có cấp $1$, và $y^3 - x^5 = x^5(x - 1)$ có cấp $5$.
2. Cho $L$ là đường thẳng đi qua hai điểm bội ba. Vì $3 + 3 > 4$, $L$ là một thành phần theo phần thứ ba của @prop:pcrv-lines.
3. Ở đây $f = y^2 - x^3$ nằm trong $\mathfrak{n}^2$, vậy lớp của nó trong $\mathfrak{n}/\mathfrak{n}^2$ là $0$. Iđêan tối đại của $R/(f)$ vẫn cần hai phần tử sinh, và $R/(f)$ không chính quy.
:::

::: answer chk:pcrv-double
1. Với $f = y^2 - x^2y - x^3$ không điểm của $f_y = 2y - x^2$ là $a = \frac{1}{2}x^2$, và $g = -x^3 - \frac{1}{4}x^4$ có cấp $3$. Vậy kiểu là $A_2$. Với $f = y^2 - 2x^3y$ ta được $a = x^3$ và $g = -x^6$, vậy kiểu là $A_5$.
2. Trong @eq:pcrv-normal phần tử khả nghịch $w$ vẫn đứng trước $s^2y^2 - x^{n + 1}$. Nếu không có một phần tử khả nghịch trong định nghĩa thì ta còn phải đổi $x$ bằng một căn của $w$ bậc $n + 1$. Một căn như vậy không nhất thiết tồn tại nếu $\operatorname{char} k$ chia hết $n + 1$.
3. Các điểm tương đương hình thức có số tiếp tuyến bằng nhau. Đường cong $xy = 0$ có hai tiếp tuyến. Trong đặc số $2$ phần thấp nhất của $y^2 - x^2$ là $(y - x)^2$, và với $n \ge 2$ phần thấp nhất của $y^2 - x^{n + 1}$ là $y^2$. Vậy các đường cong này chỉ có một tiếp tuyến. Chứng minh của @lem:pcrv-square thất bại, vì đạo hàm của $f_y$ có giá trị $2c = 0$, và bổ đề Hensel không áp dụng được.
:::

::: answer chk:pcrv-hessian
1. Với $d = 2$ ma trận $H = H(F)$ là hằng, và @eq:pcrv-euler-second nói rằng $\nabla F = a^{\mathsf{T}}H$ tại điểm $[a]$. Nếu $\det H = 0$ thì có một $a \ne 0$ với $a^{\mathsf{T}}H = 0$. Khi đó $2F(a) = \nabla F \cdot a = 0$, và $[a]$ là một điểm kỳ dị. Vậy với một đường conic trơn $h_F$ là một hằng số khác $0$. Theo @thm:pcrv-hessian không có điểm uốn.
2. Với $F = yz^2 - x^3$ Hesse là $h_F = 24xz^2$. Trên đường cong $x = 0$ cho $yz^2 = 0$, và $z = 0$ cho $x = 0$. Vậy $h_F = 0$ chỉ tại $[0 : 0 : 1]$ và $[0 : 1 : 0]$. Trong phần $z = 1$ đường cong là $y = x^3$, vậy $[0 : 0 : 1]$ là một điểm trơn và là một điểm uốn. Trong phần $y = 1$ nó là $z^2 = x^3$, vậy $[0 : 1 : 0]$ là kỳ dị. Có một điểm uốn, và đường cong không trơn.
3. Một điểm trơn của $F$ trên $L$ có tiếp tuyến $L$ theo @prop:pcrv-lines, vậy nó là một điểm uốn và $h_F = 0$ ở đó. Tại các điểm kỳ dị của $F$ trên $L$ Hesse cũng bằng $0$. Vậy $h_F$ triệt tiêu trên đường thẳng $L$, và phương trình của $L$ chia hết $h_F$.
:::

::: answer chk:pcrv-cubics
1. Ta cần $4 \cdot (-27) + 27b^2 \ne 0$, tức là $b \ne 2$ và $b \ne -2$.
2. Có. Như trong chứng minh của định lý, một điểm kỳ dị sẽ đến từ một nghiệm bội của $c(x) = x^3 + x^2 + 1$. Các không điểm của $c' = x(3x + 2)$ là $0$ và $-\frac{2}{3}$, và $c(0) = 1$, $c(-\frac{2}{3}) = \frac{31}{27}$. Vậy không có nghiệm bội, và điểm duy nhất ở vô cực là trơn.
3. Một đường bậc ba khả quy chứa một đường thẳng. Nếu nó chứa một đường thẳng bội thì điểm mà đường thẳng kia gặp nó là điểm bội ba, hoặc đường bậc ba là $L^3$. Vậy các ví dụ không có thành phần bội. Chúng là các đường conic trơn với một cát tuyến hoặc với một tiếp tuyến, và ba đường thẳng không đi qua một điểm. Loại thứ nhất có hai điểm kỳ dị và loại cuối có ba, vậy chúng không tương đương xạ ảnh.
:::

::: answer chk:pcrv-systems
1. Không gian $S_5$ có số chiều $21$. Một điểm bội ba tốn $6$ điều kiện. Vậy $\dim W = 15$, và hệ tuyến tính có số chiều $14$.
2. Có. Mọi dạng $sx^2 + ty^2$ là một tích của hai dạng tuyến tính theo $x$ và $y$. Vậy mỗi đường cong của chùm có một điểm kép tại $[0 : 0 : 1]$.
3. Ở đây $A = y^2$ và $B = -x^3$. Vậy $\varphi([s : t]) = [st^2 : t^3 : s^3]$. Để kiểm tra, $t^6 \cdot s^3 = (st^2)^3$.
:::

## Bài tập

::: solution exr:pcrv-folium
Nếu $\operatorname{char} k \ne 3$ thì phần thấp nhất là $-3xy$. Gốc tọa độ là một điểm kép với hai tiếp tuyến $x = 0$ và $y = 0$, vậy nó là một điểm nút. Trong đặc số $3$ phương trình là $x^3 + y^3 = (x + y)^3 = 0$. Đây là một đường thẳng với bội $3$. Vậy gốc tọa độ và mọi điểm khác của đường thẳng là các điểm bội ba với tiếp tuyến duy nhất $x + y = 0$.
:::

::: solution exr:pcrv-singular-points
Dạng này là $F = y^2z - x^3 + x^2z$. Với $z = 0$ ta được $x = 0$. Tại $[0 : 1 : 0]$ đạo hàm $\partial F/\partial z = y^2 + x^2$ là $1$, vậy điểm này trơn.

Bây giờ cho $z = 1$. Các đạo hàm theo $x$, $y$ và $z$ là $2x - 3x^2$, $2y$ và $y^2 + x^2$. Nếu $\operatorname{char} k \ne 2$ thì $y = 0$, và $y^2 + x^2 = 0$ cho $x = 0$. Nếu $\operatorname{char} k = 2$ thì $x^2 = 0$, và lại có $y = 0$. Vậy gốc tọa độ là điểm kỳ dị duy nhất. Phần thấp nhất của nó là $y^2 + x^2$. Với $\operatorname{char} k \ne 2$ đây là $(y - ix)(y + ix)$ với hai tiếp tuyến. Với $\operatorname{char} k = 2$ nó là $(y + x)^2$ với một tiếp tuyến.
:::

::: solution exr:pcrv-quartics
Theo @eq:pcrv-dimension số chiều là $4 \cdot 7/2 = 14$. Các đường bậc bốn chứa $L$ là các tích $LG$ với một đường bậc ba $G$. Không gian các dạng này đẳng cấu với $S_3$, có số chiều $10$. Vậy hệ tuyến tính có số chiều $9$.
:::

::: solution exr:pcrv-infinity
Dạng này là $y^2z^3 - x^5$. Với $z = 0$ ta được $x = 0$, vậy $[0 : 1 : 0]$ là điểm duy nhất ở vô cực. Trong phần $y = 1$ phương trình là $z^3 - x^5 = 0$ với phần thấp nhất $z^3$. Vậy điểm này có bội $3$, và tiếp tuyến duy nhất của nó là đường thẳng ở vô cực $z = 0$, với bội $3$.
:::

::: solution exr:pcrv-one-tangent
1. Chọn tọa độ afin sao cho $p$ là gốc và $L$ là $y = 0$. Khi đó $f = cy^2 + (\text{các số hạng bậc ít nhất } 3)$ với $c \ne 0$. Cho $a$ và $g$ như trong @lem:pcrv-square. Viết $f(x, y) = f(x, 0) + yb(x) + y^2(\cdots)$. Mọi số hạng của $yb(x)$ có bậc ít nhất $3$, vậy $b \in (x^2)$. Ta có $f_y(x, 0) = b(x)$ và $f_y(x, y) = b(x) + y\,(2c + \cdots)$, vậy $a \in (x^2)$ nữa. Do đó
$$ g = f(x, a) = f(x, 0) + a\,b + a^2(\cdots) \in f(x, 0) + (x^4) . $$
Cả $g$ và $f(x, 0)$ đều nằm trong $(x^3)$. Vậy $g$ có cấp $3$ khi và chỉ khi $f(x, 0)$ có cấp $3$. Điều kiện thứ nhất nghĩa là kiểu $A_2$ theo chứng minh của @thm:pcrv-double-points: với $g = 0$ điểm này không phải là một điểm lùi, và nếu không thì kiểu của nó là $A_n$ với $n + 1 = \operatorname{ord}(g)$. Điều kiện thứ hai là điều kiện cho $F|_L$.
2. Lấy $F = y^2z(z - y) - x^4$. Xem như một đa thức theo $x$ trên $k[y, z]$ nó là $-(x^4 - y^2z(z - y))$. Phần tử nguyên tố $z$ chia hết hạng tử tự do còn $z^2$ thì không. Vậy $F$ bất khả quy theo tiêu chuẩn Eisenstein. Trong phần $z = 1$ phương trình là $y^2 - y^3 - x^4 = 0$. Gốc tọa độ là một điểm kép với tiếp tuyến duy nhất $y = 0$, và $f(x, 0) = -x^4$ có cấp $4$. Vậy nó không phải là một điểm lùi.
:::

::: solution exr:pcrv-product
1. Dời $p$ về gốc tọa độ của một phần afin. Cho $f = f_m + \cdots$ và $g = g_n + \cdots$ là các phương trình với các phần thấp nhất của chúng. Khi đó $fg = f_mg_n + (\text{các số hạng bậc lớn hơn } m + n)$. Tích $f_mg_n$ khác $0$, vì $k[x, y]$ là một miền nguyên. Vậy $m_p(FG) = m + n$. Các nhân tử tuyến tính của $f_mg_n$ là các nhân tử của $f_m$ và của $g_n$. Vậy các tiếp tuyến của $FG$ là các tiếp tuyến của $F$ và của $G$, và bội của chúng cộng lại.
2. Cho $F = GH$ với các dạng $G$ và $H$ có bậc dương. Đây là hai dạng trên $\mathbb{P}^2$, và $2 \le \dim \mathbb{P}^2$. Vậy chúng có một không điểm chung $p$ (@cor:vdim-many-equations). Khi đó $m_p(F) = m_p(G) + m_p(H) \ge 2$, và $F$ kỳ dị tại $p$.
:::

::: solution exr:pcrv-invariant
Viết $f = f_m + f_{m + 1} + \cdots$ và $X = X_1 + X'$, $Y = Y_1 + Y'$ với $X', Y' \in M^2$, trong đó $M = (x, y)$. Với một đơn thức bậc $j$ ta có
$$ X^iY^{j - i} - X_1^iY_1^{j - i} \in M^{j + 1} , $$
vì mỗi số hạng của khai triển chứa $j$ nhân tử từ $M$, và ít nhất một trong số đó là $X'$ hoặc $Y'$ trong $M^2$. Vậy $f_j(X, Y)$ là $f_j(X_1, Y_1)$ sai khác một phần tử của $M^{j + 1}$. Với $j > m$ toàn bộ $f_j(X, Y)$ nằm trong $M^{m + 1}$. Gộp lại ta được $f(X, Y) - f_m(X_1, Y_1) \in M^{m + 1}$.

Dạng $f_m(X_1, Y_1)$ có bậc $m$ hoặc là $0$. Nó có được từ $f_m$ bằng một phép thế tuyến tính khả nghịch, vì $X_1$ và $Y_1$ độc lập tuyến tính. Phép thế ngược trả lại $f_m \ne 0$, vậy $f_m(X_1, Y_1) \ne 0$. Do đó nó là phần thấp nhất của $f(X, Y)$, và cấp là $m$.
:::

::: solution exr:pcrv-hyperflex
Dạng này là $F = yz^3 - x^4$. Các đạo hàm cấp hai khác $0$ là $F_{xx} = -12x^2$, $F_{yz} = 3z^2$ và $F_{zz} = 6yz$. Vậy
$$ h_F = \det \begin{pmatrix} -12x^2 & 0 & 0 \\ 0 & 0 & 3z^2 \\ 0 & 3z^2 & 6yz \end{pmatrix} = 108\,x^2z^4 . $$
Với $z = 0$ điểm duy nhất của $F$ là $[0 : 1 : 0]$. Ở đó phương trình là $z^3 = x^4$, vậy điểm này kỳ dị. Với $z \ne 0$ điều kiện là $x = 0$. Vậy gốc tọa độ là điểm uốn duy nhất. Ở đó $x$ là một phần tử đơn trị hóa. Hesse có cấp $2$, và tiếp tuyến $y = 0$ có cấp $4$, vì $y = x^4$ trên đường cong.
:::

::: solution exr:pcrv-node-parameter
Ở đây $F = z(y^2 - x^2) - x^3$, vậy $A = y^2 - x^2$ và $B = -x^3$ trong @eq:pcrv-monoid. Điều này cho
$$ \varphi([s : t]) = [\,s(t^2 - s^2) : t(t^2 - s^2) : s^3\,] . $$
Nếu $t = \pm s$ thì ảnh là điểm nút $[0 : 0 : 1]$, và không $[s : t]$ nào khác cho điểm nút. Bây giờ cho $[a : b : c]$ là một điểm khác của đường cong. Khi đó $(a, b) \ne (0, 0)$, và $b^2 = a^2$ sẽ cho $a^3 = 0$ và $a = b = 0$. Vậy $A(a, b) \ne 0$. Điểm này nằm trên đường thẳng đi qua điểm nút theo hướng $(a, b)$, và đường thẳng này chỉ chứa một điểm của đường cong ngoài điểm nút. Vậy điểm này là $\varphi([a : b])$, và nó chỉ được đạt đến bởi $[a : b]$. Do đó $\varphi$ là toàn ánh, và chỉ điểm nút được đạt đến hai lần.

Ánh xạ này và ánh xạ ngược $[a : b : c] \mapsto [a : b]$ của nó được cho trên $\mathbb{F}_q$. Vậy các điểm trên $\mathbb{F}_q$ ngoài điểm nút tương ứng với $q + 1$ điểm của $\mathbb{P}^1(\mathbb{F}_q)$ bỏ đi $[1 : 1]$ và $[1 : -1]$. Cùng với điểm nút ta được $q - 1 + 1 = q$ điểm.
:::

::: solution exr:pcrv-parabola
1. Đặt $f = (y - x^2)^2 - x^m$ với $m = 5$ hoặc $6$. Khi đó $f_y = 2(y - x^2)$, vậy $a = x^2$ và $g = -x^m$. Kiểu là $A_{m - 1}$, tức là $A_4$ và $A_5$.
2. Lấy $f = (y - x^2)^2 - xy^3$. Nó có bậc $4$, và phần thấp nhất tại gốc tọa độ là $y^2$. Phương trình $f_y = 2(y - x^2) - 3xy^2 = 0$ với $y = a \in (x)$ trước hết cho $a \in (x^2)$ rồi cho $a - x^2 = \frac{3}{2}xa^2 \in (x^5)$. Vậy
$$ g = (a - x^2)^2 - xa^3 = -x^7 + (\text{các số hạng bậc ít nhất } 8) . $$
Cấp là $7$, và kiểu là $A_6$. Không nhân tử bội nào triệt tiêu tại gốc tọa độ, vì nếu không thì $g$ sẽ bằng $0$.
:::

::: solution exr:pcrv-several
Ta dùng quy nạp theo $r$. Với $r = 1$ khẳng định là phần thứ hai của @prop:pcrv-conditions. Cho $r \ge 2$, và cho $W' \subseteq S_d$ là không gian ứng với các điều kiện tại $p_2, \dots, p_r$. Theo quy nạp đối chiều của nó là $\sum_{i \ge 2} \frac{1}{2}m_i(m_i + 1)$. Ta chứng tỏ rằng $W$ có đối chiều $\frac{1}{2}m_1(m_1 + 1)$ trong $W'$.

Chọn một phần afin với $p_1$ là gốc, và đặt $M = (x, y) \subset k[x, y]$. Khi đó $W$ là hạt nhân của ánh xạ tuyến tính
$$ \rho : W' \to k[x, y]/M^{m_1} , \qquad F \mapsto F(x, y, 1) \bmod M^{m_1} . $$
Không gian đích có số chiều $\frac{1}{2}m_1(m_1 + 1)$. Vậy chỉ cần $\rho$ là toàn ánh. Với $j \ge 2$ cho $L_j$ là một đường thẳng đi qua $p_j$ không chứa $p_1$. Đặt $G = \prod_{j \ge 2} L_j^{m_j}$, một dạng bậc $s = m_2 + \cdots + m_r$ với $G(p_1) \ne 0$. Với mỗi dạng $H$ bậc $d - s$ tích $GH$ nằm trong $W'$. Theo giả thiết $d - s \ge m_1 - 1$. Vậy các đa thức $H(x, y, 1)$ là mọi đa thức bậc nhiều nhất $d - s$, và chúng cho mọi lớp modulo $M^{m_1}$. Lớp của $G(x, y, 1)$ là một phần tử khả nghịch trong $k[x, y]/M^{m_1}$, vì hạng tử tự do của nó khác $0$. Vậy các lớp của các tích $GH$ cũng là mọi lớp, và $\rho$ là toàn ánh.

Với cận này lấy hai điểm với $m_1 = m_2 = 2$. Cận là $d \ge 3$, và với $d = 2$ đối chiều là $5$ chứ không phải $6$ theo @pit:pcrv-dependent.
:::

::: solution exr:pcrv-hesse
Đặt $F = x^3 + y^3 + z^3 + 3\lambda xyz$. Vì $3 \ne 0$, một điểm là kỳ dị khi và chỉ khi
$$ x^2 = -\lambda yz , \qquad y^2 = -\lambda zx , \qquad z^2 = -\lambda xy . $$
Nếu một tọa độ là $0$, chẳng hạn $x = 0$, thì $y^2 = z^2 = 0$, điều không thể xảy ra. Vậy $xyz \ne 0$. Tích của ba phương trình là $(xyz)^2 = -\lambda^3(xyz)^2$, và do đó $\lambda^3 = -1$.

Ngược lại cho $\lambda^3 = -1$. Khi đó $[1 : 1 : \lambda^2]$ là một điểm kỳ dị: $-\lambda \cdot \lambda^2 = 1$ và $\lambda^4 = -\lambda$. Điều này chứng minh khẳng định.

Các đường cong của chùm là các đường cong $F$ với mọi $\lambda \in k$ và đường cong $xyz$, có ba điểm kỳ dị. Với $\lambda^3 = -1$ đặt $z' = -\lambda z$. Khi đó $z'^3 = z^3$ và $F = x^3 + y^3 + z'^3 - 3xyz'$. Với một nghiệm $\omega \neq 1$ của $\omega^3 = 1$ biểu thức này là
$$ (x + y + z')(x + \omega y + \omega^2z')(x + \omega^2y + \omega z') . $$
Vậy chùm có bốn đường cong kỳ dị, và mỗi đường gồm ba đường thẳng không đi qua một điểm. Với phát biểu cuối lưu ý rằng ma trận các hệ số của ba nhân tử là một ma trận Vandermonde có định thức khác $0$.
:::

::: solution exr:pcrv-hermitian
Các đạo hàm cấp một là $(p + 1)x^p = x^p$, $y^p$ và $z^p$. Chúng không có không điểm chung trong $\mathbb{P}^2$, vậy $F$ trơn. Các đạo hàm của $x^p$, $y^p$, $z^p$ đều là $0$. Vậy $H(F) = 0$ và $h_F = 0$.

Cho $[a]$ là một điểm của $F$ và $[v]$ là một điểm khác của tiếp tuyến tại đó. Vậy $\sum a_i^pv_i = 0$. Vì $(a_i + tv_i)^p = a_i^p + t^pv_i^p$, ta được
$$ F(a + tv) = \sum_i (a_i^p + t^pv_i^p)(a_i + tv_i) = F(a) + t\sum_i a_i^pv_i + t^p\sum_i v_i^pa_i + t^{p + 1}F(v) . $$
Hai số hạng đầu là $0$. Vậy tiếp tuyến có cấp ít nhất $p \ge 3$ tại $[a]$, hoặc nó nằm trong đường cong. Do đó $[a]$ là một điểm uốn. Chứng minh của @thm:pcrv-hessian không áp dụng được ở đây, vì $d - 1 = p$ là $0$ trong $k$. Với $p = 2$ một điểm chỉ là điểm uốn nếu $\sum v_i^2a_i = 0$ hoặc đường thẳng nằm trong đường cong.
:::

::: solution exr:pcrv-fourfold
Cho các gốc tọa độ trên $f_\lambda$ và $f_\mu$ tương đương hình thức, vậy $\varphi(f_\lambda) = uf_\mu$. Theo phần thứ ba của @prop:pcrv-invariant, cũng đúng cho chuỗi lũy thừa, phần thấp nhất của vế trái là $f_\lambda(X_1, Y_1)$ với các dạng tuyến tính độc lập tuyến tính $X_1, Y_1$. Phần thấp nhất của vế phải là $u(0)f_\mu$. Vậy một ánh xạ tuyến tính khả nghịch đưa bốn đường thẳng $f_\mu = 0$ đến bốn đường thẳng $f_\lambda = 0$.

Một đường thẳng đi qua gốc tọa độ là một điểm của $\mathbb{P}^1$. Với tọa độ $x/y$ bốn đường thẳng của $f_\lambda$ là $0, \infty, 1, \lambda$. Vậy có một phép đổi tọa độ $T$ của $\mathbb{P}^1$ đưa $\{0, \infty, 1, \mu\}$ đến $\{0, \infty, 1, \lambda\}$. Có $24$ thứ tự có thể cho ảnh của $0, \infty, 1, \mu$. Ảnh của $0, \infty, 1$ xác định $T$ (@prop:pvar-frames), và khi đó $\mu$ là nghịch ảnh của điểm thứ tư. Vậy có nhiều nhất $24$ giá trị $\mu$. Vì $k$ vô hạn, có vô hạn lớp.

Với các điểm bội ba thường, ba tiếp tuyến là ba điểm của $\mathbb{P}^1$. Theo @prop:pvar-frames mọi bộ ba điểm khác nhau đều tương đương. Vậy phần thấp nhất không cho con số nào có thể phân biệt chúng.
:::

::: solution exr:pcrv-bitangents
Ta chứng minh đầy đủ phát biểu cho $F = x^4 + y^4 + z^4$. Với mọi đường bậc bốn trơn trong đặc số $0$ con số $28$ là của Plücker [@plucker1839], và ta không chứng minh nó ở đây.

Vì $4 \ne 0$, $F$ trơn. Một đường thẳng được cho bởi $ux + vy + wz = 0$. Trước hết lưu ý rằng $x^4 + ey^4$ với $e \ne 0$ không phải là bình phương của một dạng, vì nó có bốn nhân tử tuyến tính khác nhau.

*Các đường thẳng với $uvw = 0$.* Do tính đối xứng cho $w = 0$. Nếu thêm $u = 0$ hoặc $v = 0$ thì đường thẳng là $y = 0$ hoặc $x = 0$, và $F$ hạn chế thành $x^4 + z^4$ hoặc $y^4 + z^4$, không phải là một bình phương. Nếu không thì đường thẳng là $y = ax$ với $a \ne 0$, và $F|_L = (1 + a^4)x^4 + z^4$. Đây là một bình phương khi và chỉ khi $a^4 = -1$. Khi đó $F|_L = z^4$, vậy đường thẳng có cấp tiếp xúc $4$ tại điểm duy nhất với $z = 0$. Ta được $4$ đường thẳng, và cùng với các trường hợp $u = 0$ và $v = 0$ tất cả là $12$ đường thẳng.

*Các đường thẳng với $uvw \ne 0$.* Đường thẳng là $z = ax + by$ với $ab \ne 0$, và
$$ F|_L = (1 + a^4)x^4 + 4a^3b\,x^3y + 6a^2b^2\,x^2y^2 + 4ab^3\,xy^3 + (1 + b^4)y^4 . $$
Cho biểu thức này là $(\alpha x^2 + \beta xy + \gamma y^2)^2$. So sánh các hệ số ta được
$$ \alpha^2 = 1 + a^4 , \quad \alpha\beta = 2a^3b , \quad \beta^2 + 2\alpha\gamma = 6a^2b^2 , \quad \beta\gamma = 2ab^3 , \quad \gamma^2 = 1 + b^4 . $$
Vậy $\alpha, \beta, \gamma$ khác $0$, và $\alpha/\gamma = a^2/b^2$. Viết $\alpha = \delta a^2$ và $\gamma = \delta b^2$ với $\delta \ne 0$. Khi đó $\beta = 2ab/\delta$, và phương trình thứ ba trở thành $4/\delta^2 + 2\delta^2 = 6$, tức là
$$ (\delta^2 - 1)(\delta^2 - 2) = 0 . $$
Nếu $\delta^2 = 1$ thì $\alpha^2 = a^4$, mâu thuẫn với $\alpha^2 = 1 + a^4$. Vậy $\delta^2 = 2$, và $2a^4 = 1 + a^4$ cho $a^4 = 1$. Tương tự $b^4 = 1$. Ngược lại, với $a^4 = b^4 = 1$ và $\delta^2 = 2$ cả năm phương trình đều đúng. Đây là $16$ đường thẳng.

Với chúng $\beta = 2ab/\delta = \delta ab$, và dạng bậc hai là $\delta(a^2x^2 + abxy + b^2y^2)$. Biệt thức của nó là $\delta^2(a^2b^2 - 4a^2b^2) = -6a^2b^2$. Nó khác $0$ vì $\operatorname{char} k \ne 2, 3$. Vậy các đường thẳng này có hai tiếp điểm.

Tất cả có $12 + 16 = 28$ tiếp tuyến kép, và $12$ trong số đó chỉ có một tiếp điểm.
:::

::: solution exr:pcrv-harnack
Chứng minh sau đây là đầy đủ, trừ hai sự kiện từ tôpô trong bài tập. Cận này là của Harnack [@harnack1876].

*Bước 1: một cận cho các cấp.* Trên $\mathbb{C}$ cho $F$ là đường cong trơn và $G$ là một dạng bậc $e$ mà $F$ không chia hết. Theo @exr:pcrv-product $F$ bất khả quy. Vậy $F$ và $G$ chỉ có hữu hạn điểm chung, và sau một phép đổi tọa độ không điểm nào trong số đó có $z = 0$. Cho $f$ và $g$ là các khử thuần nhất hóa và $B = \mathbb{C}[x, y]/(f, g)$. Đặt $S_n = 0$ với $n < 0$. Với $n \ge d + e$ hạt nhân của
$$ S_{n - d} \oplus S_{n - e} \to S_n , \qquad (P, Q) \mapsto PF + QG $$
gồm các cặp $(RG, -RF)$ với $R \in S_{n - d - e}$, vì $F$ và $G$ không có nhân tử chung. Vậy đối hạt nhân của nó có số chiều $\dim S_n - \dim S_{n - d} - \dim S_{n - e} + \dim S_{n - d - e} = de$. Các đa thức bậc nhiều nhất $n$ là các khử thuần nhất hóa của các dạng trong $S_n$. Vậy ảnh của chúng trong $B$ có số chiều nhiều nhất $de$. Điều này đúng với mọi $n$ lớn, vậy $\dim B \le de$.

Vành $B$ có số chiều hữu hạn, vậy nó là tích của các địa phương hóa của nó tại các không điểm chung $p$. Theo @prop:pcrv-local-ring địa phương hóa tại $p$ là $\mathcal{O}_{C, p}/(g)$. Nó có số chiều $\operatorname{ord}_p(G)$, vì $\mathcal{O}_{C, p}$ là một vành định giá rời rạc với trường thặng dư $\mathbb{C}$. Vậy
$$ \sum_p \operatorname{ord}_p(G) = \dim B \le de . $$

*Bước 2: tính chẵn lẻ.* Cho $O$ là một thành phần của đường cong thực. Ta gọi $O$ là một oval nếu nó nâng được thành một đường cong đóng $\widetilde{O}$ trên $S^2$. Cho $G$ là một dạng thực mà $F$ không chia hết. Ta khẳng định rằng tổng của $\operatorname{ord}_p(G)$ trên các điểm $p \in O$ là chẵn nếu $O$ là một oval.

Gần một điểm $p \in O$ chọn một đường thẳng thực $\ell$ đi qua $p$ không phải là tiếp tuyến. Theo định lý hàm ẩn đường cong thực có gần $p$ một tham số hóa giải tích thực $\gamma(t)$ trong một phần afin, với $\gamma(0) = p$ và $\gamma'(0) \ne 0$. Phần tuyến tính của $f$ tại $p$ triệt tiêu trên $\gamma'(0)$, vì $f(\gamma(t)) = 0$. Vậy $\gamma'(0)$ là hướng của tiếp tuyến, và $\ell(\gamma(t))$ có một không điểm đơn tại $t = 0$. Hàm $\ell$ là một phần tử đơn trị hóa, vậy $g = u\ell^r$ với $r = \operatorname{ord}_p(G)$ và $u(p) \ne 0$. Do đó $g(\gamma(t))$ có một không điểm cấp đúng $r$ tại $t = 0$. Vậy $G$ đổi dấu trên $\widetilde{O}$ tại $p$ khi và chỉ khi $r$ lẻ. Trên một đường cong đóng số lần đổi dấu của một hàm liên tục có hữu hạn không điểm là chẵn. Phép nâng ánh xạ $\widetilde{O}$ song ánh lên $O$. Vậy số các điểm $p \in O$ có cấp lẻ là chẵn, và khẳng định được chứng minh.

*Bước 3: cận.* Đặt $c = \frac{1}{2}(d - 1)(d - 2)$ và giả sử có ít nhất $c + 2$ thành phần. Các thành phần khác nhau không gặp nhau. Vậy theo sự kiện thứ hai nhiều nhất một trong số chúng không phải là một oval. Chọn các oval $O_1, \dots, O_{c + 1}$ và thêm một thành phần $O'$. Chọn một điểm trên mỗi $O_i$ và $d - 3$ điểm trên $O'$. Số các điểm này là
$$ c + 1 + d - 3 = \tfrac{1}{2}d(d - 1) - 1 = \dim S_{d - 2} - 1 . $$
Mỗi điểm thực cho một điều kiện tuyến tính với các hệ số thực. Vậy có một dạng thực $G \ne 0$ bậc $d - 2$ triệt tiêu tại tất cả các điểm đó. Vì $d - 2 < d$, dạng $F$ không chia hết $G$. Trên mỗi oval $O_i$ tổng các cấp là chẵn và khác $0$, vậy nó ít nhất là $2$. Cùng với các điểm trên $O'$ ta được
$$ \sum_p \operatorname{ord}_p(G) \ge 2(c + 1) + (d - 3) = d(d - 2) + 1 . $$
Điều này mâu thuẫn với cận $de$ của bước 1 với $e = d - 2$. Vậy có nhiều nhất $c + 1$ thành phần.
:::

::: solution exr:pcrv-compute
Một điểm kỳ dị của $y^2 = f(x)$ là một điểm $(r, 0)$ với một nghiệm bội $r$ của $f$, vì $2 \neq 0$ trong $\mathbb{F}_7$. Dời $r$ về $0$. Khi đó $a = 0$ và $g = -f$ trong @lem:pcrv-square. Vậy kiểu là $A_{m - 1}$, trong đó $m \ge 2$ là bội của nghiệm. Chương trình tìm được cùng các kiểu đó, và số các cặp như sau.

| Kiểu | $A_1$ | $A_2$ | $A_3$ | $A_4$ | $A_5$ |
| --- | --- | --- | --- | --- | --- |
| Số cặp | $14406$ | $2058$ | $294$ | $42$ | $7$ |

Để có công thức viết $f = (x - r)^mh$ với một $h$ monic bậc $6 - m$ và $h(r) \ne 0$. Có $7$ cách chọn $r$. Với $m < 6$ các giá trị $h(r)$ của $7^{6 - m}$ đa thức monic $h$ được phân bố đều, vì hạng tử tự do có thể chọn tùy ý. Vậy $6 \cdot 7^{5 - m}$ trong số đó có $h(r) \ne 0$. Điều này cho $7 \cdot 6 \cdot 7^{5 - m} = 6 \cdot 7^{6 - m}$ cặp cho kiểu $A_{m - 1}$. Với $m = 6$ ta có $h = 1$ và $7$ cặp.
:::

::: solution exr:pcrv-lean
Một đa thức monic bậc $2$ hoặc $3$ trên một miền nguyên là bất khả quy khi và chỉ khi nó không có nghiệm. Một nghiệm $g \in k[x]$ sẽ thỏa mãn $g^2 = x^3$, và khi đó $2\deg g = 3$.

```lean
import Mathlib.Algebra.Polynomial.SpecificDegree

open Polynomial

example {k : Type*} [Field k] :
    Irreducible (X ^ 2 - C (X ^ 3) : k[X][X]) := by
  have hm : (X ^ 2 - C (X ^ 3) : k[X][X]).Monic :=
    monic_X_pow_sub_C _ two_ne_zero
  have hd : (X ^ 2 - C (X ^ 3) : k[X][X]).natDegree = 2 :=
    natDegree_X_pow_sub_C _
  rw [hm.irreducible_iff_roots_eq_zero_of_degree_le_three hd.ge (by omega)]
  refine Multiset.eq_zero_of_forall_notMem fun g hg => ?_
  have h : g ^ 2 = X ^ 3 := by
    simpa [IsRoot, sub_eq_zero] using isRoot_of_mem_roots hg
  have h2 := congrArg natDegree h
  rw [natDegree_pow, natDegree_X_pow] at h2
  omega
```
:::

---
title: "Lời giải"
source: content/G7-algebraic-varieties/05-tangent-spaces-of-varieties/solutions.md
source_hash: "460c2e13"
translator: agent
reviewed_by: ""
---


## Tự kiểm tra

::: answer chk:tspc-opening
1. Với $v = (a, b)$ ta có $(1 + tb)^2 - (1 + ta)^3 = t(2b - 3a) + t^2(\dots)$. Vậy đường thẳng tiếp xúc khi và chỉ khi $2b = 3a$. Trong đặc số $2$ điều này là $a = 0$, và trong đặc số $3$ nó là $b = 0$.
2. Ta được $-2ta + t^2(a^2 + b^2)$. Nếu $\operatorname{char} k \ne 2$ thì không điểm ít nhất là kép đúng khi $a = 0$, tức là đường thẳng $x = 0$. Trong đặc số $2$ đa thức là $(x + y)^2$, và mọi đường thẳng đều có ít nhất một không điểm kép.
3. $F$ triệt tiêu trên cả đường thẳng, vậy không điểm tại $t = 0$ có cấp lớn hơn mọi số. Tại $(0, 0, 1)$ ta được $ta(1 + tc) - t^2b^2$, vậy các hướng tiếp xúc là các hướng với $a = 0$. Hướng $(0, 0, 1)$ là một trong số đó.
:::

::: answer chk:tspc-tangent
1. Iđêan là $(xy)$, với các đạo hàm $(y, x)$. Tại $(0, 0)$ chúng triệt tiêu, vậy $T_pX = k^2$. Tại $(1, 0)$ chúng là $(0, 1)$, vậy $T_pX = k \times \{ 0 \}$.
2. Ứng với $e_i$ là $f \mapsto \partial f/\partial x_i(p)$. Các lớp của $x_1 - p_1, \dots, x_n - p_n$ là cơ sở đối ngẫu, vậy lớp của $x_i - p_i$ là đối ngẫu với $e_i$.
3. Cho $f$ triệt tiêu trên ba trục. Khi đó $f(t, 0, 0) = 0$, vậy $f$ không có số hạng $cx$, và cũng như thế không có các số hạng $cy$ và $cz$. Vậy không gian tiếp xúc tại gốc tọa độ là $k^3$. Với một tập con đóng của $\mathbb{A}^2$ mọi không gian tiếp xúc có số chiều nhiều nhất là $2$. Một đẳng cấu bảo toàn các số chiều này.
:::

::: answer chk:tspc-differential
1. Ma trận có các hàng $(1, 0)$ và $(y, x)$. Với $x \ne 0$ nó khả nghịch, hạt nhân là $0$, và thớ là một điểm. Với $x = 0$ hạt nhân là $\{ 0 \} \times k$. Thớ là đường thẳng $x = 0$, và nó có cùng không gian tiếp xúc.
2. Không. Một $\varphi$ như thế là một đẳng cấu $X \to Z$ rồi đến phép nhúng của một tập con đóng $Z$. Vi phân của ánh xạ thứ nhất là một đẳng cấu, và vi phân của ánh xạ thứ hai là một phép nhúng. Vậy $d_p\varphi$ sẽ là đơn ánh.
3. Ta có $(E + tA)^2 = E + 2tA + t^2A^2$. Vậy vi phân là $A \mapsto 2A$ trên các ma trận có vết $0$. Trong đặc số $2$ nó bằng $0$.
:::

::: answer chk:tspc-smooth
1. Các đạo hàm của $y^2 - x^3 - x$ là $-3x^2 - 1$ và $2y$. Nếu $\operatorname{char} k \ne 2$ thì một điểm kỳ dị có $y = 0$, vậy $x = 0$ hoặc $x^2 = -1$. Khi đó đạo hàm thứ nhất là $-1$ hoặc $2$, và nó khác $0$. Vậy đường cong là trơn. Trong đặc số $2$ ta được $x^2 = 1$, vậy $x = 1$ và $y^2 = 0$. Điểm kỳ dị duy nhất là $(1, 0)$.
2. Hai mặt phẳng là trơn và chỉ gặp nhau tại gốc tọa độ, vậy $\operatorname{Sing} X = \{ 0 \}$ theo @eq:tspc-sing-union. Một đa thức triệt tiêu trên $X$ thì triệt tiêu trên bốn trục, vậy nó không có số hạng tuyến tính. Do đó $\dim T_0X = 4$, mặc dù $\dim_0 X = 2$.
3. Số chiều của các không gian tiếp xúc và số chiều của các đa tạp đều cộng lại: $\dim T_{(p,q)}(X \times Y) = \dim T_pX + \dim T_qY$, và $\dim_{(p,q)}(X \times Y) = \dim_p X + \dim_q Y$ theo @prop:vdim-product cho các thành phần. Cả hai hiệu $\dim T_pX - \dim_p X$ và $\dim T_qY - \dim_q Y$ đều không âm. Vậy tổng của chúng bằng $0$ khi và chỉ khi cả hai bằng $0$.
:::

::: answer chk:tspc-parameters
1. Tiếp tuyến là $p_1v_1 + p_2v_2 = 0$. Dạng tuyến tính $v_1$ khác $0$ trên nó khi và chỉ khi $p_2 \ne 0$. Vậy $x - p_1$ là một tham số địa phương tại mọi điểm trừ $(1, 0)$ và $(-1, 0)$.
2. Ta bắt đầu với $y = u + \dots$ và thế nó vào $y = u + y^3$. Điều này cho $y = u + u^3 + \dots$, rồi $y^3 = u^3 + 3u^5 + \dots$. Vậy $T(y) = u + u^3 + 3u^5 + \dots$.
3. Số chiều là $2 + 2 - 3 = 1$, và không gian tiếp xúc là đường thẳng mà hai mặt phẳng tiếp xúc gặp nhau.
:::

::: answer chk:tspc-bertini
1. Các đạo hàm tại $[1 : 1 : 1]$ là $(1, -2, 1)$, vậy $\mathbb{T}_pX$ là đường thẳng $x - 2y + z = 0$. Các điểm của $X$ là $[s^2 : st : t^2]$. Đường thẳng $ax + by + cz = 0$ gặp $X$ tại các không điểm của $as^2 + bst + ct^2$. Chỉ có một không điểm khi và chỉ khi $b^2 = 4ac$. Các đường thẳng này là các tiếp tuyến.
2. Các đạo hàm là $dx^{d - 1}, dy^{d - 1}, dz^{d - 1}$. Nếu $d \ne 0$ trong $k$ thì chúng không có không điểm chung, và dạng này là trơn. Nếu đặc số $p$ chia hết $d$ thì dạng này là một lũy thừa bậc $p$, và nó kỳ dị.
3. Cho $o$ là đỉnh. Với $p \ne o$ mặt phẳng tiếp xúc $\mathbb{T}_pX$ chứa $o$. Vậy một mặt phẳng $H$ với $o \notin H$ không chứa $\mathbb{T}_pX$ nào với $p \in H$, và $X \cap H$ là trơn theo @prop:tspc-transversal. Trong chứng minh hạng của $J(a)$ phải là $n - r$ tại mọi điểm. Tại $o$ hạng này là $0$. Vậy các định thức con triệt tiêu tại các cặp $(o, H)$ với *mọi* mặt phẳng $H$, và chúng xác định một tập đóng có số chiều $3$. Bản thân tập $Z$ không chứa cặp $(o, H)$ nào, vì $\mathbb{T}_oX = \mathbb{P}^3$ không nằm trong mặt phẳng nào. Số chiều của nó là $2$, nhưng nó không đóng. Chứng minh cần một tập đóng có số chiều nhiều nhất là $n - 1 = 2$.
:::

::: answer chk:tspc-dual
1. Sai khác một nhân tử, dạng này có ma trận $A$ với $a_{13} = a_{31} = 1$, $a_{22} = -2$ và các số không ở những chỗ khác. Trong $A^{-1}$ phần tử $-2$ trở thành $-1/2$. Vậy $C^*$ là $2uw - v^2/2 = 0$, tức là $v^2 = 4uw$. Tiếp tuyến tại $[1 : 1 : 1]$ là $[1 : -2 : 1]$, và $4 = 4$.
2. Với $X = \{ p \}$ ta có $\mathbb{T}_pX = \{ p \}$, và $X^*$ là tập mọi siêu phẳng đi qua $p$, một siêu phẳng trong $\check{\mathbb{P}}^n$. Với một đường thẳng $X$ trong $\mathbb{P}^2$ mỗi không gian tiếp xúc là $X$, vậy $X^*$ là một điểm.
3. Vi phân là $(y, x)$, và $W$ là gốc tọa độ, trong mọi đặc số. Các thớ trên $q \ne 0$ là trơn. Thớ trên $0$ là hợp của hai trục, và nó kỳ dị. Vậy $V$ lớn nhất là $\mathbb{A}^1 \setminus \{ 0 \}$.
:::

::: answer chk:tspc-link-g4
1. Đó là các hàm $x_i - p_i$ với $i \le n$. Nếu chúng triệt tiêu trên một vectơ của $T_pX$ thì các tọa độ khác của vectơ này cũng triệt tiêu, vì $B$ khả nghịch. Vậy các phần tuyến tính của chúng là một cơ sở của $(T_pX)^*$.
2. Tại một điểm thực $p$ ta có thể chọn các $f_j$ trong số các phần tử sinh thực. Định lý hàm ẩn cho các biến thực cho một bản đồ với $n$ tọa độ thực. Vậy tập các điểm thực là rỗng hoặc là một đa tạp $n$ chiều. Với $x^2 + y^2 + 1 = 0$ nó rỗng.
:::

## Bài tập

::: solution exr:tspc-cone
Đa thức $xy - z^3$ có bậc $1$ theo $x$, và $y$ và $z^3$ không có nhân tử chung. Vậy nó bất khả quy, và nó sinh ra $I(X)$. Các đạo hàm của nó là $(y, x, -3z^2)$. Tại gốc tọa độ chúng triệt tiêu, và $T_0X = k^3$. Tại $(1, 1, 1)$ ta được $T_pX = \{ v : v_1 + v_2 = 3v_3 \}$. Trong đặc số $3$ đó là $v_1 + v_2 = 0$.

Không gian tiếp xúc tại $(x, y, z)$ cũng là không gian ấy khi và chỉ khi $(y, x, -3z^2) = s(1, 1, -3)$ với $s \ne 0$. Vậy $x = y = s$, và phương trình của $X$ cho $z^3 = s^2$.

- Nếu $\operatorname{char} k \ne 3$ thì cũng có $z^2 = s$. Khi đó $z^3 = z^4$ với $z \ne 0$, vậy $z = 1$ và $s = 1$. Chỉ chính điểm $(1, 1, 1)$ có không gian tiếp xúc này.
- Trong đặc số $3$ tọa độ thứ ba không cho điều kiện nào. Viết $s = t^3$. Khi đó $z^3 = t^6$, vậy $z = t^2$. Các điểm là $(t^3, t^3, t^2)$ với $t \ne 0$, cả một đường cong trên $X$.
:::

::: solution exr:tspc-singular-cubic
Ta có $x^3 - 3x + 2 = (x - 1)^2(x + 2)$. Đây không phải là một bình phương trong $k[x]$, vì bậc của nó lẻ. Vậy $f = y^2 - x^3 + 3x - 2$ là bất khả quy, và nó sinh ra iđêan của đường cong. Các đạo hàm của nó là $-3x^2 + 3$ và $2y$.

*Đặc số khác $2$ và $3$.* Ở đây $y = 0$ và $x = \pm 1$. Với $x = -1$ vế phải là $4 \ne 0$. Vậy $(1, 0)$ là điểm kỳ dị duy nhất.

*Đặc số $3$.* Đạo hàm thứ nhất bằng $0$, và $y = 0$. Vì $2 = -1$, vế phải là $(x - 1)^3$. Vậy $x = 1$.

*Đặc số $2$.* Đạo hàm thứ hai bằng $0$. Đạo hàm thứ nhất cho $x^2 = 1$, vậy $x = 1$, và khi đó $y^2 = 0$. Trong mọi trường hợp điểm kỳ dị là $(1, 0)$.

Với $x = 1 + u$ phương trình là $y^2 = u^2(u + 3)$. Nếu $\operatorname{char} k \ne 2, 3$ thì các số hạng bậc thấp nhất là $y^2 - 3u^2$, một tích của hai dạng tuyến tính khác nhau. Đó là một điểm nút. Trong đặc số $3$ ta được điểm lùi $y^2 = u^3$. Trong đặc số $2$ ta được $y^2 = u^3 + u^2$, hay $(y - u)^2 = u^3$, cũng là một điểm lùi.
:::

::: solution exr:tspc-umbrella
Đặt $F = x^2w - y^2z$. Nó có bậc $1$ theo $w$, và $x^2$ và $y^2z$ không có nhân tử chung. Vậy $F$ bất khả quy, và các điểm kỳ dị của mặt là các không điểm chung của $F$ và các đạo hàm của nó. Các đạo hàm theo $x, y, z, w$ là
$$ 2xw , \quad -2yz , \quad -y^2 , \quad x^2 . $$
Hai đạo hàm cuối cho $x = y = 0$. Khi đó các đạo hàm khác cũng triệt tiêu, và $F = 0$. Vậy tập các điểm kỳ dị là đường thẳng $x = y = 0$, trong mọi đặc số.
:::

::: solution exr:tspc-cusp-map
Theo @eq:tspc-jacobian, $d_t\varphi$ là cột $(2t, 3t^2)$. Cho $t \ne 0$. Trong đặc số $2$ phần tử thứ hai khác $0$, và trong mọi đặc số khác phần tử thứ nhất khác $0$. Vậy $d_t\varphi$ là đơn ánh. Các đạo hàm $(-3x^2, 2y)$ của phương trình $y^2 - x^3$ tại $(t^2, t^3)$ không cùng bằng $0$, vì cùng lý do. Vậy $T_{\varphi(t)}C$ có số chiều $1$, và $d_t\varphi$ là một đẳng cấu.

Với $t = 0$ vi phân bằng $0$, vậy nó không đơn ánh. Vì $T_{(0,0)}C = k^2$, nó không toàn ánh.
:::

::: solution exr:tspc-product
Các không gian tiếp xúc chỉ phụ thuộc vào các lân cận afin. Vậy cho $X \subseteq \mathbb{A}^m$ và $Y \subseteq \mathbb{A}^n$ là afin. Theo @eq:tspc-jacobian vi phân của các phép chiếu là các phép chiếu tọa độ của $k^{m + n}$ lên $k^m$ và $k^n$. Vậy ánh xạ của mệnh đề là $(v, w) \mapsto (v, w)$. Nó là đơn ánh, và ta phải chứng tỏ rằng mọi cặp $(v, w)$ với $v \in T_pX$ và $w \in T_qY$ nằm trong $T = T_{(p,q)}(X \times Y)$.

Cấu xạ $X \to X \times Y$, $x \mapsto (x, q)$, có vi phân $v \mapsto (v, 0)$. Vậy $(v, 0) \in T$. Tương tự $y \mapsto (p, y)$ cho $(0, w) \in T$. Vì $T$ là một không gian vectơ, $(v, w) \in T$.
:::

::: solution exr:tspc-chain
Đặt $q = \varphi(p)$ và $u = \psi(q)$. Với các hàm ta có $(\psi \circ \varphi)^* = \varphi^* \circ \psi^*$. Vậy các ánh xạ cảm sinh thỏa mãn cùng quy tắc trên
$$ \mathfrak{m}_u/\mathfrak{m}_u^2 \to \mathfrak{m}_q/\mathfrak{m}_q^2 \to \mathfrak{m}_p/\mathfrak{m}_p^2 . $$
Các ánh xạ đối ngẫu đảo ngược thứ tự của một phép hợp thành, và điều này cho quy tắc dây chuyền. Theo ngôn ngữ các phép đạo hàm, $D \circ (\psi \circ \varphi)^* = (D \circ \varphi^*) \circ \psi^*$.

Phép kéo lùi của ánh xạ đồng nhất là ánh xạ đồng nhất, vậy vi phân của nó là ánh xạ đồng nhất. Nếu $\varphi$ có cấu xạ ngược $\psi$ thì $d_q\psi \circ d_p\varphi$ và $d_p\varphi \circ d_q\psi$ là các ánh xạ đồng nhất. Nếu $\varphi$ là hằng thì một hàm triệt tiêu tại $q$ có kéo lùi là $0$. Vậy $\varphi^*$ bằng $0$ trên $\mathfrak{m}_q$, và $d_p\varphi = 0$.
:::

::: solution exr:tspc-orthogonal
1. Ta có $(E + tA)^{\mathsf{T}}(E + tA) - E = t(A^{\mathsf{T}} + A) + t^2A^{\mathsf{T}}A$. Vậy các phần tuyến tính của $n^2$ phương trình tại $E$ là các phần tử của $A^{\mathsf{T}} + A$. Do đó $T_E\mathrm{O}_n(k)$ nằm trong không gian các ma trận với $A^{\mathsf{T}} = -A$. Vì $2 \ne 0$, đường chéo của chúng bằng $0$, và các phần tử nằm trên đường chéo là tự do. Vậy số chiều của không gian này là $n(n - 1)/2$.

   Ma trận $A^{\mathsf{T}}A - E$ là đối xứng. Vậy $\mathrm{O}_n(k)$ được cho bởi $n(n + 1)/2$ phương trình trong $\mathbb{A}^{n^2}$, và theo @cor:vdim-many-equations mỗi thành phần có số chiều ít nhất là $n^2 - n(n + 1)/2 = n(n - 1)/2$. Cùng với @eq:tspc-dim-bound ta được
   $$ \frac{n(n - 1)}{2} \le \dim_E \mathrm{O}_n(k) \le \dim T_E\mathrm{O}_n(k) \le \frac{n(n - 1)}{2} . $$
   Vậy tất cả bằng nhau, và $E$ là một điểm trơn.
2. Ở đây $\mathrm{O}_1(k) = \{ a : a^2 = 1 \} = \{ 1 \}$, vì $a^2 - 1 = (a - 1)^2$. Không gian tiếp xúc của nó là $0$. Nhưng mọi ma trận $1 \times 1$ đều thỏa mãn $A^{\mathsf{T}} = -A$. Phương trình $a^2 - 1$ không sinh ra iđêan $(a - 1)$.
:::

::: solution exr:tspc-linear-space
Ta chọn tọa độ sao cho không gian con tuyến tính $\Lambda$ được cho bởi $x_{m + 1} = \dots = x_n = 0$. Vì $F \ne 0$, ta có $m < n$. Mỗi đơn thức của $F$ chứa một trong các biến $x_{m + 1}, \dots, x_n$, vì $F$ triệt tiêu trên $\Lambda$. Vậy $F = \sum_{i > m} x_iG_i$ với các đa thức $G_i$ là $0$ hoặc là các dạng bậc $d - 1 \ge 1$. Tại các điểm của $\Lambda$ ta có $F = 0$, và
$$ \frac{\partial F}{\partial x_j} = 0 \ \text{ với } j \le m , \qquad \frac{\partial F}{\partial x_i} = G_i \ \text{ với } i > m . $$
Trên $\Lambda \cong \mathbb{P}^m$ có $n - m$ đa thức $G_i$, và chúng có một không điểm chung theo @cor:vdim-many-equations, vì $n - m \le m$. Tại điểm này $F$ và mọi đạo hàm của nó triệt tiêu.

Cho $X \subseteq \mathbb{P}^3$ là một mặt trơn có mọi thành phần đều có số chiều $2$. Khi đó $I(X) = (F)$ với một dạng $F$ (@exr:vdim-codimension-one). Dạng $F$ này không có nhân tử bội, vậy nó là một dạng trơn (@prop:tspc-smooth-form). Ở đây $n = 3$. Một mặt phẳng có $m = 2 \ge 3/2$. Vậy nếu $X$ chứa một mặt phẳng thì $\deg F = 1$, và $X$ là chính mặt phẳng này.
:::

::: solution exr:tspc-euler
1. Tại một không điểm chung $a$ của các đạo hàm, @eq:tspc-euler cho $d \cdot F(a) = 0$. Vì $d \ne 0$ trong $k$, $F(a) = 0$. Vậy $F$ kỳ dị tại $[a]$. Chiều ngược lại là định nghĩa.
2. Vì $d = 0$ trong $k$, các đạo hàm là $z^{d - 1}$, $-y^{d - 2}z$ và $y^{d - 1} - z^{d - 2}x$. Đạo hàm thứ nhất cho $z = 0$. Vì $d \ge 3$, đạo hàm thứ ba cho $y = 0$. Vậy $[1 : 0 : 0]$ là không điểm chung duy nhất, và dạng này có giá trị $1$ ở đó. Vậy nó là một dạng trơn.
3. Đặt $q = [a]$ và $e = d/p$. Các đạo hàm của $G^p$ là $pG^{p - 1} \, \partial G/\partial x_j = 0$. Vậy $F + G^p$ và $F$ có cùng các đạo hàm, và ta chỉ cần $G(a)^p = -F(a)$. Nếu $F(a) = 0$, lấy $G = \ell^e$ với một dạng tuyến tính $\ell \ne 0$ triệt tiêu tại $a$. Nếu không, lấy một dạng tuyến tính $\ell$ với $\ell(a) = 1$ và $c \in k$ với $c^p = -F(a)$, và đặt $G = c\ell^e$.
:::

::: solution exr:tspc-one-equation
Cho $A = \mathcal{O}_{\mathbb{A}^n,p}$, với iđêan cực đại $\mathfrak{m}$, và đặt $I = I(X)A$. Khi đó $\mathcal{O}_{X,p} = A/I$, và $A$ là một vành địa phương chính quy có số chiều $n$ (A7, @prop:rlr-polynomial-local). Với một đa thức $f$ có $f(p) = 0$ ta có $f \in \mathfrak{m}^2$ khi và chỉ khi $d_pf = 0$, theo @thm:tspc-cotangent cho $\mathbb{A}^n$.

*Từ 2 suy ra 1.* Ta có $\mathcal{O}_{X,p} = A/(f)$ với $f \notin \mathfrak{m}^2$. Theo A7, @cor:rlr-hypersurface, vành này chính quy. Số chiều của nó là $n - 1$, vì $A$ là một miền nguyên và $f \ne 0$. Vậy $p$ là trơn và $\dim_p X = n - 1$.

*Từ 1 suy ra 2.* Vành $A/I$ là chính quy có số chiều $n - 1$. Theo A7, @prop:rlr-quotient, phần 2, $I$ được sinh bởi một phần $u_1, \dots, u_i$ của một hệ tham số chính quy. Theo phần 1 số chiều của $A/I$ là $n - i$. Vậy $i = 1$ và $I = (u_1)$ với $u_1 \notin \mathfrak{m}^2$. Một phần tử của $I$ có dạng $f/h$ với $f \in I(X)$ và $h(p) \ne 0$. Cho $u_1 = f/h$. Vì $h$ khả nghịch trong $A$, $f$ cũng sinh ra $I$, và $f \notin \mathfrak{m}^2$. Vậy $d_pf \ne 0$.
:::

::: solution exr:tspc-determinantal
*Hạng nhiều nhất là $r - 1$.* Cho $A \in M_{r - 1}$. Ma trận $A + tE_{ij}$ có hạng nhiều nhất là $r$ với mọi $t$, vì $tE_{ij}$ có hạng nhiều nhất là $1$. Vậy mỗi $f \in I(M_r)$ thỏa mãn $f(A + tE_{ij}) = 0$ với mọi $t$, và $d_Af(E_{ij}) = 0$. Do đó $T_AM_r$ chứa mọi $E_{ij}$, và nó là toàn bộ không gian có số chiều $mn$. Nhưng $mn - \dim M_r = (m - r)(n - r) > 0$ theo @prop:vdim-determinantal. Vậy $A$ là kỳ dị.

*Hạng $r$.* Tập $M_r \setminus M_{r - 1}$ là mở trong $M_r$ và không rỗng. Theo @thm:tspc-smooth-dense nó chứa một điểm trơn $A_0$ của $M_r$. Với mỗi ma trận $A$ khác có hạng $r$ có các ma trận khả nghịch $g$ và $h$ với $A = gA_0h$. Ánh xạ $B \mapsto gBh$ là một đẳng cấu $M_r \to M_r$ đưa $A_0$ đến $A$. Vậy $A$ là một điểm trơn.
:::

::: solution exr:tspc-finite-iso
Phát biểu có tính địa phương trên $Y$. Vậy cho $Y$ là afin, $A = k[Y]$ và $B = k[X]$, một đại số hữu hạn trên $A$. Vì $\varphi$ là toàn ánh, $\varphi^* : A \to B$ là đơn ánh, và ta xem $A$ là một vành con của $B$. Ta chứng tỏ $A = B$. Cho $q \in Y$ với iđêan cực đại $\mathfrak{n} \subseteq A$, và cho $p$ là điểm nằm trên $q$.

*Địa phương hóa của $B$.* Cho $B_{\mathfrak{n}}$ là vành $B$ với các mẫu số trong $A \setminus \mathfrak{n}$. Đó là một đại số hữu hạn trên vành địa phương $A_{\mathfrak{n}} = \mathcal{O}_{Y,q}$. Vậy mỗi iđêan cực đại của nó cắt $A_{\mathfrak{n}}$ theo iđêan cực đại (A7, @prop:intx-field). Các iđêan này ứng với các điểm của $X$ nằm trên $q$, và chỉ có $p$. Vậy $B_{\mathfrak{n}}$ là địa phương, và nó là $\mathcal{O}_{X,p}$.

*Nakayama hai lần.* Vì $d_p\varphi$ là đơn ánh, ánh xạ đối ngẫu $\mathfrak{m}_q/\mathfrak{m}_q^2 \to \mathfrak{m}_p/\mathfrak{m}_p^2$ là toàn ánh. Vậy $\mathfrak{m}_p = \mathfrak{m}_q\mathcal{O}_{X,p} + \mathfrak{m}_p^2$. Theo bổ đề Nakayama (A6, @thm:jrad-nakayama) cho $\mathcal{O}_{X,p}$-môđun $\mathfrak{m}_p$ ta được $\mathfrak{m}_p = \mathfrak{m}_q\mathcal{O}_{X,p}$. Vì $\mathcal{O}_{X,p} = k + \mathfrak{m}_p$, điều này cho $\mathcal{O}_{X,p} = \mathcal{O}_{Y,q} + \mathfrak{m}_q\mathcal{O}_{X,p}$. Bây giờ $\mathcal{O}_{X,p}$ là một môđun hữu hạn sinh trên $\mathcal{O}_{Y,q}$. Dùng bổ đề Nakayama lần thứ hai ta được $\mathcal{O}_{X,p} = \mathcal{O}_{Y,q}$.

Vậy phép nhúng $A \to B$ trở thành toàn ánh sau khi địa phương hóa tại mỗi iđêan cực đại của $A$. Theo A7, @prop:lclz-exact-local, nó là toàn ánh. Do đó $A = B$, và $\varphi$ là một đẳng cấu trên $Y$.

Ánh xạ lên đường cong có điểm lùi là song ánh và hữu hạn, nhưng vi phân của nó tại $t = 0$ là $0$.
:::

::: solution exr:tspc-group
Cho $g, h \in G$ và $c = hg^{-1}$. Ánh xạ $x \mapsto cx$ là một cấu xạ, vì nó là $x \mapsto (c, x)$ rồi đến phép nhân. Ánh xạ ngược của nó là $x \mapsto c^{-1}x$. Vậy nó là một đẳng cấu $G \to G$, và nó đưa $g$ đến $h$. Theo @thm:tspc-smooth-dense $G$ có một điểm trơn. Vậy mọi điểm đều trơn.

Theo @prop:tspc-one-component mỗi điểm chỉ nằm trên một thành phần, vậy các thành phần rời nhau. Đẳng cấu này đưa thành phần đi qua $g$ đến thành phần đi qua $h$. Vậy hai thành phần này có cùng số chiều.
:::

::: solution exr:tspc-pencil
Theo @cor:vdim-many-equations $X$ không rỗng, và mỗi thành phần có số chiều ít nhất là $n - 2$. Cho $p = [v] \in X$. Hai hàng đạo hàm tại $v$ là $(2v_i)$ và $(2a_iv_i)$. Giả sử chúng phụ thuộc tuyến tính. Khi đó có $\lambda$ và $\mu$, không cùng bằng $0$, với $(\lambda + \mu a_i)v_i = 0$ với mọi $i$. Nếu $\mu = 0$ thì $v = 0$, và điều này sai. Nếu $\mu \ne 0$ thì $\lambda + \mu a_i = 0$ với nhiều nhất một $i$, vì các $a_i$ khác nhau. Vậy đúng một $v_i$ khác $0$. Điều này mâu thuẫn với $\sum v_i^2 = 0$. Do đó hai hàng độc lập, và $\dim \mathbb{T}_pX \le n - 2$. Theo @eq:tspc-dim-bound và chặn dưới, $\dim_p X = n - 2 = \dim \mathbb{T}_pX$. Vậy $X$ là trơn có số chiều thuần $n - 2$.

Bây giờ cho $n = 3$, $a_0 = a_1$ và $b_i = a_i - a_0 \ne 0$ với $i = 2, 3$. Trên $X$ ta có $b_2x_2^2 + b_3x_3^2 = 0$. Đó là hợp của hai mặt phẳng $x_2 = \pm cx_3$ với $c^2 = -b_3/b_2 \ne 0$. Trong mỗi mặt phẳng, với các tọa độ $x_0, x_1, x_3$, phương trình thứ nhất là $x_0^2 + x_1^2 + (c^2 + 1)x_3^2 = 0$. Ở đây $c^2 + 1 \ne 0$, vì $a_2 \ne a_3$. Vậy $X$ là hợp của hai đường conic trơn trong hai mặt phẳng khác nhau. Cả hai đều chứa các điểm $[1 : \pm\mathrm{i} : 0 : 0]$, trong đó $\mathrm{i}^2 = -1$. Theo @prop:tspc-one-component các điểm này là kỳ dị trên $X$.
:::

::: solution exr:tspc-biduality
Đặt $r = \dim X$, cho $X_0$ là tập các điểm trơn của $X$, và
$$ C = \{ (p, H) : p \in X_0 , \ \mathbb{T}_pX \subseteq H \} , \qquad C_X = \overline{C} . $$
1. Như trong chứng minh của @thm:tspc-bertini, $C$ đóng trong $X_0 \times \check{\mathbb{P}}^n$, vì $J(a)$ có hạng $n - r$ trên $X_0$. Theo @thm:mrat-complete phép chiếu $C \to X_0$ biến các tập đóng thành các tập đóng. Các thớ của nó là các không gian tuyến tính có số chiều $n - r - 1 \ge 0$. Theo @thm:vdim-irreducible $C$ là bất khả quy, và $\dim C = r + (n - r - 1) = n - 1$. Điều tương tự đúng với bao đóng của nó. Ảnh của $C_X$ trong $\check{\mathbb{P}}^n$ là đóng, và ảnh của $C$ trù mật trong đó. Vậy nó là $X^*$.
2. Theo @lem:tspc-generic-surjective cho cấu xạ trội $C \to X^*$ có một tập mở khác rỗng $C' \subseteq C$ với ba tính chất tại mỗi điểm $c = (p, H) \in C'$. Điểm $c$ trơn trên $C$, $H$ trơn trên $X^*$, và $T_cC \to T_HX^*$ là toàn ánh.

   Cho $p = [a]$, và cho $h$ là vectơ hệ số của $H$. Chọn $i$ và $j$ với $a_i \ne 0$ và $h_j \ne 0$. Ta có thể giả thiết $a_i = 1$ và $h_j = 1$, và ta làm việc trong các bản đồ $x_i = 1$ và $y_j = 1$. Ở đó $C$ gồm các cặp $(x, y)$ những vectơ trong $k^{n + 1}$, và hàm $\sum_l x_ly_l$ triệt tiêu trên $C$. Vậy một vectơ tiếp xúc $(v, w)$ của $C$ tại $c$ thỏa mãn
   $$ \sum_l h_lv_l + \sum_l a_lw_l = 0 . $$
   Ở đây $v$ là một vectơ tiếp xúc của $X$ tại $p$ trong bản đồ. Theo @lem:tspc-chart điểm $[a + v]$ nằm trong $\mathbb{T}_pX \subseteq H$. Vì cũng có $p \in H$, $\sum_l h_lv_l = 0$. Vậy $\sum_l a_lw_l = 0$. Theo tính toàn ánh điều này đúng với mọi $w \in T_HX^*$. Vì cũng có $\sum_l a_lh_l = 0$, @lem:tspc-chart cho thấy $\mathbb{T}_HX^*$ nằm trong siêu phẳng $\sum_l a_ly_l = 0$ của $\check{\mathbb{P}}^n$. Đó là tập mọi $H'$ với $p \in H'$.
3. Đa tạp $X^*$ là bất khả quy vì là ảnh của $C_X$, và số chiều của nó nhiều nhất là $n - 1$. Vậy phần 1 đúng với $X^*$, và $C_{X^*}$ là bất khả quy có số chiều $n - 1$. Theo phần 2, $(H, p) \in C_{X^*}$ với mọi $(p, H) \in C'$. Tập $C'$ trù mật trong $C_X$. Vậy sau khi đổi chỗ hai nhân tử ta có $C_X \subseteq C_{X^*}$. Cả hai đều bất khả quy và đóng với cùng số chiều, vậy chúng bằng nhau (@exr:vdim-proper-subset). Ảnh của $C_X$ trong $\mathbb{P}^n$ là đóng và chứa $X_0$, vậy nó là $X$. Ảnh của $C_{X^*}$ trong $\mathbb{P}^n$ là $X^{**}$ theo phần 1. Do đó $X^{**} = X$.
:::

::: solution exr:tspc-kleiman
Đặt $r = \dim X$, $s = \dim Y$ và $m = \dim G = (n + 1)^2$. Xét $\mu : G \times X \to \mathbb{P}^n$, $\mu(g, x) = gx$, và $W = \mu^{-1}(Y)$.

*Vi phân của $\mu$.* Cố định $x = [a]$. Ánh xạ $\omega : G \to \mathbb{P}^n$, $g \mapsto gx$, là $g \mapsto ga \in k^{n + 1} \setminus \{ 0 \}$ rồi đến $b \mapsto [b]$. Vi phân của ánh xạ thứ nhất là $A \mapsto Aa$, và nó là toàn ánh lên $k^{n + 1}$. Ánh xạ thứ hai có một nghịch đảo phải gần mỗi điểm: trên $U_i$ lấy vectơ có tọa độ thứ $i$ bằng một giá trị cố định $c \ne 0$. Theo quy tắc dây chuyền vi phân của nó là toàn ánh. Vậy $d_g\omega$ là toàn ánh. Theo @prop:tspc-product và tính tuyến tính,
$$ d_{(g,x)}\mu(\alpha, v) = d_g\omega(\alpha) + d_xg(v) \qquad (\alpha \in T_gG , \ v \in T_xX) , $$
trong đó $g$ cũng ký hiệu ánh xạ $x \mapsto gx$ của $\mathbb{P}^n$.

*$W$ là trơn.* Cho $(g, x) \in W$ và $y = gx$. Vì $\dim T_yY = s$, gần $y$ có các hàm chính quy $f_1, \dots, f_{n - s}$ triệt tiêu trên $Y$ và có các phần tuyến tính tại $y$ độc lập. Tập không điểm của chúng chứa $Y$, và không gian tiếp xúc của tập này tại $y$ có số chiều nhiều nhất là $s$. Theo @eq:tspc-dim-bound nó trơn với số chiều $s$ tại $y$, và theo @prop:tspc-one-component nó bằng $Y$ gần $y$. Vậy gần $(g, x)$ tập $W$ là tập không điểm của $n - s$ hàm $\mu^*f_j$ trên $G \times X$. Theo @cor:vdim-many-equations các thành phần của nó có số chiều ít nhất là $m + r - n + s$. Các phần tuyến tính $d_yf_j \circ d\mu$ độc lập, vì $d\mu$ là toàn ánh. Hạt nhân chung của chúng là $K = d\mu^{-1}(T_yY)$, có số chiều $m + r - n + s$. Nó chứa $T_{(g,x)}W$. Vậy $W$ trơn tại $(g, x)$, và $T_{(g,x)}W = K$.

*$g$ tổng quát.* Nếu $W = \emptyset$, lấy $V = G$. Nếu không, cho $W_1, \dots, W_l$ là các thành phần của $W$. Theo @prop:tspc-one-component chúng rời nhau, vậy mỗi thành phần là mở trong $W$ và trơn. Nếu $W_i \to G$ không trội, cho $V_i$ là phần bù của bao đóng của ảnh của nó. Nếu nó trội, cho $V_i$ là tập mở của @thm:tspc-generic-smooth. Đặt $V = V_1 \cap \dots \cap V_l$.

Cho $g \in V$, và cho $y = gx$ là một điểm chung của $gX$ và $Y$. Khi đó $(g, x)$ nằm trên một thành phần $W_i$ trội lên $G$, và $T_{(g,x)}W \to T_gG$ là toàn ánh. Vậy với mỗi $\alpha \in T_gG$ có một vectơ $v \in T_xX$ với $(\alpha, v) \in K$, tức là $d_g\omega(\alpha) + d_xg(v) \in T_yY$. Vì $d_xg(v) \in T_y(gX)$, ta được $d_g\omega(\alpha) \in T_y(gX) + T_yY$. Vế trái chạy khắp $T_y\mathbb{P}^n$. Vậy $T_y(gX) + T_yY = T_y\mathbb{P}^n$. Đa tạp $gX$ là trơn, vì nó đẳng cấu với $X$. Vậy $gX$ và $Y$ cắt nhau hoành tại $y$.
:::

::: solution exr:tspc-cubic-count
1. *$F$ có một nhân tử bội.* Khi đó $F = L^2M$ với các dạng tuyến tính $L$ và $M$ trên bao đóng đại số. Ánh xạ Frobenius $a \mapsto a^q$ trên các hệ số giữ nguyên $F$. Theo tính phân tích duy nhất nó giữ nguyên $L$ sai khác một nhân tử hằng. Nếu một hệ số của $L$ là $1$ thì nó giữ nguyên $L$, vậy $L$ có các hệ số trong $\mathbb{F}_q$. Đường thẳng $V(L)$ có các điểm trên $\mathbb{F}_q$, và $F$ kỳ dị ở đó.

   *$F$ không có nhân tử bội.* Nếu $F$ bất khả quy thì nó có nhiều nhất một điểm kỳ dị. Đường thẳng đi qua hai điểm kỳ dị sẽ gặp đường cong bậc $3$ tại hai không điểm kép, vậy nó sẽ là một thành phần. Nếu $F$ là tích của một dạng tuyến tính và một dạng toàn phương bất khả quy thì các điểm kỳ dị là các điểm chung của một đường thẳng và một đường conic trơn, và có nhiều nhất hai điểm. Nếu $F$ là tích của ba dạng tuyến tính thì các điểm kỳ dị là các điểm chung của hai trong ba đường thẳng, và có nhiều nhất ba điểm. Vậy số các điểm kỳ dị là $1$, $2$ hoặc $3$. Ánh xạ Frobenius $[x : y : z] \mapsto [x^q : y^q : z^q]$ hoán vị chúng. Vậy với một $e \le 3$ nào đó lũy thừa thứ $e$ của nó giữ cố định một trong các điểm đó. Điểm này có tọa độ trong $\mathbb{F}_{q^e}$.
2. Theo phần 1 chỉ cần kiểm tra các điểm trên ba trường. Chương trình (`Cubics` trong tệp của chương này) làm điều này cho mỗi dạng.

| $q$ | số dạng | trơn | kỳ dị | tỉ lệ các dạng kỳ dị |
| --- | --- | --- | --- | --- |
| $2$ | $1023$ | $336$ | $687$ | $0.672$ |
| $3$ | $29524$ | $16848$ | $12676$ | $0.429$ |

Theo @prop:tspc-general-hypersurface các dạng kỳ dị là một siêu mặt bất khả quy trong $\mathbb{P}^9$, vậy với $q$ lớn tỉ lệ này gần bằng $1/q$ (@sec:vdim-computing). Với $q = 2$ và $q = 3$ nó vẫn lớn hơn $1/q$ lần lượt là $0.17$ và $0.10$. Số các dạng trơn là $2 \cdot 168$ và $3 \cdot 5616$. Ở đây $168$ và $5616$ là cấp của các nhóm $\mathrm{PGL}_3(\mathbb{F}_q)$ với $q = 2$ và $q = 3$.
:::

::: solution exr:tspc-fermat-lean
Theo `key` đạo hàm theo $x_i$ có giá trị $3v_i^2$ tại $v$. Vì $3 \ne 0$, nó bằng $0$ khi và chỉ khi $v_i = 0$.

```lean
import Mathlib.Algebra.MvPolynomial.PDeriv

open MvPolynomial in
example {K : Type*} [Field K] (h3 : (3 : K) ≠ 0) (v : Fin 3 → K) :
    (∀ i, eval v (pderiv i (∑ j, X j ^ 3 : MvPolynomial (Fin 3) K)) = 0) ↔ v = 0 := by
  have key : ∀ i, eval v (pderiv i (∑ j, X j ^ 3 : MvPolynomial (Fin 3) K)) = 3 * v i ^ 2 := by
    intro i
    simp [Derivation.leibniz_pow, pderiv_X, Pi.single_apply]
  simp only [key]
  simp [h3, funext_iff]
```
:::

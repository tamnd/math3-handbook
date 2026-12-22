---
title: "Lời giải"
source: content/A7-commutative-algebra/07-principal-ideal-theorem/solutions.md
source_hash: "c4b00a2d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:kpit-opening
1. Với $(x, y, z, w) = (s^3, s^2 t, s t^2, t^3)$, ta có $xz - y^2 = s^4 t^2 - s^4 t^2 = 0$, $xw - yz = s^3 t^3 - s^3 t^3 = 0$ và $yw - z^2 = s^2 t^4 - s^2 t^4 = 0$.
2. Trên $y = z = 0$, cả $xz - y^2$ và $yw - z^2$ đều triệt tiêu. Mặt bậc hai thứ ba trở thành $xw = 0$, nên đường thẳng cắt nó tại $(1 : 0 : 0 : 0)$ và $(0 : 0 : 0 : 1)$.
:::

::: answer chk:kpit-avoidance
1. Lấy $x + y^2$. Như các hạng tử $y^2$ và $x$ cho thấy, phần tử này không nằm trong $(x)$ và không nằm trong $(y)$. Theo môđun $x + y$ ta có thể đặt $y = -x$, và $x + x^2 \neq 0$ trong $k[x]$.
2. Một iđêan nguyên tố chứa $x^2$ thì chứa $x$, và $(x)$ là một iđêan nguyên tố chứa $(x^2, xy)$. Vậy $(x)$ là iđêan nguyên tố tối tiểu duy nhất trên iđêan này, và độ cao là $\operatorname{ht}((x)) = 1$.
:::

::: answer chk:kpit-principal
1. Đó là các iđêan nguyên tố $(2)$ và $(3)$, mỗi iđêan có độ cao $1$ nhờ xích $(0) \subsetneq (p)$.
2. Một phần tử lũy linh nằm trong mọi iđêan nguyên tố. Vậy các iđêan nguyên tố tối tiểu trên $(x)$ là các iđêan nguyên tố tối tiểu của $A$, và chúng có độ cao $0$.
:::

::: answer chk:kpit-height
1. Theo @thm:kpit-height, độ cao không quá $2$. Vành là một miền nguyên, nên độ cao $0$ nghĩa là $\mathfrak{p} = (0)$, điều chỉ xảy ra khi $f = g = 0$. Cả hai giá trị còn lại đều xảy ra: $(x_1)$ là tối tiểu trên $(x_1, x_1)$, và $(x_1, x_2)$ là tối tiểu trên chính nó.
2. Nếu mọi $x_i$ đều nằm trong $\mathfrak{q}$ thì $\mathfrak{q}$ là một iđêan nguyên tố với $I \subseteq \mathfrak{q} \subsetneq \mathfrak{p}$, và $\mathfrak{p}$ không còn tối tiểu trên $I$.
:::

::: answer chk:kpit-converse
1. Có. Iđêan nguyên tố duy nhất tối tiểu trên $(x)$ là $(x)$, có độ cao $1$, và $x + y^2 \notin (x)$. Khi đó $(x, x + y^2) = (x, y^2)$ có căn là $(x, y)$.
2. Không. Chứng minh chọn $x_2$ nằm ngoài các iđêan nguyên tố tối tiểu của $(x_1)$, mà $x^2 \in (x)$. Thật vậy $(x, x^2) = (x)$, và iđêan nguyên tố tối tiểu $(x)$ của nó có độ cao $1$, không phải $2$.
:::

::: answer chk:kpit-consequences
1. Một miền iđêan chính là Noether, và mọi iđêan của nó đều là iđêan chính, trong đó có các iđêan nguyên tố có độ cao $1$. Vậy nó là một miền phân tích duy nhất.
2. Trong $\mathbb{Z}[x]$, xích $(0) \subsetneq (2)$ cho $(0) \subsetneq (2) \subsetneq (2, x)$. Chuyển sang $\mathbb{Z}[x][y]$ theo cùng cách đó, ta được $(0) \subsetneq (2) \subsetneq (2, x) \subsetneq (2, x, y)$.
:::

::: answer chk:kpit-examples
1. Thay $y^2$ bởi $xz$ biến $x y^2 w$ thành $x^2 z w$, thuộc loại $x^i z w^j$ với $i = 2$ và $j = 1$. Cả hai có cùng ảnh $s^3 \cdot s^4 t^2 \cdot t^3 = s^6 \cdot s t^2 \cdot t^3 = s^7 t^5$.
2. Xích $(0) \subsetneq (x_4) \subsetneq (x_4, x_5) \subsetneq (x_4, x_5, x_6) = \mathfrak{p}_3$ gồm các iđêan nguyên tố của $A$ nằm trong $\mathfrak{p}_3$, nên chúng không giao với $S$. Theo @thm:lclz-prime-correspondence, các mở rộng của chúng lên $S^{-1}A$ lập thành một xích iđêan nguyên tố có độ dài $3$.
:::

::: answer chk:kpit-fibres
1. Ở đây $\mathfrak{m}B = t^2 B$ và $B/\mathfrak{m}B \cong k[t]/(t^2)$, có chiều $0$. Khi đó @eq:kpit-fibre trở thành $1 \le 1 + 0$, với dấu bằng.
2. Một iđêan nguyên tố của $B$ nằm trên $\mathfrak{m}$ thì chứa $\mathfrak{m}B = (x)$. Các iđêan nguyên tố của $k[x, u]$ nằm trong $(x, u)$ và chứa $x$ là $(x)$, và các iđêan $(x, g)$ với $g \in k[u]$ bất khả quy thỏa $g(0) = 0$. Điều kiện này nghĩa là $g = u$ sai khác một phần tử khả nghịch. Vậy các iđêan nguyên tố đó là $(x)$ và $(x, u)$.
:::

## Bài tập

::: solution exr:kpit-heights-xyz
Cả hai iđêan đều nguyên tố, với các vành thương $k[y, z]$ và $k[z]$. Xích $(0) \subsetneq (x) \subsetneq (x, y)$ cho các độ cao ít nhất là $1$ và $2$, và @thm:kpit-height cho các độ cao nhiều nhất là $1$ và $2$. Vậy $\operatorname{ht}((x)) = 1$ và $\operatorname{ht}((x, y)) = 2$. Theo @cor:nlst-polynomial-dimension, các vành thương có chiều $2$ và $1$. Trong cả hai trường hợp, @eq:kpit-height-dim xảy ra dấu bằng, $1 + 2 = 2 + 1 = 3$.
:::

::: solution exr:kpit-heights-z
Các iđêan nguyên tố tối tiểu trên $(6)$ là $(2)$ và $(3)$, mỗi iđêan có độ cao $1$, nên $\operatorname{ht}((6)) = 1$. Iđêan $(2, x)$ của $\mathbb{Z}[x]$ là tối đại, vì $\mathbb{Z}[x]/(2, x) \cong \mathbb{F}_2$. Xích $(0) \subsetneq (2) \subsetneq (2, x)$ cho độ cao ít nhất là $2$, và @thm:kpit-height cho độ cao nhiều nhất là $2$. Vậy $\operatorname{ht}((2, x)) = 2$.
:::

::: solution exr:kpit-principal-prime
Cho $\mathfrak{p}$ là tối tiểu trên $(x)$. Theo @thm:kpit-principal, $\operatorname{ht}(\mathfrak{p}) \le 1$. Vì $A$ là miền nguyên nên $(0)$ là nguyên tố, và $(0) \subsetneq \mathfrak{p}$ vì $x \neq 0$ nằm trong $\mathfrak{p}$. Vậy $\operatorname{ht}(\mathfrak{p}) = 1$. Nếu $\mathfrak{p} = (x)$ là một iđêan nguyên tố chính khác không thì $x$ không khả nghịch và $\mathfrak{p}$ là tối tiểu trên $(x)$, nên nó có độ cao $1$.
:::

::: solution exr:kpit-avoidance
Quy nạp theo $n$. Với $n = 1$ không có gì phải chứng minh. Cho $n \ge 2$. Nếu $I$ nằm trong hợp của $n - 1$ iđêan trong số đó thì giả thiết quy nạp áp dụng được cho chúng. Trái lại, với mỗi $j$ chọn $a_j \in I$ nằm ngoài mọi $I_i$ với $i \neq j$. Khi đó $a_j \in I_j$.

Với $n = 2$, đặt $a = a_1 + a_2 \in I$. Nếu $a \in I_1$ thì $a_2 = a - a_1 \in I_1$, điều này sai. Tương tự $a \notin I_2$.

Với $n \ge 3$, iđêan $I_n$ là nguyên tố. Đặt $a = a_n + a_1 a_2 \cdots a_{n - 1} \in I$. Nếu $a \in I_n$ thì $a_1 \cdots a_{n - 1} \in I_n$, nên có một $a_i$ với $i < n$ nằm trong iđêan nguyên tố $I_n$, điều này sai. Nếu $a \in I_j$ với $j < n$ thì $a_1 \cdots a_{n - 1} \in I_j$ vì $a_j \in I_j$, nên $a_n \in I_j$, điều này sai.

Trong cả hai trường hợp, $a \in I$ không nằm trong $I_j$ nào. Điều này mâu thuẫn với $I \subseteq I_1 \cup \dots \cup I_n$.
:::

::: solution exr:kpit-avoidance-fails
Vành $A$ có cơ sở $1, x, y$ trên $\mathbb{F}_2$, với $x^2 = xy = y^2 = 0$. Vậy $\mathfrak{m} = \{0, x, y, x + y\}$. Một bội của $x$ có dạng $(a + bx + cy)x = ax$ với $a \in \mathbb{F}_2$, nên $(x) = \{0, x\}$. Tương tự $(y) = \{0, y\}$ và $(x + y) = \{0, x + y\}$. Hợp của chúng là $\mathfrak{m}$, tập này có bốn phần tử và không nằm trong iđêan nào trong số đó. Các iđêan này không nguyên tố: $y \cdot y = 0$ nằm trong $(x)$ trong khi $y$ thì không, và tương tự cho các iđêan còn lại. Vậy không iđêan nào trong ba iđêan là nguyên tố, trong khi dạng mạnh hơn của @exr:kpit-avoidance chỉ cho phép nhiều nhất hai iđêan không nguyên tố.
:::

::: solution exr:kpit-local-finite
1. Mọi iđêan nguyên tố đều nằm trong $\mathfrak{m}$, nên mọi xích iđêan nguyên tố kéo dài được thành một xích kết thúc tại $\mathfrak{m}$, và $\dim A = \operatorname{ht}(\mathfrak{m})$. Iđêan $\mathfrak{m}$ hữu hạn sinh vì $A$ là Noether. Vậy $\mathfrak{m}/\mathfrak{m}^2$ có chiều hữu hạn $d$ trên $k$, và theo A6, @prop:jrad-minimal-generators, $\mathfrak{m}$ có một hệ sinh gồm $d$ phần tử. Vì $\mathfrak{m}$ là tối tiểu trên chính nó, @thm:kpit-height cho $\operatorname{ht}(\mathfrak{m}) \le d$.
2. Một iđêan nguyên tố $\mathfrak{p}$ được sinh bởi hữu hạn phần tử, chẳng hạn $n$ phần tử, và là tối tiểu trên chính nó. Vậy $\operatorname{ht}(\mathfrak{p}) \le n$ theo @thm:kpit-height.
:::

::: solution exr:kpit-height-dim
1. Như trong @ex:kpit-two-components, các iđêan nguyên tố tối tiểu của $A$ là $(x)$ và $(y, z)$, nên $\operatorname{ht}(I) = 0$. Vành $A/I$ là $k[x]$ địa phương hóa tại $(x)$, có chiều $1$. Vành $A/(x)$ là $k[y, z]$ địa phương hóa tại $(y, z)$, có chiều $2$. Mọi xích iđêan nguyên tố đều kéo dài được xuống dưới để bắt đầu tại một iđêan nguyên tố tối tiểu, và $\dim A/(y, z) = 1$, nên $\dim A = 2$. Bây giờ $0 + 1 < 2$.
2. Một iđêan nguyên tố khác không $\mathfrak{p}$ thỏa mãn $(0) \subsetneq \mathfrak{p} \subseteq \mathfrak{m}$. Nếu $\mathfrak{p} \neq \mathfrak{m}$ thì xích này có độ dài $2$. Vậy các iđêan nguyên tố của $A$ là $(0)$ và $\mathfrak{m}$. Với $I = 0$, cả hai vế của @eq:kpit-height-dim đều bằng $1$. Với một iđêan thực sự $I \neq 0$, iđêan nguyên tố duy nhất chứa $I$ là $\mathfrak{m}$, nên $\operatorname{ht}(I) = 1$ và $\dim A/I = 0$. Một lần nữa cả hai vế đều bằng $1$.
:::

::: solution exr:kpit-xy-zw
Xem $f = xy - zw$ như một đa thức bậc $1$ theo $x$ trên $R = k[y, z, w]$, với các hệ số $y$ và $-zw$. Nếu $f = gh$ thì tổng các bậc theo $x$ bằng $1$, nên có một nhân tử, chẳng hạn $h$, nằm trong $R$. Khi đó $h$ chia hết $y$ và $zw$, mà ước chung duy nhất của chúng trong miền phân tích duy nhất $R$ là các phần tử khả nghịch. Vậy $f$ bất khả quy. Vành $k[x, y, z, w]$ là một miền phân tích duy nhất theo A4, @thm:pring-ufd, nên $f$ là nguyên tố theo A4, @prop:ufd-ufd-irreducible-prime. Theo @prop:kpit-principal-prime, $(f)$ có độ cao $1$.
:::

::: solution exr:kpit-nonzerodivisor
1. Theo @thm:lclz-prime-correspondence, các iđêan nguyên tố của $A_{\mathfrak{p}}$ tương ứng với các iđêan nguyên tố của $A$ nằm trong $\mathfrak{p}$, và $\mathfrak{p}$ là iđêan duy nhất như vậy. Vậy $\mathfrak{p}A_{\mathfrak{p}}$ là iđêan nguyên tố duy nhất của $A_{\mathfrak{p}}$, do đó là căn lũy linh của nó. Cho $a \neq 0$ trong $\mathfrak{p}$. Khi đó $a/1$ lũy linh, nên $s a^n = 0$ với một $s \notin \mathfrak{p}$ và một $n \ge 1$ nào đó. Lấy $n$ nhỏ nhất sao cho có một $s$ như vậy. Đặt $b = s a^{n - 1}$. Khi đó $b \neq 0$: với $n = 1$ đây là $s \neq 0$, và với $n \ge 2$ điều này suy ra từ cách chọn $n$. Vì $ab = 0$, phần tử $a$ là một ước của không.
2. Cho $\mathfrak{p}$ là tối tiểu trên $(x)$. Khi đó $\operatorname{ht}(\mathfrak{p}) \le 1$ theo @thm:kpit-principal. Nếu $\operatorname{ht}(\mathfrak{p}) = 0$ thì $\mathfrak{p}$ là một iđêan nguyên tố tối tiểu của $A$ chứa $x$, nên theo phần 1, $x$, vốn khác $0$, là một ước của không, điều này sai. Vậy mọi iđêan nguyên tố tối tiểu trên $(x)$ đều có độ cao $1$. Theo @prop:prsp-minimal-exist, các iđêan nguyên tố như vậy tồn tại vì $(x) \neq A$. Do đó $\operatorname{ht}((x)) = 1$.
:::

::: solution exr:kpit-height-quotient
1. Viết $x = x_1$, $\bar A = A/(x)$ và $\bar{\mathfrak{p}} = \mathfrak{p}/(x)$, và cho $h = \operatorname{ht}(\bar{\mathfrak{p}})$. Theo @cor:kpit-local-finite, số này hữu hạn. Theo @thm:kpit-converse trong vành Noether $\bar A$, có $y_1, \dots, y_h \in \mathfrak{p}$ mà $\bar{\mathfrak{p}}$ là một iđêan nguyên tố tối tiểu trên các lớp của chúng. Cho $\mathfrak{q}$ là một iđêan nguyên tố với $(x, y_1, \dots, y_h) \subseteq \mathfrak{q} \subseteq \mathfrak{p}$. Khi đó $\mathfrak{q}/(x)$ là một iđêan nguyên tố của $\bar A$ chứa các lớp của các $y_i$ và nằm trong $\bar{\mathfrak{p}}$, nên $\mathfrak{q} = \mathfrak{p}$. Vậy $\mathfrak{p}$ là tối tiểu trên $h + 1$ phần tử, và $\operatorname{ht}(\mathfrak{p}) \le h + 1$ theo @thm:kpit-height.
2. Trường hợp $n = 1$ là phần 1. Với $n \ge 2$, phần 1 cho $\operatorname{ht}(\mathfrak{p}) \le \operatorname{ht}(\mathfrak{p}/(x_1)) + 1$. Trong vành Noether $A/(x_1)$, iđêan nguyên tố $\mathfrak{p}/(x_1)$ chứa các lớp của $x_2, \dots, x_n$. Thương của $A/(x_1)$ theo các lớp đó là $A/I$, và ảnh của $\mathfrak{p}$ ở đó là $\mathfrak{p}/I$. Theo giả thiết quy nạp, $\operatorname{ht}(\mathfrak{p}/(x_1)) \le \operatorname{ht}(\mathfrak{p}/I) + n - 1$. Cộng lại ta được khẳng định. Khi $\mathfrak{p}$ là tối tiểu trên $I$, vế phải bằng $n$, và ta tìm lại được @thm:kpit-height.
:::

::: solution exr:kpit-converse-ideals
Đặt $J_i = (x_1, \dots, x_i)$, với $J_0 = (0)$. Ta lần lượt chọn $x_1, x_2, \dots$ sao cho mọi iđêan nguyên tố tối tiểu trên $J_i$ đều có độ cao đúng bằng $i$. Với $i = 0$, đó là các iđêan nguyên tố tối tiểu của $A$, có độ cao $0$.

Cho $i < n$ và giả sử $J_i$ đã được chọn. Theo @thm:prsp-components, chỉ có hữu hạn iđêan nguyên tố $\mathfrak{q}_1, \dots, \mathfrak{q}_r$ tối tiểu trên $J_i$, mỗi iđêan có độ cao $i < n$. Nếu $I \subseteq \mathfrak{q}_j$ thì $\operatorname{ht}(I) \le \operatorname{ht}(\mathfrak{q}_j) = i$, điều này sai. Theo @prop:kpit-avoidance có $x_{i + 1} \in I$ nằm ngoài mọi $\mathfrak{q}_j$. Cho $\mathfrak{Q}$ là một iđêan nguyên tố tối tiểu trên $J_{i + 1}$. Theo @prop:prsp-minimal-exist nó chứa một $\mathfrak{q}_j$ nào đó, và chứa ngặt vì $x_{i + 1} \in \mathfrak{Q}$. Một xích có độ dài $i$ bên dưới $\mathfrak{q}_j$ kéo dài được bằng $\mathfrak{Q}$, nên $\operatorname{ht}(\mathfrak{Q}) \ge i + 1$. Định lý @thm:kpit-height cho $\operatorname{ht}(\mathfrak{Q}) \le i + 1$.

Vì $J_i \subseteq I \neq A$ nên có các iđêan nguyên tố tối tiểu trên $J_i$, do đó $\operatorname{ht}(J_i) = i$ với mỗi $i \le n$.
:::

::: solution exr:kpit-ufd
*Từ tính phân tích duy nhất.* Cho $\mathfrak{p}$ là một iđêan nguyên tố có độ cao $1$ và $a \neq 0$ trong $\mathfrak{p}$. Khi đó $a$ không khả nghịch, và là tích của các phần tử bất khả quy, mà theo A4, @prop:ufd-ufd-irreducible-prime các phần tử này là nguyên tố. Một trong số chúng, $\pi$, nằm trong $\mathfrak{p}$. Vậy $(0) \subsetneq (\pi) \subseteq \mathfrak{p}$ với $(\pi)$ nguyên tố, và $\operatorname{ht}(\mathfrak{p}) = 1$ buộc $\mathfrak{p} = (\pi)$.

*Phân tích tồn tại.* Giả sử có một phần tử khác không và không khả nghịch không phải là tích của các phần tử bất khả quy. Vì $A$ là Noether, trong các iđêan $(a)$ với $a$ như vậy có một iđêan tối đại. Phần tử $a$ này không bất khả quy, nên $a = bc$ với $b$ và $c$ không khả nghịch. Nếu $(a) = (b)$ thì $b = ad$ với một $d$ nào đó, và $a = adc$ cho $dc = 1$, điều này sai. Vậy $(a) \subsetneq (b)$, và tương tự $(a) \subsetneq (c)$. Do tính tối đại, $b$ và $c$ là tích của các phần tử bất khả quy, và khi đó $a$ cũng vậy, mâu thuẫn.

*Phần tử bất khả quy là nguyên tố.* Cho $a$ bất khả quy. Theo @prop:prsp-minimal-exist có một iđêan nguyên tố $\mathfrak{p}$ tối tiểu trên $(a)$, và theo @prop:kpit-principal-prime nó có độ cao $1$. Theo giả thiết, $\mathfrak{p} = (\pi)$. Khi đó $a = \pi c$, và $c$ khả nghịch vì $a$ bất khả quy và $\pi$ không khả nghịch. Vậy $(a) = (\pi)$ là nguyên tố.

Theo A4, @prop:ufd-prime-criterion, $A$ là một miền phân tích duy nhất.
:::

::: solution exr:kpit-polynomial-bound
1. Theo @thm:lclz-fibre, các iđêan nguyên tố của $A[x]$ nằm trên một iđêan nguyên tố $\mathfrak{p}$ của $A$ tương ứng, kể cả quan hệ bao hàm, với các iđêan nguyên tố của $A[x] \otimes_A k(\mathfrak{p}) \cong k(\mathfrak{p})[x]$. Đây là một miền iđêan chính, và các xích của nó có nhiều nhất hai iđêan nguyên tố.
2. Chặn dưới trong chứng minh của @thm:kpit-polynomial đúng với mọi vành. Giả sử $\dim A = r$ hữu hạn. Một xích gồm $m + 1$ iđêan nguyên tố của $A[x]$ co về nhiều nhất $r + 1$ iđêan nguyên tố phân biệt của $A$, vì các co này lập thành một xích. Theo phần 1, mỗi iđêan đó là co của nhiều nhất hai iđêan nguyên tố của xích. Vậy $m + 1 \le 2(r + 1)$, và $m \le 2r + 1$. Nếu $\dim A = \infty$ thì không có gì phải chứng minh.
3. Chỉ có chặn trên dùng đến giả thiết đó. Nó cần @cor:kpit-local-finite cho độ cao hữu hạn $d$ và @thm:kpit-converse trong vành địa phương Noether $A_{\mathfrak{p}}$. Nó cũng cần @thm:kpit-height trong $A_{\mathfrak{p}}[x]$, vành này là Noether theo A4, @thm:noeth-hilbert-basis.
:::

::: solution exr:kpit-nagata
Viết $V_i$ cho khối biến thứ $i$, nên $\mathfrak{p}_i = (V_i)$. Một đa thức nằm trong $\mathfrak{p}_i$ khi và chỉ khi mỗi hạng tử của nó chứa một biến của $V_i$. Vậy một $f$ khác không chỉ nằm trong $\mathfrak{p}_i$ với hữu hạn giá trị $i$, cụ thể là khi $V_i$ có biến chung với các biến của $f$.

1. Trường hợp $J = 0$ là hiển nhiên. Cho $f \neq 0$ trong $J$, và cho $F$ là tập hữu hạn các $i$ với $f \in \mathfrak{p}_i$. Giả sử $J \not\subseteq \mathfrak{p}_i$ với mọi $i \in F$, và chọn $h_i \in J \setminus \mathfrak{p}_i$. Cho $A'$ là vành đa thức theo hữu hạn biến xuất hiện trong $f$ và các $h_i$, và $J'$ là iđêan của $A'$ sinh bởi các phần tử này. Mọi $g \in J'$ đều nằm trong $J$, nên nằm trong một $\mathfrak{p}_i$ nào đó, và khi đó nằm trong iđêan nguyên tố $\mathfrak{p}_i \cap A'$. Với hữu hạn khối $V_i$ có biến chung với các biến của $A'$, iđêan nguyên tố này là thực sự và khác không. Với các khối còn lại, $\mathfrak{p}_i \cap A' = 0$, iđêan này nằm trong các iđêan kia. Vậy $J'$ nằm trong một hợp hữu hạn các iđêan nguyên tố của $A'$, và theo @prop:kpit-avoidance nó nằm trong một trong số đó, chẳng hạn $\mathfrak{p}_i \cap A'$. Khi đó $f \in \mathfrak{p}_i$, nên $i \in F$, và $h_i \in \mathfrak{p}_i$, mâu thuẫn.
2. Theo @thm:lclz-prime-correspondence, các iđêan nguyên tố của $B = S^{-1}A$ đến từ các iđêan nguyên tố của $A$ không giao với $S$, tức là nằm trong $\bigcup_i \mathfrak{p}_i$. Theo phần 1, đó là các iđêan nguyên tố nằm trong một $\mathfrak{p}_i$ nào đó. Các khối khác nhau cho các $\mathfrak{p}_i$ không so sánh được với nhau, nên các iđêan tối đại của $B$ là các $\mathfrak{p}_i B$. Một phần tử khác không $f/s$ nằm trong $\mathfrak{p}_i B$ khi và chỉ khi $f \in \mathfrak{p}_i$, nên nó chỉ nằm trong hữu hạn iđêan trong số đó.
3. Địa phương hóa $B$ tại $\mathfrak{p}_i B$ làm khả nghịch $A \setminus \mathfrak{p}_i$, nên $B_{\mathfrak{p}_i B} \cong A_{\mathfrak{p}_i}$. Các đa thức khác không theo các biến ngoài $V_i$ nằm ngoài $\mathfrak{p}_i$. Nghịch đảo chúng trước, ta được $L[V_i]$, trong đó $L$ là trường các thương của vành đa thức theo các biến đó. Vậy $A_{\mathfrak{p}_i}$ là địa phương hóa của $L[V_i]$ tại iđêan nguyên tố $(V_i)$. Nó là Noether theo A4, @thm:noeth-hilbert-basis và @prop:lclz-noetherian. Theo @prop:lclz-height, chiều của nó là độ cao của $(V_i)$ trong $L[V_i]$. Độ cao này bằng $i$. Xích các iđêan sinh bởi $j$ biến đầu tiên của $V_i$ có độ dài $i$, và @thm:kpit-height cho độ cao không quá $i$.
4. Cho $I_1 \subseteq I_2 \subseteq \dots$ là các iđêan của $R$. Nếu tất cả đều bằng $0$ thì không có gì phải chứng minh. Trái lại, chọn $f \neq 0$ trong một $I_N$ nào đó, và cho $\mathfrak{m}_1, \dots, \mathfrak{m}_r$ là các iđêan tối đại chứa $f$. Với mỗi $j$, xích $(I_n)_{\mathfrak{m}_j}$ dừng trong vành Noether $R_{\mathfrak{m}_j}$, chẳng hạn từ $n_j$ trở đi. Tại mọi iđêan tối đại $\mathfrak{m}$ khác, ảnh của $f$ khả nghịch, nên $(I_n)_{\mathfrak{m}} = R_{\mathfrak{m}}$ với $n \ge N$. Cho $n_0$ là số lớn nhất trong $N, n_1, \dots, n_r$. Với $n \ge n_0$, môđun $I_n/I_{n_0}$ triệt tiêu tại mọi iđêan tối đại, nên nó bằng $0$ theo @prop:lclz-exact-local. Vậy xích dừng, và $R$ là Noether. Theo phần 2 và 3, $B$ thỏa mãn các giả thiết này, nên nó là Noether. Theo @prop:lclz-height và phần 3, iđêan tối đại $\mathfrak{p}_i B$ của nó có độ cao $i$, nên $\dim B = \infty$.
:::

::: solution exr:kpit-not-noetherian
1. Ánh xạ $A \to D$, $f \mapsto f(0)$, là toàn ánh, vì $D \subseteq A$ như các hằng số. Hạt nhân của nó là $\mathfrak{q} = sK[s]$, vì mọi đa thức không có hạng tử hằng đều nằm trong $A$. Vì $D$ là miền nguyên nên $\mathfrak{q}$ là nguyên tố. Iđêan $\mathfrak{m}$ là hạt nhân của ánh xạ lên $D/tD \cong k$, nên nó là tối đại.
2. Phần tử $t$ nằm trong $\mathfrak{m}$. Nếu $f \in \mathfrak{m}$ thì $f/t \in K[s]$ có hạng tử hằng $f(0)/t \in D$, nên $f/t \in A$ và $f \in tA$. Vậy $\mathfrak{m} = tA$ là nguyên tố và tối tiểu trên $(t)$. Ngoài ra $0 \neq s \in \mathfrak{q}$, và $\mathfrak{q} \subsetneq \mathfrak{m}$ vì $t \notin \mathfrak{q}$. Vậy $(0) \subsetneq \mathfrak{q} \subsetneq \mathfrak{m}$, và $\operatorname{ht}(\mathfrak{m}) \ge 2$.
3. Vành $A$ không phải Noether. Mỗi $s/t^n$ nằm trong $A$, và $s/t^n = t \cdot s/t^{n + 1}$, nên $(s/t^n) \subseteq (s/t^{n + 1})$. Nếu $s/t^{n + 1} = g \cdot s/t^n$ với $g \in A$ thì $g = 1/t$ trong miền nguyên $K[s]$, nhưng $g(0) = 1/t \notin D$. Vậy xích $(s) \subsetneq (s/t) \subsetneq (s/t^2) \subsetneq \dots$ không bao giờ dừng.
:::

::: solution exr:kpit-krull-argument
1. Các iđêan của vành $A/(x)$ là các $A$-môđun con, nên $A/(x)$ là vành Artin. Theo @thm:nart-akizuki các iđêan nguyên tố của nó đều tối đại, nên $\mathfrak{m}$ là iđêan nguyên tố duy nhất của $A$ chứa $x$, và $x \notin \mathfrak{q}$. Đặt $J_n = \mathfrak{q}^{(n)} + (x)$. Các iđêan này giảm dần, và mỗi $A/J_n$ là một thương của $A/(x)$. Theo @thm:flen-length-additive, các độ dài $\ell(A/J_n)$ không giảm và không vượt quá $\ell(A/(x))$. Vậy chúng là hằng số từ một $N$ nào đó trở đi, và khi đó $\ell(J_n/J_{n + 1}) = 0$, cũng theo @thm:flen-length-additive. Vậy $J_n = J_{n + 1}$ với $n \ge N$.
2. Cho $a \in \mathfrak{q}^{(n)}$ và viết $a = b + cx$ với $b \in \mathfrak{q}^{(n + 1)}$. Khi đó $cx \in \mathfrak{q}^{(n)}$. Theo @prop:pdec-symbolic, kết quả không cần điều kiện xích nào, iđêan này là $\mathfrak{q}$-nguyên sơ, và $x \notin \mathfrak{q}$, nên $c \in \mathfrak{q}^{(n)}$. Do đó $M = \mathfrak{q}^{(n)}/\mathfrak{q}^{(n + 1)}$ thỏa mãn $M = xM \subseteq \mathfrak{m}M$. Môđun này hữu hạn sinh, nên $M = 0$ theo bổ đề Nakayama (A6, @thm:jrad-nakayama).
3. Lấy một $n$ như vậy, và đặt $\mathfrak{n} = \mathfrak{q}A_{\mathfrak{q}}$. Theo định nghĩa lũy thừa ký hiệu và @lem:lclz-ideals, $\mathfrak{q}^{(n)}A_{\mathfrak{q}} = \mathfrak{n}^n$, và tương tự cho $n + 1$. Vậy $\mathfrak{n}^n$ hữu hạn sinh và bằng $\mathfrak{n}^{n + 1} = \mathfrak{n} \cdot \mathfrak{n}^n$. Bổ đề Nakayama trong vành địa phương $A_{\mathfrak{q}}$ cho $\mathfrak{n}^n = 0$. Do đó $\mathfrak{n}$ là iđêan nguyên tố duy nhất của $A_{\mathfrak{q}}$, và $\operatorname{ht}(\mathfrak{q}) = 0$.
4. Trong một vành Noether, ta địa phương hóa tại $\mathfrak{p}$ như trong chứng minh của @thm:kpit-principal. Mọi iđêan đều hữu hạn sinh, và $A/(x)$ có độ dài hữu hạn như trong bài. Vậy mọi iđêan nguyên tố nằm ngặt dưới $\mathfrak{p}$ đều có độ cao $0$, và $\operatorname{ht}(\mathfrak{p}) \le 1$. Trong ví dụ, theo phần 2 của @exr:kpit-not-noetherian, $A_{\mathfrak{m}}/(t) \cong A/\mathfrak{m} = k$ có độ dài $1$. Iđêan nguyên tố $\mathfrak{q}A_{\mathfrak{m}}$ nằm ngặt trong $\mathfrak{m}A_{\mathfrak{m}}$ và chứa $s \neq 0$, nên độ cao của nó ít nhất là $1$ trong miền nguyên $A_{\mathfrak{m}}$. Theo phần 3, chỉ có hữu hạn lũy thừa ký hiệu của nó là hữu hạn sinh.
:::

::: solution exr:kpit-compute
Với $(xy, xz)$, chương trình liệt kê các tập $\{x\}$ và $\{y, z\}$, nên các iđêan nguyên tố tối tiểu là $(x)$ và $(y, z)$ và độ cao là $1$. Tập không điểm là mặt phẳng $x = 0$ cùng với trục $x$. Với $(xy, yz, xz)$, chương trình liệt kê $\{x, y\}$, $\{x, z\}$ và $\{y, z\}$, nên độ cao là $2$. Tập không điểm là hợp của ba trục tọa độ. Ma trận có các hàng $(x, y, z, w)$ và $(y, z, w, v)$ có $\binom{4}{2} = 6$ định thức con:
$$ xz - y^2 , \quad xw - yz , \quad xv - yw , \quad yw - z^2 , \quad yv - zw , \quad zv - w^2 . $$
Các định thức con này triệt tiêu trên nón trên đường cong chuẩn tắc hữu tỉ $(s^4 : s^3 t : s^2 t^2 : s t^3 : t^4)$ trong không gian xạ ảnh bốn chiều. Việc chúng xác định đúng nón này được phát biểu ở đây mà không chứng minh.
:::

::: solution exr:kpit-lean
Iđêan `Ideal.span {x}` là iđêan chính, và Mathlib tự tìm ra instance này. Định lý `Ideal.height_le_one_of_isPrincipal_of_mem_minimalPrimes` chính là @thm:kpit-principal.

```lean
import Mathlib

example (R : Type*) [CommRing R] [IsNoetherianRing R] (x : R) (p : Ideal R)
    (hp : p ∈ (Ideal.span {x}).minimalPrimes) : p.height ≤ 1 :=
  Ideal.height_le_one_of_isPrincipal_of_mem_minimalPrimes _ p hp
```
:::

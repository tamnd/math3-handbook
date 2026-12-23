---
title: "Lời giải"
source: content/G13-schemes/11-flat-morphisms/solutions.md
source_hash: "59d21f45"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:flm-opening
1. Ta có $x^3y^2 = (xy)^2x = t^2x$ và $xy = t$. Vậy phần tử đó là $t \cdot 1 + t^2 \cdot x + 1 \cdot y^4$.
2. Khi và chỉ khi $c \neq 0$. Khi đó $xy - c$ là bất khả quy. Với $c = 0$ ta có $x \cdot y = 0$. Tính phẳng không thấy sự khác nhau: vành có cùng một cơ sở trên $k$ trong cả hai trường hợp.
3. Vành là $k[t, 1/t]$, một địa phương hóa của $k[t]$, nên nó phẳng. Chỉ có thớ trên $t = 0$ là rỗng.
4. Lớp của $tx - 1$. Nó bị triệt tiêu bởi $t$, và nó khác $0$, vì $tx - 1$ không phải là một bội của $t^2x - t$.
:::

::: answer chk:flm-flat
1. Môđun $\mathbb{Z}/6$ có phần tử xoắn khác không, nên nó không phẳng trên $\mathbb{Z}$. Với $A = \mathbb{Z} \times \mathbb{Z}$, môđun $A/I = \mathbb{Z} \times 0$ là một hạng tử trực tiếp của $A$, nên nó phẳng. Ảnh vừa mở vừa đóng.
2. Nó phẳng với mọi $n$. Với $n \ge 1$, vành là $\mathbb{Z}[1/n]$, và với $n = 0$, nó là vành không. Nó phẳng trung thành chỉ khi $n = 1$: với $n \ge 2$, các iđêan nguyên tố ứng với các ước nguyên tố của $n$ bị thiếu.
3. Các thành phần là các mặt phẳng $t = 0$, $x = 0$ và $y = 0$. Thành phần thứ nhất nằm trên điểm $t = 0$. Vậy lược đồ không phẳng trên đường thẳng $t$, theo phần 3 của @prop:flm-curve.
4. Nói chung là không. Cấu xạ $X_T \to X$ là phép đổi cơ sở của $T \to S$ chứ không phải của $X \to S$. Với $X = S = \mathbb{A}^1_k$ và gốc tọa độ $T$, nó là $T \to S$, và cấu xạ này không phẳng.
:::

::: answer chk:flm-dimension
1. Đa thức $x^2 + 2$ là bất khả quy modulo $5$, vì $-2 = 3$ không phải là một bình phương. Vậy $(5, x^2 + 2)$ là một điểm đóng, và các số là $2 = 1 + 1$. Iđêan nguyên tố $(x)$ nằm trên $(0)$. Nó có độ cao $1$, và trong thớ tổng quát $\mathbb{A}^1_{\mathbb{Q}}$ nó là một điểm đóng. Các số là $1 = 0 + 1$.
2. Vành địa phương của nguồn là $k$, có số chiều $0$. Đáy có số chiều $2$, và thớ là $\operatorname{Spec} k$ với số chiều $0$. Nhưng $0 \neq 2 + 0$.
3. Cho $(a, b)$ là ảnh. Khi đó $a = 1 + xy$ và $b = az + x$. Với $a \neq 0$, thớ là đường cong $xy = a - 1$ với $z = (b - x)/a$. Với $a = 0$ và $b \neq 0$, ta được $x = b$ và $y = -1/b$, còn $z$ là tự do. Với $a = b = 0$, ta được $x = 0$ và $a = 1$, nên thớ này là rỗng. Mọi thớ khác đều có số chiều $1$. Một cấu xạ phẳng không có thớ nào có số chiều $2$, vì @eq:flm-equal-dimension cho $3 - 2 = 1$. (Cấu xạ ở đây là phẳng theo @exr:flm-miracle.)
4. Nó được dùng trong công thức đầu tiên. Số $\dim X$ được tính tại điểm $x$, và điều này cần mọi thành phần đi qua $x$ có cùng số chiều với $X$. Hợp rời của $\mathbb{A}^1_S$ và $\mathbb{A}^2_S$ là một ví dụ với đường thẳng $S$. Tích của $S$ với hợp của một mặt phẳng và một đường thẳng trong không gian là một ví dụ khác.
:::

::: answer chk:flm-generic
1. Lấy $a = 6$. Trên $\mathbb{Z}[1/6]$, môđun là $\mathbb{Z}[1/6][x]/(x^2 - x)$, tự do với cơ sở $1, x$. Hạng là $2$.
2. Không. Ta có $\mathbb{Q}_a = \mathbb{Q}$. Hai phần tử bất kỳ của $\mathbb{Q}$ phụ thuộc trên $\mathbb{Z}[1/a]$, và $\mathbb{Q}$ không được sinh bởi một phần tử. Môđun $\mathbb{Q}$ không phải là một môđun hữu hạn sinh trên một đại số kiểu hữu hạn trên $\mathbb{Z}$.
3. Ảnh khác rỗng, nó đóng, và nó mở theo @thm:flm-open. Vì $S$ liên thông, ảnh là $S$.
4. Có. Vành là tự do trên $\mathbb{Z}$ với cơ sở $1, x$, nên cấu xạ là phẳng, và nó thuộc kiểu hữu hạn.
:::

::: answer chk:flm-smooth
1. Thớ là $M/tM = k[x]_{(x)}$. Các phần tử $x$ và $x - t$ đều có ảnh $x$, và phép nhân với $x$ là đơn ánh. Vậy bổ đề áp dụng được. Phần tử $t$ có ảnh $0$, và bổ đề không áp dụng được.
2. Nó phẳng, vì $\mathbb{Z}[i]$ là tự do. Thớ trên $p$ là $\operatorname{Spec}\mathbb{F}_p[x]/(x^2 + 1)$. Nó trơn với $p \neq 2$, và với $p = 2$ nó là $\operatorname{Spec}\mathbb{F}_2[x]/(x + 1)^2$. Vậy cấu xạ là trơn tại mọi điểm trừ $(1 + i)$.
3. Nó được dùng ở chỗ hệ thức $\sum_i p_iu_i = 0$ là tầm thường. Với gốc tọa độ trong đường thẳng, lấy $P = A = k[t]$, $J = (t)$ và $r = 0$. Khi đó $J' = tA_{(t)}$ nằm trong $\mathfrak{p}R'$, nhưng $\mathfrak{p}J' = t^2A_{(t)}$ nhỏ hơn $J'$.
4. Không. Vành $k[t, x]/(x(tx - 1)^2)$ phẳng trên $k[t]$: không có đa thức khác không nào theo $t$ là ước của không, vì nó nguyên tố cùng nhau với $x$ và với $tx - 1$. Với $t = 0$, thớ là $\operatorname{Spec} k[x]/(x)$, và nó trơn. Với $t = c \neq 0$, điểm $x = 1/c$ là một điểm kép. Các điểm xấu $x = 1/t$ đi ra vô cực khi $t \to 0$. Tập của chúng đóng trong $X$, nhưng ảnh của nó trong đường thẳng thì không đóng.
:::

::: answer chk:flm-limits
1. Trong $\mathbb{A}^1$, lược đồ con đóng $tx = 1$ phẳng trên đường thẳng $t$, và thớ của nó trên $0$ là rỗng. Vậy giới hạn là rỗng. Trong $\mathbb{P}^1$ với các tọa độ $(w : x)$, phương trình là $tx = w$. Với $t = 0$, nó là $w = 0$, nên giới hạn là điểm ở vô cực.
2. Phương trình không có mẫu số là $ty = x$. Vành $k[t, x, y]/(ty - x) \cong k[t, y]$ phẳng trên $k[t]$. Với $t = 0$, ta được $x = 0$, tức là trục $y$.
3. Lược đồ con $Y \times C$ của $\mathbb{P}^n_k \times C$ phẳng trên $C$ (@prop:flm-permanence, vì $Y$ phẳng trên $k$), và nó mở rộng $Z^\ast$. Theo tính duy nhất trong @thm:flm-limit, nó là bao đóng phẳng. Thớ của nó trên $o$ là phép đổi cơ sở của $Y$ sang $\kappa(o)$.
4. Ta có $z(xz - ayw) - x(z^2 - a^2w(x + w)) = -aw(yz - ax(x + w))$. Vậy $h = w(yz - ax(x + w))$ nằm trong $(I : a^\infty)$. Với $a = 0$, iđêan $I$ trở thành $(z^2, xz)$, còn $h$ trở thành $wyz$, và phần tử này không nằm trong đó. Vậy $h \notin I$.
:::

::: answer chk:flm-hilbert
1. Một đường conic nằm trong một mặt phẳng và có đa thức Hilbert $2m + 1$. Hai đường thẳng chéo nhau có $2m + 2$, nên không thể có trường hợp này. Đường thẳng kép $z = x^2 = 0$ là một đường cong phẳng bậc $2$ và có $2m + 1$. Trường hợp này có thể xảy ra: lấy $z = x^2 - tyw = 0$.
2. Nó là hằng số $r$. Trong một họ phẳng xạ ảnh các điểm trên một đáy liên thông, tổng của các số $\dim_{\kappa(s)}\mathcal{O}_{Z_s,z}$ theo mọi điểm $z$ của $Z_s$ là hằng.
3. Với $t \neq 0$, định thức của ba điểm là $t \neq 0$, nên không có dạng tuyến tính khác không nào triệt tiêu trên chúng. Giới hạn gồm ba điểm $(1 : 0 : 0)$, $(0 : 1 : 0)$, $(1 : 1 : 0)$, và $z$ triệt tiêu trên chúng. Không có mâu thuẫn nào. Iđêan $J_0$ không chứa dạng tuyến tính khác không nào và có hàm Hilbert $1, 3, 3, \dots$. Nó xác định giới hạn, nhưng nó nhỏ hơn iđêan của mọi dạng triệt tiêu trên giới hạn. Hai iđêan trùng nhau trong các bậc lớn.
4. Không. Với $t = c \neq 0$, thớ là điểm $x = 0$ với đa thức $1$. Với $t = 0$, nó là $\mathbb{P}^1$ với đa thức $m + 1$.
:::

::: answer chk:flm-descent
1. Trong phức Amitsur của $M = K$ cho $K \to L$, ta có $d(x) = 1 \otimes x - x \otimes 1 = 0$. Vậy $x$ đến từ $K$ theo @thm:flm-amitsur.
2. Hạt nhân gồm các phần tử xoắn. Vậy ánh xạ không phải là đơn ánh khi và chỉ khi $M$ có phần tử xoắn khác không. Trường hợp tổng quát của chứng minh bị hỏng: sau $\otimes\,\mathbb{Q}$ dãy là khớp, nhưng $\mathbb{Q}$ không phẳng trung thành trên $\mathbb{Z}$. Vì thế điều này không cho tính khớp của dãy ban đầu.
3. Một $B$-môđun là một cặp $(N_1, N_2)$ các $A$-môđun. Ta có $N \otimes B = \prod_{i,j} N_i$ và $B \otimes N = \prod_{i,j} N_j$, nên $\varphi$ là một họ các đẳng cấu $\varphi_{ij} : N_i \to N_j$ của các $A$-môđun, với $i, j \in \{1, 2\}$. Điều kiện đối chu trình là $\varphi_{il} = \varphi_{jl}\varphi_{ij}$. Nó cho $\varphi_{ii} = \operatorname{id}$ và $\varphi_{21} = \varphi_{12}^{-1}$. Vậy một dữ liệu hạ xuống là một đẳng cấu $N_1 \to N_2$.
4. Ta kéo lùi @eq:flm-cocycle theo phép nhân $B \otimes B \otimes B \to B$. Mỗi ánh xạ trong ba ánh xạ trở thành $\psi$, nên $\psi = \psi \circ \psi$. Vì $\psi$ là một đẳng cấu, $\psi = \operatorname{id}$.
:::

::: answer chk:flm-galois
1. Ta có $\sigma(cz) = i\bar{c}\bar{z} = \bar{c}\sigma(z)$ và $\sigma^2(z) = i\,\overline{i\bar{z}} = i(-i)z = z$. Các vectơ cố định là các bội thực của $1 + i$, vì $i(1 - i) = 1 + i$.
2. Lấy $Y = \operatorname{Spec}\mathbb{C}$. Ta có $\mathbb{C} \otimes_{\mathbb{R}} \mathbb{C} \cong \mathbb{C} \times \mathbb{C}$, nên $Y_{\mathbb{C}} \cong X_{\mathbb{C}}$ là hai điểm. Với $Y$, phép liên hợp đổi chỗ hai điểm, còn với $X$, nó cố định chúng.
3. Nó đẳng cấu với $\mathbb{P}^1_{\mathbb{R}}$, bởi $(u : v) \mapsto (u^2 - v^2 : 2uv : u^2 + v^2)$. Nó có các điểm thực, nên nó không đẳng cấu với $Q$.
4. Tác động này là tuyến tính trên $L$ chứ không phải nửa tuyến tính. Với $s \neq \operatorname{id}$, có một $c \in L$ với $s(c) \neq c$, và khi đó $s(cv) = cv \neq s(c)s(v)$ với $v \neq 0$. Ở đây $V^G = V$ có số chiều $n[L : K]$ trên $K$.
:::

::: answer chk:flm-computing
1. Ta có $uF = ut(x_0 - tx_1) = x_0 - tx_1$ modulo $1 - ut$. Vậy $x_0 - tx_1$ nằm trong $(I : t^\infty)$, và nó sinh ra iđêan này. Với $t = 0$, nó là $x_0$, và giới hạn là điểm $(0 : 1)$.
2. Trên đường thẳng afin, $F_1 = tx - 1$ trở thành $-1$ khi $t = 0$, và giới hạn là rỗng. Nếu dùng $w$ cho điểm ở vô cực thì dạng là $tx - w$, và nó trở thành $-w$. Vậy dạng thuần nhất tìm được giới hạn ở vô cực, còn đa thức kia làm mất nó.
3. Phương trình $\omega v^2 = v$ có các nghiệm $0$ và $\omega^{-1} = \omega^2$. Vậy $\omega^2$ là một cơ sở trên $\mathbb{F}_2$. Điều kiện @eq:flm-norm là $\omega \cdot \omega^2 = 1$.
4. Theo @prop:flm-limit-hilbert, các số đếm được bằng nhau với mọi dạng $F_i$. Vậy chương trình có lỗi, hoặc đầu vào không thuần nhất.
:::

## Lời giải

::: solution exr:flm-integers
Trong $\mathbb{Z}[x]/(2x)$, phần tử $x$ khác $0$ và $2x = 0$. Vậy vành này có phần tử xoắn khác không và không phẳng. Vành $\mathbb{Z}[x]/(2x - 1) = \mathbb{Z}[1/2]$ là một địa phương hóa. Nó phẳng nhưng không phẳng trung thành, vì thớ trên $2$ là rỗng. Vành $\mathbb{Z}[x]/(x^2 - 2)$ là tự do với cơ sở $1, x$. Vậy nó phẳng trung thành.
:::

::: solution exr:flm-two-points
Iđêan của hai điểm là $(x(x - t))$. Vành $k[t, x]/(x^2 - tx)$ là tự do trên $k[t]$ với cơ sở $1, x$, nên nó phẳng. Giới hạn là $x^2 = 0$, một điểm kép tại $0$. Theo cùng cách đó, $n$ điểm có iđêan $\prod_{i = 0}^{n - 1}(x - it)$, với một đa thức monic bậc $n$ theo $x$. Thương là tự do hạng $n$, và giới hạn là $x^n = 0$.
:::

::: solution exr:flm-fibre-dimensions
Cho $(a, b)$ là một điểm của đích.

Với $(x, y) \mapsto (x, xy)$: nếu $a \neq 0$ thì thớ là điểm $(a, b/a)$, có số chiều $0$. Trên $(0, 0)$, nó là đường thẳng $x = 0$, có số chiều $1$. Trên $(0, b)$ với $b \neq 0$, nó là rỗng.

Với $(x, y) \mapsto (x^2, xy)$: nếu $a \neq 0$ thì $x^2 = a$ và $y = b/x$. Thớ này có số chiều $0$. Trên $(0, 0)$, thớ là $x^2 = xy = 0$, tức là đường thẳng $x = 0$ với một điểm nhúng, có số chiều $1$. Trên $(0, b)$ với $b \neq 0$, nó là rỗng.

Theo @cor:flm-equal-dimension, một cấu xạ phẳng chỉ có các thớ với số chiều $2 - 2 = 0$. Vậy cả hai cấu xạ này đều không phẳng.
:::

::: solution exr:flm-nodal-polynomial
Cho $T = k[w, x, y, z]/I$. Vì $F(1, 0, 0) = 0$, ta có $F \in (x, y)$. Iđêan $zT$ bị triệt tiêu bởi $x$, $y$ và $z$, nên nó được sinh bởi các phần tử $w^{m - 1}z$ trong bậc $m \ge 1$. Các phần tử này khác $0$. Thật vậy, ta viết một phần tử của $I$ như một đa thức theo $z$: hệ số của $z$ nằm trong $(x, y) \subseteq k[w, x, y]$, còn $w^{m - 1}$ thì không nằm trong đó. Vậy $zT$ có số chiều $1$ trong mỗi bậc $m \ge 1$.

Thương $T/zT$ là $k[w, x, y]/(F)$. Với $m \ge d$, số chiều của nó trong bậc $m$ là
$$ \binom{m + 2}{2} - \binom{m - d + 2}{2} = dm - \frac{d(d - 3)}{2} . $$
Vậy đa thức Hilbert của $I$ là $dm - d(d - 3)/2 + 1$. Với $d = 3$, nó là $3m + 1$, như với đường bậc ba xoắn, và @eq:flm-cubic-limit là trường hợp này.
:::

::: hint exr:flm-closed-open
Lấy tích tensor của $I \to A$ với $A/I$. Một iđêan hữu hạn sinh với $I = I^2$ được sinh bởi một phần tử $e$ với $e^2 = e$.
:::

::: solution exr:flm-closed-open
1. Cho $\operatorname{Spec} A \subseteq X$ là mở và cho $I$ là iđêan của $Z$ ở đó. Nó hữu hạn sinh, theo @prop:mph-presentation cho $A \to A/I$. Vì $A/I$ phẳng trên $A$, phép bao hàm $I \to A$ cho một đơn ánh $I \otimes_A A/I = I/I^2 \to A/I$. Ánh xạ này là $0$. Vậy $I = I^2$. Theo bổ đề Nakayama, có một $e \in I$ với $(1 - e)I = 0$. Khi đó $e^2 = e$ và $I = (e)$. Vậy $V(I) = V(e) = D(1 - e)$ là mở.
2. Cho $A = \prod_{n \ge 1}\mathbb{F}_2$ và cho $I$ là iđêan của các dãy có hữu hạn số một. Theo @exr:flt-not-projective, mọi $A$-môđun đều phẳng, nên $V(I) \to \operatorname{Spec} A$ là một phép nhúng đóng phẳng. Giả sử $V(I)$ là mở. Khi đó $D(I) = \operatorname{Spec} A \setminus V(I)$ là đóng, nên nó là tựa compact. Cho $e_n$ là dãy có các số một ở $n$ vị trí đầu tiên. Khi đó $D(I) = \bigcup_n D(e_n)$, và các tập $D(e_n)$ tăng dần. Vậy $D(I) = D(e_n)$ với một $n$ nào đó. Nhưng iđêan nguyên tố gồm các dãy có $0$ ở vị trí $n + 1$ nằm trong $D(e_{n + 1})$ và không nằm trong $D(e_n)$. Đây là một mâu thuẫn.
:::

::: solution exr:flm-node
Ta có $s^2(s^2 - 1)^2 = (s^2 - 1)^2 \cdot s^2$, nên $y^2 - x^2(x + 1)$ được ánh xạ đến $0$. Các phần tử $x^i$ và $x^iy$ tạo thành một cơ sở của $A$ trên $k$. Ảnh của chúng có các bậc $2i$ và $2i + 3$ theo $s$. Các số này đôi một khác nhau, nên ánh xạ là đơn ánh. Nó là hữu hạn, vì $s$ là một nghiệm của đa thức monic $X^2 - (x + 1)$.

Cho $\mathfrak{m} = (x, y) \subseteq A$ là iđêan của điểm nút. Iđêan của $k[s]$ mà $x$ và $y$ sinh ra là $(s^2 - 1)$, vì $y$ được ánh xạ đến $s(s^2 - 1)$. Vậy $k[s]/\mathfrak{m}k[s]$ có số chiều $2$ trên $A/\mathfrak{m} = k$. Nếu $k[s]$ phẳng trên $A$ thì $k[s]_{\mathfrak{m}}$ sẽ tự do trên $A_{\mathfrak{m}}$ (@thm:flt-local-free), và hạng của nó sẽ là $2$. Nhưng $s = y/x$ nằm trong trường các thương của $A$. Vậy hạng trên trường này là $1$. Đây là một mâu thuẫn.
:::

::: solution exr:flm-three-points
1. Cho $J = (x^2 - tx,\ xy,\ y^2 - ty)$ trong $k[t, x, y]$. Thương được sinh trên $k[t]$ bởi $1, x, y$. Với $t \neq 0$, ba điểm là các không điểm của $J$, và $1, x, y$ là các hàm độc lập trên chúng. Vậy $1, x, y$ là một cơ sở trên $k[t]$, thương là phẳng, và trên $t \neq 0$ nó là vành của ba điểm. Giới hạn là $(x^2, xy, y^2)$.
2. Các điểm nằm trên $y = x^2$, và các tọa độ $x$ của chúng là các nghiệm của $x^3 - t^2x$. Chúng khác nhau với $t \neq 0$, vì $2 \neq 0$. Vành $k[t, x, y]/(y - x^2,\ x^3 - t^2x)$ là tự do trên $k[t]$ với cơ sở $1, x, x^2$. Giới hạn là $(y - x^2,\ x^3)$.

Cả hai giới hạn đều là một điểm với một vành có số chiều $3$. Chúng không đẳng cấu với nhau. Trong vành thứ nhất, iđêan tối đại $(x, y)$ cần hai phần tử sinh, vì bình phương của nó là $0$. Vành thứ hai là $k[x]/(x^3)$, và iđêan tối đại của nó được sinh bởi $x$.
:::

::: solution exr:flm-generic-fibre
Cho $x \in X$ và cho $\operatorname{Spec} A$ là một lân cận mở afin của $f(x)$. Nó chứa điểm tổng quát $\eta$ của $S$, vì $\eta$ nằm trong mỗi tập mở khác rỗng. Cho $\operatorname{Spec} B$ là một lân cận mở afin của $x$ được ánh xạ vào $\operatorname{Spec} A$. Iđêan nguyên tố $\mathfrak{p}_0$ của $\eta$ nằm trong iđêan nguyên tố $\mathfrak{p}$ của $f(x)$, vì $S$ là bất khả quy. Theo tính đi xuống (@thm:flt-going-down), có một iđêan nguyên tố của $B$ trên $\mathfrak{p}_0$. Vậy $\eta \in f(X)$.

Ta đã không dùng “kiểu hữu hạn”. Phép bao hàm của gốc tọa độ vào đường thẳng afin thuộc kiểu hữu hạn và không phẳng, và nó không gặp thớ tổng quát.
:::

::: solution exr:flm-squares
1. Mỗi đơn thức $x^ay^b$ là tích của một trong các đơn thức $1, x, y, xy$ với một đơn thức theo $x^2$ và $y^2$, và chỉ theo đúng một cách. Vậy bốn đơn thức này là một cơ sở của $k[x, y]$ trên $k[x^2, y^2]$. Một môđun tự do là phẳng.
2. Thớ trên gốc tọa độ là $\operatorname{Spec} k[x, y]/(x^2, y^2)$, một điểm với một vành có số chiều $4$. Ta có $k[x, y] = A[x, y]/(x^2 - a, y^2 - b)$ với $A = k[a, b]$. Định thức của các đạo hàm là $4xy$. Nếu $\operatorname{char} k \neq 2$ thì $f$ là trơn tại các điểm với $xy \neq 0$ (@lem:smo-minor). Tại các điểm khác, các vi phân $2x\,dx$ và $2y\,dy$ không sinh ra toàn bộ, nên $\Omega \otimes \kappa$ khác $0$. Các thớ có số chiều $0$, nên $f$ không trơn ở đó. Nếu $\operatorname{char} k = 2$ thì $\Omega$ là tự do hạng $2$, và $f$ không trơn tại điểm nào.
:::

::: solution exr:flm-degree
1. Cho $\operatorname{Spec} A \subseteq S$ là mở với $A$ Noether, và $f^{-1}(\operatorname{Spec} A) = \operatorname{Spec} B$. Khi đó $B$ có trình bày hữu hạn và phẳng như một $A$-môđun, nên nó tự do địa phương (@prop:flt-projective). Nó có một cơ sở trên một lân cận mở của mỗi điểm. Vậy hạng của nó là một hàm hằng địa phương trên $S$. Vì $S$ liên thông, hạng là hằng. Hạng tại $s$ là $\dim_{\kappa(s)}(B \otimes_A \kappa(s))$, và $B \otimes_A \kappa(s)$ là vành của thớ $X_s$.
2. Nếu $X \neq \varnothing$ thì có một thớ khác rỗng, nên $\deg f \ge 1$. Khi đó mọi thớ đều có vành khác $0$, và $f$ là toàn ánh. Cho $\deg f = 1$. Với một iđêan nguyên tố $\mathfrak{p}$ của $A$, vành $B \otimes_A \kappa(\mathfrak{p})$ có số chiều $1$, và $1 \neq 0$ sinh ra nó. Theo bổ đề Nakayama, $1$ sinh ra $B_{\mathfrak{p}} \cong A_{\mathfrak{p}}$. Vậy $A_{\mathfrak{p}} \to B_{\mathfrak{p}}$ là một toàn ánh giữa các môđun tự do hạng $1$, và nó là song ánh. Do đó $A \to B$ là một đẳng cấu.
:::

::: hint exr:flm-sequence
Với phần 2, cho $u \in M$ với $b_1u \in \mathfrak{m}M$. Viết $b_1u = \sum_i a_iu_i$ với $a_i \in \mathfrak{m}$. Đây là một hệ thức trong $M/b_1M$, và nó là tầm thường.
:::

::: solution exr:flm-sequence
1. Cho $M_i = M/(b_1, \dots, b_i)M$. Ta dùng quy nạp theo $i$. Cho $M_i$ phẳng trên $A$. Nó hữu hạn sinh trên $B$. Theo giả thiết, $b_{i + 1}$ là đơn ánh trên $M_i/\mathfrak{m}M_i = (M/\mathfrak{m}M)/(b_1, \dots, b_i)(M/\mathfrak{m}M)$. Theo @lem:flm-slicing, nó là đơn ánh trên $M_i$, và $M_{i + 1} = M_i/b_{i + 1}M_i$ phẳng trên $A$.
2. Cho $N = M_i$ và $b = b_{i + 1}$. Khi đó $N$ và $N/bN$ phẳng trên $A$, và $b$ là đơn ánh trên $N$. Cho $u \in N$ với $bu \in \mathfrak{m}N$, nên $bu = \sum_j a_ju_j$ với $a_j \in \mathfrak{m}$ và $u_j \in N$. Trong $N/bN$, điều này cho $\sum_j a_j\bar{u}_j = 0$. Theo @thm:flt-equational, có các $c_{jl} \in A$ và $v_l \in N$ với $\sum_j a_jc_{jl} = 0$ với mọi $l$ và $u_j = \sum_l c_{jl}v_l + bw_j$ với các $w_j \in N$ nào đó. Vậy $bu = \sum_j a_ju_j = b\sum_j a_jw_j$. Vì $b$ là đơn ánh trên $N$, ta được $u = \sum_j a_jw_j \in \mathfrak{m}N$. Vậy $b$ là đơn ánh trên $N/\mathfrak{m}N$.
:::

::: hint exr:flm-quotient
So sánh số chiều của thớ trên điểm $x^2 = xy = y^2 = 0$ với bậc của mở rộng các trường các thương.
:::

::: solution exr:flm-quotient
1. Một đơn thức bậc $d$ được nhân với $(-1)^d$. Vì $1 \neq -1$ trong $k$, vành $R$ gồm các đa thức chỉ có các đơn thức bậc chẵn. Mỗi đơn thức như vậy là một tích của các đơn thức $x^2$, $xy$, $y^2$. Vậy $R = k[x^2, xy, y^2]$. Vành $k[x, y]$ được sinh trên $R$ bởi $x$ và $y$, là hai phần tử nguyên, nên nó hữu hạn trên $R$.

   Cho $\mathfrak{m} = (x^2, xy, y^2) \subseteq R$. Vành $k[x, y]/(x^2, xy, y^2)$ có số chiều $3$ trên $k$. Nếu $k[x, y]$ phẳng trên $R$ thì $k[x, y]_{\mathfrak{m}}$ sẽ tự do trên $R_{\mathfrak{m}}$ với hạng $3$ (@thm:flt-local-free). Hạng này là bậc của $k(x, y)$ trên trường các thương $E$ của $R$. Ta có $y = x \cdot (xy)/x^2 \in E(x)$ và $x^2 \in E$. Vậy bậc này không vượt quá $2$. Đây là một mâu thuẫn.
2. Trên $D(x^2) \subseteq \operatorname{Spec} R$, vành $k[x, y]$ trở thành $k[x, y, 1/x^2]$. Mỗi phần tử là tổng của một phần chẵn và một phần lẻ, và một $G$ lẻ là $x \cdot (xG)/x^2$. Vậy vành này là tự do trên $R[1/x^2]$ với cơ sở $1, x$. Theo cùng cách đó, nó là tự do trên $D(y^2)$. Vì $(xy)^2 = x^2y^2$, một iđêan nguyên tố chứa $x^2$ và $y^2$ thì chứa $\mathfrak{m}$. Vậy cấu xạ là phẳng ở bên ngoài điểm $\mathfrak{m}$.
:::

::: hint exr:flm-isomorphism
Với phần 1, cho $\mathfrak{p} \supseteq I$, và cho $\mathfrak{p}_0 \subseteq \mathfrak{p}$ là tối tiểu trên $I$. Chứng minh rằng $\mathfrak{p}_0 \in Z$, rồi nâng $\mathfrak{p}_0 \subseteq \mathfrak{p}$. Với phần 2, trước hết hãy chứng minh rằng $f$ là một phép đồng phôi.
:::

::: solution exr:flm-isomorphism
1. Ta chứng minh rằng $Z = V(I)$, trong đó $I$ là hạt nhân của $A \to B/J$. Cho $\mathfrak{p} \in Z$. Ánh xạ $q$ là toàn ánh, nên $\mathfrak{p}$ là ảnh của một iđêan nguyên tố của $V(J)$, và nó chứa $I$. Ngược lại, cho $\mathfrak{p} \supseteq I$. Chọn một iđêan nguyên tố $\mathfrak{p}_0 \subseteq \mathfrak{p}$ tối tiểu trên $I$. Ánh xạ $A/I \to B/J$ là đơn ánh, nên $(B/J)_{\mathfrak{p}_0} \neq 0$. Một iđêan nguyên tố của vành này cho một iđêan nguyên tố của $V(J)$ trên một iđêan nguyên tố nằm giữa $I$ và $\mathfrak{p}_0$, và đó là $\mathfrak{p}_0$. Vậy $\mathfrak{p}_0 \in Z$. Cho $\mathfrak{q}$ là một iđêan nguyên tố trên $\mathfrak{p}$. Theo tính đi xuống, có một iđêan nguyên tố $\mathfrak{q}_0 \subseteq \mathfrak{q}$ trên $\mathfrak{p}_0$. Khi đó $\mathfrak{q}_0 \in q^{-1}(Z) = V(J)$, nên $\mathfrak{q} \in V(J)$, và $\mathfrak{p} \in Z$.
2. Phép chiếu $q : Y_K \to Y$ là phẳng trung thành, vì nó là phép đổi cơ sở của $\operatorname{Spec} K \to \operatorname{Spec} k$. Điều tương tự đúng cho $X_K \to X$, và $X_K = X \times_Y Y_K$.

   *Song ánh.* Vì $f_K$ và $q$ là toàn ánh, $f$ là toàn ánh. Cho $y \in Y$, và cho $E$ là trường thặng dư của một điểm của $Y_K$ trên $y$. Phép đổi cơ sở của $f$ sang $\operatorname{Spec} E$ là một đẳng cấu, vì nó là một phép đổi cơ sở của $f_K$. Vậy $X_y \times_{\operatorname{Spec} \kappa(y)} \operatorname{Spec} E$ là một điểm. Nó được ánh xạ lên $X_y$ (@exr:fpr-surjective). Vậy $X_y$ là một điểm.

   *Phép đồng phôi.* Cho $F \subseteq X$ là đóng. Tập $q^{-1}(f(F))$ là ảnh theo $f_K$ của nghịch ảnh của $F$ trong $X_K$, vì $X_K = X \times_Y Y_K$. Vậy nó là đóng. Theo phần 1 trên các tập mở afin của $Y$, tập $f(F)$ là đóng. Vậy $f$ là một song ánh liên tục và đóng.

   *Đẳng cấu.* Cho $x \in X$, cho $V = \operatorname{Spec} A$ là một lân cận mở afin của $f(x)$, và $U \subseteq f^{-1}(V)$ là một lân cận mở afin của $x$. Tập $f(U)$ là mở, nên nó chứa một $D(g) \ni f(x)$ nào đó với $g \in A$. Khi đó $f^{-1}(D(g))$ là tập mở cơ bản của $U$ ứng với ảnh của $g$, nên nó là afin. Vậy $f$ được cho ở gần $f(x)$ bởi một đồng cấu $A_g \to R$. Nó trở thành một đẳng cấu sau $\otimes_k K$, tức là sau phép đổi cơ sở phẳng trung thành $A_g \to A_g \otimes_k K$. Theo @prop:flt-faithful-module, nó là một đẳng cấu.
:::

::: hint exr:flm-finite
Mỗi phần tử của $B \otimes_A A'$ là một tổng hữu hạn $\sum_i b_i \otimes a_i'$.
:::

::: solution exr:flm-finite
1. Cho $B \otimes_A A'$ được sinh trên $A'$ bởi hữu hạn phần tử. Mỗi phần tử này là một tổng hữu hạn $\sum_i b_i \otimes a_i'$ với $b_i \in B$. Cho $N \subseteq B$ là $A$-môđun con mà tất cả các $b_i$ này sinh ra. Khi đó $N \otimes_A A' \to B \otimes_A A'$ là toàn ánh. Vậy $(B/N) \otimes_A A' = 0$, và $B/N = 0$, vì $A'$ là phẳng trung thành. Do đó $B = N$ là hữu hạn trên $A$.
2. Cho $A = \mathbb{Z}[\sqrt{-5}]$, $w = 1 + \sqrt{-5}$ và $M = (2, w)$. Iđêan này không phải là iđêan chính (@sec:lbd-opening). Vì $w\bar{w} = 6$, ta có $M_3 = wA_3$, do $2 = w\bar{w}/3$. Ngoài ra $M_2 = A_2$. Cho $A' = A_2 \times A_3$. Các số $2$ và $3$ sinh ra iđêan đơn vị, nên $A \to A'$ là phẳng trung thành. Môđun $M \otimes_A A' = M_2 \times M_3$ là tự do hạng $1$ trên $A'$.
:::

::: hint exr:flm-real-forms
Hợp thành phép liên hợp của $Y_{\mathbb{C}}$ với $v \mapsto \bar{v}$ và dùng @cor:lbd-automorphisms. Với phần 3, chọn một cơ sở của $\mathbb{C}^2$ có dạng $e_1$, $M\bar{e}_1$.
:::

::: solution exr:flm-real-forms
1. Cho $c_Y$ là phép liên hợp của $Y_{\mathbb{C}}$, xem như một tự đẳng cấu của lược đồ $\mathbb{P}^1_{\mathbb{C}}$, và cho $c_0$ là $v \mapsto \bar{v}$. Khi đó $c_Y \circ c_0$ là một tự đẳng cấu trên $\mathbb{C}$. Theo @cor:lbd-automorphisms, nó là $v \mapsto Mv$ với $M \in \operatorname{GL}_2(\mathbb{C})$. Vậy $c_Y$ là $v \mapsto M\bar{v}$. Từ $c_Y^2 = \operatorname{id}$ ta được $M\overline{M} = \lambda \cdot 1$ với $\lambda \in \mathbb{C}^\times$. Khi đó $\overline{M} = \lambda M^{-1}$, nên ta cũng có $\overline{M}M = \lambda \cdot 1$. Liên hợp phức của phương trình này là $M\overline{M} = \bar{\lambda} \cdot 1$. Vậy $\lambda = \bar{\lambda}$. Với $c \in \mathbb{C}^\times$, ma trận $cM$ cho cùng một ánh xạ trên $\mathbb{P}^1_{\mathbb{C}}$ và đổi $\lambda$ thành $\lvert c \rvert^2\lambda$. Vậy ta có thể lấy $\lambda = \pm 1$.
2. Cho $\lambda = 1$. Khi đó $\sigma(v) = M\bar{v}$ là một tác động nửa tuyến tính lên $\mathbb{C}^2$. Theo @thm:flm-galois, có một cơ sở của $\mathbb{C}^2$ gồm các vectơ cố định. Cho $g$ là ma trận với các cột này, nên $M\bar{g} = g$. Khi đó $c_Y(gv) = M\bar{g}\bar{v} = g\bar{v}$. Vậy tự đẳng cấu $g$ của $\mathbb{P}^1_{\mathbb{C}}$ đổi $c_0$ thành $c_Y$. Theo @prop:flm-galois-morphisms, nó đến từ một đẳng cấu $\mathbb{P}^1_{\mathbb{R}} \to Y$.
3. Cho $\lambda = -1$ và $J(v) = M\bar{v}$. Vậy $J$ là nửa tuyến tính và $J^2 = -\operatorname{id}$. Lấy $e_1 \neq 0$ và $e_2 = J(e_1)$. Nếu $e_2 = ce_1$ thì $-e_1 = J(e_2) = \bar{c}e_2 = \lvert c \rvert^2e_1$, và điều này không thể xảy ra. Vậy $e_1, e_2$ là một cơ sở. Cho $g$ là ma trận với các cột $e_1, e_2$. Khi đó
   $$ J(ze_1 + we_2) = \bar{z}e_2 - \bar{w}e_1 , $$
   nên $J(gv) = g\,j(v)$ với ánh xạ $j(z, w) = (-\bar{w}, \bar{z})$ của @ex:flm-real-structure. Theo @ex:flm-conic, $j$ là phép liên hợp của đường conic $Q$. Như trong phần 2, ta được $Q \cong Y$.

   Vậy mỗi dạng đẳng cấu với $\mathbb{P}^1_{\mathbb{R}}$ hoặc với $Q$. Hai dạng này không đẳng cấu với nhau, vì $Q$ không có điểm thực nào.
:::

::: hint exr:flm-miracle
Với phần 2, cho $x_1$ là phần tử đầu tiên của một hệ tham số chính quy, $A_1 = A/x_1A$ và $B_1 = B/x_1B$. So sánh $\mathfrak{m} \otimes_A B$ với $\mathfrak{m}/x_1A \otimes_{A_1} B_1$.
:::

::: solution exr:flm-miracle
1. Cho $e = \dim B/\mathfrak{m}B$, và cho $y_1, \dots, y_e \in \mathfrak{n}$ được ánh xạ đến một hệ tham số của $B/\mathfrak{m}B$. Khi đó $B/(x_1, \dots, x_d, y_1, \dots, y_e)$ có độ dài hữu hạn. Số các phần tử này là $d + e = \dim A + \dim B/\mathfrak{m}B = \dim B$. Vậy chúng là một hệ tham số của $B$.
2. Ta dùng quy nạp theo $d$. Với $d = 0$, vành $A$ là một trường. Cho $d \ge 1$, $A_1 = A/x_1A$ và $B_1 = B/x_1B$. Vành $A_1$ là chính quy với số chiều $d - 1$ (@prop:rlr-quotient). Theo phần 1 và sự kiện mà ta được phép dùng, $x_1, \dots, x_d, y_1, \dots, y_e$ là một dãy chính quy trên $B$. Vậy $x_1$ không phải là ước của không trên $B$. Vành $B_1$ có số chiều $d + e - 1$. Các phần tử $x_2, \dots, x_d, y_1, \dots, y_e$ là một hệ tham số và là một dãy chính quy trên đó. Vậy $B_1$ là Cohen-Macaulay. Ngoài ra $B_1/\mathfrak{m}B_1 = B/\mathfrak{m}B$. Theo giả thiết quy nạp, $B_1$ phẳng trên $A_1$.

   Theo @exr:flt-local-criterion, chỉ cần chứng minh $\mathfrak{m} \otimes_A B \to B$ là đơn ánh. Cho $z$ nằm trong hạt nhân. Ảnh của $z$ trong $(\mathfrak{m}/x_1A) \otimes_A B = (\mathfrak{m}/x_1A) \otimes_{A_1} B_1$ được ánh xạ đến $0$ trong $B_1$. Ánh xạ này là đơn ánh, vì $B_1$ phẳng trên $A_1$. Vậy ảnh của $z$ là $0$, và $z$ đến từ $x_1A \otimes_A B$. Do đó $z = x_1 \otimes b$ với $b \in B$. Ảnh của $z$ trong $B$ là $x_1b = 0$, nên $b = 0$ và $z = 0$.
3. Cho $x \in X$ và $s = f(x)$. Các vành $\mathcal{O}_{S,s}$ và $\mathcal{O}_{X,x}$ là chính quy (@thm:smo-regular). Một vành địa phương chính quy là Cohen-Macaulay. Thật vậy, với một hệ tham số chính quy, mọi thương trong @prop:rlr-quotient là miền nguyên (@thm:rlr-domain), nên hệ này là một dãy chính quy. Theo @prop:kpit-fibre-dimension, ta có $\dim\mathcal{O}_{X,x} \le \dim\mathcal{O}_{S,s} + \dim\mathcal{O}_{X_s,x}$. Với bất đẳng thức theo chiều kia, ta dùng ba công thức trong chứng minh của @cor:flm-equal-dimension. Chúng cho
   $$ \dim\mathcal{O}_{X_s,x} = \dim_x X_s - \operatorname{trdeg}_{\kappa(s)}\kappa(x) \le \dim X - \dim S - \operatorname{trdeg}_{\kappa(s)}\kappa(x) = \dim\mathcal{O}_{X,x} - \dim\mathcal{O}_{S,s} . $$
   Vậy đẳng thức xảy ra, và phần 2 cho thấy rằng $\mathcal{O}_{X,x}$ phẳng trên $\mathcal{O}_{S,s}$.
:::

::: solution exr:flm-random
1. Một lần chạy với các hệ số trong $\{-2, \dots, 2\}$ luôn cho kết quả sau đây với hai dạng tuyến tính: một giới hạn với hai dạng tuyến tính và hàm Hilbert $m + 1$. Với một dạng tuyến tính và một dạng bậc hai, kết quả luôn là $2m + 1$. Lý do như sau. Với $t \neq 0$, hai dạng tuyến tính độc lập xác định một đường thẳng, với hàm Hilbert $m + 1$, và @eq:flm-limit-hilbert áp dụng được. Trong bậc $1$, iđêan $J_0$ có hai dạng tuyến tính độc lập, và riêng hai dạng này đã cho hàm $m + 1$. Vậy giới hạn là một đường thẳng. Theo cùng cách đó, giới hạn của các đường conic là một đường conic, được cho bởi một dạng tuyến tính và một dạng bậc hai.
2. Lấy $x - ty$ và $x - tz$. Với $t = 0$, cả hai phương trình trở thành $x = 0$, một mặt phẳng. Nhưng $t(z - y)$ là hiệu của chúng, nên $z - y$ nằm trong bão hòa. Chương trình cho $J_0 = (x,\ y - z)$, một đường thẳng. Với đường conic $x - ty = 0$, $x^2 - twz = 0$, chương trình cho $J_0 = (x,\ wz)$, hai đường thẳng.
:::

::: solution exr:flm-lean
Mathlib có định lý `Module.Flat.baseChange`. Ta dùng nó cho $A \to B$ rồi cho $B \to C$.

```lean
import Mathlib.RingTheory.Flat.Stability

open TensorProduct

example (A B C M : Type*) [CommRing A] [CommRing B] [CommRing C] [Algebra A B] [Algebra B C]
    [AddCommGroup M] [Module A M] [Module.Flat A M] : Module.Flat C (C ⊗[B] (B ⊗[A] M)) := by
  have h : Module.Flat B (B ⊗[A] M) := Module.Flat.baseChange A B M
  exact Module.Flat.baseChange B C (B ⊗[A] M)
```

Trên giấy: với một $B$-môđun $N$, ta có $N \otimes_B (B \otimes_A M) = N \otimes_A M$. Một đơn ánh của các $B$-môđun là một đơn ánh của các $A$-môđun, nên nó vẫn là đơn ánh. Đây là @prop:flt-base-change.
:::

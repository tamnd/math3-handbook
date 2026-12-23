---
title: "Lời giải"
source: content/G13-schemes/07-proj/solutions.md
source_hash: "3166b081"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:prj-opening
1. Đó là $(6 : 4 : 3)$ và $(2 : -3)$.
2. Các phép rút gọn bằng nhau đúng khi $15 \cdot 1 = 0$ trong $\mathbb{F}_p$, vậy với $p = 3$ và $p = 5$.
3. Phân thức thứ nhất là một hàm trên $x_1 \ne 0$. Phân thức thứ hai có các bậc khác nhau, và nó không phải là một hàm trên bất kỳ tập mở khác rỗng nào. Phân thức thứ ba là một hàm trên $x_0x_1 \ne 0$.
4. Có $4(1 + 1 + 2 + 2 + 4) = 40$ điểm.
:::

::: answer chk:prj-proj
1. Ta có $S_{(x)} = k[y/x^2]$ và $S_{(y)} = k[x^2/y]$. Vành thứ hai không phải là $k[x/y]$, vì $x/y$ có bậc $-1$.
2. Trong $S_x$ ta có $xy = 0$, nên $y = 0$. Do đó $S_{(x)} = \mathbb{Z}$, và tương tự $S_{(y)} = \mathbb{Z}$. Giao là $D_+(xy) = \emptyset$. Vậy lược đồ là hai bản sao rời nhau của $\operatorname{Spec}\mathbb{Z}$.
3. Phân thức $a^d/f^n$ có bậc $0$ với mỗi $a \in S_n$. Với $d = 0$ nó là $1/f^n$ và không nói gì về $a$. Với $d \ge 1$ thì mỗi $\mathfrak{p} \in D_+(f)$ cũng là một điểm của $\operatorname{Proj}$, vì $f \in S_+$.
4. Cả hai đều là $\operatorname{Spec} A$. Ta có $\operatorname{Proj} S_\bullet = D_+(x)$ với vành $S_{(x)} = A$. Iđêan $T_+$ của $T_\bullet$ là $(x^2, x^3)$, và $D_+(x^2) = D_+(x^3)$. Vậy $\operatorname{Proj} T_\bullet = D_+(x^2)$ với vành $A$. Phép bao hàm $T_\bullet \to S_\bullet$ cho đẳng cấu.
:::

::: answer chk:prj-examples
1. Iđêan này là bão hòa. Nếu $z^Na \in (x^2, xy)$ thì $a \in (x^2, xy)$, vì $z$ không xuất hiện trong các phần tử sinh. Vậy ở đây iđêan này và $(x)$ xác định các lược đồ con khác nhau của $\mathbb{P}^2$. Tại điểm $(0 : 0 : 1)$, lược đồ con thứ nhất có một hàm lũy linh. Trong @ex:prj-two-ideals không có biến $z$, và sự khác nhau nằm ở gốc tọa độ, bên ngoài $\operatorname{Proj}$.
2. Đó là các iđêan $I$ với $S_+^N \subseteq I$ với một $N$ nào đó: lược đồ con rỗng được xác định bởi iđêan $S_\bullet$, và $I^{\mathrm{sat}} = S_\bullet$ có nghĩa là $1 \in I^{\mathrm{sat}}$.
3. Đó là iđêan $(\ell_1\ell_2)$. Nó là bão hòa, vì $x^Na$ và $y^Na$ chỉ có thể cùng chia hết cho $\ell_1\ell_2$ nếu $a$ cũng vậy. Trên mỗi mảnh $D_+(\ell)$ nó cho iđêan của hai điểm, hoặc của một trong hai điểm.
4. Nó là $\mathbb{P}^n_A$. Các bậc xuất hiện là các bội của $d$, và $S_\bullet^{(d)}$ là vành đa thức với mọi biến có bậc $1$. Dùng @prop:prj-veronese.
:::

::: answer chk:prj-functorial
1. Đó là $(s : t) \mapsto (s^2 : st : t^2)$ với $U = \mathbb{P}^1_k$, vì ngoài $(s, t)$ không có iđêan nguyên tố thuần nhất nào chứa $s^2$ và $t^2$. Ảnh là $V_+(x_0x_2 - x_1^2)$, vì hạt nhân được sinh bởi dạng này.
2. Trên $2$ dạng này là $(x + y)^2$, và trên $5$ nó là $x^2$. Cả hai thớ là một điểm với các hàm lũy linh, với vành $\mathbb{F}_p[u]/(u^2)$. Trên $3$ dạng này là $x^2 + y^2$, một dạng bất khả quy, và thớ là một điểm với trường thặng dư $\mathbb{F}_9$. Trên $11$ ta có $5 = 4^2$, và thớ gồm hai điểm $(4 : 1)$ và $(-4 : 1)$.
3. Ta có $S_0 = \mathbb{Z}$. Trên $2$, vành phân bậc là $\mathbb{F}_2[x, y]$, và thớ là $\mathbb{P}^1_{\mathbb{F}_2}$. Trên mọi số nguyên tố khác và trên $(0)$, số $2$ khả nghịch, nên $x = y = 0$ và thớ là rỗng.
4. Trên mỗi đường thẳng qua $(0 : 0 : 1)$ phép chiếu là hằng, và các đường thẳng khác nhau có các giá trị khác nhau. Trên một đường thẳng $\mathbb{P}^1_k$, một thác triển có giá trị tại tâm bằng giá trị trên phần còn lại của đường thẳng, vì $\mathbb{P}^1_k$ là tách. Vậy tâm sẽ cần hai giá trị khác nhau.
:::

::: answer chk:prj-proper
1. Trên $\mathbb{Z}_{(2)}$, chia cho $6$, thành phần có giá trị nhỏ nhất, bằng $1$: ta được $(2/3 : 1 : 5/3)$. Trên $\mathbb{Z}_{(3)}$, giá trị nhỏ nhất là $0$, và chính $(4 : 6 : 10)$ là một phép nâng. Vectơ $(2 : 3 : 5)$ là unimodular trên cả hai vành.
2. Ma trận là ma trận đường chéo với các phần tử $t$ và $1$, nên $J_1 = (t)$. Ta có $x \cdot t$ và $y \cdot t$ nằm trong $I$. Modulo $y$, iđêan $I$ trở thành $(tx)$ trong $k[t][x]$, nên không có $c \in k[t]$ nào nằm ngoài $(t)$ mà $cx^m \in I$. Vậy giao là $(t)$, và ảnh là điểm $t = 0$.
3. Nó là một thương của $S_m$, và $S_m$ được sinh bởi hữu hạn đơn thức.
4. Với các điểm mà ở đó $b^2 - 4ac = 0$. Trong đặc số khác $2$, một không điểm chung là một không điểm kép của dạng, hoặc dạng là $0$. Trong đặc số $2$, hai dạng cuối là $by$ và $bx$. Nếu $b \ne 0$ thì chúng không có không điểm chung. Nếu $b = 0$ thì $ax^2 + cy^2$ có một không điểm trên một mở rộng trường, nên thớ khác rỗng. Ở đây $b^2 - 4ac = b^2$, nên câu trả lời vẫn như vậy.
:::

::: answer chk:prj-projective
1. Các cấu xạ xạ ảnh là riêng theo @thm:prj-projective-proper, và $\mathbb{A}^1_S \to S$ không riêng khi $S \ne \emptyset$ (@prop:vlc-finite-proper).
2. Có ba phương trình, ứng với các định thức con $2 \times 2$ của một ma trận $2 \times 3$.
3. Có. Hợp thành $Z \to X \to \mathbb{P}^n_S$ là một phép nhúng đóng.
4. Không. Nó là $\operatorname{Spec} k[x] = \mathbb{A}^1_k$, xạ ảnh trên $S_0 = k[x]$ và không riêng trên $k$. Trong @cor:prj-projective-affine, đồng cấu $A \to S_0$ phải là toàn ánh.
:::

::: answer chk:prj-blow-up
1. Với $f = x^2$, mảnh là $k[x, y, y^2/x^2] = k[x, y, w]/(wx^2 - y^2)$. Iđêan của $E$ là $(x^2)$, và nó để lại $k[x, y, w]/(x^2, y^2)$. Mảnh kia cũng như vậy sau khi đổi chỗ $x$ và $y$. Các đạo hàm $2wx$, $-2y$, $x^2$ của $wx^2 - y^2$ đều bằng $0$ trên đường thẳng $x = y = 0$. Vậy mỗi mảnh kỳ dị dọc theo một đường thẳng.
2. Lược đồ thứ nhất là rỗng, vì iđêan là $0$ và $A[It] = A$. Lược đồ thứ hai là $X$, vì iđêan là $A$ và $\operatorname{Proj} A[t] = \operatorname{Spec} A$.
3. Với $y = xt$, phương trình là $x^2(t^2 - x) = 0$, và biến đổi ngặt là parabol $x = t^2$. Với $x = sy$, nó là $y^2(1 - s^3y) = 0$, và biến đổi ngặt là $s^3y = 1$. Trong mảnh này nó không gặp $E$.
4. Trước phép nổ, $x = 5$, $x = 10$ và $x = 30$ đi qua điểm ấy, còn $x = 6$ thì không. Sau phép nổ, các giá trị của $c/5$ modulo $5$ là $1$, $2$ và $1$. Vậy $x = 5$ và $x = 30$ vẫn gặp nhau, vì $30 \equiv 5$ modulo $25$, còn $x = 10$ được tách khỏi chúng.
:::

::: answer chk:prj-chow
1. Nó là tựa xạ ảnh, vì là một phần mở của $\mathbb{P}^1_k$. Nó là $\mathbb{A}^1_k$, không riêng, nên nó không xạ ảnh.
2. Ta có $U = X$. Cấu xạ $U \to X$ là riêng, vì $U$ là riêng và $X$ là tách trên $k$. Vậy $U$ là đóng, mở và khác rỗng.
3. Lấy $X' = X$ và $\pi = \mathrm{id}$, với $U = X$.
4. Phương trình thứ hai. Khi đó tại $p_2$, $L_1$ cũng vỡ thành $M_2$ và một đường thẳng của họ $L_2$, nên $\deg L_1 = \deg M_2 + \deg L_2$. Không có mâu thuẫn nào. Dùng các phân thớ đường dồi dào (Chương 9), người ta có thể chứng tỏ rằng lược đồ này là xạ ảnh.
:::

::: answer chk:prj-computing
1. Số $d = 5$ cho $z = (0, -6, 20)$. Ước chung lớn nhất là $2$, và thành phần khác không đầu tiên là âm, nên $g = -2$. Kết quả là $(0 : 3 : -10)$.
2. Vì $x^2 \in I$, ta có $(I : x^\infty) = k[x, y]$. Vì $yx \in I$ và $I \subseteq (x)$, ta có $(I : y^\infty) = (x)$. Giao là $(x)$.
3. Nó cho cơ sở $\{1\}$. Mọi iđêan nguyên tố thuần nhất chứa $x^3$ và $y^5$ đều chứa $S_+$, nên lược đồ con là rỗng.
4. Không có iđêan nào. Các iđêan $I$ và $S_+I$ có cùng phép bão hòa với mọi $I$, vì $S_+^Na \subseteq I$ kéo theo $S_+^{N + 1}a \subseteq S_+I$.
:::

## Bài tập

::: solution exr:prj-clear
Ta nhân với $12$ và được $(9 : 10 : 12)$, với ước chung lớn nhất là $1$. Một tọa độ trở thành $0$ modulo $2$, $3$ và $5$. Các phép rút gọn là $(1 : 0 : 0)$ modulo $2$, $(0 : 1 : 0)$ modulo $3$ và $(4 : 0 : 2) = (2 : 0 : 1)$ modulo $5$.
:::

::: solution exr:prj-point
Iđêan $S_+ = (x)$ được sinh bởi $x$, nên $\operatorname{Proj} S_\bullet = D_+(x)$. Với $k[x]$, các phần tử bậc $0$ trong $k[x, x^{-1}]$ là các hằng số. Vậy $\operatorname{Proj} k[x] = \operatorname{Spec} k$, một điểm. Trong $k[x]/(x^2)$ phần tử $x$ là lũy linh, nên $D_+(x) = \emptyset$ và $\operatorname{Proj} k[x]/(x^2) = \emptyset$.
:::

::: solution exr:prj-conic-pieces
Trên $D_+(x)$, đặt $a = y/x$. Khi đó $z/x = a^2$, và vành là $A[a]$. Trên $D_+(z)$, đặt $b = y/z$. Vành là $A[b]$, với $x/z = b^2$. Trên $D_+(y)$ ta có $(x/y)(z/y) = 1$, nên với $c = x/y$ thì vành là $A[c, c^{-1}]$.

Một iđêan nguyên tố thuần nhất chứa $x$ và $z$ thì chứa $y^2$, nên $D_+(x)$ và $D_+(z)$ phủ $C$. Ta có $c = 1/a = b$. Vậy $D_+(y)$ là phần $a \ne 0$ của đường thẳng thứ nhất và là phần $b \ne 0$ của đường thẳng thứ hai, và nó được dán bằng $b = 1/a$. Đây là $\mathbb{P}^1_A$.
:::

::: solution exr:prj-irrelevant
Ở đây $S_+ = (x, y)$, và các điểm của $\operatorname{Proj}$ là các iđêan nguyên tố thuần nhất không chứa $S_+$. Một iđêan nguyên tố thuần nhất $\mathfrak{p}$ chứa $(x, y)$ thì bằng nó, vì $(x, y)$ là một iđêan tối đại. Iđêan này là thuần nhất và nguyên tố, vì thương là $k$.

Với $A[x, y]$, một iđêan thuần nhất $\mathfrak{p}$ chứa $S_+$ có dạng $\mathfrak{a} \oplus S_+$ với iđêan $\mathfrak{a} = \mathfrak{p} \cap A$. Thương là $A/\mathfrak{a}$. Vậy các iđêan bị bỏ đi là các $\mathfrak{a} \oplus S_+$ với một iđêan nguyên tố $\mathfrak{a}$ của $A$. Chúng tạo thành tập đóng $V(S_+) \cong \operatorname{Spec} A$ trong $\mathbb{A}^2_A$, tức là gốc tọa độ trên mỗi điểm của $\operatorname{Spec} A$.
:::

::: solution exr:prj-intersection
1. Với một iđêan nguyên tố $\mathfrak{p}$, ta có $fg \notin \mathfrak{p}$ đúng khi $f \notin \mathfrak{p}$ và $g \notin \mathfrak{p}$.
2. Nếu $\mathfrak{p}$ chứa $f$ và $g$ thì nó chứa $f + g$. Đây là khẳng định đối với các phần bù. Trong $k[x, y]$ với $f = x$ và $g = y$, hợp là toàn bộ $\mathbb{P}^1_k$, và $D_+(x + y)$ bỏ đi điểm $(1 : -1)$.
:::

::: solution exr:prj-empty
Nếu mọi phần tử của $S_+$ đều lũy linh thì mọi iđêan nguyên tố đều chứa $S_+$, và $\operatorname{Proj} S_\bullet$ là rỗng. Ngược lại, cho nó là rỗng, và cho $g \in S_+$ là thuần nhất. Khi đó $V_+(0) = \emptyset \subseteq V_+(g)$, và @lem:prj-radical với $I = 0$ cho $g^N = 0$. Một phần tử tổng quát của $S_+$ là một tổng hữu hạn các phần tử thuần nhất của $S_+$. Các phần tử này lũy linh, và tổng của chúng cũng vậy.

Để có ví dụ, lấy $S_\bullet = k[x_1, x_2, \dots]/(x_1^2, x_2^2, \dots)$ với mọi $x_i$ có bậc $1$. Mỗi $x_i$ là lũy linh, nên mỗi phần tử của $S_+$ cũng vậy. Nhưng $x_1x_2 \cdots x_N \ne 0$ với mọi $N$, nên $S_+^N \ne 0$.
:::

::: solution exr:prj-p112
Cho $u, v, w$ có các bậc $1, 1, 2$. Các mảnh $D_+(u) = \operatorname{Spec} k[v/u, w/u^2]$ và $D_+(v)$ là các mặt phẳng. Tại mỗi điểm đóng của một mặt phẳng, $\mathfrak{m}/\mathfrak{m}^2$ có số chiều $2$. Điểm duy nhất nằm ngoài các mảnh này là $q = (0 : 0 : 1)$.

Nó nằm trong $D_+(w)$, có vành là $B = k[a, b, c]/(ac - b^2)$ với $a = u^2/w$, $b = uv/w$ và $c = v^2/w$ (chứng minh của @prop:prj-weighted). Tại $q$ ta có $a = b = c = 0$, nên $\mathfrak{m}_q = (a, b, c)$. Hệ thức $ac - b^2$ không có hạng tử nào bậc $0$ và $1$, nên $\mathfrak{m}_q/\mathfrak{m}_q^2$ có cơ sở $a, b, c$ và có số chiều $3$. Ta không dùng đến đặc số.
:::

::: solution exr:prj-saturate
Ta có $I = xy \cdot (x, y) = S_+ \cdot (xy)$. Vậy $(xy) \subseteq I^{\mathrm{sat}}$. Nếu $x^Na$ và $y^Na$ nằm trong $I \subseteq (xy)$ thì $y$ chia hết $x^Na$ và $x$ chia hết $y^Na$. Do đó $x$ và $y$ chia hết $a$, và $a \in (xy)$. Vậy $I^{\mathrm{sat}} = (xy)$. Dạng duy nhất bị thiếu trong $I$, sai khác một nhân tử, là $xy$, có bậc $2$, và hai iđêan trùng nhau ở mọi bậc $m \ge 3$. Lược đồ con gồm hai điểm rút gọn $(0 : 1)$ và $(1 : 0)$.
:::

::: solution exr:prj-product
Cho $X \to \mathbb{P}^m_S$ và $Y \to \mathbb{P}^n_S$ là các phép nhúng đóng. Hợp thành
$$ X \times_S Y \to \mathbb{P}^m_S \times_S Y \to \mathbb{P}^m_S \times_S \mathbb{P}^n_S \xrightarrow{\ \sigma\ } \mathbb{P}^N_S $$
gồm hai phép đổi cơ sở của các phép nhúng đóng và phép nhúng Segre của @prop:prj-segre. Vậy nó là một phép nhúng đóng.

Trong ví dụ, phương trình là $x_0x_1 = 0$. Trên tích, ta nhân nó với $y_0^2$, $y_0y_1$ và $y_1^2$. Điều này cho $z_{00}z_{10} = 0$, $z_{00}z_{11} = 0$ và $z_{01}z_{11} = 0$, cùng với $z_{00}z_{11} = z_{01}z_{10}$. Đây là các phương trình đúng: trên mảnh $x_i \ne 0$, $y_j \ne 0$, một trong ba phương trình là $x_0x_1y_j^2$, và nó cho $x_0x_1/x_i^2 = 0$. Ảnh là hợp của hai đường thẳng rời nhau $z_{00} = z_{01} = 0$ và $z_{10} = z_{11} = 0$.
:::

::: solution exr:prj-segre-product
Cho $f \in S_1$ và $g \in T_1$. Mọi phần tử của $S_{(f)}$ là $a/f^n$ với $a \in S_n$. Vậy $S_{(f)}$ là giới hạn thuận của $S_0 \to S_1 \to S_2 \to \cdots$, trong đó mỗi ánh xạ là phép nhân với $f$. Tương tự, $T_{(g)}$ là giới hạn thuận của các $T_n$ với phép nhân với $g$, và $R_{(f \otimes g)}$ là giới hạn thuận của các $S_n \otimes_A T_n$ với phép nhân với $f \otimes g$. Tích tensor giao hoán với các giới hạn thuận, và các cặp $(n, n)$ là đủ cho một giới hạn trên các cặp $(m, n)$. Do đó
$$ S_{(f)} \otimes_A T_{(g)} \cong R_{(f \otimes g)} , \qquad \frac{a}{f^n} \otimes \frac{b}{g^n} \mapsto \frac{a \otimes b}{(f \otimes g)^n} . $$
Đây là một đẳng cấu vành, và nó tương thích với các ánh xạ phân thức.

Vành $R_\bullet$ được sinh trên $A$ bởi các tích $f \otimes g$ với $f \in S_1$ và $g \in T_1$, vì $S_n$ và $T_n$ được sinh bởi các tích của $n$ phần tử bậc $1$. Vậy các tập $D_+(f \otimes g)$ phủ $\operatorname{Proj} R_\bullet$. Các tích $D_+(f) \times D_+(g)$ phủ tích thớ. Các đẳng cấu dán lại. Thật vậy, xét các giao với một cặp thứ hai $f', g'$. Ở một bên, ta được giao bằng cách làm cho $f'/f \otimes 1$ và $1 \otimes g'/g$ khả nghịch. Ở bên kia, ta làm cho tích của chúng $(f' \otimes g')/(f \otimes g)$ khả nghịch. Tích của hai phần tử là khả nghịch đúng khi cả hai khả nghịch.
:::

::: solution exr:prj-graph
Cho $X \to \mathbb{P}^n_k$ là một phép nhúng đóng. Lược đồ $Y$ là tách trên $k$, nên đồ thị $\Gamma_u : X \to X \times_k Y$ là một phép nhúng đóng (@prop:vlc-graph). Phép đổi cơ sở $X \times_k Y \to \mathbb{P}^n_k \times_k Y = \mathbb{P}^n_Y$ cũng là một phép nhúng đóng. Vậy hợp thành $X \to \mathbb{P}^n_Y$ là một phép nhúng đóng, và cùng với phép chiếu đến $Y$ nó cho $u$. Ta chỉ dùng việc $Y$ là tách trên $k$. Chứng minh này cũng đúng trên mỗi lược đồ cơ sở $S$ thay cho $k$.
:::

::: solution exr:prj-p23
Cho $S_\bullet = A[x, y]$ với các bậc $2$ và $3$, và lấy $d = 6$. Một đơn thức $x^ay^b$ có bậc chia hết cho $6$ đúng khi $6 \mid 2a + 3b$. Khi đó $3 \mid a$ và $2 \mid b$, và điều ngược lại cũng đúng. Vậy $S_\bullet^{(6)} = A[x^3, y^2]$, một vành đa thức theo hai biến bậc $1$. Theo @prop:prj-veronese, ta được $\mathbb{P}_A(2, 3) \cong \operatorname{Proj} A[x^3, y^2] = \mathbb{P}^1_A$.
:::

::: solution exr:prj-finite
Cho $b_1, \dots, b_r$ sinh ra $B$ như một $A$-đại số. Đồng cấu toàn ánh $A[t_1, \dots, t_r] \to B$ cho một phép nhúng đóng $\operatorname{Spec} B \to \mathbb{A}^r_A = D_+(x_0) \subset \mathbb{P}^r_A$. Vậy $\operatorname{Spec} B$ là tựa xạ ảnh trên $A$. Nó là riêng, vì $B$ là hữu hạn (@prop:vlc-finite-proper). Theo @prop:prj-quasi-proper nó là xạ ảnh.

*Bằng các phương trình.* Gọi $I$ là iđêan của $A[x_0, \dots, x_r]$ sinh bởi các dạng $F$ với $F(1, b_1, \dots, b_r) = 0$. Khi đó $I_{(0)}$ là hạt nhân của $A[t_1, \dots, t_r] \to B$, vì mỗi đa thức theo các $t_j = x_j/x_0$ là $F/x_0^m$ với một dạng $F$. Vậy mảnh $D_+(x_0)$ của $Z = \operatorname{Proj} A[x_0, \dots, x_r]/I$ là $\operatorname{Spec} B$. Mỗi $b_j$ là nguyên trên $A$, với một phương trình $b_j^m + c_1b_j^{m - 1} + \dots + c_m = 0$. Do đó
$$ x_j^m + c_1x_0x_j^{m - 1} + \dots + c_mx_0^m \in I . $$
Một iđêan nguyên tố thuần nhất chứa $I$ và $x_0$ thì chứa $x_j^m$ với mọi $j$, nên nó chứa $S_+$. Vậy $Z$ không có điểm nào với $x_0 = 0$, và $Z = \operatorname{Spec} B$.
:::

::: solution exr:prj-principal
Iđêan được sinh bởi một phần tử, nên $\operatorname{Bl} = D_+(ft)$ là phổ của $A[I/f]$ (@prop:prj-blow-up-pieces). Các phân thức $a/f$ với $a \in (f)$ là các ảnh của các phần tử của $A$. Vậy $A[I/f]$ là ảnh của $A \to A_f$. Nếu $f$ không phải là một ước của không thì ảnh này là $A$.

Trong $A = k[x, y]/(xy)$, hạt nhân của $A \to A_x$ gồm các phần tử bị một lũy thừa của $x$ triệt tiêu. Đây là iđêan $(y)$. Vậy phép nổ là $\operatorname{Spec} k[x]$, một trong hai đường thẳng. Đường thẳng kia, mà trên đó $x = 0$, biến mất.
:::

::: solution exr:prj-hilbert
1. Hai iđêan của $Z$ trùng nhau ở mọi bậc đủ lớn, theo phần 3 của @thm:prj-saturation, vì $S_0 = k$ là Noether. Vậy các số chiều của các thương trùng nhau ở đó, và chúng quyết định đa thức.
2. *Đa thức của một dạng.* Với một dạng $F \ne 0$ bậc $d$, phép nhân với $F$ là đơn ánh. Vậy $\dim (S_\bullet/(F))_n = (n + 1) - (n - d + 1) = d$ với $n \ge d$.

*Đơn ánh.* Iđêan $(F)$ là bão hòa: nếu $F$ chia hết $x^Na$ và $y^Na$ thì $F$ chia hết $a$, vì $x^N$ và $y^N$ không có nhân tử chung. Vậy lược đồ con quyết định $(F)$, và $(F)$ quyết định $F$ sai khác một nhân tử trong $k^\times$.

*Toàn ánh.* Cho $P_Z = d$, và gọi $I$ là iđêan bão hòa của $Z$. Với $I = 0$ đa thức là $n + 1$, nên $I \ne 0$. Gọi $F$ là ước chung lớn nhất của các dạng trong $I$. Nó là một dạng, vì các nhân tử của các dạng là các dạng. Khi đó $I = F \cdot I'$ với một iđêan thuần nhất $I'$ mà các dạng của nó không có nhân tử chung. Ta chứng tỏ rằng $V_+(I')$ là rỗng. Trên $D_+(y)$, vành là $k[u]$ với $u = x/y$, và $I'_{(y)}$ được sinh bởi các đa thức $G(u, 1)$ với các dạng $G \in I'$. Một nhân tử chung có bậc dương cho một nhân tử chung của các dạng $G$. Vậy không có nhân tử chung nào như thế, và iđêan là $k[u]$. Trên $D_+(x)$ lập luận cũng như vậy.

Theo @lem:prj-radical, một lũy thừa nào đó của $x$ và một lũy thừa nào đó của $y$ nằm trong $I'$. Vậy $x^NF$ và $y^NF$ nằm trong $I$ với một $N$ đủ lớn, và $F \in I^{\mathrm{sat}} = I$. Do đó $I = (F)$. Theo bước đầu tiên, $\deg F = d$.
:::

::: solution exr:prj-chow
*Kế hoạch.* Ta phủ $X$ bằng hữu hạn tập mở afin $U_i$, và lấy bao đóng của mỗi tập đó trong một không gian xạ ảnh. Trên giao $U$, tất cả các phép nhúng này được xác định cùng một lúc. Lược đồ $X'$ là bao đóng của đồ thị của $U \to P$, trong đó $P$ là tích của các bao đóng. Điểm chính là $X' \to P$ là một phép nhúng.

*Các mảnh.* Mọi lược đồ ở đây đều có kiểu hữu hạn trên $S$. Vậy chúng là Noether, và các cấu xạ giữa chúng là tựa compact, như @prop:fpr-image cần. Lược đồ $X$ có một phủ hữu hạn gồm các tập mở afin khác rỗng $U_1, \dots, U_r$ sao cho $U_i$ được gửi vào một tập mở afin $V_i \subseteq S$. Do có kiểu hữu hạn, $U_i$ là một lược đồ con đóng của một $\mathbb{A}^{n_i}_{V_i}$ nào đó, và không gian afin này là mở trong $\mathbb{P}^{n_i}_S$. Vậy $U_i \to \mathbb{P}^{n_i}_S$ là một phép nhúng. Gọi $P_i$ là ảnh theo nghĩa lược đồ của nó (@prop:fpr-image). Trên tập mở $\mathbb{A}^{n_i}_{V_i}$, ảnh là chính $U_i$, nên $U_i$ là một lược đồ con mở của $P_i$. Lược đồ $P_i$ là rút gọn, và nó là xạ ảnh trên $S$.

Đặt $U = U_1 \cap \dots \cap U_r$. Nó là mở và khác rỗng, vì $X$ bất khả quy. Đặt $P = P_1 \times_S \dots \times_S P_r$. Theo @exr:prj-product nó là xạ ảnh trên $S$. Phép bao hàm $U \to X$ và các phép bao hàm $U \to U_i \to P_i$ cho một cấu xạ $h : U \to X \times_S P$. Gọi $X'$ là ảnh theo nghĩa lược đồ của nó, với các phép chiếu $\pi : X' \to X$ và $q : X' \to P$. Vì $U$ là nguyên, $X'$ là rút gọn, và nó bất khả quy vì là bao đóng của ảnh của $U$. Vậy $X'$ là nguyên.

*Cấu xạ $\pi$.* Phép chiếu $X \times_S P \to X$ là xạ ảnh vì là một phép đổi cơ sở của $P \to S$, và $X'$ là đóng trong $X \times_S P$. Vậy $\pi$ là xạ ảnh. Trên $U$, lược đồ $X'$ là ảnh theo nghĩa lược đồ của $U \to U \times_S P$. Đây là đồ thị của cấu xạ $U \to P$, một phép nhúng đóng, vì $P$ là tách trên $S$ (@prop:vlc-graph). Vậy $\pi^{-1}(U) \cong U$. Ảnh của $\pi$ là đóng, vì $\pi$ là riêng, và nó chứa tập trù mật $U$. Vậy $\pi$ là toàn ánh.

*Cấu xạ $q$.* Gọi $P_i^\circ \subseteq P$ là nghịch ảnh của $U_i$ qua phép chiếu $\mathrm{pr}_i : P \to P_i$. Nó là mở. Đặt $X'_i = \pi^{-1}(U_i)$. Trên $X'_i$ có hai cấu xạ đến $P_i$, đó là $\mathrm{pr}_i \circ q$ và $\pi$ tiếp theo là $U_i \subseteq P_i$. Chúng trùng nhau trên tập mở trù mật $U$, lược đồ $X'_i$ là rút gọn và $P_i$ là tách trên $S$. Vậy chúng bằng nhau (@prop:vlc-agree), và $q(X'_i) \subseteq P_i^\circ$. Các $X'_i$ phủ $X'$, nên các tập $W_i = q^{-1}(P_i^\circ) \supseteq X'_i$ cũng phủ $X'$.

Gọi $g_i : P_i^\circ \to U_i \to X$ là phép chiếu, tiếp theo là phép bao hàm. Trên $W_i$, hai cấu xạ $g_i \circ q$ và $\pi$ đến $X$ trùng nhau trên $U$. Vì $X$ là tách trên $S$, chúng bằng nhau. Vậy lược đồ con đóng $W_i$ của $X \times_S P_i^\circ$ nằm trong lược đồ con mà trên đó phép chiếu đến $X$ trùng với $g_i$. Đây là đồ thị của $g_i$ với các nhân tử được đổi chỗ. Nó là đóng trong $X \times_S P_i^\circ$, và phép chiếu đến $P_i^\circ$ là một đẳng cấu trên nó. Do đó $W_i \to P_i^\circ$ là một phép nhúng đóng.

Vậy $q$ là một phép nhúng đóng vào tập mở $P_1^\circ \cup \dots \cup P_r^\circ$ của $P$, và nó là một phép nhúng. Với một phép nhúng đóng $P \to \mathbb{P}^N_S$, ta được một phép nhúng $X' \to \mathbb{P}^N_S$ trên $S$ (@prop:fpr-immersions, phần 3, cho phép nhúng mở và phép nhúng đóng $P \to \mathbb{P}^N_S$). Nó là tựa compact, vì $X'$ là Noether. Vậy $X'$ là tựa xạ ảnh trên $S$.

*Trường hợp lược đồ là riêng.* Nếu $X$ là riêng trên $S$ thì $X'$ cũng vậy, vì $\pi$ là riêng. Theo @prop:prj-quasi-proper nó là xạ ảnh trên $S$.
:::

::: solution exr:prj-compute
Gọi $\ell_0, \ell_1, \ell_2$ là ba dạng tuyến tính. Kéo lùi của một dạng $G$ bậc $d$ theo $y_0, y_1, y_2$ là $G(\ell_0, \ell_1, \ell_2)$ tại $(s^3 : s^2t : st^2 : t^3)$. Nó bằng $0$ như một đa thức theo $s$ và $t$ đúng khi $G(\ell_0, \ell_1, \ell_2) \in I$. Thật vậy, modulo $I$ mỗi đơn thức là một trong các $x_0^ax_3^b$, $x_0^ax_1x_3^b$ và $x_0^ax_2x_3^b$, và chúng có các ảnh $s^it^j$ khác nhau. Các dạng bậc $d$ trong $I$ tạo thành không gian sinh bởi các tích của ba phần tử sinh với các đơn thức bậc $d - 2$. Vậy các $G$ bậc $d$ là hạt nhân của một ánh xạ tuyến tính trên $\mathbb{F}_p$. Chương trình làm việc với một ma trận. Các hàng của nó là các tích, mỗi tích có các số không theo sau, rồi đến các dạng $m(\ell)$ với các đơn thức $m$ bậc $d$ theo các $y_i$. Theo sau mỗi dạng này là một vectơ đơn vị ghi nhớ $m$. Trong dạng bậc thang, các hàng bằng $0$ ở phần thứ nhất cho hạt nhân.

```go file=examples/G13/proj/image.go region=image
// Image returns a basis of the forms G of degree d over F_p such that G(ls[0], ..., ls[r]) is in the ideal of the forms
// fs. The fs and the linear forms ls have n variables.
func Image(p, n int, fs, ls []Form, d int) []Form {
    basis, names := Monomials(n, d), Monomials(len(ls), d)
    // A row is the vector of a form of degree d in the x_i, followed by a vector in the monomials G.
    row := func(f Form) []int {
        v := make([]int, len(basis)+len(names))
        for i, m := range basis {
            v[i] = f[m]
        }
        return v
    }
    var rows [][]int
    for _, f := range fs {
        if d < degree(f) {
            continue
        }
        for _, m := range Monomials(n, d-degree(f)) {
            rows = append(rows, row(product(p, f, Form{m: 1})))
        }
    }
    for j, m := range names {
        g := Form{string(make([]byte, n)): 1}
        for i, e := range []byte(m) {
            for range e {
                g = product(p, g, ls[i])
            }
        }
        v := row(g)
        v[len(basis)+j] = 1
        rows = append(rows, v)
    }
    var out []Form
    for _, v := range echelon(p, rows) {
        if slices.ContainsFunc(v[:len(basis)], func(c int) bool { return c != 0 }) {
            continue
        }
        g := Form{}
        for j, c := range v[len(basis):] {
            if c != 0 {
                g[names[j]] = c
            }
        }
        out = append(out, g)
    }
    return out
}
```

Kết quả là như nhau với $p = 7$, $p = 11$ và $p = 101$:

| tâm | số dạng bậc $1$, $2$, $3$ | phương trình của ảnh | không điểm trong $\mathbb{P}^2(\mathbb{F}_p)$ | điểm từ $C(\mathbb{F}_p)$ |
|---|---|---|---|---|
| $(1 : 0 : 0 : 0)$ | $0$, $1$, $3$ | $y_0y_2 = y_1^2$ | $p + 1$ | $p$ |
| $(0 : 1 : 0 : 0)$ | $0$, $0$, $1$ | $y_0y_2^2 = y_1^3$ | $p + 1$ | $p + 1$ |
| $(1 : 0 : 0 : 1)$ | $0$, $0$, $1$ | $y_0y_1y_2 = y_0^3 - y_1^3$ | $p$ | $p$ |

Tính bằng tay: các điểm của $C$ là $(s^3 : s^2t : st^2 : t^3)$. Tâm thứ nhất nằm trên $C$, và ảnh của phần còn lại là $(s^2 : st : t^2)$ với $t \ne 0$. Bao đóng là một đường cônic, và nó có thêm một điểm là $(1 : 0 : 0)$. Tâm thứ hai nằm trên tiếp tuyến tại $(1 : 0 : 0 : 0)$. Ảnh $(s^3 : st^2 : t^3)$ có một điểm lùi tại $(1 : 0 : 0)$, và ánh xạ là đơn ánh. Tâm thứ ba nằm trên đường thẳng qua $(1 : 0 : 0 : 0)$ và $(0 : 0 : 0 : 1)$. Hai điểm này có cùng ảnh $(0 : 0 : 1)$, một điểm nút, nên có $p$ điểm chứ không phải $p + 1$ điểm.
:::

::: solution exr:prj-lean
Tính riêng được bảo toàn qua phép hợp thành, và Mathlib biết điều này như một sự kiện về lớp `IsProper` của các cấu xạ. Phát biểu thứ hai dùng việc `Proj` là riêng trên phổ của phần bậc $0$. Trong Mathlib, đây là một instance cho các đại số phân bậc kiểu hữu hạn.

```lean
import Mathlib.AlgebraicGeometry.ProjectiveSpectrum.Proper

open AlgebraicGeometry CategoryTheory

theorem isProper_of_closed_comp {X P S : Scheme} (i : X ⟶ P) (π : P ⟶ S)
    [IsClosedImmersion i] [IsProper π] : IsProper (i ≫ π) :=
  MorphismProperty.comp_mem _ i π inferInstance inferInstance

theorem isProper_closed_in_proj {σ A : Type*} [CommRing A] [SetLike σ A]
    [AddSubgroupClass σ A] (𝒜 : ℕ → σ) [GradedRing 𝒜] [Algebra.FiniteType (𝒜 0) A]
    {X : Scheme} (i : X ⟶ Proj 𝒜) [IsClosedImmersion i] :
    IsProper (i ≫ Proj.toSpecZero 𝒜) :=
  isProper_of_closed_comp i (Proj.toSpecZero 𝒜)
```
:::

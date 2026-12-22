---
title: "Lời giải"
source: content/A7-commutative-algebra/06-nullstellensatz/solutions.md
source_hash: "9dd5e84f"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:nlst-opening
1. Hiệu của hai đa thức là $3$. Vậy $1 = \tfrac13 (x^2 + y^2 - 1) - \tfrac13 (x^2 + y^2 - 4)$.
2. Tại một không điểm chung ta có $x = 2$ và $y^2 = -3$, điều này không thể xảy ra với $y$ thực. Không có chứng chỉ nào với hệ số thực, vì $(2, i\sqrt 3)$ là một không điểm chung trong $\mathbb{C}^2$, và @eq:nlst-certificate sẽ sai tại đó.
3. Chẳng hạn $(x^2 - 2)$ trong $\mathbb{Q}[x]$ và $(x^2 + x + 1)$ trong $\mathbb{F}_2[x]$. Đa thức thứ hai nhận giá trị $1$ tại $0$ và tại $1$.
:::

::: answer chk:nlst-zariski
1. Đặt $y = x$, ta được $\mathbb{Q}[x]/(x^2 + 1) \cong \mathbb{Q}(i)$, có bậc $2$ trên $\mathbb{Q}$.
2. Nghịch đảo $x$ trong $k[x]_{(x)}$ cho trường $k(x)$. Nếu $k[x]_{(x)}$ là một đại số afin thì $k(x) = k[x]_{(x)}[1/x]$ cũng vậy. Theo bổ đề Zariski, nó sẽ là một mở rộng hữu hạn của $k$, nhưng $x$ không đại số trên $k$.
3. Nó được dùng để chứng tỏ $P[1/f]$ là một trường. Với một mở rộng nguyên của các miền nguyên, @prop:intx-field chuyển trường $K$ ở trên thành một trường ở dưới.
:::

::: answer chk:nlst-weak
1. Hai phương trình có nghiệm $x = 2$, $y = 1$. Vậy đó là điểm $(2, 1)$.
2. Bốn điểm $(\pm\sqrt 2, \pm\sqrt 3)$, với các dấu độc lập nhau.
3. Đó là iđêan $(y^2 + 1, x - y - 1)$. Cả hai phần tử sinh đều triệt tiêu tại cả hai điểm. Vành thương là $\mathbb{R}[y]/(y^2 + 1) \cong \mathbb{C}$, nên iđêan này tối đại.
:::

::: answer chk:nlst-strong
1. Ta có $\operatorname{rad}(x^2y^3) = (xy)$, vì $\mathbb{C}[x, y]$ là một miền phân tích duy nhất. Theo định lý không điểm mạnh, đây là $I(V(J))$.
2. Ta có $x^2 \in J$. Vậy đồng nhất thức cho thấy $1 \in (J, 1 - tx)$, và @lem:nlst-rabinowitsch cho $x \in \operatorname{rad}(J)$. Thế $t = 1/x$ rồi nhân với $x^2$, ta được $x^2 \in J$. Số mũ là bậc theo $t$ của hệ số $t^2$ của $x^2$.
3. Một đa thức bất khả quy $f$ sinh ra một iđêan nguyên tố, và iđêan này là iđêan căn. Vậy $(f) = I(V(f)) = I(V(g)) = (g)$. Các phần tử sinh của cùng một iđêan chính trong một miền nguyên sai khác nhau một phần tử khả nghịch, và các phần tử khả nghịch của $k[x, y]$ là các hằng số khác không.
:::

::: answer chk:nlst-normalization
1. Có. Phương trình $x^3 - y^2 = 0$ là monic theo $x$, nên $1, x, x^2$ là một cơ sở trên $k[y]$.
2. Phần bậc $3$ là $x^2y + xy^2$, nhận giá trị $c^2 + c$ tại $(c, 1)$. Vậy $c = 1$ dùng được. Phép thế $x \mapsto x + y$ cho $2y^3 + 3xy^2 + x^2y + 1$, và ta chia cho $2$.
3. Vành này hữu hạn trên $k[y]$ với cơ sở $1, x$, và $y$ siêu việt trên $k$. Vậy $d = 1$. Đa tạp gồm các đường thẳng $x = 0$ và $x = 1$, và trên mỗi $b$ có hai điểm $(0, b)$ và $(1, b)$.
:::

::: answer chk:nlst-dimension
1. Đa thức $xz - y^2$ bất khả quy, nên theo @cor:nlst-polynomial-dimension số chiều là $2$. Các lớp của $(xz - y^2) \subsetneq (x, y) \subsetneq (x, y, z)$ tạo thành một xích có độ dài $2$, và xích này là tối đại.
2. Đó là một điểm. Một miền nguyên có số chiều $0$ là một trường, và một đại số afin trên $\mathbb{C}$ mà là một trường thì bằng $\mathbb{C}$. Vậy $I(X)$ là một iđêan tối đại.
3. Theo @eq:nlst-height-dim, $\dim A/\mathfrak{p} = 5 - 2 = 3$, và mọi xích tối đại của $A/\mathfrak{p}$ đều có độ dài $3$.
:::

::: answer chk:nlst-jacobson
1. Có, vì $\mathbb{Z}[1/6]$ được sinh trên $\mathbb{Z}$ bởi một phần tử. Vành $\mathbb{Z}_{(2)}[x]/(2x - 1) \cong \mathbb{Z}_{(2)}[1/2] = \mathbb{Q}$ là một trường. Nghịch ảnh của iđêan tối đại $(0)$ của nó trong $\mathbb{Z}_{(2)}$ là $(0)$, và iđêan này không tối đại. Vậy $\mathbb{Z}_{(2)}$ không phải là vành Jacobson, theo phần 2 của @prop:nlst-jacobson.
2. Chẳng hạn $(3, x^2 + 1)$ và $(2, x^3 + x + 1)$. Các đa thức này có bậc $2$ và $3$ và không có nghiệm modulo $3$ và $2$, nên chúng bất khả quy ở đó.
3. Cho $\mathfrak{p}$ là một iđêan nguyên tố. Nó là giao của hữu hạn iđêan tối đại $\mathfrak{m}_1, \dots, \mathfrak{m}_r$, với $r \geq 1$. Khi đó $\mathfrak{m}_1 \cdots \mathfrak{m}_r \subseteq \mathfrak{p}$, nên có một $\mathfrak{m}_i \subseteq \mathfrak{p}$, và $\mathfrak{p} = \mathfrak{m}_i$.
:::

::: answer chk:nlst-effective
1. Có $\binom{8}{2} = 28$ đơn thức bậc không quá $6$. Vậy có $2 \cdot 28 = 56$ ẩn.
2. Chứng chỉ là $1 = y^2 \cdot x^2 + (1 + xy)(1 - xy)$. Tích cuối cùng là $1 - x^2y^2$.
3. Lấy một chứng chỉ $1 = h_1f_1 + h_2f_2$ và chia $h_1 = qf_2 + g_1$ với $\deg g_1 < \deg f_2$. Với $g_2 = h_2 + qf_1$, ta được $1 = g_1f_1 + g_2f_2$. Bây giờ $g_2f_2 = 1 - g_1f_1$ có bậc nhỏ hơn $\deg f_1 + \deg f_2$. Vậy $\deg g_2 < \deg f_1$.
:::

## Bài tập

::: solution exr:nlst-real-curve
Với $a$ và $b$ thực, ta có $a^2 + b^2 + 1 \geq 1$, nên không có không điểm thực nào. Theo @prop:pring-degree của A4, một bội khác không của một đa thức bậc $2$ có bậc ít nhất là $2$. Vậy $1$ không nằm trong iđêan.

Xem như một đa thức theo $y$ trên miền phân tích duy nhất $\mathbb{R}[x]$, đa thức $y^2 + (x^2 + 1)$ là monic. Nếu nó khả quy thì nó là tích của hai nhân tử monic bậc $1$ theo $y$. Khi đó $-(x^2 + 1) = p^2$ với một $p \in \mathbb{R}[x]$ nào đó. Nhưng $p(0)^2 = -1$ là không thể. Vậy đa thức này bất khả quy, và trong một miền phân tích duy nhất nó sinh ra một iđêan nguyên tố.
:::

::: solution exr:nlst-real-line
Vành $\mathbb{R}[x]$ là một miền iđêan chính không phải là trường, nên các iđêan tối đại của nó là các iđêan $(f)$ với $f$ monic và bất khả quy. Một đa thức thực có bậc ít nhất $1$ có một nghiệm phức $\alpha$. Nếu $\alpha$ thực thì $f = x - \alpha$. Nếu không, $f$ chia hết cho $(x - \alpha)(x - \bar\alpha)$, đa thức này có hệ số thực, nên $f$ bằng nó. Do đó các iđêan tối đại còn lại là $(x^2 + bx + c)$ với $b^2 < 4c$. Một iđêan như vậy ứng với cặp nghiệm $\bigl(-b \pm i\sqrt{4c - b^2}\bigr)/2$ của nó.
:::

::: solution exr:nlst-parabola
Cho $f \in I(X)$. Phép chia cho $y - x^2$, đa thức monic theo $y$, cho $f = q \cdot (y - x^2) + r(x)$. Với mọi $a \in k$, ta được $0 = f(a, a^2) = r(a)$. Một đa thức khác không chỉ có hữu hạn nghiệm và $k$ vô hạn, nên $r = 0$. Do đó $I(X) = (y - x^2)$. Đồng cấu $k[x, y] \to k[x]$ với $x \mapsto x$ và $y \mapsto x^2$ là toàn ánh có cùng hạt nhân đó, cũng theo phép chia trên. Vậy $k[X] \cong k[x]$.

Với $k = \mathbb{F}_2$, bước đi từ $r(a) = 0$ với mọi $a$ tới $r = 0$ không còn đúng. Đa thức $x^2 + x$ triệt tiêu tại $0$ và tại $1$. Nó nằm trong $I(X)$ nhưng không nằm trong $(y - x^2)$.
:::

::: solution exr:nlst-residue-fields
1. Nếu $B = k[b_1, \dots, b_m]$ thì các lớp của các $b_i$ sinh ra $B/\mathfrak{n}$ trên $k$. Vậy nó là một đại số afin và là một trường, và bổ đề Zariski nói rằng nó là một mở rộng hữu hạn của $k$. Nếu $k$ đóng đại số thì mở rộng này có bậc $1$.
2. Ánh xạ $A/\varphi^{-1}(\mathfrak{n}) \to B/\mathfrak{n}$ là đơn ánh và tuyến tính trên $k$. Vậy $D = A/\varphi^{-1}(\mathfrak{n})$ là một miền nguyên hữu hạn chiều trên $k$. Cho $c \in D$ khác không. Phép nhân với $c$ là một ánh xạ tuyến tính $D \to D$, và nó là đơn ánh vì $D$ là một miền nguyên. Vậy nó là toàn ánh, và $cb = 1$ với một $b \in D$ nào đó. Do đó $D$ là một trường, và $\varphi^{-1}(\mathfrak{n})$ là tối đại.
3. Nghịch ảnh chứa $x^2 + 1$, phần tử này sinh ra một iđêan tối đại của $\mathbb{R}[x]$. Vậy nghịch ảnh là $(x^2 + 1)$. Cả hai trường thặng dư đều đẳng cấu với $\mathbb{C}$.
:::

::: solution exr:nlst-varieties
1. Từ $J \subseteq \operatorname{rad}(J)$, ta được $V(\operatorname{rad}(J)) \subseteq V(J)$. Cho $a \in V(J)$ và $f \in \operatorname{rad}(J)$, với $f^N \in J$. Khi đó $f(a)^N = 0$, nên $f(a) = 0$. Điều này chứng minh đẳng thức. Cùng bước đó cho thấy $f^N \in I(X)$ kéo theo $f \in I(X)$, nên $I(X)$ là iđêan căn.
2. Cho $X = V(J)$. Mọi phần tử của $J$ đều triệt tiêu trên $X$, nên $J \subseteq I(X)$ và $V(I(X)) \subseteq V(J) = X$. Bao hàm $X \subseteq V(I(X))$ đúng theo định nghĩa. Vậy $V(I(X)) = X$. Với một iđêan căn $J$, @thm:nlst-strong cho $I(V(J)) = J$.
3. Một đa thức triệt tiêu trên $X \cup Y$ đúng khi nó triệt tiêu trên $X$ và trên $Y$. Một điểm là không điểm của $I(X) + I(Y)$ đúng khi nó là không điểm của cả hai iđêan. Vậy $V(I(X) + I(Y)) = X \cap Y$, và @thm:nlst-strong cho $I(X \cap Y) = \operatorname{rad}(I(X) + I(Y))$. Với parabol và đường thẳng, $I(X) + I(Y) = (y - x^2, y) = (x^2, y)$. Iđêan này không chứa $x$. Giao là gốc tọa độ, với iđêan $(x, y)$.
4. Cho $X \subseteq Y$. Một đa thức triệt tiêu trên $Y$ thì triệt tiêu trên $X$, nên $I(Y) \subseteq I(X)$. Cho $J \subseteq J'$. Một không điểm của $J'$ là một không điểm của $J$, nên $V(J') \subseteq V(J)$. Bây giờ cho $X$ bất khả quy. Nó khác rỗng, nên $1 \notin I(X)$. Nếu $fg \in I(X)$ thì $X$ là hợp của $X \cap V(f)$ và $X \cap V(g)$. Một trong hai tập đó bằng $X$, nên $f \in I(X)$ hoặc $g \in I(X)$. Ngược lại, cho $I(X)$ nguyên tố. Khi đó $X \neq \emptyset$. Giả sử $X = W_1 \cup W_2$ với các đa tạp $W_1$ và $W_2$. Theo phần 3, $I(W_1)\,I(W_2) \subseteq I(W_1) \cap I(W_2) = I(X)$. Vậy $I(W_i) \subseteq I(X)$ với một $i$ nào đó. Vì $W_i \subseteq X$ nên hai iđêan bằng nhau, và $W_i = X$ theo phần 2. Cuối cùng, @thm:nlst-weak nói rằng các iđêan tối đại là các $\mathfrak{m}_a$, và $\mathfrak{m}_a = I(\{a\})$.
:::

::: solution exr:nlst-radical
Vì $x^2 \in J$ và $y \in J$ nên $(x, y) \subseteq \operatorname{rad}(J)$. Iđêan $(x, y)$ tối đại và $\operatorname{rad}(J)$ là iđêan thực sự, nên chúng bằng nhau. Một không điểm $(a, b)$ của $J$ có $a^2 = 0$ và $b = 0$, nên nó là gốc tọa độ. Cuối cùng, $k[x, y]/J \cong k[x]/(x^2)$ có cơ sở $1, x$.
:::

::: solution exr:nlst-hyperbola
1. Trong $A$ ta có $y = u - x$, nên $x(u - x) = 1$ và $x^2 - ux + 1 = 0$. Do đó $A = k[u][x]$ được sinh bởi $1$ và $x$ như một môđun trên $k[u]$. Ta đồng nhất $A$ với $k[x, 1/x]$, trong đó $x$ siêu việt trên $k$. Nếu $u$ đại số trên $k$ thì $x$ sẽ đại số trên $k(u)$, do đó trên $k$, mâu thuẫn.
2. Nếu $A$ hữu hạn trên $k[x]$ thì $y = 1/x$ sẽ nguyên trên $k[x]$. Vành $k[x]$ đóng nguyên theo @prop:intx-ufd-normal, và $1/x \notin k[x]$.
3. Phương trình $x^2 - ux + 1 = 0$ có biệt thức $u^2 - 4$. Không có điểm thực nào trên $u$ đúng khi $-2 < u < 2$. Trong @prop:nlst-projection, trường là đóng đại số. Trên $\mathbb{C}$, phương trình có nghiệm với mọi $u$.
:::

::: solution exr:nlst-rationals
Giả sử $\mathbb{Q} = \mathbb{Z}[a_1, \dots, a_n]$, và cho $c$ là một mẫu số chung của các $a_i$. Mọi phần tử của $\mathbb{Z}[a_1, \dots, a_n]$ đều có dạng $m/c^N$. Cho $p$ là một số nguyên tố không chia hết $c$. Nếu $1/p = m/c^N$ thì $pm = c^N$, nên $p$ chia hết $c$, mâu thuẫn.

Chứng minh thứ hai ngắn hơn. Theo @prop:nlst-z-residue, một trường hữu hạn sinh như một vành thì hữu hạn, mà $\mathbb{Q}$ vô hạn.
:::

::: solution exr:nlst-plane-line
1. Một iđêan nguyên tố $\mathfrak{p}$ của $k[x, y, z]$ với $xy, xz \in \mathfrak{p}$ thì chứa $x$, hoặc chứa cả $y$ và $z$. Vậy mọi iđêan nguyên tố của $A$ đều chứa lớp của $(x)$ hoặc lớp của $(y, z)$. Hai lớp này là các iđêan nguyên tố của $A$, và không lớp nào chứa lớp kia. Một xích tối đại không thể kéo dài thêm ở đầu dưới, nên nó bắt đầu bằng một trong hai iđêan đó.
2. Các xích tối đại bắt đầu bằng $(x)$ là các xích tối đại của $A/(x) \cong k[y, z]$. Theo @thm:nlst-dimension, chúng có độ dài $2$. Các xích bắt đầu bằng $(y, z)$ là các xích tối đại của $k[x]$, có độ dài $1$.
3. Iđêan $(x, y - 1, z)$ chứa $(x)$ nhưng không chứa $(y, z)$, vì nó không chứa $y$. Mọi xích kết thúc tại nó đều bắt đầu bằng $(x)$, hoặc có thể kéo dài để bắt đầu như vậy. Độ cao của nó là độ cao của nó trong $k[y, z]$, tức là $2$. Iđêan $(x - 1, y, z)$ chỉ chứa $(y, z)$, và nó có độ cao $1$. Iđêan $(x, y, z)$ chứa cả hai. Các xích dài nhất tới nó có độ dài $2$, nên độ cao của nó là $2$.
:::

::: solution exr:nlst-zariski
1. Cho $K = k[a_1]$ là một trường. Nếu $a_1$ siêu việt trên $k$ thì $k[a_1]$ là một vành đa thức, mà vành này không phải là trường. Vậy $a_1$ đại số, và $K$ là một mở rộng hữu hạn của $k$.
2. Trường $K$ chứa $k(a_1)$, và $K = k(a_1)[a_2, \dots, a_n]$ có $n - 1$ phần tử sinh trên $k(a_1)$. Theo giả thiết quy nạp, nó là một mở rộng hữu hạn của $k(a_1)$. Nếu $a_1$ đại số trên $k$ thì $k(a_1)$ hữu hạn trên $k$, và $K$ cũng vậy, theo công thức tháp.
3. Theo phần 2, mỗi $a_j$ với $j \geq 2$ đều đại số trên $k(a_1)$, trường các thương của $k[a_1]$. Theo @lem:intx-denominators, có một $f_j \in k[a_1]$ khác không sao cho $f_j a_j$ nguyên trên $k[a_1]$. Đặt $f = f_2 \cdots f_n$. Một phần tử $z \in K$ là một đa thức theo $a_2, \dots, a_n$ với hệ số trong $k[a_1]$. Cho $N$ là bậc toàn phần của nó theo $a_2, \dots, a_n$. Khi đó $f^N z$ là một đa thức theo $fa_2, \dots, fa_n$ với hệ số trong $k[a_1]$. Vậy nó nguyên trên $k[a_1]$.
4. Một nhân tử bất khả quy $g$ của $1 + a_1f$ không chia hết $f$. Theo phần 3, có một $f^N/g$ nguyên trên $k[a_1]$. Phần tử này nằm trong $k(a_1)$, và $k[a_1]$ đóng nguyên, nên $f^N/g \in k[a_1]$. Do đó $g$ chia hết $f^N$, và vì $g$ nguyên tố nên nó chia hết $f$, mâu thuẫn. Vậy $a_1$ đại số trên $k$, và phần 2 hoàn tất chứng minh.
:::

::: solution exr:nlst-strong
1. Một không điểm chung $(a, c)$ sẽ có $a \in V(J)$, nên $f(a) = 0$. Khi đó $1 - tf$ nhận giá trị $1 - cf(a) = 1$ tại $(a, c)$, mâu thuẫn.
2. Theo dạng yếu, $1 = \sum_i g_if_i + h\,(1 - tf)$ với $g_i, h \in P[t]$. Với mỗi phần tử $u$ của trường $k(x_1, \dots, x_n)$, có một đồng cấu $P[t] \to k(x_1, \dots, x_n)$ cố định $P$ và gửi $t$ tới $u$. Ta lấy $u = 1/f$, phần tử này tồn tại vì $f \neq 0$. Điều này cho $1 = \sum_i g_i(x_1, \dots, x_n, 1/f)f_i$. Nhân với $f^N$, trong đó $N$ ít nhất bằng bậc theo $t$ của mọi $g_i$. Kết quả là một đồng nhất thức trong $P$ cho thấy $f^N \in J$.
3. Tại một không điểm của $J$, một tọa độ bằng $0$ vì $xy = 0$, và khi đó tọa độ kia bằng $0$ vì $x^2 + y^2 = 0$. Vậy $V(J)$ là gốc tọa độ, nơi $x + y$ triệt tiêu. Vì $f^2 = (x^2 + y^2) + 2xy$ nên một chứng chỉ là
$$ 1 = t^2 \cdot (x^2 + y^2) + 2t^2 \cdot xy + (1 + tf)(1 - tf) . $$
Phép thế $t = 1/f$ và phép nhân với $f^2$ cho $f^2 = (x^2 + y^2) + 2xy \in J$. Số mũ $1$ là không đủ, vì một phần tử khác không của $J$ có bậc ít nhất là $2$.
:::

::: solution exr:nlst-normalization
1. Với $n = 1$, một đa thức khác không chỉ có hữu hạn nghiệm, và $k$ vô hạn. Với $n \geq 2$, viết $g = \sum_i g_i x_n^i$ với $g_i \in k[x_1, \dots, x_{n-1}]$. Có một $g_i$ khác không, nên theo giả thiết quy nạp $g_i(c') \neq 0$ với một $c' \in k^{n-1}$ nào đó. Khi đó $g(c', x_n)$ là một đa thức khác không một biến, và nó nhận một giá trị khác không tại một $c_n$ nào đó. Trên $\mathbb{F}_q$, đa thức $x^q - x$ triệt tiêu tại mọi điểm.
2. Cho $e$ là bậc toàn phần của $f$, và cho $f_e$ là phần bậc $e$ của nó. Khi đó $e \geq 1$, vì $A \neq 0$. Theo phần 1, có $c \in k$ với $f_e(c, 1) \neq 0$. Đặt $b = a_1 - ca_2$. Khi đó $0 = f(b + ca_2, a_2)$ là một đa thức theo $a_2$ trên $k[b]$ có bậc $e$, và hệ số cao nhất của nó là hằng số $f_e(c, 1)$. Vậy $A = k[b][a_2]$ hữu hạn trên $k[b]$. Nếu $b$ siêu việt trên $k$ thì $d = 1$ và $y_1 = b$. Nếu $b$ đại số trên $k$ thì $k[b]$ hữu hạn trên $k$, và $A$ cũng vậy. Khi đó $d = 0$.
3. Đặt $u = x - z$ và $v = y - z$. Quan hệ trở thành $(u + z)(v + z)z = 1$, tức là
$$ z^3 + (u + v)z^2 + uvz - 1 = 0 . $$
Vậy $A \cong \mathbb{Q}[u, v][z]/(z^3 + (u + v)z^2 + uvz - 1)$. Đa thức này monic theo $z$, nên $A$ có cơ sở $1, z, z^2$ trên $\mathbb{Q}[u, v]$. Đặc biệt, $u$ và $v$ độc lập đại số, và $\mathbb{Q}[u, v]$ là một phép chuẩn hóa.
:::

::: solution exr:nlst-z-residue
1. Trong đặc số $p$, trường $L$ chứa $\mathbb{F}_p$, và $L = \mathbb{F}_p[a_1, \dots, a_n]$. Theo bổ đề Zariski, nó là một mở rộng hữu hạn của $\mathbb{F}_p$, nên nó có hữu hạn phần tử.
2. Trong đặc số $0$, trường $L$ chứa $\mathbb{Q}$, và theo bổ đề Zariski, $L = \mathbb{Q}[a_1, \dots, a_n]$ là một mở rộng hữu hạn của $\mathbb{Q}$. Theo @lem:intx-denominators, có các số nguyên khác không $c_i$ sao cho $c_ia_i$ nguyên trên $\mathbb{Z}$. Đặt $c = c_1 \cdots c_n$. Khi đó mọi $a_i$ đều nguyên trên $\mathbb{Z}[1/c]$, và $L$ cũng vậy, theo @prop:intx-tower.
3. Theo @prop:intx-field, vành $\mathbb{Z}[1/c]$ là một trường. Nhưng một số nguyên tố $p$ không chia hết $c$ thì không có nghịch đảo trong vành đó, theo chứng minh thứ nhất trong @exr:nlst-rationals. Vậy $L$ có đặc số dương $p$, và nó hữu hạn. Với một iđêan tối đại $\mathfrak{n}$ của $\mathbb{Z}[x_1, \dots, x_n]$, điều này áp dụng cho $L = \mathbb{Z}[x_1, \dots, x_n]/\mathfrak{n}$. Hạt nhân của $\mathbb{Z} \to L$ là $\mathfrak{n} \cap \mathbb{Z} = (p)$.
:::

::: solution exr:nlst-degree-three
1. Tại một không điểm chung, $x^d = 0$ cho $x = 0$. Khi đó $f_2 = 0$ cho $y^d = 0$, nên $y = 0$. Nhưng khi đó $f_3 = 1$.
2. Đặt $z = 1/t$. Từ $f_3 = 0$ ta được $y = t^{d-1}$. Từ $f_2 = 0$ ta được $x = y^d t^{d-1} = t^{d(d-1) + (d-1)} = t^{d^2-1}$. Vậy $a = d^2 - 1$ và $b = d - 1$.
3. Phép thế biến chứng chỉ thành
$$ 1 = g_1(t^{d^2-1}, t^{d-1}, 1/t) \cdot t^{d(d^2-1)} . $$
Vậy $t^{-(d^3-d)}$ xuất hiện trong nhân tử thứ nhất. Một đơn thức $x^\alpha y^\beta z^\gamma$ trở thành $t^{(d^2-1)\alpha + (d-1)\beta - \gamma}$. Do đó có một đơn thức của $g_1$ với $\gamma \geq d^3 - d$, và $\deg g_1 \geq d^3 - d$. Vậy $\deg(g_1f_1) \geq d^3$. Với $d \geq 3$, đây là cận $\max(3, d)^3$ của @eq:nlst-kollar, nên không thể cải thiện cận đó khi $n = 3$. Với $d = 2$, ví dụ này cần bậc $8$, còn cận là $27$.
:::

::: solution exr:nlst-hilbert
1. Một $f \in J$ khác không thì khác hằng, vì $J$ là iđêan thực sự. Trường $k$ vô hạn, nên phần 1 của @lem:nlst-monic cho một phép đổi biến tuyến tính mà sau đó $f$ có dạng $c\,x_n^e + \dots$ với $c \neq 0$ và $e \geq 1$ là bậc toàn phần của $f$. Phép đổi biến là một tự đẳng cấu của $P$. Nó di chuyển các không điểm của các iđêan bằng một ánh xạ tuyến tính khả nghịch của $k^n$, nên ta có thể chứng minh khẳng định cho iđêan đã đổi biến. Đặt $g = f/c$. Iđêan $J'$ không chứa $1$, nên nó là iđêan thực sự. Theo giả thiết, nó có một không điểm $a'$. Với $n = 1$, ta có $P' = k$ và $J' = (0)$, và $k^0$ là một điểm.
2. Có $e$ hàng đầu tiên của ma trận Sylvester chứa các hệ số của $x_n^{e-1}f, \dots, x_nf, f$, và $s$ hàng cuối chứa các hệ số của $x_n^{s-1}g, \dots, g$. Các cột ứng với các lũy thừa $x_n^{s+e-1}, \dots, x_n, 1$. Nhân mỗi cột với lũy thừa của $x_n$ ứng với nó, rồi cộng tất cả vào cột cuối. Việc này không làm thay đổi định thức, và các phần tử của cột cuối trở thành $x_n^{e-1}f, \dots, f, x_n^{s-1}g, \dots, g$. Khai triển theo cột này. Vậy $R$ là một tổ hợp của $f$ và $g$ với hệ số trong $P$, và $R \in J$. Lúc đầu các phần tử của ma trận nằm trong $P'$, nên $R \in J \cap P' = J'$.
3. Khi đó $f_0(a') = 1$ và $f_i(a') = 0$ với $i \geq 1$. Cho $I_e$ là ma trận đơn vị cỡ $e$. Tại $a'$, ma trận là
$$ \begin{pmatrix} 0 & I_e \\ T & U \end{pmatrix} , $$
trong đó $T$ có cỡ $s$. Ma trận $T$ là tam giác trên với các số một trên đường chéo, vì $g$ monic. Vậy $R(a') = \pm 1$. Nhưng $R \in J'$ và $a'$ là một không điểm của $J'$, nên $R(a') = 0$, mâu thuẫn.
4. Phép thế $x_i \mapsto a'_i$ với $i < n$ là một đồng cấu từ $P$ lên $k[x_n]$. Vậy các đa thức $f(a', x_n)$ với $f \in J$ tạo thành một iđêan của $k[x_n]$. Mọi $f \in J$ đều viết được với một $s \geq 1$ nào đó, nên theo phần 3, iđêan này không chứa $1$. Nó là một iđêan chính $(h)$, và $h \neq 0$ vì $g(a', x_n)$ là monic. Vậy $h$ khác hằng, và nó có một nghiệm $b \in k$. Khi đó $f(a', b) = 0$ với mọi $f \in J$, và $(a', b)$ là một không điểm của $J$. Với $J = (0)$, mọi điểm đều là không điểm, nên điều này hoàn tất phép quy nạp.
:::

::: solution exr:nlst-uncountable
1. Các lớp của các đơn thức $x_1^{\alpha_1} \cdots x_n^{\alpha_n}$ sinh ra $K$, và có đếm được đơn thức.
2. Vì $t \notin k$ nên mỗi $t - c$ khác không trong trường $K$. Giả sử $\sum_{j=1}^r \lambda_j/(t - c_j) = 0$ với các $c_j$ đôi một khác nhau và $\lambda_1 \neq 0$. Nhân với $\prod_j (t - c_j)$. Khi đó $p(t) = 0$ với đa thức
$$ p(z) = \sum_{j=1}^r \lambda_j \prod_{i \neq j} (z - c_i) \in k[z] . $$
Ta có $p(c_1) = \lambda_1 \prod_{i \neq 1}(c_1 - c_i) \neq 0$, nên $p \neq 0$. Do đó $t$ đại số trên $k$. Vì $k$ đóng đại số nên $t \in k$, mâu thuẫn.
3. Cho $v_1, v_2, \dots$ sinh ra $K$. Mỗi phần tử $1/(t - c)$ nằm trong không gian sinh bởi $v_1, \dots, v_N$ với một $N$ nào đó. Với $N$ cố định, không gian này chứa không quá $N$ phần tử như vậy, vì chúng độc lập tuyến tính. Vậy chỉ có đếm được các phần tử đó, trong khi $k$ không đếm được. Do đó không có $t$ nào như vậy, và $K = k$. Vậy với mọi iđêan tối đại $\mathfrak{m}$ của $P$, có các $a_i \in k$ với $x_i - a_i \in \mathfrak{m}$, và $\mathfrak{m} = \mathfrak{m}_a$ như trong văn bản.
4. Bao đóng đại số của $\mathbb{Q}$ là đếm được. Vậy họ trong phần 2 là đếm được, và phần 3 không cho mâu thuẫn nào.
:::

::: solution exr:nlst-compute
Với $h = y^2$, không có gì với $N = 0$. Với $N = 1$, chương trình in ra $u = 1$ và $v = -x - 1$. Thật vậy
$$ (x^2 + y^2 - 1) - (x + 1)(x - 1) = y^2 . $$
Với $h = y$, nó không tìm được gì với $N \leq 4$. Điều này không chứng minh được gì cho $N$ lớn hơn. Để chứng minh, đặt $x = 1$. Phép thế này gửi $f$ tới $y^2$ và $g$ tới $0$, nên mọi phần tử của $(f, g)$ trở thành một bội của $y^2$. Đa thức $y$ vẫn là $y$, và nó không phải là một bội như vậy.

Vậy $(f, g) = (x - 1, y^2)$. Không điểm chung duy nhất là $(1, 0)$. Căn chứa $x - 1$ và $y$, hai phần tử này sinh ra một iđêan tối đại, nên $\operatorname{rad}(f, g) = (x - 1, y)$.
:::

::: solution exr:nlst-lean
Giả thiết nói rằng $f$ nằm trong iđêan triệt tiêu của tập không điểm của $J$. Định lý trong thư viện viết lại iđêan này thành căn của $J$, và việc thuộc căn có nghĩa là một lũy thừa của $f$ nằm trong $J$.

```lean
import Mathlib

open MvPolynomial

example {k : Type*} [Field k] [IsAlgClosed k] {n : ℕ}
    (J : Ideal (MvPolynomial (Fin n) k)) (f : MvPolynomial (Fin n) k)
    (hf : ∀ a ∈ zeroLocus k J, aeval a f = 0) : ∃ m : ℕ, f ^ m ∈ J := by
  have h : f ∈ vanishingIdeal k (zeroLocus k J) := fun a ha => hf a ha
  rw [vanishingIdeal_zeroLocus_eq_radical (K := k) J] at h
  exact h
```
:::

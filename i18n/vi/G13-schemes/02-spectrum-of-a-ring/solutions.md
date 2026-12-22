---
title: "Lời giải"
source: content/G13-schemes/02-spectrum-of-a-ring/solutions.md
source_hash: "4a87b1d9"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:aff-opening
1. Ta có $100 = 2^2 \cdot 5^2$, nên các không điểm là $2$ và $5$, cả hai đều có cấp $2$. Giá trị tại $3$ là $1$, và tại $7$ là $2$.
2. Ta có $45/14 = 3^2 \cdot 5/(2 \cdot 7)$. Có một không điểm cấp $2$ tại $3$ và một không điểm cấp $1$ tại $5$. Các cực điểm là $2$ và $7$, đều có cấp $1$. Tại $11$ ta có $45 = 1$ và $14 = 3$, nên giá trị là $1/3 = 4$.
3. Hiệu của chúng chia hết cho $30$. Nếu chúng có cùng giá trị tại mọi số nguyên tố thì hiệu của chúng chia hết cho mỗi số nguyên tố. Vậy hiệu là $0$, và hai số bằng nhau.
:::

::: answer chk:aff-points
1. Ta có $x^4 - 4 = (x^2 - 2)(x^2 + 2)$, và cả hai nhân tử đều bất khả quy trên $\mathbb{Q}$. Các điểm là $(x^2 - 2)$ với trường thặng dư $\mathbb{Q}(\sqrt{2})$ và $(x^2 + 2)$ với $\mathbb{Q}(\sqrt{-2})$.
2. Tại $(2)$, nhưng không tại $(3)$, vì ở đó giá trị là $1$. Các phần tử có các giá trị $0$ và $1$ là $4$ và $10$. Hiệu của chúng là phần tử lũy linh $6$.
3. Giá trị là $x^2 + 1 \in k(x)$. Nó không bao giờ là $0$.
4. Trên $2$, đa thức là $x - 1$, nên điểm là $(2, x - 1)$. Trên $3$ nó là $-1$, nên không có điểm nào. Trên $5$ ta có $3 \cdot 2 = 1$, nên điểm là $(5, x - 2)$.
:::

::: answer chk:aff-structure-sheaf
1. Với các số $n$ mà các ước nguyên tố đúng là $2$ và $3$, tức là $n = \pm 2^i3^j$ với $i, j \ge 1$. Vì $144 = 8 \cdot 18$ nên $5/18 = 40/144 = 40/12^2$.
2. Ta có $\mathcal{O}_X(D(2)) = (\mathbb{Z}/12)_2 = \mathbb{Z}/3$, vì $2$ là một phần tử khả nghịch modulo $3$ và lũy linh modulo $4$. Tương tự, $\mathcal{O}_X(D(3)) = \mathbb{Z}/4$. Theo @thm:rcrt-crt ta có $\mathbb{Z}/12 \cong \mathbb{Z}/4 \times \mathbb{Z}/3$. Đây là điều kiện bó cho phủ gồm $D(2)$ và $D(3)$, với phần giao rỗng.
3. Nếu $b$ là giá trị chung thì $a_1 = 4b$ và $a_2 = 9b$. Từ $1 = 9 - 2 \cdot 4$ ta được $b = a_2 - 2a_1$.
4. Hệ thức @eq:aff-relation không còn đúng, vì $1$ không phải là một bội của $2^N$ với $N \ge 1$. Khẳng định về phép dán cũng sai: phần tử $1/2 \in \mathbb{Z}[1/2]$ trùng với chính nó trên phần giao duy nhất, và nó không phải là một số nguyên. Ánh xạ $\mathbb{Z} \to \mathbb{Z}[1/2]$ vẫn là đơn ánh, nhưng chỉ vì $\mathbb{Z}$ là một miền nguyên.
:::

::: answer chk:aff-duality
1. Chúng là các đồng cấu $\mathbb{Z}[i] \to \mathbb{F}_5$. Ảnh của $i$ là một nghiệm của $x^2 + 1$, nên nó là $2$ hoặc $3$, và có hai cấu xạ. Trong $\mathbb{F}_3$ không có nghiệm nào, nên không có cấu xạ nào từ $\operatorname{Spec}\mathbb{F}_3$.
2. Một đồng cấu $\mathbb{Z}[t, t^{-1}] \to \Gamma(X, \mathcal{O}_X)$ được cho bởi ảnh của $t$, và ảnh này có thể là một phần tử khả nghịch bất kỳ. Vậy các cấu xạ là các hàm khả nghịch trên $X$.
3. Ảnh là điểm tổng quát $(0)$. Nó không mở, vì một tập mở khác rỗng của $\operatorname{Spec}\mathbb{Z}$ chỉ bỏ đi hữu hạn điểm. Nó không đóng, vì bao đóng của nó là cả không gian.
4. Không. Trong một đồng cấu $\mathbb{Q} \to \mathbb{F}_2$, ảnh của phần tử khả nghịch $2$ là một phần tử khả nghịch, nhưng $2 = 0$ trong $\mathbb{F}_2$. Từ $\operatorname{Spec} 0 = \varnothing$ có đúng một cấu xạ.
:::

::: answer chk:aff-nilpotents
1. Một iđêan lớn hơn cho một lược đồ con nhỏ hơn. Vậy $\operatorname{Spec}\mathbb{Z}/2 \subseteq \operatorname{Spec}\mathbb{Z}/4 \subseteq \operatorname{Spec}\mathbb{Z}/12$ và $\operatorname{Spec}\mathbb{Z}/2 \subseteq \operatorname{Spec}\mathbb{Z}/6 \subseteq \operatorname{Spec}\mathbb{Z}/12$. Trong hai iđêan $(4)$ và $(6)$, không iđêan nào chứa iđêan kia.
2. Những đa thức có $F(0, y) = 0$ và $F_x(0, 0) = 0$. Đó là các phần tử của $(x^2, xy)$.
3. Vành là $k[x, y]/(x^2 + y^2 - 1, y - 1) = k[x]/(x^2)$. Vậy giao là điểm $(0, 1)$ cùng với hướng nằm ngang. Điều này đúng với mọi đặc số.
4. Với $\mathbb{Z}/6$ thì có, và là phép làm dày cấp một: iđêan là $(6)$, và $6^2 = 0$ trong $\mathbb{Z}/12$. Với $\mathbb{Z}/4$ thì không: iđêan $(4)$ không lũy linh, vì $4^2 = 16 = 4$. Ngoài ra, $\operatorname{Spec}\mathbb{Z}/4$ chỉ có một điểm.
:::

::: answer chk:aff-gallery
1. Phổ $\operatorname{Spec}\mathbb{Z}/30$ có các điểm $(2)$, $(3)$, $(5)$, và cả $8$ tập con đều mở. Chỉ có $0$ là lũy linh. Vành $k[x]/(x^2(x - 1))$ là $k[\varepsilon] \times k$. Phổ của nó có các điểm $(x)$ và $(x - 1)$, và cả $4$ tập con đều mở. Các hàm lũy linh là các bội của $x(x - 1)$. Chúng bằng $0$ gần $(x - 1)$, nên chúng nằm tại $(x)$.
2. Phần bù của $V(xy)$ là $D(xy)$. Nó là afin theo @prop:aff-basic-affine, với vành $k[x, y]_{xy} = k[x, x^{-1}, y, y^{-1}]$.
3. Vành là $k[x]_x = k[x, x^{-1}]$, lớn hơn $k[x]$. Hàm $1/x$ có cực điểm tại điểm đã bị bỏ đi.
4. Có. Vì $1 = 3 - 2$, không iđêan nguyên tố nào chứa cả $2$ và $3$. Vậy hợp là cả không gian $\operatorname{Spec}\mathbb{Z}[x]$.
:::

::: answer chk:aff-fibres
1. Các vành là $\mathbb{F}_p[x]/(x^2 - 2)$. Trên $2$ đó là $\mathbb{F}_2[x]/(x^2)$, một điểm kép. Trên $3$, số $2$ không phải là một bình phương, và vành là $\mathbb{F}_9$, một điểm bậc $2$. Trên $7$ ta có $3^2 = 2$, và vành là $\mathbb{F}_7 \times \mathbb{F}_7$, hai điểm.
2. Vành là $k[x, y]/(xy - c)$. Với $c \ne 0$ nó là $k[x, x^{-1}]$, một miền nguyên. Với $c = 0$ nó không phải là miền nguyên, vì $xy = 0$.
3. Các vành là $\mathbb{F}_2$, $\mathbb{F}_3$, $0$ và $0$. Vậy các thớ trên $5$ và trên $(0)$ là rỗng. Các số chiều $1, 1, 0, 0$ không bằng nhau cả, nên $\mathbb{Z}/12$ không tự do, theo @prop:aff-fibre-degree.
4. Mọi thớ đều rỗng khi và chỉ khi $\operatorname{Spec} B$ là rỗng, và điều này nghĩa là $B = 0$.
:::

::: answer chk:aff-computing
1. Ở đây $a_1f_2 - a_2f_1 = 3 - 2 = 1$, và $f_1f_2 = 6 = 0$ trong $\mathbb{Z}/6$. Vậy $N = 1$. Một hệ thức là $1 \cdot 2^2 + 5 \cdot 3^2 = 49 = 1$. Vậy $b = 1 \cdot 1 \cdot 2 + 5 \cdot 1 \cdot 3 = 17 = 5$. Kiểm tra: $5 \cdot 2 = 1$ trong $\mathbb{Z}/3$ và $5 \cdot 3 = 1$ trong $\mathbb{Z}/2$.
2. Các số $4$ và $6$ có ước chung $2$, nên $D(4)$ và $D(6)$ không phủ điểm $(2)$. Các phân thức $2/4 = 3/6$ bằng nhau, và chúng không phải là một số nguyên.
3. Trên $2$: điểm $(2, x)$ có bậc $1$ và bội $2$. Trên $3$: điểm $(3, x^2 - 2)$ có bậc $2$ và bội $1$. Trên $7$: các điểm $(7, x - 3)$ và $(7, x - 4)$, cả hai có bậc $1$ và bội $1$.
4. Vành là $\mathbb{Z}/(3^2 + 1) = \mathbb{Z}/10 \cong \mathbb{Z}/2 \times \mathbb{Z}/5$. Các đường cong gặp nhau trên $2$ và trên $5$.
:::

## Bài tập

::: solution exr:aff-eighty-four
1. Ta có $84 = 2^2 \cdot 3 \cdot 7$. Các không điểm là $2$ với cấp $2$, còn $3$ và $7$ có cấp $1$. Các giá trị tại $5$, $11$ và $13$ là $4$, $7$ và $6$. Giá trị tại $(0)$ là $84 \in \mathbb{Q}$.
2. Số đó là $n = 2^a3^b7^c$ với $a, b, c \ge 1$, nên nó là một bội của $42$. Các bội $42$ và $84$ có các giá trị $2$ và $4$ tại $5$. Bội tiếp theo là $126 = 2 \cdot 3^2 \cdot 7$, với giá trị $1$. Vậy $n = 126$.
:::

::: solution exr:aff-real-points
1. Trên $\mathbb{R}$ ta có $f = (x - 1)(x + 1)(x^2 + 1)$. Các không điểm là $(x - 1)$ và $(x + 1)$ với trường thặng dư $\mathbb{R}$, và $(x^2 + 1)$ với $\mathbb{R}[x]/(x^2 + 1) \cong \mathbb{C}$. Trên $\mathbb{C}$ có bốn không điểm, là các điểm $(x - a)$ với $a = 1, -1, i, -i$, tất cả đều có trường thặng dư $\mathbb{C}$.
2. Tại điểm này $x^2 = -x - 1$, nên $x^3 = -x^2 - x = 1$. Giá trị là $1$, mặc dù $x$ không có giá trị $1$. Lớp của $x$ là một căn bậc ba của $1$ trong $\mathbb{C}$.
3. Viết $f = c \prod_i g_i^{m_i}$ với các $g_i$ monic bất khả quy khác nhau. Các điểm đóng có $\operatorname{ord}_x(f) \ne 0$ là các $(g_i)$, với $\operatorname{ord} = m_i$ và $[\kappa : \mathbb{R}] = \deg g_i$. Tổng là $\sum_i m_i\deg g_i = \deg f$.
:::

::: solution exr:aff-z12-open-sets
Điểm $(2)$ nằm trong $D(f)$ khi $f$ lẻ, và $(3)$ nằm trong $D(f)$ khi $3$ không chia hết $f$.

| $U$ | các phần tử $f$ | các hàm trên $U$ |
| --- | --- | --- |
| $\varnothing$ | $0, 6$ | $0$ |
| $\{ (3) \}$ | $2, 4, 8, 10$ | $\mathbb{Z}/3$ |
| $\{ (2) \}$ | $3, 9$ | $\mathbb{Z}/4$ |
| cả không gian | $1, 5, 7, 11$ | $\mathbb{Z}/12$ |

Ở đây $(\mathbb{Z}/12)_4 = \mathbb{Z}/3$ và $(\mathbb{Z}/12)_9 = \mathbb{Z}/4$. Các phần tử lũy đẳng là $0, 4, 9, 1$, mỗi tập mở một phần tử, như @prop:prsp-idempotents nói, vì mỗi tập mở cũng là đóng.
:::

::: solution exr:aff-value-fraction
1. Tại $(x - 2)$ giá trị là $5/2$. Tại $(x^2 - 2)$ ta có $x^2 = 2$ và $1/x = x/2$ trong $\mathbb{Q}[x]/(x^2 - 2)$. Vậy giá trị là $3x/2$, hay $\frac{3}{2}\sqrt{2}$ nếu ta viết $\sqrt{2}$ cho lớp của $x$.
2. Giá trị là $0$ khi $x^2 + 1 \in \mathfrak{p}$, nên chỉ tại điểm $(x^2 + 1)$, có trường thặng dư là $\mathbb{Q}(i)$. Giá trị là $2$ khi $s - 2 = (x - 1)^2/x$ có giá trị $0$, nên chỉ tại $(x - 1)$. Tại điểm tổng quát, giá trị là chính $s$, không phải là $0$ và cũng không phải là $2$.
:::

::: solution exr:aff-empty-basic
1. Theo @thm:prsp-nilradical một phần tử là lũy linh khi và chỉ khi giá trị của nó là $0$ tại mọi điểm. Với $f$, điều này nói rằng $D(f)$ là rỗng. Bây giờ xét $fs$. Tại các điểm nằm ngoài $D(f)$, giá trị của nó là $0$ do nhân tử $f$. Tại một điểm $x \in D(f)$ ta có $f(x) \ne 0$, nên $(fs)(x) = 0$ khi và chỉ khi $s(x) = 0$. Vậy $fs$ lũy linh khi và chỉ khi $s$ có giá trị $0$ trên $D(f)$.
2. Hàm đó là $s/1 \in A_f$, và một phân thức $s/1$ là $0$ khi và chỉ khi có một lũy thừa của $f$ triệt tiêu $s$.
3. Các đơn thức $x^iy^j$ nằm ngoài iđêan $(x^2, xy^3)$ lập thành một cơ sở. Vậy $y^2x \ne 0$ và $y^3x = 0$, và số $n$ nhỏ nhất là $3$. Vậy $x$ là $0$ trên $D(y)$. Không gian là đường thẳng $V(x)$, với $y$ làm tọa độ. Gốc tọa độ là điểm duy nhất nằm ngoài $D(y)$, và mầm của $x$ ở đó khác $0$: một phần tử $s \notin (x, y)$ có hạng tử tự do $c \ne 0$, và $sx = cx + \dots \ne 0$. Vậy tập mở mà trên đó $x$ là $0$ đúng là $D(y)$.
:::

::: solution exr:aff-product
1. Đặt $R = A \times B$, $e = (1, 0)$ và $e' = (0, 1)$. Khi đó $e + e' = 1$ và $ee' = 0$, nên $\operatorname{Spec} R$ là hợp rời của các tập mở $D(e)$ và $D(e')$. Trong đồng cấu $R \to A$, ảnh của $e$ là $1$, nên nó cho $R_e \to A$. Đây là một toàn ánh. Nếu $(a, b)/e^n$ được gửi đến $0$ thì $a = 0$ và $e(a, b) = 0$, nên phân thức là $0$. Do đó $R_e \cong A$, và theo @prop:aff-basic-affine, tập $D(e)$ đẳng cấu với $\operatorname{Spec} A$. Tương tự, $D(e') \cong \operatorname{Spec} B$. Với các tích hữu hạn, hãy dùng quy nạp. Tích rỗng là vành không, với phổ rỗng.
2. Đặt $R = \prod_{i \in I} A_i$ với $I$ vô hạn, và gọi $e_i$ là phần tử có thành phần $1$ tại $i$ và $0$ ở các chỗ khác. Như trong phần 1, $D(e_i)$ là $\operatorname{Spec} A_i$. Các phần tử có hữu hạn thành phần khác không lập thành một iđêan, và iđêan này khác $R$, vì nó không chứa $1$. Vậy nó nằm trong một iđêan tối đại $\mathfrak{m}$. Mọi $e_i$ đều thuộc $\mathfrak{m}$, nên điểm $\mathfrak{m}$ không nằm trong tập $D(e_i)$ nào.
:::

::: solution exr:aff-injective
1. Nếu $f^\flat$ là đơn ánh thì ánh xạ $\varphi$ trên các hàm toàn cục cũng vậy. Ngược lại, cho $\varphi$ là đơn ánh và cho $a \in A$. Ánh xạ $f^\flat$ trên $D(a)$ là $A_a \to B_{\varphi(a)}$. Nếu $c/a^n$ được gửi đến $0$ thì $\varphi(a)^m\varphi(c) = 0$ với một $m$ nào đó. Vậy $\varphi(a^mc) = 0$ và $a^mc = 0$, và $c/a^n = 0$. Cho $s$ là một lát cắt trên một tập mở $U$ bất kỳ với $f^\flat(s) = 0$. Khi đó $s$ là $0$ trên mỗi $D(a) \subseteq U$, nên $s = 0$.
2. Giả sử $D(a)$ không giao với ảnh. Khi đó $f^{-1}(D(a)) = D(\varphi(a))$ là rỗng, và $\varphi(a)$ lũy linh. Vì $\varphi$ là đơn ánh, $a$ lũy linh và $D(a)$ là rỗng. Vậy ảnh là trù mật. Chiều ngược lại là sai. Ánh xạ thương $k[\varepsilon] \to k$ cho một phép đồng phôi, và nó không phải là đơn ánh. (Nếu $A$ là rút gọn thì chiều ngược lại đúng: với $a \in \ker\varphi$, tập $D(a)$ không giao với ảnh, nên nó rỗng và $a = 0$.)
:::

::: solution exr:aff-contact
1. Với $y = x^2$, vành là $k[x]/(x^3 - x^2) = k[x]/(x^2(x - 1)) \cong k[x]/(x^2) \times k$. Gốc tọa độ là điểm $x = 0$, và vành địa phương của nó là $k[x]/(x^2)$. Vành này có các iđêan $0 \subset (x) \subset (1)$, nên độ dài của nó là $2$. Điểm còn lại là $(1, 1)$, với vành địa phương $k$.
2. Với $y = F(x)$, vành là $k[x]/(F - G)$. Viết $F - G = x^mH$ với $H(0) \ne 0$ và $m \ge 1$. Khi đó vành địa phương tại $x = 0$ là $k[x]_{(x)}/(x^mH) = k[x]/(x^m)$, vì $H$ là một phần tử khả nghịch trong $k[x]_{(x)}$. Độ dài của nó là $m$, cấp của không điểm của $F - G$ tại $0$.
:::

::: solution exr:aff-reducible-curve
Ta có $4x - 2 = 2(2x - 1)$. Các iđêan $(2)$ và $(2x - 1)$ của $\mathbb{Z}[x]$ có tổng là $(1)$, vì $1 = x \cdot 2 - (2x - 1)$. Vậy giao của chúng là tích của chúng, và theo @thm:rcrt-crt
$$ B \cong \mathbb{Z}[x]/(2) \times \mathbb{Z}[x]/(2x - 1) \cong \mathbb{F}_2[x] \times \mathbb{Z}[1/2] . $$
Theo @exr:aff-product phổ là hợp rời của hai mảnh. Mảnh thứ nhất là cả thớ trên $2$: các điểm $(2)$ và $(2, g)$ với $\bar g \in \mathbb{F}_2[x]$ bất khả quy. Mảnh thứ hai là đường cong $V(2x - 1)$: các điểm $(2x - 1)$ và $(p, 2x - 1)$ với mọi số nguyên tố lẻ $p$. Phần tử lũy đẳng $e = 2x$ là $0$ trong $\mathbb{F}_2[x]$ và là $1$ trong $\mathbb{Z}[1/2]$. Kiểm tra: $e^2 - e = 2x(2x - 1) = x(4x - 2) = 0$ trong $B$.
:::

::: solution exr:aff-infinite-cover
1. Hệ thức $1 = \sum_i c_if_i$ có hữu hạn hạng tử, nên có một tập hữu hạn $J \subseteq I$ sao cho các $f_j$ với $j \in J$ sinh ra iđêan đơn vị. Nếu $m \in M$ được gửi đến $0$ trong mọi $M_{f_i}$ thì $m = 0$ theo định lý áp dụng cho $J$. Bây giờ cho $(m_i)_{i \in I}$ được gửi đến $0$ trong mọi $M_{f_if_{i'}}$. Định lý áp dụng cho $J$ cho ta $m \in M$ với $m/1 = m_j$ trong $M_{f_j}$ với mọi $j \in J$. Lấy $i \in I$. Ta phải chứng tỏ rằng $n = m/1 - m_i$ là $0$ trong $M_{f_i}$. Với $j \in J$, ảnh của $n$ trong $M_{f_if_j}$ là hiệu của các ảnh của $m_j$ và $m_i$, và hiệu này là $0$. Vậy $n$ được gửi đến $0$ trong $(M_{f_i})_{f_j}$ với mọi $j \in J$. Theo tính đơn ánh cho môđun $M_{f_i}$ và họ $J$, ta được $n = 0$.
2. Với $M = k[x]/(x)$ ta có $M_x = 0$, nên $M \to M_x$ không phải là đơn ánh. Với $M = k[x]$, ánh xạ thứ hai $M_x \to M_{x^2}$ là hiệu của hai ánh xạ bằng nhau, nên nó là $0$, và hạt nhân của nó là $k[x, x^{-1}]$. Ảnh của ánh xạ đầu tiên là $k[x]$. Vậy dãy không khớp ở giữa.
:::

::: solution exr:aff-punctured-ring
1. Một hàm trên $U$ là một cặp gồm $g \in A[x, y]_x$ và $h \in A[x, y]_y$ có cùng ảnh trong $A[x, y]_{xy}$. Vành $A[x, y]_{xy}$ là một $A$-môđun tự do với cơ sở $x^iy^j$, $i, j \in \mathbb{Z}$. Các phần tử $x$ và $y$ không phải là ước của không trong $A[x, y]$, nên hai vành $A[x, y]_x$ và $A[x, y]_y$ là các vành con. Vành thứ nhất được sinh như một môđun bởi các đơn thức với $j \ge 0$, và vành thứ hai bởi các đơn thức với $i \ge 0$. Một phần tử của cả hai chỉ có các đơn thức với $i, j \ge 0$, vì các tọa độ của nó trong cơ sở là duy nhất. Vậy $g = h \in A[x, y]$. Phép thu hẹp là đơn ánh, vì $A[x, y] \to A[x, y]_{xy}$ là đơn ánh.
2. Chỉ với $A = 0$. Nếu $U$ là afin thì phép bao hàm $U \to X$ là một cấu xạ giữa các lược đồ afin, và là một đẳng cấu trên các hàm toàn cục. Vậy nó là một đẳng cấu (@cor:aff-duality), và $V(x, y) = X \setminus U$ là rỗng. Nhưng $V(x, y)$ đồng phôi với phổ của $A[x, y]/(x, y) = A$. Vậy $A = 0$. Với $A = 0$ tập $U$ là rỗng, và nó là afin.
:::

::: solution exr:aff-quasi-compact
1. Tập $U$ là một hợp của các tập mở cơ bản. Nếu $U$ tựa compact thì hữu hạn tập trong số đó là đủ. Ngược lại, mỗi $D(f)$ là tựa compact (@exr:prsp-basic-open), và một hợp hữu hạn của các tập tựa compact là tựa compact. Phần bù của $D(f_1) \cup \dots \cup D(f_n)$ là $V(f_1, \dots, f_n)$, và điều này cho sự tương đương cuối cùng.
2. Gọi $e_n$ là dãy chỉ có số hạng ở vị trí $n$ bằng $1$. Iđêan $I$ được sinh bởi mọi $e_n$, nên $U = \bigcup_n D(e_n)$. Như trong @exr:aff-product, $D(e_n) = \operatorname{Spec}\mathbb{F}_2$ là một điểm, và $D(e_n) \cap D(e_m) = D(0) = \varnothing$ với $n \ne m$. Vậy $U$ là một tập vô hạn mà trong đó mỗi điểm là mở. Phủ gồm các điểm của nó không có phủ con hữu hạn.
3. Theo điều kiện bó, một hàm trên $U$ là một họ các hàm trên các tập rời nhau $D(e_n)$, tức là một họ các phần tử $a_n \in A_{e_n} = \mathbb{F}_2$. Vậy $\Gamma(U, \mathcal{O}) = \prod_n \mathbb{F}_2 = A$, và thu hẹp của $a \in A$ lên $D(e_n)$ là $a_n$.
:::

::: solution exr:aff-ultrafilters
1. Mỗi phần tử của $A$ là $1_P$ với đúng một $P$. Ta có $1_P1_Q = 1_{P \cap Q}$ và $1_P + 1_Q = 1_{P \triangle Q}$, trong đó $P \triangle Q$ là tập các phần tử nằm trong đúng một trong hai tập $P$ và $Q$.

   Cho $\mathfrak{p}$ là một iđêan nguyên tố và đặt $F = \{ P : 1_P \notin \mathfrak{p} \}$. Nếu $P, Q \in F$ thì $1_P1_Q \notin \mathfrak{p}$, nên $P \cap Q \in F$. Nếu $P \in F$ và $P \subseteq Q$ thì $1_P = 1_P1_Q \notin \mathfrak{p}$, nên $1_Q \notin \mathfrak{p}$ và $Q \in F$. Với $P' = \mathbb{N} \setminus P$ ta có $1_P1_{P'} = 0 \in \mathfrak{p}$ và $1_P + 1_{P'} = 1 \notin \mathfrak{p}$. Vậy đúng một trong hai phần tử đó thuộc $\mathfrak{p}$. Do đó $F$ là một siêu lọc.

   Ngược lại, cho $F$ là một siêu lọc và đặt $\mathfrak{p} = \{ 1_P : P \notin F \}$. Một trong hai tập $\mathbb{N}$ và $\varnothing$ thuộc $F$, nên $\mathbb{N} \in F$ theo tính chất thứ hai, và $\varnothing \notin F$. Vậy $0 \in \mathfrak{p}$ và $1 \notin \mathfrak{p}$. Nếu $P, Q \notin F$ thì các phần bù của chúng thuộc $F$, nên phần bù của $P \cup Q$ thuộc $F$, và $P \cup Q \notin F$. Khi đó tập nhỏ hơn $P \triangle Q$ không thuộc $F$. Nếu $P \notin F$ thì $P \cap Q \notin F$ với mọi $Q$. Vậy $\mathfrak{p}$ là một iđêan. Nếu $P, Q \in F$ thì $P \cap Q \in F$, nên $\mathfrak{p}$ là nguyên tố. Hai cách dựng này là nghịch đảo của nhau.
2. Các siêu lọc trong $D(1_P)$ là những siêu lọc chứa $P$. Với $n \in \mathbb{N}$, ánh xạ lấy giá trị $A \to \mathbb{F}_2$ tại $n$ có hạt nhân là một iđêan nguyên tố, và hạt nhân này ứng với siêu lọc gồm mọi tập chứa $n$. Một siêu lọc $F$ với $\{ n \} \in F$ là siêu lọc này: với $P$ mà $n \notin P$, phần bù của $P$ chứa $\{ n \}$, nên nó thuộc $F$. Các hàm $1_P$ với $P$ hữu hạn lập thành một iđêan không chứa $1$. Một iđêan tối đại chứa nó cho một siêu lọc không chứa tập hữu hạn nào, và siêu lọc này không ứng với $n$ nào.
:::

::: solution exr:aff-unit-counit
1. Đơn vị $u_X$ ứng với ánh xạ đồng nhất của $\Gamma(X, \mathcal{O}_X)$. Theo @eq:aff-point-map nó gửi $x$ đến iđêan nguyên tố gồm mọi hàm toàn cục $s$ với $s(x) = 0$. Đối đơn vị là một cấu xạ từ $\Gamma(\operatorname{Spec} A, \mathcal{O})$ đến $A$ trong phạm trù đối, tức là một đồng cấu $A \to \Gamma(\operatorname{Spec} A, \mathcal{O})$. Nó ứng với cấu xạ đồng nhất của $\operatorname{Spec} A$, nên nó là phép đồng nhất hóa của @thm:aff-structure-sheaf, một đẳng cấu.

   Với đẳng thức thứ nhất, hợp thành $\Gamma(X) \to \Gamma(\operatorname{Spec}\Gamma(X)) \to \Gamma(X)$ của đối đơn vị với $u_X^\flat$ là ánh xạ đồng nhất theo định nghĩa của $u_X$. Với đẳng thức thứ hai, ta lấy $u_{\operatorname{Spec} A} : \operatorname{Spec} A \to \operatorname{Spec}\Gamma(\operatorname{Spec} A)$, rồi đến cấu xạ giữa các phổ ứng với đối đơn vị $A \to \Gamma(\operatorname{Spec} A)$. Hợp thành là một cấu xạ $\operatorname{Spec} A \to \operatorname{Spec} A$. Trên các hàm toàn cục nó là ánh xạ đồng nhất của $A$. Theo @cor:aff-duality, nó là cấu xạ đồng nhất.
2. Ở đây $\Gamma(X, \mathcal{O}_X)$ là vành $A$ gồm mọi hàm $\mathbb{N} \to \mathbb{F}_2$, và $u_X$ gửi $n$ đến hạt nhân của ánh xạ lấy giá trị tại $n$. Theo @exr:aff-ultrafilters đây là điểm duy nhất mà siêu lọc của nó chứa $\{ n \}$, nên nó là tập mở $D(1_{\{ n \}})$. Do đó $u_X$ gửi mỗi tập con của $X$ đến một tập mở, và nó là một ánh xạ mở. Nó là đơn ánh và không phải là toàn ánh. Nó là một đẳng cấu lên tập mở $U$ của @exr:aff-quasi-compact.
:::

::: solution exr:aff-hausdorff
1. Trong một không gian Hausdorff mỗi điểm là đóng, và các điểm đóng của $\operatorname{Spec} A$ là các iđêan tối đại. Vậy mỗi iđêan nguyên tố là tối đại. Ngược lại, cho mỗi iđêan nguyên tố là tối đại. Căn lũy linh $\mathfrak{n}$ nằm trong mọi iđêan nguyên tố, nên $\operatorname{Spec} A/\mathfrak{n} \to \operatorname{Spec} A$ là một phép đồng phôi (@prop:prsp-functorial), và ta có thể giả sử $A$ là rút gọn. Cho $\mathfrak{p} \ne \mathfrak{q}$ là các iđêan nguyên tố. Vì $\mathfrak{p}$ là tối đại, nó không nằm trong $\mathfrak{q}$, và có $f \in \mathfrak{p}$ với $f \notin \mathfrak{q}$. Theo @exr:prsp-reduced-dim-zero tập mở $D(f)$ cũng là đóng. Vậy $D(f)$ và phần bù của nó là hai tập mở rời nhau, lần lượt chứa $\mathfrak{q}$ và $\mathfrak{p}$.
2. Cho $\mathfrak{p}$ là một iđêan nguyên tố. Các iđêan nguyên tố của $A_{\mathfrak{p}}$ là các iđêan nguyên tố của $A$ nằm trong $\mathfrak{p}$, nên $\mathfrak{p}A_{\mathfrak{p}}$ là iđêan nguyên tố duy nhất. Theo @thm:prsp-nilradical mọi phần tử của nó đều lũy linh. Nhưng một địa phương hóa của một vành rút gọn là rút gọn. Thật vậy, nếu $(a/s)^n = 0$ thì $ta^n = 0$ với một $t \notin \mathfrak{p}$ nào đó, nên $(ta)^n = 0$, $ta = 0$ và $a/s = 0$. Vậy $\mathfrak{p}A_{\mathfrak{p}} = 0$, và $A_{\mathfrak{p}}$ là một trường.

   Vành $A$ không nhất thiết là một tích của các trường. Lấy vành $A$ gồm các dãy trong $\mathbb{F}_2$ là hằng kể từ một vị trí nào đó. Nó là rút gọn. Mọi phần tử thỏa mãn $a^2 = a$, nên mỗi thương $A/\mathfrak{p}$ là một miền nguyên với $a(a - 1) = 0$ với mọi $a$. Đó là $\mathbb{F}_2$, và mọi iđêan nguyên tố là tối đại. Nếu $A$ là một tích của các trường thì tích đó là vô hạn, vì một tích hữu hạn của các trường có hữu hạn phần tử lũy đẳng, còn $A$ có vô hạn. Một tích vô hạn của các trường là không đếm được, nhưng $A$ là đếm được.
:::

::: solution exr:aff-finite-space
Ta chứng tỏ bằng quy nạp theo số điểm rằng có một $\mathbb{Q}$-đại số $A$ với $\operatorname{Spec} A \cong X$. Với $X = \varnothing$, lấy $A = 0$.

*Điểm $w$.* Cho $X$ khác rỗng. Với $x, y \in X$, viết $x \le y$ nếu $y$ nằm trong bao đóng của $x$. Đây là một thứ tự bộ phận, vì $X$ là một không gian $T_0$. Gọi $w$ là một phần tử tối tiểu. Không điểm nào khác có $w$ trong bao đóng của nó. Vậy $X' = X \setminus \{ w \}$ là hợp của các bao đóng của các điểm của nó, tức là của hữu hạn tập đóng. Do đó $X'$ là đóng và $\{ w \}$ là mở. Theo quy nạp có một $\mathbb{Q}$-đại số $C$ và một phép đồng phôi $X' \cong \operatorname{Spec} C$. Gọi $F$ là bao đóng của $w$ bỏ đi điểm $w$. Đây là một tập con đóng của $X'$, nên $F = V(J)$ với iđêan $J = \bigcap_{\mathfrak{p} \in F}\mathfrak{p}$ của $C$. Gọi $\mathfrak{p}_1, \dots, \mathfrak{p}_r$ là các phần tử tối tiểu của $F$. Khi đó $J = \mathfrak{p}_1 \cap \dots \cap \mathfrak{p}_r$, và $C/J$ là một vành con của tích các trường $\kappa(\mathfrak{p}_i)$.

*Một miền nguyên có hữu hạn iđêan tối đại.* Có một trường $E$ chứa một bản sao của mỗi $\kappa(\mathfrak{p}_i)$. Để có nó, lấy tích tensor của các $\kappa(\mathfrak{p}_i)$ trên $\mathbb{Q}$, vốn khác $0$, và chia cho một iđêan tối đại. Vậy ta có một đồng cấu $\delta : C \to E^r$ với hạt nhân $J$. Cho $a_1, \dots, a_r \in \mathbb{Q}$ là các số khác nhau. Gọi $B \subseteq E(t)$ là vành mọi phân thức $g/h$ với $g, h \in E[t]$, $h \ne 0$ và $h(a_i) \ne 0$ với mọi $i$. Ánh xạ lấy giá trị $\operatorname{ev} : B \to E^r$, $b \mapsto (b(a_1), \dots, b(a_r))$ là toàn ánh, nhờ phép nội suy. Gọi $I$ là hạt nhân của nó. Vành $B$ là một địa phương hóa của miền iđêan chính $E[t]$. Vậy các iđêan nguyên tố của nó là $(0)$ và các $(t - a_i)$. Với $r = 0$ điều này nghĩa là $B = E(t)$ và $I = B$.

*Vành cần tìm.* Đặt
$$ A = \{ (c, b) \in C \times B : \delta(c) = \operatorname{ev}(b) \} . $$
Đây là một $\mathbb{Q}$-đại số. Phép chiếu $A \to C$ là toàn ánh, vì $\operatorname{ev}$ là toàn ánh, và hạt nhân của nó là $I_1 = 0 \times I$. Phép chiếu $A \to B$ có hạt nhân $J_1 = J \times 0$ và ảnh $D = \{ b \in B : \operatorname{ev}(b) \in \delta(C) \}$, một miền nguyên chứa $I$. Vì $I_1J_1 = 0$, mỗi iđêan nguyên tố của $A$ chứa $I_1$ hoặc $J_1$. Vậy $\operatorname{Spec} A$ là hợp của hai tập con đóng,
$$ \operatorname{Spec} A = V(I_1) \cup V(J_1) , \qquad V(I_1) \cong \operatorname{Spec} C \cong X' , \qquad V(J_1) \cong \operatorname{Spec} D . $$

*Các iđêan nguyên tố của $D$.* Các iđêan nguyên tố chứa $I$ là các iđêan nguyên tố của $D/I \cong \delta(C) \cong C/J$. Chúng lập thành tập $F$. Cho $\mathfrak{q}$ là một iđêan nguyên tố của $D$ không chứa $I$, và cho $f \in I \setminus \mathfrak{q}$. Khi đó $D_f = B_f$, vì $b/f^n = bf/f^{n + 1}$ và $bf \in I \subseteq D$. Vì $f \ne 0$ thuộc mọi iđêan $(t - a_i)$, iđêan nguyên tố duy nhất của $B_f$ là $(0)$. Vậy $\mathfrak{q} = (0)$. Ngược lại, $(0)$ không chứa $I$, vì $I \ne 0$: với $r \ge 1$, tích của các $t - a_i$ thuộc $I$, và với $r = 0$ ta có $I = B \ne 0$. Vậy $\operatorname{Spec} D = F \cup \{ (0) \}$, và bao đóng của $(0)$ là toàn bộ $\operatorname{Spec} D$.

*Không gian.* Giao $V(I_1) \cap V(J_1) = V(I_1 + J_1)$ ứng với vành $A/(I_1 + J_1) \cong C/J$. Vậy nó là tập $F$, cả trong $\operatorname{Spec} C$ lẫn trong $\operatorname{Spec} D$. Gửi $w$ đến điểm $(0)$ của $\operatorname{Spec} D$, và $X'$ đến $V(I_1)$. Đây là một song ánh $X \to \operatorname{Spec} A$. Một tập con của $\operatorname{Spec} A$ là đóng khi và chỉ khi các giao của nó với $V(I_1)$ và $V(J_1)$ là đóng. Một tập con của $X$ là đóng khi và chỉ khi các giao của nó với $X'$ và với bao đóng $F \cup \{ w \}$ của $w$ là đóng. Trên $X'$ và $V(I_1)$ các tập đóng tương ứng với nhau theo cách chọn $C$. Trên $F \cup \{ w \}$ các tập đóng là toàn bộ tập này và các tập con đóng của $F$, và điều tương tự đúng với $\operatorname{Spec} D$. Vậy song ánh này là một phép đồng phôi.
:::

::: solution exr:aff-five-fractions
Các lời gọi nằm trong các phép thử `TestGlueFiveIntegers`, `TestGlueFivePolynomials` và `TestGlueFivePoints`.

1. Kết quả là $b = 17$, với $N = 0$. Một hệ thức mà bạn có thể kiểm tra bằng tay là $1155 - 770 - 2 \cdot 462 + 330 + 210 = 1$. Nó cho $19635 - 13090 - 2 \cdot 7854 + 5610 + 3570 = 17$. Không thể bỏ đi phân số nào. Các mẫu số là $2310/p$ với $p = 2, 3, 5, 7, 11$, và bốn số bất kỳ trong đó có một ước nguyên tố chung. Vậy bốn tập bất kỳ trong số đó không phủ $\operatorname{Spec}\mathbb{Z}$, và chương trình báo điều này.
2. Cả hai kết quả là $g = 5x^3 + x^2 + 3$, và $N = 0$. Trên đường thẳng, các phân thức $gf_i/f_i$ đều bằng $g$. Trên lược đồ con đóng, với năm điểm $0, \dots, 4$, tập mở $D(f_i)$ chỉ là một điểm $x = i$, và ở đó phân thức $v_if_i/f_i$ là hằng số $v_i$. Các số $v_i$ là các giá trị $g(0) = 3$, $g(1) = 9 = 2$, $g(2) = 47 = 5$, $g(3) = 147 = 0$ và $g(4) = 339 = 3$. Chỉ có một đa thức bậc nhiều nhất $4$ có năm giá trị này. Vậy phép dán là phép nội suy, và tổng $\sum_i c_if_iv_i$ với các hằng số $c_i = 1/f_i(i)$ là công thức Lagrange.
3. Kết quả là $b = 22313$, với $N = 0$. Tập $D(f_i)$ là điểm của số nguyên tố chia hết $q_i$, và vành của nó là $\mathbb{Z}/q_i$. Vậy $b$ là nghiệm của $b \equiv 1 \pmod 8$, $b \equiv 2 \pmod 9$, $b \equiv 3 \pmod 5$, $b \equiv 4 \pmod 7$ và $b \equiv 5 \pmod{11}$, và nó là nghiệm duy nhất từ $0$ đến $27719$.
:::

::: solution exr:aff-lean
Một điểm $x$ nằm trong $D(fg)$ khi $fg \notin \mathfrak{p}_x$. Nếu $f \in \mathfrak{p}_x$ hoặc $g \in \mathfrak{p}_x$ thì $fg \in \mathfrak{p}_x$, vì $\mathfrak{p}_x$ là một iđêan. Nếu $fg \in \mathfrak{p}_x$ thì $f \in \mathfrak{p}_x$ hoặc $g \in \mathfrak{p}_x$, vì nó là nguyên tố.

```lean
import Mathlib.RingTheory.Spectrum.Prime.Topology

open PrimeSpectrum in
example (R : Type*) [CommRing R] (f g : R) :
    basicOpen (f * g) = basicOpen f ⊓ basicOpen g := by
  ext x
  constructor
  · intro h
    exact ⟨fun hf => h (x.asIdeal.mul_mem_right g hf),
      fun hg => h (x.asIdeal.mul_mem_left f hg)⟩
  · rintro ⟨hf, hg⟩ h
    exact (x.isPrime.mem_or_mem h).elim hf hg
```
:::

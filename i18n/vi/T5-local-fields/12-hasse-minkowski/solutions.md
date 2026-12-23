---
title: "Lời giải"
source: content/T5-local-fields/12-hasse-minkowski/solutions.md
source_hash: "f7b53aa8"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lhmk-opening
1. Với $m = 1$, ta được $s = -\frac{22}{12} = -\frac{11}6$ và điểm $\left(-\frac13, -\frac43\right)$. Nếu không kể dấu, đây là nghiệm $(1, 4, 3)$.
2. Đó là các chỗ $\infty$, $2$, $3$, $5$ và $11$. Theo công thức tích ở mục tiếp theo, một trong các chỗ này được miễn kiểm tra. Một nghiệm nhỏ là $(1, 1, 1)$.
3. Cho $(x, y, z, w)$ là một nghiệm nguyên thủy trong $\mathbb{Z}_2$. Nếu $w$ lẻ thì $15w^2 \equiv 7 \pmod 8$, mà một tổng của ba bình phương không bao giờ đồng dư với $7$ modulo $8$. Nếu $w$ chẵn thì $4$ là ước của $x^2 + y^2 + z^2$, nên $x$, $y$ và $z$ chẵn. Ta gặp mâu thuẫn.
:::

::: answer chk:lhmk-product-formula
1. Tại $\infty$, dấu là $1$. Tại $2$, ta có $10 = 2 \cdot 5$ và $21 \equiv 5 \pmod 8$, nên số mũ là $e(5)e(21) + o(21) = 0 + 1$ modulo $2$, và dấu là $-1$. Tại $3$, dấu là $\left(\frac{10}3\right) = 1$, tại $5$, dấu là $\left(\frac{21}5\right) = 1$, và tại $7$, dấu là $\left(\frac{10}7\right) = \left(\frac37\right) = -1$. Tích bằng $1$.
2. Vì $5 \equiv 1 \pmod 4$, dấu tại $2$ là $1$. Vậy các dấu tại $5$ và $103$ bằng nhau: $\left(\frac5{103}\right) = \left(\frac{103}5\right) = \left(\frac35\right) = -1$.
3. Đường cônic có điểm tại cả hai chỗ hoặc không có điểm tại chỗ nào trong hai chỗ ấy.
:::

::: answer chk:lhmk-given-symbols
1. Chẳng hạn $x = 6$. Tại $3$, dấu là $\left(\frac53\right) = -1$, tại $2$, dấu là $(-1)^{o(5)} = -1$, và tại $5$, dấu là $\left(\frac65\right) = 1$.
2. Với $3$ và $\infty$, lấy $x = -3$. Dấu tại $3$ là $\left(\frac{-1}3\right) = -1$, và dấu tại $2$ là $1$, vì $-3 \equiv 1 \pmod 4$. Với $5$ và $7$, không có số nào như vậy: số $-1$ là bình phương trong $\mathbb{Q}_5$, nên $(-1, x)_5 = 1$ với mọi $x$.
3. Số $t$ là tích của các số nguyên tố trong $T$, nên $T$ phải hữu hạn. Công thức $(a_i, x)_\ell = \left(\frac{a_i}\ell\right)$ chỉ dành cho $\ell$ lẻ. Trong Trường hợp 1, ta không mất gì, vì $2 \in S$.
:::

::: answer chk:lhmk-theorem
1. Với hạng $4$, định lý Dirichlet nằm trong chứng minh của @thm:lhmk-given-symbols. Bước từ hạng $4$ đến hạng $5$ chỉ dùng xấp xỉ yếu. Nhưng phép quy nạp bắt đầu với hạng $4$, nên ở đó cũng cần định lý Dirichlet.
2. Chẳng hạn $10 = 3^2 + 1^2 = 3 \cdot 1^2 + 7 \cdot 1^2$.
3. Với hạng $4$, dạng $g$ là một dạng khả nghịch hạng $2$ tại các chỗ nằm ngoài $S$. Nó chỉ có nghiệm nếu số đối của biệt thức của nó là bình phương modulo $p$. Tại mọi chỗ khác, ta phải chọn giá trị $c$ một cách cẩn thận, và có vô số chỗ như vậy.
:::

::: answer chk:lhmk-consequences
1. Với mọi $c \geq 1$. Dạng này có hạng $5$ và không xác định. Đây là định lý Meyer.
2. Không. Cả hai dạng có biệt thức $6$. Dạng thứ nhất chỉ có các dấu $(1, 6)_v = 1$. Với dạng thứ hai, $(2, 3)_3 = \left(\frac23\right) = -1$.
3. Không. Vì $d = 1$ là bình phương tại mỗi số nguyên tố, muốn có nghiệm thì phải có $\varepsilon_p = (-1, -1)_p$ với mọi $p$. Khi đó $\varepsilon_2 = -1$ và $\varepsilon_p = 1$ với các số nguyên tố khác. Với một dạng xác định dương, $\varepsilon_\infty = 1$. Vậy tích của mọi dấu bằng $-1$, và điều này không thể xảy ra.
:::

::: answer chk:lhmk-three-squares
1. Các số $96 = 4^2 \cdot 6$ và $1000 = 4 \cdot 250$ là tổng của ba bình phương. Các số $112 = 4^2 \cdot 7$ và $2023 = 8 \cdot 252 + 7$ thì không.
2. Điểm gần là $y = (1, 0)$. Với $t = 5$ và $x = (7, 1)$, ta được $a = 1 - 2 = -1$, $b = 2 \cdot 2 \cdot 5 - 2 \cdot 7 = 6$ và $t' = -5 + 6 = 1$. Điểm mới là $-(7, 1) + 6(1, 0) = (-1, -1)$.
3. Điều kiện đúng với $x^2 + y^2$, với cận $\frac12$, và với $x^2 + 2y^2$, với cận $\frac34$. Với $x^2 + 3y^2$, nó sai: tại $\left(\frac12, \frac12\right)$, giá trị nhỏ nhất là $\frac14 + \frac34 = 1$. Với $x^2 + xy + y^2 = \left(x + \frac y2\right)^2 + \frac34y^2$, trước hết ta chọn tọa độ thứ hai rồi chọn tọa độ thứ nhất. Giá trị thu được không vượt quá $\frac14 + \frac3{16} < 1$, nên điều kiện đúng.
:::

::: answer chk:lhmk-failure
1. Việc $2$ là bình phương được dùng để chứng tỏ rằng $y$ là bình phương modulo $17$, kể cả khi $y$ chẵn. Việc $2$ không là lũy thừa bậc bốn cho mâu thuẫn ở cuối.
2. Modulo $7$, ta có $17 \equiv 3$, và $(1, 2, 0)$ là một nghiệm, vì $2 \cdot 4 = 8 \equiv 1$. Modulo $11$, ta có $17 \equiv 6$, và $(1, 5, 1)$ là một nghiệm: $2 \cdot 25 = 50 \equiv 6$ và $1 - 6 = -5 \equiv 6$.
3. Có. Lấy $x = 1$. Ta cần $y^2 = -8$, và $-8 \equiv 9 = 3^2 \pmod{17}$. Vậy $-8$ là bình phương trong $\mathbb{Z}_{17}$.
:::

::: answer chk:lhmk-integral
1. Cả hai biệt thức bằng $-20$: $0 - 4 \cdot 5$ và $4 - 4 \cdot 6$. Hai dạng không tương đương trên $\mathbb{Q}$. Dạng chéo của dạng thứ hai là $\langle 2, 10 \rangle$, vì $2x^2 + 2xy + 3y^2 = 2\left(x + \frac y2\right)^2 + \frac52y^2$ và $\frac52 = 10 \cdot \frac14$. Dấu $(2, 10)_5 = \left(\frac25\right)$ là $-1$, còn $(1, 5)_5 = 1$.
2. Vectơ $\left(1, \frac12\right)$ có giá trị $1 + \frac12 + \frac64 = 3$.
3. Trong $\mathbb{Z}_2$, phương trình có nghiệm. Dạng này tương đương với $2x^2 + xy + 3y^2$ trên $\mathbb{Z}_2$, và dạng sau có giá trị $2$ tại $(1, 0)$. Trong $\mathbb{Z}$, thì không, vì phương trình $(2x + y)^2 + 23y^2 = 8$ không có nghiệm.
:::

::: answer chk:lhmk-computing
1. Dạng thứ nhất không có nghiệm. Tại $p = 2$, ta có $d = 1$, và $\varepsilon_2$ khác $(-1, -1)_2$. Tại $p = 3$ cũng không có nghiệm, vì $x^2 + y^2$ không biểu diễn số nào có định giá lẻ tại $3$. Dạng thứ hai không có nghiệm tại $p = 2$. Số $28$ là $7$ nhân với một bình phương, nên đây là @ex:lhmk-one-bad-place.
2. Lấy $t = 3$. Khi đó $9 - 2 = 7 \cdot 1 \cdot 1^2$, nên $b_1 = m = 1$ và $(x_1, y_1, z_1) = (0, 1, 1)$. Ta được $(x, y, z) = (1, 1, 3)$, và $2 + 7 = 9$.
3. Theo @thm:lqfm-isotropy, mỗi dạng có hạng ít nhất là $5$ có nghiệm trong mỗi $\mathbb{Q}_p$.
:::

## Bài tập

::: solution exr:lhmk-two-conics
1. Nghiệm $(2, 1, 1)$ cho $12 + 7 = 19$.
2. Không có nghiệm. Giả sử $(x, y, z)$ là một nghiệm nguyên mà ba số không có ước nguyên tố chung. Modulo $3$, ta được $2x^2 + 2y^2 \equiv 0$, nên $x \equiv y \equiv 0$, vì $-1$ không là bình phương modulo $3$. Khi đó $9$ là ước của $21z^2$, và $3 \mid z$, mâu thuẫn. (Số nguyên tố xấu thứ hai là $11$.)
:::

::: solution exr:lhmk-bad-places
Dạng này là $\langle 1, 1, -21 \rangle$, và theo @eq:lqfm-ternary, dấu của nó tại $v$ là $(21, 21)_v = (21, -1)_v$. Dấu này là $1$ với $v = \infty$. Với $v = 3$, nó là $\left(\frac{-1}3\right) = -1$, và với $v = 7$, nó là $\left(\frac{-1}7\right) = -1$. Tại $2$, nó là $1$, vì $21 \equiv 1 \pmod 4$. Vậy các chỗ xấu là $3$ và $7$.
:::

::: solution exr:lhmk-small-squares
Ta có $11 = 9 + 1 + 1$, $14 = 9 + 4 + 1$ và $19 = 9 + 9 + 1$. Ta cũng có $7 = 4 + 1 + 1 + 1$. Các số $4^a(8b + 7)$ từ $100$ đến $120$ là $103$, $111$, $119$ và $112 = 16 \cdot 7$.
:::

::: solution exr:lhmk-only-real
Lấy $x^2 + y^2 + z^2 + 2w^2$. Với $p$ lẻ, dạng $\langle 1, 1, 1 \rangle$ đã có nghiệm. Với $p = 2$, biệt thức $2$ không là bình phương, nên có nghiệm theo @thm:lqfm-isotropy. Dạng này xác định dương. Với hạng $3$, điều này không thể xảy ra, vì số chỗ xấu là số chẵn (@cor:lhmk-one-place).
:::

::: solution exr:lhmk-three-five
1. Với cặp $(3, 5)$: $(3, 5)_3 = \left(\frac53\right)$, $(3, 5)_5 = \left(\frac35\right)$, và $(3, 5)_2 = 1$, vì $e(5) = 0$ modulo $2$. Với cặp $(3, 7)$: $(3, 7)_3 = \left(\frac73\right)$, $(3, 7)_7 = \left(\frac37\right)$, và $(3, 7)_2 = -1$, vì $e(3)$ và $e(7)$ lẻ. Mọi dấu khác bằng $1$.
2. Ta có $\left(\frac53\right) = \left(\frac23\right) = -1$. Tích bằng $1$, nên $\left(\frac35\right) = -1$. Ta có $\left(\frac73\right) = \left(\frac13\right) = 1$. Tích của các dấu tại $2$ và $7$ phải bằng $1$, nên $\left(\frac37\right) = -1$.
:::

::: solution exr:lhmk-primes-two-squares
1. Theo @cor:lhmk-represents, ta cần $(p, -2)_v = (1, 2)_v = 1$ với mọi $v$ (@lem:lqfm-binary-values). Với $p = 2$, điều này đúng, vì $2 = 0 + 2 \cdot 1$. Với $p$ lẻ, chỉ cần kiểm tra hai chỗ $2$ và $p$, và một trong hai chỗ được miễn kiểm tra. Vậy điều kiện là $\left(\frac{-2}p\right) = 1$, tức là $p \equiv 1$ hoặc $p \equiv 3 \pmod 8$.
2. Với $x \in \mathbb{Q}^2$, có một điểm nguyên $y$ với $Q(x - y) \leq \frac14 + 2 \cdot \frac14 = \frac34 < 1$. Vậy @lem:lhmk-davenport-cassels cho các số nguyên $x$ và $y$.
:::

::: solution exr:lhmk-given-bad
Theo @eq:lqfm-ternary, dạng $\langle a, b, -1 \rangle$ xấu tại đúng các chỗ với $(a, b)_v = -1$.

1. Lấy $a = 2$, $b = 15$. Các dấu tại $3$ và $5$ là $\left(\frac23\right) = \left(\frac25\right) = -1$. Tại $2$, dấu là $(-1)^{o(15)} = 1$.
2. Lấy $a = -1$, $b = -3$. Dấu tại $\infty$ là $-1$, và dấu tại $3$ là $\left(\frac{-1}3\right) = -1$. Tại $2$, dấu là $1$, vì $-3 \equiv 1 \pmod 4$.
3. Lấy $a = -7$, $b = -15$. Tại $\infty$, dấu là $-1$. Tại $3$ và $5$, dấu là $\left(\frac{-7}3\right) = \left(\frac23\right) = -1$ và $\left(\frac{-7}5\right) = \left(\frac35\right) = -1$. Tại $7$, dấu là $\left(\frac{-15}7\right) = \left(\frac{-1}7\right) = -1$. Số các dấu $-1$ là số chẵn, nên dấu tại $2$ là $1$.
:::

::: solution exr:lhmk-all-points
1. Chia cho $z^2$ và lấy $P = \left(\frac13, \frac43\right)$. Một đường thẳng qua $P$ có hệ số góc $m$ gồm các điểm $\left(\frac13 + s, \frac43 + ms\right)$. Vì $P$ nằm trên đường cong, phương trình của $s$ là
$$ s \Bigl( (5 + 7m^2)s + \tfrac{10 + 56m}3 \Bigr) = 0 . $$
Vậy điểm thứ hai có $s = -\frac{10 + 56m}{3(5 + 7m^2)}$ và
$$ X = \frac{7m^2 - 56m - 5}{3(5 + 7m^2)} , \qquad Y = \frac{20 - 10m - 28m^2}{3(5 + 7m^2)} . $$
Với $m = \frac uw$, đây là bộ ba của bài tập, chia cho tọa độ thứ ba của nó. Tọa độ thứ ba không bao giờ bằng $0$. Với $w = 0$, bộ ba là $7u^2(1, -4, 3)$, và đây là điểm thứ hai trên đường thẳng đứng qua $P$. Chính điểm $P$ ứng với tiếp tuyến, với $m = -\frac{10}{56} = -\frac5{28}$. Vậy mỗi điểm hữu tỉ của đường cong nằm trên một trong các đường thẳng này. Một nghiệm khác $0$ có $z \neq 0$, vì $5x^2 + 7y^2 = 0$ chỉ có nghiệm bằng $0$. Vậy nó là một bội của một bộ ba.
2. Với $(1, -1)$, ta được $(7 + 56 - 5, 20 + 10 - 28, 36) = (58, 2, 36) = 2 \cdot (29, 1, 18)$. Quả thật, $5 \cdot 841 + 7 = 4212 = 13 \cdot 324$.
:::

::: solution exr:lhmk-scaled-sum
1. Các vectơ $(1, 1)$ và $(1, -1)$ trực giao đối với $x^2 + y^2$, và cả hai có giá trị $2$. Vậy trong cơ sở này, dạng là $\langle 2, 2 \rangle$. Với cặp thứ hai, $(3, 3)_3 = (3, -1)_3 = -1$, nhưng $(1, 1)_3 = 1$.
2. Khi và chỉ khi $a$ là tổng của hai bình phương của số hữu tỉ. Nếu hai dạng tương đương thì $x^2 + y^2$ biểu diễn $a$. Nếu $a = r^2 + s^2$ thì $(r, s)$ và $(-s, r)$ trực giao, và cả hai có giá trị $a$.
:::

::: solution exr:lhmk-four-rational
Cho $a > 0$ là số hữu tỉ và $Q = \langle 1, 1, 1, 1 \rangle$. Theo @cor:lhmk-represents, ta xét từng chỗ. Tại $\infty$, số $a$ có căn bậc hai thực. Với một số nguyên tố lẻ, dạng $\langle 1, 1, 1 \rangle$ đẳng hướng, nên nó biểu diễn mọi số. Với $p = 2$, dạng $\langle 1, 1, 1, 1, -a \rangle$ có hạng $5$ và có nghiệm theo @thm:lqfm-isotropy, nên $Q$ biểu diễn $a$ theo @cor:lqfm-represents. Lập luận cuối dùng được cho mỗi số nguyên tố, nên chỉ có $\infty$ cần một lập luận riêng.
:::

::: solution exr:lhmk-repair
1. Cho $x = (x_1, x_2)$, và gọi $\delta_i \leq \frac12$ là khoảng cách từ $x_i$ đến số nguyên gần nhất. Giá trị nhỏ nhất của $Q(x - y)$ là $\delta_1^2 + 3\delta_2^2 \leq \frac14 + \frac34 = 1$. Giá trị này chỉ bằng $1$ nếu $\delta_1 = \delta_2 = \frac12$. Vậy điều kiện sai khi và chỉ khi $2x_1$ và $2x_2$ là các số nguyên lẻ.
2. Ta có thể đổi dấu của $b$. Vậy ta có thể giả sử $a + b \equiv 0 \pmod 4$. Khi đó $a - 3b = (a + b) - 4b \equiv 0 \pmod 4$. Ta tính
$$ \Bigl( \frac{a - 3b}4 \Bigr)^2 + 3\Bigl( \frac{a + b}4 \Bigr)^2 = \frac{4a^2 + 12b^2}{16} = \frac{a^2 + 3b^2}4 = n . $$
Ở đây các hạng tử hỗn hợp $-6ab$ và $6ab$ triệt tiêu nhau.
3. Giả sử $Q$ biểu diễn $n$ trên $\mathbb{Q}$. Ta đi theo chứng minh của @lem:lhmk-davenport-cassels với một nghiệm $\frac1tx$ có mẫu số $t$ nhỏ nhất. Nếu có một điểm gần thì $t = 1$ hoặc $t$ không phải là nhỏ nhất. Nếu không có điểm gần nào thì $\frac1tx = \left(\frac a2, \frac b2\right)$ với $a$ và $b$ lẻ, và phần 2 cho một nghiệm nguyên. Một số nguyên tố $p$ có dạng này trên $\mathbb{Q}$ nếu $(p, -3)_v = 1$ với mọi $v$. Với $p = 3$, điều này đúng. Với $p = 2$, dấu tại $3$ là $\left(\frac23\right) = -1$. Với $p > 3$, dấu tại $2$ là $1$, vì $-3 \equiv 1 \pmod 4$ và $p$ lẻ. Tại $3$, dấu là $\left(\frac p3\right)$. Vậy các số nguyên tố cần tìm là $3$ và mọi $p \equiv 1 \pmod 3$.
:::

::: solution exr:lhmk-two-z-squared
Nếu $n = x^2 + y^2 + 2z^2$ thì
$$ 2n = (x + y)^2 + (x - y)^2 + (2z)^2 . $$
Vậy $2n$ là tổng của ba bình phương. Bây giờ cho $2n = u^2 + v^2 + w^2$. Tổng này chẵn, nên số các số lẻ trong $u$, $v$, $w$ là $0$ hoặc $2$. Vậy ta có thể giả sử $w$ chẵn, còn $u$ và $v$ có cùng tính chẵn lẻ. Với $x = \frac{u + v}2$, $y = \frac{u - v}2$ và $z = \frac w2$, ta được $x^2 + y^2 + 2z^2 = n$.

Vậy $n$ có dạng đã nêu khi và chỉ khi $2n$ là tổng của ba bình phương. Theo @thm:lhmk-three-squares, điều này sai khi và chỉ khi $2n = 4^c(8b + 7)$. Vì $2n$ chẵn, $c \geq 1$. Với $c = a + 1$, đẳng thức này là $n = 2 \cdot 4^a(8b + 7) = 4^a(16b + 14)$.
:::

::: solution exr:lhmk-definite-two-primes
1. Một dạng xác định dương không có nghiệm tại $\infty$. Vậy nếu có hai số nguyên tố xấu thì sẽ có ba chỗ xấu. Điều này mâu thuẫn với @cor:lhmk-one-place.
2. Theo xấp xỉ yếu, có một số $d > 0$ là bình phương trong $\mathbb{Q}_p$ và trong $\mathbb{Q}_q$, nhưng không là bình phương trong $\mathbb{Q}_r$ với một số nguyên tố $r$ khác $p$ và $q$. Ta chọn các dấu $\varepsilon_\ell = -(-1, -1)_\ell$ với $\ell = p$ và $\ell = q$, $\varepsilon_\infty = 1$, và $\varepsilon_\ell = (-1, -1)_\ell$ với mọi số nguyên tố $\ell \neq r$ còn lại. Ta chọn dấu $\varepsilon_r$ sao cho tích bằng $1$. Theo @thm:lhmk-existence, có một dạng hạng $4$ với biệt thức $d$, ký số $(4, 0)$ và các dấu này. Theo @thm:lqfm-isotropy, nó không có nghiệm tại $p$ và $q$. Tại $r$, nó có nghiệm vì $d$ không là bình phương ở đó. Tại mọi số nguyên tố khác, nó có nghiệm nhờ dấu của nó.
3. Không. Với $d = 1$, dạng có nghiệm tại $\ell$ khi và chỉ khi $\varepsilon_\ell = (-1, -1)_\ell$. Tích của các dấu $(-1, -1)_v\varepsilon_v$ trên mọi $v$ bằng $1$. Tại $\infty$, dấu này là $-1$. Vậy số các số nguyên tố xấu là số lẻ.
:::

::: solution exr:lhmk-three-factors
1. Ba số $p$, $q$ và $pq$ không là bình phương, nên $f$ không có nghiệm hữu tỉ. Nó có nghiệm thực $\sqrt p$. Với $\ell = 2$, số $p \equiv 1 \pmod 8$ là bình phương trong $\mathbb{Q}_2$. Với $\ell = p$, số $q$ là bình phương modulo $p$, nên cũng là bình phương trong $\mathbb{Q}_p$. Với $\ell = q$ lẻ, ta có $\left(\frac pq\right) = \left(\frac qp\right) = 1$ theo luật thuận nghịch, vì $p \equiv 1 \pmod 4$. Vậy $p$ là bình phương trong $\mathbb{Q}_q$. Với mọi $\ell$ khác, tích của các ký hiệu $\left(\frac p\ell\right)$, $\left(\frac q\ell\right)$ và $\left(\frac{pq}\ell\right)$ bằng $1$. Vậy ít nhất một trong các ký hiệu này bằng $1$. Ví dụ nhỏ nhất là $p = 17$ và $q = 2$, vì $6^2 = 36 \equiv 2 \pmod{17}$. Các số nguyên tố nhỏ hơn $17$ không đồng dư với $1$ modulo $8$.
2. Không. Định lý chỉ nói về một dạng toàn phương $x^2 - py^2$. Mỗi nhân tử trong ba nhân tử không có nghiệm tại vô số số nguyên tố. Với các số nguyên tố khác nhau, nhân tử có nghiệm cũng khác nhau.
:::

::: solution exr:lhmk-other-primes
1. Ta đi lại chứng minh của @thm:lhmk-lind-reichardt. Với $\mathbb{R}$, với $p = q$ và với $p \equiv \pm 1 \pmod 8$, số $2$ là một bình phương $c^2$, và $(c, c, 0)$ là một nghiệm. Với $p = 2$, số $q \equiv 1 \pmod{16}$ là lũy thừa bậc bốn trong $\mathbb{Z}_2$: căn bậc hai $u \equiv 1 \pmod 8$ của nó lại là bình phương. Với $p \equiv 5 \pmod 8$ và $p \equiv 3 \pmod 8$, chứng minh chỉ dùng một điều về $17$: số $p$ không là ước của nó.
2. Chứng minh cho $17$ vẫn dùng được. Một số nguyên tố lẻ $p \mid y$ có $\left(\frac qp\right) = 1$, và khi đó $\left(\frac pq\right) = 1$, vì $q \equiv 1 \pmod 4$. Số $2$ là bình phương modulo $q$, vì $q \equiv 1 \pmod 8$. Vậy $y$ là bình phương modulo $q$, và $2$ sẽ là lũy thừa bậc bốn modulo $q$. Với $q = 97$, số $2$ là lũy thừa bậc bốn khi và chỉ khi $2^{24} \equiv 1$. Nhưng $2^{12} = 4096 = 42 \cdot 97 + 22$ và $22^2 = 484 = 5 \cdot 97 - 1$. Vậy $2^{24} \equiv -1$.
3. Nghiệm $(5, 16, 1)$ cho $2 \cdot 256 = 512 = 625 - 113$.
:::

::: solution exr:lhmk-rank-four-again
1. Một nghiệm trong một không gian con là một nghiệm của $Q$. Bây giờ cho $Q$ đẳng hướng. Theo @eq:lqfm-split, ta có $Q \cong \langle 1, -1 \rangle \perp \langle e, f \rangle$. Biệt thức là $-ef$, và nó là bình phương. Vậy $f$ thuộc lớp của $-e$, và $\langle e, f \rangle$ cũng đẳng hướng. Do đó $K^4$ chứa một mặt phẳng mà trên đó $Q$ bằng $0$: nó được sinh bởi hai nghiệm, mỗi nghiệm thuộc một trong hai phần. Mặt phẳng này và một không gian con có số chiều $3$ có một vectơ chung khác $0$.
2. Một nghiệm trên $K$ là một nghiệm trên $L$. Với chiều kia, giả sử $Q(u + \sqrt d\,w) = 0$, trong đó $u$ và $w$ không đồng thời bằng $0$. Điều này có nghĩa là
$$ Q(u) + d\,Q(w) = 0 , \qquad B(u, w) = 0 . $$
Giả sử $Q$ không có nghiệm trên $K$. Khi đó $u \neq 0$ và $w \neq 0$. Với $e = Q(w) \neq 0$, ta có $Q(u) = -de \neq 0$. Hai vectơ này trực giao, nên chúng là một cơ sở của một mặt phẳng với dạng $\langle e, -de \rangle$. Do đó $Q \cong \langle e, -de \rangle \perp \langle f, g \rangle$, và biệt thức là $-de^2fg$. Nó thuộc lớp của $d$, nên $-fg$ là bình phương. Khi đó $\langle f, g \rangle$ có nghiệm trên $K$, mâu thuẫn.
3. Cho $Q$ có hạng $4$ trên $\mathbb{Q}$ và có nghiệm tại mỗi chỗ, và gọi $d$ là biệt thức của nó. Nếu $d$ là bình phương thì theo phần 1 trên $\mathbb{Q}_v$, thu hẹp $Q'$ trên một không gian con không suy biến có số chiều $3$ có nghiệm tại mỗi chỗ. Vậy $Q'$ có nghiệm hữu tỉ. Nếu $d$ không là bình phương, đặt $L = \mathbb{Q}(\sqrt d)$. Mỗi bổ sung đầy đủ $L_w$ chứa một trường $\mathbb{Q}_v$, nên $Q$ có nghiệm trên $L_w$. Trên $L_w$, biệt thức là bình phương, và theo phần 1, $Q'$ có nghiệm trên $L_w$. Theo định lý cho hạng $3$ trên $L$, dạng $Q'$ có nghiệm trên $L$. Vậy $Q$ đẳng hướng trên $L$, và theo phần 2, nó đẳng hướng trên $\mathbb{Q}$.
:::

::: solution exr:lhmk-compute-share
Một dạng có ba hệ số cùng dấu không có nghiệm thực. Các dạng này chiếm một phần tư của mọi dạng. Với các dạng còn lại, ta có thể đổi mọi dấu và hoán đổi các biến, nên chỉ cần đếm các dạng $\langle a, b, -c \rangle$ với $1 \leq a, b, c \leq N$. Phép thử `TestShare` tìm ra các số sau.

| $N$ | có nghiệm | trong số $N^3$ | tỉ lệ trong mọi dạng |
| --- | --- | --- | --- |
| $10$ | $502$ | $1000$ | $37.7\%$ |
| $25$ | $5361$ | $15625$ | $25.7\%$ |
| $50$ | $33514$ | $125000$ | $20.1\%$ |

Cột cuối bằng $\frac34$ của thương. Cho $p$ là một số nguyên tố lẻ là ước của đúng một hệ số, với số mũ lẻ. Khi đó hai hệ số kia, $a$ và $b$, phải thỏa mãn $\left(\frac{-ab}p\right) = 1$, và điều này đúng với khoảng một nửa số cặp. Trung bình thì các số lớn có nhiều ước nguyên tố hơn, nên có nhiều điều kiện như vậy hơn.
:::

::: solution exr:lhmk-lean
```lean
import Mathlib

theorem no_zero_aux (n : ℕ) : ∀ x y z : ℤ, z.natAbs = n → x ^ 2 + y ^ 2 = 3 * z ^ 2 → z = 0 := by
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    intro x y z hn h
    by_contra hz
    have key : ∀ a b : ZMod 3, a ^ 2 + b ^ 2 = 0 → a = 0 ∧ b = 0 := by decide
    have h' : (x : ZMod 3) ^ 2 + (y : ZMod 3) ^ 2 = 0 := by
      have h1 := congrArg (Int.cast : ℤ → ZMod 3) h
      push_cast at h1
      rw [h1, show (3 : ZMod 3) = 0 from by decide, zero_mul]
    obtain ⟨hx, hy⟩ := key _ _ h'
    obtain ⟨a, rfl⟩ := (ZMod.intCast_zmod_eq_zero_iff_dvd x 3).1 hx
    obtain ⟨b, rfl⟩ := (ZMod.intCast_zmod_eq_zero_iff_dvd y 3).1 hy
    push_cast at h
    have h4 : z ^ 2 = 3 * (a ^ 2 + b ^ 2) := by linarith
    obtain ⟨c, rfl⟩ := Int.prime_three.dvd_of_dvd_pow ⟨_, h4⟩
    have h6 : a ^ 2 + b ^ 2 = 3 * c ^ 2 := by linarith
    have hc : c ≠ 0 := by rintro rfl; exact hz (by norm_num)
    have hlt : c.natAbs < n := by
      have := Int.natAbs_pos.2 hc
      rw [Int.natAbs_mul] at hn
      norm_num at hn
      omega
    exact hc (ih _ hlt a b c rfl h6)

theorem no_zero (x y z : ℤ) (h : x ^ 2 + y ^ 2 = 3 * z ^ 2) : x = 0 ∧ y = 0 ∧ z = 0 := by
  obtain rfl := no_zero_aux _ x y z rfl h
  refine ⟨?_, ?_, rfl⟩ <;> nlinarith [sq_nonneg x, sq_nonneg y]
```
Có thể nhân một nghiệm hữu tỉ với một mẫu số chung. Ta được một nghiệm nguyên, và nó chỉ bằng $0$ nếu nghiệm ban đầu bằng $0$.
:::

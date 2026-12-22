---
title: "Lời giải"
source: content/A7-commutative-algebra/13-groebner-bases/solutions.md
source_hash: "7f638779"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:grob-opening
1. Ta có $(x + 1)(y^2 - 1) = xy^2 + y^2 - x - 1$ và $x(xy - 1) = x^2y - x$. Tổng của hai đa thức này và $2x + 1$ là $x^2y + xy^2 + y^2$.
2. Trừ đi $xy(x - y)$, còn lại $2xy^2 + y^2$. Trừ đi $2y^2(x - y)$, còn lại $2y^3 + y^2$. Trừ đi $2y(y^2 - 1)$ rồi $1 \cdot (y^2 - 1)$, còn lại $2y + 1$.
3. Không. Cả hai phần tử sinh bằng $0$ tại $(1, 1)$, nên mọi phần tử của iđêan bằng $0$ tại đó, nhưng $2x + 1$ bằng $3$.
:::

::: answer chk:grob-orders
1. Lex: $x^3, xyz, xz^2, y^4, y^2z$. Grlex: $y^4, x^3, xyz, xz^2, y^2z$. Grevlex: $y^4, x^3, xyz, y^2z, xz^2$.
2. Lex: $7x^3$. Grlex: $3x^2z^2$. Grevlex: $-5xy^3$.
3. Tính chất 2 không đúng, vì $1$ là đơn thức lớn nhất. Tính chất 1 đúng. Thứ tự này không phải là một thứ tự tốt, vì $1 > x > x^2 > \cdots$.
:::

::: answer chk:grob-division
1. Kết quả giống như trong @eq:grob-division-run. Hạng tử $x^3$ không chia hết cho $xy$, nên bước đầu dùng $x^2 - y$. Bước tiếp theo dùng $xy - 1$ với nhân tử $3$, còn $y$ và $3$ được chuyển sang phần dư.
2. Với $x - y$ đứng trước: $x^2 \to xy \to y^2$, nên phần dư là $y^2$. Với $x - z$ đứng trước: $x^2 \to xz \to z^2$, nên phần dư là $z^2$.
3. Với $s = 0$, không có đa thức chia nào, và $r = f$. Nếu $f_i$ là một hằng số khác không, thì $\mathrm{LM}(f_i) = 1$ chia hết mọi đơn thức, nên $r = 0$.
:::

::: answer chk:grob-bases
1. Không. Iđêan chứa $(x - z) - (x - y) = y - z$, và đơn thức cao nhất $y$ của nó không phải là bội của $x$.
2. Có. Nó là một tập hữu hạn các phần tử khác không của $I$. Các đơn thức cao nhất của nó nằm trong $\operatorname{in}(I)$, và riêng các đơn thức cao nhất của $G$ đã đủ sinh ra iđêan này.
3. Có. Phép chia biến $x^3y^2$ thành $y^4$ rồi thành $y^2$. Vậy phần dư của $x^3y^2 - y^2$ là $0$.
:::

::: answer chk:grob-buchberger
1. Ta có $L = x^2y^2$, và $S(f, g) = \frac{y}{2} f - \frac{x}{3} g = -\frac{x}{3} - \frac{yz}{2}$.
2. Với $(2, 4)$: $S = z(x^3 - z) - x^2(xz - y^2) = x^2y^2 - z^2$. Trừ đi $y^2(x^2 - y)$ để được $y^3 - z^2$, và không đơn thức cao nhất nào của $g_1, \dots, g_4$ chia hết $y^3$ hay $z^2$. Với $(3, 4)$: $S = z(xy - z) - y(xz - y^2) = y^3 - z^2 = g_5$, nên phần dư là $0$.
3. Ta có $S = (x + 2y) - (x + y) = y$, và cơ sở rút gọn là $\{x, y\}$. Với các đa thức bậc $1$, một S-đa thức với $\mathrm{LM}(f) = \mathrm{LM}(g)$ là một phép biến đổi hàng, và cơ sở rút gọn là dạng bậc thang rút gọn theo hàng.
:::

::: answer chk:grob-elimination
1. Cơ sở rút gọn theo lex là $\{x - y, y^2 - 1\}$, như @sec:grob-opening gợi ý và @exr:grob-reduced-example chứng minh. Vậy $I_1 = (y^2 - 1)$. Các không điểm là $(1, 1)$ và $(-1, -1)$, hai điểm này trùng nhau trong đặc số $2$.
2. Bằng tay, $t = x - 1$ và $y = (x - 1)^2$. Theo lex với $t > x > y$, cơ sở rút gọn của $(x - t - 1, y - t^2)$ là $\{t - x + 1,\ x^2 - 2x - y + 1\}$. Vậy iđêan khử sinh bởi $x^2 - 2x - y + 1$.
3. Tập $\{x^2 - y\}$ là một cơ sở Gröbner theo lex, nên $I_1 = (0)$ và tập không điểm của nó là cả trục. Hình chiếu gồm các $y \ge 0$, vì $y = x^2$.
:::

::: answer chk:grob-hilbert
1. Các đơn thức chuẩn là $1$ và $y$, nên số chiều là $2$.
2. Ta có $\operatorname{in}((f)) = (m)$ với $m = \mathrm{LM}(f)$ có bậc $e$. Ở bậc $d$ có $d + 1$ đơn thức, và $d - e + 1$ đơn thức trong số đó là bội của $m$ nếu $d \ge e$. Vậy $H_{P/(f)}(d) = d + 1$ với $d < e$, và $H_{P/(f)}(d) = e$ với $d \ge e$.
3. Ta có $S(f, g) = w(xz - y^2) - z(xw - yz) = yz^2 - y^2w = -y(yw - z^2)$. Theo lex, $y^2w > yz^2$. Vậy đây là một biểu diễn chuẩn theo $f$, $g$ và $yw - z^2$.
:::

::: answer chk:grob-decide
1. Có. Cơ sở rút gọn của $(x^2, y^3, 1 - t(x + y))$ trong $k[t, x, y]$ là $\{1\}$. Bằng tay, mọi hạng tử $x^iy^{4 - i}$ của $(x + y)^4$ có $i \ge 2$ hoặc $4 - i \ge 3$, nên $(x + y)^4 \in (x^2, y^3)$.
2. Không có không điểm chung nào trong $\mathbb{R}^2$, vì $x^2 + 1 > 0$. Nhưng cơ sở không phải là $\{1\}$, vì có các không điểm chung trong $\mathbb{C}^2$, đó là $x = \pm i$, $y = \pm 1$. Cơ sở rút gọn theo lex là $\{x^2 + 1, y^2 - 1\}$.
3. Cho $U = (tx, (1 - t)y)$. S-đa thức của $tx$ và $ty - y$ là $y \cdot tx - x(ty - y) = xy$. Cơ sở rút gọn theo lex với $t > x > y$ là $\{tx, ty - y, xy\}$, nên $(x) \cap (y) = (xy)$.
:::

## Bài tập

::: solution exr:grob-order-quadrics
Lex và grlex: $x^2, xy, xz, y^2, yz, z^2$. Các bậc bằng nhau, nên grlex dùng lex, và hai danh sách trùng nhau. Grevlex: $x^2, xy, y^2, xz, yz, z^2$. Ở đây lũy thừa của $z$ được so sánh trước, và lũy thừa nhỏ hơn thắng. Vậy $xz$ và $y^2$ đổi chỗ.
:::

::: solution exr:grob-two-remainders
Với $xy - 1$ đứng trước, đa thức còn lại đi qua
$$ x^2y + xy^2 + y^2 \ \to\ xy^2 + y^2 + x \ \to\ y^2 + x + y \ \to\ x + y + 1 . $$
Các bội là $x(xy - 1)$, $y(xy - 1)$ và $y^2 - 1$, sau đó không chia được gì nữa. Với $y^2 - 1$ đứng trước, $x^2y$ vẫn chỉ là bội của $xy$, và
$$ x^2y + xy^2 + y^2 \ \to\ xy^2 + y^2 + x \ \to\ y^2 + 2x \ \to\ 2x + 1 , $$
với các bội $x(xy - 1)$, $x(y^2 - 1)$ và $y^2 - 1$.

Với $x^2y^2$ và $xy - 1$ đứng trước, ta được $x^2y^2 \to xy \to 1$. Với $y^2 - 1$ đứng trước, ta được $x^2y^2 \to x^2$, và $x^2$ là phần dư. Cả hai phần dư sai khác $x^2y^2$ một phần tử của iđêan. Vậy $x^2 - 1 \in (xy - 1, y^2 - 1)$.
:::

::: solution exr:grob-leading
Theo lex và theo grlex với $x > y > z$, các hạng tử cao nhất là $-x^2$ và $-x^3$, và chúng sinh ra $(x^2)$. Chúng không sinh ra $\operatorname{in}(I)$. Thật vậy, $x(y - x^2) - (z - x^3) = xy - z$ nằm trong $I$, và theo cả hai thứ tự, đơn thức cao nhất của nó là $xy$, không nằm trong $(x^2)$.

Theo lex với $z > y > x$, các hạng tử cao nhất là $y$ và $z$, và chúng sinh ra $\operatorname{in}(I)$. Nếu không, một $f \in I$ khác không nào đó sẽ có đơn thức cao nhất không có $y$ và $z$. Đơn thức này là một lũy thừa của $x$, nên mọi đơn thức nhỏ hơn đều là lũy thừa của $x$ và $f \in k[x]$. Thế $y = x^2$ và $z = x^3$. Mọi phần tử của $I$ trở thành $0$, nhưng $f$ không thay đổi. Vậy $f = 0$, mâu thuẫn.
:::

::: solution exr:grob-well-ordered
1. Nếu $1 > m$ với một đơn thức $m$, thì nhân với $m^i$ ta được $m^i > m^{i + 1}$ với mọi $i \ge 0$. Vậy $1 > m > m^2 > \cdots$, và tập các lũy thừa của $m$ không có phần tử nhỏ nhất. Điều này chứng minh một chiều. Chiều kia là @prop:grob-well-ordered. Sau đây là một chứng minh thứ hai. Giả sử $m_1 > m_2 > \cdots$ là một dãy vô hạn. Các iđêan $(m_1, \dots, m_i)$ tạo thành một dây chuyền tăng, nên với một $i$ nào đó, đơn thức $m_{i + 1}$ nằm trong $(m_1, \dots, m_i)$. Vậy nó là bội của một $m_j$ nào đó với $j \le i$, và $m_{i + 1} \ge m_j$, mâu thuẫn. Một tập khác rỗng không có phần tử nhỏ nhất sẽ chứa một dãy như vậy.
2. Nếu $a + b\sqrt{2} = c + d\sqrt{2}$, thì $(b - d)\sqrt{2}$ là một số nguyên, nên $b = d$ và $a = c$. Vậy thứ tự này là toàn phần, vì thứ tự của các số thực là toàn phần. Phép nhân với $x^uy^v$ cộng $u + v\sqrt{2}$ vào cả hai số, và điều đó cho tính chất 1. Tính chất 2 đúng vì $a + b\sqrt{2} \ge 0$. Vì $1 < \sqrt{2} < 2$, ta có $x < y < x^2$.
:::

::: solution exr:grob-unique-remainder
1. Với $f \in P$ có phần dư $r$, ta có $f = (f - r) + r \in I + W$. Một phần tử của $I \cap W$ bằng $0$, theo phần 1 của @prop:grob-macaulay. Vậy $P = I \oplus W$, phần dư là thành phần trong $W$, và một phép chiếu là tuyến tính. Cho $r$ và $r'$ là các phần dư của $f$ và $g$. Khi đó $fg - rr' = f(g - r') + r'(f - r)$ nằm trong $I$. Theo @cor:grob-membership, $fg$ và $rr'$ có cùng phần dư.
2. Cho $f \in I$ khác không. Nếu không $\mathrm{LM}(g)$ nào với $g \in G$ chia hết $\mathrm{LM}(f)$, thì bước đầu của phép chia chuyển $\mathrm{LT}(f)$ sang phần dư, với mọi thứ tự của $G$. Mọi hạng tử sau đó đều nhỏ hơn, nên nó ở lại đó, và phần dư khác $0$. Điều này mâu thuẫn với giả thiết. Vậy $\mathrm{LM}(f)$ là bội của một $\mathrm{LM}(g)$ nào đó, và các đơn thức cao nhất của $G$ sinh ra $\operatorname{in}(I)$.
:::

::: solution exr:grob-s-pair
Bội chung nhỏ nhất là $xy^2$, và $S = y(xy - 1) - x(y^2 - 1) = x - y$. Cả $x$ lẫn $y$ đều không chia hết cho $xy$ hay $y^2$, nên phần dư là $x - y \ne 0$. Theo @thm:grob-criterion, tập này không phải là một cơ sở Gröbner. Nhìn trực tiếp, $x - y$ nằm trong iđêan, và đơn thức cao nhất $x$ của nó không nằm trong $(xy, y^2)$.

Với $xy - a$ và $y^2 - b$, ta được $S = -ay + bx$, là phần dư của chính nó. Nó bằng $0$ đúng khi $a = b = 0$. Vậy chỉ $\{xy, y^2\}$ là một cơ sở Gröbner.
:::

::: solution exr:grob-reduced-example
Theo bài tập trước, $x - y \in I$. Ngoài ra $xy - 1 = y(x - y) + (y^2 - 1)$, nên $I = (x - y, y^2 - 1)$. S-đa thức của hai phần tử này là
$$ y^2(x - y) - x(y^2 - 1) = x - y^3 = (x - y) - y(y^2 - 1) , $$
một biểu diễn chuẩn, vì $x > y^3$ theo lex. Vậy chúng tạo thành một cơ sở Gröbner. Cả hai hệ số cao nhất bằng $1$. Không hạng tử nào của $x - y$ là bội của $y^2$, và không hạng tử nào của $y^2 - 1$ là bội của $x$. Vậy cơ sở này rút gọn.

Các đơn thức chuẩn là $1$ và $y$, nên số chiều là $2$. Thay $x$ bằng $y$ và $y^2$ bằng $1$. Khi đó $x^2y + xy^2 + y^2 \to 2y^3 + y^2 \to 2y + 1$, và $x + y + 1$ cùng $2x + 1$ cũng cho $2y + 1$. Hai phần dư ở phần mở đầu khác nhau, nhưng modulo $I$ chúng là cùng một phần tử.
:::

::: solution exr:grob-node
Với hệ số cao nhất $1$, các phần tử sinh là $g_1 = t^2 - x - 1$ và $t^3 - t - y$. Trừ $t g_1$ khỏi phần tử thứ hai để được $tx - y$, vì $t^3 - t - y - t^3 + tx + t = tx - y$. Vậy $I = (g_1, g_2)$ với $g_2 = tx - y$. Khi đó
$$ S(g_1, g_2) = x(t^2 - x - 1) - t(tx - y) = ty - x^2 - x , $$
là một phần tử mới; gọi nó là $g_3$. Tiếp theo
$$ S(g_2, g_3) = y(tx - y) - x(ty - x^2 - x) = x^3 + x^2 - y^2 , $$
là một phần tử mới; gọi nó là $g_4$. Các cặp khác có biểu diễn chuẩn:

- $S(g_1, g_3) = y g_1 - t g_3 = tx^2 + tx - xy - y = (x + 1) g_2$;
- $S(g_1, g_4) = x^3 g_1 - t^2 g_4 = (y^2 - x^2) g_1 - (x + 1) g_4$, với đơn thức cao nhất $t^2x^2$;
- $S(g_2, g_4) = x^2 g_2 - t g_4 = -tx^2 + ty^2 - x^2y = -x g_2 + y g_3$;
- $S(g_3, g_4) = x^3 g_3 - ty g_4 = (y^2 - x^2) g_3 - (x^2 + x) g_4$.

Vậy cơ sở rút gọn là $\{t^2 - x - 1,\ tx - y,\ ty - x^2 - x,\ x^3 + x^2 - y^2\}$. Theo @thm:grob-elimination, $I \cap k[x, y] = (x^3 + x^2 - y^2)$. Điểm nút là $(0, 0)$, tại đó $t^2 = 1$ và $t^3 = t$. Vậy $t = 1$ và $t = -1$ cho điểm này, và chúng khác nhau nếu $2 \ne 0$.
:::

::: solution exr:grob-quotient
Vì $P$ là một miền nguyên, $g \in (f)$ xác định $g/f \in P$. Nếu $h \in (I : f)$, thì $hf \in I \cap (f)$ và $h = (hf)/f$. Ngược lại, nếu $g \in I \cap (f)$, thì $(g/f) f = g \in I$, nên $g/f \in (I : f)$. Nếu $g = \sum_i a_i h_i$, thì $g/f = \sum_i a_i (h_i/f)$, và điều đó chứng minh phát biểu về các phần tử sinh.

Với $I = (x^2, xy)$, ta có $I \subseteq (x)$, nên $I \cap (x) = I$, và $(I : x) = (x, y)$. Một đơn thức nằm trong $I \cap (y)$ đúng khi nó là bội của $y$ và là bội của $x^2$ hoặc $xy$, tức là bội của $xy$. Vậy $I \cap (y) = (xy)$ và $(I : y) = (x)$.
:::

::: solution exr:grob-division
Cho $\Delta_i$ là tập các đơn thức mà $\mathrm{LM}(f_i)$ chia hết và không $\mathrm{LM}(f_j)$ nào với $j < i$ chia hết, và cho $\Delta_0$ là tập các đơn thức mà không $\mathrm{LM}(f_i)$ nào chia hết. Các tập $\Delta_0, \dots, \Delta_s$ rời nhau, và chúng chứa mọi đơn thức. Các điều kiện nói rằng các đơn thức của $r$ nằm trong $\Delta_0$, và $m\,\mathrm{LM}(f_i) \in \Delta_i$ với mỗi đơn thức $m$ của $q_i$.

*Sự tồn tại.* Thuật toán dùng $i$ đầu tiên mà $\mathrm{LM}(f_i)$ chia hết $\mathrm{LM}(p)$. Vậy $\mathrm{LM}(p) = \mathrm{LM}(t f_i) \in \Delta_i$ với mỗi hạng tử $t$ được đưa vào $q_i$.

*Tính duy nhất.* Các điều kiện đúng cho các hiệu và cho các bội với hằng số, vì chúng chỉ ràng buộc việc những đơn thức nào xuất hiện. Vậy chỉ cần chứng minh rằng $\sum_i q_i f_i + r = 0$ kéo theo $q_1 = \dots = q_s = r = 0$. Đơn thức cao nhất của một $q_i f_i$ khác không là $\mathrm{LM}(q_i)\,\mathrm{LM}(f_i) \in \Delta_i$, và đơn thức cao nhất của một $r$ khác không nằm trong $\Delta_0$. Vậy các đơn thức cao nhất này đôi một khác nhau. Nếu có số hạng khác $0$, thì đơn thức lớn nhất trong số này không thể triệt tiêu, mâu thuẫn.

*Tính tuyến tính.* Cho $f$ và $g$ có các thương $q_i, q_i'$ và các phần dư $r, r'$, và cho $a \in k$. Khi đó $q_i + a q_i'$ và $r + a r'$ thỏa mãn các điều kiện cho $f + ag$. Theo tính duy nhất, chúng là các thương và phần dư của đa thức này.
:::

::: solution exr:grob-criterion
1. Một biểu diễn chuẩn của $S(g_i, g_j)$ có mọi $\mathrm{LM}(a_l g_l) \le \mathrm{LM}(S(g_i, g_j)) < L_{ij}$. Nếu $S(g_i, g_j) = 0$, thì mọi $a_l$ bằng $0$. Vậy cặp này là tốt. Trong chứng minh (3) kéo theo (1) của @thm:grob-criterion, biểu diễn chuẩn được dùng một lần, cho chặn của $v_j a_{jl} g_l$. Ở đây $e$ là chỉ số cuối cùng trong $J$, và $v_j L_{je} = x^\delta$ theo phần 2 của @lem:grob-cancellation. Nếu cặp $(j, e)$ là tốt, thì $\mathrm{LM}(v_j a_{jl} g_l) < v_j L_{je} = x^\delta$. Đó là tất cả những gì chứng minh cần.
2. Vì $\mathrm{LM}(g_i)$ và $\mathrm{LM}(g_l)$ chia hết $L_{ij}$, nên $L_{il}$ cũng vậy, và tương tự $L_{lj}$ chia hết $L_{ij}$. Theo @eq:grob-s-polynomial, các hạng tử có $g_l$ triệt tiêu trong
$$ \frac{L_{ij}}{L_{il}}\, S(g_i, g_l) + \frac{L_{ij}}{L_{lj}}\, S(g_l, g_j) = S(g_i, g_j) . $$
Thay hai biểu thức của các cặp tốt vào. Khi đó mọi tích nhỏ hơn $(L_{ij}/L_{il}) L_{il} = L_{ij}$ hoặc $(L_{ij}/L_{lj}) L_{lj} = L_{ij}$. Vậy $(i, j)$ là tốt. Một cặp và cặp đảo của nó cùng tốt, vì $S(g_j, g_i) = -S(g_i, g_j)$.

Các đơn thức cao nhất là $x^2, x^3, xy, xz, y^3$. Kiểm tra năm cặp $(1, 2)$, $(1, 3)$, $(1, 4)$, $(3, 4)$ và $(3, 5)$. Các cặp khác suy ra được theo thứ tự sau. Vì $x^2$ chia hết $x^3y$ và $x^3z$, các cặp $(2, 3)$ và $(2, 4)$ suy ra từ $(1, 2)$ cùng với $(1, 3)$ và $(1, 4)$. Vì $xy$ chia hết $x^2y^3$ và $xy^3z$, cặp $(1, 5)$ suy ra từ $(1, 3)$ và $(3, 5)$, còn $(4, 5)$ suy ra từ $(3, 4)$ và $(3, 5)$. Vì $x^2$ chia hết $x^3y^3$, cặp $(2, 5)$ suy ra từ $(1, 2)$ và $(1, 5)$.

Trình tự này là quan trọng. Một cặp chỉ có thể được bỏ qua nhờ những cặp đã biết là tốt. Với $x,\ x - y,\ x - z$ theo lex, mỗi cặp sẽ suy ra được từ hai cặp còn lại. Nhưng $S(x, x - y) = y$ không chia hết cho $x$, nên tập này không phải là một cơ sở Gröbner.
:::

::: solution exr:grob-reduced
1. Việc bỏ $g$ không làm thay đổi iđêan sinh bởi các đơn thức cao nhất, nên ta vẫn có một cơ sở Gröbner. Cuối cùng, không đơn thức cao nhất nào chia hết một đơn thức cao nhất khác. Bây giờ cho $r$ là phần dư của $g$ khi chia cho các phần tử còn lại. Bước đầu tiên chuyển $\mathrm{LT}(g)$ sang phần dư, vì không đơn thức cao nhất nào khác chia hết nó. Vậy $\mathrm{LT}(r) = \mathrm{LT}(g)$. Ngoài ra $r \in I$, nên tập mới vẫn là một cơ sở Gröbner, với cùng các đơn thức cao nhất. Không hạng tử nào của $r$ chia hết cho đơn thức cao nhất của một phần tử khác. Điều này vẫn đúng trong các bước sau, vì các đơn thức cao nhất không thay đổi. Sau một vòng, và sau khi chia cho các hệ số cao nhất, cơ sở là rút gọn. Theo @thm:grob-reduced, nó là cơ sở rút gọn duy nhất.
2. Chúng bằng nhau. Trước hết, $xy - z = x(y - x^2) - (z - x^3)$ nằm trong iđêan thứ nhất, và $x^2 - y$ cũng vậy. Ngược lại, $x^3 - z = x(x^2 - y) + (xy - z)$ nằm trong iđêan thứ hai. Ta cũng có thể so sánh các cơ sở rút gọn, cả hai đều là @eq:grob-cubic-lex.
3. Cho $G$ là cơ sở Gröbner rút gọn của $I$. Nó sinh ra $IK$ trên $K[x_1, \dots, x_n]$. Các S-đa thức và các phép chia là cùng những tính toán trong $P$ và trong $K[x_1, \dots, x_n]$, nên mọi phần dư bằng $0$. Theo @thm:grob-criterion, $G$ là một cơ sở Gröbner của $IK$, và @def:grob-reduced không nhắc đến trường. Vậy nó là cơ sở rút gọn. Cho $f \in IK \cap P$. Phần dư của nó khi chia cho $G$ là $0$, và phép chia diễn ra trong $P$. Vậy $f \in I$. Bao hàm còn lại đúng vì $I \subseteq IK$.
:::

::: solution exr:grob-elimination
1. Nếu $\mathrm{LM}(g)$ chỉ chứa $x_{l + 1}, \dots, x_n$, thì mọi đơn thức nhỏ hơn cũng vậy, theo tính chất khử. Đây là chỗ duy nhất mà chứng minh của @thm:grob-elimination dùng lex. Phần còn lại đúng từng chữ một, với thứ tự đã cho thu hẹp trên các đơn thức theo $x_{l + 1}, \dots, x_n$.
2. Hai đơn thức khác nhau được so sánh muộn nhất là bởi grevlex, nên thứ tự này là toàn phần. Nó có tính bắc cầu, vì nó so sánh các cặp gồm một bậc và một đơn thức theo kiểu từ điển. Phép nhân với một đơn thức cộng cùng một số vào cả hai bậc và không làm đổi kết quả so sánh theo grevlex, và điều đó cho tính chất 1. Bậc theo $x_1, \dots, x_l$ ít nhất là $0$, và $1$ là nhỏ nhất theo grevlex, và điều đó cho tính chất 2. Một đơn thức chứa một trong các biến $x_1, \dots, x_l$ có bậc dương theo chúng. Vậy nó lớn hơn một đơn thức không chứa chúng.
3. Cho $h_1 = x^2 - y$, $h_2 = xy - z$ và $h_3 = y^2 - xz$. Theo phần 2 của @exr:grob-reduced, $I = (h_1, h_2)$. Theo grevlex, các đơn thức cao nhất là $x^2$, $xy$, $y^2$. Ta có
$$ \begin{gathered} S(h_1, h_2) = xz - y^2 = -h_3 , \qquad S(h_2, h_3) = x^2z - yz = z h_1 , \\ S(h_1, h_3) = x^3z - y^3 = xz h_1 - y h_3 . \end{gathered} $$
Vậy $h_3 \in I$, và cả ba đều là các biểu diễn chuẩn. Trong biểu diễn cuối cùng, các tích có các đơn thức cao nhất $x^3z$ và $y^3$, và $x^3z$ có bậc $4$. Cơ sở này rút gọn. Không phần tử nào của nó nằm trong $k[y, z]$. Nhưng $I_1 = (y^3 - z^2)$ khác $0$. Vậy @thm:grob-elimination không đúng với grevlex.
:::

::: solution exr:grob-finite
1. Theo @prop:grob-macaulay, số chiều của $P/I$ là số các đơn thức chuẩn. Đây cũng là số chiều của $P/\operatorname{in}(I)$. Theo A4, @prop:noeth-standard-basis, nó hữu hạn đúng khi với mỗi $i$, có một lũy thừa $x_i^N$ nằm trong $\operatorname{in}(I)$. Điều này có nghĩa là có một $\mathrm{LM}(g)$ với $g \in G$ chia hết $x_i^N$, nên $\mathrm{LM}(g)$ là một lũy thừa của $x_i$. Ngược lại, một lũy thừa của $x_i$ là đơn thức cao nhất thì nằm trong $\operatorname{in}(I)$.
2. Cho $a^{(1)}, \dots, a^{(m)} \in \overline{k}^n$ là các không điểm khác nhau của $I$. Với $i \ne j$, chọn một tọa độ $c$ với $a^{(i)}_c \ne a^{(j)}_c$, và cho $p_i$ là tích theo các $j \ne i$ của các nhân tử $(x_c - a^{(j)}_c)/(a^{(i)}_c - a^{(j)}_c)$. Khi đó $p_i(a^{(i)}) = 1$ và $p_i(a^{(j)}) = 0$ với $j \ne i$. Giả sử $\sum_i c_i p_i$ với $c_i \in \overline{k}$ nằm trong iđêan mà $I$ sinh ra trên $\overline{k}$. Giá trị tại $a^{(i)}$ bằng $0$, nên $c_i = 0$. Vậy các lớp của các $p_i$ độc lập, và $m$ không vượt quá số chiều của vành thương trên $\overline{k}$. Theo phần 3 của @exr:grob-reduced, cơ sở Gröbner rút gọn không thay đổi, nên số chiều này là $\dim_k P/I$.
3. Nếu $x = 0$, thì $y^2 = x^3 = 0$, và ta được $(0, 0)$. Nếu $x \ne 0$, thì $xy^2 = x$ cho $y^2 = 1$, và khi đó $x^3 = 1$. Vì $6 \ne 0$, có ba $x$ như vậy và hai $y$ như vậy. Điều này cho thêm sáu không điểm, nên có $7 < 8$ không điểm. Vậy chặn ở phần 2 không nhất thiết đạt được. Iđêan $(x_1^2)$ với $n = 1$ cũng cho thấy điều này, với một không điểm và số chiều $2$.
:::

::: solution exr:grob-buchberger-thesis
Một hướng dẫn. Mục 5 nghiên cứu các bội chung nhỏ nhất, và Mục 6 đưa ra thuật toán đã đơn giản hóa.

1. Chia $f$ và $g$ cho các hệ số cao nhất của chúng, sao cho $f = u - f'$ và $g = v - g'$ với $u = \mathrm{LM}(f)$ và $v = \mathrm{LM}(g)$. Không biến nào xuất hiện trong cả $u$ lẫn $v$, nên $L = uv$, và
$$ S(f, g) = vf - ug = (g + g')f - (f + f')g = g' f - f' g . $$
Nếu $f' = 0$ hoặc $g' = 0$, thì còn lại không quá một tích, và biểu diễn này là chuẩn. Nếu không, các đơn thức cao nhất là $\mathrm{LM}(g')u$ và $\mathrm{LM}(f')v$. Nếu chúng bằng nhau, $u$ sẽ chia hết $\mathrm{LM}(f')v$, và do đó chia hết $\mathrm{LM}(f')$, vì $u$ và $v$ không có biến chung. Nhưng $\mathrm{LM}(f') < u$. Vậy chúng khác nhau, đơn thức lớn hơn là $\mathrm{LM}(S(f, g))$, và biểu diễn này là chuẩn.
2. Cho $g_1 = x^2 + x - 2y$, $g_2 = xz - z$ và $g_3 = z^2 + y - 2z$. Một mũi tên có nghĩa là phép chia cho các phần tử đã tìm được cho đến lúc đó. Ba cặp cho các phần tử mới:
$$ S(g_1, g_2) = 2xz - 2yz \to -2(yz - z) , \qquad g_4 = yz - z , $$
$$ S(g_2, g_3) = -xy + 2xz - z^2 \to -(xy - y) , \qquad g_5 = xy - y , $$
$$ S(g_3, g_4) = y^2 - 2yz + z^2 \to y^2 - y , \qquad g_6 = y^2 - y . $$
Ở đây một phần dư được thêm vào danh sách sau khi chia cho hệ số cao nhất của nó. Các đơn thức cao nhất là $x^2, xz, z^2, yz, xy, y^2$. Quy tắc bỏ qua sáu cặp $(1, 3)$, $(1, 4)$, $(1, 6)$, $(2, 6)$, $(3, 5)$ và $(3, 6)$, mà ở đó các đơn thức cao nhất không có biến chung. Sáu cặp còn lại cho $0$:
$$ S(g_1, g_5) = 2xy - 2y^2 \to 2y - 2y = 0 , \qquad S(g_2, g_4) = xz - yz \to z - z = 0 , $$
$$ S(g_4, g_5) = -xz + yz \to -z + z = 0 , \qquad S(g_5, g_6) = xy - y^2 \to y - y = 0 , $$
$$ S(g_2, g_5) = -yz + yz = 0 , \qquad S(g_4, g_6) = -yz + yz = 0 . $$
Như vậy đã đủ cả mười lăm cặp. Không hạng tử nào của bất kỳ $g_i$ nào chia hết cho đơn thức cao nhất của một đa thức khác, nên sáu đa thức này tạo thành cơ sở rút gọn. Các đơn thức chuẩn $1, x, y, z$ cho một cơ sở của $\mathbb{Q}[x, y, z]/I$. Đây là cơ sở mà luận án tìm ra.
:::

::: solution exr:grob-mayr-meyer
1. *Lex.* Thay $x_{n - 1}$ bằng $x_n^d$ trong phần tử sinh đứng trước nó, và cứ tiếp tục như vậy. Điều này cho $x_i - x_n^{d^{n - i}} \in I$ với $1 \le i < n$, và các đa thức này sinh ra $I$. Các đơn thức cao nhất $x_1, \dots, x_{n - 1}$ của chúng đôi một không có biến chung. Theo phần 1 của @exr:grob-buchberger-thesis, chúng tạo thành một cơ sở Gröbner, và cơ sở này rút gọn. Bậc lớn nhất là $d^{n - 1}$. *Grevlex.* Vì $d \ge 2$, các đơn thức cao nhất của các phần tử sinh đã cho là $x_2^d, \dots, x_n^d$. Chúng lại đôi một không có biến chung. Vậy $\{x_{i + 1}^d - x_i : 1 \le i < n\}$ là cơ sở rút gọn, có bậc $d$.
2. Một hướng dẫn. Theo [@swanson2003], số biến của các iđêan Mayr-Meyer tăng tuyến tính theo $n$, và bậc của các phần tử sinh tăng tuyến tính theo $d$. Một phần tử nào đó của iđêan cần các hệ số có bậc là hàm mũ kép theo $n$. Chặn của Hermann là hàm mũ kép theo số biến, nên hai chặn có cùng một dạng. Trong phần 1, mỗi biến mới nhân bậc với $d$. Hãy tìm xem một tầng các phần tử sinh của họ được xây dựng trên tầng trước đó như thế nào.
:::

::: solution exr:grob-compute
Các hàm `Buchberger` và `Reduced` của @alg:grob-buchberger cho $x^2 - y$, $xy - z$, $xz - y^2$, $y^3 - z^2$ với $x > y > z$. Với $z > y > x$, chúng cho $z - x^3$ và $y - x^2$, chính là các phần tử sinh. Các đơn thức cao nhất $z$ và $y$ của chúng không có biến chung, nên S-đa thức duy nhất có phần dư $0$. Thứ tự $z > y > x$ giải ra $z$ và $y$ theo tham số $x$. Thứ tự $x > y > z$ hỏi về các hệ thức không có $x$, và chúng không hiện ra trong các phần tử sinh. Các bài kiểm thử trong `examples/A7/groebner` chứa cả hai lần chạy.
:::

::: solution exr:grob-lean
Định lý trong thư viện đòi hỏi các hệ số cao nhất khả nghịch, điều này đúng trong một trường. Nó cho các thương dưới dạng một hàm có giá hữu hạn, và `Finsupp.linearCombination` là tổng của các tích.

```lean
import Mathlib

open scoped MonomialOrder

example (F σ : Type*) [Field F] (m : MonomialOrder σ) (s : ℕ)
    (b : Fin s → MvPolynomial σ F) (hb : ∀ i, b i ≠ 0) (f : MvPolynomial σ F) :
    ∃ (q : Fin s → MvPolynomial σ F) (r : MvPolynomial σ F),
      f = ∑ i, q i * b i + r ∧
      (∀ i, m.degree (b i * q i) ≼[m] m.degree f) ∧
      ∀ c ∈ r.support, ∀ i, ¬ m.degree (b i) ≤ c := by
  have hu : ∀ i, IsUnit (m.leadingCoeff (b i)) := fun i =>
    (m.leadingCoeff_ne_zero_iff.mpr (hb i)).isUnit
  obtain ⟨q, r, hf, hq, hr⟩ := m.div hu f
  refine ⟨q, r, ?_, hq, hr⟩
  rw [hf, Finsupp.linearCombination_apply, Finsupp.sum_fintype _ _ (by simp)]
  simp [smul_eq_mul]
```
:::

---
title: "Lời giải"
source: content/D3-graph-theory/11-strongly-regular/solutions.md
source_hash: "ccee88a5"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:srg-definition
1. Có. $K_{3,3}$ là 3-chính quy, hai đỉnh kề nhau nằm ở hai phía khác nhau và không có đỉnh kề chung nào, và hai đỉnh không kề nhau nằm cùng một phía và có chung cả 3 đỉnh của phía kia. Các tham số là $(6, 3, 0, 3)$.
2. @prop:srg-complement cho $(5, 2, 0, 1)$. Phần bù là ngôi sao năm cánh $x \sim x \pm 2$, lại là một chu trình độ dài 5.
3. $4 \cdot 2 = (n - 5) \cdot 2$, nên $n = 9$. Đồ thị quân xe của bàn cờ $3 \times 3$ có các tham số này.
:::

::: answer chk:srg-eigenvalues
1. @eq:srg-quadratic là $x^2 - 4 = 0$, nên $r = 2$ và $s = -2$, với $\sqrt\Delta = 4$. Khi đó $f = \frac12(15 - 12/4) = 6$ và $g = 9$. Phổ là $6^1\, 2^6\, (-2)^9$.
2. Hai đỉnh không kề nhau của $C_5$ có một đỉnh kề chung, nên phần tử của $A^2$ bằng 1. Ở vế phải phần tử đó là $k \cdot 0 + a \cdot 0 + c \cdot 1 = 1$.
3. $\operatorname{tr} A^2 = 3^2 + 5 \cdot 1^2 + 4 \cdot (-2)^2 = 30$. Theo @eq:gmx-traces đây là $2m$, và đồ thị Petersen có 15 cạnh.
:::

::: answer chk:srg-integrality
1. $10 \cdot 5 = 10 \cdot 5$. Ở đây $2k + (n - 1)(a - c) = 20 - 20 = 0$, nên $f = g$, và bộ này là bộ tham số hội nghị với $c = 5$.
2. $4 \cdot 2 = 8$, nhưng $(15 - 5) \cdot 1 = 10$. Bộ này không qua được bước 2, hệ thức.
:::

::: answer chk:srg-paley
1. Các số chính phương modulo 17 là $1, 2, 4, 8, 9, 13, 15, 16$. $P(17)$ có các tham số $(17, 8, 3, 4)$.
2. Các số chính phương modulo 13 là $1, 3, 4, 9, 10, 12$, nên $t = 2$ là số không chính phương. Cạnh $\{0, 1\}$ đi tới $\{0, 2\}$, và $2 - 0 = 2$ không phải là số chính phương, nên $\{0, 2\}$ không phải là cạnh.
3. $m = 6! = 720 \equiv 5 \pmod{13}$, và $5^2 = 25 \equiv -1$.
:::

::: answer chk:srg-moore
1. $n = 57^2 + 1 = 3250$. Ở đây $\Delta = 225$ và $d = 15$, nên $f - g = (57^2 - 114)/15 = 209$ và $f + g = 3249$. Do đó $f = 1729$ và $g = 1520$.
2. Với $k = 4$, $\Delta = 13$ không phải là số chính phương, và $k \ne 2$.
3. Đỉnh 0 của $P_0$ kề với đỉnh 0 của mỗi $Q_i$, và đỉnh 0 của $P_1$ kề với đỉnh $i$ của $Q_i$. Chúng không có đỉnh kề chung nào khác, nên đỉnh kề chung là đỉnh 0 của $Q_0$.
:::

::: answer chk:srg-friendship
1. Cho $w$ là tâm và cho các cánh là $w x_1 y_1$ và $w x_2 y_2$. Các cặp $\{x_1, y_1\}$ và $\{x_2, y_2\}$ có $w$. Bốn cặp $\{x_1, x_2\}$, $\{x_1, y_2\}$, $\{y_1, x_2\}$ và $\{y_1, y_2\}$ có $w$. Bốn cặp chứa $w$ có đỉnh thứ ba của cánh. Vậy là đủ 10 cặp.
2. Theo @thm:srg-friendship đồ thị là một cối xay gió với $2m + 1 = 9$ đỉnh, nên $m = 4$, và nó có $3m = 12$ cạnh.
3. $C_4$ là một chu trình độ dài 4, nên phần 1 của @prop:srg-friendship-regular không đúng. Hai đỉnh đối diện của nó có hai đỉnh kề chung, và hai đỉnh kề nhau của nó không có đỉnh kề chung nào.
:::

## Bài tập

::: solution exr:srg-check-parameters
$C_6$ không chính quy mạnh: hai đỉnh ở khoảng cách 2 có một đỉnh kề chung, và hai đỉnh đối diện không có đỉnh kề chung nào. $Q_3$ cũng không: hai đỉnh ở khoảng cách 2 có hai đỉnh kề chung, và hai đỉnh đối diện không có đỉnh kề chung nào. $K_{4,4}$ có các tham số $(8, 4, 0, 4)$. Đồ thị đường của $K_{3,3}$ là đồ thị quân xe của bàn cờ $3 \times 3$ (@exr:srg-rook-line-graph), với $(9, 4, 1, 2)$.
:::

::: solution exr:srg-degree-two
Một đồ thị 2-chính quy liên thông là một chu trình $C_n$. $C_3$ là đồ thị đầy đủ. $C_4$ có các tham số $(4, 2, 0, 2)$, và $C_5$ có $(5, 2, 0, 1)$. Với $n \ge 6$, hai đỉnh ở khoảng cách 2 có một đỉnh kề chung, và hai đỉnh ở khoảng cách 3 không có đỉnh kề chung nào. Vậy câu trả lời là $C_4$ và $C_5$.
:::

::: solution exr:srg-squares-29
Các số chính phương là $1, 4, 5, 6, 7, 9, 13, 16, 20, 22, 23, 24, 25, 28$. Theo @thm:srg-paley, $P(29)$ có các tham số $(29, 14, 6, 7)$. @eq:srg-quadratic là $x^2 + x - 7 = 0$, nên các trị riêng là $14$ một lần và $\frac12(-1 \pm \sqrt{29})$, mỗi trị riêng 14 lần. `Parameters(Paley(29))` trả về các tham số này.
:::

::: solution exr:srg-rook-line-graph
Cho các hàng là một phía của $K_{m,m}$ và các cột là phía kia. Ô $(i, j)$ đi tới cạnh từ hàng $i$ tới cột $j$. Hai ô nằm trên cùng một hàng hoặc cùng một cột đúng khi các cạnh của chúng có chung một đầu mút. Vậy ánh xạ này là một đẳng cấu tới đồ thị đường. Theo định nghĩa $T(m)$ là đồ thị đường của $K_m$.
:::

::: solution exr:srg-clebsch
1. Viết $u \oplus v$ cho từ có chữ số 1 tại các vị trí mà $u$ và $v$ khác nhau, và cho $S$ là tập năm từ có trọng số 1 hoặc 4. Khi đó $u \sim v$ đúng khi $u \oplus v \in S$. Một đỉnh kề chung của $u$ và $v$ là $u \oplus s = v \oplus s'$ với $s, s' \in S$, nên $s \oplus s' = u \oplus v$. Tổng của hai từ phân biệt của $S$ là 6 từ có trọng số 2, mỗi từ đến từ một cặp, và 4 từ có trọng số 3, mỗi từ đến từ một cặp. Không từ nào trong số đó nằm trong $S$, nên $a = 0$. Một cặp không kề nhau có $u \oplus v$ với trọng số 2 hoặc 3. Từ này đến từ một cặp $\{s, s'\}$, cho hai đỉnh kề chung $u \oplus s$ và $u \oplus s'$. Vậy $c = 2$, và đồ thị là 5-chính quy.
2. Các đỉnh kề của $0000$ là các từ của $S$, không có cạnh nào giữa chúng vì $a = 0$. 10 từ còn lại có trọng số 2 hoặc 3. Gọi từ có trọng số 2 với các chữ số 1 tại $i$ và $j$ là tập con $\{i, j\}$, và từ có trọng số 3 với chữ số 0 tại $l$ là $\{l, 5\}$. Hai từ có trọng số 2 kề nhau đúng khi chúng khác nhau ở mọi vị trí, tức là khi các tập con rời nhau. Một từ $\{i, j\}$ có trọng số 2 và một từ có trọng số 3 với chữ số 0 tại $l$ khác nhau ở một vị trí đúng khi $l \notin \{i, j\}$, tức là khi $\{i, j\}$ và $\{l, 5\}$ rời nhau. Hai từ có trọng số 3 khác nhau ở hai vị trí, và $\{l, 5\}$ và $\{l', 5\}$ giao nhau. Đây là đồ thị Petersen của @def:graph-petersen.
3. Một chương trình xác nhận cả hai điều này.
:::

::: solution exr:srg-families-spectra
1. Ở đây $a - c = m - 4$ và $k - c = 2m - 4$, và $x^2 - (m - 4)x - (2m - 4) = (x - (m - 2))(x + 2)$. Với $f + g = m^2 - 1$ và $2(m - 1) + f(m - 2) - 2g = 0$ ta được $fm = 2m(m - 1)$. Vậy $f = 2(m - 1)$ và $g = (m - 1)^2$.
2. Ở đây $a - c = m - 6$ và $k - c = 2m - 8$, và đa thức bậc hai là $(x - (m - 4))(x + 2)$. Với $f + g = (m - 2)(m + 1)/2$ và $2(m - 2) + f(m - 4) - 2g = 0$ ta được $f(m - 2) = (m - 2)(m - 1)$. Vậy $f = m - 1$ và $g = m(m - 3)/2$.
:::

::: solution exr:srg-disconnected
1. Nếu $c > 0$, hai đỉnh không kề nhau có một đỉnh kề chung, nên mọi khoảng cách nhiều nhất là 2. Vì $G$ không đầy đủ, đường kính bằng 2. Trường hợp $c = 0$ nằm ở phần 2.
2. Vì $G$ có cạnh, $k > 0$, và @eq:srg-relation cho $a = k - 1$. Cho $v$ là một đỉnh và $w$ là một đỉnh kề của nó. Khi đó $w$ có $v$ và $k - 1$ đỉnh kề khác trong $N(v)$, nên mọi đỉnh kề của nó nằm trong $\{v\} \cup N(v)$. Do đó $\{v\} \cup N(v)$ là một thành phần liên thông, và nó là một $K_{k + 1}$. Vì $G$ không đầy đủ, nó có ít nhất hai thành phần liên thông, nên nó không liên thông.
3. Phần bù là chính quy mạnh với $c' = n - 2k + a$, nên theo phần 1 nó liên thông khi và chỉ khi $n - 2k + a > 0$. Nếu $c = k$, thì @eq:srg-relation cho $k - a - 1 = n - k - 1$, nên $c' = 0$. Nếu $c' = 0$, thì theo phần 2 phần bù là hợp của các đồ thị đầy đủ, nên $G$ là một đồ thị đa phía đầy đủ với các phần có cùng cỡ. Hai đỉnh của cùng một phần có chung cả $k$ đỉnh kề, nên $c = k$.
:::

::: solution exr:srg-minus-one
Giả sử $x^2 \equiv -1$. Khi đó $x \not\equiv 0$, và định lý nhỏ Fermat cho $x^{p - 1} \equiv 1$. Nhưng $(p - 1)/2$ lẻ, nên $x^{p - 1} = (x^2)^{(p - 1)/2} \equiv (-1)^{(p - 1)/2} = -1$. Do đó $1 \equiv -1$, và $p$ chia hết 2, điều này sai.
:::

::: solution exr:srg-converse
Cho $k$, $\theta$ và $\eta$ là các trị riêng, và đặt $\nu = (k - \theta)(k - \eta)/n$. Phần thứ hai của @exr:gmx-three-eigenvalues cho $A^2 = (\theta + \eta)A - \theta\eta I + \nu J$. So sánh các phần tử. Hai đỉnh kề nhau có $\theta + \eta + \nu$ đỉnh kề chung, và hai đỉnh không kề nhau có $\nu$ đỉnh kề chung. Một đồ thị đầy đủ có hai trị riêng phân biệt, và một đồ thị không có cạnh có một trị riêng. Vậy $G$ là chính quy mạnh.
:::

::: solution exr:srg-paley-tournament
1. Theo @exr:srg-minus-one và @prop:srg-squares-mod-p, $-1$ là số không chính phương, và với $x \ne y$ có đúng một trong hai số $y - x$ và $x - y = -(y - x)$ là số chính phương. Vậy giữa hai đỉnh bất kỳ có đúng một cung. Bậc ra của $x$ là số các số chính phương khác 0, bằng $(p - 1)/2$.
2. Các phép tịnh tiến và các phép nhân với số chính phương giữ nguyên các cung. Chúng biến mọi cung $x \to y$ thành cung $0 \to 1$, nên số $\nu$ các đỉnh có cung đi tới từ cả hai đầu là như nhau với mọi cặp. Đếm các bộ ba $(\{x, y\}, z)$ có các cung $x \to z$ và $y \to z$. Mỗi $z$ có bậc vào $(p - 1)/2$, nên $p \binom{(p - 1)/2}{2} = \nu \binom p2$. Điều này cho $\nu = (p - 3)/4$.
:::

::: solution exr:srg-infinite-friendship
Ta chứng tỏ bằng quy nạp rằng hai đỉnh của $G_i$ có nhiều nhất một đỉnh kề chung trong $G_i$. Điều này đúng với $C_5$. Một đỉnh mới $z$ được thêm cho cặp $\{x, y\}$ chỉ là đỉnh kề chung của $x$ và $y$, vốn chưa có đỉnh kề chung nào. Một đỉnh $u$ của $G_i$ và $z$ có nhiều nhất một đỉnh kề chung, vì $u$ không kề với cả $x$ lẫn $y$. Hai đỉnh mới ứng với hai cặp khác nhau, nên chúng có chung nhiều nhất một đỉnh kề. Mọi cặp của $G_i$ có một đỉnh kề chung trong $G_{i + 1}$. Một cặp của $G$ nằm trong một $G_i$ nào đó, nên nó có đúng một đỉnh kề chung trong $G$. Đồ thị là vô hạn: năm cạnh của $C_5$ cho năm đỉnh mới, và hai đỉnh trong số đó có các cạnh rời nhau thì không có đỉnh kề chung nào, nên mỗi bước đều thêm đỉnh. Một cối xay gió không có chu trình độ dài 5, vì một chu trình qua tâm nằm trong một cánh. Vậy $G$ không phải là cối xay gió.
:::

::: solution exr:srg-hs-girth
Các phép thử trong `examples/D3/srg` dựng đồ thị và kiểm tra các tham số và chu vi vòng. Trị riêng nhỏ nhất là $-3$, nên cận tỉ số cho $\alpha \le 50 \cdot 3/(7 + 3) = 15$.
:::

::: solution exr:srg-hs-paper
Với đường kính 3 và chu vi vòng 7, $A$ thỏa một phương trình $F(A) = J$ với một đa thức $F$ bậc 3, giống như @eq:srg-matrix. Các trị riêng khác $k$ là nghiệm của một đa thức bậc ba, và các bội phải là số nguyên. Hoffman và Singleton chỉ ra rằng điều này không thỏa với mọi $k \ge 3$, nên $k = 2$ và đồ thị là $C_7$. Phương pháp này là phương pháp của @thm:srg-hoffman-singleton với thêm một trị riêng.
:::

::: solution exr:srg-bose-paper
Trong ký hiệu của các lược đồ kết hợp hai lớp, mà Bose dùng, các tham số là $(n, n_1, p^1_{11}, p^2_{11})$, chính là $(n, k, a, c)$ của ta. Hệ thức có dạng $n_1(n_1 - p^1_{11} - 1) = n_2 p^2_{11}$ với $n_2 = n - n_1 - 1$, giống như @eq:srg-relation. Một hình học bộ phận $(r, k, t)$ có các đường thẳng gồm $k$ điểm, $r$ đường thẳng qua mỗi điểm, và $t$ điểm trên mỗi đường thẳng thẳng hàng với một điểm cho trước nằm ngoài đường thẳng đó. Các điểm của nó, kề nhau khi chúng nằm trên một đường thẳng chung, tạo thành một đồ thị chính quy mạnh bậc $r(k - 1)$, với $a = (k - 2) + (r - 1)(t - 1)$ và $c = rt$.
:::

::: solution exr:srg-huneke-paper
1. Modulo $p$, $A^2 \equiv J$. Ngoài ra $J^2 = nJ$ và $n = k(k - 1) + 1 \equiv 1$, nên $J^j \equiv J$ với $j \ge 1$, và $AJ = kJ \equiv J$. Với $p = 2$, $A^2 \equiv J$ ngay lập tức. Với $p$ lẻ, $A^p = A(A^2)^{(p - 1)/2} \equiv AJ \equiv J$. Khi đó $\operatorname{tr} A^p \equiv \operatorname{tr} J = n \equiv 1$.
2. Theo @thm:walks, $\operatorname{tr} A^p$ là số hành trình đóng $v_0 v_1 \cdots v_{p - 1} v_0$. Xoay vòng điểm xuất phát cho $p$ hành trình. Nếu hai phép xoay vòng cho cùng một hành trình, thì vì $p$ là số nguyên tố, cả $p$ phép xoay vòng đều cho cùng một hành trình, và mọi $v_i$ đều bằng nhau. Không có khuyên, nên điều này sai. Các hành trình chia thành các lớp có cỡ $p$, và $\operatorname{tr} A^p \equiv 0$.
3. Phần 1 và phần 2 cho $0 \equiv 1 \pmod p$. Vậy không có số nguyên tố nào chia hết $k - 1$, và $k = 2$, trái với $k \ge 3$. Phần còn lại của chứng minh giống như trong @thm:srg-friendship.
:::

::: solution exr:srg-ers-paper
Một đường đi độ dài 2 từ $u$ tới $v$ đi qua một đỉnh kề chung. Hai đỉnh có hai đỉnh kề chung nằm trên một chu trình độ dài 4, và hai đỉnh đối diện của một chu trình độ dài 4 có hai đỉnh kề chung. Vậy hai điều kiện nói đúng rằng hai đỉnh bất kỳ có một đỉnh kề chung. Các tam giác có một đỉnh chung tạo thành một cối xay gió.
:::

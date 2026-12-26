---
title: Lời giải
source: content/D11-olympiad-combinatorics/08-colouring-tiling/solutions.md
source_hash: "b062d997"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:tile-chessboard
1. Ô $(0, 0)$ tối và ô $(0, 7)$ sáng, nên theo @thm:tile-gomory bảng thứ nhất lát được. Ô $(2, 6)$ tối, giống $(0, 0)$. Bảng thứ hai có 30 ô tối và 32 ô sáng, nên theo @prop:tile-balance nó không lát được.
2. Đường đi là $c_0 = (0, 0)$, $c_1 = (1, 0)$, và cứ thế đến $c_7 = (7, 0)$, rồi $c_8 = (7, 1)$ và $c_9 = (6, 1)$. Các ô bị bỏ là $c_{13} = (2, 1)$ và $c_{38} = (5, 5)$, nên $i = 13$ và $j = 38$. Hai mảnh của đường đi khép kín có $38 - 13 - 1 = 24$ và $64 - 24 - 2 = 38$ ô, cả hai đều chẵn.
3. Các màu xen kẽ dọc theo đường đi, nên hai ô cùng màu có $j - i$ chẵn. Khi đó các mảnh có $j - i - 1$ và $64 - (j - i) - 1$ ô, cả hai đều lẻ, và một đường đi có số ô lẻ không thể cắt thành các quân domino.
:::

::: answer chk:tile-more-colours
1. Bảng $6 \times 10$: không lát được bằng thanh 4 ô, vì 4 không chia hết 6 và cũng không chia hết 10, nhưng lát được bằng thanh 6 ô, vì 6 chia hết 6. Bảng $8 \times 9$: lát được bằng thanh 4 ô, vì 4 chia hết 8, nhưng không lát được bằng thanh 6 ô. Bảng $10 \times 15$: không lát được bằng loại nào.
2. Góc có các ô $(u, v)$ với $0 \le u \le 2$ và $0 \le v \le 1$. Màu $r - 1 = 1$ nằm trên $(1, 0)$ và $(0, 1)$, và màu $t = 3$ chỉ nằm trên $(2, 1)$.
3. Không. Theo @cor:tile-bricks, 8 sẽ phải chia hết 12 hoặc 15, nhưng nó không chia hết số nào.
:::

::: answer chk:tile-polyominoes
1. Thanh, hình vuông, chữ L và chữ S đều phủ 2 ô tối. Chữ T phủ 3 hoặc 1 ô tối, tùy vào vị trí của nó.
2. Ô bị bỏ $(3, 0)$ nằm ở phần tư dưới bên phải. Tromino ở tâm phủ các ô ở tâm của ba phần tư còn lại: $(1, 1)$, $(1, 2)$ và $(2, 2)$.
3. Bảng $4 \times 6$ có 24 ô, và 8 không chia hết 24, nên nó không thỏa điều kiện. Bảng $4 \times 8$ thỏa điều kiện và lát được: cắt nó thành hai bảng $4 \times 4$ và dùng @fig:tile-t-tetromino. Bảng $6 \times 8$ thỏa điều kiện, nhưng theo định lý của Walkup nó không lát được, vì 4 không chia hết 6.
:::

::: answer chk:tile-weights
1. Với $k = 4$ ta có $\omega = i$, và $i^6 = -1$. Trọng số là $(-1 - 1)^2 / (i - 1)^2 = 4 / (-2i) = 2i$, khác 0. Vậy bảng $6 \times 6$ không lát được bằng các thanh $1 \times 4$, như @fig:tile-strips đã cho thấy.
2. $G([0, 0.3]) = 0.3$ và $G([0, 0.8]) = 0.5 - 0.3 = 0.2$, nên $D = 0.3 \cdot 0.2 = 0.06$. Khoảng $[0.25, 1.25]$ có độ dài 1, nên $G = 0$, và $D = 0$.
3. Dời một hình chữ nhật không làm thay đổi độ dài các cạnh của nó. Mỗi mảnh lát vẫn có một cạnh có độ dài nguyên sau phép dời, và đoạn thứ hai của chứng minh cho $D = 0$ với nó.
:::

::: answer chk:tile-moves
1. Trong khối $4 \times 4$, tổng $x + y$ nhận các giá trị $0, 1, \dots, 6$ trên lần lượt $1, 2, 3, 4, 3, 2, 1$ ô. Vậy $a_0 = 1 + 4 + 1 = 6$, $a_1 = 2 + 3 = 5$ và $a_2 = 3 + 2 = 5$. Ở đây $a_0 - a_1$ lẻ và $a_1 - a_2$ chẵn. Vị trí cuối $1, 0, 0$ có cùng tính chẵn lẻ, nên cách tô màu không ngăn được việc còn một quân. Nó cho thấy quân cuối cùng đứng trên một ô màu 0, và $(3, 3)$ có màu này.
2. Bước nhảy từ $(0, 0)$ đến $(2, 0)$ loại $(1, 0)$ và để lại $(2, 0)$, $(0, 1)$ và $(1, 1)$. Bước nhảy từ $(0, 1)$ đến $(2, 1)$ loại $(1, 1)$ và để lại $(2, 0)$ và $(2, 1)$. Bước nhảy từ $(2, 1)$ đến $(2, -1)$ loại $(2, 0)$ và để lại một quân tại $(2, -1)$.
3. Quân mã trên một hàng ngoài vẫn đáp xuống một hàng trong. Nhưng có $2n$ ô ngoài và $3n$ ô trong, nên các ô theo sau các ô ngoài chỉ là $2n$ trong số $3n$ ô trong. Một số ô trong được theo sau bởi các ô trong, và các ô ngoài và ô trong không nhất thiết xen kẽ nhau.
:::

::: answer chk:tile-counting
1. $T(2, 7) = F_8 = 21$. Từ $T(3, 4) = 11$ và $T(3, 6) = 41$ ta được $T(3, 8) = 4 \cdot 41 - 11 = 153$.
2. Các ô trống là hàng 0 và hàng 2, và chúng không phải là láng giềng. Vậy mỗi ô chứa nửa trái của một quân domino ngang, và hồ sơ duy nhất còn lại là $\{0, 2\}$.
3. Với $m = n = 2$ có một thừa số, $4 \cos^2 \frac{\pi}{3} + 4 \cos^2 \frac{\pi}{3} = 1 + 1 = 2$. Quả thật bảng $2 \times 2$ có hai cách lát.
:::

## Bài tập

::: solution exr:tile-two-cells
(a) Có. Ô $(0, 0)$ tối và $(3, 4)$ sáng, vì $3 + 4$ lẻ, nên @thm:tile-gomory áp dụng được. (b) Không. Cả hai ô đều tối, vì $3 + 5$ chẵn, nên còn lại 30 ô tối và 32 ô sáng, và @prop:tile-balance ngăn cấm một cách lát. (c) Không. Bảng $7 \times 7$ có 25 ô tối và 24 ô sáng, và $(0, 1)$ sáng. Vậy còn lại 25 ô tối và 23 ô sáng.
:::

::: solution exr:tile-odd-tour
(a) Mỗi bước đi đến một ô láng giềng, và đổi màu. Một đường đi khép kín thăm mỗi ô trong $N$ ô một lần có $N$ bước, và sau $N$ lần đổi màu nó trở lại màu của điểm xuất phát. Vậy $N$ chẵn. (b) Một nước đi của quân mã thay đổi $x + y$ đi 1 hoặc 3, nên nó cũng đổi màu. Cùng lập luận cho thấy một hành trình khép kín có số ô chẵn, mà $5 \times 5 = 25$ lẻ.
:::

::: solution exr:tile-ten-by-ten
(a) Không, theo @thm:tile-bars, vì 4 không chia hết 10. (b) Không. Một cách lát sẽ có $100 / 4 = 25$ mảnh, một số lẻ, còn @prop:tile-t-tetromino cần một số chẵn. (c) Có. Cắt 10 hàng thành 5 dải gồm 2 hàng, và cắt mỗi dải thành 3 viên gạch gồm 2 hàng và 4 cột.
:::

::: solution exr:tile-five-tetrominoes
Bảng $4 \times 5$ có 10 ô tối và 10 ô sáng. Thanh, hình vuông, chữ L và chữ S đều phủ 2 ô tối, và chữ T phủ 3 hoặc 1. Vậy năm mảnh phủ $8 + 3 = 11$ hoặc $8 + 1 = 9$ ô tối, không bao giờ bằng 10.
:::

::: solution exr:tile-two-by-ten
Các giá trị là $1, 2, 3, 5, 8, 13, 21, 34, 55, 89$. Một cách lát không có quân domino dọc nào có hai quân domino ngang trong mỗi cặp cột $2j, 2j + 1$, và có đúng một cách lát như vậy. Một cách lát có đúng hai quân domino dọc có 8 cột còn lại chia thành 4 khối, mỗi khối gồm hai quân domino ngang. Nó là một dãy gồm 6 khối, trong đó hai khối là quân domino dọc, nên có $\binom{6}{2} = 15$ cách lát như vậy.
:::

::: solution exr:tile-tromino-four
Ô $(1, 2)$ nằm ở phần tư trên bên trái. Tromino ở tâm phủ các ô ở tâm của các phần tư còn lại: $(1, 1)$, $(2, 1)$ và $(2, 2)$. Khi đó mỗi phần tư bớt một ô là một tromino. Năm tromino là $\{(1, 1), (2, 1), (2, 2)\}$, $\{(0, 0), (1, 0), (0, 1)\}$, $\{(2, 0), (3, 0), (3, 1)\}$, $\{(3, 2), (2, 3), (3, 3)\}$ và $\{(0, 2), (0, 3), (1, 3)\}$.
:::

::: solution exr:tile-three-table
Với $n = 0, 1, \dots, 10$, các giá trị của $f(n)$ là $1, 0, 3, 0, 11, 0, 41, 0, 153, 0, 571$. Với $n = 1, \dots, 10$, các giá trị của $g(n)$ là $1, 0, 4, 0, 15, 0, 56, 0, 209, 0$. Bảng đầy đủ có $3n$ ô, là số lẻ khi $n$ lẻ, nên $f(n) = 0$. Bảng bớt một ô có $3n - 1$ ô, là số lẻ khi $n$ chẵn, nên $g(n) = 0$.
:::

::: solution exr:tile-five-by-five
Bảng có 13 ô tối và 12 ô sáng. Nếu ô bị bỏ sáng, thì còn lại 13 ô tối và 11 ô sáng, và không có cách lát nào.

Bây giờ giả sử ô bị bỏ tối. Đánh số các ô dọc theo đường đi là $c_0, c_1, \dots, c_{24}$: hàng 0 từ trái sang phải, hàng 1 từ phải sang trái, và cứ thế. Các ô liên tiếp là láng giềng, nên các màu xen kẽ dọc theo đường đi, và $c_0 = (0, 0)$ tối. Vậy các ô tối là các $c_i$ với $i$ chẵn. Bỏ $c_i$ với $i$ chẵn. Các ô $c_0, \dots, c_{i-1}$ tạo thành một đường đi gồm $i$ ô, và $c_{i+1}, \dots, c_{24}$ tạo thành một đường đi gồm $24 - i$ ô. Cả hai số đều chẵn, nên mỗi đường đi được cắt thành các quân domino dọc theo nó, mỗi lần hai ô liên tiếp.
:::

::: solution exr:tile-monomino-build
Cắt khối $5 \times 5$ bớt $(2, 2)$ thành bốn hình chữ nhật $2 \times 3$ ô, xoay quanh tâm: các ô với $x \le 2$, $y \le 1$; với $x \ge 3$, $y \le 2$; với $x \ge 2$, $y \ge 3$; và với $x \le 1$, $y \ge 2$. Bốn tập này rời nhau, và cùng nhau chứa toàn bộ 24 ô của khối trừ $(2, 2)$. Mỗi hình chữ nhật gồm hai thanh 3 ô. Các cột 5, 6, 7 tạo thành một bảng 3 cột và 8 hàng, gồm 8 thanh theo hàng. Các ô với $x \le 4$ và $y \ge 5$ tạo thành một bảng 5 cột và 3 hàng, gồm 5 thanh theo cột. Tổng cộng là $8 + 8 + 5 = 21$ thanh.

Các phép đối xứng của bảng qua các đường thẳng ở giữa biến $(2, 2)$ thành $(5, 2)$, $(2, 5)$ và $(5, 5)$, và biến một cách lát thành một cách lát. Vậy ba vị trí còn lại cũng được.
:::

::: solution exr:tile-replace
Gọi một ô là ô chẵn khi $x$ và $y$ đều chẵn. Một hình vuông $2 \times 2$ phủ các ô với $x \in \{a, a + 1\}$ và $y \in \{b, b + 1\}$, và đúng một trong số đó là ô chẵn. Một thanh $1 \times 4$ trên hàng $y$ không phủ ô chẵn nào khi $y$ lẻ và phủ hai ô chẵn khi $y$ chẵn; một thanh trên một cột cũng như vậy. Vậy nếu một cách lát sàn dùng $s$ hình vuông, thì số $N$ các ô chẵn của sàn bằng $s$ cộng một số chẵn, và $s \equiv N \pmod 2$. Điều này đúng với mọi cách lát sàn. Việc thay gạch làm $s$ thay đổi 1, nên cách lát mới sẽ cho $s \pm 1 \equiv N$, điều này sai.
:::

::: solution exr:tile-l-tetromino
Một cách lát có $mn / 4$ mảnh, nên 4 chia hết $mn$, và $m$ hoặc $n$ chẵn. Giả sử số cột $n$ chẵn; nếu không, dùng các hàng. Tô cột $x$ màu tối khi $x$ chẵn. Một tetromino chữ L có thanh nằm trên một cột phủ ba ô của một màu, và ô thứ tư của nó nằm ở cột tiếp theo, có màu kia. Một tetromino chữ L có thanh nằm trên một hàng phủ các cột $x$, $x + 1$, $x + 2$, nên phủ hai ô có màu của $x$ và một ô màu kia. Ô thứ tư của nó nằm ở cột $x$ hoặc $x + 2$, có màu của $x$. Vậy mọi mảnh phủ ba ô của một màu và một ô của màu kia.

Giả sử $a$ mảnh phủ ba ô tối và $b$ mảnh phủ một ô tối. Bảng có $3a + b$ ô tối và $a + 3b$ ô sáng. Vì $n$ chẵn, hai số này bằng nhau, nên $a = b$. Bảng có $4(a + b) = 8a$ ô, và 8 chia hết $mn$.
:::

::: solution exr:tile-seven-monomino
(a) Màu $(x + y) \bmod 3$ bằng 0 trên 17 ô và bằng 1 và 2 trên mỗi màu 16 ô. 16 thanh phủ 16 ô mỗi màu, nên ô đơn có $x + y \equiv 0 \pmod 3$. Phép đối xứng $(x, y) \mapsto (6 - x, y)$ biến cách lát thành một cách lát, nên cũng có $6 - x + y \equiv 0$, tức là $x - y \equiv 0 \pmod 3$. Khi đó $2x \equiv 0$, nên $x \equiv 0$ và $y \equiv 0 \pmod 3$, và $x, y \in \{0, 3, 6\}$.

(b) Với $(0, 0)$: hai thanh phủ cột 0 phía trên ô đơn, và các cột 1 đến 6 tạo thành một bảng 6 cột và 7 hàng, mỗi hàng hai thanh. Tổng cộng là $2 + 14 = 16$ thanh. Với $(3, 3)$: bốn hình chữ nhật $4 \times 3$ ô xoay quanh tâm, cụ thể là các ô với $x \le 3$, $y \le 2$; với $x \ge 4$, $y \le 3$; với $x \ge 3$, $y \ge 4$; và với $x \le 2$, $y \ge 3$. Chúng chứa mọi ô trừ $(3, 3)$, và mỗi hình gồm bốn thanh.
:::

::: solution exr:tile-four-by-n
Với $n = 0, \dots, 10$, chương trình cho các giá trị sau của $T(4, n)$:

$$ 1, 1, 5, 11, 36, 95, 281, 781, 2245, 6336, 18061 . $$

Chẳng hạn $11 + 5 \cdot 5 + 1 - 1 = 36$ và $6336 + 5 \cdot 2245 + 781 - 281 = 18061$. Nó cũng cho $T(5, 10) = 185921$, $T(6, 6) = 6728$ và $T(8, 8) = 12988816$, và tích @eq:tile-kasteleyn, tính bằng số thực dấu phẩy động rồi làm tròn, cho cùng hai số cuối.
:::

::: solution exr:tile-three-closed
Đa thức đặc trưng $x^2 - 4x + 1$ có các nghiệm $2 \pm \sqrt3$, nên $t_k = A (2 + \sqrt3)^k + B (2 - \sqrt3)^k$. Từ $t_0 = 1$ ta được $A + B = 1$, và từ $t_1 = 3$ ta được $2(A + B) + \sqrt3 (A - B) = 3$, nên $A - B = 1/\sqrt3 = \sqrt3/3$. Khi đó $A = (3 + \sqrt3)/6$ và $B = (3 - \sqrt3)/6$. Với $k = 2$, $(3 + \sqrt3)(7 + 4\sqrt3) = 33 + 19\sqrt3$, và cùng với số hạng liên hợp, tổng là $66/6 = 11$. Vì $0 < 2 - \sqrt3 < 1$, số hạng thứ hai nằm giữa 0 và $(3 - \sqrt3)/6 < 0.22$. Vậy $t_k$ bằng số hạng thứ nhất cộng một số dương nhỏ hơn $\frac12$, và nó là số nguyên gần nhất với số hạng thứ nhất.
:::

::: solution exr:tile-kasteleyn-two
Với $n = 1$: $\cos \frac{\pi}{2} = 0$, và tích bằng 1. Với $n = 2$: $4 \cos^2 \frac{\pi}{3} = 1$, và tích bằng 2. Với $n = 3$: $4 \cos^2 \frac{\pi}{4} = 2$ và $\cos \frac{\pi}{2} = 0$, và tích bằng $3 \cdot 1 = 3$. Với $n = 4$: $4 \cos^2 \frac{\pi}{5} = \frac{(1 + \sqrt5)^2}{4} = \frac{3 + \sqrt5}{2}$ và $4 \cos^2 \frac{2\pi}{5} = \frac{3 - \sqrt5}{2}$. Tích bằng $\frac{5 + \sqrt5}{2} \cdot \frac{5 - \sqrt5}{2} = \frac{20}{4} = 5$. Các giá trị $1, 2, 3, 5$ là $F_2, \dots, F_5$.
:::

::: solution exr:tile-gomory-general
Đánh số các hàng là $0, \dots, m - 1$ và các cột là $0, \dots, n - 1$. Bắt đầu tại $(0, 0)$ và đi dọc hàng 0 đến $(n - 1, 0)$. Rồi đi qua các hàng 1 đến $m - 1$ chỉ trong các cột 1 đến $n - 1$: hàng 1 từ phải sang trái, hàng 2 từ trái sang phải, và cứ thế. Vì $m - 1$ lẻ, hàng $m - 1$ đi từ phải sang trái và kết thúc tại $(1, m - 1)$. Bước sang $(0, m - 1)$, đi xuống cột 0 đến $(0, 1)$, và bước trở lại $(0, 0)$. Đường đi khép kín này thăm mỗi ô một lần. Với $n = 2$, các hàng 1 đến $m - 1$ là các ô đơn của cột 1, và đường đi vẫn đúng.

Bây giờ lặp lại chứng minh của @thm:tile-gomory. Các màu xen kẽ dọc theo đường đi khép kín. Bỏ một ô tối và một ô sáng cắt nó thành hai đường đi, và hai ô bị bỏ $c_i$ và $c_j$ có $j - i$ lẻ. Vậy hai đường đi có $j - i - 1$ và $mn - (j - i) - 1$ ô, cả hai đều chẵn, vì $mn$ chẵn. Cắt mỗi đường đi thành các quân domino dọc theo nó.
:::

::: solution exr:tile-tromino-five
Gọi một ô là ô chẵn khi cả hai tọa độ đều chẵn. Có 9 ô chẵn. Một tromino chữ L nằm trong một khối $2 \times 2$, và mỗi khối $2 \times 2$ chứa đúng một ô chẵn, nên mỗi tromino phủ nhiều nhất một ô chẵn. Một cách lát bảng bớt một ô có 8 tromino, phủ nhiều nhất 8 ô chẵn. Vậy ô bị bỏ là ô chẵn.

Các phép xoay và phép đối xứng của bảng biến các ô chẵn thành góc $(0, 0)$, thành điểm giữa $(2, 0)$ của một cạnh, hoặc thành tâm $(2, 2)$. Với tâm, cắt bảng bớt $(2, 2)$ thành bốn hình chữ nhật $2 \times 3$ ô quanh tâm, như trong @exr:tile-monomino-build, và cắt mỗi hình chữ nhật thành hai tromino chữ L. Với góc, tám tromino $\{(1, 0), (2, 0), (2, 1)\}$, $\{(3, 0), (4, 0), (4, 1)\}$, $\{(0, 1), (0, 2), (1, 1)\}$, $\{(3, 1), (3, 2), (4, 2)\}$, $\{(1, 2), (1, 3), (2, 2)\}$, $\{(0, 3), (0, 4), (1, 4)\}$, $\{(2, 3), (2, 4), (3, 3)\}$ và $\{(3, 4), (4, 3), (4, 4)\}$ đều được. Với điểm giữa của một cạnh, tám tromino $\{(0, 0), (1, 0), (1, 1)\}$, $\{(3, 0), (4, 0), (4, 1)\}$, $\{(0, 1), (0, 2), (1, 2)\}$, $\{(2, 1), (2, 2), (3, 1)\}$, $\{(3, 2), (4, 2), (4, 3)\}$, $\{(0, 3), (0, 4), (1, 3)\}$, $\{(1, 4), (2, 3), (2, 4)\}$ và $\{(3, 3), (3, 4), (4, 4)\}$ đều được.
:::

::: hint exr:tile-integer-side-complex
Tính $\int_a^b e^{2\pi i x} \, dx = \frac{e^{2\pi i b} - e^{2\pi i a}}{2\pi i}$, bằng 0 khi và chỉ khi $e^{2\pi i (b - a)} = 1$, tức là khi $b - a$ là số nguyên. Tích phân của $f$ trên $[a, b] \times [c, d]$ là tích của tích phân này và tích phân tương tự trên $[c, d]$. Vậy mọi mảnh lát có tích phân 0, hình chữ nhật lớn có tích phân 0 vì là tổng, và một trong hai thừa số của nó bằng 0.
:::

::: solution exr:tile-bars-box
Với $k = 1$ không có gì để chứng minh, nên cho $k \ge 2$ và đặt $\omega$ như trong @sec:tile-weights. Cho khối lập phương $(x, y, z)$ trọng số $\omega^{x + y + z}$. Một thanh theo bất kỳ hướng nào trong ba hướng có trọng số $\omega^{x + y + z}(1 + \omega + \dots + \omega^{k-1}) = 0$, trong đó $(x, y, z)$ là khối lập phương đầu tiên của nó. Hộp có trọng số
$$ \frac{(\omega^a - 1)(\omega^b - 1)(\omega^c - 1)}{(\omega - 1)^3}, $$
tích của ba tổng cấp số nhân. Theo @prop:tile-weights, trong ba chiều với cùng chứng minh, giá trị này bằng 0. Vậy một trong các số $\omega^a$, $\omega^b$, $\omega^c$ bằng 1, và $k$ chia hết $a$, $b$ hoặc $c$.
:::

::: solution exr:tile-l-tetromino-sufficient
Điều kiện cần là @exr:tile-l-tetromino. Với điều kiện đủ, ta cần hai cách lát nhỏ. Bảng $2 \times 4$, với 4 cột và 2 hàng, gồm hai mảnh $\{(0, 0), (1, 0), (2, 0), (0, 1)\}$ và $\{(1, 1), (2, 1), (3, 1), (3, 0)\}$. Bảng $3 \times 8$, với 8 cột và 3 hàng, gồm sáu mảnh $\{(0, 0), (0, 1), (0, 2), (1, 2)\}$, $\{(1, 0), (2, 0), (3, 0), (1, 1)\}$, $\{(4, 0), (5, 0), (6, 0), (6, 1)\}$, $\{(7, 0), (7, 1), (7, 2), (6, 2)\}$, $\{(2, 2), (3, 2), (4, 2), (2, 1)\}$ và $\{(3, 1), (4, 1), (5, 1), (5, 2)\}$.

Bây giờ giả sử 8 chia hết $mn$. Nếu một cạnh chẵn và cạnh kia chia hết cho 4, bảng được cắt thành các bảng $2 \times 4$, xoay khi cần. Nếu không, một cạnh lẻ, chẳng hạn $m$, và khi đó 8 chia hết $n$. Viết $m = 3 + 2j$, điều này làm được vì $m \ge 3$. Cắt bảng thành một dải 3 hàng và $j$ dải 2 hàng. Dải 3 hàng được cắt thành các bảng $3 \times 8$, và mỗi dải 2 hàng được cắt thành các bảng $2 \times 4$.
:::

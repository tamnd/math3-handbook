---
title: Lời giải
source: content/D11-olympiad-combinatorics/10-combinatorial-geometry/solutions.md
source_hash: "9d1ba80d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cgeo-hull
1. Các đỉnh là $(0, 0)$, $(4, 0)$, $(4, 4)$ và $(0, 4)$. Điểm $(1, 2)$ nằm trong tam giác có các đỉnh $(0, 0)$, $(0, 4)$, $(4, 4)$, và điểm $(3, 2)$ nằm trong tam giác có các đỉnh $(0, 0)$, $(4, 0)$, $(4, 4)$.
2. Điểm $(2, 1)$ bỏ $(1, 2)$, vì $\operatorname{cross}((0, 0), (1, 2), (2, 1)) = -3$. Điểm $(3, 3)$ được thêm vào sau một chỗ rẽ trái. Sau đó $(4, 0)$ bỏ $(3, 3)$ rồi đến $(2, 1)$, và chuỗi dưới là $(0, 0)$, $(4, 0)$.
3. Ba đỉnh: có, với một tam giác có hai điểm bên trong. Hai đỉnh: không. Bao lồi của các điểm không cùng nằm trên một đường thẳng là một đa giác, và nó có ít nhất ba đỉnh.
:::

::: answer chk:cgeo-lines
1. $1 + \frac{5 \cdot 6}{2} = 16$ miền, trong đó $\binom{4}{2} = 6$ miền bị chặn.
2. Sáu miền, giống như các miếng bánh, và không miền nào bị chặn.
3. Hai đường thẳng. Màu thay đổi bốn lần quanh đường tròn, và một đường thẳng gặp nhiều nhất hai trong bốn cung, nên một đường thẳng là không đủ. Cách xây dựng của @prop:cgeo-colombian với $n = 2$ dùng hai đường thẳng.
4. Khi đó một điểm màu kia có thể nằm bên trong dải, giữa hai đường thẳng. Một điểm như vậy không được tách khỏi $A$ và $B$ bởi đường thẳng nào trong hai đường.
:::

::: answer chk:cgeo-rotating
1. $k = \lfloor 5/2 \rfloor = 2$. Đường thẳng đi qua một điểm, nên có $6 - 1 - 2 = 3$ điểm nằm ở bên phải nó.
2. Ngay trước khi đổi, đường thẳng qua $P$ có độ cao $\varepsilon t < 0$ tại $x = t$, nên $Q = (t, 0)$ nằm phía trên nó, ở bên trái nó. Ngay sau khi đổi, đường thẳng qua $Q$ với hướng $(1, -\varepsilon)$ có độ cao $-\varepsilon (0 - t) = \varepsilon t < 0$ tại $x = 0$, nên $P$ nằm phía trên nó, cũng ở bên trái nó.
3. Bước đi bắt đầu ở 0, kết thúc ở $-1$, và thay đổi một đơn vị ở mỗi bước. Vậy nó nhận giá trị $-1$ ở một bước nào đó, và có một bước đầu tiên như vậy.
4. Tại một hướng đặc biệt, đường thẳng có thể đi qua hai điểm, khi đổi tâm quay. Khi đó số đếm bên trái nó không nhất thiết là $k$, và @lem:cgeo-parallel không áp dụng được, vì nó nói về các hướng không đặc biệt.
:::

::: answer chk:cgeo-triangulations
1. $10 - 3 = 7$ đường chéo và $10 - 2 = 8$ tam giác.
2. Năm: mỗi phép ứng với một đỉnh, nơi hai đường chéo xuất phát.
3. Tô $v_1$ bằng màu thứ nhất, rồi lần lượt tô $v_2, v_3, v_4, v_5, v_6$ bằng màu thứ hai, thứ ba, thứ hai, thứ ba và thứ hai. Các lớp có 1, 3 và 2 đỉnh. Một người canh tại $v_1$ nhìn thấy toàn bộ lục giác.
4. Các cung $3, 3, 6$: có, hai cung lẻ bằng nhau. Các cung $2, 2, 8$: không, không có cung lẻ nào, nên không cạnh nào tốt. Các cung $1, 5, 6$: không, hai cạnh tốt có độ dài khác nhau.
:::

::: answer chk:cgeo-lattice
1. Hai cạnh góc vuông chứa 5 và 7 điểm lưới, và cạnh dài từ $(4, 0)$ đến $(0, 6)$ có $\gcd(4, 6) + 1 = 3$ điểm. Các đỉnh được đếm hai lần, nên $B = 5 + 7 + 3 - 3 = 12$. Diện tích là 12, nên $I = 12 - 6 + 1 = 7$.
2. Không, vì $\gcd(12, 18) = 6$. Đoạn thẳng chứa $6 + 1 = 7$ điểm lưới: $(2k, 3k)$ với $k = 0, \dots, 6$.
3. Các cạnh có các vectơ $(1, 2)$, $(-2, 1)$, $(-1, -2)$ và $(2, -1)$. Mỗi cạnh có độ dài $\sqrt{5}$, nên diện tích là 5. Mỗi vectơ có các tọa độ nguyên tố cùng nhau, nên $B = 4$, và $I = 5 - 2 + 1 = 4$.
4. Hai đầu mút của đoạn thẳng nằm trên biên của $P$, nên chúng được tính trong $B$ chứ không phải trong $I$. Chỉ có $k - 2$ điểm còn lại của đoạn thẳng nằm bên trong $P$.
:::

## Bài tập

::: solution exr:cgeo-corners-count
(a) Các điểm không cùng nằm trên một đường thẳng. Một bao lồi có nhiều nhất hai đỉnh sẽ là một điểm hoặc một đoạn thẳng, và mọi điểm sẽ nằm trên nó. Vậy bao lồi có ít nhất ba đỉnh.

(b) Lấy $m$ đỉnh của một đa giác đều $m$ cạnh, và đặt $8 - m$ điểm còn lại gần tâm, ở vị trí tổng quát. Với $m = 8$, cả tám điểm là các đỉnh của một bát giác đều. Với $m < 8$, các điểm gần tâm nằm trong một tam giác tạo bởi ba đỉnh, nên theo @prop:cgeo-corner chúng không phải là đỉnh.
:::

::: solution exr:cgeo-chain-run
Danh sách đã sắp xếp là $(0, 0)$, $(1, 6)$, $(2, 3)$, $(3, 1)$, $(5, 4)$, $(6, 0)$. Trong chuỗi dưới, $(2, 3)$ bỏ $(1, 6)$, rồi $(3, 1)$ bỏ $(2, 3)$, và $(6, 0)$ bỏ $(5, 4)$ rồi đến $(3, 1)$. Chuỗi dưới là $(0, 0)$, $(6, 0)$. Trong chuỗi trên, đọc từ phải sang trái, $(5, 4)$ rồi $(3, 1)$ được thêm vào. Điểm $(2, 3)$ bỏ $(3, 1)$, và $(1, 6)$ bỏ $(2, 3)$. Cuối cùng, $(0, 0)$ được thêm vào rồi lại bị bỏ đi. Bao lồi là $(0, 0)$, $(6, 0)$, $(5, 4)$, $(1, 6)$.
:::

::: solution exr:cgeo-regions-six
Theo @prop:lines-regions có $1 + \frac{6 \cdot 7}{2} = 22$ miền. Theo @prop:cgeo-bounded, $\binom{5}{2} = 10$ miền bị chặn và $2 \cdot 6 = 12$ miền không bị chặn. Bảy đường thẳng tạo ra $1 + 28 = 29$ miền, nhiều hơn 7. Trong 29 miền này, $\binom{6}{2} = 15$ miền bị chặn và 14 miền không bị chặn, nên 5 trong 7 miền mới bị chặn.
:::

::: solution exr:cgeo-pick-check
Mọi cạnh đều nằm trên các đường lưới, nên mỗi cạnh có độ dài $\ell$ góp thêm $\ell$ điểm biên. Các cạnh có độ dài 5, 2, 3, 3, 2, 5, nên $B = 20$. Các điểm bên trong là $(1, 1)$, $(2, 1)$, $(3, 1)$, $(4, 1)$, $(1, 2)$, $(1, 3)$, $(1, 4)$, nên $I = 7$. Khi đó $I + B/2 - 1 = 7 + 10 - 1 = 16$. Đa giác là một hình chữ nhật $5 \times 2$ và một hình chữ nhật $2 \times 3$ đặt bên trên nó, có diện tích $10 + 6 = 16$.
:::

::: solution exr:cgeo-visible-count
Theo @prop:cgeo-visible, ta đếm các cặp có $\gcd(a, b) = 1$. Với $a = 1, \dots, 6$, số các $b$ như vậy là $6, 3, 4, 3, 5, 2$, nên có 23 điểm nhìn thấy được. Với $a = 6$, các điểm bị che là $(6, 2)$, bị che bởi $(3, 1)$, rồi $(6, 3)$, bị che bởi $(2, 1)$, rồi $(6, 4)$, bị che bởi $(3, 2)$, và $(6, 6)$, bị che bởi $(1, 1)$.
:::

::: solution exr:cgeo-comb-small
(a) Theo @thm:cgeo-art-gallery, $\lfloor 4/3 \rfloor = \lfloor 5/3 \rfloor = 1$ người canh là đủ. Trong chứng minh, người canh đứng tại một đỉnh của lớp màu nhỏ nhất, và đỉnh đó nằm trong mọi tam giác.

(b) Lấy cái lược của @fig:cgeo-gallery có hai răng: các đỉnh $(0, 0)$, $(4, 0)$, $(4, 3)$, $(3, 0.2)$, $(1, 0.2)$, $(0, 3)$. Một điểm nhìn thấy đầu răng $(0, 3)$ nằm trong răng trái hoặc sát bên dưới nó, và một điểm nhìn thấy đầu răng $(4, 3)$ nằm trong răng phải hoặc sát bên dưới nó. Đế mỏng đến mức hai phần này không gặp nhau, nên một người canh không thể nhìn thấy cả hai đầu răng.
:::

::: solution exr:cgeo-convex-count
Theo @prop:php-klein, mỗi tập trong $\binom{n}{5}$ tập năm điểm chứa ít nhất một tập bốn điểm ở vị trí lồi. Một tập bốn điểm cố định nằm trong đúng $n - 4$ tập năm điểm, mỗi tập ứng với một điểm thứ năm. Vậy khi ta liệt kê một tập bốn điểm lồi cho mỗi tập năm điểm, mỗi tập bốn điểm lồi xuất hiện nhiều nhất $n - 4$ lần. Do đó có ít nhất $\binom{n}{5}/(n - 4)$ tập như vậy.
:::

::: solution exr:cgeo-two-colour-regions
Cho mỗi đường thẳng một hướng. Với một miền $R$, cho $c(R)$ là số đường thẳng có $R$ ở bên trái; số này được xác định tốt, vì một miền nằm ở một phía của mỗi đường thẳng. Tô $R$ bằng màu thứ nhất khi $c(R)$ chẵn và bằng màu thứ hai khi nó lẻ. Hai miền có một cạnh chung có độ dài dương nằm ở hai phía khác nhau của đường thẳng chứa cạnh này. Chúng nằm cùng phía đối với mọi đường thẳng khác, vì không có đường thẳng nào khác cắt phần trong của cạnh chung. Vậy các giá trị $c$ của chúng chênh nhau một đơn vị, và màu của chúng khác nhau.
:::

::: solution exr:cgeo-halving-count
Lấy một điểm $q$, và một hướng không đặc biệt. Cho $j$ điểm nằm ở bên trái đường thẳng qua $q$. Như trong chứng minh của @lem:cgeo-turn, quay hướng một góc $180°$. Số đếm bên trái đi từ $j$ đến $n - 1 - j$ theo từng bước một đơn vị. Hai số $\frac{n-2}{2}$ và $\frac{n}{2}$ nằm giữa $j$ và $n - 1 - j$, nên tại một thời điểm nào đó số đếm chuyển giữa chúng. Tại thời điểm đó, đường thẳng đi qua $q$ và một điểm thứ hai $r$, và $n - 2$ điểm còn lại chia thành $\frac{n-2}{2}$ và $\frac{n-2}{2}$. Vậy đường thẳng $qr$ là một đường thẳng chia đôi qua $q$.

Mỗi điểm trong $n$ điểm nằm trên một đường thẳng chia đôi, và mỗi đường thẳng chia đôi đi qua đúng hai điểm. Vậy có ít nhất $n/2$ đường thẳng chia đôi.
:::

::: solution exr:cgeo-windmill-hull
(a) Điểm bắt đầu có số đếm 0 ở bên trái, và theo @lem:cgeo-swap số đếm vẫn bằng 0 khi đường thẳng chỉ đi qua một điểm.

(b) Mỗi khi đường thẳng chỉ đi qua tâm quay của nó, mọi điểm khác nằm hẳn ở bên phải nó, nên tâm quay là một đỉnh. Ngược lại, cho $q$ là một đỉnh. Có một đường thẳng qua $q$ mà mọi điểm khác nằm hẳn về một phía; cho nó hướng đặt các điểm đó ở bên phải, và quay nó một chút sao cho hướng của nó không đặc biệt. Như trong chứng minh của @prop:cgeo-windmill, cối xay gió đạt tới hướng này một lần trong mỗi vòng quay trọn. Tại thời điểm đó, đường thẳng có số đếm 0 và hướng này, nên theo tính duy nhất trong @lem:cgeo-parallel nó là đường thẳng qua $q$, và $q$ là tâm quay.

(c) Một điểm bên trong bao lồi không phải là một đỉnh, nên theo (b) nó không bao giờ là tâm quay.
:::

::: solution exr:cgeo-angles
Chứng minh thứ nhất. Giả sử có nhiều nhất hai đỉnh có góc nhỏ hơn $180°$. $n - 2$ đỉnh trở lên còn lại có góc ít nhất $180°$, và góc tại hai đỉnh kia dương. Vậy tổng lớn hơn $(n - 2) \cdot 180°$. Điều này mâu thuẫn với tổng các góc $(n - 2) \cdot 180°$ suy ra từ @thm:cgeo-triangulation.

Chứng minh thứ hai. Bao lồi của các đỉnh có ít nhất ba đỉnh (@exr:cgeo-corners-count). Cho $c$ là một trong số đó, và cho $\ell$ là một đường thẳng qua $c$ mà mọi đỉnh khác nằm hẳn về một phía. Khi đó toàn bộ đa giác nằm về phía đó của $\ell$, và ở gần $c$ nó nằm giữa hai cạnh của nó tại $c$. Vậy góc của nó tại $c$ nhỏ hơn $180°$.
:::

::: solution exr:cgeo-two-ears
Một phép tam giác phân có $n - 2$ tam giác, và mỗi cạnh trong $n$ cạnh của đa giác là cạnh của đúng một tam giác. Một tam giác có cả ba cạnh trên biên sẽ là toàn bộ đa giác, nên với $n \ge 4$ mỗi tam giác chứa nhiều nhất hai cạnh của đa giác. Nếu có nhiều nhất một tam giác chứa hai cạnh, thì các tam giác chứa nhiều nhất $2 + (n - 3) = n - 1$ cạnh của đa giác, ít hơn $n$. Vậy có ít nhất hai tam giác chứa hai cạnh, và đó là các tai.
:::

::: solution exr:cgeo-pick-equilateral
Giả sử một tam giác lưới là tam giác đều có cạnh $s$. Cạnh nối hai điểm lưới, nên $s^2 = a^2 + b^2$ với các số nguyên $a$, $b$, và $s^2$ là một số nguyên dương. Theo @eq:cgeo-pick, diện tích $I + B/2 - 1$ là số hữu tỉ. Nhưng diện tích của tam giác đều là $\frac{\sqrt{3}}{4} s^2$, và $\sqrt{3}$ là số vô tỉ. Đây là một mâu thuẫn.
:::

::: solution exr:cgeo-isosceles-small
Đánh số các đỉnh $0, \dots, 7$.

(a) Tổng các cung là 8, và một tam giác cân tốt có hai cung lẻ bằng nhau. Vậy các cung là $1, 1, 6$ hoặc $3, 3, 2$.

(b) Lấy tam giác $0, 3, 6$ có các cung $3, 3, 2$. Thêm các đường chéo $0 2$ và $3 5$. Các tam giác $0 1 2$, $3 4 5$ và $6 7 0$ có các cung $1, 1, 6$. Cùng với $0 3 6$ ta có 4 tam giác cân tốt, và phép chia dùng 5 đường chéo $0 3$, $3 6$, $6 0$, $0 2$, $3 5$.

(c) Cắt ra bốn tam giác $0 1 2$, $2 3 4$, $4 5 6$, $6 7 0$ bằng các đường chéo $0 2$, $2 4$, $4 6$, $6 0$, và cắt hình vuông $0 2 4 6$ bằng đường chéo $0 4$. Bốn tam giác ở biên là cân tốt, và hai tam giác trong hình vuông có các cung $2, 2, 4$. Một phép tìm kiếm bằng máy tính trên cả 132 phép chia của bát giác tìm thấy 36 phép chia có bốn tam giác cân tốt và không có phép chia nào có nhiều hơn.
:::

::: solution exr:cgeo-pick-cases
(a) Mỗi cạnh trong bốn cạnh của hình chữ nhật chứa một đỉnh của $T$, vì hình chữ nhật là nhỏ nhất. Ba đỉnh gặp bốn cạnh, nên có một đỉnh của $T$ nằm trên hai cạnh. Hai cạnh này không đối diện nhau, vì $T$ có chiều rộng và chiều cao dương, nên đỉnh đó là một đỉnh của hình chữ nhật.

(b) Cho $A$ là một đỉnh của $T$ tại một đỉnh của hình chữ nhật. Có ba trường hợp.

- Hai đỉnh còn lại $B$, $C$ nằm trên hai cạnh của hình chữ nhật không chứa $A$, và không đỉnh nào là đỉnh của hình chữ nhật. Khi đó hình chữ nhật là $T$ cùng với ba tam giác vuông, như trong @fig:cgeo-pick.
- Một đỉnh thứ hai $B$ của $T$ là một đỉnh kề của hình chữ nhật, nên $AB$ là một cạnh của hình chữ nhật. Khi đó $C$ nằm trên cạnh đối diện, và hình chữ nhật là $T$ cùng với nhiều nhất hai tam giác vuông.
- Một đỉnh thứ hai $B$ là đỉnh đối diện của hình chữ nhật, nên $AB$ là một đường chéo. Khi đó $C$ nằm bên trong hình chữ nhật hoặc trên biên của nó, ở một phía của $AB$. Nửa hình chữ nhật ở phía kia của $AB$ là một tam giác vuông. Nửa ở phía của $C$ là $T$ cùng với hai tam giác vuông và hình chữ nhật nhỏ nhận $C$ và một đỉnh của hình chữ nhật lớn làm hai đỉnh đối diện.

(c) Các hình chữ nhật và các tam giác vuông thỏa mãn công thức Pick theo Bước 2 và Bước 3. Trong mỗi trường hợp, ta ghép lần lượt từng mảnh vào $T$, dọc theo các đoạn thẳng nối các điểm lưới. Theo Bước 1, khi hai trong ba đa giác thỏa mãn công thức thì đa giác thứ ba cũng vậy, nên ở mỗi bước công thức chuyển từ đa giác lớn hơn sang $T$ cùng với ít mảnh hơn. Cuối cùng nó đúng với $T$.
:::

::: solution exr:cgeo-windmill-code
Các số đếm 3 và 4 dùng được với mọi tập. Trong một lần chạy với 100 tập, các số đếm 2 và 5 thất bại với một tập. Các số đếm 1 và 6 dùng được với khoảng một phần ba số tập, và các số đếm 0 và 7 không dùng được với tập nào. Với 8 điểm, $k = 3$ là số đếm của @prop:cgeo-windmill. Với $k = 4$ cùng chứng minh đó vẫn dùng được: trong chứng minh của @lem:cgeo-turn, số đếm nhận mọi giá trị giữa $j$ và $7 - j$, và cả 3 lẫn 4 đều nằm giữa hai số này. Vậy mọi điểm $q$ có một hướng với 4 điểm ở bên trái đường thẳng qua $q$, và phần còn lại của chứng minh không thay đổi. Cùng lập luận đó chứng tỏ một số đếm $k$ dùng được với một tập đúng khi mọi điểm có một đường thẳng qua nó với $k$ điểm ở bên trái. Với $k \le 2$ hoặc $k \ge 5$, một điểm gần giữa tập có thể không có đường thẳng nào như vậy, và khi đó nó không bao giờ là tâm quay. Với $k = 0$ và $k = 7$, @exr:cgeo-windmill-hull chứng tỏ chỉ các đỉnh của bao lồi là tâm quay, nên các số đếm này chỉ dùng được khi cả 8 điểm đều là đỉnh.
:::

::: solution exr:cgeo-hull-code
Một lần chạy với hạt giống ngẫu nhiên 1 cho các giá trị trung bình 6.0, 12.3, 18.7, 23.7 và 30.9 đỉnh. Mỗi lần $n$ tăng mười lần thêm khoảng 6 đỉnh, nên giá trị trung bình tăng như một bội của $\ln n$. Bội số này gần với $8/3$, vì $\frac{8}{3} \ln 10 \approx 6.1$. Phần lớn các điểm nằm bên trong bao lồi, và các đỉnh chỉ là một phần nhỏ trong số đó.
:::

::: hint exr:cgeo-chain-proof
Với chuỗi dưới, dùng quy nạp theo $j$. Điểm được đọc cuối cùng có $x$ lớn nhất, nên nó là một đỉnh của phần dưới. Một điểm $q$ của chuỗi cũ vẫn là một đỉnh của phần dưới đúng khi điểm mới $r$ nằm phía trên đường thẳng qua $q$ và điểm kế tiếp của nó trên chuỗi. Chứng minh rằng các điểm bị bỏ theo quy tắc đúng là những điểm thôi không còn là đỉnh, và chúng tạo thành một đoạn cuối của chuỗi. Với chuỗi trên, dùng cùng lập luận với hình được quay một góc $180°$.
:::

::: hint exr:cgeo-lattice-pentagon
Giả sử một ngũ giác lưới lồi không có điểm lưới nào bên trong, và lấy một ngũ giác như vậy có diện tích nhỏ nhất; các diện tích là bội của $\frac{1}{2}$ theo @eq:cgeo-pick, nên ngũ giác nhỏ nhất tồn tại. Theo nguyên lý chuồng bồ câu, có hai đỉnh có các tọa độ cùng tính chẵn lẻ, nên trung điểm $M$ của chúng là một điểm lưới. Nếu hai đỉnh không kề nhau, $M$ nằm bên trong ngũ giác. Nếu chúng là hai đỉnh kề nhau $A$ và $B$, thay $A$ bằng $M$, và chứng minh rằng ngũ giác mới lồi, có diện tích nhỏ hơn, và không có điểm lưới nào bên trong.
:::

::: hint exr:cgeo-circle-three
Lấy hai đỉnh kề nhau $A$ và $B$ của bao lồi, sao cho mọi điểm khác nằm về một phía của đường thẳng $AB$. Với mỗi điểm khác $C$, xét góc $ACB$. Chứng minh rằng $2n + 1$ góc này khác nhau, và $D$ nằm bên trong đường tròn qua $A$, $B$, $C$ đúng khi góc $ADB$ lớn hơn góc $ACB$. Lấy $C$ có góc ở giữa.
:::

::: hint exr:cgeo-lines-triangles
Cố định một đường thẳng $\ell$. Trong các giao điểm của hai đường thẳng khác, lấy một điểm $P$ gần $\ell$ nhất. Hai đường thẳng qua $P$ cùng với $\ell$ cắt ra một tam giác. Chứng minh rằng một đường thẳng đi vào tam giác này sẽ tạo ra một giao điểm gần $\ell$ hơn. Về số đếm, lưu ý rằng mỗi tam giác có ba cạnh.
:::

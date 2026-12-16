---
title: Lời giải
source: content/D11-olympiad-combinatorics/05-pigeonhole-arguments/solutions.md
source_hash: "e8e49f5a"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:php-boxes
1. Lấy $0, 1, 2, 3, 4, 5, 15$. Cặp $5, 15$ nằm trong hộp $\{5\}$, với tổng 20 và hiệu 10. Không cặp nào khác thỏa: các cặp trong $0, \dots, 5$ có tổng và hiệu từ 1 đến 9, còn 15 với một trong $0, \dots, 4$ cho các tổng từ 15 đến 19 và các hiệu từ 11 đến 15.
2. Một tập con khác rỗng chứa ít nhất một số, và mỗi số ít nhất là 10. Mười số khác nhau, nên số lớn nhất nhiều nhất là 99, số tiếp theo nhiều nhất là 98, và cứ thế. Vậy tổng của cả mười số nhiều nhất là $99 + 98 + \dots + 90 = 945$, và mọi tập con đều có tổng nhiều nhất bằng số đó.
3. $17 = 10001$ trong cơ số 2, với các bit 0 và 4, nên mặt nạ chứa số thứ nhất và số thứ năm, 12 và 45. $32 = 100000$ trong cơ số 2, với bit 5, là số thứ sáu 57.
:::

::: answer chk:php-averages
1. Theo từng hàng, $1, 2, 3$ trên $4, 5, 6$ trên $7, 8, 9$, hiệu lớn nhất giữa hai ô láng giềng là 3. Đường đi từ 1 đến 9 có nhiều nhất $2 + 2 = 4$ bước, nên lập luận cho một hiệu ít nhất $8/4 = 2$. Theo @exr:php-board-n, giá trị thật là 3.
2. Các tổng riêng là $P_0, \dots, P_4 = 0, 1, -1, 0, 1$. Giá trị nhỏ nhất của $P_0, \dots, P_3$ là $-1$, chỉ tại vị trí 2. Từ điểm xuất phát 2, các tổng riêng là $1, 2, 3, 1$, đều dương.
3. Sáu bài cho cận $6 \cdot 2 = 12$ cho các ô của một hàng với các bài ít-nam. Vì $12 < 21$, mỗi bạn nữ đã giải một bài nhiều-nam, và khi đó các bài ít lấp nhiều nhất 10 ô. Số 21 cũng cho $21 - 10 = 11$ ô, nhiều hơn một nửa hàng, nên $231 + 231 > 441$.
:::

::: answer chk:php-area
1. Bốn điểm trong một hình vuông nhỏ cần nhiều hơn $3 \cdot 25$ điểm, tức là 76 điểm.
2. Lấy sáu hình vuông mở $(a + 0.05, a + 0.95) \times (b + 0.05, b + 0.95)$ với $(a, b)$ bằng $(0, 0)$, $(-1, -1)$, $(1, 0)$, $(-2, -1)$, $(0, 1)$ và $(-1, -2)$. Ánh xạ $p \mapsto -p$ đưa hình vuông của $(a, b)$ thành hình vuông của $(-a - 1, -b - 1)$, nên hợp của chúng đối xứng. Diện tích của nó là $6 \cdot 0.81 = 4.86$, và nó không chứa điểm lưới nào cả.
3. Hình chữ nhật gồm mọi $(x, y)$ với $-3 < x < 3$ và $0.1 < y < 0.9$ là lồi với diện tích $4.8$. Không có số nguyên nào nằm giữa $0.1$ và $0.9$, nên nó không chứa điểm lưới nào.
:::

::: answer chk:php-remainders
1. Các số dư theo môđun 3 là $1, 1, 1, 2, 2$. Chỉ hai số dư xuất hiện, và số dư 1 xuất hiện ba lần: $1 + 4 + 7 = 12$.
2. Nó cần 513 cặp. Trước cặp thứ 513 nó cần 513 phần tử, sau khi $2 \cdot 512 = 1024$ phần tử đã được để sang một bên, nên $1024 + 513 = 1537$ phần tử là đủ.
3. Một cặp cho một tích $a b = c^2$, một số chính phương từ hai phần tử. Bài toán đòi bốn phần tử có tích là một lũy thừa bậc bốn, và nói chung một số chính phương không phải là lũy thừa bậc bốn. Vậy chính các số chính phương phải được ghép cặp, theo căn của chúng.
:::

::: answer chk:php-schur
1. Màu thứ nhất chứa $1, 4, 7$ và màu thứ hai chứa $2, 3, 5, 6, 8$. Trong màu thứ hai, $2 + 3 = 5$. Màu thứ nhất không có bộ ba như vậy, vì hai số có số dư 1 có tổng với số dư 2.
2. Tập $S_1$ được chọn sao cho, nếu ta không dừng, không cạnh nào bên trong nó có màu 1. Vậy các cạnh bên trong $S_1$ có năm màu 2 đến 6.
3. Chuỗi cần $16$ cạnh tại đỉnh đầu tiên: $\lceil 16/3 \rceil = 6$, rồi $\lceil 5/2 \rceil = 3$, và ba đỉnh có các cạnh tránh hai màu. Vậy cần 17 đỉnh, tức là các hội viên $1, \dots, 16$.
:::

::: answer chk:php-patterns
1. Các dãy con tăng dài nhất có độ dài 5, chẳng hạn $3, 4, 5, 6, 8$. Dãy con giảm dài nhất là $9, 8, 7$, độ dài 3. Với $9 = 4 \cdot 2 + 1$ số hạng, định lý với $r = 4$ và $s = 2$ hứa hẹn một dãy con tăng độ dài 5 hoặc một dãy con giảm độ dài 3, và ở đây cả hai đều xuất hiện.
2. Các hệ số góc là $1$, $3$ và $5$, và chúng tăng. Các điểm trên đồ thị của $y = -x^2$ có hệ số góc giảm, nên $n$ điểm bất kỳ trong số đó tạo thành một nắp $n$ điểm.
3. Theo phép đếm, $\lvert T \rvert \ge f(k, l - 1) \ge 2$.
:::

## Bài tập

::: solution exr:php-name-boxes
(a) Các đối tượng là các số nguyên, các hộp là $n$ số dư theo môđun $n$. Hai số nguyên có cùng số dư khác nhau một bội của $n$.

(b) Các đối tượng là năm điểm. Hộp của $(a, b)$ là cặp tính chẵn lẻ của $a$ và $b$, và có bốn hộp. Hai điểm $(a, b)$ và $(c, d)$ trong một hộp có $a + c$ và $b + d$ chẵn, nên trung điểm $\bigl(\frac{a+c}2, \frac{b+d}2\bigr)$ là một điểm lưới.

(c) Các đối tượng là 51 số, và các hộp là 50 cặp $\{1, 2\}, \{3, 4\}, \dots, \{99, 100\}$. Hai số trong một hộp là hai số liên tiếp. Một ước chung của $m$ và $m + 1$ chia hết hiệu 1 của chúng, nên nó bằng 1.
:::

::: solution exr:php-egz-sharp
(a) Ba trong bốn số lấy ít nhất một số 0 và ít nhất một số 1, nên tổng của chúng là 1 hoặc 2.

(b) Nếu $x$ có số dư 0, lấy $0, 0, x$. Nếu nó có số dư 1, lấy $1, 1, x$, với tổng có số dư bằng số dư của $3$. Nếu nó có số dư 2, lấy $0, 1, x$, với tổng có số dư bằng số dư của $3$.
:::

::: solution exr:php-triangle-area
Như trong @ex:php-fifty-one, có ba điểm nằm trong một hình vuông nhỏ cạnh $\frac15$ và diện tích $\frac{1}{25}$. Tam giác của chúng nằm trong hình vuông đó, nên còn phải chứng tỏ rằng một tam giác nằm trong một hình vuông cạnh $s$ có diện tích nhiều nhất $s^2/2$. Kẻ đường thẳng nằm ngang qua đỉnh của tam giác có độ cao nằm giữa hai đỉnh kia. Nó cắt tam giác thành hai tam giác có chung một cạnh nằm ngang độ dài $w \le s$, và các chiều cao $h_1$ và $h_2$ trên cạnh đó với $h_1 + h_2 \le s$. Diện tích là $\frac12 w (h_1 + h_2) \le \frac12 s^2$. Với $s = \frac15$, diện tích nhiều nhất là $\frac{1}{50}$.
:::

::: solution exr:php-nine-numbers
(a) Chín số có $2^9 - 1 = 511$ tập con khác rỗng. Tổng của chúng nằm giữa 10 và $91 + 92 + \dots + 99 = 855$, nên có 846 hộp, nhiều hơn số đối tượng. Nguyên lý chuồng bồ câu không nói được gì.

(b) Với $k$ số từ 1 đến 100, các tổng nằm giữa 1 và $100 + 99 + \dots + (101 - k) = k(201 - k)/2$. Với $k = 10$ có 955 hộp và 1023 đối tượng, và phép đếm hoạt động. Với $k = 9$ có 864 hộp và chỉ 511 đối tượng. Vậy $k = 10$ là nhỏ nhất.
:::

::: solution exr:php-schur-three
(a) Lập đồ thị đầy đủ trên $0, 1, \dots, 16$, với cạnh $\{i, j\}$ tô màu của nước của $\lvert i - j \rvert$. Một đỉnh có 16 cạnh với 3 màu, nên có 6 cạnh trong số đó cùng một màu; gọi $S_1$ là các đầu mút bên kia của chúng. Nếu không cạnh nào bên trong $S_1$ có màu đó, một đỉnh của $S_1$ có 5 cạnh với 2 màu, và có 3 cạnh trong số đó cùng một màu; gọi $S_2$ là các đầu mút bên kia của chúng. Nếu không cạnh nào bên trong $S_2$ có một trong hai màu đó, ba cạnh của nó có màu thứ ba. Trong mọi trường hợp đều có một tam giác $i < j < k$ cùng một màu, và $j - i$, $k - j$ và $k - i$ là các hội viên của cùng một nước với $(j - i) + (k - j) = k - i$.

(b) Trong ba lớp, mỗi lớp là một tập không chứa tổng, như D1 đã kiểm tra (@ex:ram-schur-check). Giao các hội viên của mỗi lớp cho một nước. Khi đó không hội viên nào có số bằng tổng hai số của cùng một nước, hoặc bằng hai lần một số như vậy. Vậy 13 hội viên là không đủ.
:::

::: solution exr:php-cycle-small
(a) Các điểm xuất phát $0, 1, 2, 3, 4$ cho các tổng riêng $1, 2, 1, 2, 1$; rồi $1, 0, \dots$; rồi $-1, \dots$; rồi $1, 0, \dots$; rồi $-1, \dots$. Chỉ điểm xuất phát 0 thỏa. Các tổng riêng $P_0, \dots, P_4$ là $0, 1, 2, 1, 2$, với giá trị nhỏ nhất 0 chỉ tại vị trí 0, đúng như bổ đề nói.

(b) Lấy vị trí cuối cùng $s$ mà tại đó $P_0, \dots, P_{n-1}$ nhỏ nhất. Như trong chứng minh của @lem:php-cycle, bây giờ với $P_{k+n} = P_k$, mọi $P_{s+m} \ge P_s$. Với $1, -1, 1, -1$, các tổng riêng $P_0, \dots, P_3$ là $0, 1, 0, 1$, và các điểm xuất phát 0 và 2 đều cho $1, 0, 1, 0$.
:::

::: solution exr:php-cycle-count
Có $\binom{2n+1}{n}$ dãy với $n + 1$ số hạng $+1$ và $n$ số hạng $-1$, và mỗi dãy có tổng 1. Giả sử phép xoay vòng $d$ vị trí, với $0 < d < 2n + 1$, cho cùng dãy đó. Khi đó phép xoay vòng $g = \gcd(d, 2n + 1)$ vị trí cũng vậy, vì $g$ là một tổ hợp nguyên của $d$ và $2n + 1$. Vậy dãy được tạo bởi $(2n + 1)/g$ bản sao của $g$ số hạng đầu của nó, và tổng 1 của nó là một bội của $(2n + 1)/g > 1$. Điều đó không thể. Vậy $2n + 1$ phép xoay vòng của một dãy đều khác nhau, và các dãy chia thành các lớp gồm $2n + 1$ dãy. Theo @lem:php-cycle, đúng một dãy của mỗi lớp có mọi tổng riêng đều dương. Vậy có $\binom{2n+1}{n}/(2n + 1)$ dãy như vậy. Với $n = 2$, số đếm là $10/5 = 2$, và hai dãy đó là $+1, +1, +1, -1, -1$ và $+1, +1, -1, +1, -1$.
:::

::: solution exr:php-distinct-sums
Gọi $M$ là số lớn nhất. $2^n$ tổng là các số nguyên từ 0 đến $nM$, và chúng khác nhau, nên $2^n \le nM + 1$, và $M \ge (2^n - 1)/n$. Với mười số, điều này cho $M \ge 1023/10$, nên $M \ge 103$. Vậy mười số có hai chữ số có hai tập con khác nhau với cùng tổng, và bỏ đi phần chung cho @prop:php-equal-sums. Với tám số, cận là $255/8 < 32$, và tám số của Mục 1 có số lớn nhất là 99.
:::

::: solution exr:php-egz-six
Trong ba số nguyên bất kỳ có hai số có tổng chẵn. Từ 11 số nguyên lấy một cặp như vậy, để nó sang một bên, và lặp lại chừng nào còn ít nhất ba số nguyên. Điều này cho các cặp từ 11, 9, 7, 5 và 3 số nguyên, tức là năm cặp rời nhau, với các tổng $2b_1, \dots, 2b_5$. Theo trường hợp $n = 3$, có ba trong năm số $b_i$ có tổng $3c$. Sáu số nguyên của ba cặp đó có tổng $2 \cdot 3c = 6c$.
:::

::: solution exr:php-chess
11 tuần có 77 ngày, và cô chơi nhiều nhất $11 \cdot 12 = 132$ ván. Gọi $a_i$ là số ván trong $i$ ngày đầu. Khi đó $1 \le a_1 < a_2 < \dots < a_{77} \le 132$, vì cô chơi mỗi ngày. Cũng có $22 \le a_1 + 21 < \dots < a_{77} + 21 \le 153$. Đây là 154 số từ 1 đến 153, nên có hai số bằng nhau. Hai số trong cùng một danh sách thì khác nhau, nên $a_j = a_i + 21$ với $i$ và $j$ nào đó, và khi đó $j > i$. Trong các ngày $i + 1, \dots, j$ cô chơi $a_j - a_i = 21$ ván.
:::

::: solution exr:php-chain-space
Sắp các điểm theo $x$, và đọc các tọa độ $y$ của chúng. Đây là một dãy gồm $n^4 + 1 = n^2 \cdot n^2 + 1$ số khác nhau, nên theo @thm:erdos-szekeres với $r = s = n^2$, nó có một dãy con đơn điệu độ dài $n^2 + 1$. Giữ lại các điểm đó, vẫn sắp theo $x$, và đọc các tọa độ $z$ của chúng. Theo định lý với $r = s = n$, có một dãy con đơn điệu độ dài $n + 1$. Các điểm của nó có tọa độ $z$ đơn điệu, và tọa độ $y$ của chúng cũng đơn điệu, vì chúng là một phần của một dãy đơn điệu.
:::

::: solution exr:php-subsetsum-run
Thay `randomTwoDigit` bằng một hàm trả về mười số khác nhau từ 1 đến 100. Tổng của các tập con khác rỗng nằm giữa 1 và $91 + \dots + 100 = 955$, nên chứng minh nói rằng chương trình dừng trong vòng $956$ tập con. Trong một lần chạy 5000 tập ngẫu nhiên, nhiều nhất là 192 tập con, nên cận lại còn xa mới sát. Lý do giống như trong @fig:php-opening: tổng của các tập con dồn vào giữa khoảng, và phần lớn chúng lặp lại.
:::

::: solution exr:php-ellipse
Elip có các bán trục $\sqrt c$ và $\sqrt{c/5}$, nên diện tích của nó là $\pi c/\sqrt5$. Nó lồi và đối xứng qua gốc tọa độ, nên định lý áp dụng được khi $\pi c/\sqrt5 > 4$, tức là $c > 4\sqrt5/\pi \approx 2.85$. Thực ra điểm $(1, 0)$ nằm trong elip một khi $c > 1$. Với $c \le 1$ không có điểm lưới nào khác gốc tọa độ nằm trong nó, vì một điểm như vậy có $x^2 + 5y^2 \ge 1$. Định lý cho một câu trả lời đúng nhưng thô ở đây, vì elip không phải là hình dạng tốt nhất đối với các điểm lưới của nó.
:::

::: solution exr:php-imo2001-p4
Cộng $S(a)$ trên mọi $n!$ hoán vị. Với một vị trí $i$ cố định, mỗi giá trị $j$ đứng ở vị trí $i$ trong $(n - 1)!$ hoán vị, nên tổng của $a_i$ trên mọi hoán vị là $(n - 1)! (1 + 2 + \dots + n) = n! \cdot \frac{n + 1}{2}$. Vì $n$ lẻ, $\frac{n+1}{2}$ là một số nguyên, và
$$ \sum_a S(a) = \sum_{i=1}^n k_i \cdot n! \cdot \frac{n + 1}{2} \equiv 0 \pmod{n!} . $$
Bây giờ giả sử không có hai số nào trong $n!$ số $S(a)$ có cùng số dư theo môđun $n!$. Khi đó các số dư của chúng là $0, 1, \dots, n! - 1$ theo một thứ tự nào đó, và tổng của chúng có số dư bằng số dư của
$$ 0 + 1 + \dots + (n! - 1) = \frac{n!}{2} (n! - 1) \equiv -\frac{n!}{2} \equiv \frac{n!}{2} \pmod{n!} , $$
vì $n!$ chẵn. Nhưng $\frac{n!}{2}$ không chia hết cho $n!$, mâu thuẫn. Vậy có hai hoán vị $b \ne c$ có cùng số dư, và $n!$ chia hết $S(b) - S(c)$.
:::

::: solution exr:php-egz-product
Lấy $2mn - 1$ số nguyên. Chừng nào còn ít nhất $2n - 1$ số trong số chúng, lấy $n$ số có tổng chia hết cho $n$, và để chúng sang một bên. Trước nhóm thứ $k$, còn lại $2mn - 1 - (k - 1)n$ số nguyên, và số này ít nhất là $2n - 1$ với $k \le 2m - 1$. Vậy ta được $2m - 1$ nhóm rời nhau với các tổng $n b_1, \dots, n b_{2m-1}$. Theo định lý cho $m$, có $m$ trong các số $b_i$ có tổng là $mc$. $mn$ số nguyên của $m$ nhóm đó có tổng $n \cdot mc$, chia hết cho $mn$.
:::

::: solution exr:php-blichfeldt-k
Cắt $R$ theo các ô đơn vị và dời các mảnh vào ô $[0, 1) \times [0, 1)$, như trong chứng minh của @thm:php-blichfeldt. Với một điểm $z$ của ô, gọi $c(z)$ là số mảnh đã dời chứa $z$. Nếu $c(z) \le k$ với mọi $z$, thì tổng diện tích của các mảnh nhiều nhất bằng $k$ lần diện tích của ô, tức là nhiều nhất $k$. Tổng diện tích của chúng là diện tích của $R$, lớn hơn $k$. Vậy có một $z$ nằm trong $k + 1$ mảnh đã dời, từ các ô có góc dưới bên trái $u_0, \dots, u_k$, đều khác nhau. Các điểm $z + u_0, \dots, z + u_k$ nằm trong $R$, chúng khác nhau, và hai điểm bất kỳ khác nhau một điểm lưới $u_i - u_j$.
:::

::: solution exr:php-tangent
Viết bảy số dưới dạng $\tan t_1, \dots, \tan t_7$ với $t_i$ trong khoảng mở $\bigl(-\frac\pi2, \frac\pi2\bigr)$. Cắt khoảng này thành sáu khoảng độ dài $\frac\pi6$. Có hai trong bảy góc nằm trong cùng một khoảng, chẳng hạn $0 \le t_i - t_j \le \frac\pi6$. Đặt $x = \tan t_i$ và $y = \tan t_j$. Khi đó
$$ \tan(t_i - t_j) = \frac{x - y}{1 + xy} , $$
và mẫu số dương: $1 + xy = \cos(t_i - t_j)/(\cos t_i \cos t_j)$, và cả ba cosin đều dương. Vì $\tan$ tăng trên $\bigl[0, \frac\pi6\bigr]$, giá trị nằm giữa $\tan 0 = 0$ và $\tan \frac\pi6 = \frac{1}{\sqrt3}$.
:::

::: solution exr:php-board-n
Điền các ô theo thứ tự các số của chúng, và gọi $m$ là số đầu tiên sao cho sau khi ô của $m$ được điền, có một hàng hoặc một cột đầy. Giả sử đó là một hàng; với một cột, đổi chỗ các từ hàng và cột.

Nếu sau bước $m$ không có cột nào đầy, thì mỗi cột có một ô đã điền, trong hàng đầy, và một ô trống. Vậy mỗi cột có một ô đã điền kề một ô trống, ở trên hoặc ở dưới nó. Điều này cho $n$ cặp ô láng giềng trong $n$ cột khác nhau. Các ô đã điền của chúng chứa $n$ số khác nhau, nhiều nhất là $m$, nên số nhỏ nhất trong số đó nhiều nhất là $m - n + 1$. Ô láng giềng trống của nó chứa một số ít nhất là $m + 1$, và hiệu ít nhất là $n$.

Nếu sau bước $m$ cũng có một cột đầy, thì ô của $m$ đã hoàn tất cả hai, vì trước đó không có hàng hay cột nào đầy. Thay vào đó hãy xét sau bước $m - 1$. Không có hàng hay cột nào đầy. Mỗi cột khác cột của $m$ có một ô đã điền trong hàng của $m$, và cột của $m$ có $n - 1 \ge 1$ ô đã điền. Vậy mỗi cột có một ô đã điền và một ô trống, và cùng lập luận với $m - 1$ thay cho $m$ cho một hiệu ít nhất $m - (m - n) = n$.

Viết các số theo từng hàng cho hiệu lớn nhất đúng bằng $n$, nên không thể thay $n$ bằng $n + 1$.
:::

::: solution exr:php-dirichlet-minkowski
Miền là phần nằm giữa các đường thẳng $x = \pm(N + \frac12)$ của dải nằm giữa các đường thẳng $y = \alpha x \pm \frac1N$. Nó bị chặn, lồi vì là phần chung của hai dải, và đối xứng qua gốc tọa độ. Với mỗi $x$, các điểm của miền tạo thành một đoạn độ dài $\frac2N$, nên diện tích là $(2N + 1) \cdot \frac2N = 4 + \frac2N > 4$. Theo @thm:php-minkowski, nó chứa một điểm lưới $(q, p) \ne (0, 0)$, với $\lvert q \rvert \le N$ và $\lvert q\alpha - p \rvert < \frac1N$. Nếu $q = 0$, thì $\lvert p \rvert < \frac1N \le 1$ cho $p = 0$, điều đã bị loại trừ. Nếu $q < 0$, thay $(q, p)$ bằng $(-q, -p)$. Khi đó $1 \le q \le N$.
:::

::: solution exr:php-schur-factorial
Từ $m_r - 1 = r(m_{r-1} - 1) + 1$ ta được $u_r = r u_{r-1} + 1$, với $u_1 = 2$. Đặt $v_r = r! \sum_{k=0}^{r} \frac{1}{k!}$. Khi đó $v_1 = 2$, và
$$ v_r = r \cdot (r - 1)! \sum_{k=0}^{r-1} \frac{1}{k!} + \frac{r!}{r!} = r v_{r-1} + 1 , $$
nên $u_r = v_r$ với mọi $r$. Số $v_r$ là một số nguyên, và
$$ e \cdot r! - v_r = \sum_{k > r} \frac{r!}{k!} = \frac{1}{r + 1} + \frac{1}{(r + 1)(r + 2)} + \dots < \frac1{r+1} + \frac{1}{(r+1)^2} + \dots = \frac1r \le 1 . $$
Hiệu này dương, nên $v_r = \lfloor e \cdot r! \rfloor$ và $m_r = \lfloor e \cdot r! \rfloor + 1$. Với $r = 6$, giá trị này là $\lfloor 1957.2 \rfloor + 1 = 1958$.
:::

::: solution exr:php-egz-prime
Lấy các số dư theo môđun $p$ của $2p - 1$ số nguyên, và sắp chúng, $0 \le a_1 \le a_2 \le \dots \le a_{2p-1} < p$. Nếu $a_i = a_{i+p-1}$ với $i$ nào đó, thì có $p$ số dư bằng nhau, và tổng của chúng chia hết cho $p$. Nếu không, các hiệu $d_i = a_{i+p-1} - a_i$ với $i = 1, \dots, p - 1$ không chia hết cho $p$. Chọn một số nguyên từ mỗi cặp $(a_i, a_{i+p-1})$, cùng với $a_{2p-1}$: đó là $p$ số nguyên, và tổng của chúng là $a_1 + \dots + a_{p-1} + a_{2p-1}$ cộng với tổng của một số $d_i$ nào đó. Còn phải chứng tỏ rằng tổng của các tập con của $d_1, \dots, d_{p-1}$ nhận mọi $p$ số dư.

Cho $A$ là một tập các số dư theo môđun $p$, và $d \not\equiv 0$. Nếu $A + d = A$, thì $A$ chứa $a, a + d, a + 2d, \dots$ với mỗi phần tử $a$ của nó, và đó là tất cả $p$ số dư, vì $d$ có nghịch đảo theo môđun $p$. Vậy với $\lvert A \rvert < p$, tập $A \cup (A + d)$ có nhiều phần tử hơn $A$. Bắt đầu với $A_0 = \{0\}$ và đặt $A_i = A_{i-1} \cup (A_{i-1} + d_i)$, tập các tổng của các tập con của $d_1, \dots, d_i$. Mỗi bước thêm ít nhất một số dư cho đến khi đạt tới tất cả, nên $A_{p-1}$ chứa đủ $p$ số dư. Chọn tập con có tổng với số dư bằng số dư của $-(a_1 + \dots + a_{p-1} + a_{2p-1})$. Lấy $a_{i+p-1}$ với các $i$ trong tập con và $a_i$ với các chỉ số còn lại, cùng với $a_{2p-1}$, cho $p$ số nguyên có tổng chia hết cho $p$.
:::

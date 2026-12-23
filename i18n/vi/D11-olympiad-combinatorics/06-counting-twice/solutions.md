---
title: Lời giải
source: content/D11-olympiad-combinatorics/06-counting-twice/solutions.md
source_hash: "73559272"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dbc-twice
1. Đếm các cặp (học sinh, câu lạc bộ của học sinh đó). Theo học sinh có $30 \cdot 4 = 120$ cặp, và theo câu lạc bộ có $8c$ cặp, nên có $c = 15$ câu lạc bộ. Với 7 thành viên mỗi câu lạc bộ, $7c = 120$ không có nghiệm nguyên, nên điều này là không thể.
2. Phương trình thứ ba cho $r = \lambda (n - 1)/(k - 1) = 6/2 = 3$, và phương trình thứ nhất cho $m = nr/k = 21/3 = 7$. Mặt phẳng Fano có 7 đường và mỗi điểm nằm trên 3 đường trong số đó.
3. Đường theo hướng $(1, 1)$ là $\{(0, 0), (1, 1), (2, 2)\}$, và đường theo hướng $(1, 2)$ là $\{(0, 0), (1, 2), (2, 1)\}$. Cùng với hàng và cột của $(0, 0)$, có bốn đường đi qua nó, đúng giá trị $r = 4$ của @ex:dbc-grid.
:::

::: answer chk:dbc-pairs
1. Chín điểm có $\binom{9}{2} = 36$ cặp, và mỗi tập được chọn dùng 3 cặp trong số đó, nên $3m \le 36$ và $m \le 12$. 12 đường của @ex:dbc-grid đạt cận này.
2. Với $x = 0, 1, \dots, 7$, các giá trị là $21, 15, 11, 9, 9, 11, 15, 21$. Giá trị nhỏ nhất là $9 = 3^2$, tại $x = 3$ và $x = 4$.
3. Đọc các ô tô bóng của @fig:dbc-judges. Các cặp với $J_1$ đồng ý về 3, 4, 4 và 4 thí sinh, với $J_2$, $J_3$, $J_4$ và $J_5$. Các cặp $J_2 J_3$, $J_2 J_4$ và $J_2 J_5$ đồng ý về 3, 3 và 1. Các cặp $J_3 J_4$, $J_3 J_5$ và $J_4 J_5$ đồng ý về 2, 4 và 4. Tổng là $32$, và giá trị lớn nhất là $k = 4$.
:::

::: answer chk:dbc-weights
1. Hoán vị đồng nhất có 4 điểm bất động. Một hoán vị có đúng 3 điểm bất động sẽ phải giữ cố định cả số thứ tư, nên $p_4(3) = 0$. 6 phép chuyển vị có 2 điểm bất động. 8 chu trình độ dài 3 có 1 điểm. 9 hoán vị còn lại, gồm 3 tích của hai phép chuyển vị và 6 chu trình độ dài 4, không có điểm nào. Vậy các giá trị là $9, 8, 6, 0, 1$, với tổng 24, và $\sum_k k \, p_4(k) = 8 + 12 + 0 + 4 = 24 = 4!$.
2. $p_4(2) = \binom{4}{2} D_2 = 6 \cdot 1 = 6$, vì hoán vị không điểm bất động duy nhất của hai số là đổi chỗ chúng.
3. Một thứ tự vòng của $\{1, 2, 3\}$ theo $2! = 2$ cách, và một hoán vị bất kỳ của $\{4, 5, 6\}$ theo $3! = 6$ cách, nên có $12$ hoán vị.
:::

::: answer chk:dbc-graphs
1. Theo đỉnh giữa: mỗi đỉnh trong 8 đỉnh có $\binom{3}{2} = 3$ quả anh đào, nên có 24. Theo đầu mút: hai đỉnh của hình lập phương ở khoảng cách 2 khác nhau ở hai vị trí trong các từ của chúng, và chúng có 2 láng giềng chung, là hai từ khác mỗi đỉnh ở một trong hai vị trí đó. Mỗi đỉnh có 3 đỉnh ở khoảng cách 2, nên có $8 \cdot 3/2 = 12$ cặp như vậy, cho $12 \cdot 2 = 24$. Các cặp kề nhau và các cặp ở khoảng cách 3 không có láng giềng chung.
2. Theo đỉnh giữa, $5 \binom{2}{2} = 5$. Theo đầu mút, 5 cặp ở khoảng cách 2 dọc theo chu trình có mỗi cặp một láng giềng chung. 5 cặp còn lại kề nhau, và chúng không có láng giềng chung.
3. Cận là $\frac54 (1 + \sqrt{17}) \approx 6.4$, nên nhiều nhất 6 cạnh. Hai tam giác có một đỉnh chung có 5 đỉnh và 6 cạnh. Hai đỉnh bất kỳ có nhiều nhất một láng giềng chung, nên không có chu trình độ dài 4.
:::

::: answer chk:dbc-families
1. Tầng $k$ chứa $\binom{4}{k}$ tập, mỗi tập nằm trên $k! \, (4 - k)!$ xích, nên các tập của tầng nằm trên tổng cộng $\binom{4}{k} k! \, (4 - k)! = 4! = 24$ xích. Một tầng là một phản xích, và mỗi xích đi qua đúng một tập của nó.
2. Bắt đầu mỗi thứ tự tại 1, sáu thứ tự vòng là $1234$, $1243$, $1324$, $1342$, $1423$, $1432$. Cặp $\{1, 2\}$ là một cung của $1234$, $1243$, $1342$ và $1432$, nơi 1 và 2 nằm cạnh nhau trên vòng tròn. Đó là 4 thứ tự, và $2! \, 2! = 4$.
3. Ba tập $\{1, 2\}$, $\{1, 3\}$, $\{2, 3\}$ đôi một gặp nhau, và không phần tử nào nằm trong cả ba. Ở đây $n = 2k$, và họ có $\binom{3}{1} = 3$ tập, bằng kích thước của một hình sao.
:::

## Bài tập

::: solution exr:dbc-table
(a) Bảng là ma trận liên thuộc của một hệ với $n = 9$, $k = 3$ và $\lambda = 1$. Theo phương trình thứ ba của @prop:dbc-design, $r = \lambda (n - 1)/(k - 1) = 4$. Trực tiếp: cố định một cột $p$; mỗi cột trong 8 cột còn lại chung một hàng với $p$, và mỗi hàng có số 1 ở cột $p$ phục vụ 2 cột trong số đó, nên có $8/2 = 4$ hàng như vậy.

(b) Đánh số điểm $(x, y)$ là $3x + y$. Các hàng là các đường $\{0, 1, 2\}$, $\{3, 4, 5\}$, $\{6, 7, 8\}$ ($x$ cố định), $\{0, 3, 6\}$, $\{1, 4, 7\}$, $\{2, 5, 8\}$ ($y$ cố định), $\{0, 4, 8\}$, $\{1, 5, 6\}$, $\{2, 3, 7\}$ (hướng $(1, 1)$) và $\{0, 5, 7\}$, $\{1, 3, 8\}$, $\{2, 4, 6\}$ (hướng $(1, 2)$). Đặt một số 1 ở mỗi hàng tại ba điểm của nó. Phép thử `TestGrid` của examples/D11/doublecount dựng cùng bảng này và kiểm tra rằng mỗi cặp cột chung đúng một hàng.
:::

::: solution exr:dbc-sum-sizes
(a) Theo tập, $A$ cho $\lvert A \rvert$ cặp. Theo phần tử, $i$ nằm trong $2^{n-1}$ tập con, là $\{i\}$ hợp với một tập con bất kỳ của $n - 1$ phần tử còn lại. Vậy tổng là $n \, 2^{n-1}$.

(b) Đếm các cặp $(A, \{i, j\})$ với $i \ne j$ đều thuộc $A$. Theo tập, $A$ cho $\binom{\lvert A \rvert}{2}$. Theo cặp, mỗi cặp trong $\binom{n}{2}$ cặp nằm trong $2^{n-2}$ tập con. Với $n = 3$, kích thước của tám tập con là $0, 1, 1, 1, 2, 2, 2, 3$, với tổng $12 = 3 \cdot 4$, và các giá trị của $\binom{\lvert A \rvert}{2}$ cộng lại được $1 + 1 + 1 + 3 = 6 = 3 \cdot 2$.
:::

::: solution exr:dbc-k33
(a) Theo đỉnh giữa, 6 đỉnh bậc 3 cho $6 \cdot 3 = 18$ quả anh đào. Theo đầu mút, hai đỉnh cùng một phía có 3 đỉnh của phía kia làm láng giềng chung, và có $2 \binom{3}{2} = 6$ cặp như vậy, cho 18. Hai đỉnh ở hai phía khác nhau không có láng giềng chung.

(b) Hai đầu mút của một quả anh đào không kề nhau, vì đồ thị Petersen không có tam giác. Vậy 30 quả anh đào có đầu mút nằm trong 30 cặp không kề nhau. Không cặp nào là đầu mút của hai quả anh đào, vì điều đó sẽ tạo ra một chu trình độ dài 4. Vậy mỗi cặp trong 30 cặp là đầu mút của đúng một quả anh đào, và có đúng một láng giềng chung.
:::

::: solution exr:dbc-triangles
(a) Đếm các cặp (tam giác, cạnh của tam giác). Theo tam giác có $3T$ cặp. Một cạnh $uv$ nằm trong một tam giác cho mỗi láng giềng chung $w$ của $u$ và $v$, là tam giác $uvw$.

(b) Trong $K_4$, mỗi cạnh trong 6 cạnh có 2 láng giềng chung, nên tổng là 12, và $K_4$ có $T = 4$ tam giác. Trong đồ thị của @fig:dbc-cherries, các cạnh $01$, $12$, $23$ và $03$ có mỗi cạnh một láng giềng chung, cạnh $02$ có hai (1 và 3), và bốn cạnh còn lại không có. Tổng là 6, và đồ thị có hai tam giác $012$ và $023$.
:::

::: solution exr:dbc-judges-small
(a) Theo @prop:dbc-judges với $b = 3$ và $a = 4$, $k \ge 4 \cdot 2/6 = \frac43$, và $k$ là một số nguyên, nên $k \ge 2$.

(b) Cho bốn thí sinh các đánh giá (Đ, Đ, T), (Đ, T, Đ), (T, Đ, Đ) và (Đ, T, T) từ các giám khảo $J_1, J_2, J_3$, trong đó Đ là đạt và T là trượt. Cặp $J_1 J_2$ chỉ đồng ý về thí sinh thứ nhất, cặp $J_1 J_3$ chỉ về thí sinh thứ hai, và cặp $J_2 J_3$ về thí sinh thứ ba và thứ tư. Vậy $k = 2$.
:::

::: solution exr:dbc-chains-between
(a) Xích thêm 1 trước, rồi 2 và 3 theo một thứ tự nào đó, rồi 4 và 5 theo một thứ tự nào đó. Điều đó cho $1! \cdot 2! \cdot 2! = 4$ xích.

(b) Một xích tối đại là một thứ tự của $n$ phần tử. Nó đi qua $A$ và $B$ đúng khi các phần tử của $A$ đến trước, rồi các phần tử của $B \setminus A$, rồi phần còn lại. Ba khối có thể sắp theo $\lvert A \rvert!$, $(\lvert B \rvert - \lvert A \rvert)!$ và $(n - \lvert B \rvert)!$ cách.
:::

::: solution exr:dbc-cycles-four
Hoán vị đồng nhất có 4 chu trình. 6 phép chuyển vị có mỗi phép 3 chu trình. 8 chu trình độ dài 3 và 3 tích của hai phép chuyển vị có mỗi hoán vị 2 chu trình. 6 chu trình độ dài 4 có mỗi hoán vị 1 chu trình. Số hoán vị là $1 + 6 + 11 + 6 = 24$, và số chu trình là $4 + 18 + 22 + 6 = 50$. Cũng có $24 \bigl( 1 + \frac12 + \frac13 + \frac14 \bigr) = 24 + 12 + 8 + 6 = 50$.
:::

::: solution exr:dbc-second-moment
(a) Theo hoán vị, một hoán vị có $k$ điểm bất động cho $k(k - 1)$ cặp có thứ tự $(i, j)$ gồm hai điểm bất động khác nhau. Theo cặp, các hoán vị giữ cố định cả $i$ lẫn $j$ là $(n - 2)!$ hoán vị của các số còn lại, và có $n(n - 1)$ cặp có thứ tự. Vậy số đếm là $n(n - 1)(n - 2)! = n!$.

(b) $\sum_k k^2 p_n(k) = \sum_k k(k - 1) p_n(k) + \sum_k k \, p_n(k) = n! + n! = 2 \cdot n!$, theo (a) và @prop:dbc-fixed-points. Chia cho $n!$: $\mathbb{E}[X^2] = 2$ và $\mathbb{E}[X] = 1$, nên phương sai là $2 - 1 = 1$.
:::

::: solution exr:dbc-steiner
Ở đây $k = 3$ và $\lambda = 1$. Phương trình thứ ba của @prop:dbc-design cho $r = (n - 1)/2$, nên $n$ lẻ. Phương trình thứ hai cho $m = \binom{n}{2}/3 = n(n - 1)/6$, nên 3 chia hết $n(n - 1)$, và $n$ chia cho 3 dư 0 hoặc 1. Một số $n$ lẻ có số dư 0 hoặc 1 theo môđun 3 thì có số dư 3 hoặc 1 theo môđun 6. Mặt phẳng Fano có $n = 7$, và lưới của @ex:dbc-grid có $n = 9$.
:::

::: solution exr:dbc-inversions
Gọi $\sigma'$ là hoán vị liệt kê các giá trị của $\sigma$ theo thứ tự ngược lại, $\sigma'(i) = \sigma(n + 1 - i)$. Ánh xạ $\sigma \mapsto \sigma'$ là một song ánh, và nó là nghịch đảo của chính nó. Một cặp vị trí là nghịch thế của đúng một trong hai hoán vị $\sigma$ và $\sigma'$, nên $\operatorname{inv}(\sigma) + \operatorname{inv}(\sigma') = \binom{n}{2}$. Cộng lại trên mọi $\sigma$ thì mỗi hoán vị được đếm hai lần, nên $2 \sum_\sigma \operatorname{inv}(\sigma) = n! \binom{n}{2}$, và giá trị trung bình là $\frac12 \binom{n}{2} = n(n - 1)/4$.

Theo ngôn ngữ bảng: các hàng là các hoán vị, các cột là $\binom{n}{2}$ cặp $i < j$, và một ô chứa 1 khi cặp đó là một nghịch thế. Phép đổi chỗ các giá trị $\sigma(i)$ và $\sigma(j)$ cho thấy mỗi cột chứa $n!/2$ số 1.
:::

::: solution exr:dbc-mantel-sharp
(a) Theo @ex:dbc-mantel, $e \le n^2/4$. Với $n$ lẻ, $n^2/4$ không phải là số nguyên, và số nguyên lớn nhất nhỏ hơn nó là $(n^2 - 1)/4$.

(b) Chia các đỉnh thành hai phần có kích thước $\lfloor n/2 \rfloor$ và $\lceil n/2 \rceil$, và nối mỗi đỉnh của phần này với mỗi đỉnh của phần kia. Đồ thị là hai phía, nên nó không có tam giác, và nó có $\lfloor n/2 \rfloor \lceil n/2 \rceil = \lfloor n^2/4 \rfloor$ cạnh.

(c) Dấu bằng $e = n^2/4$ cần $\sum_v \deg(v)^2 = (\sum_v \deg(v))^2/n$. Theo @lem:dbc-convex, điều này chỉ xảy ra khi mọi bậc bằng nhau, nên mỗi bậc bằng $2e/n = n/2$.
:::

::: solution exr:dbc-ekr-star
(a) Mỗi tập của hình sao chứa 1, nên hai tập của hình sao gặp nhau. Các tập là $\{1\}$ hợp với một tập con $(k - 1)$ phần tử của $n - 1$ phần tử còn lại, nên có $\binom{n-1}{k-1}$ tập như vậy.

(b) Hai tập $k$ phần tử rời nhau sẽ cần $2k$ phần tử khác nhau, nhiều hơn $n$, nên hai tập $k$ phần tử bất kỳ đều gặp nhau. Có $\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}$ tập như vậy, và $\binom{n-1}{k} \ge 1$ vì $k \le n - 1$.

(c) Với $n = 2k$, hai tập $k$ phần tử rời nhau đúng khi tập này là phần bù của tập kia. Vậy mọi họ chứa một tập từ mỗi cặp (tập, phần bù) đều giao nhau, với $\frac12 \binom{2k}{k} = \binom{2k-1}{k-1}$ tập. Lấy hình sao của 1, và thay $\{1, \dots, k\}$ bằng phần bù $\{k + 1, \dots, 2k\}$ của nó. Với $k \ge 2$, không phần tử nào nằm trong mọi tập, nên họ không phải là một hình sao.
:::

::: solution exr:dbc-intersecting-all
Ghép mỗi tập con với phần bù của nó. Điều này chia $2^n$ tập con thành $2^{n-1}$ cặp. Một tập và phần bù của nó không gặp nhau, nên một họ giao nhau chứa nhiều nhất một tập của mỗi cặp. Họ mọi tập con chứa 1 là giao nhau và có $2^{n-1}$ tập.
:::

::: solution exr:dbc-tournament
Trong một bộ ba, ba trận đấu cho ba người chơi $0 + 1 + 2$ hoặc $1 + 1 + 1$ trận thắng bên trong bộ ba, vì các trận thắng cộng lại bằng 3 và các danh sách có thể là $(2, 1, 0)$ và $(1, 1, 1)$. Vậy một bộ ba không phải bộ ba vòng có đúng một người chơi thắng cả hai người kia. Đếm các cặp ($v$, bộ ba trong đó $v$ thắng cả hai người kia). Theo người chơi, $v$ là người chơi như vậy cho mỗi cặp người chơi mà nó thắng, nên số đếm là $\sum_v \binom{s_v}{2}$. Theo bộ ba, mỗi bộ ba không phải bộ ba vòng được đếm một lần, còn bộ ba vòng không được đếm. Vậy số bộ ba không phải bộ ba vòng là $\sum_v \binom{s_v}{2}$, và phần còn lại của $\binom{n}{3}$ bộ ba là bộ ba vòng.
:::

::: solution exr:dbc-random-judges
Cận là $k \ge a(b - 1)/(2b) = 20 \cdot 4/10 = 8$. Trong một lần chạy 10000 bảng ngẫu nhiên, giá trị nhỏ nhất của $k$ là 10 và giá trị trung bình khoảng $13.4$, nên các bảng ngẫu nhiên nằm khá xa trên cận. Các số của bạn phụ thuộc vào các lựa chọn ngẫu nhiên, nhưng chúng sẽ gần như vậy.

Mười cột có đúng hai đánh giá đạt trong năm giám khảo cho mỗi cặp giám khảo 4 lần đồng ý: 1 cột mà cả hai cùng cho đạt, và $\binom{3}{2} = 3$ cột mà cả hai cùng cho trượt. Hai bản sao của mười cột này tạo thành một bảng với $a = 20$ và $k = 8$, đạt cận. Trong bảng này mọi cột có $\binom{2}{2} + \binom{3}{2} = 4 = m^2$ cặp đồng ý, và mọi cặp giám khảo có cùng số lần đồng ý, nên cả hai bất đẳng thức của chứng minh đều là đẳng thức.
:::

::: solution exr:dbc-imo1989
Với mỗi điểm $P$ của $S$, chọn một đường tròn tâm $P$ đi qua ít nhất $k$ điểm của $S$. Đếm các bộ ba $(P, \{A, B\})$ trong đó $A \ne B$ là các điểm của $S$ nằm trên đường tròn đã chọn của $P$.

Theo tâm: mỗi $P$ cho ít nhất $\binom{k}{2}$ cặp, nên có ít nhất $n \binom{k}{2}$ bộ ba.

Theo cặp: nếu $A$ và $B$ nằm trên một đường tròn tâm $P$, thì $PA = PB$, và $P$ nằm trên đường trung trực của $AB$. Đường thẳng đó chứa nhiều nhất hai điểm của $S$, vì không có ba điểm nào của $S$ nằm trên một đường thẳng. Vậy mỗi cặp trong $\binom{n}{2}$ cặp cho nhiều nhất 2 bộ ba.

Gộp lại, $n \binom{k}{2} \le 2 \binom{n}{2}$, tức là $k(k - 1) \le 2(n - 1)$. Vậy $k^2 - k - 2(n - 1) \le 0$, và
$$ k \le \frac12 + \sqrt{\frac14 + 2n - 2} < \frac12 + \sqrt{2n} . $$
:::

::: solution exr:dbc-sperner
(a) Với $0 \le k \le n$, $\binom{n}{k} \le \binom{n}{\lfloor n/2 \rfloor}$. Vậy mỗi số hạng của @thm:dbc-lym ít nhất là $1/\binom{n}{\lfloor n/2 \rfloor}$, và $\lvert \mathcal{F} \rvert / \binom{n}{\lfloor n/2 \rfloor} \le 1$.

(b) Với $n$ chẵn, $\binom{n}{k} < \binom{n}{n/2}$ khi $k \ne n/2$. Nếu $\lvert \mathcal{F} \rvert = \binom{n}{n/2}$ và có một tập của $\mathcal{F}$ có kích thước khác $n/2$, số hạng của nó sẽ vượt quá $1/\binom{n}{n/2}$, và tổng sẽ vượt quá 1. Vậy mọi tập đều có kích thước $n/2$, và có $\binom{n}{n/2}$ tập như vậy, nên $\mathcal{F}$ là toàn bộ tầng đó.

(c) Tầng kích thước 1, $\{1\}, \{2\}, \{3\}$, và tầng kích thước 2, $\{1, 2\}, \{1, 3\}, \{2, 3\}$. Với $n$ lẻ, cả hai tầng giữa đều đạt cận.
:::

::: solution exr:dbc-balanced
Các giá trị $\binom{x}{2}$ với các số nguyên thỏa $\binom{x}{2} - \binom{x - 1}{2} = x - 1$. Nếu $x_i \ge x_j + 2$, phép thay thế làm tổng thay đổi một lượng
$$ \Bigl( \binom{x_i - 1}{2} - \binom{x_i}{2} \Bigr) + \Bigl( \binom{x_j + 1}{2} - \binom{x_j}{2} \Bigr) = -(x_i - 1) + x_j = -(x_i - x_j - 1) < 0 . $$
Nó giữ nguyên tổng $s$, và nó giảm $\sum x_i^2$ đi $2(x_i - x_j - 1) > 0$, một số nguyên dương. Vậy các phép thay thế không thể kéo dài mãi, và chúng dừng tại các số nguyên khác nhau nhiều nhất 1, với một giá trị của $\sum \binom{x_i}{2}$ nhỏ hơn hoặc bằng. Các số nguyên có tổng $qn + r$ và khác nhau nhiều nhất 1 là $n - r$ bản sao của $q$ và $r$ bản sao của $q + 1$, và chúng cho vế phải.

Trong @ex:dbc-overlap, $s = 35 = 3 \cdot 10 + 5$, nên $\sum \binom{x_p}{2} \ge 5 \binom{3}{2} + 5 \binom{4}{2} = 15 + 30 = 45$. Vì $45 > 42$, khẳng định lại được suy ra, với nhiều khoảng trống hơn.
:::

::: solution exr:dbc-bipartite-c4
Gọi hai phần là $L$ và $R$, mỗi phần $n$ đỉnh, và gọi $e$ là số cạnh. Đếm các quả anh đào có đỉnh giữa trong $R$. Đầu mút của chúng nằm trong $L$, và mỗi cặp đỉnh của $L$ là đầu mút của nhiều nhất một quả trong số đó, nên $\sum_{v \in R} \binom{\deg(v)}{2} \le \binom{n}{2}$. Các bậc trong $R$ cộng lại bằng $e$, với trung bình $d = e/n$. Theo @lem:dbc-convex, $n \binom{d}{2} \le \binom{n}{2}$, tức là $d^2 - d - (n - 1) \le 0$. Vậy $d \le \frac12 (1 + \sqrt{4n - 3})$, và $e = nd \le \frac{n}{2} (1 + \sqrt{4n - 3})$.

Với mặt phẳng Fano, $n = 7$ cho $\frac72 (1 + 5) = 21$. Đồ thị liên thuộc có 21 cạnh, mỗi cạnh ứng với một số 1 của bảng. Hai đường gặp nhau tại một điểm, nên hai đỉnh ở phía các đường có một láng giềng chung, và đồ thị không có chu trình độ dài 4.
:::

::: solution exr:dbc-max-cyclic
Các số $s_v$ cộng lại bằng $\binom{n}{2} = nm$, vì mỗi trận cho một trận thắng, nên trung bình của chúng là $m$. Theo @lem:dbc-convex, $\sum_v \binom{s_v}{2} \ge n \binom{m}{2}$. Vậy số bộ ba vòng nhiều nhất là
$$ \binom{2m+1}{3} - (2m + 1) \frac{m (m - 1)}{2} = \frac{(2m + 1) m}{6} \bigl( 2(2m - 1) - 3(m - 1) \bigr) = \frac{(2m + 1) m (m + 1)}{6} = \frac{n (n^2 - 1)}{24} . $$
Với $n = 5$, giá trị này là 5. Xếp các người chơi $0, \dots, 4$ quanh một vòng tròn, và cho mỗi người chơi thắng hai người kế tiếp. Mỗi $s_v = 2$, nên phép đếm cho $10 - 5 \binom{2}{2} = 5$ bộ ba vòng.
:::

::: solution exr:dbc-unit-distances
Lập một đồ thị trên $n$ điểm, với một cạnh giữa hai điểm ở khoảng cách 1. Hai điểm khác nhau $u$ và $w$ có nhiều nhất hai láng giềng chung, vì một láng giềng chung nằm trên đường tròn bán kính 1 quanh $u$ và trên đường tròn bán kính 1 quanh $w$. Vậy vế phải của @eq:dbc-cherries nhiều nhất là $2 \binom{n}{2}$. Với bậc trung bình $d = 2e/n$, @lem:dbc-convex cho $n \binom{d}{2} \le 2 \binom{n}{2}$, tức là $d^2 - d - 2(n - 1) \le 0$. Vậy $d \le \frac12 (1 + \sqrt{8n - 7})$, và $e = nd/2$ cho cận.
:::

::: solution exr:dbc-kst
Gọi $e$ là số cạnh và $d = 2e/n$ là bậc trung bình. Đếm các cặp $(v, T)$ trong đó $T$ là một tập gồm $t$ láng giềng của $v$.

Theo tập: các đỉnh $v$ với $T \subseteq N(v)$ là các láng giềng chung của $T$, và chúng nằm ngoài $T$. Có nhiều nhất $t - 1$ đỉnh như vậy, nếu không chúng sẽ tạo với $T$ một $K_{t,t}$. Vậy số đếm nhiều nhất là $(t - 1) \binom{n}{t} \le (t - 1) \frac{n^t}{t!}$.

Theo đỉnh: số đếm là $\sum_v \binom{\deg(v)}{t}$. Đặt $h(x) = \max(x - t + 1, 0)^t$. Với một số nguyên $x \ge t - 1$, mỗi thừa số trong $t$ thừa số của $x (x - 1) \cdots (x - t + 1)$ ít nhất là $x - t + 1$, nên $\binom{x}{t} \ge h(x)/t!$; với một số nguyên $x < t - 1$, cả hai vế đều bằng 0. Hàm $h$ lồi, vì nó là hàm lồi tăng $y \mapsto y^t$ trên $y \ge 0$ áp dụng cho hàm lồi $\max(x - t + 1, 0)$. Theo bất đẳng thức Jensen, $\sum_v h(\deg(v)) \ge n \, h(d)$. Vậy số đếm ít nhất là $n \, h(d)/t!$.

Gộp lại, $n \, h(d) \le (t - 1) n^t$. Nếu $d < t - 1$, thì $e < \frac12 (t - 1) n$, và cận đúng. Nếu không, $(d - t + 1)^t \le (t - 1) n^{t-1}$, nên
$$ d \le (t - 1)^{1/t} n^{1 - 1/t} + (t - 1) , $$
và $e = nd/2$ cho cận. Với $t = 2$, cận đọc là $e \le \frac12 n^{3/2} + \frac12 n$, yếu hơn một chút so với @prop:dbc-no-c4.
:::

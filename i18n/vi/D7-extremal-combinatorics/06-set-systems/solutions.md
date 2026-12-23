---
title: "Lời giải"
source: content/D7-extremal-combinatorics/06-set-systems/solutions.md
source_hash: "cd111d88"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sset-opening
1. Có 32 tập con, và các tầng có $1, 5, 10, 10, 5, 1$ thành viên.
2. Số này là $j! \, (5-j)!$, tức là $120, 24, 12, 12, 24, 120$ với $j = 0, \dots, 5$. Nó nhỏ nhất với $j = 2$ và $j = 3$. Vậy một họ không có quan hệ bao hàm có không quá $120/12 = 10$ thành viên.
3. Có. Một họ gồm 3 cặp lấy một cặp từ mỗi đôi trong ba đôi, nên có 8 họ. Bốn họ trong số đó là hình sao, mỗi phần tử cho một họ, và bốn họ là tam giác, mỗi cách chọn ba phần tử cho một họ.
:::

::: answer chk:sset-sperner
1. Không tập nào ngoài $\emptyset$, vì $\emptyset$ là tập con của mọi tập. Số hạng của $\emptyset$ trong bất đẳng thức LYM là $1/\binom{n}{0} = 1$, nên không còn chỗ cho số hạng nào khác.
2. Kích thước lớn nhất là $\binom{7}{3} = 35$. Có hai họ như vậy, là tầng các tập 3 phần tử và tầng các tập 4 phần tử.
3. Năm cặp cho $\frac{5}{15} = \frac{1}{3}$. Vậy với $x$ bộ ba, ta cần $\frac{x}{20} \le \frac{2}{3}$, và $x \le 13$.
:::

::: answer chk:sset-symmetric-chains
1. Có $\binom{6}{3} = 20$ xích. Theo @eq:sset-chain-lengths, có 1, 5, 9, 5 xích lần lượt gồm 7, 5, 3, 1 thành viên. Tổng là $7 + 25 + 27 + 5 = 64$.
2. Tập $A_{n-r} \cup \{x\}$ có $n - r + 1$ phần tử. Một xích đối xứng ứng với $n + 1$ mà kết thúc ở kích thước này phải bắt đầu ở kích thước $r$. Dãy thứ nhất bắt đầu ở đó, còn dãy thứ hai bắt đầu ở kích thước $r + 1$.
3. Với không quá $\binom{n}{\lfloor n/2 \rfloor}$ cách chọn. Nếu $S$ là tập các chỉ số mang dấu cộng, thì tổng là $2 v_S - v_{[n]}$. Tổng này nằm trong một khoảng mở có độ dài 2 khi và chỉ khi $v_S$ nằm trong một khoảng mở nhất định có độ dài 1. Bây giờ dùng @thm:sset-littlewood-offord với $d = 1$.
:::

::: answer chk:sset-intersecting
1. Năm, đó là các hình sao. Đây là trường hợp đẳng thức trong @thm:sset-ekr với $n = 5 > 4 = 2k$, khi cận là $\binom{4}{1} = 4$.
2. Nó là một cung trong $3! \cdot 5! = 720$ thứ tự vòng trong số $7! = 5040$ thứ tự vòng. Vậy $\lvert \mathcal{F} \rvert \le 3 \cdot 5040 / 720 = 21$.
3. Tập $\{2\}$ trở thành $\{1\}$. Tập $\{1, 3\}$ không đổi vì nó không chứa 2. Tập $\{2, 3\}$ không đổi vì $\{1, 3\}$ đã thuộc họ.
:::

::: answer chk:sset-hilton-milner
1. Cận là $(n - 1) - (n - 3) + 1 = 3$ với mọi $n > 4$. Đây là tam giác.
2. Trong Trường hợp 2. Ở đó ta muốn thêm mọi tập $k$ phần tử chứa $x$ và $y$. Nếu thiếu một tập trong số đó, thì họ không có kích thước lớn nhất.
3. Ta có $\lvert \mathcal{F}_0 \rvert = \binom{7}{2} = 21$, và $\lvert \mathcal{F}_1 \rvert = 1 + 4 \cdot 5 = 21$. Ở đây $n = (t+1)(k-t+1) = 9$, là số $n$ nhỏ nhất mà $\mathcal{F}_0$ là tốt nhất.
:::

::: answer chk:sset-shadows
1. Phần tử lớn nhất mà tại đó hai tập khác nhau là 5, và nó nằm trong $\{2, 5, 7\}$. Vậy $\{3, 4, 7\}$ đứng trước.
2. Ta có $23 = \binom{6}{3} + \binom{3}{2} = 20 + 3$, nên $\partial_3(23) = \binom{6}{2} + \binom{3}{1} = 18$.
3. Có 23 bộ ba đứng trước nó, nên $b_3 = 7$, $b_2 = 4$ và $b_1 = 1$. Bộ ba đó là $\{1, 4, 7\}$.
:::

::: answer chk:sset-kruskal-katona
1. Ta có $12 = \binom{5}{3} + \binom{2}{2} + \binom{1}{1}$, nên đồ thị có ít nhất $10 + 2 + 1 = 13$ cạnh.
2. Sáu bộ ba đầu tiên là $123, 124, 134, 234, 125, 135$. Lấy $124, 134, 234, 125, 135, 235$. Bóng của mỗi họ trong hai họ này gồm mọi cặp trong $[5]$ trừ $45$. Trong họ thứ nhất, phần tử 1 nằm trong 5 bộ ba. Trong họ thứ hai, không phần tử nào nằm trong nhiều hơn 4 bộ ba.
3. Trong Trường hợp 2. Phép quy nạp theo $m$ cần điều kiện $\mathcal{F}_0$ có ít hơn $m$ thành viên.
:::

::: answer chk:sset-traces
1. Nó tách hoàn toàn $\emptyset$, $\{1\}$, $\{2\}$ và $\{3\}$. Một tập gồm hai phần tử $x < y$ không bị tách hoàn toàn, vì không thành viên nào chứa $y$ mà không chứa $x$. Vậy có 4 tập bị tách hoàn toàn, bằng số thành viên.
2. Cần $1 + 10 + 45 + 1 = 57$ tập con.
3. Cận là $3 \log_2 6 \approx 7.75$, nên có không quá 7 cạnh. Bỏ hai đỉnh kề nhau khỏi hình lập phương 3 chiều. Như vậy ta bỏ $3 + 3 - 1 = 5$ trong số 12 cạnh, và còn lại 7 cạnh.
:::

::: answer chk:sset-computing
1. Khối là $1, 2$. Ta bỏ khối này, thêm 3, và thêm số nguyên dương nhỏ nhất. Kết quả là $\{1, 3, 5, 6\}$.
2. Tập kế tiếp chỉ phụ thuộc vào chính tập đang xét. Nhưng một từ 64 bit chỉ chứa được hữu hạn phần tử (gói này cho phép các phần tử đến 63), nên danh sách phải dừng trước khi có một phần tử quá lớn.
3. Có 7 cách chọn phần tử chung của mọi thành viên trừ một thành viên, và $\binom{6}{3} = 20$ cách chọn $K$ trong các phần tử còn lại. Họ xác định cả hai lựa chọn này.
:::

## Bài tập

::: solution exr:sset-two-sizes
Các kích thước 0 và 4 không thể có, vì $\emptyset$ và $[4]$ so sánh được với mọi tập.

Kích thước 1 và 2: nếu có $i \ge 1$ tập một phần tử, thì các cặp phải nằm trong $4 - i$ phần tử còn lại. Với $i = 1$ và $i = 2$, ta được không quá $1 + 3$ và $2 + 1$ thành viên, còn với $i \ge 3$ thì không có cặp nào. Vậy số lớn nhất là 4, chẳng hạn với $\{1\}, 23, 24, 34$. Kích thước 2 và 3: lấy phần bù trong $[4]$. Phép này bảo toàn tính chất Sperner và đổi chỗ các kích thước 1 và 3. Vậy số lớn nhất lại là 4, chẳng hạn với $234, 12, 13, 14$. Kích thước 1 và 3: mỗi tập một phần tử $\{x\}$ chỉ cho phép bộ ba không chứa $x$. Vậy có một tập một phần tử và một bộ ba, và số lớn nhất là 2.

Vậy 4 đạt được với các kích thước 1, 2 và với các kích thước 2, 3.
:::

::: solution exr:sset-chains-by-hand
1. Có 6 phân tích. Ba tập một phần tử và ba cặp tạo thành một chu trình $1, 12, 2, 23, 3, 13$ của các quan hệ bao hàm. Một phân tích ghép mỗi tập một phần tử với một cặp, và một trong ba đôi được ghép này được kéo dài bằng $\emptyset$ và $[3]$. Chu trình có hai cách ghép, là $1 \subset 12, \; 2 \subset 23, \; 3 \subset 13$ và $1 \subset 13, \; 2 \subset 12, \; 3 \subset 23$. Với mỗi cách ghép có 3 cách chọn xích dài. Vậy ta được $2 \cdot 3 = 6$.
2. Theo @eq:sset-chain-lengths, có 1 xích gồm 6 thành viên, $5 - 1 = 4$ xích gồm 4 thành viên và $10 - 5 = 5$ xích gồm 2 thành viên. Tổng là $6 + 16 + 10 = 32$.
3. Tập $\{5\}$ là $\emptyset \cup \{5\}$. Vậy ta cần dãy thứ hai cho xích $\emptyset \subset 1 \subset 12 \subset 123 \subset 1234$. Dãy đó là $5 \subset 15 \subset 125 \subset 1235$.
:::

::: solution exr:sset-ten-triples
1. Danh sách là $123, 124, 134, 234, 125, 135, 235, 145, 245, 345$. Các số là 7, 11, 13, 14, 19, 21, 22, 25, 26, 28.
2. Theo @eq:sset-place, có $\binom{6}{3} + \binom{3}{2} + \binom{1}{1} = 20 + 3 + 1 = 24$ bộ ba đứng trước nó. Vậy nó có vị trí 25.
3. Có 49 bộ ba đứng trước nó, và $49 = \binom{7}{3} + \binom{5}{2} + \binom{4}{1} = 35 + 10 + 4$. Vậy bộ ba đó là $\{5, 6, 8\}$.
:::

::: solution exr:sset-cascade-hundred
Ta có $\binom{8}{4} = 70$ và $\binom{9}{4} = 126$, nên $a_4 = 8$, và còn lại 30. Ta có $\binom{6}{3} = 20$ và $\binom{7}{3} = 35$, nên $a_3 = 6$, và còn lại 10. Vì $\binom{5}{2} = 10$, ta có $a_2 = 5$, và không còn lại gì. Vậy
$$ 100 = \binom{8}{4} + \binom{6}{3} + \binom{5}{2} , \qquad \partial_4(100) = \binom{8}{3} + \binom{6}{2} + \binom{5}{1} = 56 + 15 + 5 = 76 . $$
Bóng nhỏ nhất có 76 bộ ba. Tập ở vị trí 101 có $b_4 = 9$, $b_3 = 7$, $b_2 = 6$ và $b_1 = 1$, nên nó là $\{1, 6, 7, 9\}$.
:::

::: solution exr:sset-lym-equality
Theo @thm:sset-lym, mỗi xích tối đại chứa một thành viên. Nói riêng, $\mathcal{F}$ khác rỗng. Gọi $k$ là kích thước lớn nhất của một thành viên.

Giả sử có một tập $k$ phần tử không thuộc $\mathcal{F}$. Như trong chứng minh của @thm:sset-sperner, có các tập $k$ phần tử $A \in \mathcal{F}$ và $B \notin \mathcal{F}$ khác nhau bởi một phép đổi. Khi đó $D = A \cap B$ có $k - 1$ phần tử. Lấy một xích tối đại đi qua $D$ và $B$. Nó chứa một thành viên $F$. Kích thước của $F$ không quá $k$, và $F \ne B$. Vậy $F \subseteq D \subset A$. Đây là một quan hệ bao hàm giữa hai thành viên, một mâu thuẫn.

Vậy mọi tập $k$ phần tử đều thuộc $\mathcal{F}$. Một tập có ít hơn $k$ phần tử là tập con của một tập $k$ phần tử, nên nó không thuộc $\mathcal{F}$.
:::

::: solution exr:sset-divisors
1. Cho mỗi ước của $N$ ứng với tập các ước nguyên tố của nó. Đây là một song ánh từ các ước đến các tập con của một tập có $n$ phần tử. Hơn nữa, $c$ là ước của $d$ khi và chỉ khi tập của $c$ là tập con của tập của $d$. Theo @thm:sset-sperner, kích thước lớn nhất là $\binom{n}{\lfloor n/2 \rfloor}$.
2. Sáu xích là
$$ \begin{aligned} & 1, 2, 4, 8, 24, 72, 360; & & 5, 10, 20, 40, 120; & & 3, 6, 12, 36, 180; \\ & 15, 30, 60; & & 9, 18, 90; & & 45 . \end{aligned} $$
Chúng có $7 + 5 + 5 + 3 + 3 + 1 = 24$ thành viên, nên chúng chứa mỗi ước đúng một lần. Một tập tự do có không quá một thành viên trong mỗi xích, nên có không quá 6 thành viên. Các ước có đúng ba thừa số nguyên tố, tính cả bội, là $8, 12, 18, 20, 30, 45$. Trong hai số khác nhau, nếu một số là ước của số kia, thì nó có ít thừa số nguyên tố hơn. Vậy 6 số này tạo thành một tập tự do, và kích thước lớn nhất là 6.
:::

::: solution exr:sset-half
Hai tập $k$ phần tử trong $[2k]$ rời nhau khi và chỉ khi chúng là phần bù của nhau. Vậy $\binom{2k}{k}$ tập tạo thành $\frac{1}{2} \binom{2k}{k} = \binom{2k-1}{k-1}$ đôi phần bù, và một họ các tập $k$ phần tử là giao nhau khi và chỉ khi nó chứa không quá một tập của mỗi đôi. Một họ có kích thước lớn nhất chứa đúng một tập của mỗi đôi. Có hai lựa chọn độc lập cho mỗi đôi, nên có $2^{\binom{2k-1}{k-1}}$ họ.

Các hình sao của $2k$ phần tử là khác nhau, nên $2k$ họ trong số đó là hình sao. Với $k = 2$, ta được $2^3 = 8$ họ, trong đó có 4 hình sao, và với $k = 3$, ta được $2^{10} = 1024$ họ, trong đó có 6 hình sao, như trong bảng.
:::

::: solution exr:sset-any-size
1. Có $2^n$ tập con, và chúng tạo thành $2^{n-1}$ đôi phần bù. Hai phần bù của nhau thì rời nhau, nên $\mathcal{F}$ chứa không quá một tập của mỗi đôi.
2. Giả sử cả $A$ và $B = [n] \setminus A$ đều không thuộc $\mathcal{F}$. Trước hết cho cả hai khác rỗng. Vì không thể thêm $A$, có một thành viên $C$ với $C \cap A = \emptyset$, nên $C \subseteq B$. Tương tự, có một thành viên $D \subseteq A$. Khi đó $C \cap D = \emptyset$, một mâu thuẫn. Bây giờ cho $A = \emptyset$ và $B = [n]$. Tập $[n]$ có giao khác rỗng với mọi tập khác rỗng, nên có thể thêm nó, một mâu thuẫn. Vậy $\mathcal{F}$ chứa một tập của mỗi đôi.
3. Tam giác $12, 13, 23$ có 3 thành viên. Một cặp $\{x, y\}$ không thuộc tam giác có không quá một phần tử trong $\{1, 2, 3\}$, và nó rời với cặp của tam giác không chứa phần tử này. Vậy không thể thêm cặp nào. Nhưng hình sao có 4 thành viên. Chứng minh của phần 2 không dùng được vì phần bù của một tập 2 phần tử trong $[5]$ không phải là một tập 2 phần tử.
:::

::: solution exr:sset-two-families
1. Nếu $A \in \mathcal{A}$, thì $[n] \setminus A \notin \mathcal{B}$, vì hai tập này rời nhau. Vậy $\lvert \mathcal{A} \rvert$ phần bù của các thành viên của $\mathcal{A}$ không thuộc $\mathcal{B}$. Điều này cho $\lvert \mathcal{A} \rvert + \lvert \mathcal{B} \rvert \le 2^n$. Tích của hai số không âm không quá bình phương của nửa tổng của chúng, nên tích này không quá $(2^{n-1})^2 = 4^{n-1}$.
2. Giả sử $\lvert \mathcal{A} \rvert \ge \binom{n-1}{k-1}$. Ta chứng minh rằng $\lvert \mathcal{B} \rvert \le \binom{n-1}{k-1}$, và như vậy là đủ. Phần bù của các thành viên của $\mathcal{A}$ cho ít nhất $\binom{n-1}{n-k}$ tập có kích thước $n - k$. Ta lấy bóng $n - 2k$ lần. Theo @cor:sset-lovasz-form với $x = n - 1$, có ít nhất $\binom{n-1}{k}$ tập kích thước $k$ nằm trong phần bù của một thành viên của $\mathcal{A}$. Không tập nào trong số đó thuộc $\mathcal{B}$. Vậy $\lvert \mathcal{B} \rvert \le \binom{n}{k} - \binom{n-1}{k} = \binom{n-1}{k-1}$.
:::

::: solution exr:sset-seven-pairs
1. Một đồ thị trên 4 đỉnh có không quá 6 cạnh, nên 7 cạnh cần 5 đỉnh, và 5 đỉnh là đủ. Biểu diễn thác là $7 = \binom{4}{2} + \binom{1}{1}$, nên $\partial_2(7) = 4 + 1 = 5$.
2. Đây là các đồ thị có 7 cạnh trên 5 đỉnh. Không đỉnh nào có thể cô lập, vì 4 đỉnh không đủ chỗ cho 7 cạnh. Phần bù trong $K_5$ có 3 cạnh. Một đồ thị có 3 cạnh trên 5 đỉnh là một tam giác, một hình sao 3 cạnh, một đường đi 3 cạnh, hoặc một đường đi 2 cạnh cùng một cạnh rời. Vậy có 4 đồ thị.
3. Các tam giác tạo thành một họ các bộ ba, và bóng của họ này là một tập các cạnh. Vì $\partial_3(5) = 8 > 7$, có không quá 4 tam giác. Đồ thị $K_4$ thêm một cạnh có 4 tam giác và 7 cạnh.
:::

::: solution exr:sset-cube-equality
Lấy một hướng $x \in [n]$. Gọi $a \ge b$ là số thành viên của $\mathcal{A}$ ở hai phía, một phía không chứa $x$ và phía kia chứa $x$, hoặc ngược lại. Chứng minh của @thm:sset-edge-isoperimetry dùng được cho mỗi hướng, nên từ đẳng thức ta có $g(b) = 0$. Hàm $g$ lõm ngặt giữa 0 và $a$, nên nó dương giữa hai điểm này. Vậy $b = 0$ hoặc $b = a$.

Nếu $b = a$, đẳng thức còn cho biết có $b$ cạnh theo hướng $x$. Vậy mỗi thành viên ở một phía có đỉnh kề ở phía kia cũng thuộc $\mathcal{A}$.

Gọi $Z$ là tập các hướng với $b = a$. Với $x \notin Z$, mọi thành viên đều chứa $x$, hoặc không thành viên nào chứa $x$. Với $x \in Z$, ta có thể thêm hoặc bỏ $x$ trong mỗi thành viên mà vẫn ở trong $\mathcal{A}$. Gọi $B$ là tập các phần tử $x \notin Z$ thuộc mọi thành viên, và đặt $C = B \cup Z$. Mỗi thành viên $A$ thỏa mãn $B \subseteq A \subseteq C$. Từ một thành viên, ta đi đến được mọi tập nằm giữa $B$ và $C$ bằng những thay đổi ở các phần tử của $Z$.
:::

::: solution exr:sset-shatters-nothing
1. Một họ tách hoàn toàn $\{x\}$ khi và chỉ khi có một thành viên chứa $x$ và có một thành viên thì không. Nếu hai thành viên khác nhau, thì chúng khác nhau ở một phần tử $x$ nào đó, và $\{x\}$ bị tách hoàn toàn. Vậy các họ cần tìm là họ rỗng và các họ có một thành viên. Điều này phù hợp với @eq:sset-sauer khi $d = 1$.
2. Một tập con khác rỗng mà một khoảng cắt ra gồm các điểm liên tiếp. Nó được xác định bởi điểm đầu và điểm cuối của nó, nên có $n + \binom{n}{2}$ tập như vậy. Tính cả tập rỗng, số này là $1 + n + \binom{n}{2}$. Với ba điểm, một khoảng chứa hai điểm ngoài cùng thì chứa điểm ở giữa, nên không có tập 3 điểm nào bị tách hoàn toàn. Số này bằng tổng trong @eq:sset-sauer với $d = 3$. Vậy họ ứng với các khoảng có kích thước lớn nhất có thể.
:::

::: solution exr:sset-no-long-chain
1. Các thành viên trên một xích tối đại được sắp thứ tự theo quan hệ bao hàm, nên có không quá $k$ thành viên như vậy. Ta đếm các cặp gồm một xích tối đại và một thành viên trên xích đó, và được $\sum_{F} \lvert F \rvert! \, (n - \lvert F \rvert)! \le k \cdot n!$. Ta chia cho $n!$.
2. Gọi $M_1 \ge M_2 \ge \dots \ge M_{n+1}$ là các hệ số nhị thức $\binom{n}{i}$ theo thứ tự giảm dần, và gọi $x_i$ là số thành viên trong tầng có kích thước $M_i$. Vậy $0 \le x_i \le M_i$ và $\sum_i x_i / M_i \le k$. Khi đó
$$ \sum_{i} x_i - \sum_{i \le k} M_i = \sum_{i > k} x_i - \sum_{i \le k} (M_i - x_i) \le M_k \left( \sum_{i > k} \frac{x_i}{M_i} - \sum_{i \le k} \frac{M_i - x_i}{M_i} \right) = M_k \left( \sum_i \frac{x_i}{M_i} - k \right) \le 0 . $$
Ở đây ta đã dùng $M_i \le M_k$ với $i > k$ và $M_i \ge M_k$ với $i \le k$. Hợp của $k$ tầng lớn nhất có kích thước này, và một xích gồm các tập khác nhau có không quá một thành viên trong mỗi tầng.
3. Gọi $\mathcal{F}$ là họ các tập $S$ có tổng nằm trong $[a, a + k)$. Nếu $F_0 \subset F_1 \subset \dots \subset F_k$ là các thành viên khác nhau, thì mỗi bước cộng thêm ít nhất 1 vào tổng. Vậy các tổng của $F_0$ và $F_k$ chênh nhau ít nhất $k$, và chúng không cùng nằm trong khoảng này. Bây giờ dùng phần 2.
:::

::: solution exr:sset-lovasz-steps
1. Ta dùng quy nạp theo $j$. Với $j = 1$, đây là @cor:sset-lovasz-form. Cho $j \ge 2$ và đặt $r = k - j + 1 \ge 1$. Theo giả thiết quy nạp, $\lvert \partial^{j-1} \mathcal{F} \rvert \ge \binom{x}{r}$, và họ này có $\binom{y}{r}$ thành viên với một $y \ge x \ge r$ nào đó. Bóng của họ này là $\partial^j \mathcal{F}$, và bóng có ít nhất $\binom{y}{r-1} \ge \binom{x}{r-1} = \binom{x}{k-j}$ thành viên.
2. Với $r = 2$, không có gì phải chứng minh. Cho $r \ge 3$, và giả sử có nhiều hơn $\binom{x}{r}$ đồ thị con đầy đủ có $r$ đỉnh. Vì $x \ge r$, số các đồ thị con này là $\binom{y}{r}$ với $y > x$. Theo phần 1 với $j = r - 2$, có ít nhất $\binom{y}{2} > \binom{x}{2}$ cặp nằm trong một trong các đồ thị con đó. Tất cả các cặp này là cạnh, một mâu thuẫn.
3. Từ $\binom{x}{2} = 100$, ta được $x = \frac{1}{2}(1 + \sqrt{801}) \approx 14.651$, và $\binom{x}{3} \approx 421.7$. Vậy có không quá 421 tam giác. Để có cận chính xác, viết 100 cạnh thành $\binom{14}{2} + \binom{9}{1}$. Số $m = \binom{14}{3} + \binom{9}{2} = 364 + 36 = 400$ có $\partial_3(m) = 91 + 9 = 100$. Số kế tiếp là $401 = \binom{14}{3} + \binom{9}{2} + \binom{1}{1}$, và $\partial_3(401) = 101$. Vậy một đồ thị có 100 cạnh có không quá 400 tam giác.
:::

::: solution exr:sset-ekr-ratio
1. Đặt $c_j = \binom{n-k-j}{k-j}$. Theo quy tắc Pascal, ta có $c_j = \binom{n-k-j-1}{k-j} + c_{j+1} \ge c_{j+1}$ với $j < k$. Các trị riêng âm là $-c_j$ với $j$ lẻ, nên trị riêng nhỏ nhất là $-c_1 = -\binom{n-k-1}{k-1}$.
2. Một họ giao nhau là một [[independent-set|tập độc lập]] của đồ thị Kneser. Đồ thị này có $N = \binom{n}{k}$ đỉnh, và mỗi đỉnh có $c_0 = \binom{n-k}{k} = \frac{n-k}{k} c_1$ đỉnh kề. Cận tỉ số cho
$$ \lvert \mathcal{F} \rvert \le N \cdot \frac{c_1}{c_0 + c_1} = \binom{n}{k} \cdot \frac{1}{\frac{n-k}{k} + 1} = \frac{k}{n} \binom{n}{k} = \binom{n-1}{k-1} . $$
3. Tổng của $f$ trên các đỉnh kề của $S$ là tổng của $f(T)$ trên các tập $k$ phần tử $T$ nằm trong phần bù của $S$. Mỗi $x \notin S$ thuộc $\binom{n-k-1}{k-1}$ tập trong số đó. Vậy tổng là
$$ \binom{n-k-1}{k-1} \sum_{x \notin S} a_x = - \binom{n-k-1}{k-1} f(S) , $$
vì tổng của tất cả các $a_x$ bằng 0. Còn phải chứng minh rằng $f \ne 0$. Nếu $f = 0$, thì việc đổi $x \in S$ lấy $y \notin S$ cho thấy $a_x = a_y$ với mọi $x \neq y$. Khi đó tất cả các $a_x$ bằng nhau, và vì tổng bằng 0 nên chúng đều bằng 0.
:::

::: solution exr:sset-complexes
1. Cho $\mathcal{K}$ là một phức như vậy, và gọi $\mathcal{K}_i$ là họ các thành viên có $i$ phần tử của nó. Vì $\mathcal{K}$ là một tập dưới, ta có $\partial \mathcal{K}_{i+1} \subseteq \mathcal{K}_i$. Vậy $\partial_{i+1}(f_{i+1}) \le f_i$ theo @thm:sset-kruskal-katona. Bây giờ giả sử các bất đẳng thức đúng. Cho $\mathcal{K}$ gồm $\emptyset$ và, với mỗi $i \le r$, $f_i$ tập đầu tiên có kích thước $i$ theo thứ tự colex. Theo @prop:sset-first-sets, bóng của $f_{i+1}$ tập đầu tiên gồm $\partial_{i+1}(f_{i+1})$ tập đầu tiên có kích thước $i$. Các tập này thuộc $\mathcal{K}$. Vậy $\mathcal{K}$ là một tập dưới, và nó nằm trong $\mathcal{P}([n])$ với một $n$ đủ lớn.
2. Phức thứ nhất tồn tại. Ta có $\partial_4(2) = \binom{4}{3} + \binom{3}{2} = 7$, $\partial_3(7) = 9$ theo @ex:sset-seven-triples, và $9 = \binom{4}{2} + \binom{3}{1}$ cho $\partial_2(9) = 4 + 1 = 5$. Phức thứ hai không tồn tại: đẳng thức $8 = \binom{4}{3} + \binom{3}{2} + \binom{1}{1}$ cho $\partial_3(8) = 6 + 3 + 1 = 10 > 9$.
:::

::: solution exr:sset-kk-equality
Ta viết $\binom{A}{k}$ cho họ tất cả các tập $k$ phần tử trong một tập $A$. Nếu $\mathcal{F}$ là cực trị, thì $S_{ij}(\mathcal{F})$ cũng là cực trị, vì bóng của họ mới không lớn hơn. Ta thường dùng các *đường đổi*. Hai tập $r$ phần tử bất kỳ trong $A$ được nối bởi một dãy các tập $r$ phần tử trong $A$. Trong dãy này, hai tập liên tiếp khác nhau bởi một phép đổi.

*Phần 1 và phần 2.* Cho $m = \binom{a}{k} - e$ với $e \in \{0, 1\}$, trong đó $a \ge k$ khi $e = 0$ và $a > k$ khi $e = 1$. Ta chứng minh rằng mỗi họ cực trị $\mathcal{F}$ là $\binom{A}{k}$ bỏ đi $e$ thành viên, với một tập $A$ có $a$ phần tử. Điều này chứng minh cả hai phần, vì mọi họ như vậy bằng nhau khi không phân biệt tên của các phần tử. Ta có $\partial_k(m) = \binom{a}{k-1}$. Với $e = 1$, điều này đúng vì $m$ tập đầu tiên là $\binom{[a]}{k}$ bỏ đi tập cuối, và mỗi tập $(k-1)$ phần tử trong $[a]$ nằm trong ít nhất hai tập $k$ phần tử trong $[a]$. Ta dùng quy nạp theo $k$. Với $k = 1$ và $e = 0$, khẳng định là hiển nhiên, và ta chỉ cần trường hợp này để bắt đầu.

*Các họ ổn định.* Cho $\mathcal{F}$ là cực trị và ổn định dưới mọi $S_{1j}$. Với $m$ tập đầu tiên, ta có $\lvert \mathcal{I}_1 \rvert = \binom{a-1}{k-1}$, vì tập bị thiếu khi $e = 1$ không chứa 1. Theo chứng minh của @thm:sset-kruskal-katona, ta ở trong Trường hợp 1, và mọi bất đẳng thức ở đó là đẳng thức. Vậy $\lvert \mathcal{F}_1 \rvert = \binom{a-1}{k-1}$ và $\lvert \partial \mathcal{F}_1 \rvert = \binom{a-1}{k-2}$. Theo giả thiết quy nạp, $\mathcal{F}_1 = \binom{B}{k-1}$ với một tập $B$ có $a - 1$ phần tử. Vì $\partial \mathcal{F}_0 \subseteq \mathcal{F}_1$, mọi thành viên của $\mathcal{F}_0$ nằm trong $B$. Số các thành viên này là $\binom{a-1}{k} - e$. Vậy $\mathcal{F}$ là $\binom{B \cup \{1\}}{k}$ bỏ đi $e$ thành viên.

*Lùi lại một phép dịch.* Các phép dịch $S_{1j}$ dẫn từ mỗi họ cực trị đến một họ ổn định. Vậy chỉ cần chứng minh điều sau: nếu $\mathcal{F}$ là cực trị và $\mathcal{G} = S_{ij}(\mathcal{F})$ là $\binom{A}{k}$ bỏ đi $e$ thành viên, thì $\mathcal{F}$ cũng có dạng này. Ta dùng @eq:sset-shift-rule.

Nếu $A$ không chứa phần tử nào trong $i, j$, thì $\mathcal{F} = \mathcal{G}$. Giả sử $j \in A$ và $i \notin A$. Có một thành viên của $\mathcal{G}$ chứa $j$: với $e = 1$, có $\binom{a-1}{k-1} \ge 2$ tập chứa $j$ trong $\binom{A}{k}$. Khi đó tập thu được bằng cách thay $j$ bằng $i$ cũng thuộc $\mathcal{G}$, nhưng nó không nằm trong $A$, một mâu thuẫn. Nếu $i, j \in A$, thì $\mathcal{F}$ và $\mathcal{G}$ có số tập bằng nhau trong mỗi cặp $\{X, X^*\}$. Mọi tập $X$ và $X^*$ với $X \in \mathcal{G}$ đều nằm trong $A$. Vậy $\mathcal{F} \subseteq \binom{A}{k}$, và thiếu $e$ tập.

Bây giờ cho $i \in A$, $j \notin A$ và đặt $A' = A \setminus \{i\}$. Không thành viên nào của $\mathcal{G}$ chứa $j$. Vậy với mỗi $R$ sao cho $R \cup \{i\} \in \mathcal{G}$, có đúng một trong hai tập $R \cup \{i\}$ và $R \cup \{j\}$ thuộc $\mathcal{F}$. Gọi $\mathcal{P}_i$ và $\mathcal{P}_j$ là họ các tập $R$ thuộc loại thứ nhất và loại thứ hai. Khi đó $\mathcal{P}_i \cup \mathcal{P}_j$ là $\binom{A'}{k-1}$ bỏ đi không quá $e$ tập. Ta đếm $\partial \mathcal{F}$.

- Các tập không chứa $i$ và $j$ là toàn bộ $\binom{A'}{k-1}$. Mỗi tập $R \in \mathcal{P}_i \cup \mathcal{P}_j$ thuộc bóng. Nếu $R$ là tập bị thiếu, thì $e = 1$, và mọi tập trong $\binom{A'}{k}$ là thành viên của $\mathcal{F}$. Vì $a - 1 \ge k$, một trong các tập này chứa $R$.
- Các tập chứa $i$ đến từ $\partial \mathcal{P}_i$, và các tập chứa $j$ đến từ $\partial \mathcal{P}_j$.

Vậy $\binom{a}{k-1} = \binom{a-1}{k-1} + \lvert \partial \mathcal{P}_i \rvert + \lvert \partial \mathcal{P}_j \rvert$, và $\lvert \partial \mathcal{P}_i \rvert + \lvert \partial \mathcal{P}_j \rvert = \binom{a-1}{k-2}$. Nhưng mỗi tập $(k-2)$ phần tử trong $A'$ thuộc $\partial \mathcal{P}_i \cup \partial \mathcal{P}_j$. Với $e = 1$, điều này đúng vì nó nằm trong ít nhất hai tập $(k-1)$ phần tử trong $A'$. Vậy $\partial \mathcal{P}_i$ và $\partial \mathcal{P}_j$ rời nhau.

Giả sử $\mathcal{P}_i$ và $\mathcal{P}_j$ đều khác rỗng. Lấy một đường đổi trong $\binom{A'}{k-1}$ từ một tập trong $\mathcal{P}_i$ đến một tập trong $\mathcal{P}_j$, không lặp lại tập nào. Ta có thể tránh tập bị thiếu $R_0$: nếu $R_0$ đứng giữa $(R_0 \setminus \{x\}) \cup \{y\}$ và $(R_0 \setminus \{x'\}) \cup \{y'\}$, ta thay nó bằng $(R_0 \setminus \{x\}) \cup \{y'\}$. Tập này bằng một trong hai tập đó hoặc khác mỗi tập bởi một phép đổi. Vậy trên đường đổi có hai tập liên tiếp $R \in \mathcal{P}_i$ và $R' \in \mathcal{P}_j$. Tập $R \cap R'$ có $k - 2$ phần tử và thuộc cả hai bóng, một mâu thuẫn.

Vậy một trong hai họ là rỗng, và $\mathcal{F}$ là $\binom{A}{k}$ hoặc $\binom{A' \cup \{j\}}{k}$ bỏ đi $e$ thành viên.

*Phần 3.* Ta có $\binom{a_2}{2} + a_1 + q = \binom{a_2}{2} + a_2 = \binom{a_2 + 1}{2}$. Vậy hai số hạng cuối trong biểu diễn thác của $m$ trở thành một số hạng $\binom{a_2+1}{2}$. Số hạng này cho $a_2 + 1$ tập của bóng, và hai số hạng cũ cho $\binom{a_2}{1} + \binom{a_1}{0} = a_2 + 1$. Nếu $a_2 + 1 = a_3$, ta gộp $\binom{a_3}{3} + \binom{a_3}{2} = \binom{a_3 + 1}{3}$ theo cùng cách đó, và tổng cho bóng không đổi, theo quy tắc Pascal. Ta tiếp tục cho đến khi có một biểu diễn thác. Vậy $\partial_k(m + q) = \partial_k(m)$.

*Phần 4.* Gọi $\mathcal{U}$ là họ gồm $m + q$ tập đầu tiên. Mỗi họ gồm $m$ thành viên của $\mathcal{U}$ có bóng gồm không quá $\partial_k(m)$ tập, nên nó là cực trị. Giả sử $m$ là cứng. Với một họ $\mathcal{W}$, gọi $d_{\mathcal{W}}(x)$ là số thành viên chứa $x$. Lấy $m + 1$ thành viên bất kỳ của $\mathcal{U}$ làm họ $\mathcal{W}$. Với $F \in \mathcal{W}$, các họ $\mathcal{W} \setminus \{F\}$ bằng nhau khi không phân biệt tên của các phần tử. Vậy tổng bình phương các bậc trong những họ này là như nhau với mỗi $F$. Tổng này là
$$ \sum_x d_{\mathcal{W}}(x)^2 - 2 \sum_{x \in F} d_{\mathcal{W}}(x) + k . $$
Vậy $\sum_{x \in F} d_{\mathcal{W}}(x)$ là như nhau với mọi $F \in \mathcal{W}$.

*Trường hợp $q \ge 2$.* Ở đây $a_2 \ge a_1 + 2 \ge 3$, và khi đó $a_i \ge i + 1$ với $2 \le i \le k$. Đặt $w = a_k + 1 \ge k + 2$. Khi đó $\mathcal{U}$ chứa mọi tập $k$ phần tử trong $[k+1]$ và tập $F' = [k-1] \cup \{w\}$. Đặt $F = [k]$, $E_1 = [k+1] \setminus \{1\}$ và $E_2 = [k+1] \setminus \{k\}$. Ta chọn $\mathcal{W}$ sao cho nó chứa $F$, $F'$ và $E_2$ nhưng không chứa $E_1$. Điều này làm được, vì $m + 1 \ge 3$ và có $q - 1 \ge 1$ tập bị bỏ ra ngoài. Gọi $\mathcal{W}'$ là họ có được khi thay $E_2$ bằng $E_1$ trong họ vừa chọn. Hiệu
$$ \sum_{x \in F} d_{\mathcal{W}}(x) - \sum_{x \in F'} d_{\mathcal{W}}(x) = d_{\mathcal{W}}(k) - d_{\mathcal{W}}(w) $$
bằng 0, và với $\mathcal{W}'$ hiệu này cũng bằng 0. Nhưng $E_1$ chứa $k$ mà không chứa $w$, còn $E_2$ không chứa phần tử nào trong hai phần tử này. Vậy hai hiệu không bằng nhau, một mâu thuẫn.

*Trường hợp $q = 1$.* Ở đây $\mathcal{W} = \mathcal{U}$, và ta viết $d$ cho các bậc của họ này. Cho $x < y$, $y \in F \in \mathcal{U}$ và $x \notin F$. Khi đó $(F \setminus \{y\}) \cup \{x\}$ đứng trước theo thứ tự colex, nên nó thuộc $\mathcal{U}$, và vì tổng nói trên không đổi, ta có $d(x) = d(y)$. Gọi $v = a_k + 1$ là phần tử lớn nhất xuất hiện.

Nếu $v = k + 1$, thì $a_i = i$ với mọi $i$, và $m = k = \binom{k+1}{k} - 1$. Đây là dạng trong phần 2. Vậy $v \ge k + 2$, và mọi tập $k$ phần tử trong $[k+1]$ thuộc $\mathcal{U}$. Tập $[k-1] \cup \{v\}$ thuộc $\mathcal{U}$, nên $d(x) = d(v)$ với $k \le x < v$. Với $x < k$, tập $[k+1] \setminus \{x\}$ cho $d(x) = d(k+1) = d(v)$. Vậy mọi bậc trên $[v]$ bằng nhau.

Ánh xạ $F \mapsto (F \setminus \{v\}) \cup \{1\}$ đưa các thành viên chứa $v$ và không chứa 1 đến các thành viên chứa 1 và không chứa $v$, và nó là đơn ánh. Vì $d(1) = d(v)$, số thành viên của hai loại này bằng nhau, nên ánh xạ là một song ánh. Tập $\{1\} \cup \{v-k+1, \dots, v-1\}$ nằm trong $[v-1]$, nên nó thuộc $\mathcal{U}$. Nghịch ảnh của nó là $\{v-k+1, \dots, v\}$, tập $k$ phần tử cuối cùng trong $[v]$. Vậy $\mathcal{U} = \binom{[v]}{k}$ và $m = \binom{v}{k} - 1$. Đây là dạng trong phần 2, một mâu thuẫn.

Vậy một số với $s = 1$ là cứng chỉ khi nó có dạng trong phần 2. Các số với $s \ge 2$ không được xét ở đây, trừ các số trong phần 1. Bài báo của Mörs có một điều kiện cần và đủ cho mọi $m$. Ta đã dùng máy tính liệt kê mọi họ cực trị gồm các bộ ba trong $[6]$, với $1 \le m \le 20$. Trong phạm vi này, khi $s \ge 2$, mọi họ cùng kích thước đều bằng nhau nếu không phân biệt tên của các phần tử.
:::

::: solution exr:sset-count-families
1. Hàm `MaximalIntersecting(6, 3, 10, visit)` duyệt qua 1024 họ. Số này là $2^{10}$, như @exr:sset-half nói.
2. Có 13 loại. Ta lấy một họ, áp dụng cả 720 hoán vị của $[6]$ cho họ đó, bỏ các kết quả khỏi danh sách, rồi lặp lại. Số họ thuộc từng loại là
$$ 6, \; 6, \; 12, \; 20, \; 20, \; 60, \; 60, \; 90, \; 90, \; 120, \; 180, \; 180, \; 180 , $$
với tổng là 1024. Hai loại có 6 họ là các hình sao và các họ gồm mọi bộ ba trong một tập có 5 phần tử. Trong mỗi họ này, một phần tử có vai trò đặc biệt, và mọi hoán vị của năm phần tử còn lại biến họ này thành chính nó.
3. Có 12 họ trong đó mỗi phần tử nằm trong đúng 5 bộ ba. Một họ như vậy được biến thành chính nó bởi $720/12 = 60$ hoán vị. Một ví dụ là $123, 125, 134, 146, 156, 236, 245, 246, 345, 356$.
:::

::: solution exr:sset-lean-sperner
Trong Mathlib, định lý nói rằng kích thước không quá $\binom{c}{\lfloor c/2 \rfloor}$, trong đó $c$ là kích thước của kiểu. Với kiểu `Fin 4`, số này là $\binom{4}{2} = 6$. Với phần 2, ta lấy mọi tập có hai phần tử. Nếu $A \subseteq B$ và cả hai đều có hai phần tử, thì $A = B$.

```lean
import Mathlib.Combinatorics.SetFamily.LYM

open Finset

theorem four_le (F : Finset (Finset (Fin 4)))
    (hF : IsAntichain (· ⊆ ·) (F : Set (Finset (Fin 4)))) : #F ≤ 6 := by
  have h := hF.sperner
  simp only [Fintype.card_fin] at h
  exact h.trans (by decide)

theorem four_sharp : ∃ F : Finset (Finset (Fin 4)),
    IsAntichain (· ⊆ ·) (F : Set (Finset (Fin 4))) ∧ #F = 6 := by
  refine ⟨powersetCard 2 univ, ?_, by decide⟩
  intro A hA B hB hne hsub
  simp only [mem_coe, mem_powersetCard] at hA hB
  exact hne (eq_of_subset_of_card_le hsub (by rw [hA.2, hB.2]))
```

Mã đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::

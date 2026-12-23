---
title: "Lời giải"
source: content/D7-extremal-combinatorics/05-counting-removal/solutions.md
source_hash: "3604c342"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rmvl-opening
1. Lấy hai tập, mỗi tập gồm 4 điểm và chứa hai bộ ba, chẳng hạn $123$, $124$, $567$, $568$. Ba bộ ba bất kỳ trong số này đến từ cả hai tập 4 điểm. Chúng gồm cả hai bộ ba của một tập, với 4 điểm, và thêm một bộ ba với 3 điểm khác. Vậy chúng phủ 7 điểm.
2. Cấp số cộng là $1 + 3 \equiv 2 \cdot 2$. Trong chứng minh của @prop:rmvl-construction ta cần $a = 1$, $b = 3$ và $c = 2$. Với $x = 0$ trong $X$, tam giác có các điểm $y = 1$ trong $Y$ và $z = 4$ trong $Z$. Ba bộ ba là $\{0, 1, 2\}$, $\{7, 1, 4\}$ và $\{0, 2, 4\}$, mỗi bộ được viết theo thứ tự $X, Y, Z$. Chúng phủ 0 và 7 trong $X$, 1 và 2 trong $Y$, và 2 và 4 trong $Z$, tức là 6 điểm.
3. Mỗi bộ ba chứa 3 cặp điểm, và không cặp nào nằm trong hai bộ ba. Có $\binom{n}{2}$ cặp, nên có không quá $\frac{1}{3} \binom{n}{2}$ bộ ba.
:::

::: answer chk:rmvl-triangle-removal
1. Tính chính quy của $(Y, Z)$ cho mật độ giữa hai tập đỉnh kề của $x$. Các mật độ ít nhất là $2\varepsilon$, nên hai tập này có ít nhất $\varepsilon \lvert Y \rvert$ và $\varepsilon \lvert Z \rvert$ đỉnh. Với các tập nhỏ hơn, tính chính quy không nói gì.
2. Cả ba loại đều có thể. Các cạnh bên trong một phần có thể tạo thành một tam giác. Nếu các cặp $(V_1, V_2)$, $(V_1, V_3)$, $(V_2, V_3)$ đều có mật độ nhỏ, hoặc đều không chính quy, thì chúng cũng có thể chứa tam giác. Vậy phải xóa cả ba loại.
3. Xóa một cạnh của mỗi tam giác. Như vậy ta xóa không quá $5n$ cạnh, và số này nhỏ hơn $\varepsilon n^2$ khi $n > \frac{5}{\varepsilon}$.
:::

::: answer chk:rmvl-ruzsa-szemeredi
1. Trong $t$ tam giác này, không có hai tam giác nào có cạnh chung. Vậy xóa một cạnh chỉ phá hủy không quá một tam giác trong số đó.
2. Nó cho $\frac{9 \cdot 5}{64} \approx 0.7$, tức là ít nhất một bộ ba. Giá trị đúng là 6. Hằng số $\frac{1}{64}$ được chọn để chứng minh ngắn.
3. Ta có $r_3(3k) \le k \, r_3(3) = 2k$. Vậy $r_3(3k + 1) \le 2k + 1$ và $r_3(3k + 2) \le 2k + 2$. Với $n = 3k$, $3k + 1$, $3k + 2$, số $\frac{2n + 2}{3}$ lần lượt là $2k + \frac{2}{3}$, $2k + \frac{4}{3}$ và $2k + 2$.
:::

::: answer chk:rmvl-corners
1. Đó là các đường thẳng $x = 2$, $y = 3$ và $x + y = 5$. Hai đường bất kỳ trong số đó kề nhau, nên chúng cho ba cạnh.
2. Với $s \in S$, có $8 - s$ điểm $(s + y, y)$ trong $[8]^2$. Vậy $\lvert A \rvert = 7 + 6 + 4 = 17$. Chứng minh chỉ dùng $n \lvert S \rvert = 12$ điểm trong số đó.
3. Nếu $d = 0$ thì $s = a + b$, và cả ba đường thẳng đi qua điểm $(a, b)$.
:::

::: answer chk:rmvl-graph-removal
1. Ở đây $\Delta = 2$, và điều kiện là $(\frac{1}{2} - \varepsilon)^2 \ge 4 \varepsilon$. Với $\varepsilon = \frac{1}{20}$, điều kiện là $0.2025 \ge 0.2$, và nó đúng. Với $\varepsilon = \frac{1}{10}$, điều kiện là $0.16 \ge 0.4$, và nó sai.
2. Nó nói rằng số $e(V_1, V_2)$ sai khác $d \lvert V_1 \rvert \lvert V_2 \rvert$ không quá $\varepsilon \lvert V_1 \rvert \lvert V_2 \rvert$. Thật ra hai số này bằng nhau theo định nghĩa của mật độ.
3. Có 8: ta có thể bắt đầu ở mỗi đỉnh trong 4 đỉnh và đi theo 2 chiều.
:::

::: answer chk:rmvl-erdos-stone
1. Trong bước dùng định lý Turán. Nhiều hơn $\frac{n^2}{4}$ cạnh chỉ cho một tam giác, còn với $r > 2$ ta cần một $K_{r+1}$.
2. Khi đó $r = 1$, và $T_1(n)$ không có cạnh nào. Định lý nói rằng mọi đồ thị không chứa $H$ có $n \ge n_0$ đỉnh đều có không quá $\varepsilon n^2$ cạnh.
3. Một chu trình nằm trong một khối của đồ thị. Các khối ở đây là tam giác, chỉ có 3 đỉnh, và một đồ thị hai phía, không có chu trình lẻ nào.
:::

::: answer chk:rmvl-critical
1. Cả 10 cạnh. Với một cạnh của vành, xem @ex:rmvl-critical-list. Với cạnh giữa tâm và một đỉnh $v$ của vành, tô vành bằng 3 màu sao cho chỉ có $v$ mang màu 3. Khi không có cạnh này, tâm cũng có thể mang màu 3.
2. Không. Nó tô được bằng 3 màu, và nó có hai chu trình 5 đỉnh rời nhau, nên khi xóa một cạnh bất kỳ, vẫn còn một chu trình lẻ. Vậy $\operatorname{ex}(n, H) \ge \lfloor \frac{n^2}{4} \rfloor + 1$ với mọi $n > 2$.
3. Trong cận cho các đỉnh ngoài $V_1$ mà không kề với $u$ hoặc không kề với $v$. Nếu không có điều này, các tập đỉnh kề chung $N_j$ có thể nhỏ.
:::

::: answer chk:rmvl-testing
1. Phải xóa đúng $n$ cạnh, nên đồ thị là $\varepsilon$-xa khi và chỉ khi $n > \varepsilon n^2$, tức là $\varepsilon < \frac{1}{n}$. Với $n$ lớn và $q$ cố định, phép kiểm tra gần như luôn chấp nhận. Lý do là một mẫu chứa một trong các tam giác với xác suất không quá $\binom{q}{3} \cdot \frac{6n}{n^3}$.
2. Tính chất thứ nhất không di truyền: một đồ thị có cạnh có một đồ thị con cảm sinh gồm một đỉnh và không có cạnh nào. Tính chất thứ hai di truyền.
3. Ta cần $2 e^{-q/20000} \le \frac{1}{3}$, nên $q \ge 20000 \ln 6$. Điều này cho $q = 35\,836$.
:::

::: answer chk:rmvl-computing
1. Ở đây $w = r_3(4) + 1 = 4$. Phép tìm kiếm xem $\{5\}$ và $\{4, 5\}$. Nó không thể thêm 3, vì có $3, 4, 5$. Nó tiếp tục với $\{2, 4, 5\}$ và $\{1, 2, 4, 5\}$, tập này có 4 phần tử. Nó không phải quay lui lần nào.
2. Nếu không, đó sẽ là một tập trong $\{1, \dots, m - 1\}$ có nhiều hơn $r_3(m - 1)$ phần tử.
3. Hệ này có $17 \cdot 5 = 85$ bộ ba trên 51 điểm, nên $f(51; 6, 3) \ge 85$.
:::

## Bài tập

::: solution exr:rmvl-half
1. Bổ đề cho tỉ lệ $0.8 \cdot 0.4^3 = 0.0512$. Một đồ thị ngẫu nhiên có tỉ lệ khoảng $\frac{1}{8} = 0.125$.
2. Định lý nói rằng tỉ lệ này ít nhất là $\frac{1}{8} - 3 \cdot \frac{1}{10} < 0$, và điều này không cho thông tin gì. Cận $\frac{1}{8} - 3 \varepsilon$ dương khi $\varepsilon < \frac{1}{24}$.
:::

::: solution exr:rmvl-five-nine
Tập $\{1, 2, 4, 8, 9\}$ là một ví dụ. Các tổng của hai phần tử khác nhau là $3, 5, 6, 9, 10, 10, 11, 12, 13, 17$, và không tổng nào gấp đôi một phần tử.

Giả sử một tập $S \subseteq \{1, \dots, 8\}$ có 5 phần tử và không chứa cấp số cộng. Bốn số liên tiếp chứa không quá $r_3(4) = 3$ phần tử. Vậy một nửa chứa 3 phần tử và nửa kia chứa 2. Ánh xạ $x \mapsto 9 - x$ đổi chỗ hai nửa, nên ta có thể giả sử $\{1, 2, 3, 4\}$ chứa 3 phần tử. Đó là $\{1, 2, 4\}$ hoặc $\{1, 3, 4\}$, vì các cách chọn khác là cấp số cộng.

- Với $1, 2, 4$, không thể có các số 6 và 7, vì có $2, 4, 6$ và $1, 4, 7$. Vậy $5, 8 \in S$, nhưng $2, 5, 8$ là một cấp số cộng.
- Với $1, 3, 4$, không thể có các số 5 và 7, vì có $3, 4, 5$ và $1, 4, 7$. Vậy $6, 8 \in S$, nhưng $4, 6, 8$ là một cấp số cộng.
:::

::: solution exr:rmvl-small-corners
Trong $[2]^2$, góc duy nhất là $(1,1), (2,1), (1,2)$. Vậy đáp số là 3. Trong $[3]^2$, hai góc $(1,1), (2,1), (1,2)$ và $(2,2), (3,2), (2,3)$ rời nhau, nên có thể chọn không quá $9 - 2 = 7$ điểm. Tập 7 điểm trong @pit:rmvl-corner-sign không chứa góc. Vậy đáp số là 7.
:::

::: solution exr:rmvl-which-critical
- Đồ thị $K_4$: mỗi cạnh đều tới hạn, và $\operatorname{ex}(n, K_4) = t_3(n)$ với mọi $n$.
- Đồ thị $C_6$: sắc số là 2, và nó vẫn là 2 khi bỏ một cạnh. Không có cạnh tới hạn nào.
- Đồ thị $C_7$: mỗi cạnh đều tới hạn, và $\operatorname{ex}(n, C_7) = t_2(n) = \lfloor \frac{n^2}{4} \rfloor$ với $n$ lớn.
- Các bánh xe có vành gồm 4 hoặc 6 đỉnh không có cạnh tới hạn nào, theo @ex:rmvl-critical-list.
- Bánh xe có vành gồm 5 đỉnh có sắc số 4 và có các cạnh tới hạn, nên số cực trị của nó là $t_3(n)$ với $n$ lớn.

Trong một bánh xe có vành là chu trình lẻ, các cạnh tại tâm cũng tới hạn. Tô vành bằng 3 màu sao cho một đỉnh $v$ là đỉnh duy nhất mang màu 3. Khi không có cạnh giữa tâm và $v$, tâm có thể mang màu 3.
:::

::: solution exr:rmvl-fano
1. Hai đường thẳng bất kỳ trong ba đường thẳng có một điểm chung, và ba điểm chung này khác nhau. Vậy các đường thẳng phủ $9 - 3 = 6$ điểm.
2. Theo phần 1, ba đường thẳng bất kỳ trong số các đường được chọn phải có một điểm chung. Hai đường trong số đó có đúng một điểm chung $p$. Vậy mọi đường khác đi qua $p$, và có không quá 3 đường thẳng. Ba đường thẳng qua $p$ phủ 7 điểm, nên chúng thỏa mãn điều kiện. Đáp số là 3.
3. Ta có $f(7; 6, 3) = 3$, nên ba đường thẳng qua một điểm là hệ tốt nhất trên 7 điểm, kể cả trong số các hệ không tuyến tính. Bảy đường thẳng của mặt phẳng là hệ tuyến tính lớn nhất, vì $\frac{1}{3} \binom{7}{2} = 7$. Điều kiện sáu điểm làm mất hơn một nửa số đó.
:::

::: solution exr:rmvl-one-triangle
Phần 1 suy ra từ phần 2 và @thm:rmvl-ruzsa-szemeredi. Với phần 2, cho $G$ là một đồ thị có $g(n)$ cạnh trong đó mỗi cạnh nằm trong đúng một tam giác. Gọi $S$ là tập các tam giác của nó. Khi đó $S$ là tuyến tính, $\lvert S \rvert = \frac{g(n)}{3}$, và $G$ là đồ thị của các bộ ba của $S$. Mỗi tam giác của $G$ đều thuộc $S$. Vậy $S$ thỏa mãn điều kiện sáu điểm theo @prop:rmvl-triangles, và $\frac{g(n)}{3} \le f(n; 6, 3)$.

Bây giờ cho $S$ là một hệ có $f(n; 6, 3)$ bộ ba. Theo @lem:rmvl-linear, nó có một tập con tuyến tính $S'$ có ít nhất $f(n; 6, 3) - \frac{n}{4}$ bộ ba. Trong đồ thị của $S'$, mỗi cạnh nằm trong đúng một tam giác, và đồ thị này có $3 \lvert S' \rvert$ cạnh. Vậy $3 \lvert S' \rvert \le g(n)$, và $f(n; 6, 3) \le \frac{g(n)}{3} + \frac{n}{4}$.
:::

::: solution exr:rmvl-easy-few
1. Xóa một cạnh của mỗi tam giác. Như vậy ta xóa không quá $Cn \le \varepsilon n^2$ cạnh nếu $n \ge \frac{C}{\varepsilon}$. Lập luận này dùng được chừng nào đồ thị có không quá $\varepsilon n^2$ tam giác.
2. Đồ thị $G$ có $\binom{k}{3}$ tam giác, tức là khoảng $\frac{1}{6} n^{2.7}$. Một đồ thị con không có tam giác của $K_k$ có không quá $\frac{k^2}{4}$ cạnh. Vậy cần và đủ là xóa $\binom{k}{2} - \lfloor \frac{k^2}{4} \rfloor$ cạnh, tức là khoảng $\frac{1}{4} n^{1.8}$. Lập luận của phần 1 chỉ cho cận $\frac{1}{6} n^{2.7}$, lớn hơn cả số tất cả các cạnh. Trong $K_k$, một cạnh nằm trong $k - 2$ tam giác, nên xóa một cạnh phá hủy nhiều tam giác.
:::

::: solution exr:rmvl-both-signs
1. Một tập không chứa ba điểm này với bất kỳ $d \ne 0$ nào thì không chứa góc, nên $c^*(n) \le c(n)$. Bây giờ cho $A \subseteq [n]^2$ có $c(n)$ điểm và không chứa góc. Với một cặp số nguyên $z$, đặt $A_z = A \cap (z - A)$. Tổng của tất cả các $\lvert A_z \rvert$ là $\lvert A \rvert^2$, và không quá $(2n - 1)^2$ tập trong số này khác rỗng. Vậy có một tập $A_z$ có ít nhất $\frac{c(n)^2}{(2n - 1)^2}$ điểm. Nếu $A_z$ chứa ba điểm này với một $d < 0$ nào đó thì ánh xạ $p \mapsto z - p$ sẽ cho một góc trong $A_z \subseteq A$ với $-d > 0$. Vậy $A_z$ không có ba điểm như vậy với bất kỳ $d \ne 0$ nào, và $\lvert A_z \rvert \le c^*(n)$. Điều này cho $c(n)^2 \le (2n - 1)^2 c^*(n)$.
2. Nếu $c^*(n) \le \varepsilon^2 n^2$ với $n$ lớn thì $c(n) \le 2n \cdot \varepsilon n = 2 \varepsilon n^2$.
3. Trong $[2]^2$ có hai bộ ba điểm phải tránh: góc $(1,1), (2,1), (1,2)$ và bộ ba $(2,2), (1,2), (2,1)$ với $d = -1$. Tập $\{(1,1), (1,2), (2,2)\}$ tránh cả hai, nên $c^*(2) = 3$. Trong $[3]^2$, góc $(1,1), (3,1), (1,3)$ và các bộ ba $(2,2), (1,2), (2,1)$ và $(3,3), (2,3), (3,2)$ với $d = -1$ đôi một rời nhau. Vậy $c^*(3) \le 6$, và 6 điểm có $x \ne y$ cho thấy có thể đạt được 6. Các $d$ âm làm mất một điểm.
:::

::: solution exr:rmvl-roth-modulo
1. Cho $A$ là một tập các thặng dư không chứa cấp số cộng modulo $m$, và viết các phần tử của nó thành các số trong $\{1, \dots, m\}$. Một đẳng thức $x + y = 2z$ cũng là một đồng dư thức. Vậy các số này không chứa cấp số cộng, và $\varrho(m) \le r_3(m)$. Với cận kia, đặt $q = \frac{m+1}{2}$ và lấy một tập trong $\{1, \dots, q\}$ có $r_3(q)$ phần tử và không chứa cấp số cộng. Như trong chứng minh của @prop:rmvl-lower, nó không chứa cấp số cộng modulo $m$. Theo @cor:rmvl-roth, ta có $\varrho(m) \le r_3(m) = o(m)$.
2. Tập $\{0, 1, 3\}$ thỏa mãn: các tổng là $1, 3, 4$ và các số gấp đôi là $0, 2, 6$. Vậy $\varrho(7) \ge 3$. Giả sử $A$ có 4 thặng dư. Mỗi cặp $x, y$ trong 6 cặp của $A$ có một điểm giữa $z$ với $x + y \equiv 2z$, và $z$ là một trong 3 thặng dư không thuộc $A$. Với $z \notin A$, hai thặng dư còn lại $u, v \notin A$ nằm trong một hoặc hai cặp trong ba cặp $\{z - d, z + d\}$. Vậy không quá hai cặp trong số này nằm trong $A$, và có đúng hai cặp chỉ khi $\{u, v\}$ là cặp thứ ba. Vì $6 = 3 \cdot 2$, ta có $u + v \equiv 2z$ với mỗi cách chọn $z$. Khi đó cũng có $z + v \equiv 2u$. Lấy hiệu, ta có $u - z \equiv 2z - 2u$, nên $3(u - z) \equiv 0$ và $u = z$, mâu thuẫn.
:::

::: solution exr:rmvl-pentagon-five
1. Đồ thị $K_4$ cùng với một đỉnh nữa và một cạnh nữa có 7 cạnh. Nó không chứa $C_5$, vì đỉnh thứ năm có bậc 1. Với cận trên, cho $G$ là $K_5$ bỏ đi hai cạnh $e$ và $f$. Đồ thị $K_5$ có $\frac{4!}{2} = 12$ chu trình độ dài 5, và mỗi cạnh nằm trong $\frac{12 \cdot 5}{10} = 6$ chu trình trong số đó. Nếu $e$ và $f$ có một đỉnh chung thì hai chu trình trong số đó chứa cả hai cạnh. Lý do là đường đi $e, f$ có thể được khép kín qua hai đỉnh còn lại theo hai thứ tự. Vậy ít nhất $12 - 6 - 6 + 2 = 2$ chu trình tránh cả $e$ và $f$. Nếu $e$ và $f$ rời nhau thì còn nhiều chu trình hơn chứa cả hai, cụ thể là 4. Vậy $G$ chứa $C_5$. Một đồ thị có từ 8 cạnh trở lên chứa một đồ thị $G$ như vậy.
2. Một chu trình nằm trong một khối, và mỗi khối chỉ có 4 đỉnh. Đồ thị $G$ có $6b$ cạnh. Đồ thị Turán có $\lfloor \frac{(3b+1)^2}{4} \rfloor$ cạnh. Với $b = 1$, số này là $4 < 6$, và với $b = 2$, nó là $12 = 12$. Với $b \ge 3$ ta có $\frac{(3b+1)^2}{4} \ge 6b + 1$, vì $9b^2 - 18b - 3 \ge 24$. Vậy $T_2(n)$ có nhiều cạnh hơn với mọi $b \ge 3$.
:::

::: solution exr:rmvl-edge-test
1. Phép kiểm tra chấp nhận nếu $X \ge \frac{1}{4} - \frac{7}{8} \varepsilon$. Theo @prop:rmvl-sample với $\eta = \frac{7}{8} \varepsilon$, số $X$ sai khác $\mu = \frac{2m}{n^2}$ từ $\eta$ trở lên với xác suất không quá
$$ 2 e^{-q \eta^2 / 2} \le 2 e^{-245/128} < 0.3 . $$
Nếu $G \in \mathcal{P}$ thì $\mu \ge \frac{1}{4}$. Phép kiểm tra chỉ bác bỏ nếu $X < \mu - \eta$. Bây giờ cho $G$ là $\varepsilon$-xa $\mathcal{P}$. Bằng cách thêm cạnh, ta có thể đến một đồ thị thuộc $\mathcal{P}$ có $\lceil \frac{n^2}{8} \rceil$ cạnh, nên $\lceil \frac{n^2}{8} \rceil - m > \varepsilon n^2$. Vậy $m < \frac{n^2}{8} - \varepsilon n^2 + 1$. Với $n \ge \frac{1}{\varepsilon}$ và $\varepsilon < \frac{1}{8}$, ta có
$$ \mu < \frac{1}{4} - 2 \varepsilon + \frac{2}{n^2} \le \frac{1}{4} - 2 \varepsilon + 2 \varepsilon^2 \le \frac{1}{4} - \frac{7}{4} \varepsilon . $$
Phép kiểm tra chỉ chấp nhận nếu $X \ge \mu + \eta$. Trong cả hai trường hợp, xác suất sai lầm nhỏ hơn $\frac{1}{3}$.
2. Giả sử phép kiểm tra có sai lầm một phía và xem $q$ đỉnh. Lấy $n \ge 2q + 2$ và $k = \lceil \frac{n}{2} \rceil + 1$. Với một tập $Q$ gồm không quá $q$ đỉnh, cho $G$ là một đồ thị đầy đủ trên $k$ đỉnh ngoài $Q$, và cho mọi đỉnh khác là đỉnh cô lập. Điều này làm được, vì $n - k \ge q$. Đồ thị này có $\frac{k(k-1)}{2} \ge \frac{1}{2} \left( \frac{n}{2} + 1 \right) \frac{n}{2} > \frac{n^2}{8}$ cạnh, nên nó thuộc $\mathcal{P}$. Mẫu có thể là tập $Q$, và khi đó phép kiểm tra không thấy cạnh nào và phải chấp nhận. Điều này đúng với mỗi $Q$. Vậy phép kiểm tra luôn chấp nhận đồ thị không có cạnh nào. Nhưng đồ thị này là $\varepsilon$-xa $\mathcal{P}$, vì $\frac{n^2}{8} > \varepsilon n^2$.
:::

::: solution exr:rmvl-corner-search
Hàm `CornerFree` trong `examples/D7/removal` tìm một tập điểm nhỏ nhất giao với mỗi góc. Nó lấy một góc chưa có điểm nào bị bỏ và thử từng điểm của góc này. Nó dừng khi các góc rời nhau còn lại đòi hỏi quá nhiều điểm nữa. Phép tìm kiếm qua mọi tập con cho cùng các giá trị với $n \le 4$.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| $c(n)$ | 1 | 3 | 7 | 11 | 17 | 22 |
| $c^*(n)$ | 1 | 3 | 6 | 10 | 14 | 20 |

Các tỉ số $c(n)/n^2$ là 1, 0.75, 0.778, 0.688, 0.68 và 0.611. Chúng không giảm ở mỗi bước: giá trị tăng từ $n = 2$ đến $n = 3$. Một tập tối ưu với $n = 4$ không nhất thiết là tập trong hình, nhưng nó có 11 điểm và thiếu đúng một điểm trong mỗi góc trong số năm góc của @ex:rmvl-grid-four. Điểm duy nhất nằm ngoài các góc này, điểm $(4, 4)$, thuộc mọi tập tối ưu.
:::

::: solution exr:rmvl-lean-five
Phát biểu thứ nhất là một phép kiểm tra hữu hạn trên 56 tập con có 5 phần tử. Công sai $d$ không quá 3, vì $a + 2d \le 8$. Nhân của Lean tính ra kết quả. Phát biểu thứ hai là khẳng định cần chứng minh.

```lean
import Mathlib.Data.Finset.Powerset
import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Tactic

open Finset

/-- The finite check. -/
theorem fiveOfEight : ∀ S ∈ (Icc 1 8).powersetCard 5,
    ∃ a ∈ S, ∃ d ∈ Icc 1 3, a + d ∈ S ∧ a + 2 * d ∈ S := by
  decide +kernel

/-- A subset of {1, ..., 8} with 5 members has three terms in progression. -/
example (S : Finset ℕ) (hS : S ⊆ Icc 1 8) (h : #S = 5) :
    ∃ a d, 0 < d ∧ a ∈ S ∧ a + d ∈ S ∧ a + 2 * d ∈ S := by
  obtain ⟨a, ha, d, hd, h₁, h₂⟩ := fiveOfEight S (mem_powersetCard.mpr ⟨hS, h⟩)
  exact ⟨a, d, (mem_Icc.mp hd).1, ha, h₁, h₂⟩
```
:::

::: solution exr:rmvl-diameter-two
Ta gọi một cặp $\{x, v\}$ là *được phủ* nếu $x$ và $v$ kề nhau hoặc có một đỉnh kề chung.

1. Cho $e$ là một cạnh nằm trong một tam giác. Sau khi xóa $e$, có một cặp $\{x, v\}$ không được phủ. Đó không phải là cặp hai đầu mút của $e$, vì hai đầu mút này có một đỉnh kề chung. Vậy $x$ và $v$ không kề nhau trong $G$, và mỗi đường đi gồm hai cạnh giữa chúng đều dùng $e$. Hai đường đi khác nhau như vậy không có cạnh chung, nên chỉ có một đường đi. Đỉnh giữa của nó là $y$, và $e$ là một trong hai cạnh của nó.
2. Một cặp trong $Q$ xác định đường đi $x, y, v$ của nó. Vậy nó là $\varphi(e)$ với một hoặc hai cạnh $e$. Số cạnh ngoài $E_1$ là $\lvert Q \rvert + D$.
3. Gọi $T$ là tập gồm $D$ bộ ba $\{x, y, v\}$ mà $\varphi(xy) = \varphi(yv) = \{x, v\}$. Tập này là tuyến tính. Thật vậy, giả sử hai bộ ba có hai điểm chung. Nếu hai điểm này kề nhau trong $G$ thì chúng tạo thành một cạnh $e$ trong cả hai bộ ba, và $\varphi(e)$ xác định bộ ba. Nếu chúng không kề nhau thì chúng là cặp $\{x, v\}$ của cả hai bộ ba, và cặp này xác định $y$.

   Đặt mỗi đỉnh một cách ngẫu nhiên vào một trong ba lớp. Một bộ ba được giữ lại nếu $y$ ở lớp thứ hai và $x$, $v$ ở lớp thứ nhất và lớp thứ ba theo thứ tự nào đó. Điều này có xác suất $\frac{2}{27}$. Vậy với một cách chọn nào đó, ít nhất $\frac{2}{27} D$ bộ ba được giữ lại. Cho $x, y, v$ là một tam giác của đồ thị của các bộ ba được giữ lại, với các đỉnh ở lớp thứ nhất, thứ hai và thứ ba. Khi đó $xy$ và $yv$ là các cạnh của $G$, và $\{x, v\}$ là một cặp trong $Q$ có đúng một đỉnh kề chung. Đỉnh này là $y$, nên tam giác này là một bộ ba đã được giữ lại. Theo @prop:rmvl-triangles, các bộ ba được giữ lại thỏa mãn điều kiện sáu điểm. Vậy $\frac{2}{27} D \le f(n; 6, 3) = o(n^2)$ theo @thm:rmvl-ruzsa-szemeredi.
4. Cho $c$ là một đỉnh kề của $a$ trong $F$ với $c \in N(b)$. Nếu $ac \in E_1$ thì $a, b, c$ là một tam giác có một cạnh thuộc $E_1$, và điều này không thể xảy ra. Vậy $\{a, c\} \in Q$, và $b$ là đỉnh kề chung của cặp này. Có $q_b(a)$ đỉnh $c$ như vậy. Mọi đỉnh kề khác của $a$ trong $F$ đều thuộc $n - d(b)$ đỉnh ngoài $N(b)$.
5. Tổng của $q_b(a)$ trên mọi $b$ không quá $n$, vì mỗi cặp có một đỉnh kề chung. Vậy lấy trung bình trên $b \in N(a)$, ta có
$$ d_F(a) \le n - \frac{1}{d(a)} \sum_{b \in N(a)} d(b) + \frac{n}{d(a)} . $$
Gọi $W$ là tập tất cả các $a$ có $d(a) \ge \sqrt{n}$. Với $a \in W$, số hạng cuối không quá $\sqrt{n}$. Với $a \notin W$, ta dùng $d_F(a) \le n$. Các cạnh có cả hai đầu mút trong $W$ xuất hiện hai lần trong tổng kép, với $\frac{d(b)}{d(a)} + \frac{d(a)}{d(b)} \ge 2$. Có không quá $n \sqrt{n}$ cạnh có một đầu mút ngoài $W$. Vậy
$$ 2 \lvert F \rvert = \sum_a d_F(a) \le n^2 - 2 \bigl( e(G) - n^{3/2} \bigr) + n^{3/2} = n^2 - 2 e(G) + 3 n^{3/2} . $$
Các cặp trong $Q$ không kề nhau trong $G$, nên $\lvert F \rvert = \lvert E_1 \rvert + \lvert Q \rvert = e(G) - D$. Vậy $4 e(G) \le n^2 + 2D + 3 n^{3/2}$, và vế phải là $(1 + o(1)) n^2$ theo phần 3.

Z. Füredi đã chứng minh rằng với $n$ lớn, giá trị lớn nhất đúng bằng $\lfloor \frac{n^2}{4} \rfloor$ [@furedi1992]. Chứng minh của ông cũng dùng định lý Ruzsa-Szemerédi.
:::

::: solution exr:rmvl-two-graphs
1. Gọi $\delta_i$ là số mà @thm:rmvl-graph-removal cho với $H_i$ và $\frac{\varepsilon}{2}$, và đặt $\delta = \min(\delta_1, \delta_2)$. Có một tập $D_i$ gồm không quá $\frac{\varepsilon}{2} n^2$ cạnh của $G$ mà việc xóa chúng phá hủy mọi bản sao của $H_i$. Xóa $D_1 \cup D_2$. Việc xóa cạnh không tạo ra bản sao nào, nên kết quả không chứa $H_1$ và cũng không chứa $H_2$.
2. Ta có thể giả sử $\varepsilon \le 1$. Đặt $k = \lceil \frac{2}{\varepsilon} \rceil$. Gọi $\delta$ là số nhỏ nhất trong các số mà @thm:rmvl-graph-removal cho với $C_3, C_5, \dots, C_{2k+1}$ và $\frac{\varepsilon}{2k}$. Như trong phần 1, ta phá hủy mọi chu trình này bằng cách xóa không quá $\frac{\varepsilon}{2} n^2$ cạnh. Sau đó, chừng nào còn một đỉnh có bậc dương và nhỏ hơn $\frac{\varepsilon n}{2}$, ta xóa mọi cạnh tại đỉnh này. Mỗi đỉnh được dùng không quá một lần, nên ta xóa thêm không quá $\frac{\varepsilon}{2} n^2$ cạnh. Trong đồ thị mới $G'$, mỗi bậc bằng 0 hoặc ít nhất $\frac{\varepsilon n}{2}$.

   Giả sử $G'$ có một chu trình lẻ, và cho $C$ là một chu trình lẻ ngắn nhất, có độ dài $\ell \ge 2k + 3 \ge 5$. Không đỉnh nào có nhiều hơn hai đỉnh kề trên $C$. Với một đỉnh của $C$, đỉnh kề thứ ba cho một dây cung. Dây cung này chia $C$ thành hai chu trình có tổng độ dài $\ell + 2$, và một trong hai chu trình đó lẻ và ngắn hơn $\ell$. Bây giờ cho $v$ là một đỉnh ngoài $C$ có ít nhất ba đỉnh kề trên $C$. Chúng chia $C$ thành ít nhất ba cung có tổng độ dài $\ell$, nên có một cung có độ dài lẻ $a$. Cùng với $v$, cung này tạo thành một chu trình lẻ có độ dài $a + 2$. Vậy $a \ge \ell - 2$, và các cung còn lại (ít nhất hai cung) có tổng độ dài không quá 2. Vậy chúng có độ dài 1, và một cung trong số đó tạo thành một tam giác với $v$, mâu thuẫn.

   Vậy tổng các bậc trên $C$ không quá $2n$. Tổng này cũng ít nhất là $\ell \cdot \frac{\varepsilon n}{2}$. Vậy $\ell \le \frac{4}{\varepsilon} \le 2k$, mâu thuẫn. Vậy $G'$ không có chu trình lẻ nào, và nó là đồ thị hai phía.
:::

::: solution exr:rmvl-seven-four
1. Giả sử bốn bộ ba của $S$ nằm trên 7 điểm, và gọi $d_p$ là số bộ ba trong số này chứa điểm $p$. Tổng của các $d_p$ là 12. Hai bộ ba bất kỳ có không quá một điểm chung, nên có $\sum_p \binom{d_p}{2}$ cặp bộ ba có điểm chung. Với 7 điểm và tổng 12, số này nhỏ nhất khi năm số $d_p$ là 2 và hai số là 1. Vậy ít nhất 5 trong 6 cặp có điểm chung. Gọi $T_1, T_2$ là cặp có thể không có điểm chung. Khi đó hai bộ ba bất kỳ trong $T_1, T_3, T_4$ có điểm chung. Nếu các điểm chung của chúng khác nhau thì ba bộ ba này phủ $9 - 3 = 6$ điểm. Vậy chúng có một điểm chung, và đó là điểm chung $p$ của $T_3$ và $T_4$. Điều này cũng đúng với $T_2, T_3, T_4$. Vậy cả bốn bộ ba chứa $p$, và chúng phủ $1 + 4 \cdot 2 = 9$ điểm, mâu thuẫn.
2. Các hệ trong chứng minh của @prop:rmvl-lower là tuyến tính và thỏa mãn điều kiện sáu điểm. Theo phần 1, không có 7 điểm nào chứa 4 bộ ba của chúng. Kích thước của chúng ít nhất là $\frac{n \, r_3(n)}{64}$, và @eq:rmvl-behrend cho $n^{2 - \gamma}$.
3. Một cặp điểm nằm trong không quá 3 bộ ba của hệ, vì 4 bộ ba có một cặp chung nằm trên 6 điểm. Đếm các cặp gồm một bộ ba và một cặp điểm trong nó: $3 \lvert S \rvert \le 3 \binom{n}{2}$.
:::

::: solution exr:rmvl-pentagon-stability
1. Cho $abc$ là một tam giác. Nếu không đỉnh nào khác kề với hai trong ba đỉnh $a, b, c$ thì các tập đỉnh kề của $a$, $b$, $c$ ngoài tam giác đôi một rời nhau. Vậy $3(\delta(G) - 2) \le n - 3$, và điều này sai. Vậy có một đỉnh $v$ kề với hai đỉnh trong số đó, chẳng hạn với $a$ và $b$. Bây giờ giả sử một đỉnh $w$ ngoài $\{a, b, c, v\}$ kề với hai trong ba đỉnh $a$, $c$, $v$. Khi đó có một $C_5$:
   - với $a$ và $c$, chu trình $w, a, v, b, c$;
   - với $a$ và $v$, chu trình $w, a, c, b, v$;
   - với $c$ và $v$, chu trình $w, c, a, b, v$.

   Nếu không có $w$ nào như vậy thì các tập đỉnh kề của $a$, $c$, $v$ ngoài bốn đỉnh này đôi một rời nhau. Mỗi tập có ít nhất $\delta(G) - 3$ đỉnh. Vậy $3 (\delta(G) - 3) \le n - 4$, và $\delta(G) \le \frac{n + 5}{3}$, mâu thuẫn.
2. Với $n \ge 15$ ta có $\frac{9n}{20} \ge \frac{n+5}{3}$, vì điều này có nghĩa là $7n \ge 100$. Vậy $G$ không có tam giác theo phần 1. Vì $\frac{9n}{20} > \frac{2n}{5}$, @thm:tstb-aes với $r = 2$ nói rằng $G$ là đồ thị hai phía.
3. Giả sử $s = \lceil \gamma n \rceil$ đỉnh bị xóa, và gọi $G_m$ là đồ thị gồm $m = n - s$ đỉnh còn lại. Ta so sánh với $\frac{m^2}{4}$. Vì $\frac{n^2}{4} - \frac{m^2}{4} = \sum_{j=m+1}^{n} \left( \frac{j}{2} - \frac{1}{4} \right)$, ta có
$$ e(G_m) - \frac{m^2}{4} \ge \sum_{j=m+1}^{n} \left( \frac{j}{2} - \frac{1}{4} - \frac{9j}{20} \right) - \frac{\gamma}{160} n^2 \ge \frac{sm}{20} - \frac{s}{4} - \frac{\gamma}{160} n^2 . $$
Ở đây $m \ge \frac{n}{2} - 1$ và $\gamma n \le s \le \gamma n + 1$. Vậy vế phải ít nhất là $\left( \frac{\gamma}{40} - \frac{\gamma}{160} \right) n^2$ trừ đi một hằng số nhân với $n$. Với $n$ lớn, số này ít nhất là $\frac{\gamma}{80} m^2$. Vậy $G_m$ có ít nhất $\left( \frac{1}{2} + \frac{\gamma}{40} \right) \frac{m^2}{2}$ cạnh. Theo @thm:esst-erdos-stone với $r = 2$ và $t = 2$, nó chứa $K_{2,2,2}$ khi $m$ lớn. Đồ thị $K_{2,2,2}$ chứa $C_5$, vì $C_5$ có một cách tô bằng 3 màu với không quá 2 đỉnh cho mỗi màu. Đây là một mâu thuẫn.
4. Gọi $\delta_1$ là số mà @thm:tstb-stability cho với $r = 2$ và $\frac{\varepsilon}{2}$. Đặt $\gamma = \min\left( \frac{\delta_1}{2}, \frac{\varepsilon}{2}, \frac{1}{2} \right)$ và $\delta = \frac{\gamma}{320}$. Cho $G$ là đồ thị không chứa $C_5$ có ít nhất $t_2(n) - \delta n^2$ cạnh. Với $n$ lớn, số này ít nhất là $\frac{n^2}{4} - \frac{\gamma}{160} n^2$. Quá trình xóa đỉnh của phần 3 dừng lại sau ít hơn $\gamma n$ bước, tại một đồ thị trên $m > \frac{n}{2} - 1$ đỉnh trong đó mỗi bậc đều lớn hơn $\frac{9m}{20}$. Theo phần 2, nó là đồ thị hai phía. Gọi $G'$ là đồ thị $G$ bỏ đi mọi cạnh tại các đỉnh bị xóa. Khi đó $G'$ là đồ thị hai phía, và thiếu không quá $\gamma n^2$ cạnh. Vậy $G'$ có ít nhất $t_2(n) - (\delta + \gamma) n^2 \ge t_2(n) - \delta_1 n^2$ cạnh và có khoảng cách không quá $\frac{\varepsilon}{2} n^2$ đến $T_2(n)$. Vậy $G$ có khoảng cách không quá $\left( \gamma + \frac{\varepsilon}{2} \right) n^2 \le \varepsilon n^2$.
:::

::: solution exr:rmvl-group-corners
1. Đặt $M = \lvert \Gamma \rvert$. Lấy một đồ thị có ba lớp là các bản sao của $\Gamma$. Đồ thị này có $3M$ đỉnh, là các đường thẳng $x = a$, $y = b$ và $x + y = s$ với $a, b, s \in \Gamma$. Hai đường thẳng khác loại có đúng một điểm chung trong $\Gamma \times \Gamma$, và chúng kề nhau nếu điểm này thuộc $A$. Các điểm của $A$ cho $\lvert A \rvert$ tam giác đôi một không có cạnh chung. Vậy cần xóa ít nhất $\varepsilon M^2 > \frac{\varepsilon}{18} (3M)^2$ cạnh. Với số $\delta$ mà @thm:rmvl-triangle-removal cho với $\frac{\varepsilon}{18}$, có nhiều hơn $27 \delta M^3$ tam giác. Với $M \ge N_0 = \lceil \frac{1}{27 \delta} \rceil$, số này ít nhất là $M^2 \ge \lvert A \rvert$. Vậy có một tam giác gồm các đường thẳng $x = a$, $y = b$, $x + y = s$ với $d = s - a - b \ne 0$. Các điểm $(a, b)$, $(a + d, b)$, $(a, b + d)$ của nó thuộc $A$.
2. Đặt $m = 2n - 1$ và cho $A \subseteq [n]^2$ có ít nhất $\varepsilon n^2 \ge \frac{\varepsilon}{4} m^2$ điểm. Các điểm khác nhau của $[n]^2$ vẫn khác nhau modulo $m$. Với $n$ lớn, phần 1 cho các điểm $(x, y)$, $(x', y)$, $(x, y')$ trong $A$ với $x' - x \equiv y' - y \not\equiv 0 \pmod m$. Cả hai hiệu nằm giữa $-(n-1)$ và $n - 1$. Vậy chúng sai khác nhau không quá $2n - 2 < m$, và chúng bằng nhau. Modulo $n$ thì bước này thất bại: các hiệu có thể là $d$ và $d - n$.
3. Theo phần 2, $c^*(n) = o(n^2)$, và theo @exr:rmvl-both-signs, $c(n) = o(n^2)$. Đây là @thm:rmvl-corners.
:::

::: solution exr:rmvl-fox
Ta theo bài báo của Fox [@fox2011] ở dạng cho tam giác. Đặt $L = \frac{32}{\alpha^2}$, và gọi $e(B', C')$ là số cặp trong $B' \times C'$ là cạnh.

*Phần 1, các đỉnh mỏng.* Số bộ ba là $\sum_{a \in A} e(B_a, C_a)$. Mỗi đỉnh không mỏng cho nhiều hơn $\frac{\alpha^3}{256} \lvert B \rvert \lvert C \rvert$ bộ ba, nên có ít hơn $\frac{1}{8} \lvert A \rvert$ đỉnh như vậy.

*Tập $U$.* Quá trình này chọn $s \le L$ đỉnh, vì mỗi đỉnh thêm ít nhất $\frac{1}{L}$ của tất cả các cặp. Các đỉnh này mỏng, nên không quá
$$ L \cdot \frac{\alpha^3}{256} \lvert B \rvert \lvert C \rvert = \frac{\alpha}{8} \lvert B \rvert \lvert C \rvert $$
cặp trong $U$ là cạnh. Các tập $B_{a_i}$ chia $B$ thành không quá $2^s$ phần, trong đó hai đỉnh thuộc cùng một phần nếu chúng nằm trong cùng các tập $B_{a_i}$. Chia $C$ theo cùng cách bằng các tập $C_{a_i}$. Khi đó $U$ là hợp của các tích của các phần. Các tích trong $U$ có mật độ ít nhất $\alpha$ phủ không quá $\frac{1}{8} \lvert B \rvert \lvert C \rvert$ cặp. Nếu $\lvert U \rvert \ge \frac{1}{4} \lvert B \rvert \lvert C \rvert$ thì các tích có mật độ nhỏ hơn $\alpha$ phủ ít nhất $\frac{1}{8} \lvert B \rvert \lvert C \rvert$ cặp. Vậy $(B, C)$ là $\alpha$-vụn.

*Tập $C'$.* Giả sử $\lvert U \rvert < \frac{1}{4} \lvert B \rvert \lvert C \rvert$. Mỗi $c \in C \setminus C'$ có $\lvert U(c) \rvert > \frac{1}{2} \lvert B \rvert$. Vậy $\lvert C \setminus C' \rvert < \frac{1}{2} \lvert C \rvert$. Gọi $A_0$ là tập tất cả các $a$ có ít hơn $\alpha \lvert C' \rvert$ đỉnh kề trong $C'$. Nếu $A_0$ có ít nhất $\frac{1}{4} \lvert A \rvert$ phần tử, dùng các phân hoạch thành $A_0$, $A \setminus A_0$ và thành $C'$, $C \setminus C'$. Cặp $(A_0, C')$ có mật độ nhỏ hơn $\alpha$ và phủ ít nhất $\frac{1}{8}$ của $A \times C$.

*Các đỉnh ngẫu nhiên.* Trong trường hợp còn lại, có nhiều hơn $\left( \frac{3}{4} - \frac{1}{8} \right) \lvert A \rvert = \frac{5}{8} \lvert A \rvert$ đỉnh $a$ là mỏng và có ít nhất $\alpha \lvert C' \rvert$ đỉnh kề trong $C'$. Cho $a$ là một trong các đỉnh đó. Quá trình đã dừng, nên $B_a \times C_a$ có ít hơn $\frac{\alpha^2}{32} \lvert B \rvert \lvert C \rvert$ cặp ngoài $U$. Số các cặp này là $\sum_{c \in C_a} \lvert B_a \setminus U(c) \rvert$. Vậy có ít hơn
$$ \frac{\alpha^2}{32} \cdot \frac{8}{\alpha} \lvert C \rvert = \frac{\alpha}{4} \lvert C \rvert \le \frac{\alpha}{2} \lvert C' \rvert $$
đỉnh $c \in C_a$ có $\lvert B_a \setminus U(c) \rvert > \frac{\alpha}{8} \lvert B \rvert$. Còn lại ít nhất $\frac{\alpha}{2} \lvert C' \rvert$ đỉnh $c \in C'$, và ta gọi chúng là tốt đối với $a$. Chọn $r = \lceil \frac{8}{\alpha} \rceil$ đỉnh ngẫu nhiên độc lập $c_1, \dots, c_r \in C'$. Xác suất để không đỉnh nào tốt đối với $a$ không quá $\left( 1 - \frac{\alpha}{2} \right)^r \le e^{-4} < \frac{1}{5}$. Vậy kỳ vọng của số các $a$ có một $c_j$ tốt ít nhất là $\frac{4}{5} \cdot \frac{5}{8} \lvert A \rvert = \frac{1}{2} \lvert A \rvert$. Lấy một cách chọn đạt được số này.

Gọi $A_j$ là tập các $a$ trong số này mà $c_j$ là đỉnh tốt đầu tiên. Các tập $A_1, \dots, A_r$ và phần còn lại tạo thành một phân hoạch của $A$ thành không quá $r + 1$ phần. Các tập $U(c_1), \dots, U(c_r)$ chia $B$ thành không quá $2^r$ phần. Cả hai số này không quá $2^r \le 2^L$, vì $r \le \frac{9}{\alpha} \le L$. Đặt $W = \bigcup_j A_j \times (B \setminus U(c_j))$. Đó là hợp của các tích của các phần. Nó có ít nhất $\frac{1}{2} \lvert A \rvert \cdot \frac{1}{2} \lvert B \rvert$ cặp, và không quá $\frac{\alpha}{8} \lvert A \rvert \lvert B \rvert$ cặp trong số đó là cạnh. Cũng như với $U$, các tích trong $W$ có mật độ nhỏ hơn $\alpha$ phủ ít nhất $\frac{1}{4} - \frac{1}{8} = \frac{1}{8}$ của tất cả các cặp. Vậy $(A, B)$ là $\alpha$-vụn.

*Phần 2.* Nếu $V_i$ và $V_j$ được chia nhỏ thì $d = d(V_i, V_j)$ là một trung bình $\sum_c w_c x_c$ của các mật độ $x_c$ của các tích, với các trọng số $w_c \ge 0$ và $\sum w_c = 1$. Hàm $f$ là hàm lồi, nên $\sum_c w_c f(x_c) \ge f(d)$, và $\Phi$ không nhỏ đi. Với $d > 0$, hiệu này là
$$ \sum_c w_c f(x_c) - f(d) = \sum_c w_c \, g(x_c) , \qquad g(x) = x \log \frac{x}{d} - x + d . $$
Ta có $g \ge 0$, và $g$ giảm trên $[0, d]$. Các tích có $x_c < \alpha \le \frac{d}{2}$ có tổng trọng số ít nhất $\frac{1}{8}$. Vậy hiệu này ít nhất là
$$ \frac{1}{8} \, g\left( \frac{d}{2} \right) = \frac{d (1 - \log 2)}{16} > \frac{d}{60} . $$

*Phần 3, các tam giác tốt.* Lấy nhiều nhất có thể các tam giác đôi một không có cạnh chung. Việc xóa mọi cạnh của chúng phá hủy mọi tam giác, nên $3t > \varepsilon n^2$. Đồ thị $G_0$ có $3t$ cạnh. Vậy $2 \varepsilon \le p \le 1$, và
$$ \sum_{i,j} \frac{\lvert V_i \rvert \lvert V_j \rvert}{n^2} \, d(V_i, V_j) = \frac{6t}{n^2} = p $$
với mỗi phân hoạch, trong đó các mật độ là của $G_0$. Ta có $2 \alpha = \frac{p}{12}$. Có không quá $\frac{1}{2} \cdot \frac{p}{12} n^2 = \frac{t}{4}$ cạnh của $G_0$ nằm trong các cặp có mật độ dưới $2 \alpha$. Các phần có ít hơn $\frac{pn}{24k}$ đỉnh có tổng cộng ít hơn $\frac{pn}{24}$ đỉnh, nên không quá $\frac{pn^2}{24} = \frac{t}{4}$ cạnh có một đầu mút ở đó. Các tam giác không có cạnh chung. Vậy ít nhất $\frac{t}{2}$ tam giác trong số đó, gọi là các tam giác tốt, tránh cả hai loại cạnh này.

*Một bước.* Giả sử $G_0$ có không quá $\delta n^3$ tam giác với
$$ 6 \delta n^3 \le \frac{\alpha^3}{2048} \left( \frac{pn}{24k} \right)^3 . $$
Cho một tam giác tốt có các đỉnh trong $V_i, V_j, V_l$, trong đó các chỉ số có thể bằng nhau. Theo phần 1, một trong ba cặp của các phần này là $\alpha$-vụn, và mật độ của nó ít nhất là $2 \alpha$. Vậy ít nhất $\frac{t}{2}$ cạnh của $G_0$ nằm trong các cặp như vậy. Trong tổng trên các cặp có thứ tự, các cặp này đóng góp ít nhất $\frac{2}{n^2} \cdot \frac{t}{2} = \frac{p}{6}$ vào mật độ trung bình. Làm mịn mỗi $V_i$ bằng mọi phân hoạch chia vụn các cặp này. Theo phần 2, số $\Phi$ tăng ít nhất $\frac{1}{60} \cdot \frac{p}{6} = \frac{p}{360}$. Mỗi phần bị chia bởi không quá $k + 1$ phân hoạch, vì cặp $(V_i, V_i)$ có thể cho hai phân hoạch. Vậy số phần mới không quá $k \cdot 2^{(k+1)L}$.

*Số bước.* Theo tính lồi, $f(p) \le \Phi \le 0$, và $f(p) = -p \log \frac{1}{p}$. Vậy có không quá $360 \log \frac{1}{p} \le 360 \log \frac{1}{2\varepsilon}$ bước. Bắt đầu với một phần. Đặt $y = 3Lk$. Sau một bước, số mới là $y' \le 3Lk \cdot 2^{(k+1)L} \le 2^{4Lk + L} \le 2^{2^y}$. Vậy một bước thêm không quá 2 vào chiều cao của một tháp các số 2 đặt trên $y$. Số $y$ đầu tiên là $3L \le 13\,824 \, \varepsilon^{-2}$, vì $\alpha = \frac{p}{24} \ge \frac{\varepsilon}{12}$. Vậy số phần luôn không quá một số $K$ là một tháp có chiều cao $O(\log \frac{1}{\varepsilon})$. Bây giờ đặt
$$ \delta = \frac{1}{6 \cdot 2048} \left( \frac{\varepsilon}{12} \right)^3 \left( \frac{\varepsilon}{12 K} \right)^3 . $$
Một đồ thị có không quá $\delta n^3$ tam giác mà cần xóa nhiều hơn $\varepsilon n^2$ cạnh sẽ cho phép một bước với mỗi phân hoạch có $k \le K$, và điều này không thể xảy ra. Số $\frac{1}{\delta}$ là một đa thức của $K$ và $\frac{1}{\varepsilon}$, nên nó cũng không quá một tháp có chiều cao $O(\log \frac{1}{\varepsilon})$.
:::

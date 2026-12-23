---
title: "Bài tập"
source: content/D7-extremal-combinatorics/05-counting-removal/exercises.md
source_hash: "5ab36289"
translator: agent
reviewed_by: ""
---

::: exercise exr:rmvl-half {level=1}
Ba cặp của các tập $X$, $Y$, $Z$ là $\frac{1}{10}$-chính quy với các mật độ $\frac{1}{2}$.

1. Theo @lem:rmvl-triangle-counting, tỉ lệ các tam giác trong tất cả các bộ ba $(x, y, z)$ ít nhất là bao nhiêu? So sánh nó với tỉ lệ trong một đồ thị ngẫu nhiên.
2. Ở đây @thm:rmvl-counting cho biết điều gì? Với những $\varepsilon$ nào thì cận dưới của nó dương với các mật độ này?
:::

::: exercise exr:rmvl-five-nine {level=1}
Tìm một tập gồm 5 số trong $\{1, \dots, 9\}$ không có ba số hạng lập thành cấp số cộng và khác $\{1, 2, 6, 8, 9\}$. Sau đó chứng minh bằng tay rằng $\{1, \dots, 8\}$ không có tập nào như vậy. Trong 5 số đó, phải có bao nhiêu số nằm trong $\{1, 2, 3, 4\}$ hoặc trong $\{5, 6, 7, 8\}$?
:::

::: exercise exr:rmvl-small-corners {level=1}
Tìm số điểm lớn nhất của $[2]^2$ và của $[3]^2$ mà không có góc. Chứng minh các cận trên bằng các góc rời nhau, như trong @ex:rmvl-grid-four.
:::

::: exercise exr:rmvl-which-critical {level=1}
Trong các đồ thị $K_4$, $C_6$, $C_7$ và các bánh xe có vành gồm 4, 5 và 6 đỉnh, những đồ thị nào có một cạnh tới hạn? Với mỗi đồ thị có một cạnh tới hạn, hãy cho $\operatorname{ex}(n, H)$ với $n$ lớn. Trong một bánh xe có vành là chu trình lẻ, các cạnh tại tâm có tới hạn không?
:::

::: exercise exr:rmvl-fano {level=2}
Mặt phẳng Fano có 7 điểm và 7 đường thẳng, mỗi đường thẳng có 3 điểm. Mỗi điểm nằm trên 3 đường thẳng, và hai đường thẳng bất kỳ có đúng một điểm chung.

1. Chứng minh rằng ba đường thẳng không có điểm chung thì phủ đúng 6 điểm.
2. Số đường thẳng lớn nhất của mặt phẳng Fano thỏa mãn điều kiện sáu điểm là bao nhiêu?
3. Tập gồm 7 đường thẳng là hệ tuyến tính lớn nhất trên 7 điểm. So sánh với $f(7; 6, 3)$ trong @sec:rmvl-computing.
:::

::: exercise exr:rmvl-one-triangle {level=2}
Gọi $g(n)$ là số cạnh lớn nhất của một đồ thị có $n$ đỉnh trong đó mỗi cạnh nằm trong đúng một tam giác.

1. Chứng minh rằng $g(n) = o(n^2)$.
2. Chứng minh rằng $f(n; 6, 3) \le \frac{g(n)}{3} + \frac{n}{4}$ và $g(n) \le 3 f(n; 6, 3)$. Vậy hai câu hỏi này là một, sai khác một số hạng nhỏ.
:::

::: exercise exr:rmvl-easy-few {level=2}
1. Cho $C > 0$. Không dùng bổ đề xóa bỏ, chứng minh rằng một đồ thị có $n \ge \frac{C}{\varepsilon}$ đỉnh và không quá $Cn$ tam giác trở thành không có tam giác sau khi xóa không quá $\varepsilon n^2$ cạnh. Lập luận này dùng được với những số tam giác nào?
2. Đặt $k = \lceil n^{0.9} \rceil$, và cho $G$ gồm $K_k$ và $n - k$ đỉnh cô lập. Đồ thị $G$ có bao nhiêu tam giác, sai khác một hằng số? Phải xóa bao nhiêu cạnh, sai khác một hằng số? Vì sao lập luận của phần 1 thất bại với $G$, mặc dù chỉ cần xóa ít cạnh?
:::

::: exercise exr:rmvl-both-signs {level=2}
Gọi $c(n)$ là kích thước lớn nhất của một tập trong $[n]^2$ không chứa góc, và gọi $c^*(n)$ là kích thước lớn nhất của một tập không chứa bộ $(x, y), (x + d, y), (x, y + d)$ nào với $d \ne 0$.

1. Chứng minh rằng $c^*(n) \le c(n) \le (2n - 1) \sqrt{c^*(n)}$.
2. Suy ra rằng $c(n) = o(n^2)$ là hệ quả của $c^*(n) = o(n^2)$.
3. Tìm $c^*(2)$, và so sánh $c^*(3) = 6$ với $c(3) = 7$.
:::

::: exercise exr:rmvl-roth-modulo {level=2}
Với một số lẻ $m$, gọi $\varrho(m)$ là kích thước của tập lớn nhất $A$ gồm các thặng dư modulo $m$ sao cho $x + y \equiv 2z$ với $x, y, z \in A$ chỉ xảy ra khi $x = y = z$.

1. Chứng minh rằng $r_3\left(\frac{m+1}{2}\right) \le \varrho(m) \le r_3(m)$. Suy ra định lý Roth modulo $m$: $\varrho(m) = o(m)$.
2. Chứng minh rằng $\varrho(7) = 3$ mà không dùng máy tính. (Giả sử $A$ có 4 thặng dư. Với mỗi thặng dư $z \notin A$, sáu thặng dư còn lại tạo thành ba cặp $\{z - d, z + d\}$. Có thể có bao nhiêu cặp trong số này nằm trong $A$?)
:::

::: exercise exr:rmvl-pentagon-five {level=2}
1. Chứng minh rằng $\operatorname{ex}(5, C_5) = 7$. Với cận trên, hãy đếm các chu trình 5 đỉnh của $K_5$ chứa hai cạnh cho trước.
2. Đặt $n = 3b + 1$, và cho $G$ gồm $b$ bản sao của $K_4$ có một đỉnh chung và không có đỉnh chung nào khác. Chứng minh rằng $G$ không chứa $C_5$. Với những $b$ nào thì $G$ có nhiều cạnh hơn $T_2(n)$, và với những $b$ nào thì hai đồ thị có cùng số cạnh?
:::

::: exercise exr:rmvl-edge-test {level=2}
Cho $\mathcal{P}$ là tính chất: đồ thị có $n$ đỉnh và có ít nhất $\frac{n^2}{8}$ cạnh. Cho $0 < \varepsilon < \frac{1}{8}$.

1. Dùng @prop:rmvl-sample để tìm một phép kiểm tra cho $\mathcal{P}$ chỉ xem $q = \lceil 5 / \varepsilon^2 \rceil$ đỉnh ngẫu nhiên. Với $n \ge \frac{1}{\varepsilon}$, phép kiểm tra phải cho câu trả lời đúng với xác suất ít nhất $\frac{2}{3}$, cả với các đồ thị thuộc $\mathcal{P}$ lẫn với các đồ thị $\varepsilon$-xa $\mathcal{P}$.
2. Chứng minh rằng không có phép kiểm tra nào cho $\mathcal{P}$ có sai lầm một phía, dù số $q$ là bao nhiêu.
:::

::: exercise exr:rmvl-corner-search {level=2 compute=true}
Tính các số $c(n)$ và $c^*(n)$ của @exr:rmvl-both-signs với $n \le 6$. Với $n \le 4$, hãy kiểm tra chúng bằng một phép tìm kiếm qua mọi tập con. Tỉ số $c(n)/n^2$ có giảm với các $n$ này không? So sánh tập tối ưu của bạn khi $n = 4$ với @fig:rmvl-corners.
:::

::: exercise exr:rmvl-lean-five {level=2 lean=true}
Chứng minh trong Lean rằng mỗi tập con có 5 phần tử của $\{1, \dots, 8\}$ đều chứa ba số hạng $a$, $a + d$, $a + 2d$ của một cấp số cộng với $d > 0$. Chỉ có $\binom{8}{5} = 56$ tập, nên Lean có thể xét tất cả các tập đó.
:::

::: exercise exr:rmvl-diameter-two {level=3}
Cho $G$ là một đồ thị có $n$ đỉnh sao cho hai đỉnh khác nhau bất kỳ kề nhau hoặc có một đỉnh kề chung. Giả sử $G$ mất tính chất này khi ta xóa bất kỳ một cạnh nào. Đồ thị hai phía đầy đủ với hai phía gần bằng nhau là một ví dụ có khoảng $\frac{n^2}{4}$ cạnh. Bài tập này chỉ ra rằng $G$ có không quá $\left( \frac{1}{4} + o(1) \right) n^2$ cạnh.

1. Gọi $E_1$ là tập các cạnh của $G$ không nằm trong tam giác nào. Chứng minh rằng với mỗi cạnh $e$ khác, có một cặp $\varphi(e) = \{x, v\}$ gồm hai đỉnh không kề nhau và có đúng một đỉnh kề chung $y$, sao cho $e$ là $xy$ hoặc $yv$.
2. Gọi $Q$ là tập tất cả các cặp $\varphi(e)$, và gọi $D$ là số các cặp bằng $\varphi(e)$ với hai cạnh $e$. Chứng minh rằng $e(G) = \lvert E_1 \rvert + \lvert Q \rvert + D$.
3. Chứng minh rằng $D = o(n^2)$. (Mỗi cặp được tính trong $D$ cho một bộ ba $\{x, y, v\}$. Đặt mỗi đỉnh một cách ngẫu nhiên vào một trong ba lớp, và giữ lại các bộ ba có $y$ trong lớp thứ hai và $x$, $v$ trong lớp thứ nhất và lớp thứ ba.)
4. Cho $F$ là đồ thị có tập cạnh $E_1 \cup Q$. Cho $b$ là một đỉnh kề của $a$ trong $G$, và gọi $q_b(a)$ là số các cặp $\{a, c\}$ trong $Q$ có đỉnh kề chung $b$. Chứng minh rằng $d_F(a) \le n - d(b) + q_b(a)$.
5. Lấy trung bình trên mọi $b \in N(a)$, rồi lấy tổng trên mọi $a$ có $d(a) \ge \sqrt{n}$. Chứng minh rằng $2 \lvert F \rvert \le n^2 - 2 e(G) + 3 n^{3/2}$, và hoàn thành chứng minh.
:::

::: exercise exr:rmvl-two-graphs {level=3}
1. Cho $H_1$ và $H_2$ là các đồ thị có $h_1$ và $h_2$ đỉnh, mỗi đồ thị có ít nhất một cạnh, và cho $\varepsilon > 0$. Chứng minh rằng có một số $\delta > 0$ với tính chất sau. Nếu một đồ thị có $n$ đỉnh có không quá $\delta n^{h_i}$ bản sao của $H_i$ với $i = 1, 2$, thì sau khi xóa không quá $\varepsilon n^2$ cạnh, nó không chứa $H_1$ và cũng không chứa $H_2$.
2. Bây giờ xét tất cả các chu trình lẻ cùng một lúc. Chứng minh rằng với mỗi $\varepsilon > 0$, có $k$ và $\delta > 0$ với tính chất sau. Nếu một đồ thị có $n$ đỉnh có không quá $\delta n^{2j+1}$ bản sao của $C_{2j+1}$ với $j = 1, \dots, k$, thì nó trở thành đồ thị hai phía sau khi xóa không quá $\varepsilon n^2$ cạnh. (Sau khi dùng phần 1 cho các chu trình ngắn, hãy xóa các cạnh tại những đỉnh có bậc nhỏ. Một đỉnh có thể có bao nhiêu đỉnh kề trên một chu trình lẻ ngắn nhất?)
:::

::: exercise exr:rmvl-seven-four {level=3}
Gọi $f(n; 7, 4)$ là số lớn nhất các bộ ba trên $n$ điểm sao cho không có tập nào gồm không quá 7 điểm chứa 4 bộ ba.

1. Cho $S$ là một tập tuyến tính các bộ ba thỏa mãn điều kiện sáu điểm. Chứng minh rằng không có 7 điểm nào chứa 4 bộ ba của $S$. (Giả sử 4 bộ ba nằm trên 7 điểm. Trong 6 cặp của các bộ ba này, ít nhất có bao nhiêu cặp có điểm chung?)
2. Suy ra rằng $f(n; 7, 4) \ge \frac{n \, r_3(n)}{64}$ với $n \ge 3$, do đó $f(n; 7, 4) \ge n^{2 - \gamma}$ với mỗi $\gamma > 0$ và mọi $n$ đủ lớn.
3. Chứng minh rằng $f(n; 7, 4) \le \binom{n}{2}$ với $n \ge 7$. Việc $f(n; 7, 4) = o(n^2)$ có đúng hay không vẫn là một câu hỏi mở.
:::

::: exercise exr:rmvl-pentagon-stability {level=3}
Chứng minh @thm:rmvl-stability cho $H = C_5$ mà không dùng bổ đề xóa bỏ.

1. Cho $G$ là một đồ thị có $n$ đỉnh với bậc nhỏ nhất lớn hơn $\frac{n + 5}{3}$. Chứng minh rằng nếu $G$ chứa một tam giác thì nó chứa $C_5$. (Trước hết hãy tìm hai tam giác có một cạnh chung.)
2. Suy ra từ @thm:tstb-aes rằng một đồ thị không chứa $C_5$ có $n \ge 15$ đỉnh và $\delta(G) > \frac{9n}{20}$ là đồ thị hai phía.
3. Cho $0 < \gamma \le \frac{1}{2}$. Cho $G$ là một đồ thị không chứa $C_5$ có $n$ đỉnh và ít nhất $\frac{n^2}{4} - \frac{\gamma}{160} n^2$ cạnh. Xóa lần lượt từng đỉnh có bậc không quá $\frac{9}{20}$ số đỉnh hiện có, chừng nào còn một đỉnh như vậy. Dùng @thm:esst-erdos-stone để chứng minh rằng với $n$ lớn, có ít hơn $\gamma n$ đỉnh bị xóa.
4. Hoàn thành chứng minh bằng @thm:tstb-stability với $r = 2$.
:::

::: exercise exr:rmvl-group-corners {level=3}
Cho $\Gamma$ là một nhóm Abel hữu hạn.

1. Chứng minh rằng với mỗi $\varepsilon > 0$, có một số $N_0$ với tính chất sau. Nếu $\lvert \Gamma \rvert \ge N_0$ thì mỗi tập $A \subseteq \Gamma \times \Gamma$ có ít nhất $\varepsilon \lvert \Gamma \rvert^2$ phần tử đều chứa $(x, y)$, $(x + d, y)$, $(x, y + d)$ với $d \ne 0$.
2. Suy ra cho lưới $[n]^2$ rằng $c^*(n) = o(n^2)$, với ký hiệu của @exr:rmvl-both-signs. Lấy $\Gamma = \mathbb{Z}/(2n-1)$. Vì sao $\mathbb{Z}/n$ chưa đủ tốt?
3. Suy ra @thm:rmvl-corners từ phần 2.
:::

::: exercise exr:rmvl-fox {level=4 source=fox2011}
Bài tập này chứng minh cận của Fox cho tam giác. Trong @thm:rmvl-triangle-removal, ta có thể lấy $\frac{1}{\delta}$ là một tháp các số 2 có chiều cao không quá $K \log \frac{1}{\varepsilon}$, với một hằng số $K$ và mọi $\varepsilon \le \frac{1}{4}$.

Cho $A$, $B$ là các tập đỉnh và $0 < \alpha \le 1$. Lấy một phân hoạch của $A$ và một phân hoạch của $B$, mỗi phân hoạch có không quá $2^{32/\alpha^2}$ phần. Nếu các cặp phần có mật độ nhỏ hơn $\alpha$ phủ ít nhất $\frac{1}{8}$ của $A \times B$ thì ta nói rằng các phân hoạch này *chia vụn* cặp $(A, B)$. Cặp này là *$\alpha$-vụn* nếu có các phân hoạch như vậy.

1. *Bổ đề chính.* Cho $A$, $B$, $C$ là các tập đỉnh khác rỗng, và giả sử có không quá $\frac{\alpha^3}{2048} \lvert A \rvert \lvert B \rvert \lvert C \rvert$ bộ ba $(a, b, c) \in A \times B \times C$ tạo thành tam giác. Chứng minh rằng một trong các cặp $(B, C)$, $(A, C)$, $(A, B)$ là $\alpha$-vụn, theo các bước sau. Đặt $B_a = N(a) \cap B$ và $C_a = N(a) \cap C$ với $a \in A$. Gọi $a$ là *mỏng* nếu có không quá $\frac{\alpha^3}{256} \lvert B \rvert \lvert C \rvert$ cạnh giữa $B_a$ và $C_a$.
   - Có ít nhất $\frac{7}{8} \lvert A \rvert$ đỉnh của $A$ là mỏng.
   - Chọn các đỉnh mỏng $a_1, a_2, \dots$ chừng nào đỉnh mới còn thêm được ít nhất $\frac{\alpha^2}{32} \lvert B \rvert \lvert C \rvert$ cặp vào tập $U = \bigcup_i B_{a_i} \times C_{a_i}$. Nếu cuối cùng $\lvert U \rvert \ge \frac{1}{4} \lvert B \rvert \lvert C \rvert$ thì $(B, C)$ là $\alpha$-vụn.
   - Nếu không, gọi $U(c)$ là tập tất cả các $b$ có $(b, c) \in U$, và gọi $C'$ là tập tất cả các $c \in C$ có $\lvert U(c) \rvert \le \frac{1}{2} \lvert B \rvert$. Khi đó $\lvert C' \rvert \ge \frac{1}{2} \lvert C \rvert$. Nếu có ít nhất $\frac{1}{4} \lvert A \rvert$ đỉnh của $A$ có ít hơn $\alpha \lvert C' \rvert$ đỉnh kề trong $C'$ thì $(A, C)$ là $\alpha$-vụn.
   - Nếu không, chọn $\lceil \frac{8}{\alpha} \rceil$ đỉnh ngẫu nhiên $c \in C'$. Chứng minh rằng với xác suất dương, điều sau đúng với ít nhất một nửa số $a \in A$: một trong các đỉnh được chọn thỏa mãn $\lvert B_a \setminus U(c) \rvert \le \frac{\alpha}{8} \lvert B \rvert$. Khi đó $(A, B)$ là $\alpha$-vụn.
2. *Phần tăng thêm.* Đặt $f(x) = x \log x$ và $f(0) = 0$. Với một phân hoạch các đỉnh của một đồ thị thành $V_1, \dots, V_k$, đặt $\Phi = \sum_{i,j} \frac{\lvert V_i \rvert \lvert V_j \rvert}{n^2} f(d(V_i, V_j))$, trong đó tổng lấy trên mọi cặp có thứ tự, kể cả khi $i = j$. Chứng minh rằng việc làm mịn không làm $\Phi$ nhỏ đi. Cho $(V_i, V_j)$ có mật độ $d \ge 2 \alpha$ và là $\alpha$-vụn. Chứng minh rằng các phân hoạch của nó làm số hạng ứng với $(i, j)$ tăng thêm ít nhất $\frac{d}{60} \cdot \frac{\lvert V_i \rvert \lvert V_j \rvert}{n^2}$.
3. *Kết thúc.* Giả sử phải xóa nhiều hơn $\varepsilon n^2$ cạnh để một đồ thị trở thành không có tam giác. Lấy $t \ge \frac{\varepsilon}{3} n^2$ tam giác đôi một không có cạnh chung, gọi $G_0$ là hợp của chúng, và đặt $p = \frac{6t}{n^2}$ và $\alpha = \frac{p}{24}$. Với một phân hoạch thành $k$ phần, chứng minh rằng ít nhất $\frac{t}{2}$ tam giác trong số đó thỏa mãn hai điều kiện sau. Cả ba cặp có mật độ ít nhất $2 \alpha$, và cả ba phần có kích thước ít nhất $\frac{pn}{24k}$. Nếu $G_0$ có quá ít tam giác, suy ra rằng có một phân hoạch mịn hơn làm $\Phi$ tăng ít nhất $\frac{p}{360}$. Điều này có thể xảy ra bao nhiêu lần?
:::

## Cùng trao đổi

1. Giải thích cho một người bạn vì sao một hệ các bộ ba với một điều kiện chỉ về 6 điểm phải có ít hơn $\frac{n^2}{1000}$ bộ ba với $n$ lớn. Bước nào không thể thấy được trong các ví dụ nhỏ?
2. *Dạy lại.* Chuẩn bị một bài giảng mười phút về con đường đi từ các góc đến định lý Roth. Vẽ lưới và các đường chéo $x - y = s$, và để người nghe tìm ra cấp số cộng nằm ở đâu.
3. Một phép kiểm tra xem 27 người dùng ngẫu nhiên của một mạng xã hội lớn và không thấy ba người nào quen biết nhau. Bạn có thể kết luận điều gì, và không thể kết luận điều gì?
4. Dự án: thay đổi chương trình của @sec:rmvl-computing để nó tìm các tập lớn nhất trong $\{1, \dots, n\}$ không có bốn số hạng lập thành cấp số cộng. Bạn đi được đến đâu, và phép kiểm tra nào trong phép tìm kiếm phải thay đổi?

---
title: "Các ứng dụng khác"
source: content/D7-extremal-combinatorics/12-hypergraph-containers/08-hcon-applications.md
source_hash: "aa15543b"
translator: agent
reviewed_by: ""
---

## Tập không chứa tổng

Một tập $A$ gồm các số nguyên dương được gọi là [[sum-free-set|không chứa tổng]] nếu không có $x, y, z \in A$ thỏa mãn $x + y = z$ (@def:sum-free). Ở đây $x = y$ được phép. Vậy $\{1, 2\}$ không phải là tập không chứa tổng. Định lý Schur (@thm:schur) nói rằng ta không thể phủ $[n]$ bằng một số ít tập không chứa tổng nếu $n$ lớn. Tập $[n]$ có bao nhiêu tập con không chứa tổng?

::: example ex:hcon-sum-free-three (Các tập con của $[3]$)
Tập $[3]$ có 8 tập con. Các tập $\{1, 2\}$ và $\{1, 2, 3\}$ không phải là tập không chứa tổng, vì $1 + 1 = 2$. Tập $\{1, 3\}$ không chứa tổng, vì $1 + 1 = 2$, $1 + 3 = 4$ và $3 + 3 = 6$ không phải là phần tử của nó. Tương tự, tập $\{2, 3\}$ không chứa tổng, và tập rỗng cùng ba tập có một phần tử cũng vậy. Vậy có 6 tập con không chứa tổng.
:::

Mỗi tập gồm các số lẻ là một tập không chứa tổng, vì tổng của hai số lẻ là số chẵn. Có $\lceil n/2 \rceil$ số lẻ trong $[n]$. Vậy có ít nhất $2^{\lceil n/2 \rceil}$ tập con không chứa tổng. Cho $A \subseteq [n]$ là một tập không chứa tổng có phần tử lớn nhất $z$. Với mỗi $x < z$, tập $A$ chứa không quá một trong hai số $x$ và $z - x$, và nó không chứa $z/2$. Vậy tập $A$ có không quá $\lceil n/2 \rceil$ phần tử. Ta cần một dạng của kết quả này cho các tập có một ít tổng.

::: lemma lem:hcon-many-sums (Nhiều tổng)
Cho $0 < \varepsilon \le \frac12$ và $n \ge 4/\varepsilon$. Cho $A \subseteq [n]$ là một tập có ít nhất $\big( \frac12 + \varepsilon \big) n$ phần tử. Khi đó có ít nhất $\frac18 \varepsilon^2 n^2$ bộ ba phần tử $x, y, z$ của $A$ thỏa mãn $x < y$ và $x + y = z$.
:::

::: proof
Cho $z$ là một trong $\lceil \varepsilon n / 2 \rceil$ phần tử lớn nhất của $A$, và gọi $B$ là tập các phần tử của $A$ nhỏ hơn $z$. Khi đó
$$ \lvert B \rvert \ge \lvert A \rvert - \lceil \tfrac{\varepsilon n}{2} \rceil \ge \Big( \frac12 + \frac \varepsilon 2 \Big) n - 1 . $$
Các tập $B$ và $\{z - x : x \in B\}$ là các tập con của $[z-1]$ và có cùng cỡ. Vậy chúng có ít nhất $2 \lvert B \rvert - (z - 1) \ge (1 + \varepsilon) n - 2 - (n - 1) = \varepsilon n - 1$ phần tử chung $x$. Với mỗi $x$ như vậy, cả $x$ và $z - x$ đều thuộc $A$. Ta bỏ đi $x = z/2$, và còn lại ít nhất $\varepsilon n - 2 \ge \frac12 \varepsilon n$ giá trị $x$. Các giá trị này tạo thành ít nhất $\frac14 \varepsilon n$ cặp $\{x, z - x\}$. Có ít nhất $\frac12 \varepsilon n$ cách chọn $z$, và từ đó suy ra khẳng định.
:::

::: theorem thm:hcon-sum-free (Số tập không chứa tổng)
Số tập con không chứa tổng của $[n]$ là $2^{n/2 + o(n)}$ khi $n \to \infty$.
:::

::: proof
Các số lẻ cho cận dưới $2^{n/2}$. Để có cận trên, cho $0 < \varepsilon \le \frac12$ và đặt $c = \frac18 \varepsilon^2$. Gọi $\mathcal{H}$ là siêu đồ thị 3-đều có tập đỉnh $[n]$ và có các cạnh là các tập $\{x, y, x+y\}$ với $x < y$ và $x + y \le n$. Mỗi tập con không chứa tổng của $[n]$ là một tập độc lập của $\mathcal{H}$.

Ta cần các bậc. Một số $v$ nằm trong không quá $\frac n2$ cạnh với vai trò là tổng, và trong không quá $n$ cạnh với vai trò là một trong hai số hạng. Vậy $\Delta_1(\mathcal{H}) \le 2n$. Nếu một cạnh chứa hai số $u < v$, thì phần tử thứ ba của cạnh đó là $v - u$ hoặc $u + v$. Vậy $\Delta_2(\mathcal{H}) \le 2$, và $\Delta_3(\mathcal{H}) \le 1$.

Ta dùng @cor:hcon-iterate với $k = 3$, $N = n$ và
$$ E = c n^2 , \qquad r = \Big\lfloor \frac{c n}{2} \Big\rfloor , \qquad b = \lceil \sqrt n\, \rceil , $$
trong đó $n \ge 2/c$. Khi đó $\frac Er \ge 2n$. Ba điều kiện trong @eq:hcon-iterate-condition được thỏa mãn, vì
$$ 2n \le \frac Er , \qquad 2 \le \frac bn \cdot 2n \qquad \text{và} \qquad 1 \le \Big( \frac bn \Big)^2 \cdot 2n . $$
Vậy mỗi tập không chứa tổng $I \subseteq [n]$ có một tập con $S$ với $I \subseteq f(S)$ sao cho $f(S)$ chứa ít hơn $c n^2$ cạnh. Theo @lem:hcon-many-sums, ta có $\lvert f(S) \rvert < \big( \frac12 + \varepsilon \big) n$, vì $n \ge \frac 2c = \frac{16}{\varepsilon^2} \ge \frac4\varepsilon$. Từ $b \le 2 \sqrt n$ và $r \ge \frac{cn}{4}$, ta được
$$ \lvert S \rvert \le 2^{12} \cdot 2 \cdot \frac{bn}{r} \le \frac{2^{16}}{c} \sqrt n . $$
Theo @eq:hcon-number-of-containers, số tập con không chứa tổng không vượt quá
$$ (n+1)^{2^{16} \sqrt n / c} \cdot 2^{(1/2 + \varepsilon) n} \le 2^{(1/2 + 2 \varepsilon) n} $$
với mọi $n$ đủ lớn. Kết quả này đúng với mỗi $\varepsilon \in (0, \frac12]$.
:::

Với $n = 5$, một câu hỏi đã đủ để thấy hai container (@fig:hcon-sum-free).

::: figure fig:hcon-sum-free {fig=d7-hcon-sum-free width=1}
Tất cả 16 tập con không chứa tổng của $[5]$, xếp dưới hai container. Câu hỏi là “1 có phải là phần tử không?” Nếu câu trả lời là “có”, thì 2 bị loại, vì $1 + 1 = 2$. Vậy 5 tập không chứa tổng có phần tử 1 nằm trong $\{1, 3, 4, 5\}$. Còn 11 tập kia nằm trong $\{2, 3, 4, 5\}$. Cả hai container đều có tổng, chẳng hạn $1 + 3 = 4$ và $2 + 3 = 5$.
:::

Thật ra, có không quá $C\, 2^{n/2}$ tập con không chứa tổng của $[n]$, với một hằng số $C$. P. Cameron và P. Erdős nêu giả thuyết này, và B. Green [@green2004] và A. Sapozhenko chứng minh giả thuyết đó. Chứng minh của Green cũng bắt đầu bằng một danh sách ngắn các container, mà ông tìm ra bằng giải tích Fourier.

## Thêm một số kết quả

Chúng tôi phát biểu một số kết quả khác mà không chứng minh. Bài tổng quan [@baloghmorris2018] có thêm nhiều kết quả như vậy, kèm theo tài liệu tham khảo.

*Đồ thị tối đại.* Cho $n$ là một bội của 4. Các đồ thị trong chứng minh của @prop:hcon-many-maximal cho thấy có ít nhất $2^{n^2/8}$ đồ thị tối đại không chứa tam giác trên $[n]$. J. Balogh và Š. Petříčková dùng container để chứng minh rằng có không quá $2^{n^2/8 + o(n^2)}$ đồ thị như vậy. Vậy cách dựng đơn giản này gần như là tốt nhất.

*Danh sách màu.* Mỗi đỉnh của một siêu đồ thị có một danh sách gồm $q$ màu được phép dùng, và ta chọn cho mỗi đỉnh một màu trong danh sách của nó sao cho không có cạnh nào chỉ có một màu. *Số màu theo danh sách* là số $q$ nhỏ nhất sao cho ta làm được như vậy với mọi cách cho các danh sách gồm $q$ màu. Cho $k \ge 2$, và cho $\mathcal{H}$ là một siêu đồ thị $k$-đều có bậc trung bình $d$ và $\Delta_2(\mathcal{H}) = 1$. D. Saxton và A. Thomason chứng minh rằng số màu theo danh sách của siêu đồ thị này ít nhất là
$$ \Big( \frac{1}{(k-1)^2} + o(1) \Big) \log_k d \qquad (d \to \infty) $$
[@saxtonthomason2015]. Với các cách tô màu thông thường, không có cận nào như vậy: một đồ thị hai phía có bậc trung bình lớn vẫn có số màu bằng 2. Để trả lời câu hỏi này, họ phát triển dạng phương pháp container của mình. Cận hợp được lấy trên các container của các lớp màu.

*Các điểm không có ba điểm thẳng hàng.* Lấy $n$ điểm trong mặt phẳng sao cho không có bốn điểm nào thẳng hàng. P. Erdős hỏi ta luôn luôn chọn được bao nhiêu điểm trong số đó sao cho không có ba điểm nào thẳng hàng. J. Balogh và J. Solymosi tìm ra các tập gồm $n$ điểm mà từ đó chỉ chọn được không quá $n^{5/6 + o(1)}$ điểm như vậy. Các đỉnh của siêu đồ thị mà họ dùng là các điểm của lưới $[m]^3$, và các cạnh là các bộ ba điểm thẳng hàng. Họ lấy một tập con ngẫu nhiên của lưới, xóa một ít điểm, rồi chiếu các điểm còn lại xuống mặt phẳng.

*Cấp số cộng.* Gọi $r_k(n)$ là cỡ lớn nhất của một tập con của $[n]$ không chứa cấp số cộng $k$ số hạng. Theo một định lý của J. Balogh, H. Liu và M. Sharifzadeh, với mỗi $k \ge 3$ có một hằng số $C$ và vô số $n$ sao cho có không quá $2^{C r_k(n)}$ tập con của $[n]$ không chứa cấp số cộng như vậy. Số $2^{r_k(n)}$ là một cận dưới với mọi $n$. Điều đáng ngạc nhiên là chứng minh không cần một cận tốt nào cho $r_k(n)$.

*Cấp số cộng trong các tập ngẫu nhiên.* Cho $k \ge 3$ và $\delta > 0$. Với $p \ge C n^{-1/(k-1)}$, một tập con ngẫu nhiên của $[n]$ có mật độ $p$ có tính chất sau với xác suất tiến đến 1: mỗi tập con của nó có ít nhất $\delta p n$ phần tử đều chứa một cấp số cộng $k$ số hạng. Kết quả này là của Conlon và Gowers [@conlongowers2016] và của Schacht [@schacht2016]. Đây là một dạng của định lý Szemerédi cho các tập ngẫu nhiên thưa. Với $k = 3$, @exr:hcon-random-progressions chứng minh kết quả này từ @cor:rmvl-roth.

::: check chk:hcon-applications
1. Container nào trong @fig:hcon-sum-free chứa tập $\{2, 3\}$? Tìm mọi tổng của hai phần tử của container này mà cũng thuộc container.
2. Chứng minh rằng $\{\lfloor n/2 \rfloor + 1, \dots, n\}$ là một tập không chứa tổng. Tập này có bao nhiêu phần tử?
3. Tại sao siêu đồ thị trong chứng minh của @thm:hcon-sum-free bỏ qua các tổng $x + x = z$?
:::

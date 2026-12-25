---
title: "Lời giải"
source: content/D7-extremal-combinatorics/12-hypergraph-containers/solutions.md
source_hash: "d10e8361"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hcon-opening
1. Có 7 đồ thị: bốn hình sao $K_{1,3}$ và ba chu trình độ dài 4, tức là các đồ thị $K_{2,2}$. Một đồ thị tối đại có bốn đỉnh và không chứa tam giác thì không chứa chu trình lẻ. Vậy nó là đồ thị hai phía, và là đồ thị hai phía đầy đủ.
2. Khi đó @eq:hcon-short-list cho cận $2^{(1/2 + \varepsilon) n^2}$. Cận này còn lớn hơn số tất cả các đồ thị trên $[n]$, tức là $2^{\binom n2}$.
3. Không. Giả sử không có $y_j$ nào được nối với cả $x_1$ và $x_2$. Khi đó ta có thể thêm cạnh $x_1 x_2$ mà không tạo ra tam giác nào.
:::

::: answer chk:hcon-graphs
1. Ta hỏi về 1, và câu trả lời là “không”. Còn lại đường đi $2, 3, \dots, 8$. Đỉnh đầu tiên có hai đỉnh kề còn mở là 3, với câu trả lời “không”. Bây giờ các đỉnh $2, 4, 5, 6, 7, 8$ còn mở, và 5 là đỉnh đầu tiên có hai đỉnh kề còn mở. Câu trả lời là “có”, nên $4, 5, 6$ bị bỏ đi. Còn lại ba đỉnh mở, và $S(I) = \{5\}$, $A(I) = \{2, 7, 8\}$.
2. Trong mỗi tập các đỉnh còn mở, mọi bậc đều bằng nhau, nên ta hỏi về $v_1, v_2, \dots$ theo thứ tự này. Đỉnh cuối cùng $v_n$ không bao giờ được hỏi đến. Vậy các dấu vân tay là $\emptyset$ và $\{v_i\}$ với $1 \le i \le n - 1$. Các tập $\emptyset$ và $\{v_n\}$ có dấu vân tay $\emptyset$.
3. Giả thiết này cho cận dưới $d - 1$ của mọi bậc trong $F_m$. Cận này được dùng để chứng minh cận $d \le \sqrt m + 2$ và bất đẳng thức $\sum_z d_U(z) \ge D \lvert U \rvert$, và bất đẳng thức này làm cho $G$ dày.
:::

::: answer chk:hcon-lemma
1. Cả ba số $\Delta_\ell$ đều bằng 1. Với $\ell = 1$, ta cần $1 \le \frac1r$, nên $r = 1$. Với $\ell = 3$, ta cần $(b/7)^2 \ge 1$, nên $b \ge 7$.
2. Bất đẳng thức ứng với $\ell = 1$.
3. Câu này định nghĩa một hàm của $I$. Định nghĩa đòi hỏi một hàm của $S(I)$. Ta phải chứng minh rằng hai tập độc lập có cùng dấu vân tay thì có cùng container. Nếu không có tính chất này, ta không thể đếm các container.
:::

::: answer chk:hcon-proof
1. Còn lại các bộ ba $235, 246, 257$ và $347$. Số 2 nằm trong ba bộ, và mỗi số khác nằm trong không quá hai bộ. Vậy đỉnh được hỏi đến tiếp theo là 2.
2. Quy tắc này được dùng trong bước 5 của @alg:hcon-round, và phần 2 của @lem:hcon-round cần nó. Nếu không có quy tắc này, một tập $T$ có thể có bậc lớn trong $\mathcal{G}^*$. Khi đó họ tiếp theo không thỏa mãn các cận cho bậc, và ta không biết vòng tiếp theo có loại nhiều đỉnh hay không.
3. Có không quá hai vòng. Vòng thứ nhất tạo ra từ các cạnh một danh sách các đỉnh đơn lẻ. Nếu bản thân vòng này không loại đủ nhiều đỉnh, thì vòng thứ hai hỏi về các đỉnh trong danh sách đó. Mọi câu trả lời đều là “không”, nên vòng thứ hai loại tất cả các đỉnh này.
:::

::: answer chk:hcon-main
1. Đồ thị này có 4 đỉnh và 5 cạnh, nên nó cho $\frac{5-1}{4-2} = 2$. Các tam giác trong đồ thị cũng cho 2. Các đồ thị con khác cho giá trị nhỏ hơn. Vậy $m_2 = 2$.
2. Quá trình dừng lại ngay. Vậy $S = \emptyset$ và $f(S) = V$.
3. Theo @ex:hcon-two-densities, ta có $m_2(C_4) = \frac32$, nên lũy thừa đó là $n^{2 - 2/3} = n^{4/3}$. Một đồ thị không chứa chu trình độ dài 4 có thể có khoảng $\frac12 n^{3/2}$ cạnh. Vậy khi $n$ lớn, dấu vân tay là một phần nhỏ của một đồ thị như vậy.
:::

::: answer chk:hcon-counting
1. Giới hạn là $\frac13$. Theo định lý Turán, $\operatorname{ex}(n, K_4) = \big( \frac13 + o(1) \big) n^2$.
2. Ta lấy $\varepsilon' = 0.001$. Khi đó $D \le (0.25 - 0.24 + 0.006)\, n^2 = 0.016\, n^2$.
3. Tất cả các container này cùng nhau có không quá $2^{(1/4 - \eta) n^2 + o(n^2)}$ đồ thị con. Đây là một phần nhỏ của các đồ thị không chứa tam giác, vì có ít nhất $2^{\lfloor n^2/4 \rfloor}$ đồ thị như vậy.
:::

::: answer chk:hcon-random-turan
1. Theo @ex:hcon-two-densities, ta có $m_2(K_4) = \frac52$. Vậy định lý đúng với $0 \le a < \frac25$: khi đó $n^{-a} \ge C n^{-2/5}$ với mọi $n$ đủ lớn. Với $a = \frac25$, hằng số $C$ có vai trò quyết định.
2. Trong bước thứ nhất. Nếu $V_p$ chứa $I$, thì $V_p$ chứa $S(I)$, và biến cố này có xác suất $p^{\lvert S \rvert}$. Nhờ thừa số này, tổng theo mọi dấu vân tay là nhỏ.
3. Tam giác. Tam giác cho giá trị lớn nhất 2, còn cả đồ thị chỉ cho $\frac{4-1}{4-2} = \frac32$.
:::

::: answer chk:hcon-applications
1. Container $\{2, 3, 4, 5\}$. Các tổng thuộc container này là $2 + 2 = 4$ và $2 + 3 = 5$.
2. Tổng của hai phần tử ít nhất là $2 \lfloor n/2 \rfloor + 2 > n$. Vậy tổng này không phải là phần tử của tập. Tập này có $n - \lfloor n/2 \rfloor = \lceil n/2 \rceil$ phần tử.
3. Một cạnh như vậy là $\{x, 2x\}$, chỉ có hai phần tử, trong khi mọi cạnh phải có ba phần tử. Ta chỉ cần mỗi tập không chứa tổng là tập độc lập. Điều này vẫn đúng nếu ta bỏ qua một số tập cấm.
:::

::: answer chk:hcon-computing
1. Khi chương trình đến $z = 2$ mà 1 đã thuộc tập, bit 2 của `sums` bằng 1, vì $1 + 1 = 2$. Vậy điều kiện kiểm tra sai, và 2 không được đưa vào tập.
2. Đỉnh $v$ có hai đỉnh kề còn mở. Câu trả lời “có” bỏ đi $v$ và hai đỉnh này.
3. Đó là $R = 20$. Với $R < 20$, thuật toán hỏi về đỉnh 1 trước tiên, và tập $\{1\}$ có dấu vân tay $\{1\}$.
:::

## Bài tập

::: solution exr:hcon-two-densities
*Đồ thị $K_{3,3}$.* Đồ thị này có 6 đỉnh và 9 cạnh, và cho $\frac{9-1}{6-2} = 2$. Một đồ thị con có 5 đỉnh có không quá 6 cạnh như $K_{2,3}$, và cho giá trị không vượt quá $\frac53$. Một đồ thị con có 4 đỉnh có không quá 4 cạnh và cho giá trị không vượt quá $\frac32$. Một đồ thị con có 3 đỉnh cho giá trị không vượt quá 1. Vậy $m_2(K_{3,3}) = 2$, và lũy thừa tương ứng là $n^{-1/2}$.

*Đồ thị $K_5$.* Một đồ thị con có $v$ đỉnh có không quá $\binom v2$ cạnh, và
$$ \frac{\binom v2 - 1}{v - 2} = \frac{(v-2)(v+1)}{2(v-2)} = \frac{v+1}{2} . $$
Giá trị này lớn nhất khi $v = 5$. Vậy $m_2(K_5) = 3$, và lũy thừa tương ứng là $n^{-1/3}$.
:::

::: solution exr:hcon-four-cycles
1. Siêu đồ thị này có $N = \binom n2$ đỉnh. Trên bốn điểm có ba chu trình độ dài 4. Vậy siêu đồ thị có $3 \binom n4$ cạnh.
2. Một cặp $xy$ nằm trong các chu trình độ dài 4 có dạng $x, y, z, w$, trong đó $z, w$ là một cách chọn có thứ tự hai điểm khác. Vậy $\Delta_1 = (n-2)(n-3)$. Hai cặp $xy, yz$ có một điểm chung nằm trong $n - 3$ chu trình, mỗi cách chọn điểm thứ tư cho một chu trình. Hai cặp không có điểm chung nằm trong 2 chu trình. Với $n \ge 5$, ta có $n - 3 \ge 2$, nên $\Delta_2 = n - 3$. Ba cạnh của một chu trình độ dài 4 tạo thành một đường đi, và chúng xác định cạnh thứ tư. Vậy $\Delta_3 = \Delta_4 = 1$.
3. Ta cần $r \le e/\Delta_1$. Mỗi đỉnh của $\mathcal{C}_n$ có bậc $\Delta_1$, nên $4 e = N \Delta_1$. Do đó điều kiện là $r \le \frac N4$, và giá trị lớn nhất là $\big\lfloor \frac14 \binom n2 \big\rfloor$.
:::

::: solution exr:hcon-maximal-five
1. Giả sử $G$ chứa một chu trình độ dài 5. Một cạnh thứ sáu là một dây của chu trình này và tạo ra một tam giác. Vậy $G$ chính là chu trình độ dài 5. Giả sử $G$ không chứa chu trình độ dài 5. Vì $G$ không chứa tam giác, nó không chứa chu trình lẻ nào, nên nó là đồ thị hai phía với hai phía $A$ và $B$. Có thể thêm mọi cạnh giữa $A$ và $B$ mà không tạo ra tam giác, nên tất cả các cạnh này đều thuộc $G$. Không phía nào rỗng, vì một đồ thị không có cạnh nào thì không tối đại.
2. Mọi đồ thị này đều là tối đại: một cạnh mới nằm trong một phía của một đồ thị hai phía đầy đủ tạo ra một tam giác với mỗi đỉnh của phía kia. Có 5 hình sao $K_{1,4}$, $\binom52 = 10$ đồ thị $K_{2,3}$ và $\frac{4!}{2} = 12$ chu trình. Tổng cộng có 27 đồ thị.
:::

::: solution exr:hcon-sum-free-four
Đó là các tập
$$ \emptyset, \ \{1\}, \ \{2\}, \ \{3\}, \ \{4\}, \ \{1, 3\}, \ \{1, 4\}, \ \{2, 3\}, \ \{3, 4\} . $$
Các cặp $\{1, 2\}$ và $\{2, 4\}$ không có mặt, vì $1 + 1 = 2$ và $2 + 2 = 4$. Một tập có ba phần tử hoặc chứa một trong hai cặp này, hoặc là $\{1, 3, 4\}$, và $1 + 3 = 4$. Vậy có 9 tập con không chứa tổng. Bốn cặp trong danh sách không nằm trong một tập nào lớn hơn.
:::

::: solution exr:hcon-path-seven
1. *Tập $\{2, 5, 7\}$.* Đỉnh đầu tiên có bậc 2 là 2, và câu trả lời là “có”. Vậy $1, 2, 3$ bị bỏ đi. Trong đường đi $4, 5, 6, 7$, đỉnh đầu tiên có bậc 2 là 5. Câu trả lời là “có”, và $4, 5, 6$ bị bỏ đi. Vậy $S = \{2, 5\}$ và $A = \{7\}$.

*Tập $\{1, 3, 7\}$.* Các câu trả lời về 2, 4 và 6 là “không”. Bây giờ các đỉnh $1, 3, 5, 7$ còn mở. Đó là bốn đỉnh không có cạnh nào giữa chúng, và ta hỏi về 1. Câu trả lời là “có”. Vậy $S = \{1\}$ và $A = \{3, 5, 7\}$.

2. Ta tìm các lần chạy khác theo cùng cách này.

| $S(I)$ | $A(I)$ | số tập độc lập $I$ |
| --- | --- | --- |
| $\emptyset$ | $\{3, 5, 7\}$ | 8 |
| $\{1\}$ | $\{3, 5, 7\}$ | 8 |
| $\{2\}$ | $\{4, 6, 7\}$ | 6 |
| $\{4\}$ | $\{1, 6, 7\}$ | 6 |
| $\{6\}$ | $\{1, 3\}$ | 4 |
| $\{2, 5\}$ | $\{7\}$ | 2 |

Tổng là 34, bằng số mọi tập độc lập của đường đi.
:::

::: solution exr:hcon-same-fingerprint
1. Nếu $J$ độc lập và $S(J) = S$, thì theo @lem:hcon-graph-container, ta có $A(J) = A$ và $S \subseteq J \subseteq S \cup A$. Vậy $J = S \cup T$ với $T = J \setminus S \subseteq A$, và $T$ độc lập.

Bây giờ cho $T \subseteq A$ là một tập độc lập, và đặt $J = S \cup T$. Các đỉnh kề của các phần tử của $S$ đã bị bỏ đi, nên không đỉnh nào của $A$ kề với một phần tử của $S$. Do đó $J$ độc lập. Ta so sánh các lần chạy cho $I$ và $J$. Một đỉnh $v$ được hỏi đến trong lần chạy cho $I$ thì bị bỏ đi, nên $v \notin A$ và $v \notin T$. Vậy $v \in J$ khi và chỉ khi $v \in S$, và điều này xảy ra khi và chỉ khi $v \in I$. Mọi câu trả lời đều giống nhau. Vậy hai lần chạy giống hệt nhau, và $S(J) = S$.

Trong bảng cho chu trình độ dài 8, ta đếm các tập con độc lập của $A(I)$. Tập $\{2, 4, 6, 8\}$ không có cạnh nào và cho $2^4 = 16$. Tập $\{3\} \cup \{5, 6, 7\}$ cho $2 \cdot 5 = 10$. Đường đi $5, 6, 7, 8$ cho 8. Tập $\{2\} \cup \{7, 8\}$ cho $2 \cdot 3 = 6$. Các tập $\{2, 4\}$ và $\{6, 7\}$ cho 4 và 3.

2. Đặt $S = S(I)$ theo quy tắc mới. Ta chứng minh rằng lần chạy cho $S$ giống hệt lần chạy cho $I$. Giả sử hai lần chạy giống nhau cho đến một bước nào đó, và gọi $M$ là tập các đỉnh bậc lớn nhất trong số các đỉnh còn mở. Nếu $M \cap I$ rỗng, thì $M \cap S$ cũng rỗng, và cả hai lần chạy lấy đỉnh đầu tiên của $M$ với câu trả lời “không”. Nếu $M \cap I$ khác rỗng, thì lần chạy cho $I$ lấy đỉnh đầu tiên $v$ của tập này và đưa $v$ vào $S$. Vậy $v \in M \cap S$. Vì $M \cap S \subseteq M \cap I$, đỉnh $v$ cũng là đỉnh đầu tiên của $M \cap S$. Vậy lần chạy cho $S$ cũng lấy đỉnh này. Do đó tập $A(I)$ là kết quả của một lần chạy chỉ dùng $S$, và container $S \cup A(I)$ được xác định bởi $S$.
:::

::: solution exr:hcon-regular
1. Tổng các bậc của các đỉnh trong $U$ là $d \lvert U \rvert$. Tổng này đếm mỗi cạnh nằm trong $U$ hai lần và mỗi cạnh từ $U$ đến $V \setminus U$ một lần. Có không quá $d(n - \lvert U \rvert)$ cạnh loại thứ hai. Vậy $2 e(G[U]) \ge d \lvert U \rvert - d (n - \lvert U \rvert)$.
2. Cho $A$ là tập các đỉnh còn mở tại một bước với $\lvert A \rvert > R$. Theo phần 1, bậc trung bình của tập này ít nhất là
$$ d \Big( 2 - \frac{n}{\lvert A \rvert} \Big) \ge d \Big( 2 - \frac{2}{1 + \varepsilon} \Big) = \frac{2 \varepsilon d}{1 + \varepsilon} \ge \varepsilon d . $$
Vậy mỗi câu trả lời “có” bỏ đi nhiều hơn $\varepsilon d$ đỉnh. Mọi đỉnh bị bỏ đi đều khác nhau. Do đó có không quá $\frac{n}{\varepsilon d}$ câu trả lời “có”.
3. Một tập độc lập được cho bởi dấu vân tay $S$ của nó và một tập con của $A(I)$, và $A(I)$ chỉ phụ thuộc vào $S$. Ta dùng $\sum_{s \le x} \binom ns \le \big( \frac{en}{x} \big)^x$ với $0 < x \le n$. Với $\varepsilon = d^{-1/2}$ và $x = \frac{n}{\sqrt d}$, số tập độc lập không vượt quá
$$ \big( e \sqrt d\, \big)^{n / \sqrt d} \cdot 2^{(1 + 1/\sqrt d)\, n/2} . $$
Vậy $\eta(d) = \frac{1}{\sqrt d} \log_2 (e \sqrt d) + \frac{1}{2 \sqrt d}$, và hàm này tiến đến 0.
4. Lấy $\frac{n}{2d}$ bản sao rời nhau của $K_{d,d}$. Mọi bậc đều bằng $d$. Mỗi bản sao có nhiều hơn $2^d$ tập độc lập, cụ thể là mọi tập con của mỗi phía trong hai phía. Vậy có ít nhất $(2^d)^{n/(2d)} = 2^{n/2}$ tập độc lập.
:::

::: solution exr:hcon-few-triangles
1. Gọi $D$ là số nhỏ nhất các cạnh cần xóa để $W$ trở thành đồ thị hai phía. Theo @lem:tstb-far
$$ \frac{1000}{6} \big( 245\,000 + D - 250\,000 \big) \le 10^6 . $$
Vậy $D \le 6000 + 5000 = 11\,000$.
2. Với $D = 0$, ta được $m \le 250\,000 + 6000 = 256\,000$.
3. Có $\binom{1000}{3} = 166\,167\,000$ tam giác, và $10^6$ chiếm khoảng $0.6$ phần trăm trong số đó.
:::

::: solution exr:hcon-lower-bound
1. Hai đỉnh trong $A$ có một đỉnh kề chung trong $B$, trừ một biến cố có xác suất $\big( \frac34 \big)^{\lvert B \rvert}$, vì mỗi $y \in B$ được nối với cả hai đỉnh với xác suất $\frac14$. Tương tự với hai đỉnh trong $B$, khi đó số mũ là $\lvert A \rvert$. Có không quá $n^2$ cặp như vậy. Vậy với xác suất ít nhất là $1 - n^2 \big( \frac34 \big)^{\lfloor n/2 \rfloor}$, hai đỉnh bất kỳ thuộc cùng một phía có một đỉnh kề chung. Khi đó đồ thị liên thông: mọi đỉnh của $A$ nằm trong một thành phần, mọi đỉnh của $B$ nằm trong một thành phần, và có một cạnh giữa $A$ và $B$.
2. Theo phần 1, với mỗi phân hoạch, trong số $2^{\lfloor n^2/4 \rfloor}$ đồ thị hai phía với hai phía này, tỉ lệ các đồ thị liên thông là $1 - o(1)$. Trong một đồ thị hai phía liên thông, hai phía được xác định bởi đồ thị. Vậy các phân hoạch khác nhau cho các đồ thị liên thông khác nhau. Số phân hoạch thành hai phía có cỡ $\lfloor n/2 \rfloor$ và $\lceil n/2 \rceil$ là $\binom{n}{\lfloor n/2 \rfloor}$ nếu $n$ lẻ, và bằng một nửa số này nếu $n$ chẵn.
3. Thừa số mới không vượt quá $2^n$, và $2^n = 2^{o(n^2)}$. Định lý không phân biệt được các thừa số như vậy.
:::

::: solution exr:hcon-density
1. Cho $H$ chứa một chu trình có $\ell$ đỉnh. Đồ thị con này cho $m_2(H) \ge \frac{\ell - 1}{\ell - 2} > 1$.
2. Đặt $v = v(H)$ và $e = e(H)$. Nếu $e \le v$, thì $\frac ev \le 1 < m_2(H)$. Cho $e > v$. Khi đó
$$ v(e - 1) - e(v - 2) = 2e - v > 0 , $$
nên $m_2(H) \ge \frac{e-1}{v-2} > \frac ev$. Bây giờ cho $F$ là một đồ thị con. Nếu $F$ có chứa chu trình, thì $m_2(H) \ge m_2(F) > \frac{e(F)}{v(F)}$, vì mỗi đồ thị con của $F$ là một đồ thị con của $H$. Nếu $F$ không chứa chu trình, thì $e(F) < v(F)$, và thương nhỏ hơn 1.
3. Gọi $\mu$ là thương lớn nhất $e(F)/v(F)$. Ngưỡng để có một bản sao của $H$ là $n^{-1/\mu}$. Theo phần 2, ngưỡng này nhỏ hơn $n^{-1/m_2(H)}$, và hai số khác nhau một thừa số là một lũy thừa của $n$. Vậy với $p \ge C n^{-1/m_2(H)}$, đồ thị ngẫu nhiên chứa các bản sao của $H$ với xác suất gần 1.
4. Theo phần 2, đồ thị $H$ không chứa chu trình, nên $\frac{e(H)}{v(H)} < 1$. Nếu $H$ có một đỉnh bậc ít nhất là 2, thì $m_2(H) \ge 1$. Vậy bậc lớn nhất là 1, và $H$ có $s \ge 1$ cạnh rời nhau. Nếu $s \ge 2$, thì hai cạnh trong số đó cho $m_2(H) \ge \frac{2-1}{4-2} = \frac12 \ge \frac{s}{v(H)}$. Nếu $s = 1$, thì $m_2(H) = 0 < \frac{1}{v(H)}$. Vậy đáp số là: đúng các đồ thị có một cạnh.
:::

::: solution exr:hcon-progression-degrees
1. Đặt $D = \big\lfloor \frac{n-1}{k-1} \big\rfloor$, là $d$ lớn nhất có thể. Với mỗi $d \le D$, có $n - (k-1)d$ cấp số cộng. Vì $(k-1) D \le n - 1$, ta có
$$ e(\mathcal{P}) = \sum_{d=1}^{D} \big( n - (k-1) d \big) = D \Big( n - \frac{(k-1)(D+1)}{2} \Big) \ge \frac{D (n - k + 2)}{2} . $$
Ta cũng có $D \ge \frac{n - 1 - (k-2)}{k-1} = \frac{n - (k-1)}{k-1}$. Vì $k - 1 \le \frac n4$, cả $n - (k-1)$ và $n - k + 2$ đều ít nhất là $\frac34 n$. Vậy $e(\mathcal{P}) \ge \frac{9 n^2}{32 (k-1)} \ge \frac{n^2}{4(k-1)}$.
2. Một số có thể là số hạng thứ nhất, thứ hai, ... hoặc thứ $k$. Với mỗi vị trí, có không quá $D$ cách chọn $d$. Vậy $\Delta_1 \le k D \le \frac{k}{k-1} n \le 2n$. Nếu một cấp số cộng chứa hai số cho trước, thì vị trí của hai số này xác định cấp số cộng đó, và có $\binom k2$ cặp vị trí. Vậy $\Delta_2 \le \binom k2$, và theo @eq:hcon-delta-falls, cận này cũng đúng với mọi $\ell \ge 2$.
3. Ta có $r \ge 1$ và $\frac{e(\mathcal{P})}{r} \ge \frac{n^2}{4(k-1)} \cdot \frac{8(k-1)}{n} = 2n$. Đó là điều kiện với $\ell = 1$. Với $\ell \ge 2$, ta có $\frac bn \ge k^2 n^{-1/(k-1)}$ và $\ell - 1 \le k - 1$. Do đó
$$ \Big( \frac bn \Big)^{\ell - 1} \frac{e(\mathcal{P})}{r} \ge 2 k^{2(\ell - 1)}\, n^{1 - (\ell-1)/(k-1)} \ge 2 k^2 \ge \binom k2 \ge \Delta_\ell(\mathcal{P}) . $$
:::

::: solution exr:hcon-count-containers
Đặt $m = m_2(H)$. Theo @cor:hcon-number, có không quá $\exp \big( C' n^{2 - 1/m} \log n \big)$ container. Với $n \ge 2$, ta có $\binom n2 \ge \frac{n^2}{4}$. Vậy cận hợp cho xác suất không vượt quá
$$ \exp \Big( C' n^{2 - 1/m} \log n - \frac{\varepsilon^2}{80}\, p n^2 \Big) . $$
Cận này tiến đến 0 nếu $p \ge C n^{-1/m} \log n$ với $C = 160\, C'/\varepsilon^2$. Vậy chứng minh ngắn này đúng với những $p$ như vậy. Định lý tốt hơn một thừa số $\log n$. Thừa số $p^{\lvert S \rvert}$ trong @lem:hcon-union bù lại cho lôgarit này.
:::

::: solution exr:hcon-two-uniform
1. Ta có $e = \frac{dN}{2}$, $\Delta_1 = d$ và $\Delta_2 = 1$. Điều kiện với $\ell = 1$ là $r \le \frac N2$, nên $r = \lfloor \frac N2 \rfloor$. Điều kiện với $\ell = 2$ là $1 \le \frac bN \cdot \frac{dN}{2r}$, tức là $b \ge \frac{2r}{d}$. Vậy $b = \lceil \frac{2r}{d} \rceil$, và số này xấp xỉ $\frac Nd$. Bổ đề cho các dấu vân tay có không quá $b$ phần tử và các container có không quá $N - 2^{-6} \lfloor \frac N2 \rfloor$ phần tử.
2. Cho $\lvert A \rvert > \frac34 N$. Theo phần 1 của @exr:hcon-regular, bậc trung bình của $G[A]$ ít nhất là $d \big( 2 - \frac{N}{\lvert A \rvert} \big) > \frac23 d$. Vậy mỗi câu trả lời “có” bỏ đi nhiều hơn $\frac23 d$ đỉnh. Trước câu trả lời “có” cuối cùng, có ít hơn $\frac N4$ đỉnh đã bị bỏ đi. Vậy $(\lvert S \rvert - 1) \cdot \frac23 d \le \frac N4$, và $\lvert S \rvert \le \frac{3N}{8d} + 1$. Container $S \cup A$ có không quá $\frac34 N + \frac{3N}{8d} + 1$ phần tử. Các cận cho $S$ trong hai phần có cùng cấp, nhưng container này nhỏ hơn nhiều.
3. Trong @alg:hcon-graph-container, các đỉnh kề của một đỉnh được chọn bị loại ngay. Vòng thứ nhất của bổ đề chỉ đưa các đỉnh đó vào một danh sách. Chúng vẫn ở trong $V$, và vẫn có thể được hỏi đến. Chúng bị loại trong vòng thứ hai. Danh sách có thể chứa một đỉnh nhiều lần. Vì vậy bổ đề cần quy tắc về các tập đầy, và phần (c) của chứng minh của @lem:hcon-round đếm những gì mà quy tắc này xóa. Phần này không có phần tương ứng trong @sec:hcon-graphs.
:::

::: solution exr:hcon-k2t
Như trong chứng minh của @thm:hcon-c4-free, chỉ cần chứng minh $g(m) \le e^{c \sqrt m}$ với mọi $m$ đủ lớn. Với các $m$ khác, ta dùng $g(m) \le 2^m$. Với $d \le \sqrt m / \log(m+1)$, có không quá $e^{\sqrt m}$ tập $I$ có $d$ phần tử. Vậy từ đây ta chỉ cần xét $d$ lớn hơn cận này.

1. Nếu $t$ phần tử của $I$ có một đỉnh kề chung $z$ trong $F_m$, thì $z$ và $u_{m+1}$ đều được nối với tất cả các phần tử này. Đó là một $K_{2,t}$. Nếu hai đỉnh của $F_m$ có $t$ đỉnh kề chung, ta cũng được một $K_{2,t}$. Một tập có nhiều hơn hai đỉnh không có nhiều đỉnh kề chung hơn hai đỉnh trong số đó.
2. Mỗi đỉnh của $F_m$ có ít nhất $D$ đỉnh kề, nên có thể chọn như vậy. Ta có $\frac{Du}{2m} \ge t$, nên $w \ge t$. Tổng của các số $\lvert U_z \rvert$ là $Du$. Các phần dư cộng lại có ít hơn $mw \le \frac{Du}{2}$ phần tử. Vậy các khối cộng lại có ít nhất $\frac{Du}{2}$ phần tử, và có ít nhất $\frac{Du}{2w}$ khối.
3. Các khối ứng với cùng một $z$ rời nhau. Một tập gồm $t$ đỉnh nằm trong các khối ứng với hai đỉnh $z$ khác nhau sẽ cho một $K_{2,t}$. Vậy mỗi cạnh nằm trong đúng một khối, và
$$ e(\mathcal{H}) \ge \frac{Du}{2w} \binom wt = \frac{Du}{2t} \binom{w-1}{t-1} . $$
Một đỉnh $x$ nằm trong không quá $D$ khối, mỗi đỉnh kề được chọn cho nhiều nhất một khối. Trong mỗi khối đó, $x$ nằm trong $\binom{w-1}{t-1}$ cạnh. Cho $\ell \ge 2$. Theo phần 1, một tập gồm $\ell$ đỉnh nằm trong không quá $t - 1$ khối, và trong mỗi khối đó, tập này nằm trong $\binom{w-\ell}{t-\ell}$ cạnh.
4. Đặt $r = \lfloor \frac{u}{2t} \rfloor$. Số này dương, vì $\frac mD \ge 1$. Khi đó $e(\mathcal{H})/r \ge D \binom{w-1}{t-1}$, và điều kiện với $\ell = 1$ đúng. Với $\ell \ge 2$, ta có
$$ \binom{w - \ell}{t - \ell} \Big/ \binom{w-1}{t-1} = \prod_{i=1}^{\ell-1} \frac{t - i}{w - i} \le \Big( \frac tw \Big)^{\ell-1} . $$
Vậy chỉ cần $\frac{t-1}{D} \big( \frac tw \big)^{\ell - 1} \le \big( \frac bu \big)^{\ell-1}$ với $2 \le \ell \le t$. Khi $m$ lớn, ta có $D \ge t - 1$. Khi đó điều kiện với $\ell = t$ là mạnh nhất, và ta lấy
$$ b = \Big\lceil \frac{tu}{w} \Big( \frac{t-1}{D} \Big)^{1/(t-1)} \Big\rceil . $$
Vì $w \ge \frac{Du}{4m}$, ta được $b \le 1 + c_1 m D^{-1 - 1/(t-1)}$ với một hằng số $c_1$. Khi $m$ lớn, ta có $D \ge \frac{\sqrt m}{2 \log(m+1)}$. Do đó
$$ b \le 1 + 4 c_1 m^{1/2 - 1/(2t-2)} \log^2(m+1) . $$
Theo phần 1, tập $I \cap U$ độc lập trong $\mathcal{H}$. Bổ đề thay $U$ bằng một container, và ít nhất $2^{-t(t+1)} r \ge 2^{-t(t+1)} \frac{u}{4t}$ đỉnh bị bỏ đi. Vậy trong mỗi bước, $\lvert U \rvert$ giảm theo một thừa số không đổi, và có không quá $c_2 \log(m+1)$ bước. Mỗi dấu vân tay có không quá $(t-1) b$ phần tử. Vậy khi $m$ lớn, tất cả các dấu vân tay cộng lại có không quá $m^{1/2 - \gamma}$ phần tử, chẳng hạn với $\gamma = \frac{1}{4t}$.
5. Ta bắt đầu với $U = V(F_m)$. Khi $m$ lớn, tập này có ít nhất $2tm/D$ đỉnh. Siêu đồ thị của mỗi bước được xác định bởi $U$, nếu ta cố định các lựa chọn trong phần 2. Vậy tập $U$ cuối cùng được xác định bởi dãy các dấu vân tay. Ta viết dãy này thành một từ, với một chữ cái mới $\ast$ ở cuối mỗi dấu vân tay. Từ này có không quá $m^{1/2 - \gamma} + c_2 \log(m+1)$ chữ cái lấy từ một bảng chữ cái gồm $m + 1$ chữ cái. Vậy khi $m$ lớn, có không quá $e^{\sqrt m}$ dãy.

Tập $I$ là một tập con của tập $U$ cuối cùng, và tập này có ít hơn $R = 2tm/D$ phần tử. Nếu $d > R$, thì không có tập $I$ nào như vậy. Nếu không, thì vì $D \ge \frac d2$, có không quá
$$ \binom{\lfloor R \rfloor}{d} \le \Big( \frac{eR}{d} \Big)^d \le \Big( \frac{4etm}{d^2} \Big)^d \le \exp \Big( \frac 2e \sqrt{4etm} \Big) $$
cách chọn $I$ với mỗi dãy. Ta lấy tổng theo không quá $c_0 \sqrt m$ giá trị của $d$. Vậy $g(m) \le e^{c \sqrt m}$, và @eq:hcon-c4-product hoàn thành chứng minh.
:::

::: solution exr:hcon-random-progressions
1. Cho $d \le \frac{\eta n}{4M}$. Một số $x$ với $(M-1) d < x \le n - (M-1) d$ nằm trong đúng $M$ cấp số cộng $Q$. Có không quá $2(M-1) d \le \frac{\eta n}{2}$ phần tử của $A$ không thuộc loại này. Vậy $\sum_Q \lvert A \cap Q \rvert \ge \frac{\eta n}{2} M$. Có không quá $n$ cấp số cộng $Q$. Những $Q$ có ít hơn $\frac \eta4 M$ phần tử của $A$ đóng góp không quá $\frac{\eta n}{4} M$ vào tổng. Vậy những $Q$ khác đóng góp ít nhất $\frac{\eta n}{4} M$, và mỗi $Q$ trong số đó đóng góp không quá $M$.
2. Với $n \ge 4M/\eta$, có ít nhất $\frac{\eta n}{8M}$ giá trị $d$. Vậy ta có ít nhất $\frac{\eta n}{8M} \cdot \frac{\eta n}{4}$ cấp số cộng $Q$ có ít nhất $\frac \eta4 M$ phần tử của $A$. Mỗi $Q$ như vậy có cấu trúc như $[M]$, nên nó chứa một cấp số cộng ba số hạng nằm trong $A$. Một cấp số cộng ba số hạng cho trước nằm trong không quá $M^2$ cấp số cộng $Q$: vị trí của hai số hạng đầu của nó trong $Q$ xác định $Q$. Vậy $A$ chứa ít nhất $\frac{\eta^2 n^2}{32 M^3}$ cấp số cộng ba số hạng.
3. Một số $v$ là số hạng giữa của không quá $\frac n2$ cấp số cộng, và là số hạng đầu hoặc số hạng cuối của không quá $\frac n2$ cấp số cộng. Vậy $\Delta_1 \le n$. Hai số nằm trong không quá 3 cấp số cộng, mỗi cặp vị trí cho nhiều nhất một cấp số cộng, và $\Delta_3 \le 1$. Ta dùng @cor:hcon-iterate với $k = 3$, $N = n$ và
$$ E = c n^2 , \qquad r = \lfloor c n \rfloor , \qquad b = \lceil \sqrt n\, \rceil , $$
trong đó $n \ge \max(9, \frac1c)$. Khi đó $\frac Er \ge n$. Các điều kiện là $n \le n$, $3 \le b$ và $1 \le \frac{b^2}{n}$, và chúng đều đúng. Vậy mỗi tập $I \subseteq [n]$ không chứa cấp số cộng ba số hạng có một tập con $S$ với $I \subseteq f(S)$, trong đó $f(S)$ chứa ít hơn $c n^2$ cấp số cộng. Theo phần 2, ta có $\lvert f(S) \rvert < \eta n = \frac \delta4 n$ với $n \ge 4M/\eta$. Với $b \le 2 \sqrt n$ và $r \ge \frac{cn}{2}$, ta được
$$ \lvert S \rvert \le 2^{12} \cdot 2 \cdot \frac{bn}{r} \le K \sqrt n , \qquad K = \frac{2^{15}}{c} . $$
4. Ta dùng @lem:hcon-union với $V = [n]$, $\alpha = 0$ và $\varepsilon = \delta$. Họ $\mathcal{I}$ gồm các tập không chứa cấp số cộng ba số hạng. Đặt $C = 400 K/\delta^3$. Với $p \ge C n^{-1/2}$, ta có $\frac{\delta^3}{400}\, p n \ge K \sqrt n \ge \lvert S \rvert$. Vậy xác suất để $V_p$ chứa một tập thuộc $\mathcal{I}$ có ít nhất $\delta p n$ phần tử không vượt quá $e^{-\delta^2 p n/40}$. Cận này tiến đến 0, vì $p n \ge C \sqrt n$.
:::

::: solution exr:hcon-two-colors
1. Cho $n \ge 6$. Lấy sáu điểm trong $[n]$ sao cho không cặp nào trong số các điểm này thuộc $D$. Tô một cặp bằng màu 1 nếu cặp đó thuộc $W_1$, và bằng màu 2 nếu không. Trong trường hợp sau, cặp đó thuộc $W_2$. Có một tam giác đơn sắc, nên sáu điểm này chứa một tam giác của $W_1$ hoặc của $W_2$. Mỗi tam giác nằm trong $\binom{n-3}{3}$ tập gồm sáu điểm, và mỗi cặp nằm trong $\binom{n-2}{4}$ tập như vậy. Do đó
$$ \binom n6 \le 2 \varepsilon n^3 \binom{n-3}{3} + \lvert D \rvert \binom{n-2}{4} . $$
Ta chia cho $\binom{n-2}{4}$ và được
$$ \lvert D \rvert \ge \frac{n(n-1)}{30} - \frac{8 \varepsilon n^3}{n-2} = \Big( \frac{1}{30} - \frac{8}{1000} + o(1) \Big) n^2 . $$
Vì $\frac{1}{30} - \frac{8}{1000} > 0.025 > \frac{1}{60}$, khẳng định đúng khi $n$ lớn.
2. Cho $G_1$ và $G_2$ là các đồ thị của hai màu, và cho $S_i$ là dấu vân tay của $G_i$. Khi đó $S_1 \cup S_2 \subseteq G(n, p)$. Mỗi cạnh của $G(n, p)$ nằm trong $f(S_1)$ hoặc trong $f(S_2)$. Vậy không cặp nào trong $D$ là cạnh của $G(n, p)$. Theo phần 1, ta có $\lvert D \rvert \ge \frac{n^2}{60}$ khi $n$ lớn.
3. Tập $D$ và tập $T = S_1 \cup S_2$ rời nhau. Vậy với $S_1$ và $S_2$ cho trước, xác suất của hai biến cố trong phần 2 là $p^{\lvert T \rvert} (1 - p)^{\lvert D \rvert} \le p^{\lvert T \rvert} e^{-p n^2/60}$. Một tập $T$ có $s$ phần tử là hợp của không quá $3^s$ cặp $(S_1, S_2)$, vì mỗi phần tử hoặc chỉ thuộc $S_1$, hoặc chỉ thuộc $S_2$, hoặc thuộc cả hai. Ta có $s \le 2 K n^{3/2}$. Tổng theo mọi cặp là cận trong bài tập.

Đặt $N = \binom n2$ và $\mu = \frac{1}{2000}$, và đặt $q = 3 \mu p N$. Ta chọn $C = 6000 K$. Với $n \ge 2$, ta có $N \ge \frac{n^2}{4}$, nên $q \ge \frac{3}{8000}\, C n^{3/2} \ge 2 K n^{3/2}$. Như trong chứng minh của @lem:hcon-union
$$ \sum_{s \le q} \binom Ns (3p)^s \le \sum_{s \le q} \frac{(3pN)^s}{s!} \le \mu^{-q} e^q = \exp \big( \mu ( 1 + \log 2000 ) \cdot 3 p N \big) . $$
Ở đây $\log 2000 < 7.7$ và $3N \le \frac32 n^2$, nên số mũ không vượt quá $0.0066\, p n^2$. Vì $\frac{1}{60} > 0.0166$, xác suất không vượt quá $e^{-0.01 p n^2}$. Cận này tiến đến 0, vì $p n^2 \ge C n^{3/2}$.
:::

::: solution exr:hcon-explicit
1. Ta có $\Delta_1 \le n$ và $\Delta_2 = \Delta_3 = 1$, và $\frac Er \ge n$. Ta cũng có $\frac bN \ge \frac{2 b}{n^2} \ge 2 n^{-1/2}$. Vậy $\frac bN \cdot n \ge 2 \sqrt n \ge 1$ và $\big( \frac bN \big)^2 n \ge 4 \ge 1$, nên @eq:hcon-iterate-condition đúng. Khi $n$ lớn, ta có $b \le 2 n^{3/2}$, $r \ge \frac12 \varepsilon' n^2$ và $N \le \frac12 n^2$. Do đó
$$ \lvert S \rvert \le 2^{12} \cdot 2 \cdot \frac{bN}{r} \le 2^{13} \cdot \frac{2 n^{3/2}}{\varepsilon'} = \frac{100 \cdot 2^{14}}{\varepsilon}\, n^{3/2} . $$
2. Cho container có $m$ cạnh. Container này có ít hơn $\varepsilon' n^3$ tam giác. Theo @lem:tstb-far với $D = 0$, ta có $m < \frac{n^2}{4} + 6 \varepsilon' n^2 = \frac{n^2}{4} + 0.06\, \varepsilon n^2$. Mặt khác
$$ \Big( \frac12 + \frac \varepsilon4 \Big) N = \frac{n^2}{4} + 0.125\, \varepsilon n^2 - \frac n4 - \frac{\varepsilon n}{8} . $$
Vậy chỉ cần $0.065\, \varepsilon n \ge \frac14 + \frac \varepsilon8$. Với $n \ge 6/\varepsilon$, vế trái ít nhất là $0.39$, và vế phải không vượt quá $0.375$.
3. Đồ thị ngẫu nhiên phải chứa $S$, và biến cố này có xác suất $p^s$. Nó cũng phải có ít nhất $\big( \frac12 + \varepsilon \big) p N - s \ge \big( \frac12 + \frac{3 \varepsilon}{4} \big) p N$ cạnh trong $f(S) \setminus S$. Hai biến cố này độc lập với nhau. Bước thứ hai trong chứng minh của @lem:hcon-union, với $\alpha = \frac12$, cho thấy xác suất của biến cố thứ hai không vượt quá $e^{-\varepsilon^2 p N/20}$.
4. Ta có $N \ge \frac{n^2}{4}$ với $n \ge 2$, nên
$$ \lambda p N \ge \frac{\varepsilon^3}{1600}\, C n^{3/2} = \frac{3 \cdot 10^9}{1600\, \varepsilon}\, n^{3/2} = \frac{1\,875\,000}{\varepsilon}\, n^{3/2} \ge \frac{1\,638\,400}{\varepsilon}\, n^{3/2} = q . $$
Đặt $q' = \lambda p N$. Với $s \le q'$, ta có $\binom Ns p^s \le \frac{(pN)^s}{s!} = \lambda^{-s} \frac{q'^s}{s!} \le \lambda^{-q'} \frac{q'^s}{s!}$. Tổng theo mọi $s$ không vượt quá $\lambda^{-q'} e^{q'}$.
5. Theo phần 4, mỗi dấu vân tay có không quá $\lambda p N \le \frac \varepsilon4 p N$ cạnh, nên phần 3 đúng với dấu vân tay đó. Tổng của các $P_S$ theo mọi dấu vân tay không vượt quá
$$ e^{-\varepsilon^2 p N/20} \Big( \frac e\lambda \Big)^{\lambda p N} \le e^{-\varepsilon^2 p N/40} , $$
vì $\lambda \big( 1 + \log \frac1\lambda \big) \le \frac{\varepsilon^2}{40}$, như trong chứng minh của @lem:hcon-union. Vì $p N \ge \frac C4 n^{3/2}$, cận này tiến đến 0.
:::

::: solution exr:hcon-count-sum-free
1. Chương trình trong @sec:hcon-computing cho các giá trị sau.

| $n$ | $s(n)$ | $n$ | $s(n)$ | $n$ | $s(n)$ | $n$ | $s(n)$ | $n$ | $s(n)$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 5 | 16 | 10 | 151 | 15 | 1400 | 20 | 9583 |
| 1 | 2 | 6 | 24 | 11 | 253 | 16 | 1954 | 21 | $15\,456$ |
| 2 | 3 | 7 | 42 | 12 | 369 | 17 | 3139 | 22 | $20\,982$ |
| 3 | 6 | 8 | 61 | 13 | 607 | 18 | 4398 | 23 | $32\,816$ |
| 4 | 9 | 9 | 108 | 14 | 847 | 19 | 6976 | 24 | $45\,417$ |

2. Với $n$ chẵn, thương tăng từ 1 khi $n = 0$ đến $4.72$ khi $n = 10$ và đến $11.09$ khi $n = 24$. Với $n$ lẻ, thương tăng từ $1.41$ khi $n = 1$ đến $5.59$ khi $n = 11$ và đến $11.33$ khi $n = 23$. Với mỗi $n$ lẻ từ 13 đến 23, thương lớn hơn các thương ứng với $n - 1$ và $n + 1$. Vậy nên xét riêng hai trường hợp này. Bảng không cho thấy rằng thương bị chặn. Việc thương bị chặn là định lý của Green và Sapozhenko.
3. Số $s(n) - s(n-1)$ đếm các tập con không chứa tổng của $[n]$ có chứa $n$. Cho $n$ lẻ. Mỗi tập gồm các số lẻ có chứa $n$ là một tập như vậy. Có $\frac{n-1}{2} = \lfloor \frac n2 \rfloor$ số lẻ nhỏ hơn $n$, nên có $2^{\lfloor n/2 \rfloor}$ tập gồm các số lẻ có chứa $n$.
:::

::: solution exr:hcon-lean-path
Các đỉnh của `SimpleGraph.pathGraph 5` là các phần tử của `Fin 5`, và hai đỉnh kề nhau khi một đỉnh đứng ngay sau đỉnh kia. Một tập đỉnh là độc lập khi và chỉ khi trong tập đó không có $i$ và $j$ nào với $i + 1 = j$. Đó là định lý thứ hai. Định lý thứ nhất dùng `decide +kernel` để đếm các tập có tính chất này trong số $2^5 = 32$ tập con. Định lý cuối cùng nối hai định lý trên với nhau.

```lean
/-- The check of the 32 subsets of the vertices. -/
theorem path_count :
    (Finset.univ.filter fun s : Finset (Fin 5) =>
      ∀ i ∈ s, ∀ j ∈ s, i.val + 1 ≠ j.val).card = 13 := by
  decide +kernel

/-- Independence in the path means that no two members follow each other. -/
theorem indep_iff (s : Finset (Fin 5)) :
    (SimpleGraph.pathGraph 5).IsIndepSet (s : Set (Fin 5)) ↔
      ∀ i ∈ s, ∀ j ∈ s, i.val + 1 ≠ j.val := by
  constructor
  · intro h i hi j hj hij
    have hne : i ≠ j := by
      rintro rfl
      omega
    exact h (Finset.mem_coe.2 hi) (Finset.mem_coe.2 hj) hne
      (SimpleGraph.pathGraph_adj.2 (Or.inl hij))
  · intro h i hi j hj _ hadj
    rcases SimpleGraph.pathGraph_adj.1 hadj with hij | hij
    · exact h i (Finset.mem_coe.1 hi) j (Finset.mem_coe.1 hj) hij
    · exact h j (Finset.mem_coe.1 hj) i (Finset.mem_coe.1 hi) hij

/-- The path with 5 vertices has exactly 13 independent sets. -/
theorem path_independent_sets :
    {s : Finset (Fin 5) |
      (SimpleGraph.pathGraph 5).IsIndepSet (s : Set (Fin 5))}.ncard = 13 := by
  simp only [indep_iff]
  rw [← path_count, ← Set.ncard_coe_finset]
  congr 1
  ext s
  simp
```
:::

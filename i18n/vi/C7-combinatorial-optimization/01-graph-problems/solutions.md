---
title: "Lời giải"
source: content/C7-combinatorial-optimization/01-graph-problems/solutions.md
source_hash: "fd995830"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:gopt-opening
1. Chi phí là 33. Còn lại bốn con đường 4 km, và ba trong số đó tạo thành tam giác BEH, nên nhiều nhất ba con đường nằm trong mạng. Thị trấn G bây giờ chỉ còn con đường FG dài 6 km. Mỗi con đường trong ba con đường còn lại có chi phí ít nhất 5. Vậy chi phí ít nhất bằng $3 \cdot 4 + 6 + 3 \cdot 5 = 33$. Các con đường BE, BH, DE, FG, AB, BC và CF đạt chi phí này.
2. Mỗi cặp có hai thị trấn, nên một cách ghép cặp phủ một số chẵn thị trấn.
3. Với năm thị trấn có $4!/2 = 12$ lộ trình. Với bốn thị trấn có $3!/2 = 3$ lộ trình: A, B, C, D và A, B, D, C và A, C, B, D.
:::

::: answer chk:gopt-instance
1. $E$ là tập các cạnh, $\mathcal{F}$ là họ các cặp ghép, $c(e)$ là trọng số của $e$, và mục tiêu là giá trị lớn nhất. Tập rỗng là một cặp ghép, nên nó chấp nhận được.
2. Có. Một cạnh có chi phí âm làm cho mạng nào cũng rẻ hơn, nên một mạng đường rẻ nhất chứa mọi cạnh như vậy. Nếu một số cạnh đó tạo thành một chu trình, thì mạng chứa chu trình này.
3. $57 = 32 + 16 + 8 + 1$ có 6 bit. Số $2^{57}$ là một chữ số 1 cùng 57 chữ số 0, nên nó có 58 bit.
:::

::: answer chk:gopt-good-algorithm
1. Có. Nó thực hiện $n - 1$ phép so sánh cho $n$ đối tượng, và mỗi số trong lần chạy đều lấy từ đầu vào.
2. Điều kiện thứ hai. Nếu mọi $x_i$ bằng 1, thì số chữ số của $y$ tăng khoảng gấp đôi ở mỗi vòng, nên sau $n$ vòng nó vào khoảng $2^n$. Điều kiện thứ nhất được thỏa mãn, với $2n$ bước số học cho $n$ số.
3. Phần tử này nằm ở hàng 3 và cột 3 sau một phần tử trụ. Theo @eq:gopt-entry, nó bằng định thức của các hàng 1, 3 và các cột 1, 3, chia cho phần tử trụ thứ nhất. Đó là $(2 \cdot 4 - 1 \cdot 1)/2 = \frac72$.
:::

::: answer chk:gopt-characterization
1. Các việc a và b cùng với người 4. Những người 1, 2 và 3 chỉ có cạnh đến a và b, và mọi cạnh khác có một đầu ở người 4.
2. Các hệ số nhân $u = (1, 1, 1)$. Tổng các vế trái là 0, và tổng các vế phải là $1 - 1 - 1 = -1$.
3. Trước hết hãy đếm. Nếu hai phía có kích thước khác nhau, thì đó là chứng chỉ. Nếu không, hãy đòi một tập $S$ những người mà cả thảy có ít hơn $\lvert S \rvert$ việc làm được, hoặc một phủ đỉnh có ít đỉnh hơn số người. Theo @thm:hall và @thm:konig, cả hai đều tồn tại nếu chương trình nói đúng.
:::

::: answer chk:gopt-value-to-solution
1. Lần tăng của AH được giữ, vì $\{AC, BH\}$ vẫn có chi phí 10, và lần tăng của BC cũng vậy. Các lần tăng của AC và BH bị rút lại. Các lần tăng của AB và CH được giữ. Kết quả là nghiệm kia, $\{AC, BH\}$.
2. Nó trả về $\emptyset$. Sau mỗi lần tăng, tập rỗng vẫn có chi phí 0, nên giá trị không bao giờ thay đổi và mọi lần tăng đều được giữ.
3. Giá trị với $c$ là một con số, và nó không nói gì về một phần tử riêng lẻ. Với mỗi phần tử, câu trả lời cho chi phí đã tăng cho biết có nghiệm tối ưu nào còn lại tránh được phần tử này hay không. Tập $S$ được tạo nên từ các câu trả lời đó.
:::

::: answer chk:gopt-ratio
1. Kích thước của nó nằm giữa 50 và 100. Cặp ghép có 50 cạnh, nên mỗi phủ có ít nhất 50 đỉnh, và tập được trả về là một phủ.
2. Cực tiểu hóa chi phí trên mọi tập gồm $n/2$ cặp. Mỗi cách ghép cặp là một tập như vậy, và các chi phí là như nhau. Trên bản đồ, năm cặp có khoảng cách 4, và không khoảng cách nào nhỏ hơn. Vậy giá trị là $4 \cdot 4 = 16$, so với 18 của cách ghép cặp tốt nhất.
3. Nếu $\operatorname{opt} < 0$ và $\rho > 1$, thì $\rho \operatorname{opt} < \operatorname{opt}$. Không tập chấp nhận được nào có chi phí nhiều nhất $\rho \operatorname{opt}$, nên ngay cả một nghiệm tối ưu cũng không có tỉ số này.
:::

::: answer chk:gopt-transform
1. Nó có $2 \cdot 8 = 16$ đỉnh và $2 \cdot 12 + 8 = 32$ cạnh.
2. Các trọng số là $-1$, $-10$ và $-1$, nên cặp ghép rỗng với trọng số 0 là tốt nhất. Mệnh đề đòi hỏi $K = 1 + 12 = 13$. Khi đó hai cạnh ngoài có trọng số $12 + 12 = 24$, và chúng là cặp ghép hoàn hảo.
3. Từ S đến T có thể đi qua P và Q với độ dài $4 + 3 + 1 = 8$, hoặc qua R và Q với độ dài $4 + 2 + 1 = 7$. Vậy khoảng cách là 7. Với Q và S, các đường đi có độ dài $3 + 4 = 7$ và $2 + 4 = 6$, nên khoảng cách là 6.
:::

::: answer chk:gopt-knapsack
1. $K = 41/5 = 8.2$, và các giá trị làm tròn là 4, 2, 3, 1 và 5. Tổng của chúng là 15, nên bảng có 16 cột.
2. Bây giờ $n = 6$, $v_{\max} = 1000$ và $K = \frac12 \cdot \frac{1000}{6} \approx 83.3$. Cả năm giá trị của các đồ vật mang được đều nhỏ hơn $K$ và làm tròn thành 0. Bảng có thể trả về tập rỗng, với giá trị 0.
3. Các giá trị là số thứ tự của các cột, nên chúng phải là số nguyên. Các trọng lượng chỉ được cộng và so sánh, và điều này làm được với mọi số hữu tỉ.
:::

::: answer chk:gopt-computing
1. Có $2^{30} = 1073741824$ tập con.
2. Không nhất thiết. Có thể có nhiều cách ghép cặp tối ưu, như trên bản đồ. Hãy so sánh giá trị của hai cách ghép cặp, và kiểm tra rằng cả hai đều chấp nhận được.
3. Với các lộ trình, thừa số là $20160 / 2520 = 8$. Với Held-Karp, nó là $3592 / 1351 \approx 2.66$.
:::

## Bài tập

::: solution exr:gopt-k8
Đỉnh thứ nhất có thể đi với một trong 7 đỉnh, đỉnh tự do đầu tiên sau đó có 5 lựa chọn, đỉnh tiếp theo có 3, và hai đỉnh cuối cùng tạo thành một cặp. Như vậy có $7 \cdot 5 \cdot 3 \cdot 1 = 105$ cặp ghép hoàn hảo. Với $2k$ đỉnh, cùng cách đếm cho
$$
(2k - 1)(2k - 3) \cdots 3 \cdot 1 = \frac{(2k)!}{2^k\, k!} .
$$
:::

::: solution exr:gopt-independent
$E$ là tập các đỉnh. Một tập $F$ chấp nhận được nếu không cạnh nào có cả hai đầu trong $F$. Mỗi chi phí là 1, và mục tiêu là giá trị lớn nhất. Đồ thị là danh sách $n$ đỉnh cùng một danh sách gồm $m$ cặp đỉnh. Kích thước của thể hiện là kích thước của đồ thị cộng với một số bit không đổi cho mỗi chi phí. Họ không bao giờ rỗng, vì $\emptyset$ là một tập độc lập.
:::

::: solution exr:gopt-half-matching
Lấy một đường đi có ba cạnh. Cạnh giữa là một cặp ghép tối đại, vì mỗi cạnh khác có chung một đầu với nó. Hai cạnh ngoài cũng là một cặp ghép.

Cho $M$ là một cặp ghép tối đại và $M'$ là một cặp ghép bất kỳ. Theo @thm:gopt-vertex-cover-two, $2 \lvert M \rvert$ đầu mút của $M$ là một phủ đỉnh. Mỗi cạnh của $M'$ có một đầu mút trong đó, và các đầu mút này khác nhau. Vậy $\lvert M' \rvert \le 2 \lvert M \rvert$.
:::

::: solution exr:gopt-path-closure
Bao đóng mêtric có các cạnh $ab = 2$, $bc = 3$, $cd = 1$, $ac = 5$, $bd = 4$ và $ad = 6$. Có ba lộ trình. Lộ trình $a, b, c, d$ có chi phí $2 + 3 + 1 + 6 = 12$, và $a, b, d, c$ có chi phí $2 + 4 + 1 + 5 = 12$. Lộ trình $a, c, b, d$ có chi phí $5 + 3 + 4 + 6 = 18$. Vậy các lộ trình ngắn nhất có chi phí 12. Cả hai đều cho hành trình khép kín $a, b, c, d, c, b, a$: đi đến đầu kia rồi quay về.
:::

::: solution exr:gopt-add-constant
Với các chi phí mới $c(e) + a$, một tập $F$ có chi phí $c(F) + a \lvert F \rvert$. Nếu mọi tập chấp nhận được có $k$ phần tử, thì mỗi chi phí tăng thêm cùng một số $ak$, và thứ tự của các tập theo chi phí không đổi.

Đường đi thay đổi trong ví dụ sau. Cho $xy = yz = 1$ và $xz = 3$. Đường đi ngắn nhất từ $x$ đến $z$ đi qua $y$ và có chi phí 2. Cộng 2 vào mỗi cạnh. Bây giờ đường đi này có chi phí 6, còn cạnh trực tiếp có chi phí 5.

Cách ghép cặp không bị ảnh hưởng, vì mỗi cách ghép cặp có $n/2$ phần tử. Lộ trình không bị ảnh hưởng, vì mỗi lộ trình có $n$ phần tử. Ba câu hỏi còn lại thì có thể bị ảnh hưởng. Ví dụ trên cho thấy điều đó với đường đi. Với mạng đường, hãy cộng $-6$ vào mỗi con đường của bản đồ. Khi đó không chi phí nào dương, và cả mười hai con đường gộp lại có chi phí $57 - 72 = -15$. Nghiệm cũ có chi phí $31 - 42 = -11$. Với cách chia nhóm, cũng cộng $-6$. Cách chia rỗng có giá trị 0, còn nghiệm cũ với mười con đường của nó có giá trị $48 - 60 = -12$.
:::

::: solution exr:gopt-rational-costs
Cho $D$ là tích các mẫu số của mọi chi phí. Các chi phí $D c(e)$ là số nguyên. Mỗi tập $F$ có chi phí mới $D c(F)$ với $D > 0$, nên các nghiệm tối ưu không đổi. Hãy chạy @alg:gopt-self-reduction với các chi phí $D c$. Nó tăng các số nguyên thêm 1, nên mỗi lần gọi có các chi phí nguyên, và nó gọi nhiều nhất $\lvert E \rvert + 1$ lần. Kết quả là một nghiệm tối ưu với $D c$, nên cũng là một nghiệm tối ưu với $c$.

Cho $L$ là kích thước của các chi phí $c$. Khi đó $D$ có nhiều nhất $L$ bit, và $D c(e)$ có nhiều nhất $2L$ bit. Một lần tăng thêm nhiều nhất một bit. Vậy các chi phí trong một lần gọi cả thảy có nhiều nhất $\lvert E \rvert (2L + 1)$ bit.
:::

::: solution exr:gopt-cover-tight
Lấy đồ thị hai phía đầy đủ $K_{k,k}$ với hai phía $X$ và $Y$. Nó liên thông và có $2k$ đỉnh. Cho $M$ là một cặp ghép tối đại. Nếu một đỉnh của $X$ còn tự do, thì cũng có một đỉnh của $Y$ còn tự do, vì $M$ phủ số đỉnh như nhau ở hai phía. Cạnh nối hai đỉnh đó có thể thêm vào $M$, và ta gặp mâu thuẫn. Vậy $M$ phủ cả $2k$ đỉnh, và thuật toán trả về tất cả các đỉnh đó.

Phía $X$ là một phủ gồm $k$ đỉnh. Một phủ cần một đầu mút của mỗi cạnh trong $k$ cạnh của $M$. Vậy $\beta(K_{k,k}) = k$, và tỉ số đúng bằng 2.
:::

::: solution exr:gopt-greedy-cover
Cho $R_i$ là tập $\lfloor k/i \rfloor$ đỉnh mới ứng với số $i$. Chúng cần $i \lfloor k/i \rfloor \le k$ đỉnh kề khác nhau, nên đồ thị tồn tại. Mỗi đỉnh của $R_i$ có $i$ cạnh, và mỗi đỉnh của $L$ có nhiều nhất một đỉnh kề trong mỗi $R_i$.

Thuật toán tham lam có thể lấy $R_k$ trước, rồi $R_{k-1}$, và cứ thế đến $R_2$. Để thấy điều này, giả sử mọi tập $R_j$ với $j > i$ đã bị xóa và còn lại một phần của $R_i$. Lúc này một đỉnh của $L$ có nhiều nhất một đỉnh kề trong mỗi tập $R_2, \dots, R_i$, nên nó có nhiều nhất $i - 1$ cạnh. Một đỉnh của $R_j$ có $j \le i$ cạnh. Vậy một đỉnh của $R_i$ có nhiều cạnh nhất, và thuật toán có thể lấy nó. Cuối cùng nó đã lấy mọi đỉnh mới, và không còn cạnh nào.

Số các đỉnh mới là
$$
\sum_{i=2}^{k} \Bigl\lfloor \frac{k}{i} \Bigr\rfloor \ge \sum_{i=2}^{k} \Bigl( \frac{k}{i} - 1 \Bigr) \ge k (H_k - 2) , \qquad H_k = 1 + \frac12 + \dots + \frac1k .
$$
Tập $L$ là một phủ gồm $k$ đỉnh. Vậy tỉ số trên đồ thị này ít nhất là $H_k - 2$, và số này tăng không bị chặn. Với $k = 60$, thuật toán có thể lấy 201 đỉnh, trong khi 60 đỉnh là đủ.
:::

::: solution exr:gopt-integer-np
Chứng chỉ cho “có” là một vectơ nguyên $x$ thỏa mãn hệ. Mỗi tọa độ có $\lvert x_j \rvert \le U$, nên kích thước của nó nhiều nhất bằng kích thước của $U$. Do đó $x$ có kích thước đa thức. Bộ kiểm tra thử xem các tọa độ có là số nguyên nằm giữa $-U$ và $U$ không, tính $Ax$ và so sánh nó với $b$. Tất cả những việc này cần thời gian đa thức.

Với “không”, một chứng chỉ phải loại trừ cả $(2U + 1)^n$ vectơ. Một vectơ $u$ như trong @prop:gopt-lp-certificate chỉ làm được điều này nếu hệ hoàn toàn không có nghiệm hữu tỉ. Hệ $2x \le 1$, $-2x \le -1$ có nghiệm hữu tỉ $\frac12$ mà không có nghiệm nguyên, nên với nó không có $u$ nào như vậy. Lập luận này không cho chứng chỉ ngắn nào khác.
:::

::: solution exr:gopt-fractions
Một bước thay một phần tử $\frac{a}{b}$ bằng
$$
\frac{a}{b} - \Bigl( \frac{p}{q} \Big/ \frac{s}{t} \Bigr) \cdot \frac{e}{f} = \frac{a\, q s f - b\, p t e}{b\, q s f} .
$$
Ở đây $\frac{p}{q}$ nằm dưới phần tử trụ $\frac{s}{t}$, và $\frac{e}{f}$ nằm trong hàng trụ. Tử số và mẫu số gồm các tích của bốn số cũ. Nếu mọi số cũ có nhiều nhất $\beta$ bit, thì một tích của bốn số có nhiều nhất $4 \beta$ bit, và hiệu có nhiều nhất $4 \beta + 1$ bit. Vậy cận đi từ $\beta$ đến $4 \beta + 1$ với mỗi phần tử trụ. Sau $k$ phần tử trụ, nó là $4^k \ell + (4^k - 1)/3$, và số này tăng theo hàm mũ của $k$.

Trong @fig:gopt-squaring, các độ dài là 5, 11, 32, 113, 437, 1741, 6955 và 27809. Từ phần tử trụ thứ ba trở đi, các thương là 3.5, 3.87, 3.98, 3.99 và 4.00. Vậy cận này mô tả tốt điều thật sự xảy ra.

Với cùng ma trận đó, @thm:gopt-gauss cùng với @eq:gopt-det-size, $r = 8$ và $B = 9$ cho nhiều nhất $8 \log_2 72 + 3 < 53$ bit cho tử số, và cũng như vậy cho mẫu số. Vậy 106 bit là đủ cho một phần tử ở dạng tối giản. Lần chạy cần 37.
:::

::: solution exr:gopt-value-table
Tổng của các giá trị là 9. Một ô trống thay cho $\infty$.

| $i$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 0 | | | | | | | | | |
| 1 | 0 | | | 4 | | | | | | |
| 2 | 0 | | 3 | 4 | | 7 | | | | |
| 3 | 0 | | 3 | 4 | 6 | 7 | 9 | 10 | | 13 |

Trong hàng cuối, giá trị lớn nhất có trọng lượng nhiều nhất 9 là 6. Đi ngược lại: $L(3, 6) \ne L(2, 6)$, nên đồ vật 3 nằm trong tập, và còn lại giá trị 2. $L(2, 2) \ne L(1, 2)$, nên đồ vật 2 nằm trong tập, và không còn lại gì. Đồ vật 2 và 3 có giá trị 6 và trọng lượng 9.
:::

::: solution exr:gopt-greedy-knapsack
Nếu mang được mọi đồ vật, thì tập tất cả các đồ vật là tối ưu. Nếu không, gọi $g$ là giá trị của các đồ vật trước $j$. Hãy cho phép lấy một phần của đồ vật. Khi đó giá trị tốt nhất đạt được bằng các đồ vật trước $j$ và một phần của đồ vật $j$ (@prop:grd-fractional-knapsack). Vậy nó nhiều nhất là $g + v_j$. Đây là một bài toán nới lỏng của bài toán đã cho, và do đó $\operatorname{opt} \le g + v_j \le 2 \max(g, v_j)$. Cả hai tập đều chấp nhận được, vì $w_j \le W$, và thuật toán trả về một tập có giá trị $\max(g, v_j)$.

Với năm đồ vật, các thương là 5.14, 5.75, 4.83, 4.67 và 5.125. Vậy thứ tự là 2, 1, 5, 3, 4. Đồ vật 2 và 1 mang được, có giá trị 59 và trọng lượng 11. Đồ vật 5 không còn mang được nữa, và nó có giá trị 41. Thuật toán trả về đồ vật 1 và 2 với giá trị 59, bằng 76 phần trăm của 78.
:::

::: solution exr:gopt-bareiss
Với $i, j > k$, gọi $D^{(k)}_{ij}$ là định thức của các hàng $1, \dots, k, i$ và các cột $1, \dots, k, j$ của $A$. Đó là một số nguyên, $D^{(0)}_{ij} = a_{ij}$, $D^{(k-1)}_{kk} = d_k$, và $D^{(n-1)}_{nn} = \det A$. Vậy chỉ cần chứng minh rằng $a^{(k)}_{ij} = D^{(k)}_{ij}$ với mọi $k$.

Cho $x^{(k)}_{ij}$ là các phần tử của phép khử thông thường không đổi hàng. Theo @eq:gopt-entry, $x^{(k)}_{ij} = D^{(k)}_{ij} / d_k$. Nói riêng, phần tử trụ thứ $k$ là $x^{(k-1)}_{kk} = d_k / d_{k-1} \ne 0$ với $k < n$, nên không cần đổi hàng. Một bước của phép khử là
$$
x^{(k)}_{ij} = x^{(k-1)}_{ij} - \frac{x^{(k-1)}_{ik}\, x^{(k-1)}_{kj}}{x^{(k-1)}_{kk}} .
$$
Nhân với $d_k = x^{(k-1)}_{kk}\, d_{k-1}$, và thay $x^{(k-1)} = D^{(k-1)} / d_{k-1}$. Ta được
$$
D^{(k)}_{ij} = d_{k-1} \bigl( x^{(k-1)}_{kk} x^{(k-1)}_{ij} - x^{(k-1)}_{ik} x^{(k-1)}_{kj} \bigr) = \frac{D^{(k-1)}_{kk} D^{(k-1)}_{ij} - D^{(k-1)}_{ik} D^{(k-1)}_{kj}}{d_{k-1}} .
$$
Vậy các số $D^{(k)}$ có cùng điểm xuất phát và cùng quy tắc với các số $a^{(k)}$, và theo quy nạp theo $k$, chúng bằng nhau.

Với ma trận của @ex:gopt-elimination, ba giai đoạn là
$$
\begin{pmatrix} 5 & 3 & -1 \\ 1 & 7 & 1 \\ 1 & -1 & 1 \end{pmatrix}, \qquad \begin{pmatrix} 16 & 3 \\ -4 & 3 \end{pmatrix}, \qquad \begin{pmatrix} 12 \end{pmatrix} .
$$
Giai đoạn thứ hai chia cho 2, chẳng hạn $(5 \cdot 7 - 1 \cdot 3)/2 = 16$. Số cuối cùng là $(16 \cdot 3 - (-4) \cdot 3)/5 = 12$, định thức của $A$.
:::

::: solution exr:gopt-some-towns
*Thuật toán.* Tính mọi khoảng cách và đường đi ngắn nhất của $G$ với $O(n^3)$ bước (@thm:gra-floyd-warshall). Lấy đồ thị đầy đủ trên $T$ với các khoảng cách làm chi phí. Với $k \ge 3$, tìm một lộ trình ngắn nhất của nó với $O(2^k k^2)$ bước (@thm:dyp-held-karp). Với $k = 2$, đi đến đỉnh kia rồi quay về. Thay mỗi cạnh bằng một đường đi ngắn nhất trong $G$.

*Chứng minh.* Kết quả là một hành trình khép kín qua $T$ với chi phí của lộ trình. Bây giờ cho $W$ là một hành trình khép kín bất kỳ ghé mọi đỉnh của $T$, và cho nó bắt đầu ở một trong các đỉnh đó. Hãy cắt $W$ tại các lần ghé đầu tiên của các đỉnh thuộc $T$. Mỗi đoạn là một hành trình giữa hai đỉnh của $T$ và có chi phí ít nhất bằng khoảng cách giữa chúng. Các đoạn cho một lộ trình của $T$, nên chi phí của $W$ ít nhất bằng chi phí của lộ trình này, và ít nhất bằng chi phí của một lộ trình ngắn nhất. Với $k = 2$, mỗi đoạn trong hai đoạn có chi phí ít nhất bằng khoảng cách.

*Ví dụ.* Với ba thị trấn chỉ có một lộ trình. Độ dài của nó là $AF + FH + HA = 11 + 14 + 5 = 30$. Một hành trình khép kín là A, C, F, C, B, H, A với $6 + 5 + 5 + 5 + 4 + 5 = 30$ km.
:::

::: solution exr:gopt-small-values
Chạy sơ đồ với $\varepsilon = 1 / (q(L) + 1)$, trong đó $q(L) \ge \operatorname{opt} \ge 0$. Tập $F$ mà nó trả về có chi phí
$$
c(F) \ge \operatorname{opt} - \varepsilon \operatorname{opt} \ge \operatorname{opt} - \frac{q(L)}{q(L) + 1} > \operatorname{opt} - 1 .
$$
Cả $c(F)$ và $\operatorname{opt}$ đều là số nguyên và $c(F) \le \operatorname{opt}$, nên $c(F) = \operatorname{opt}$. Thời gian là một đa thức theo $L$ và $1/\varepsilon = q(L) + 1$, nên nó là một đa thức theo $L$.

Với tập độc lập lớn nhất, mọi chi phí bằng 1, và $\operatorname{opt}$ nhiều nhất bằng số đỉnh, tức là nhiều nhất $L$. Tập rỗng chấp nhận được. Vậy một sơ đồ hoàn toàn đa thức sẽ giải bài toán này trong thời gian đa thức. Bài toán là NP-khó (@prop:ckl-independent-set), nên không có sơ đồ nào như vậy, trừ khi P bằng NP.
:::

::: solution exr:gopt-three-families
1. Với $\mathcal{F}_1$ và $\mathcal{F}_2$, hãy đếm các cung đi ra khỏi mỗi đỉnh hoặc đi vào nó. Với $\mathcal{F}_3$, hãy tìm một chu trình trong đồ thị đã bỏ hướng, trong đó hai cung giữa cùng hai đỉnh là một chu trình. Nếu bạn xóa bớt cung, thì không số đếm nào tăng và không chu trình nào xuất hiện. Vậy mọi tập con của một phần tử của họ cũng thuộc họ.
2. Với $\mathcal{F}_1$, hãy đi qua các cung và lấy một cung nếu đỉnh mà nó đi ra chưa có cung đi ra nào. Kết quả có một cung cho mỗi đỉnh có cung đi ra, và không phần tử nào của họ có nhiều hơn. Với $\mathcal{F}_3$, thuật toán tham lam tìm một rừng lớn nhất, như trong thuật toán Kruskal với các chi phí bằng nhau.
3. Khi bỏ hướng, một phần tử của $\mathcal{F}_3$ là một rừng. Trong $\mathcal{F}_1 \cap \mathcal{F}_2$, một đỉnh có nhiều nhất hai cung, một cung đi vào và một cung đi ra. Một cây mà mỗi đỉnh có nhiều nhất hai cạnh là một đường đi. Tại mỗi đỉnh bên trong, một cung đi vào và cung kia đi ra, nên đường đi này có hướng. Một rừng có $n$ đỉnh và $r$ cây thì có $n - r$ cạnh. Vậy tập này có $n - 1$ cung đúng khi nó là một đường đi có hướng qua mọi đỉnh.
4. Cho $D$ có $n \ge 2$ đỉnh, và xóa mọi cung đi từ một đỉnh đến chính nó. Chọn một đỉnh $s$. Thay nó bằng hai đỉnh: $s'$ nhận mọi cung đi ra khỏi $s$, và $s''$ nhận mọi cung đi vào $s$. Đồ thị mới $D'$ có $n + 1$ đỉnh. Một chu trình Hamilton của $D$ trở thành một đường đi có hướng từ $s'$ đến $s''$ qua mọi đỉnh của $D'$. Ngược lại, cho $P$ là một đường đi có hướng qua mọi đỉnh của $D'$. Không cung nào đi vào $s'$, nên $P$ bắt đầu ở đó, và không cung nào đi ra khỏi $s''$, nên $P$ kết thúc ở đó. Hãy nhập $s'$ và $s''$ lại làm một, và $P$ trở thành một chu trình Hamilton của $D$. Theo ý 3, một đường đi như vậy là một phần tử chung với $(n + 1) - 1$ cung.
5. Một thuật toán đa thức tìm phần tử chung lớn nhất sẽ trả lời câu hỏi của ý 4, và do đó sẽ quyết định được $D$ có chu trình Hamilton hay không. Bài toán này là NP-khó. Mỗi họ trong ba họ là một matroid (@def:grd-matroid). Chương 8 cho thấy hai matroid thì khác: có một thuật toán đa thức tìm phần tử chung lớn nhất của hai matroid.
:::

::: solution exr:gopt-own-map
Mỗi bản đồ có các câu trả lời riêng. Đây là một bản đồ để so sánh: bản đồ của @fig:gopt-opening không có con đường DG. Chương trình tìm ra các giá trị sau.

| Câu hỏi | Giá trị | Một nghiệm tối ưu |
| --- | --- | --- |
| đường đi từ A đến G | 17 | A, C, F, G |
| mạng đường | 33 | BE, BH, DE, AB, BC, CF, FG |
| ghép cặp | 20 | AB, CD, EH, FG |
| lộ trình | 50 | A, B, C, F, G, D, E, H |
| chia nhóm | 44 | C, E, G, H ở một phía |

Thị trấn G bây giờ chỉ có một con đường, nên lộ trình dùng khoảng cách 16 từ G đến D, và nó dài thêm 12. Với đường đi và mạng đường, các câu trả lời bằng tay của bạn có lẽ chính xác, vì bạn có thể chứng minh một cận dưới như trong @sec:gopt-opening. Với lộ trình và cách chia nhóm, bạn không có chứng minh như vậy, và sai sót vẫn bị che khuất.
:::

::: solution exr:gopt-lean-cover
```lean
import Mathlib

variable {V : Type*} {G : SimpleGraph V} {M : G.Subgraph}

/-- The vertices of a matching are at most twice as many as the vertices of a cover. -/
theorem card_verts_le [DecidableEq V] (hM : M.IsMatching) {C : Finset V}
    (hC : G.IsVertexCover C) : M.verts.ncard ≤ 2 * C.card := by
  have h1 : ∀ v ∈ M.verts, ∃ w, M.Adj v w ∧ ∀ y, M.Adj v y → y = w := fun v hv => hM hv
  choose! p hp using h1 -- `p v` is the partner of `v`
  have hsub : M.verts ⊆ ↑(C ∪ C.image p) := by
    intro v hv
    have hvw : M.Adj v (p v) := (hp v hv).1
    rcases hC (M.adj_sub hvw) with h | h
    · simpa using Or.inl h
    · have hv' : v = p (p v) := (hp _ (M.edge_vert hvw.symm)).2 v hvw.symm
      simpa using Or.inr ⟨p v, h, hv'.symm⟩
  calc M.verts.ncard ≤ (C ∪ C.image p).card := by
        rw [← Set.ncard_coe_finset]
        exact Set.ncard_le_ncard hsub (Finset.finite_toSet _)
    _ ≤ C.card + (C.image p).card := Finset.card_union_le _ _
    _ ≤ 2 * C.card := by have := Finset.card_image_le (s := C) (f := p); omega

/-- If no larger matching contains `M`, then the vertices of `M` are a cover. -/
theorem isVertexCover_verts (hM : M.IsMatching)
    (hmax : ∀ N : G.Subgraph, N.IsMatching → M ≤ N → N = M) : G.IsVertexCover M.verts := by
  intro u v huv
  by_contra! h
  have hN : (M ⊔ G.subgraphOfAdj huv).IsMatching := by
    refine hM.sup (.subgraphOfAdj huv) ?_
    rw [hM.support_eq_verts, (SimpleGraph.Subgraph.IsMatching.subgraphOfAdj huv).support_eq_verts]
    simp [Set.disjoint_right, h.1, h.2]
  have hu : u ∈ (M ⊔ G.subgraphOfAdj huv).verts := by simp
  rw [hmax _ hN le_sup_left] at hu
  exact h.1 hu
```
Định lý thứ nhất cho mỗi đỉnh của $M$ ứng với chính nó nếu nó thuộc $C$, và nếu không thì ứng với đỉnh được ghép với nó, khi đó đỉnh này thuộc $C$. Vậy các đỉnh của $M$ nằm trong $C$ cùng với các đỉnh được ghép với $C$, và cả thảy có nhiều nhất $2 \lvert C \rvert$ đỉnh. Trong định lý thứ hai, một cạnh không có đầu mút nào trong $M$ cho cặp ghép lớn hơn `M ⊔ G.subgraphOfAdj huv`. Gộp lại, chúng nói rằng: các đỉnh của một cặp ghép tối đại là một phủ, và không phủ nào có ít hơn một nửa số đỉnh đó.
:::

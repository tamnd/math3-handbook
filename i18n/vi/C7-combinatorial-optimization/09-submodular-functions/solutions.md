---
title: "Lời giải"
source: content/C7-combinatorial-optimization/09-submodular-functions/solutions.md
source_hash: "fe356f4d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:subm-opening
1. Chi phí tăng thêm của dự án 3 là 9 sau $\emptyset$, 5 sau $\{1\}$, 9 sau $\{2\}$ và 5 sau $\{1, 2\}$.
2. Lát cắt có cung $(s, 2)$ với 5 và các cung của các máy A, B, C với $6 + 4 + 5$. Tổng là $20 = 17 + 3$.
3. Chi phí tăng thêm sau $\{1, 2\}$ là 5. Vậy khoản thu phải ít nhất là 5.
4. Không. Giá trị tăng thêm đi từ 4 lên 5, nhưng trong xưởng nó chỉ có thể giảm.
:::

::: answer chk:subm-submodular
1. Chỉ với $n \le 2$. Với $n = 1$, mọi hàm đều dưới môđun, và với $n = 2$, ta có $1 + 1 \ge 0 + 0$. Với $n \ge 3$, bất đẳng thức sai với $\{1, 2\}$ và $\{2, 3\}$: $0 + 0 < 1 + 1$.
2. Hàm thứ nhất và hàm thứ ba. Hàm thứ hai trên môđun, và nó chỉ dưới môđun nếu $f$ môđun.
3. Ta có $f(S \cup T) \le f(S) + f(T) - f(\emptyset) \le f(S) + f(T)$.
4. Lấy các hàm môđun có các giá trị $0, 1, 0, 1$ và $0, 0, 1, 1$ trên $\emptyset$, 1, 2, 12. Giá trị nhỏ nhất của chúng là $0, 0, 0, 1$, và $0 + 0 < 1 + 0$.
:::

::: answer chk:subm-base
1. Dự án 2 trả 6, sau đó dự án 1 trả 4, và dự án 3 trả 5. Vậy $x = (4, 6, 5)$.
2. Các trọng số tăng theo thứ tự 2, 3, 1. Vectơ tham lam là $(1, 3, 2)$ với $wx = 5 + 3 + 8 = 16$.
3. Đúng là các hàm môđun có $f(\emptyset) = 0$. Nếu $B(f)$ là một điểm $x$, thì mọi thứ tự đều cho $x$. Mỗi tập $S$ là phần đầu của một thứ tự nào đó, nên $f(S) = x(S)$.
4. Lấy vectơ tham lam của một thứ tự giảm dần, và thay các tọa độ có trọng số âm bằng 0. Các phần tử có trọng số ít nhất bằng 0 đứng trước. Vậy giá trị là tổng của $w_e x_e$ trên các phần tử này, và không điểm nào của polymatroid có thể có giá trị lớn hơn.
:::

::: answer chk:subm-lovasz-extension
1. Với $(0.2, 0.9, 0.5)$, thứ tự là 2, 3, 1 với các giá trị tăng thêm $2, -1, -1$, nên giá trị là $1.8 - 0.5 - 0.2 = 1.1$. Với $(-1, 2, 0)$, thứ tự vẫn như vậy, và giá trị là $4 - 0 + 1 = 5$.
2. Hàm tuyến tính $w \mapsto wx$.
3. Theo @eq:subm-support, có một $x \in B(f)$ với $\hat f(w + w') = (w + w') x = wx + w'x \le \hat f(w) + \hat f(w')$.
4. Tập $\{3\}$ với giá trị 1, và các tập $\emptyset$ và $\{1, 2, 3\}$ với giá trị 0. Tập $\{1, 3\}$ có giá trị 2.
:::

::: answer chk:subm-minimization
1. Cận là $-5$. Giá trị nhỏ nhất là $-3$, nên cận cách nó 2 đơn vị.
2. Với $f$ đơn điệu, mọi điểm của $B(f)$ có các tọa độ ít nhất bằng 0, theo @eq:subm-box. Vậy $x^-(E) = 0$ với mỗi điểm đó. Giá trị lớn nhất là $0 = f(\emptyset)$, và mọi điểm đều đạt được nó.
3. Áp dụng định lý cho $f - 4$, rồi cộng 4 vào cả hai vế.
4. Khi đó không áp dụng được thuật toán tham lam của @thm:subm-greedy, vì nó cần giá trị 0 tại $\emptyset$. Bất đẳng thức của $\emptyset$ không nói gì về $x$, nên sự thay đổi này không gây hại.
:::

::: answer chk:subm-minimum-norm
1. Điểm $(2, 2, 2)$. Tích của nó với mỗi góc là $2 \cdot 6 = 12$, và đó là bình phương độ dài của nó. Mọi tọa độ đều dương, nên $\emptyset$ là tập duy nhất có giá trị nhỏ nhất.
2. Thứ tự tăng dần là 2, 3, 1, với vectơ tham lam $s = (-8, 1, 5)$. Vậy $\varepsilon = xx - xs = 30 + 16 = 46$. Các tập của thứ tự có các giá trị $0, 1, 6, -2$, và $x^-(E) = -5$, nên $\delta = 3$. Cận là $\sqrt{3 \cdot 46/2} = \sqrt{69} \approx 8.3$.
3. Khi đó $S^- = S^0$, và có đúng một tập có giá trị nhỏ nhất.
4. Với $t \ge \tfrac32$. Với $t = \tfrac32$, tập $\{1, 2\}$ có giá trị $-3 + 3 = 0$, tốt bằng $\emptyset$.
:::

::: answer chk:subm-two
1. Vectơ $(2, 1)$ được phép, và tổng của nó là 3. Với $S = \{1\}$, ta có $f_1(\{1\}) + f_2(\{2\}) = 2 + 1 = 3$, nên không có tổng nào lớn hơn.
2. Giá trị lớn nhất của $x(E)$ trên $P(f)$ là $f(E)$. Vế phải là giá trị nhỏ nhất của $f(S) + f(E \setminus S)$, và theo tính dưới môđun, nó ít nhất là $f(E) + f(\emptyset) = f(E)$.
3. Với $x_1 = x_2 = a$, ta cần $1 \le a \le 2$ và $3 \le 2a \le 4$. Vậy mọi $a$ với $\tfrac32 \le a \le 2$ đều thỏa mãn, và $(2, 2)$ là nguyên.
4. Định lý giao cần $f$ và $h$ dưới môđun. Hàm $h$ dưới môđun vì $g$ trên môđun.
:::

::: answer chk:subm-maximization
1. Cận là $1 - (\tfrac23)^3 = \tfrac{19}{27}$. Vậy giá trị tối ưu nhiều nhất là 27.
2. Nó lấy $k$ tọa độ lớn nhất, nên nó tối ưu.
3. Bất đẳng thức $f(O) \le f(S_i \cup O)$, và cả $f(S_{i+1}) \ge f(S_i)$.
4. Chừng nào hạng còn nhỏ hơn $r$, có một phần tử nào đó làm hạng tăng 1. Vậy cách chọn tham lam tìm được một cơ sở.
:::

::: answer chk:subm-computing
1. Với các số nguyên thì không có sai số làm tròn, nên chứng minh về tính tối ưu là chính xác.
2. Nhân $f$ với một mẫu số chung của các giá trị. Các tập có giá trị nhỏ nhất vẫn như cũ.
3. Ở vòng 1, các giá trị là 1 và $-1$. Vậy $s = z = (1, -2)$, $T = 1$ và $S = \{1, 2\}$. Phép thử nói $-1 + 2 < 1$, và điều này sai. Thứ tự mới là 2, 1. Ở vòng 2, các giá trị là $-1$ và $-1$, nên $s = (0, -1)$, $z = (1, -4)$ và $T = 3$. Bây giờ $-3 + 4 < 3$, và thuật toán trả về $\{1, 2\}$ với $x = (\tfrac13, -\tfrac43)$.
4. Nó đạt $41/50 = 0.82$, còn cận là $0.75$.
:::

## Bài tập

::: solution exr:subm-three-elements
Dùng phần 3 của @prop:subm-diminishing. Với $f$ và $A = \emptyset$, ba bất đẳng thức là $3 + 2 \ge 4$, $3 + 2 \ge 4$ và $2 + 2 \ge 3$. Với $A = \{1\}$, $\{2\}$, $\{3\}$, chúng là $4 + 4 \ge 4 + 3$, $4 + 3 \ge 4 + 2$ và $4 + 3 \ge 4 + 2$. Vậy $f$ dưới môđun. Hàm $g$ thì không: với $A = \{3\}$, ta có $3 + 3 < 5 + 2$.
:::

::: solution exr:subm-concave-size
Với $\lvert A \rvert = i$, phần 3 của @prop:subm-diminishing nói rằng $2g(i + 1) \ge g(i + 2) + g(i)$, nghĩa là $g(i + 2) - g(i + 1) \le g(i + 1) - g(i)$. Mỗi $i$ từ 0 đến $n - 2$ là số phần tử của một tập $A$ nào đó có hai phần tử nằm ngoài nó. Vậy tất cả các bất đẳng thức này cùng nhau nói rằng các hiệu không bao giờ tăng.
:::

::: solution exr:subm-two-corners
Thứ tự 1, 2 cho $(a, c - a)$, và thứ tự 2, 1 cho $(c - b, b)$. Đa diện là đoạn thẳng nối chúng trên đường thẳng $x_1 + x_2 = c$. Với các số đã cho, nó đi từ $(2, -2)$ đến $(-1, 1)$. Hai góc bằng nhau khi và chỉ khi $a + b = c$, và khi đó $f$ môđun.
:::

::: solution exr:subm-extension-size
Hàm $\lvert S \rvert$ là môđun với mọi tọa độ bằng 1, nên mở rộng của nó là $w_1 + \dots + w_n$. Với $\min(1, \lvert S \rvert)$, phần tử đầu tiên của thứ tự có giá trị tăng thêm 1 và mọi phần tử khác có 0. Phần tử đầu tiên có trọng số lớn nhất. Vậy mở rộng là $\max_e w_e$.
:::

::: solution exr:subm-minimizers
Gọi $m$ là giá trị nhỏ nhất. Khi đó $2m = f(S) + f(T) \ge f(S \cup T) + f(S \cap T) \ge 2m$. Vậy có dấu bằng, và cả hai giá trị ở vế phải đều là $m$.
:::

::: solution exr:subm-entropy
Với $S = \emptyset$, có một bộ giá trị đồng thời với xác suất 1, nên $H(\emptyset) = 0$. Ta chứng minh phần 3 của @prop:subm-diminishing. Gọi $z$ là bộ giá trị đồng thời của các biến trong $A$, $x$ là giá trị của $X_a$ và $y$ là giá trị của $X_b$. Viết $p(x, y, z)$, $p(x, z)$, $p(y, z)$ và $p(z)$ cho các xác suất. Khi đó
$$ H(A + a + b) + H(A) - H(A + a) - H(A + b) = \sum_{p(x,y,z) > 0} p(x, y, z) \log \frac{p(x, z) \, p(y, z)}{p(x, y, z) \, p(z)} . $$
Với $\log t \le t - 1$, tổng này nhiều nhất là
$$ \sum_{p(z) > 0} \sum_{x, y} \frac{p(x, z) \, p(y, z)}{p(z)} - 1 = \sum_{p(z) > 0} \frac{p(z) \, p(z)}{p(z)} - 1 = 0 . $$
:::

::: solution exr:subm-largest-entries
Cho $f(S) = \min(k, \lvert S \rvert)$. Hàm này dưới môđun theo @exr:subm-concave-size, vì các hiệu bằng 1 cho đến $k$ rồi bằng 0. Trong một thứ tự giảm dần của $w$, $k$ phần tử đầu tiên có giá trị tăng thêm 1 và các phần tử khác có 0. Vậy $\hat f(w) = s_k(w)$, kể cả khi có tọa độ âm. Theo @thm:subm-convex, hàm này lồi. Các góc của $B(f)$ là các vectơ $\chi^K$ với $\lvert K \rvert = k$, nên @eq:subm-support nói rằng $s_k(w) = \max \{w(K) : \lvert K \rvert = k\}$.
:::

::: solution exr:subm-uniform
Ta khẳng định rằng $B(f) = \{x : 0 \le x_e \le 1 \text{ với mọi } e, \ x(E) = r\}$. Với $x$ thuộc tập bên phải, $x(S) \le \lvert S \rvert$ và $x(S) \le x(E) = r$, nên $x \in B(f)$. Ngược lại, @eq:subm-box cho $x_e \le 1$ và $x_e \ge r - \min(r, n - 1) \ge 0$. Theo thuật toán tham lam, các góc là các vectơ $\chi^K$ với $\lvert K \rvert = r$. Điểm $x^* = (\tfrac{r}{n}, \dots, \tfrac{r}{n})$ nằm trong $B(f)$, và $x^* z = r^2/n = \lVert x^* \rVert^2$ với mỗi $z \in B(f)$. Vậy đó là điểm có chuẩn nhỏ nhất.
:::

::: solution exr:subm-matroid-base
Cho $B$ là một cơ sở. Khi đó $\chi^B(S) = \lvert B \cap S \rvert \le r(S)$ và $\chi^B(E) = r(E)$, nên $\chi^B \in B(r)$. Bây giờ lấy một góc của $B(r)$. Nó là vectơ tham lam của một thứ tự. Các tọa độ của nó là 0 hoặc 1, vì hạng tăng nhiều nhất là 1. Vậy nó là $\chi^B$ với một tập $B$ có $\lvert B \rvert = r(E)$, và $\lvert B \rvert = \chi^B(B) \le r(B)$. Vậy $B$ độc lập và có số phần tử của một cơ sở. Một đa diện lồi là bao lồi của các góc của nó, và từ đó có khẳng định.
:::

::: solution exr:subm-symmetric
Ta có $2f(S) = f(S) + f(E \setminus S) \ge f(E) + f(\emptyset) = 2f(\emptyset)$. Vậy $\emptyset$ và $E$ luôn có giá trị nhỏ nhất. Câu hỏi đáng quan tâm là giá trị nhỏ nhất của các tập khác, như với một lát cắt nhỏ nhất của một đồ thị (@exr:subm-queyranne).
:::

::: solution exr:subm-pair-order
Các đỉnh đơn lẻ có các giá trị $6, 5, 8, 5$. Với $W_1 = \{1\}$, các số là $f(\{1, v\}) - f(\{v\}) = 0, 2, 4$ với $v = 2, 3, 4$. Vậy $v_2 = 2$, và $f(\{1, 2\}) = 5$. Các số cho $v = 3$ và $v = 4$ là $-3$ và $3$. Thứ tự là 1, 2, 3, 4. Các tập chứa 4 mà không chứa 3 là $\{4\}$, $\{1, 4\}$, $\{2, 4\}$ và $\{1, 2, 4\}$ với các giá trị $5, 9, 10, 8$, và $\{4\}$ có giá trị nhỏ nhất.

Với một hàm lát cắt, $f(W + v) - f(\{v\}) = f(W) - 2u(W, v)$, trong đó $u(W, v)$ là khả năng thông qua của các cạnh giữa $W$ và $v$. Vậy số nhỏ nhất thuộc về đỉnh có liên kết mạnh nhất với $W$. Đây là thứ tự trong thuật toán của Stoer và Wagner, và phép kiểm tra trên là một trường hợp của @lem:fcut-last-two.
:::

::: solution exr:subm-costs
Cho $O$ là một tập tối ưu. Nếu không phần tử nào của $O$ bị bỏ, thì $O \subseteq S$ ở cuối, và $S$ tối ưu. Nếu không, hãy xét thời điểm đầu tiên mà một $o \in O$ nào đó bị bỏ. Gọi $a_1, \dots, a_l$ là các phần tử đã được thêm trước đó, đặt $a_{l+1} = o$ và $S_i = \{a_1, \dots, a_i\}$. Đặt $d_i = \operatorname{opt} - f(S_i)$. Khi $a_i$ được chọn, mọi phần tử của $O \setminus S_{i-1}$ vẫn còn đó, và không phần tử nào trong số đó có thương lớn hơn. Vậy
$$ d_{i-1} \le \sum_{e \in O \setminus S_{i-1}} \bigl( f(S_{i-1} + e) - f(S_{i-1}) \bigr) \le \sum_{e \in O} c_e \cdot \frac{f(S_i) - f(S_{i-1})}{c_{a_i}} \le \frac{b}{c_{a_i}} (d_{i-1} - d_i) . $$
Do đó $d_i \le (1 - c_{a_i}/b) \, d_{i-1} \le e^{-c_{a_i}/b} d_{i-1}$. Phần tử $o$ không vừa ngân sách, nên tổng các chi phí của $a_1, \dots, a_{l+1}$ lớn hơn $b$. Điều này cho $d_{l+1} \le e^{-1} \operatorname{opt}$, nên $f(S_l + o) \ge (1 - \tfrac1e) \operatorname{opt}$. Nhưng $f(S_l + o) \le f(S_l) + f(\{o\})$. Một trong hai số này ít nhất bằng nửa tổng, và tập được trả về ít nhất cũng tốt bằng cả hai.

Phần tử đơn lẻ là cần thiết: cho $f$ môđun với các giá trị 2 và $b$ cho hai phần tử có các chi phí 1 và $b$, trong đó $b > 2$. Phần tử thứ nhất có thương lớn hơn, và khi đó phần tử thứ hai không còn vừa ngân sách. Nếu không có phép so sánh cuối cùng, kết quả là 2, còn giá trị tối ưu là $b$.
:::

::: hint exr:subm-lattice
Lấy chung các phân hoạch tốt nhất của $S$ và $T$. Nếu hai tập cắt nhau mà không tập nào chứa tập kia, hãy thay chúng bằng hợp và giao của chúng. Ở cuối, các tập lớn nhất phủ những gì?
:::

::: solution exr:subm-lattice
*Phần 1.* Cho $S$ và $T$ là hợp của các phần tử rời nhau $S_i$ và của các phần tử rời nhau $T_j$ của $\mathcal{F}$. Các tập khác rỗng $S_i \cap T_j$ thuộc $\mathcal{F}$, chúng rời nhau, và hợp của chúng là $S \cap T$. Với $S \cup T$, lấy tất cả các $S_i$ và $T_j$. Chừng nào hai trong các tập còn có một phần tử chung, hãy thay chúng bằng hợp của chúng, và hợp này thuộc $\mathcal{F}$. Ở cuối, ta có các tập rời nhau thuộc $\mathcal{F}$ với hợp là $S \cup T$. Vậy $\mathcal{L}$ đóng.

Bây giờ cho các phân hoạch này là tốt nhất đối với $g(S)$ và $g(T)$, và đưa mọi tập vào một danh sách. Tổng các giá trị của chúng là $g(S) + g(T)$. Mỗi phần tử của $S \cap T$ nằm trong hai tập của danh sách, và mỗi phần tử khác của $S \cup T$ nằm trong một tập. Nếu hai tập $A$ và $B$ của danh sách có một phần tử chung và không tập nào chứa tập kia, hãy thay chúng bằng $A \cup B$ và $A \cap B$. Việc này không làm thay đổi số lần xuất hiện của phần tử nào, và tổng các giá trị không tăng. Tổng của mọi $\lvert A \rvert^2$ tăng, và chỉ có hữu hạn danh sách, nên quá trình này dừng. Khi đó hai tập bất kỳ của danh sách rời nhau, hoặc tập này chứa tập kia.

Lấy các tập tối đại của danh sách, và chỉ một bản nếu một tập xuất hiện hai lần. Chúng rời nhau, và hợp của chúng là $S \cup T$. Các tập còn lại của danh sách phủ mỗi phần tử của $S \cap T$ một lần và không phủ gì khác. Vậy chúng là một phân hoạch của $S \cap T$. Do đó $g(S \cup T) + g(S \cap T) \le g(S) + g(T)$.

*Phần 2.* Gọi $V(F)$ là tập các đầu của những cạnh trong $F$, nên $f(F) = \lvert V(F) \rvert - 1$. Hai tập $F$ và $F'$ có một cạnh chung thỏa mãn $V(F \cap F') \subseteq V(F) \cap V(F')$, nên bất đẳng thức đúng với chúng. Một phần $F_i$ của một phân hoạch có hạng nhiều nhất là $\lvert V(F_i) \rvert - 1$ trong matroid của đồ thị. Vậy tổng của một phân hoạch của $F$ ít nhất bằng tổng các hạng, và tổng các hạng ít nhất là $r(F)$. Phân hoạch thành các tập cạnh của các thành phần có tổng $r(F)$. Do đó $g$ là hàm hạng của matroid của đồ thị.
:::

::: solution exr:subm-random-quarter
*Phần 1.* Sắp thứ tự các phần tử của $A$ thành $a_1, \dots, a_m$, và gọi $A_i$ là tập gồm $i$ phần tử đầu tiên. Dựng $A(p)$ theo thứ tự này. Nếu $a_i$ thuộc $A(p)$, nó được thêm vào một tập con của $A_{i-1}$, nên giá trị tăng thêm của nó ít nhất là $h(A_i) - h(A_{i-1})$. Điều này xảy ra với xác suất $p$. Vì vậy trung bình của $h(A(p)) - h(\emptyset)$ ít nhất là $\sum_i p \, (h(A_i) - h(A_{i-1})) = p \, (h(A) - h(\emptyset))$.

*Phần 2.* Cho $O$ là một tập có giá trị lớn nhất. Các tập $X = R \cap O$ và $Y = R \setminus O$ độc lập với nhau. Với $Y$ cố định, dùng phần 1 cho $h(X) = f(X \cup Y)$ trên các tập con của $O$. Trung bình ít nhất là $\tfrac12 f(Y) + \tfrac12 f(O \cup Y) \ge \tfrac12 f(O \cup Y)$, vì $f \ge 0$. Bây giờ dùng phần 1 cho $h(Y) = f(O \cup Y)$ trên các tập con của $E \setminus O$. Trung bình của $f(O \cup Y)$ ít nhất là $\tfrac12 f(O) + \tfrac12 f(E) \ge \tfrac12 f(O)$. Kết hợp lại, ta được $\tfrac14 f(O)$.

Với một cung duy nhất từ $a$ đến $b$, cho $f(S) = 1$ nếu $a \in S$ và $b \notin S$, và $f(S) = 0$ nếu không. Hàm này dưới môđun, giá trị lớn nhất là 1, và trung bình là $\tfrac14$.
:::

::: hint exr:subm-orientation
Cho mỗi cạnh gửi một đơn vị đến một trong hai đầu của nó, và dùng @prop:flw-circulation.
:::

::: solution exr:subm-orientation
Nếu các cạnh đã được định hướng, thì mỗi cung đi vào một đỉnh, nên $d(V) = \lvert E \rvert$. Mỗi cạnh có cả hai đầu trong $U$ đi vào một đỉnh của $U$, nên $d(U) \ge \lvert E[U] \rvert$.

Ngược lại, dựng một đồ thị có hướng với một nút cho mỗi cạnh và mỗi đỉnh, và một cung có khả năng thông qua 1 từ mỗi cạnh đến mỗi đầu của nó. Cho mỗi cạnh nhu cầu $-1$ và mỗi đỉnh $v$ nhu cầu $d(v)$. Tổng của mọi nhu cầu là 0. Theo @prop:flw-circulation, có một lưu thông nguyên nếu với mọi $U \subseteq V$ và $F \subseteq E$, số $d(U) - \lvert F \rvert$ nhiều nhất bằng số cung từ $E \setminus F$ đến $U$. Gọi $k(U)$ là số cạnh có ít nhất một đầu trong $U$. Mỗi cạnh này thuộc $F$ hoặc có một cung từ $E \setminus F$ đến $U$. Vậy $\lvert F \rvert$ cộng với số các cung này ít nhất là $k(U)$, và chỉ cần biết $d(U) \le k(U)$. Nhưng $k(U) = \lvert E \rvert - \lvert E[V \setminus U] \rvert$ và $d(U) = \lvert E \rvert - d(V \setminus U)$, nên đây là điều kiện cho $V \setminus U$. Lưu thông này gửi một đơn vị từ mỗi cạnh đến một trong hai đầu của nó. Cho cạnh đi vào đầu này.

Hàm $k$ là một hàm phủ, nên nó dưới môđun. Các điều kiện là $d(U) \le k(U)$ và $d(V) = k(V)$. Vậy các vectơ $d$ là các điểm nguyên của $B(k)$.
:::

::: hint exr:subm-queyranne
Trong phần 2 có hai trường hợp. Nếu $v_{i-1} \in X$, hãy dùng giả thiết quy nạp cho $W_{i-1} \setminus X$ và đỉnh $v_i$, rồi dùng cách chọn $v_i$.
:::

::: solution exr:subm-queyranne
*Phần 1.* Ta có $h(S, T') - h(S, T) = \bigl( f(T') - f(T) \bigr) - \bigl( f(S \cup T') - f(S \cup T) \bigr)$. Cùng các phần tử ấy được thêm vào $T$ và vào tập lớn hơn $S \cup T$. Vậy hiệu này ít nhất là 0. Thứ tự lấy một $v$ có $h(W_{i-1}, \{v\})$ lớn nhất.

*Phần 2.* Với $X = \emptyset$, hai vế bằng nhau. Đây là trường hợp $i = 1$. Cho $i \ge 2$, và giả sử khẳng định đúng với $i - 1$.

*Trường hợp $v_{i-1} \notin X$.* Khi đó $X \subseteq W_{i-2}$, và khẳng định cho $i - 1$ nói rằng $f(W_{i-1}) + f(\{u\}) \le f(W_{i-1} \setminus X) + f(X + u)$. Giá trị tăng thêm của $v_i$ đối với $W_{i-1} \setminus X$ ít nhất bằng giá trị tăng thêm của nó đối với $W_{i-1}$, nên $f(W_i) - f(W_{i-1}) \le f(W_i \setminus X) - f(W_{i-1} \setminus X)$. Cộng hai bất đẳng thức.

*Trường hợp $v_{i-1} \in X$.* Khi đó $X' = W_{i-1} \setminus X$ là một tập con của $W_{i-2}$. Khẳng định cho $i - 1$, $X'$ và $v_i$ nói rằng
$$ f(W_{i-1}) + f(\{v_i\}) \le f(X) + f(W_i \setminus X) . $$
Theo cách chọn $v_i$, ta có $f(W_i) + f(\{u\}) \le f(W_{i-1} + u) + f(\{v_i\})$. Giá trị tăng thêm của $u$ giảm khi đi từ $X$ đến $W_{i-1}$, nên $f(W_{i-1} + u) \le f(W_{i-1}) + f(X + u) - f(X)$. Ba bất đẳng thức này cùng nhau cho khẳng định.

*Phần 3.* Lấy $i = n - 1$ và $u = v_n$. Khi đó $W_{n-1}$ là phần bù của $\{v_n\}$, và $W_{n-1} \setminus X$ là phần bù của $X + v_n$. Vì $f$ đối xứng, khẳng định trở thành $2f(\{v_n\}) \le 2f(X + v_n)$ với mọi $X \subseteq W_{n-2}$. Các tập $X + v_n$ này là mọi tập chứa $v_n$ mà không chứa $v_{n-1}$.

Thuật toán tìm thứ tự và ghi lại $f(\{v_n\})$. Đây là giá trị tốt nhất trong các tập tách $v_{n-1}$ và $v_n$, vì một tập và phần bù của nó có cùng giá trị. Với các tập khác, ta có thể gộp hai phần tử này thành một. Hàm mới lại đối xứng và dưới môđun. Lặp lại cho đến khi còn một phần tử, và trả về giá trị nhỏ nhất đã ghi lại. Một thứ tự của $m$ phần tử cần $O(m^2)$ câu hỏi, và có $n - 1$ thứ tự, nên $O(n^3)$ câu hỏi là đủ.

*Phần 4.* Với hàm lát cắt của một đồ thị, đây là thuật toán của @thm:fcut-stoer-wagner, theo @exr:subm-pair-order. Ở đó số $u(W, v)$ được cập nhật mà không cần câu hỏi, nên mỗi thứ tự cần ít bước hơn.
:::

::: solution exr:subm-random-cuts
`TestMinimizeTable` cho bảng sau, với một đồ thị cho mỗi cỡ. Số phần tử của tập có giá trị nhỏ nhất nằm ở hàng thứ tư.

| $n$ | 10 | 20 | 40 | 80 |
| --- | --- | --- | --- | --- |
| Số cạnh | 16 | 45 | 83 | 158 |
| Giá trị nhỏ nhất | $-1$ | $-23$ | $-91$ | $-69$ |
| Số phần tử của tập | 1 | 19 | 33 | 50 |
| Số vòng | 9 | 28 | 49 | 193 |
| Số câu hỏi | 90 | 560 | 1960 | 15440 |

Để so sánh, dựng một mạng như trong Mục 9.1. Một đỉnh $v$ có tọa độ $m_v < 0$ nhận cung $(s, v)$ với khả năng thông qua $-m_v$, và một đỉnh có $m_v > 0$ nhận cung $(v, t)$ với khả năng thông qua $m_v$. Mỗi cạnh cho hai cung. Một lát cắt có các đỉnh của $S$ ở phía của $s$ có khả năng thông qua bằng $f(S)$ trừ đi tổng của mọi tọa độ âm. Các giá trị bằng nhau trong mọi trường hợp. Số vòng nhỏ hơn nhiều so với cận của @prop:subm-rounds.
:::

::: solution exr:subm-lean-forms
Từ trái sang phải, dùng bất đẳng thức cho $A + e$ và $B$. Từ phải sang trái, thêm từng phần tử của $S \setminus T$ vào $S \cap T$ và vào $T$. Phép quy nạp chạy trên một tập $D$ gồm các phần tử nằm ngoài $T$.

```lean
import Mathlib

/-- The inequality for two sets and the falling extra value say the same. -/
theorem submodular_iff_extra {α : Type*} [DecidableEq α] (f : Finset α → ℝ) :
    (∀ S T, f (S ∪ T) + f (S ∩ T) ≤ f S + f T) ↔
      ∀ A B, A ⊆ B → ∀ e ∉ B, f (insert e B) - f B ≤ f (insert e A) - f A := by
  constructor
  · intro h A B hAB e he
    have h₁ := h (insert e A) B
    rw [Finset.insert_union, Finset.union_eq_right.mpr hAB,
      Finset.insert_inter_of_notMem he, Finset.inter_eq_left.mpr hAB] at h₁
    linarith
  · intro h S T
    have step : ∀ D : Finset α, Disjoint D T →
        f (T ∪ D) - f T ≤ f (S ∩ T ∪ D) - f (S ∩ T) := by
      intro D
      induction D using Finset.induction_on with
      | empty => simp
      | insert e D he ih =>
        intro hD
        rw [Finset.disjoint_insert_left] at hD
        have h₁ := ih hD.2
        have h₂ := h (S ∩ T ∪ D) (T ∪ D)
          (Finset.union_subset_union_left Finset.inter_subset_right) e
          (by simp [hD.1, he])
        rw [Finset.union_insert, Finset.union_insert]
        linarith
    have h₃ := step (S \ T) Finset.sdiff_disjoint
    have hU : T ∪ S \ T = S ∪ T := by
      rw [Finset.union_sdiff_self_eq_union, Finset.union_comm]
    have hS : S ∩ T ∪ S \ T = S := by
      rw [Finset.union_comm, Finset.sdiff_union_inter]
    rw [hU, hS] at h₃
    linarith
```
:::

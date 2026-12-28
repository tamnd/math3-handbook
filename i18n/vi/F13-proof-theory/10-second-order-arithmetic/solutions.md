---
title: "Lời giải"
source: content/F13-proof-theory/10-second-order-arithmetic/solutions.md
source_hash: "24cb5681"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:soar-opening

1. Ta có $c_9 = \frac{45}{64} + 2^{-7} = \frac{90}{128} + \frac{1}{128} = \frac{91}{128}$.
2. Phần còn thiếu là $\frac{45}{64} - \frac{41}{64} = \frac{1}{16}$. Các chương trình 0, 2 và 5 đã dừng rồi. Chương trình 1 sẽ mang lại $\frac{1}{4}$, và như vậy là quá nhiều. Chương trình 3 sẽ mang lại $\frac{1}{16}$, đúng bằng phần còn thiếu. Chương trình 4 sẽ mang lại $\frac{1}{32}$. Khi đó sẽ còn thiếu $\frac{1}{32}$ nữa, nhưng mọi chương trình sau chương trình số 5 cộng lại chỉ mang lại nhiều nhất $2^{-7} + 2^{-8} + \dots = \frac{1}{64}$. Vậy trong các chương trình từ 0 đến 5, chỉ chương trình 3 vẫn còn có thể dừng, và nếu khẳng định kia đúng thì nó dừng.
3. Tổng $c_s$ chỉ tính chương trình $e$ nếu $e \le s$. Nếu không có $s \ge e$ thì chương trình $e$ có thể đã dừng trong vòng $s$ bước mà số hạng của nó vẫn còn thiếu trong $c_s$.
:::

::: answer chk:soar-language

1. Đó là $\exists n \, \bigl( n \in X \wedge \forall m \, ( m \in X \rightarrow m \le n ) \bigr)$. Không có lượng từ nào trên các tập hợp, nên đây là một công thức số học. Sau $\exists n$ có một $\forall m$ không bị chặn. Vậy dạng của công thức là $\Sigma^0_2$ chứ không phải $\Sigma^0_1$.
2. Tiên đề nội hàm trong $\mathsf{RCA}_0$ cần một công thức $\Pi^0_1$ tương đương với công thức $\Sigma^0_1$ ấy, và không có công thức nào như vậy. Bổ đề cho ta, với mỗi $k$, một tập là phần ở dưới $k$. Nó không cho ta một tập chung chứa tất cả các phần.
3. Một chương trình dừng sau hữu hạn câu hỏi. Nếu mọi hiệu mà nó đã thấy đều nhiều nhất là $2^{-k + 1}$ thì một hiệu về sau vẫn có thể lớn hơn. Vậy nó có thể phát hiện rằng $x \ne y$, nhưng không bao giờ phát hiện được rằng $x = y$.
:::

::: answer chk:soar-omega-models

1. Không. Họ này chứa $\emptyset$, và $\mathbb{N}$ tính được. Vậy một iđêan Turing chứa $\mathbb{N}$, mà tập này không hữu hạn.
2. Câu ấy đúng trong họ thứ nhất, vì $K$ thuộc họ này. Câu ấy sai trong $\mathrm{REC}$.
3. Trong nửa sau. Việc $\mathcal{S}$ chứa *mọi* $Y \le_T X$ suy ra từ tiên đề nội hàm với tham số tập hợp $X$, và phép nối cần hai tham số tập hợp. Trong nửa đầu, ta phải xử lý các tham số như vậy, và ở đó tính chất 2 nối chúng thành một lời sấm.
:::

::: answer chk:soar-aca

1. Ta cần $c - c_k < 2^{-7} = \frac{1}{128}$, và $k = 3$ là số $k$ đầu tiên như vậy. Số 6 không nằm trong các số 2, 0, 5, 3.
2. Để có cận trên của các tổng: giá trị $j + 1$ mang lại nhiều nhất một số hạng mới. Nếu $f$ nhận một giá trị vô hạn lần thì các tổng sẽ không có cận trên.
3. Tập $E$ được định nghĩa bằng một công thức số học mà xét theo dạng thì không phải $\Sigma^0_1$ cũng không phải $\Pi^0_1$, nên sự tồn tại của nó cần $\mathsf{ACA}_0$. Chứng minh rằng $\sigma \in E$ có một con trong $E$ cũng dùng lược đồ thu thập cho nhiều công thức hơn các công thức $\Sigma^0_1$.
4. Một câu là đủ: $\mathsf{RCA}_0$ và “mỗi đơn ánh có một tập giá trị” chứng minh mọi tiên đề của lược đồ.
:::

::: answer chk:soar-wkl

1. Trên mức 9, chữ số của chương trình 8 phải là 0. Vậy mỗi nút trong 32 nút trên mức 8 có một con, và có 32 nút.
2. Các nút có độ dài $k$ chỉ được so sánh với các khoảng mang số $i < k$. Với $k \le i$, khoảng $(a_i, b_i)$ chưa được thử.
3. Các dãy ngay bên ngoài cây là 00, 01, 10 và 11, nên có bốn khoảng $U_{00}$, $U_{01}$, $U_{10}$ và $U_{11}$.
4. Chẳng hạn số vô tỉ $z = \frac{1}{\sqrt{2}}$. Các khoảng $(-1, a)$ với $a < z$ hữu tỉ và $(b, 2)$ với $b > z$ hữu tỉ phủ mọi số hữu tỉ thuộc $[0, 1]$. Hữu hạn khoảng trong số đó bỏ sót mọi số hữu tỉ đủ gần $z$.
:::

::: answer chk:soar-low-basis

1. Không. Chữ số 1 ở mọi vị trí từ 3 trở đi là được phép, vì chương trình 3 đòi hỏi chữ số 1 và không chương trình nào về sau đặt điều kiện. Vậy cây nhỏ hơn có nút trên mỗi mức.
2. Trong bước 4. Các câu hỏi “$T_e \cap U_e$ có hữu hạn không?” là các câu hỏi cho $X'$. Vì $X' \le_T \emptyset'$, lời sấm $\emptyset'$ trả lời được chúng.
3. Sau một bước, họ chứa những cây tính được từ một đường đi $P$ nhưng không tính được. Các cây này cũng cần có đường đi. Và đường đi mới phải có bậc thấp *cùng với* tất cả những gì đã có ở đó, vì họ này đóng đối với phép nối.
:::

::: answer chk:soar-conservation

1. Không, câu này có các biến tập hợp. (Nó chứng minh được trong $\mathsf{RCA}_0$, nhưng định lý không nói điều đó.)
2. Không ở đâu cả. Trong các phần này, mọi tập định nghĩa được đều được thêm vào, nên công thức sau khi thay thuộc lớp nào không quan trọng.
3. Có. “Chương trình dừng trên mỗi đầu vào” là một câu $\forall x \, \exists y \, \theta$ nói về các số, không có biến tập hợp. Vậy ta áp dụng được phần 1 của @thm:soar-aca-conservative.
:::

::: answer chk:soar-five

1. Từ $Y$ ta tính được $\emptyset''''$, và theo @thm:ahier-jump, tập này không tính được từ $\emptyset'''$.
2. Không. Nó nói “với mỗi cây *có* một đường đi”, nên có một lượng từ tồn tại trên các tập hợp đứng sau lượng từ với mọi. Nếu nó tương đương trong $\mathsf{RCA}_0$ với một câu $\Pi^1_1$ thì $\mathsf{RCA}_0$ sẽ chứng minh nó, theo @thm:soar-harrington.
3. Một hàm đệ quy nguyên thủy. Đó là một chứng minh trong $\mathsf{WKL}_0$. Vậy $\mathsf{PRA}$ chứng minh rằng chương trình dừng trên mỗi đầu vào (@cor:soar-friedman), và ta áp dụng được @cor:frag-primitive-recursive. Điều này dựa trên định lý của Harrington.
:::

::: answer chk:soar-computing

1. Một số hữu tỉ ở gần giới hạn $c$, với sai số nhiều nhất $2^{-e - 3}$ đối với mỗi $e$.
2. Bạn chỉ chứng tỏ được rằng chương trình không dừng trong vòng 1000 bước.
3. Điều này chưa biết được. Có thể mọi mở rộng của nó đều kết thúc ở mức 101.
:::

## Bài tập

::: solution exr:soar-five-sums
Ta có $c_0 = 0$, $c_1 = \frac{1}{4}$, $c_2 = \frac{1}{4}$, $c_3 = \frac{1}{4} + \frac{1}{16} = \frac{5}{16}$ và $c_4 = \frac{5}{16} + \frac{1}{2} + \frac{1}{32} = \frac{27}{32}$. Chương trình 3 vào tổng ở giai đoạn 3. Nó đã dừng sau 2 bước, nhưng ở giai đoạn 2 chỉ có các chương trình 0, 1 và 2 được chạy.
:::

::: solution exr:soar-primes
Công thức $2 \le n \wedge \forall a \le n \, \forall b \le n \, ( n = a \cdot b \rightarrow a = 1 \vee b = 1 )$ bị chặn, nên nó là $\Sigma^0_1$ và $\Pi^0_1$, và tiên đề nội hàm đệ quy cho ta tập này. Khi có thêm điều kiện $n \in Y$, công thức vẫn bị chặn. Vậy tập thứ nhất tồn tại theo cùng cách ấy.

Công thức $\exists p \, ( p > n \wedge p \in Y \wedge p \text{ là số nguyên tố} )$ xét theo dạng thì chỉ là $\Sigma^0_1$, nên cách ấy không dùng được. (Tập này tồn tại vì một lý do khác. Nếu các số nguyên tố trong $Y$ không có cận thì đó là tập mọi số. Nếu chúng có cận thì đó là $\emptyset$ hoặc là tập mọi số nhỏ hơn số nguyên tố lớn nhất trong $Y$.)
:::

::: solution exr:soar-four-families

1. Không. Họ này chứa $\emptyset$, và tập các số chẵn tính được, nhưng cả tập này lẫn phần bù của nó đều không hữu hạn.
2. Không. Tập $K$ thuộc họ này và $\overline{K} \le_T K$, nên $K \oplus \overline{K} \le_T K$. Nếu $K \oplus \overline{K}$ là c.e. thì $\overline{K}$ cũng là c.e. Nếu phần bù của nó là c.e. thì phần bù của phần thứ nhất cũng là c.e., và phần bù này lại là $\overline{K}$. Nhưng $\overline{K}$ không là c.e. (@thm:cenum-complement).
3. Có, đây là họ thứ hai của @ex:soar-three-ideals với $X = \emptyset'$.
4. Không. Các tập $A$ và $B$ thuộc họ này. Nếu $A \oplus B \le_T A$ thì $B \le_T A$, và điều này sai. Theo cùng cách ấy, $A \oplus B \not\le_T B$.
:::

::: solution exr:soar-total
Gọi $D$ là tập này. Nó được định nghĩa bằng “với mỗi đầu vào có một lần chạy đã kết thúc”, một công thức số học. Vậy $\mathsf{ACA}_0$ chứng minh rằng nó tồn tại, và nó có cùng các phần tử trong mỗi ω-mô hình.

Ta chỉ ra rằng $K \le_T D$. Từ $e$, ta viết ra được một chương trình quên đầu vào của mình và chạy $P_e$ trên $e$ (@thm:halt-smn). Chương trình này dừng trên mọi đầu vào khi và chỉ khi $e \in K$. Vậy $D$ trả lời được câu hỏi $e \in K$. Nếu $D$ thuộc ω-mô hình của @cor:soar-wkl-not-aca thì $K$ và $\emptyset'$ cũng thuộc mô hình ấy, nhưng mọi tập của nó đều có bậc thấp.
:::

::: solution exr:soar-chain
Nếu $X$ thuộc hợp và $Y \le_T X$ thì $X \in \mathcal{S}_i$ với một $i$ nào đó, và do đó $Y \in \mathcal{S}_i$. Nếu $X \in \mathcal{S}_i$ và $Y \in \mathcal{S}_j$ với $i \le j$ thì cả hai thuộc $\mathcal{S}_j$, và $X \oplus Y$ cũng vậy. Câu trả lời cho câu hỏi là có. Một cây 0-1 vô hạn thuộc hợp thì thuộc một $\mathcal{S}_i$ nào đó, và họ này đã chứa một đường đi.
:::

::: solution exr:soar-composition
Lấy tập mọi cặp $(n, k)$ thỏa mãn
$$ \exists m \, \bigl( f(n) = m \wedge g(m) = k \bigr) , \qquad \text{hoặc} \qquad \forall m \, \bigl( f(n) = m \rightarrow g(m) = k \bigr) . $$
Công thức thứ nhất là $\Sigma^0_1$ và công thức thứ hai là $\Pi^0_1$. Chúng tương đương, vì có đúng một $m$ với $f(n) = m$. Vậy tập này tồn tại. Với mỗi $n$, nó có đúng một cặp $(n, k)$, nên nó là một hàm.
:::

::: solution exr:soar-intermediate-value
Ta làm việc trong $\mathsf{RCA}_0$. Nếu $F(a) = 0$ với một số hữu tỉ $a$ nào đó thì ta đã xong. Giả sử không phải như vậy. Khi đó với mỗi số hữu tỉ $a$, đúng một trong hai điều $F(a) < 0$ và $F(a) > 0$ xảy ra. Cả hai công thức đều là $\Sigma^0_1$, nên tập mọi $a$ với $F(a) < 0$ tồn tại.

Đặt $a_0 = 0$ và $b_0 = 1$. Từ $a_k$ và $b_k$, lấy điểm giữa $c$. Nếu $F(c) < 0$, đặt $a_{k + 1} = c$ và $b_{k + 1} = b_k$. Nếu $F(c) > 0$, đặt $a_{k + 1} = a_k$ và $b_{k + 1} = c$. Theo @lem:soar-recursion, các dãy này tồn tại. Ta có $b_k - a_k = 2^{-k}$ và $F(a_k) < 0 < F(b_k)$. Với $k \le i$, cả $a_k$ và $a_i$ đều nằm trong $[a_k, b_k]$, nên $a_0, a_1, \dots$ là một số thực $x$, và $x \in [a_k, b_k]$ với mọi $k$.

Cho $j \ge \mu(k)$. Khi đó $|x - a_j| \le 2^{-\mu(k)}$, và do đó $F(x) \le F(a_j) + 2^{-k} < 2^{-k}$. Với $b_j$, ta được $F(x) > -2^{-k}$. Điều này đúng với mọi $k$, nên $F(x) = 0$.
:::

::: solution exr:soar-pigeonhole
Ta làm việc trong $\mathsf{RCA}_0$. Các tập $H_0 = \{ n : f(n) = 0 \}$ và $H_1 = \{ n : f(n) = 1 \}$ tồn tại. Nếu mỗi tập trong hai tập này đều rỗng hoặc có một phần tử lớn nhất thì sẽ có một số $w$ lớn hơn mọi phần tử của cả hai. Nhưng $f(w)$ là 0 hoặc 1, và đây là một mâu thuẫn. Vậy một trong hai tập khác rỗng và không có phần tử lớn nhất.

Với 3 màu, có ba tập và ba cận, và cùng lập luận ấy dùng được. Với mỗi số màu cố định, ta viết được một chứng minh như vậy. Nếu $k$ là một biến, ta có một cận cho mỗi màu nhỏ hơn $k$ và cần một cận chung cho tất cả. Đây là lược đồ thu thập cho công thức $\Pi^0_1$ “không số nào từ $y$ trở đi có màu $i$”. Ta đã dùng nó trong @ex:frag-pigeonhole, và nó không nằm trong các tiên đề của $\mathsf{RCA}_0$.
:::

::: solution exr:soar-arithmetical-sets
Dùng phần 2 của @lem:soar-definable-sets với $M = \mathbb{N}$. Mỗi số được định nghĩa bằng một hạng thức, nên các tham số từ $\mathbb{N}$ không cho ta tập nào mới. Do đó họ trong bổ đề là họ các tập số học, và nó là một mô hình của $\mathsf{ACA}_0$. Bây giờ cho $\mathcal{S}$ là một ω-mô hình nào đó của $\mathsf{ACA}_0$, và giả sử công thức $D(n)$ của $\mathcal{L}_A$ định nghĩa một tập. Công thức $D(n)$ là một công thức số học. Vậy tiên đề nội hàm cho nó đúng trong $\mathcal{S}$, và tập ấy thuộc $\mathcal{S}$.
:::

::: solution exr:soar-separation
Ta làm việc trong $\mathsf{WKL}_0$. Cho $T$ là tập mọi dãy $\sigma$ gồm các số 0 và 1 sao cho với mọi $i$ và $n$ nhỏ hơn độ dài của $\sigma$: nếu $f(i) = n$ thì $\sigma(n) = 1$, và nếu $g(i) = n$ thì $\sigma(n) = 0$. Đây là một điều kiện bị chặn, và mỗi đoạn đầu của một nút là một nút. Với mỗi $k$, tập mọi $n < k$ là giá trị của $f$ tồn tại, theo @lem:soar-bounded-sets. Dãy có độ dài $k$ nhận giá trị 1 đúng trên tập này là một nút, vì không giá trị nào của $g$ thuộc tập này. Vậy $T$ vô hạn và có một đường đi $P$. Đặt $X = \{ n : P(n) = 1 \}$. Nếu $n = f(i)$, xét một đoạn đầu của $P$ dài hơn $i$ và $n$: nó nói rằng $P(n) = 1$. Theo cùng cách ấy, $P(n) = 0$ với $n = g(i)$.

Lý thuyết $\mathsf{RCA}_0$ không chứng minh được điều này. Các tập $A$ và $B$ trong chứng minh của @thm:soar-kleene-tree là các tập giá trị của hai hàm tính được, và không tập tính được nào tách chúng. Vậy mệnh đề sai trong mô hình $\mathrm{REC}$.
:::

::: solution exr:soar-one-path
Gọi $P$ là đường đi ấy. Giả sử chương trình biết $k$ chữ số đầu tiên $\sigma$ của $P$. Một trong hai nút $\sigma 0$ và $\sigma 1$ nằm trên $P$. Nút kia chỉ có hữu hạn mở rộng trong $T$. Nếu có vô hạn mở rộng thì bổ đề König sẽ cho ta một đường đi qua nút này, và $T$ sẽ có hai đường đi. Vậy chương trình liệt kê các mức $k + 1, k + 2, \dots$ cho đến khi, trên một mức nào đó, một trong hai nút $\sigma 0$ và $\sigma 1$ không có mở rộng nào. Khi đó nút kia cho ta chữ số tiếp theo.

Trong cây Kleene, cả hai con có thể có vô hạn mở rộng. Khi đó chương trình tìm kiếm mãi mãi.
:::

::: solution exr:soar-least-upper-bound
Trước hết ta làm việc trong $\mathsf{ACA}_0$. Cho $x_0, x_1, \dots$ là một dãy có cận trên. Số lớn nhất trong hai số thực được cho bởi các số lớn nhất của những phân số của chúng. Vậy, bằng đệ quy, có dãy các số $y_k = \max(x_0, \dots, x_k)$. Dãy này không giảm và bị chặn trên, và theo @thm:soar-aca nó có một giới hạn $c$. Khi đó $x_k \le y_k \le c$ với mọi $k$. Nếu $d < c$ thì có một $y_k > d$ nào đó, và $y_k$ là một trong các số $x_0, \dots, x_k$. Vậy $d$ không phải là cận trên, và $c$ là cận trên nhỏ nhất.

Bây giờ ta làm việc trong $\mathsf{RCA}_0$ cùng với mệnh đề về cận trên nhỏ nhất. Cho $x_0 \le x_1 \le \dots$ là một dãy bị chặn trên, với cận trên nhỏ nhất $c$. Với mỗi $k$, số $c - 2^{-k}$ không phải là cận trên, nên $x_n > c - 2^{-k}$ với một $n$ nào đó, và khi đó với cả mọi $n$ lớn hơn. Vậy $c$ là giới hạn. Theo @thm:soar-aca, điều này cho ta $\mathsf{ACA}_0$.
:::

::: solution exr:soar-low-sets

1. Cho $B$ là một tập c.e. trong $X$. Theo @thm:ahier-jump, $B \le_1 X'$, nên $B \le_T X' \le_T \emptyset'$.
2. Tập $\emptyset''$ là c.e. trong $\emptyset'$ và không tính được từ $\emptyset'$, cũng theo @thm:ahier-jump. Nếu $\emptyset' \le_T X$ thì $\emptyset''$ sẽ là c.e. trong $X$. Theo phần 1, nó sẽ tính được từ $\emptyset'$, và đây là một mâu thuẫn.
3. Nếu $Y \le_T X$ thì $X \oplus Y \le_T X$, và do đó $\emptyset' \le_T X$. Điều này mâu thuẫn với phần 2.
:::

::: solution exr:soar-avoid
Ta lập luận về $\mathbb{N}$. Đặt $T_0 = T$. Giả sử đã cho cây vô hạn tính được $T_e$. Với mỗi $n$, gọi $V_n$ là tập mọi $\sigma$ sao cho chương trình $e$ với lời sấm $\sigma$ và đầu vào $n$ *không* dừng trong vòng $|\sigma|$ bước với đầu ra $C(n)$. Ở đây $C(n)$ là 1 với $n \in C$ và là 0 với $n \notin C$. Như trong @thm:soar-low-basis, các đoạn đầu của phần tử của $V_n$ cũng là phần tử của tập này.

*Khẳng định: với một $n$ nào đó, cây $T_e \cap V_n$ vô hạn.* Giả sử không có $n$ nào như vậy. Khi đó với mỗi $n$ có một mức $m$ sao cho mỗi nút của $T_e$ trên mức này làm cho chương trình $e$ dừng trên $n$ trong vòng $m$ bước với đầu ra $C(n)$. Đối với chữ số kia, không có mức nào như vậy: một nút của $T_e$ nằm cao hơn cả hai mức sẽ cho hai đầu ra. Vậy có một chương trình tìm được $C(n)$: nó đi qua các mức $m$ cho đến khi trên một mức nào đó mọi nút đều cho cùng một chữ số. Khi đó $C$ sẽ tính được, và đây là một mâu thuẫn.

Đặt $T_{e + 1} = T_e \cap V_n$ với một $n$ như vậy. Cây này tính được, vì $C(n)$ là một chữ số. Ta không cần biết đó là chữ số nào, và ta không khẳng định rằng dãy các cây là tính được. Như trong bước 2 của chứng minh của @thm:soar-low-basis, có một đường đi chung $P$ của mọi $T_e$. Nếu chương trình $e$ tính $C$ từ $P$ thì nó sẽ cho $C(n)$ trên số $n$ của bước $e$. Một đoạn đầu dài của $P$ sẽ cho thấy điều này và sẽ không thuộc $V_n$. Vậy $C \not\le_T P$.
:::

::: solution exr:soar-quarters
Ta làm việc trong $\mathsf{RCA}_0$ cùng với định lý Heine và Borel. Cho $T$ là một cây 0-1 không có đường đi, và gọi $Q_\sigma$ là đoạn của $\sigma$, có độ dài $4^{-k}$ với $\sigma$ có độ dài $k$.

*Các khoảng tạo thành một phủ.* Cho $x$ là một số thực thuộc $[0, 1]$. Có một tập cho biết, với mỗi số hữu tỉ $a$, liệu $x \le a$ hay không. Thật vậy, nếu $x$ bằng một số hữu tỉ thì ta so sánh các số hữu tỉ. Nếu $x$ không bằng số hữu tỉ nào thì $x < a$ và $a < x$ là hai công thức $\Sigma^0_1$, và đúng một trong hai công thức ấy đúng. (Không chương trình nào quyết định được ta đang ở trường hợp nào.) Bây giờ ta đi theo $x$. Cho $x \in Q_\sigma$. Nếu $\sigma$ không thuộc $T$ thì dừng. Mọi đoạn đầu ngắn hơn của $\sigma$ đều thuộc $T$, nên $\sigma$ có một khoảng trong phủ, và khoảng ấy chứa $x$. Bây giờ cho $\sigma \in T$. Nếu $x$ thuộc phần tư đầu hoặc phần tư cuối, lấy cả các đầu mút, thì dừng. Khoảng ứng với phần tư này chứa $x$. Nếu $x$ không thuộc hai phần tư ấy, lấy chữ số 0 nếu $x$ nhiều nhất bằng điểm giữa, và lấy 1 trong trường hợp còn lại, rồi đi tiếp với dãy dài hơn. Nếu quá trình này không bao giờ kết thúc thì mọi dãy ấy đều thuộc $T$, và ta được một đường đi của $T$. Nhưng $T$ không có đường đi nào. Vậy ta dừng lại, và $x$ được phủ.

*Một phần hữu hạn chặn $T$.* Có hữu hạn khoảng phủ $[0, 1]$. Lấy $m$ lớn hơn độ dài của mọi dãy ứng với chúng. Giả sử $T$ có một nút $\sigma$ có độ dài $m$. Ta chỉ ra rằng điểm giữa $z$ của $Q_\sigma$ không được phủ. Lấy $k < m$, và gọi $\rho$ là $k$ chữ số đầu tiên của $\sigma$. Tạm thời coi độ dài của $Q_\rho$ là 1, với đầu mút trái là 0.

- Đoạn $Q_\sigma$ nằm trong phần tư thứ hai hoặc phần tư thứ ba của $Q_\rho$. Nếu $m = k + 1$ thì $z$ là $\frac{3}{8}$ hoặc $\frac{5}{8}$. Nếu $m > k + 1$ thì $z$ nằm bên trong nửa ở giữa của phần tư này. Trong cả hai trường hợp, $\frac{5}{16} < z < \frac{11}{16}$. Vậy $z$ không thuộc phần tư đầu hay phần tư cuối của $\rho$, kể cả khi nới thêm $\frac{1}{16}$.
- Các khoảng khác của mức $k$ đến từ những dãy khác $\rho$. Chúng nằm bên ngoài $Q_\rho$, và cùng với phần được nới thêm, chúng lấn vào đoạn này nhiều nhất $\frac{1}{4}$. Vậy chúng không chứa $z$. Đối với các dãy ở ngoài $T$, đây là trường hợp duy nhất, vì $\rho \in T$.

Đây là một mâu thuẫn. Vậy $T$ không có nút nào trên mức $m$.
:::

::: solution exr:soar-maximum

1. Số lớn nhất trong hữu hạn số thực được cho bởi các số lớn nhất của những phân số của chúng, nên dãy các số $m_k$ tồn tại. Mỗi số hữu tỉ $b$ thuộc $[0, 1]$ cách một số $i \cdot 2^{-\mu(k)}$ nào đó nhiều nhất $2^{-\mu(k)}$. Vậy $F(b) \le m_k + 2^{-k}$. Nói riêng, $m_j \le m_k + 2^{-k}$ với mọi $j$, và do đó $|m_j - m_k| \le 2^{-k}$ với $k \le j$. Gọi $M$ là số thực mà phân số thứ $k$ của nó là phân số thứ $k + 2$ của $m_{k + 2}$. Khi đó $|M - m_k| \le 2^{-k}$. Từ $F(b) \le m_k + 2^{-k} \le M + 2 \cdot 2^{-k}$ với mọi $k$, ta được $F(b) \le M$ với $b$ hữu tỉ. Với một số thực $y$, lấy $b$ hữu tỉ gần $y$.

2. Các điều kiện đối với một đoạn đầu của $\sigma$ nằm trong số các điều kiện đối với $\sigma$. Vậy $T$ là một cây, và nó tồn tại vì ta so sánh các phân số. Cho trước $n$, có một số hữu tỉ $b = i \cdot 2^{-\mu(n)}$ với $F(b) = m_n \ge M - 2^{-n}$. Lấy $\sigma$ có độ dài $n$ với $b \in I_\sigma$. Cho $j \le n$ và $\mu(j) \le n$, và cho $a = a_j$ như trong điều kiện, với đoạn $I_\rho$. Cả $a$ và $b$ đều thuộc $I_\rho$, nên $|a - b| \le 2^{-\mu(j)}$. Do đó $F(a) \ge F(b) - 2^{-j} \ge M - 2 \cdot 2^{-j}$. Mỗi phân số trong hai phân số $F(a)_j$ và $M_j$ có sai số nhiều nhất $2^{-j}$. Vậy $F(a)_j \ge M_j - 4 \cdot 2^{-j}$, và $\sigma \in T$.

3. Cho $P$ là một đường đi, và gọi $x$ là số thực thuộc mọi đoạn $I_{P(0) \dots P(k - 1)}$. Với mỗi $j$, xét một đoạn đầu của $P$ có độ dài ít nhất $j$ và ít nhất $\mu(j)$. Nó cho ta một số hữu tỉ $a$ với $|x - a| \le 2^{-\mu(j)}$ và $F(a)_j \ge M_j - 4 \cdot 2^{-j}$. Vậy $F(x) \ge F(a) - 2^{-j} \ge M - 7 \cdot 2^{-j}$. Điều này đúng với mọi $j$, và do đó $F(x) \ge M$. Cùng với phần 1, $F(x) = M \ge F(y)$ với mọi $y$.

4. Đặt $t_i(x) = \max(0, \min(x - a_i, b_i - x))$. Hàm này dương khi và chỉ khi $x$ nằm bên trong $(a_i, b_i)$, nó nhiều nhất bằng 1, vì các khoảng có độ dài nhiều nhất $\frac{5}{3}$, và $|t_i(x) - t_i(y)| \le |x - y|$. Vậy $G = \sum_i 2^{-i} t_i$ là một hàm liên tục với $\mu(k) = k + 1$. Theo bước 1 của chứng minh từ 2 đến 1 của @thm:soar-heine-borel, các khoảng phủ $[0, 1]$, vì $T$ không có đường đi. Vậy $G(x) > 0$ với mỗi $x$. Giả sử $-G$ đạt giá trị lớn nhất tại $x$, và lấy $n$ với $G(x) > 2^{-n}$. Giả sử $T$ vô hạn. Lấy một nút $\sigma$ dài hơn mọi dãy sinh ra $n + 1$ khoảng đầu tiên. Theo bước 3 của chứng minh ấy, đầu mút trái $l$ của $J_\sigma$ không thuộc khoảng nào trong các khoảng này. Vậy $G(l) \le 2^{-n - 1} + 2^{-n - 2} + \dots = 2^{-n} < G(x)$, và đây là một mâu thuẫn. Vậy $T$ hữu hạn.
:::

::: solution exr:soar-register-tree
Các mức từ 0 đến 9 có một nút mỗi mức, và các mức 10, 11 và 12 có hai nút. Các nút của mức 12 là 110110111011 và 110110111111. Chữ số ở vị trí 9 là tự do, vì chương trình 9 dừng với đầu ra 2.

Mọi chương trình có số từ 10 đến 21 đều dừng trong vòng 3 bước, với đầu ra 0 hoặc 1. Vậy chúng cố định các chữ số của mình. Chương trình 22 không bao giờ dừng, và chữ số của nó là tự do. Mức 23 có các chữ số từ 0 đến 22, nên nó có 4 nút.
:::

::: solution exr:soar-lean-konig
Trên mức $n$ có các danh sách trong `T` có độ dài $n$. Có hữu hạn danh sách như vậy, và có ít nhất một. Phép chiếu từ mức $j$ xuống mức $i$ là `take i`. Phiên bản của bổ đề König cho các dãy như vậy cho ta một danh sách trên mỗi mức, và các danh sách này khớp với nhau. Chữ số ở vị trí $n$ của `P` là chữ số cuối cùng của danh sách trên mức $n + 1$.

```lean
import Mathlib

theorem weak_konig (T : Set (List Bool)) (closed : ∀ l ∈ T, ∀ n, l.take n ∈ T)
    (level : ∀ n, ∃ l ∈ T, l.length = n) :
    ∃ P : ℕ → Bool, ∀ n, List.ofFn (fun i : Fin n => P i) ∈ T := by
  let Node (n : ℕ) := {l : List Bool // l ∈ T ∧ l.length = n}
  have (n : ℕ) : Nonempty (Node n) := by
    obtain ⟨l, hl, hn⟩ := level n
    exact ⟨⟨l, hl, hn⟩⟩
  have (n : ℕ) : Finite (Node n) :=
    Set.Finite.to_subtype (s := {l | l ∈ T ∧ l.length = n})
      ((List.finite_length_eq Bool n).subset fun _ h => h.2)
  obtain ⟨f, hf⟩ := exists_seq_forall_proj_of_forall_finite (α := Node)
    (fun {i _} hij l => ⟨l.1.take i, closed _ l.2.1 _, by simp [l.2.2, hij]⟩)
    (fun _ l => Subtype.ext (List.take_of_length_le l.2.2.le))
    (fun _ _ _ hij _ l => Subtype.ext (by simp [List.take_take, hij]))
    (fun _ _ => Set.toFinite _)
  refine ⟨fun n => (f (n + 1)).1.getD n false, fun n => ?_⟩
  convert (f n).2.1
  refine List.ext_getElem (by simp [(f n).2.2]) fun i hi hi' => ?_
  have hin : i + 1 ≤ n := by simpa using hi
  have h := congrArg (fun l => l.1.getD i false) (hf hin)
  simp only [List.getElem_ofFn]
  rw [← h]
  simp [List.getD_eq_getElem?_getD, hi']
```
:::

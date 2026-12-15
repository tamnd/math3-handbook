---
title: Lời giải
source: content/D2-combinatorics/03-permutation-statistics/solutions.md
source_hash: "f16093c4"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pst-statistics
1. Có 9 hoán vị không điểm bất động của $[4]$, và 8 hoán vị có một điểm bất động: 4 cách chọn điểm nhân với 2 hoán vị không điểm bất động của 3 phần tử còn lại. Có 6 hoán vị có hai điểm bất động, không có hoán vị nào có ba, và có hoán vị đồng nhất. Vậy đa thức là $q^4 + 6q^2 + 8q + 9$.
2. Đạo hàm của $q(q + 1)(q + 2)(q + 3)$ chia cho chính đa thức đó là $1/q + 1/(q + 1) + 1/(q + 2) + 1/(q + 3)$. Tại $q = 1$ điều này cho trung bình $1 + 1/2 + 1/3 + 1/4 = 25/12$.
:::

::: answer chk:pst-inversions
1. $c_1 = 1$ (số 1 sau số 2), $c_2 = 2$ (số 1 và số 3 sau số 4), $c_3 = c_4 = 0$. Vậy $L(2413) = (1, 2, 0, 0)$, và các nghịch thế $(1, 3)$, $(2, 3)$, $(2, 4)$ có $3 = 1 + 2$ cặp.
2. Lần lượt lấy giá trị nhỏ thứ 5, thứ 1, thứ 3, thứ 1 và thứ 1 trong các giá trị chưa dùng: $w = 51423$, với $4 + 0 + 2 = 6$ nghịch thế.
3. $2413$ là một chu trình duy nhất $(1 \; 2 \; 4 \; 3)$, nên $(-1)^{4 - 1} = -1$, và $(-1)^{\operatorname{inv}(w)} = (-1)^3 = -1$.
:::

::: answer chk:pst-major-index
1. $\operatorname{Des}(41532) = \{1, 3, 4\}$, nên $\operatorname{des} = 3$ và $\operatorname{maj} = 8$. Các nghịch thế là 3 cặp từ số 4, 2 cặp từ số 5 và một cặp $(3, 2)$, nên $\operatorname{inv} = 6$.
2. Bắt đầu với $u = 2$. Với $x = 4$, khối là $2$ và $u = 24$. Với $x = 3$, chữ cuối 4 lớn hơn, khối là $24$, và phép dời cho $42$, nên $u = 423$. Với $x = 1$, chữ cuối 3 lớn hơn, các khối là $4$, $2$, $3$, và $u = 4231$. Khi đó $\operatorname{inv}(4231) = 5$ và $\operatorname{maj}(2431) = 2 + 3 = 5$.
:::

::: answer chk:pst-eulerian
1. $A(5, 1) = 1$, $A(5, 2) = 2 \cdot 11 + 4 \cdot 1 = 26$, $A(5, 3) = 3 \cdot 11 + 3 \cdot 11 = 66$, và theo tính đối xứng hàng là $1, 26, 66, 26, 1$, với tổng $120$.
2. $2^3 = 8$, và $1 \cdot \binom{2}{3} + 4 \cdot \binom{3}{3} + 1 \cdot \binom{4}{3} = 0 + 4 + 4 = 8$.
:::

::: answer chk:pst-fundamental-bijection
1. $w = 2431$ đưa $1 \to 2 \to 4 \to 1$ và giữ nguyên 3. Dạng chuẩn là $(3)(4 \; 1 \; 2)$, nên $\hat{w} = 3412$. Nó có 2 kỷ lục là 3 và 4, và $\operatorname{cyc}(w) = 2$. Nó có 1 điểm giảm, và $w$ có một điểm hụt là $4$, với $w_4 = 1 < 4$.
2. Cắt $21534$ trước các kỷ lục 2 và 5 của nó: $(2 \; 1)(5 \; 3 \; 4)$. Vậy $w$ đưa $1 \to 2 \to 1$ và $3 \to 4 \to 5 \to 3$, và $w = 21453$.
:::

::: answer chk:pst-patterns
1. Có: $4, 5, 3$ có dạng $231$. Không: các cặp tăng là $4 < 5$, $1 < 5$, $1 < 3$ và $1 < 2$, và không có phần tử lớn hơn nào đứng sau phần tử thứ hai của bất kỳ cặp nào trong số đó.
2. Với $4213$: đẩy 4, 2, 1; tại 3 lấy ra 1 và 2, đẩy 3; rồi lấy ra 3 và 4. Đầu ra là $1234$, nên $4213$ sắp được bằng ngăn xếp. Với $2341$: tại 3 lấy ra 2, tại 4 lấy ra 3, rồi 1 được đẩy lên trên 4 và cả hai được lấy ra. Đầu ra là $2314$, nên $2341$ không sắp được bằng ngăn xếp. Nó chứa $231$, dưới dạng $2, 3, 1$.
:::

## Bài tập

::: solution exr:pst-small-stats
| $w$ | $\operatorname{inv}$ | $\operatorname{des}$ | $\operatorname{maj}$ | $\operatorname{exc}$ | $\operatorname{cyc}$ | $\operatorname{rec}$ |
| --- | --- | --- | --- | --- | --- | --- |
| $31524$ | 4 | 2 | 4 | 2 | 1 | 2 |
| $2413$ | 3 | 1 | 2 | 2 | 1 | 2 |
| $54321$ | 10 | 4 | 10 | 2 | 3 | 1 |

Chẳng hạn, $31524$ có các điểm giảm 1 và 3, các điểm vượt 1 và 3, một chu trình duy nhất $(1 \; 3 \; 5 \; 4 \; 2)$, và các kỷ lục 3 và 5.
:::

::: solution exr:pst-lehmer-codes
1. $L(3412) = (2, 2, 0, 0)$ và $L(54321) = (4, 3, 2, 1, 0)$.
2. $(1, 2, 0, 0)$ cho $2413$, với $1 + 2 = 3$ nghịch thế. $(3, 1, 1, 0, 0)$ cho $42315$, với $3 + 1 + 1 = 5$ nghịch thế.
:::

::: solution exr:pst-eulerian-five
1. Như trong lời đáp của @chk:pst-eulerian, hàng là $1, 26, 66, 26, 1$, và $1 + 26 + 66 + 26 + 1 = 120 = 5!$.
2. Giả sử điểm giảm duy nhất ở vị trí $k$, và đặt $S = \{w_1, \dots, w_k\}$. Cả hai phần đều tăng, nên $w$ liệt kê $S$ theo thứ tự tăng rồi liệt kê phần còn lại theo thứ tự tăng. Ngược lại, mỗi tập $S$ với $\emptyset \ne S \ne [n]$ cho một từ như vậy, và từ đó có một điểm giảm trừ khi $S = [k]$ với $k$ là cỡ của nó. Có $2^n - 2$ tập như vậy, và $n - 1$ tập trong số đó có dạng $[k]$. Vậy $A(n, 2) = 2^n - 2 - (n - 1) = 2^n - n - 1$.
:::

::: solution exr:pst-distributions
Trên $S_5$, $\operatorname{inv}$ và $\operatorname{maj}$ đều cho $1, 4, 9, 15, 20, 22, 20, 15, 9, 4, 1$, các hệ số của $(1 + q)(1 + q + q^2)(1 + q + q^2 + q^3)(1 + \dots + q^4)$. Trên $S_6$ cả hai đều cho $1, 5, 14, 29, 49, 71, 90, 101, 101, 90, 71, 49, 29, 14, 5, 1$. Thống kê $\operatorname{des}$ cho $1, 26, 66, 26, 1$ trên $S_5$ và $1, 57, 302, 302, 57, 1$ trên $S_6$, tức hàng 5 và hàng 6 của tam giác Euler.
:::

::: solution exr:pst-inverse-inversions
Cho $(i, j)$ là một nghịch thế của $w$, nên $i < j$ và $w_i > w_j$. Đặt $a = w_j$ và $b = w_i$. Khi đó $a < b$ và $w^{-1}(a) = j > i = w^{-1}(b)$, nên $(a, b)$ là một nghịch thế của $w^{-1}$. Ánh xạ $(i, j) \mapsto (w_j, w_i)$ có ánh xạ ngược $(a, b) \mapsto (w^{-1}(b), w^{-1}(a))$, theo cùng lập luận cho $w^{-1}$. Vậy $\operatorname{inv}(w^{-1}) = \operatorname{inv}(w)$. Đồ thị điểm của $w^{-1}$ là đồ thị điểm của $w$ lấy đối xứng qua đường chéo, và một đoạn đi xuống từ trái sang phải vẫn đi xuống sau phép đối xứng.
:::

::: solution exr:pst-average-inversions
1. Cố định các vị trí $i < j$. Phép đổi chỗ các giá trị ở vị trí $i$ và $j$ là một song ánh của $S_n$ đưa các $w$ với $w_i > w_j$ đến các hoán vị với $w_i < w_j$. Vậy $(i, j)$ là nghịch thế của đúng $n!/2$ hoán vị. Cộng trên $\binom{n}{2}$ cặp: tổng của $\operatorname{inv}(w)$ là $\binom{n}{2} n!/2$, và trung bình là $n (n - 1)/4$.
2. Đạo hàm của một tích chia cho chính tích đó là tổng các $f_i'/f_i$. Với $f_i = 1 + q + \dots + q^{i-1}$, tại $q = 1$, $f_i'(1)/f_i(1) = (0 + 1 + \dots + (i - 1))/i = (i - 1)/2$. Tổng trên $i = 1, \dots, n$ là $n (n - 1)/4$.
:::

::: solution exr:pst-sign-sum
Với $n \ge 2$ tích @eq:pst-inversion-gf có thừa số $1 + q$, bằng 0 tại $q = -1$. Vậy $\sum_{w \in S_n} (-1)^{\operatorname{inv}(w)} = 0$: số hoán vị chẵn bằng số hoán vị lẻ, mỗi loại $n!/2$. Theo @eq:pst-macmahon đa thức của $\operatorname{maj}$ là cùng tích đó, nên điều tương tự đúng với tính chẵn lẻ của chỉ số chính.
:::

::: solution exr:pst-des-gf
Nhân @eq:pst-eulerian-rec với $x^k$ và cộng theo $k$. Số hạng thứ nhất cho $\sum_k k \, A(n - 1, k) x^k = x A_{n-1}'(x)$. Ở số hạng thứ hai, đặt $j = k - 1$: $\sum_j (n - j) A(n - 1, j) x^{j+1} = n x A_{n-1}(x) - x^2 A_{n-1}'(x)$. Tổng là $n x A_{n-1}(x) + x (1 - x) A_{n-1}'(x)$. Các bước có thể đọc ngược lại, vì các hệ số của đa thức xác định chúng. Với $n = 4$: $4x (x + 4x^2 + x^3) = 4x^2 + 16x^3 + 4x^4$ và $x (1 - x)(1 + 8x + 3x^2) = x + 7x^2 - 5x^3 - 3x^4$, với tổng $A_4(x) = x + 11x^2 + 11x^3 + x^4$.
:::

::: solution exr:pst-squares
1. Với $A_2(x) = x + x^2$ và $A_3(x) = x + 4x^2 + x^3$, $\sum_m m^2 x^m = (x + x^2)/(1 - x)^3$ và $\sum_m m^3 x^m = (x + 4x^2 + x^3)/(1 - x)^4$. Theo @prop:gf-negative-powers, $1/(1 - x)^4 = \sum_j \binom{j + 3}{3} x^j$, nên hệ số của $x^3$ là $\binom{5}{3} + 4 \binom{4}{3} + \binom{3}{3} = 10 + 16 + 1 = 27 = 3^3$.
2. Nhân với $1/(1 - x)$ biến một chuỗi thành chuỗi các tổng riêng của nó. Vậy $\sum_m \bigl(\sum_{k \le m} k^2\bigr) x^m = (x + x^2)/(1 - x)^4$. Hệ số của $x^m$ là $\binom{m + 2}{3} + \binom{m + 1}{3}$. Với $m = 3$: $10 + 4 = 14 = 1 + 4 + 9$.
:::

::: solution exr:pst-avoiders-four
1. $1234$, $2134$, $2314$, $2341$, $3124$, $3214$, $3241$, $3412$, $3421$, $4123$, $4213$, $4231$, $4312$, $4321$.
2. $3412 = L \, 4 \, R$ với $L = 3$ và $R = 12$. $L$ chuẩn hóa thành $1$, với đường $UD$. $R = 12 = L' \, 2$ với $L' = 1$, nên $D(R) = U \, UD \, D$. Vậy $D(3412) = U \, UD \, D \, UUDD = UUDDUUDD$.
:::

::: hint exr:pst-last-letter
Theo @thm:pst-foata, $F$ là một song ánh của $S_n$ giữ nguyên chữ cuối. Vậy nó thu hẹp thành một song ánh trên tập các $w$ với $w_n = k$, và nó đưa $\operatorname{maj}$ về $\operatorname{inv}$. Với $k = n$, vị trí cuối không phải điểm giảm và không thêm nghịch thế nào. Vậy cả hai đa thức đều là $(1)(1 + q) \cdots (1 + q + \dots + q^{n-2})$. Với $k$ tổng quát, chữ cuối thêm $n - k$ nghịch thế với các chữ lớn hơn đứng trước nó, cho $q^{n-k}$ nhân với cùng tích đó.
:::

::: hint exr:pst-foata-inverse
1. $F^{-1}(2143) = 2413$, với $\operatorname{maj} = 2 = \operatorname{inv}(2143)$. $F^{-1}(534126) = 315426$, với $\operatorname{maj} = 8$, là ví dụ của @fig:pst-foata.
2. Sau một bước tiến trong trường hợp thứ nhất, mỗi khối bắt đầu bằng chữ lớn hơn $x$ của nó và tiếp theo là các chữ nhỏ hơn $x$. Vậy các vết cắt trước các chữ lớn hơn $x$ tìm ra cùng các khối. Trường hợp thứ hai tương tự với hai phía đổi chỗ cho nhau.
:::

::: hint exr:pst-worpitzky-induction
Kiểm tra đẳng thức bằng cách viết cả hai hệ số nhị thức với thừa số $(x + k - 1) \cdots (x + k - n + 1)/n!$. Sau đó nhân @eq:pst-worpitzky cho $n - 1$ với $x$, và dùng đẳng thức cho từng số hạng. Hệ số của $\binom{x + k - 1}{n}$ trở thành $k \, A(n - 1, k) + (n - k + 1) \, A(n - 1, k - 1)$, từ số hạng thứ nhất với $k$ và số hạng thứ hai với $k - 1$. Theo @eq:pst-eulerian-rec số này là $A(n, k)$.
:::

::: hint exr:pst-k-excedances
Mỗi $w \in S_n$ đến từ một $v \in S_{n-1}$: bỏ $n$ khỏi chu trình chứa nó. Chèn $n$ như một điểm bất động: $\operatorname{exc}$ giữ nguyên. Chèn $n$ sau $i$, nên $i \to n \to v(i)$: vị trí $i$ trở thành một điểm vượt và $n$ không phải điểm vượt. Nếu $i$ đã là một điểm vượt của $v$, $\operatorname{exc}$ giữ nguyên; ngược lại nó tăng thêm 1. Vậy các $w$ có $k - 1$ điểm vượt đến từ các $v$ có $k - 1$ điểm vượt theo $1 + (k - 1) = k$ cách, và từ các $v$ có $k - 2$ điểm vượt theo $(n - 1) - (k - 2) = n - k + 1$ cách.
:::

::: hint exr:pst-maj-q-binomial
1. Phân loại các từ theo chữ cuối. Chữ cuối là 1 không thêm nghịch thế nào, và chữ cuối là 0 thêm một nghịch thế cho mỗi số một trong $k$ số một đứng trước nó. Vậy đa thức $G(n, k)$ thỏa mãn $G(n, k) = G(n - 1, k - 1) + q^k \, G(n - 1, k)$. Chứng minh rằng thương các tích thỏa mãn cùng hệ thức truy hồi, với cùng giá trị tại $k = 0$ và $k = n$.
2. Dùng song ánh của @exr:pst-foata-words, song ánh này giữ nguyên các chữ của từ.
:::

::: hint exr:pst-foata-words
Theo chứng minh của @thm:pst-foata. Nếu chữ cuối của $u$ lớn hơn $x$, có một điểm giảm ở vị trí $i - 1$. Mỗi khối là một dãy chữ không quá $x$ theo sau bởi một chữ lớn hơn $x$, và mọi cặp (chữ lớn hơn, chữ không quá $x$) là một nghịch thế. Các chữ bằng $x$ không tạo nghịch thế với $x$. Ngược lại thì không có điểm giảm, và cùng phép đếm như trong chứng minh cho thấy $\operatorname{inv}$ giữ nguyên. Trên $1122$: các từ $1122$, $1212$, $1221$, $2112$, $2121$, $2211$ có $\operatorname{inv} = 0, 1, 2, 2, 3, 4$ và $\operatorname{maj} = 0, 2, 3, 1, 4, 2$.
:::

::: hint exr:pst-avoid-1342
1. Các số đếm là $1, 2, 6, 23, 103, 512, 2740, 15485$.
2. Các phần tử $1, 4, 2$ của $1342$ tạo thành mẫu $132$. Vậy một hoán vị chứa $1342$ thì chứa $132$.
3. Các tỉ số là $2, 3, 3.83, 4.48, 4.97, 5.35, 5.65$. Chúng tăng, nhưng chậm, và vẫn còn xa 8 tại $n = 8$.
:::

::: hint exr:pst-simion-schmidt
Trong một hoán vị tránh $123$, các phần tử không phải cực tiểu từ trái sang phải giảm dần: hai phần tử như vậy theo thứ tự tăng, cùng với cực tiểu từ trái sang phải cuối cùng đứng trước phần tử thứ nhất, sẽ tạo thành $123$. Vậy chúng được xác định bởi tập giá trị của chúng. Trong một hoán vị tránh $132$, mỗi phần tử không phải cực tiểu từ trái sang phải là giá trị chưa dùng nhỏ nhất lớn hơn cực tiểu từ trái sang phải cuối cùng đứng trước nó. Để dựng song ánh, giữ nguyên các cực tiểu và điền lại các vị trí khác theo quy tắc thứ hai.
:::

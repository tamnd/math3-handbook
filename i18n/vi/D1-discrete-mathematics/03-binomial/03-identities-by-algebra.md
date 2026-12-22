---
title: Chứng minh đẳng thức bằng định lý nhị thức
source: content/D1-discrete-mathematics/03-binomial/03-identities-by-algebra.md
source_hash: "83338087"
translator: agent
reviewed_by: ""
---

Cách đọc thứ ba của $\binom{n}{k}$ là xem nó như một hệ số. Khi một hệ số nhị thức đã nằm trong một đa thức, các công cụ của đại số áp dụng được cho nó: ta có thể thay các giá trị cho $x$, nhân các đa thức và lấy đạo hàm. Mỗi công cụ biến một đẳng thức giữa các đa thức thành nhiều đẳng thức giữa các số.

## Khai triển của $(1 + x)^n$

::: proposition prop:bin-expansion (Khai triển một lũy thừa của $1 + x$)
Với mọi $n \ge 0$, như các đa thức theo $x$,
$$ (1 + x)^n = \sum_{k=0}^{n} \binom{n}{k} x^k . $$ {#eq:bin-expansion}
:::

::: proof
Viết $(1 + x)^n$ thành tích của $n$ thừa số $(1 + x)$, đánh số từ 1 đến $n$, rồi nhân ra. Mỗi số hạng của tích chọn từ mỗi thừa số hoặc 1 hoặc $x$, nên các số hạng ứng với các tập con $S$ của $[n]$, trong đó $S$ là tập các thừa số cho $x$. Số hạng của $S$ là $x^{\lvert S \rvert}$. Vậy hệ số của $x^k$ là số tập con $k$ phần tử của $[n]$, bằng $\binom{n}{k}$ theo @thm:choose-counts-subsets.
:::

::: lean prop:bin-expansion
:::

Đây là trường hợp $a = x$, $b = 1$ của định lý nhị thức ở F1 Chương 7, và là trường hợp hai chữ cái của định lý đa thức ở @thm:sel-multinomial-theorem. Chứng minh ở đây dùng phép đếm; chứng minh ở F1 dùng quy nạp và quy tắc Pascal. Dù theo cách nào, @eq:bin-expansion là một đẳng thức giữa các đa thức, nên nó đúng với mọi số thực $x$, và cũng đúng với $x$ trong mọi bối cảnh mà phép nhân giao hoán, chẳng hạn các số nguyên theo môđun $p$ ở Mục 6.

## Các giá trị của $x$

Giá trị $x = 1$ cho lại tổng hàng $\sum_k \binom{n}{k} = 2^n$ của @cor:bin-row-sum. Giá trị $x = -1$ cho, với $n \ge 1$,
$$ \sum_{k=0}^{n} (-1)^k \binom{n}{k} = (1 - 1)^n = 0 . $$ {#eq:bin-alternating}
Đây là @prop:cnt-even-odd của Chương 1: một tập khác rỗng có số tập con có số phần tử chẵn bằng số tập con có số phần tử lẻ. Cộng hai tổng rồi chia cho 2, ta được tổng các số ở vị trí chẵn của một hàng, $\binom{n}{0} + \binom{n}{2} + \binom{n}{4} + \dots$, bằng $2^{n-1}$ khi $n \ge 1$.

::: example ex:bin-three-to-n (Các lũy thừa của 3)
Thay $x = 2$: $\sum_k \binom{n}{k} 2^k = 3^n$. Một phép đếm giải thích điều này. Vế phải đếm các từ độ dài $n$ trên các chữ cái $a, b, c$. Phân loại chúng theo tập $S$ các vị trí không chứa $a$. Một tập $S$ gồm $k$ vị trí cho $2^k$ từ, mỗi từ ứng với một cách điền $b$ hoặc $c$ vào các vị trí đó, và có $\binom{n}{k}$ tập như thế.
:::

Tổng đan dấu của một phần của hàng không bằng 0, nhưng nó có một dạng đóng.

::: proposition prop:bin-partial-alternating (Tổng đan dấu riêng phần)
Với $n \ge 1$ và $m \ge 0$,
$$ \sum_{k=0}^{m} (-1)^k \binom{n}{k} = (-1)^m \binom{n-1}{m} . $$
:::

::: proof
Theo quy tắc Pascal, $\binom{n}{k} = \binom{n-1}{k} + \binom{n-1}{k-1}$ với mọi $k$, trong đó $\binom{n-1}{-1} = 0$. Vậy
$$ \sum_{k=0}^{m} (-1)^k \binom{n}{k} = \sum_{k=0}^{m} (-1)^k \binom{n-1}{k} - \sum_{k=0}^{m} (-1)^{k-1} \binom{n-1}{k-1} . $$
Đặt $b_k = (-1)^k \binom{n-1}{k}$. Tổng bằng $\sum_{k=0}^{m} (b_k - b_{k-1}) = b_m - b_{-1} = b_m$, vì các số hạng triệt tiêu nhau từng cặp và $b_{-1} = 0$.
:::

::: lean prop:bin-partial-alternating
:::

Với $n = 6$ và $m = 2$: $1 - 6 + 15 = 10 = \binom{5}{2}$. Với $m \ge n$, vế phải bằng 0, và ta lại được @eq:bin-alternating. Các tổng loại này sẽ trở lại ở Chương 5, nơi các số hạng của nguyên lý bao hàm và loại trừ đan dấu, và các tổng riêng phần cho các chặn.

## Đạo hàm

Một đẳng thức đa thức vẫn đúng khi ta lấy đạo hàm hai vế. Đạo hàm của $x^k$ là $k x^{k-1}$, nên phép lấy đạo hàm đưa xuống một thừa số $k$.

::: proposition prop:bin-moments (Tổng hàng có trọng số)
Với $n \ge 1$,
$$ \sum_{k=0}^{n} k \binom{n}{k} = n \, 2^{n-1} , $$ {#eq:bin-first-moment}
và với $n \ge 2$,
$$ \sum_{k=0}^{n} k (k-1) \binom{n}{k} = n (n-1) \, 2^{n-2} . $$ {#eq:bin-second-moment}
:::

::: proof
Đạo hàm của @eq:bin-expansion là $n (1 + x)^{n-1} = \sum_k k \binom{n}{k} x^{k-1}$. Thay $x = 1$ ta được @eq:bin-first-moment. Lấy đạo hàm thêm một lần ta được $n(n-1)(1 + x)^{n-2} = \sum_k k(k-1) \binom{n}{k} x^{k-2}$, và $x = 1$ cho @eq:bin-second-moment.
:::

::: lean prop:bin-moments
:::

Một phép đếm cũng chứng minh được @eq:bin-first-moment. Cả hai vế đều đếm các cặp $(S, c)$, trong đó $S$ là một tập con của $[n]$ và $c \in S$ là chủ tịch của nó. Phân loại theo số phần tử $k$ của $S$, có $k \binom{n}{k}$ cặp; phân loại theo chủ tịch, có $n$ cách chọn chủ tịch và $2^{n-1}$ tập con của các phần tử còn lại đi cùng mỗi chủ tịch. Tương tự, @eq:bin-second-moment đếm các tập con có một chủ tịch và một thư ký.

Hai tổng này cho biết các số của một hàng phân bố ra sao. Chia @eq:bin-first-moment cho $2^n$: số phần tử trung bình của một tập con của $[n]$ là $n/2$. Khai triển $(k - n/2)^2 = k(k-1) + k - n k + n^2/4$ và dùng cả hai tổng cùng với @cor:bin-row-sum. Ta được
$$ \sum_{k=0}^{n} \Bigl(k - \frac{n}{2}\Bigr)^2 \binom{n}{k} = n(n-1) 2^{n-2} + n 2^{n-1} - n^2 2^{n-1} + \frac{n^2}{4} 2^n = n \, 2^{n-2} . $$
Vậy trung bình của $(k - n/2)^2$ trên mọi tập con là $n/4$. Số phần tử của một tập con điển hình lệch khỏi $n/2$ khoảng $\sqrt{n}/2$. Hàng dài ra khi $n$ tăng, nhưng phần lớn trọng lượng của nó nằm trong một cửa sổ có độ rộng khoảng $\sqrt{n}$ quanh điểm giữa.

@fig:binomial-rows minh họa điều này. Phần (b) dịch mỗi hàng đi $n/2$ và co giãn nó theo $\sqrt{n}/2$, hai số ta vừa tìm được. Sau khi đổi thang đo, các hàng gần như trùng nhau. Giới hạn chung là đường cong hình chuông $e^{-t^2/2}/\sqrt{2\pi}$, đó là định lý de Moivre-Laplace của P1 Chương 11.

::: figure fig:binomial-rows {fig=d1-binomial-rows width=0.95}
Các hàng của tam giác Pascal vẽ thành đường cong, với $n = 10, 40, 160$. (a) Các điểm $(k/n, \binom{n}{k}/2^n)$: tổng của mỗi hàng bằng 1, đỉnh nằm tại $k/n = 1/2$, và đường cong thấp hơn và hẹp hơn khi $n$ tăng. (b) Cùng các hàng đó với $k$ đổi thành $t = (k - n/2)/(\sqrt{n}/2)$ và độ cao nhân với $\sqrt{n}/2$. Ba hàng gần như nằm trên cùng một đường cong hình chuông, vẽ bằng nét đứt.
:::

::: check chk:bin-algebra
1. Tính $\sum_k \binom{7}{k}$, $\sum_k (-1)^k \binom{7}{k}$ và $\sum_k k \binom{7}{k}$.
2. Tính $\binom{8}{0} - \binom{8}{1} + \binom{8}{2} - \binom{8}{3}$ theo hai cách.
3. Giá trị $x = 10$ trong @eq:bin-expansion cho biết gì về số $11^n$? Kiểm tra rằng các chữ số của $11^4$ là hàng 4, và giải thích vì sao các chữ số của $11^5$ không phải là hàng 5.
:::

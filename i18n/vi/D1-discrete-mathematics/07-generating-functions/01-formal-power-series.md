---
title: Dãy như chuỗi lũy thừa
source: content/D1-discrete-mathematics/07-generating-functions/01-formal-power-series.md
source_hash: "918b44ba"
translator: agent
reviewed_by: ""
---

Theo định lý nhị thức (@prop:bin-expansion), đa thức $(1 + x)^n$ chứa cả hàng $n$ của tam giác Pascal: hệ số của $x^k$ là $\binom{n}{k}$. Khi đó đại số với các đa thức cho ta các sự kiện về các số. Chẳng hạn, $(1 + x)^m (1 + x)^n = (1 + x)^{m+n}$. Hệ số của $x^k$ ở vế trái gom các tích $\binom{m}{j}\binom{n}{k-j}$, và ở vế phải nó là $\binom{m+n}{k}$. Đây là đẳng thức Vandermonde (@thm:vandermonde), hoàn toàn không cần đếm. Một đa thức chỉ có hữu hạn hệ số. Để chứa một dãy vô hạn, ta cần các tổng có vô hạn số hạng.

## Chuỗi lũy thừa hình thức

::: definition def:formal-power-series (Chuỗi lũy thừa hình thức)
Một **chuỗi lũy thừa hình thức** là một dãy $(a_0, a_1, a_2, \dots)$ các số thực, được viết dưới dạng
$$ A(x) = \sum_{n \ge 0} a_n x^n = a_0 + a_1 x + a_2 x^2 + \dots . $$
Số $a_n$ là hệ số của $x^n$ trong $A(x)$, và ta viết nó là $[x^n] A(x)$. Hai chuỗi lũy thừa hình thức bằng nhau khi chúng có cùng hệ số của $x^n$ với mỗi $n \ge 0$.
:::

::: lean def:formal-power-series
:::

Chữ $x$ là một ký hiệu đánh dấu vị trí của các hệ số. Nó không phải là một số, và trong chương này ta không bao giờ thay một số vào nó, trừ trong phần Liên kết của Mục 7. Vậy câu hỏi về sự hội tụ không xuất hiện: $\sum_{n \ge 0} n! \, x^n$ là một chuỗi lũy thừa hình thức tốt như mọi chuỗi khác, dù nó không hội tụ tại bất kỳ $x \ne 0$ nào. Một đa thức là một chuỗi lũy thừa hình thức có hữu hạn hệ số khác 0. Các hệ số cũng có thể là số phức; mọi quy tắc dưới đây vẫn giữ nguyên. Ta nói “chuỗi” thay cho “chuỗi lũy thừa hình thức” khi không thể nhầm lẫn.

::: definition def:ordinary-generating-function (Hàm sinh thường)
**Hàm sinh thường** của một dãy $(a_n)_{n \ge 0}$ là chuỗi lũy thừa hình thức $\sum_{n \ge 0} a_n x^n$.
:::

::: lean def:ordinary-generating-function
:::

Vậy một dãy và hàm sinh của nó là cùng một đối tượng được viết theo hai cách. Chữ “thường” phân biệt nó với các hàm sinh mũ của Mục 6, và ta bỏ chữ đó khi không thể nhầm lẫn. Vài ví dụ đầu tiên:

- dãy $1, 1, 1, \dots$ có hàm sinh $\sum_{n \ge 0} x^n = 1 + x + x^2 + \dots$;
- dãy $\binom{n}{0}, \binom{n}{1}, \dots, \binom{n}{n}, 0, 0, \dots$ có hàm sinh $(1 + x)^n$;
- dãy $0, 1, 1, 2, 3, 5, 8, \dots$ các số Fibonacci có hàm sinh $F(x) = \sum_{n \ge 0} F_n x^n$, mà Mục 3 viết thành một phân thức;
- số $a_n$ các từ độ dài $n$ trên bảng chữ cái $\{0, 1\}$ không có hai chữ 1 nào đứng cạnh nhau cho $1 + 2x + 3x^2 + 5x^3 + \dots$.

## Tổng và tích

Các chuỗi được cộng và nhân với số theo từng số hạng: hệ số của $x^n$ trong $A(x) + B(x)$ là $a_n + b_n$, và trong $c A(x)$ là $c a_n$. Phép nhân bắt chước phép nhân đa thức. Để nhân $\sum a_i x^i$ với $\sum b_j x^j$, nhân mỗi số hạng với mỗi số hạng và gom các lũy thừa: $a_i x^i \cdot b_j x^j = a_i b_j x^{i+j}$. Các số hạng có $i + j = n$ có hữu hạn, nên hệ số của $x^n$ là một tổng hữu hạn.

::: proposition prop:convolution-product (Tích như một tích chập)
Định nghĩa tích của $A(x) = \sum a_n x^n$ và $B(x) = \sum b_n x^n$ là chuỗi $A(x) B(x) = \sum c_n x^n$ với
$$ c_n = \sum_{k=0}^{n} a_k b_{n-k} = a_0 b_n + a_1 b_{n-1} + \dots + a_n b_0 . $$ {#eq:gf-convolution}
Tích này khớp với tích của các đa thức, và nó giao hoán và kết hợp. Nó phân phối đối với phép cộng, và chuỗi $1 = 1 + 0x + 0x^2 + \dots$ là phần tử đơn vị của nó.
:::

::: proof
Với các đa thức, hệ số của $x^n$ trong tích là cùng tổng đó, với $a_k = 0$ hoặc $b_{n-k} = 0$ cho các chỉ số lớn. Tổng @eq:gf-convolution là tổng của $a_i b_j$ trên các cặp $(i, j)$ số nguyên $i, j \ge 0$ với $i + j = n$. Mô tả này không đổi khi ta hoán đổi $A$ và $B$, nên tích giao hoán. Hệ số của $x^n$ trong $(A(x) B(x)) C(x)$ là
$$ \sum_{k + l = n} \Bigl( \sum_{i + j = k} a_i b_j \Bigr) c_l = \sum_{i + j + l = n} a_i b_j c_l , $$
một tổng trên các bộ ba $(i, j, l)$ số nguyên $i, j, l \ge 0$ với $i + j + l = n$. Cùng phép tính đó cho $A(x) (B(x) C(x))$ cho cùng tổng, nên tích kết hợp. Hệ số của $x^n$ trong $A(x)(B(x) + C(x))$ là $\sum a_k (b_{n-k} + c_{n-k})$, chính là hệ số trong $A(x) B(x) + A(x) C(x)$. Cuối cùng, tích với $1$ có $c_n = 1 \cdot a_n$.
:::

::: lean prop:convolution-product
:::

Một dãy $(c_n)$ tạo từ $(a_n)$ và $(b_n)$ bằng @eq:gf-convolution là tích chập của hai dãy. @fig:gf-convolution cho thấy các số hạng của nó đến từ đâu. Viết các tích $a_i b_j$ vào một bảng, với $i$ theo các cột và $j$ theo các hàng. Khi đó $c_n$ là tổng các phần tử của bảng trên đường chéo $i + j = n$.

::: figure fig:gf-convolution {fig=d1-convolution width=0.85}
Các tích $a_i b_j$ trong một bảng, với $i$ theo các cột và $j$ theo các hàng. Hệ số $c_n$ của $x^n$ trong $A(x) B(x)$ là tổng dọc theo đường chéo $i + j = n$; đường chéo tô đậm cho $c_4$. Với $a_i = i + 1$ và $b_j = 1$, các tổng là $c_n = 1 + 2 + \dots + (n + 1)$.
:::

Phép nhân với $x^m$ dịch một chuỗi: $x^m A(x) = \sum_{n \ge m} a_{n-m} x^n$. Đặc biệt, hệ số của $x^n$ trong $x^m A(x)$ bằng 0 với $n < m$.

## Ý nghĩa đếm của tích

Tích chập là lý do hàm sinh đếm được. Giả sử mỗi đối tượng của một lớp $\mathcal{A}$ có một cỡ, là một số trong $\{0, 1, 2, \dots\}$, và có đúng $a_k$ đối tượng có cỡ $k$. Gọi $\mathcal{B}$ là một lớp thứ hai cùng loại, với $b_k$ đối tượng cỡ $k$. Đếm các cặp $(\alpha, \beta)$, với $\alpha$ thuộc $\mathcal{A}$ và $\beta$ thuộc $\mathcal{B}$, có tổng các cỡ bằng $n$. Theo quy tắc cộng trên cỡ $k$ của $\alpha$ và quy tắc nhân với mỗi $k$, có $\sum_{k} a_k b_{n-k}$ cặp như vậy. Vậy hàm sinh của các cặp, đếm theo tổng các cỡ, là tích của hai hàm sinh. Quy tắc mở rộng cho bộ ba và các bộ dài hơn nhờ @prop:convolution-product. Hai ví dụ cho thấy nó hoạt động.

::: example ex:gf-dice (Hai con xúc xắc)
Một con xúc xắc hiện một trong các số $1, \dots, 6$, mỗi số theo một cách, nên hàm sinh của nó theo số chấm là $x + x^2 + \dots + x^6$. Số cách để một con xúc xắc đỏ và một con xúc xắc xanh hiện tổng cộng $n$ chấm là hệ số của $x^n$ trong
$$ (x + x^2 + \dots + x^6)^2 = x^2 + 2x^3 + 3x^4 + 4x^5 + 5x^6 + 6x^7 + 5x^8 + 4x^9 + 3x^{10} + 2x^{11} + x^{12} . $$
Vậy 7 chấm xuất hiện trong 6 trên 36 cách. @exr:gf-sicherman yêu cầu tìm hai con xúc xắc khác có cùng bảng tổng.
:::

::: example ex:gf-binary-words (Các từ không có hai chữ 1 liền nhau)
Gọi $a_n$ là số các từ độ dài $n$ trên $\{0, 1\}$ không có hai chữ 1 nào đứng cạnh nhau, như trong danh sách ở trên. Cắt một từ như vậy sau mỗi chữ 0. Mỗi mảnh là $0$ hoặc $10$, trừ mảnh cuối, là rỗng hoặc $1$. Vậy một từ là một dãy các mảnh cỡ 1 và 2, theo sau là một đuôi cỡ 0 hoặc 1. Các dãy mảnh cỡ 1 và 2 có tổng cỡ $m$ là các cách lát một dải ở Chương 6, được đếm bởi $F_{m+1}$ (@prop:rec-square-domino). Đuôi có hàm sinh $1 + x$. Vậy $a_n = F_{n+1} + F_n = F_{n+2}$ theo quy tắc tích cho hàm sinh.
:::

## Đạo hàm

Giải tích lấy đạo hàm $x^n$ thành $n x^{n-1}$. Ta chép quy tắc này làm một định nghĩa, không dùng giới hạn.

Đạo hàm của $A(x) = \sum_{n \ge 0} a_n x^n$ là chuỗi lũy thừa hình thức
$$ A'(x) = \sum_{n \ge 1} n a_n x^{n-1} = \sum_{n \ge 0} (n + 1) a_{n+1} x^n . $$

::: proposition prop:gf-derivative (Các quy tắc cho đạo hàm)
Với các chuỗi lũy thừa hình thức $A(x)$ và $B(x)$ và một số $c$,
$$ (A + B)' = A' + B' , \qquad (cA)' = c A' , \qquad (AB)' = A'B + AB' . $$
Một chuỗi có đạo hàm bằng 0 khi và chỉ khi nó là một hằng số $a_0$.
:::

::: proof
Hai quy tắc đầu đúng theo từng hệ số. Với tích, hệ số của $x^n$ trong $(AB)'$ bằng $(n + 1)$ nhân với hệ số của $x^{n+1}$ trong $AB$, tức là
$$ (n + 1) \sum_{k=0}^{n+1} a_k b_{n+1-k} = \sum_{k=0}^{n+1} k \, a_k b_{n+1-k} + \sum_{k=0}^{n+1} (n + 1 - k) \, a_k b_{n+1-k} . $$
Trong tổng thứ nhất, số hạng $k = 0$ bằng không, và số hạng với $k \ge 1$ là $(k a_k) b_{n-(k-1)}$; vậy tổng thứ nhất là hệ số của $x^n$ trong $A' B$. Tương tự, tổng thứ hai là hệ số của $x^n$ trong $A B'$. Cuối cùng, $A' = 0$ nghĩa là $(n + 1) a_{n+1} = 0$ với mỗi $n \ge 0$, tức là $a_m = 0$ với mỗi $m \ge 1$.
:::

::: lean prop:gf-derivative
:::

Bằng quy nạp, quy tắc tích cho $(A^k)' = k A^{k-1} A'$ với mỗi $k \ge 1$. Đạo hàm cho phép ta chuyển qua lại giữa các dãy như $a_n$ và $n a_n$, và Mục 4 dùng nó để tìm các số Catalan.

::: check chk:gf-formal
1. Tìm hệ số của $x^3$ trong $(1 + 2x + 3x^2 + 4x^3)(1 - x + x^2 - x^3)$.
2. Hệ số của $x^5$ trong $x^2 (1 + x)^4$ là bao nhiêu?
3. Tìm đạo hàm của $\sum_{n \ge 0} x^n$, và viết các hệ số của nó.
:::

---
title: Hoán vị theo chu trình
source: content/D1-discrete-mathematics/08-partitions-stirling/03-permutation-cycles.md
source_hash: "d4738e8f"
translator: agent
reviewed_by: ""
---

Chương 2 đã viết một hoán vị $\sigma$ của $[n]$ thành từ $\sigma(1) \sigma(2) \cdots \sigma(n)$ (@def:permutation). Lấy $\sigma = 4\,7\,1\,3\,8\,6\,2\,5$, một hoán vị của $[8]$, và đi theo các mũi tên $i \to \sigma(i)$. Từ 1 ta đi tới 4, rồi tới 3, rồi quay về 1. Từ 2 ta đi tới 7 và quay về 2. Từ 5 ta đi tới 8 và quay về, còn 6 đi tới chính nó. Vậy $\sigma$ di chuyển các phần tử quanh bốn vòng khép kín, như trong @fig:ptn-cycles. Mục này chứng minh rằng mỗi hoán vị của một tập hữu hạn chia tập đó thành các vòng như vậy, và đếm các hoán vị theo số vòng của chúng.

::: figure fig:ptn-cycles {fig=d1-permutation-cycles width=0.9}
Bên trái: hoán vị $\sigma = 4\,7\,1\,3\,8\,6\,2\,5$ của $[8]$, với $\sigma(i)$ ở dưới mỗi $i$. Bên phải: các mũi tên $i \to \sigma(i)$ tạo thành bốn chu trình, $(1\,4\,3)$, $(2\,7)$, $(5\,8)$ và điểm bất động $(6)$.
:::

## Chu trình

Cho $\sigma$ là một hoán vị của một tập hữu hạn $A$, và viết $\sigma^i$ cho $\sigma$ áp dụng $i$ lần, với $\sigma^0$ là ánh xạ đồng nhất. Cho $a \in A$. Các phần tử $a, \sigma(a), \sigma^2(a), \dots$ đều nằm trong tập hữu hạn $A$, nên có hai phần tử trong số đó bằng nhau, chẳng hạn $\sigma^i(a) = \sigma^j(a)$ với $i < j$. Vì $\sigma$ là đơn ánh, ta có thể giản ước $\sigma$ ở bên trái $i$ lần, và ta được $\sigma^{j-i}(a) = a$. Vậy có một số nguyên nhỏ nhất $\ell \ge 1$ với $\sigma^\ell(a) = a$. Các phần tử $a, \sigma(a), \dots, \sigma^{\ell-1}(a)$ đôi một khác nhau: nếu $\sigma^i(a) = \sigma^j(a)$ với $0 \le i < j < \ell$, cùng phép giản ước đó cho $\sigma^{j-i}(a) = a$ với $0 < j - i < \ell$, trái với cách chọn $\ell$.

::: definition def:cycle-decomposition (Chu trình và phân tích chu trình)
Cho $\sigma$ là một hoán vị của một tập hữu hạn $A$, cho $a \in A$, và cho $\ell \ge 1$ là số nguyên nhỏ nhất với $\sigma^\ell(a) = a$. Chu trình của $\sigma$ qua $a$ là danh sách $(a \; \sigma(a) \; \cdots \; \sigma^{\ell-1}(a))$, và $\ell$ là độ dài của nó. Một chu trình độ dài 1 là một điểm bất động của $\sigma$. **Phân tích chu trình** của $\sigma$ là danh sách các chu trình khác nhau của nó, viết cạnh nhau.
:::

::: lean def:cycle-decomposition
:::

Phân tích chu trình của $\sigma$ trong @fig:ptn-cycles là $(1\,4\,3)(2\,7)(5\,8)(6)$. Chu trình qua 4 là $(4\,3\,1)$, cùng một vòng nhưng với điểm bắt đầu khác. Ta coi hai chu trình là như nhau khi chu trình này là một phép xoay vòng của chu trình kia. Để có một từ duy nhất cho mỗi $\sigma$, hãy bắt đầu mỗi chu trình bằng phần tử nhỏ nhất của nó và sắp các chu trình theo phần tử đầu tiên của chúng. Đây là dạng chuẩn, và ví dụ trên được viết theo dạng đó.

::: theorem thm:cycle-decomposition-unique (Phân tích chu trình là duy nhất)
Cho $\sigma$ là một hoán vị của một tập hữu hạn $A$.

1. Các tập phần tử của các chu trình của $\sigma$ tạo thành một phân hoạch của $A$. Trên mỗi chu trình $(a_1 \; a_2 \; \cdots \; a_\ell)$, hoán vị $\sigma$ gửi mỗi $a_i$ tới $a_{i+1}$ và $a_\ell$ tới $a_1$.
2. Phân tích chu trình của $\sigma$ là duy nhất, sai khác thứ tự của các chu trình và một phép xoay vòng của mỗi chu trình.
3. Ngược lại, với mỗi phân hoạch của $A$ và mỗi cách chọn một thứ tự vòng trên mỗi khối, có đúng một hoán vị của $A$ có các chu trình là các khối này theo các thứ tự này.
:::

::: proof
1. Viết $a \approx b$ khi $b = \sigma^i(a)$ với một $i \ge 0$ nào đó. Quan hệ này phản xạ với $i = 0$, và bắc cầu, vì $\sigma^j(\sigma^i(a)) = \sigma^{i+j}(a)$. Nó đối xứng: cho $b = \sigma^i(a)$ và cho $\ell$ là độ dài của chu trình qua $a$. Chọn $m$ với $m \ell \ge i$. Khi đó $\sigma^{m\ell - i}(b) = \sigma^{m\ell}(a) = a$. Vậy $\approx$ là một quan hệ tương đương, và lớp của $a$ là tập $\{a, \sigma(a), \dots, \sigma^{\ell-1}(a)\}$ của chu trình của nó. Theo @thm:equivalence-partition, các tập này tạo thành một phân hoạch của $A$. Quy tắc của $\sigma$ trên một chu trình chính là định nghĩa của chu trình.

2. Chu trình qua $a$ chỉ phụ thuộc vào $\sigma$ và $a$. Chu trình qua một phần tử $b$ khác của cùng lớp là $(b \; \sigma(b) \; \cdots)$, một phép xoay vòng của chu trình qua $a$. Vậy tập các chu trình, mỗi chu trình sai khác một phép xoay vòng, được xác định bởi $\sigma$.

3. Cho trước các khối cùng với các thứ tự vòng của chúng, đặt $\sigma(a)$ là phần tử đứng sau $a$ trong khối của nó, với phần tử đầu tiên đứng sau phần tử cuối cùng. Ánh xạ gửi $a$ tới phần tử đứng trước nó là một ánh xạ ngược, nên $\sigma$ là một hoán vị, và các chu trình của nó là các khối đã cho theo các thứ tự đã cho. Mọi hoán vị có các chu trình này đều gửi mỗi $a$ tới phần tử đứng sau nó, theo phần 1, nên nó chính là $\sigma$ này.
:::

::: lean thm:cycle-decomposition-unique
:::

Một hoán vị được xác định bởi các chu trình của nó, nên ta cũng có thể viết một hoán vị bằng các chu trình của nó. Từ $3\,1\,2$ và các chu trình $(1\,3\,2)$ chỉ cùng một hoán vị của $[3]$. Các chu trình làm cho một số sự kiện dễ đọc ra. Nghịch đảo của $\sigma$ chạy ngược mỗi chu trình, nên $\sigma^{-1} = (1\,3\,4)(2\,7)(5\,8)(6)$ với $\sigma$ của @fig:ptn-cycles. Lũy thừa $\sigma^m$ là ánh xạ đồng nhất khi và chỉ khi $m$ là bội của mọi độ dài chu trình; với $\sigma$ của ta, $m$ nhỏ nhất như vậy là 6.

Độ dài các chu trình của $\sigma$ có tổng bằng $n$. Liệt kê theo thứ tự giảm dần, chúng tạo thành một phân hoạch số nguyên của $n$ (@def:integer-partition), gọi là kiểu chu trình của $\sigma$. Hoán vị $\sigma$ của @fig:ptn-cycles có kiểu chu trình $3 + 2 + 2 + 1$.

## Số Stirling loại một

::: definition def:stirling-first (Số Stirling loại một)
Cho $n, k \ge 0$ là các số nguyên. **Số Stirling loại một** $c(n, k)$ là số hoán vị của $[n]$ có đúng $k$ chu trình.
:::

::: lean def:stirling-first
:::

Hoán vị rỗng của $[0]$ không có chu trình nào, nên $c(0, 0) = 1$, và $c(n, 0) = 0$ với $n \ge 1$. Ánh xạ đồng nhất là hoán vị duy nhất có $n$ chu trình, nên $c(n, n) = 1$. Mỗi hoán vị có một số chu trình nào đó, nên quy tắc cộng và @thm:count-permutations cho
$$ \sum_{k=0}^{n} c(n, k) = n! . $$
Các sách khác gọi $c(n, k)$ là số Stirling loại một không dấu, và viết $(-1)^{n-k} c(n, k)$ cho số có dấu. Ta chỉ dùng các số không dấu.

::: theorem thm:stirling-first-recurrence (Hệ thức truy hồi cho $c(n, k)$)
Với mọi số nguyên $n, k \ge 1$,
$$ c(n, k) = (n - 1) \, c(n - 1, k) + c(n - 1, k - 1) . $$ {#eq:ptn-first-rule}
:::

::: proof
Sắp xếp các hoán vị của $[n]$ có $k$ chu trình theo chu trình chứa $n$.

Nếu $n$ là một điểm bất động, bỏ chu trình $(n)$ đi. Phần còn lại là một hoán vị của $[n - 1]$ có $k - 1$ chu trình, và mỗi hoán vị như vậy xuất hiện một lần. Điều này cho $c(n - 1, k - 1)$ hoán vị.

Nếu $n$ nằm trên một chu trình độ dài ít nhất 2, bỏ $n$ khỏi chu trình của nó: phần tử đứng trước $n$ bây giờ đi tới phần tử đứng sau $n$. Kết quả $\tau$ là một hoán vị của $[n - 1]$ có $k$ chu trình. Ngược lại, từ một $\tau$ như vậy, ta được một hoán vị thuộc loại này bằng cách đặt $n$ vào một chu trình ngay sau một $i \in [n - 1]$ nào đó, tức là bằng cách đặt $\sigma(i) = n$ và $\sigma(n) = \tau(i)$. Có $n - 1$ cách chọn $i$, cho $n - 1$ hoán vị khác nhau. Mỗi $\sigma$ thuộc loại này xuất hiện đúng một lần, từ chính $\tau$ của nó với $i$ là phần tử đứng trước $n$. Điều này cho $(n - 1) \, c(n - 1, k)$ hoán vị, và quy tắc cộng cộng hai trường hợp lại.
:::

::: lean thm:stirling-first-recurrence
:::

Quy tắc này khác @eq:ptn-second-rule ở một chỗ: trọng số là chỉ số hàng $n - 1$, không phải chỉ số cột $k$. Các hàng $n \le 7$ là:

| $n$ | $c(n, 1)$ | $c(n, 2)$ | $c(n, 3)$ | $c(n, 4)$ | $c(n, 5)$ | $c(n, 6)$ | $c(n, 7)$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | | | | | | |
| 2 | 1 | 1 | | | | | |
| 3 | 2 | 3 | 1 | | | | |
| 4 | 6 | 11 | 6 | 1 | | | |
| 5 | 24 | 50 | 35 | 10 | 1 | | |
| 6 | 120 | 274 | 225 | 85 | 15 | 1 | |
| 7 | 720 | 1764 | 1624 | 735 | 175 | 21 | 1 |

Cột đầu tiên là $(n - 1)!$, số hoán vị có một chu trình (@exr:ptn-one-cycle).

## Giai thừa tăng

::: definition def:rising-factorial (Giai thừa tăng)
Với một số $x$ và một số nguyên $n \ge 0$, **giai thừa tăng** là $x^{\overline{n}} = x (x + 1) \cdots (x + n - 1)$, tích của $n$ thừa số bắt đầu từ $x$ và mỗi lần tăng thêm 1, với $x^{\overline{0}} = 1$.
:::

::: lean def:rising-factorial
:::

::: proposition prop:ptn-rising-expansion (Giai thừa tăng và các chu trình)
Với mỗi số nguyên $n \ge 0$,
$$ x^{\overline{n}} = \sum_{k=0}^{n} c(n, k) \, x^k . $$ {#eq:ptn-rising}
:::

::: proof
Dùng quy nạp theo $n$. Với $n = 0$, cả hai vế bằng 1. Cho $n \ge 1$ và giả sử công thức đúng với $n - 1$. Khi đó
$$ x^{\overline{n}} = x^{\overline{n-1}} \, (x + n - 1) = \sum_{k} c(n - 1, k) \, x^{k+1} + (n - 1) \sum_{k} c(n - 1, k) \, x^k . $$
Hệ số của $x^k$ ở vế phải là $c(n - 1, k - 1) + (n - 1) \, c(n - 1, k)$, bằng $c(n, k)$ theo @eq:ptn-first-rule với $k \ge 1$. Với $k = 0$, hệ số đó là $(n - 1) \, c(n - 1, 0) = 0 = c(n, 0)$.
:::

::: lean prop:ptn-rising-expansion
:::

Chẳng hạn, $x (x + 1) (x + 2) = x^3 + 3x^2 + 2x$ cho hàng 3 của bảng. Với $x = 1$, @eq:ptn-rising lại cho tổng $\sum_k c(n, k) = n!$.

::: remark rem:ptn-two-kinds (Hai loại cùng nhau)
Thay $x$ bằng $-x$ trong @eq:ptn-rising. Vì $(-x)^{\overline{n}} = (-1)^n x^{\underline{n}}$, ta được $x^{\underline{n}} = \sum_k (-1)^{n-k} c(n, k) \, x^k$. Vậy các số loại một có dấu chuyển giai thừa giảm thành lũy thừa, và theo @prop:powers-by-falling-factorials, các số loại hai chuyển lũy thừa thành giai thừa giảm. Hai tam giác, xem như các ma trận, là nghịch đảo của nhau: $\sum_k S(n, k) \, (-1)^{k-m} c(k, m)$ bằng 1 khi $m = n$ và bằng 0 trong các trường hợp khác.
:::

::: check chk:ptn-cycles
1. Viết hoán vị $3\,1\,2\,5\,4$ của $[5]$ bằng các chu trình, theo dạng chuẩn.
2. Dùng hàng 4 của bảng để tính $c(5, 2)$.
3. Khai triển $x^{\overline{4}}$ và so sánh với hàng 4 của bảng.
:::

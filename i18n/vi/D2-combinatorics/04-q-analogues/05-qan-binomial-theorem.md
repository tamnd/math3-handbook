---
title: Định lý q-nhị thức
source: content/D2-combinatorics/04-q-analogues/05-qan-binomial-theorem.md
source_hash: "d7345dbb"
translator: agent
reviewed_by: ""
---

Định lý nhị thức khai triển $(1 + x)^n$, một tích của $n$ thừa số bằng nhau. $q$-tương tự của nó thay đổi các thừa số: thừa số thứ $i$ là $1 + q^i x$. Mục này khai triển tích mới theo hai cách, và cho số thừa số tăng ra vô hạn.

## Tích của Cauchy

Khai triển $(1 + x)(1 + qx)$ và $(1 + x)(1 + qx)(1 + q^2 x)$:
$$ 1 + (1 + q) x + q x^2 , \qquad 1 + (1 + q + q^2) x + (q + q^2 + q^3) x^2 + q^3 x^3 . $$
Hệ số $q + q^2 + q^3$ bằng $q \binom{3}{2}_q$, và $q^3 = q^3 \binom{3}{3}_q$. Quy luật này đúng với mọi $n$.

::: theorem thm:qan-q-binomial-theorem (Định lý q-nhị thức)
Với mỗi $n \ge 0$,
$$ \prod_{i=0}^{n-1} (1 + q^i x) = \sum_{k=0}^{n} q^{\binom{k}{2}} \binom{n}{k}_q x^k . $$ {#eq:qan-q-binomial}
:::

::: lean thm:qan-q-binomial-theorem
:::

Đẳng thức này là **định lý q-nhị thức**. Tại $q = 1$ nó là định lý nhị thức $(1 + x)^n = \sum_k \binom{n}{k} x^k$ (@prop:bin-expansion). Ta đưa ra hai chứng minh: một bằng quy nạp, dùng một quy tắc $q$-Pascal, và một bằng cách đếm phân hoạch.

::: proof
Chứng minh thứ nhất bằng quy nạp theo $n$. Với $n = 0$ cả hai vế bằng 1. Cho $n \ge 1$, và viết $P_n(x)$ cho vế trái của @eq:qan-q-binomial. Khi đó $P_n(x) = P_{n-1}(x) \, (1 + q^{n-1} x)$, nên hệ số của $x^k$ trong $P_n(x)$ bằng hệ số của $x^k$ trong $P_{n-1}(x)$ cộng $q^{n-1}$ nhân với hệ số của $x^{k-1}$. Theo giả thiết quy nạp, số này là
$$ q^{\binom{k}{2}} \binom{n-1}{k}_q + q^{n-1} q^{\binom{k-1}{2}} \binom{n-1}{k-1}_q = q^{\binom{k}{2}} \Bigl( \binom{n-1}{k}_q + q^{n-k} \binom{n-1}{k-1}_q \Bigr) , $$
vì $\binom{k}{2} - \binom{k-1}{2} = k - 1$. Biểu thức trong ngoặc bằng $\binom{n}{k}_q$ theo quy tắc $q$-Pascal thứ hai @eq:qan-pascal-2.
:::

::: proof
Chứng minh thứ hai dùng phép đếm. Để khai triển tích, từ mỗi thừa số $1 + q^i x$ chọn hoặc số hạng 1 hoặc số hạng $q^i x$. Gọi $S \subseteq \{0, 1, \dots, n - 1\}$ là tập các $i$ mà bạn chọn $q^i x$. Cách chọn này cho số hạng $q^{\sum S} x^{|S|}$, trong đó $\sum S$ là tổng các phần tử của $S$. Vậy hệ số của $x^k$ là
$$ \sum_{S} q^{\sum S} , $$
lấy trên các tập $S = \{s_1 < s_2 < \dots < s_k\}$ gồm $k$ số phân biệt từ $0$ đến $n - 1$. Đặt $\mu_i = s_i - (i - 1)$. Vì $s_{i+1} \ge s_i + 1$, các số này thỏa mãn $0 \le \mu_1 \le \mu_2 \le \dots \le \mu_k \le n - k$. Đọc ngược lại, chúng tạo thành một phân hoạch nằm vừa hộp $k \times (n - k)$, và mỗi phân hoạch như vậy đến từ đúng một $S$, qua $s_i = \mu_i + i - 1$. Tổng các $s_i$ là $|\mu| + (0 + 1 + \dots + (k - 1)) = |\mu| + \binom{k}{2}$. Vậy hệ số của $x^k$ là $q^{\binom{k}{2}}$ nhân với tổng của $q^{|\mu|}$ trên các phân hoạch trong hộp, tổng này bằng $\binom{n}{k}_q$ theo @thm:qan-partitions-in-box.
:::

Chứng minh thứ hai là một mệnh đề về phân hoạch thành các phần phân biệt. Một tập $S$ gồm $k$ số phân biệt là một phân hoạch thành $k$ phần phân biệt, trong đó một phần có thể bằng 0. Bỏ đi hình bậc thang $0, 1, \dots, k - 1$ khỏi nó để lại một phân hoạch có không quá $k$ phần. Bạn đã gặp cùng hình bậc thang này trong chứng minh rằng số phân hoạch thành các phần phân biệt có tích @eq:gf-distinct-product.

Tích @eq:qan-q-binomial có một dạng hữu hạn thứ hai, cho nghịch đảo của các thừa số.

::: proposition prop:qan-negative-q-binomial (Tích nghịch đảo) {lean="none: infinite power series identity in two variables, long"}
Với mỗi $n \ge 1$, như các chuỗi lũy thừa hình thức theo $x$ với hệ số là đa thức theo $q$,
$$ \prod_{i=0}^{n-1} \frac{1}{1 - q^i x} = \sum_{k \ge 0} \binom{n + k - 1}{k}_q x^k . $$ {#eq:qan-inverse-product}
:::

::: proof
Khai triển mỗi thừa số thành $\sum_{m \ge 0} q^{im} x^m$. Một số hạng của tích chọn một số $m_i \ge 0$ cho mỗi $i$ từ $0$ đến $n - 1$, và cho $q^{\sum_i i m_i} x^{\sum_i m_i}$. Đọc cách chọn này như đa tập có $m_i$ bản sao của $i$: một dãy $0 \le s_1 \le \dots \le s_k \le n - 1$ với $k = \sum_i m_i$ và $\sum_j s_j = \sum_i i m_i$. Đọc ngược lại, đó là một phân hoạch nằm vừa hộp $k \times (n - 1)$. Vậy hệ số của $x^k$ là $\binom{k + n - 1}{k}_q$ theo @thm:qan-partitions-in-box.
:::

Tại $q = 1$ đây là chuỗi $(1 - x)^{-n} = \sum_k \binom{n + k - 1}{k} x^k$ ở Chương 7 của D1, chuỗi đếm các đa tập.

## Các tích vô hạn của Euler

Cho $n$ tăng trong @eq:qan-q-binomial và @eq:qan-inverse-product. Ta làm việc với các chuỗi lũy thừa hình thức theo $x$ có hệ số là các chuỗi lũy thừa hình thức theo $q$, và giới hạn được lấy theo từng hệ số, như ở Chương 7 của D1. Viết
$$ (q)_k = (1 - q)(1 - q^2) \cdots (1 - q^k) , $$
với $(q)_0 = 1$, cho mẫu số của @eq:qan-box-limit.

::: theorem thm:qan-euler-infinite (Hai tích của Euler) {lean="none: infinite products in two variables, long"}
Như các chuỗi lũy thừa hình thức theo $x$ và $q$,
$$ \prod_{i \ge 0} (1 + q^i x) = \sum_{k \ge 0} \frac{q^{\binom{k}{2}}}{(q)_k} \, x^k , $$ {#eq:qan-euler-distinct}
$$ \prod_{i \ge 0} \frac{1}{1 - q^i x} = \sum_{k \ge 0} \frac{1}{(q)_k} \, x^k . $$ {#eq:qan-euler-all}
:::

::: proof
Cố định $k$ và $m$. Trong tích các thừa số $1 + q^i x$ với $i < n$, hệ số của $x^k q^m$ đếm các tập $S$ gồm $k$ số nhỏ hơn $n$ có tổng $m$. Một tập có tổng $m$ có mọi phần tử không quá $m$, nên phép đếm này không thay đổi một khi $n > m$. Do đó tích vô hạn trong @eq:qan-euler-distinct được xác định, và hệ số của $x^k$ trong nó là giới hạn của hệ số $q^{\binom{k}{2}} \binom{n}{k}_q$ của @eq:qan-q-binomial. Theo @eq:qan-box-limit với $a = k$ và $b = n - k$, giới hạn này là $q^{\binom{k}{2}}/(q)_k$.

Với @eq:qan-euler-all, hệ số của $x^k q^m$ trong tích hữu hạn đếm các đa tập gồm $k$ số nhỏ hơn $n$ có tổng $m$, và một lần nữa nó không thay đổi một khi $n > m$. Hệ số của $x^k$ trong @eq:qan-inverse-product là $\binom{n + k - 1}{k}_q$, và @eq:qan-box-limit với $a = k$ và $b = n - 1$ cho giới hạn $1/(q)_k$.
:::

Cả hai chứng minh đều đọc vế phải như các phân hoạch. Trong @eq:qan-euler-all, hệ số của $x^k q^m$ là số phân hoạch của $m$ thành không quá $k$ phần, trong đó các phần là các phần tử khác không của một đa tập gồm $k$ số. Trong @eq:qan-euler-distinct, nó là số tập gồm $k$ số phân biệt $\ge 0$ có tổng $m$.

Các tích của Euler chứa các hàm sinh ở Chương 7 của D1 như những trường hợp đặc biệt. Thay $x = q$ vào @eq:qan-euler-distinct. Vế trái trở thành $\prod_{i \ge 1} (1 + q^i)$, hàm sinh @eq:gf-distinct-product của các phân hoạch thành các phần phân biệt, và $\binom{k}{2} + k = \binom{k+1}{2}$, nên
$$ \prod_{i \ge 1} (1 + q^i) = \sum_{k \ge 0} \frac{q^{\binom{k+1}{2}}}{(1 - q)(1 - q^2) \cdots (1 - q^k)} . $$ {#eq:qan-distinct-by-parts}
Số hạng thứ $k$ đếm các phân hoạch thành đúng $k$ phần phân biệt: bỏ đi hình bậc thang $k, k - 1, \dots, 1$, gồm $\binom{k+1}{2}$ ô, và còn lại một phân hoạch có không quá $k$ phần. Tương tự, $x = q$ trong @eq:qan-euler-all cho
$$ \prod_{i \ge 1} \frac{1}{1 - q^i} = \sum_{k \ge 0} \frac{q^k}{(1 - q)(1 - q^2) \cdots (1 - q^k)} , $$ {#eq:qan-all-by-parts}
tức tích Euler @eq:gf-euler-product được phân loại theo số phần. Hai phép thay được phép vì số hạng $x^k$ trở thành $q^k$, và chỉ có hữu hạn số hạng đóng góp vào mỗi lũy thừa của $q$. Chương 5 tiếp tục với các đẳng thức loại này, và với định lý số ngũ giác của Euler.

::: check chk:qan-binomial-theorem
1. Khai triển $(1 + x)(1 + qx)(1 + q^2 x)(1 + q^3 x)$ và so sánh các hệ số với @eq:qan-q-binomial.
2. Những tập $S$ nào cho các số hạng của $q^4 x^2$ trong tích ở câu 1?
3. Tìm hệ số của $x^2 q^3$ ở cả hai vế của @eq:qan-euler-all.
:::

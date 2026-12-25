---
title: Hàm sinh của các phân hoạch
source: content/D2-combinatorics/05-partition-identities/01-ptid-generating-functions.md
source_hash: "79fc9b18"
translator: agent
reviewed_by: ""
---

Một phân hoạch của $n$ là một cách viết $n$ thành tổng các số nguyên dương, không kể thứ tự các số hạng (@def:integer-partition). Ta vẽ nó thành một biểu đồ Ferrers, mỗi phần là một hàng ô và phần lớn nhất ở trên cùng. D1 Chương 7 tìm ra hàm sinh của các số $p(n)$ dưới dạng một tích vô hạn, và Chương 4 sắp xếp cùng chuỗi đó theo số phần. Mục này gom các tích này vào một ký hiệu, rồi cắt mỗi biểu đồ Ferrers thành ba mảnh để có một đẳng thức mới.

## Các tích cho các lớp phân hoạch

Ta dùng $q$ làm biến, như trong Chương 4. Tích Euler @eq:gf-euler-product viết là
$$ \sum_{n \ge 0} p(n) \, q^n = \prod_{j \ge 1} \frac{1}{1 - q^j} . $$ {#eq:ptid-euler-product}
Thừa số $1/(1 - q^j) = 1 + q^j + q^{2j} + \dots$ chọn số phần bằng $j$. Một phân hoạch của $n$ không có phần nào lớn hơn $n$, nên chỉ các thừa số với $j \le n$ ảnh hưởng đến hệ số của $q^n$. Chính điều này cho tích vô hạn một ý nghĩa như một chuỗi lũy thừa hình thức, như trong D1 Chương 7.

Cùng lập luận đó cho một tích với mỗi điều kiện trên các phần mà ta phát biểu được theo từng phần. Nếu các phần phải nằm trong một tập $S$ các số nguyên dương, giữ lại các thừa số với $j \in S$. Nếu mỗi phần chỉ được xuất hiện nhiều nhất một lần, thừa số ứng với $j$ là $1 + q^j$. Nếu mỗi phần được xuất hiện ít hơn $k$ lần, thừa số là $1 + q^j + \dots + q^{(k-1)j}$. Mỗi tích này có dạng $\prod_j (1 - a q^j)^{\pm 1}$, và một ký hiệu ngắn cho các tích như vậy giúp tiết kiệm chỗ.

::: definition def:ptid-q-pochhammer (Ký hiệu q-Pochhammer)
Cho $a$ là một biến hoặc một đơn thức theo $q$ và các biến khác. Với số nguyên $n \ge 0$, **ký hiệu q-Pochhammer** là
$$ (a; q)_n = (1 - a)(1 - aq)(1 - aq^2) \cdots (1 - aq^{n-1}) , $$ {#eq:ptid-q-pochhammer}
với $(a; q)_0 = 1$. Tích vô hạn $(a; q)_\infty = \prod_{i \ge 0} (1 - a q^i)$ được định nghĩa khi mỗi lũy thừa của $q$ chỉ đến từ hữu hạn thừa số. Ta viết $(q)_n = (q; q)_n = (1 - q)(1 - q^2) \cdots (1 - q^n)$.
:::

::: lean def:ptid-q-pochhammer
:::

Ký hiệu $(q)_k$ là ký hiệu của Chương 4, nơi nó là mẫu số của @eq:qan-box-limit. $q$-giai thừa của @def:qan-q-factorial là $[n]_q! = (q)_n / (1 - q)^n$. Tích vô hạn $(a; q)_\infty$ được định nghĩa khi $a = \pm q^j$ với $j \ge 1$, và khi $a = x q^j$ với $j \ge 1$ và một biến thứ hai $x$. Nó không được định nghĩa với $a = 1$ hay $a = q^{-1}$, vì khi đó có một thừa số bằng 0 hoặc có lũy thừa âm.

Các tích cho các lớp phân hoạch chính giờ đây rất ngắn:
$$ \sum_{n \ge 0} p(n) \, q^n = \frac{1}{(q; q)_\infty} , \qquad \prod_{j \ge 1} (1 + q^j) = (-q; q)_\infty , \qquad \prod_{j \text{ lẻ}} \frac{1}{1 - q^j} = \frac{1}{(q; q^2)_\infty} . $$ {#eq:ptid-three-products}
Chuỗi thứ hai đếm các phân hoạch thành các phần phân biệt, và chuỗi thứ ba đếm các phân hoạch thành các phần lẻ. Một phân hoạch thành các phần nhiều nhất bằng $k$ có chuỗi $1/(q)_k$, theo @eq:gf-partitions-at-most.

Chứng minh của @thm:odd-equals-distinct chỉ còn một dòng. Mỗi thừa số $1 + q^j$ bằng $(1 - q^{2j})/(1 - q^j)$, nên
$$ (-q; q)_\infty = \frac{(q^2; q^2)_\infty}{(q; q)_\infty} = \frac{1}{(q; q^2)_\infty} , $$ {#eq:ptid-odd-distinct}
vì các thừa số $1 - q^{2j}$ của tử số triệt tiêu các thừa số có số mũ chẵn của mẫu số. Một chuỗi có số hạng tự do bằng 1 thì có nghịch đảo, nên phép chia là hợp lệ.

## Các phân hoạch có nhiều nhất k phần

Một phân hoạch có nhiều nhất $k$ phần và một phân hoạch có các phần nhiều nhất bằng $k$ liên hệ với nhau qua phép liên hợp. Phép liên hợp lấy đối xứng biểu đồ Ferrers qua đường chéo của nó, nên nó biến các hàng thành các cột (@def:conjugate-partition).

::: proposition prop:ptid-at-most-k-parts (Nhiều nhất k phần)
Cho $k \ge 0$. Với mỗi $n$, số phân hoạch của $n$ thành nhiều nhất $k$ phần bằng số phân hoạch của $n$ có mọi phần nhiều nhất bằng $k$, và
$$ \sum_{\lambda \text{ có nhiều nhất } k \text{ phần}} q^{|\lambda|} = \frac{1}{(q)_k} = \frac{1}{(1 - q)(1 - q^2) \cdots (1 - q^k)} . $$ {#eq:ptid-at-most-k-parts}
Các phân hoạch có đúng $k$ phần có chuỗi $q^k / (q)_k$.
:::

::: proof
Phép liên hợp là một song ánh trên các phân hoạch của $n$ biến số phần thành phần lớn nhất (@thm:conjugate-partition). Vậy hai số đếm bằng nhau, và chuỗi là chuỗi của @eq:gf-partitions-at-most với các phần nhiều nhất bằng $k$. Một phân hoạch có đúng $k$ phần có cột đầu tiên gồm $k$ ô. Bỏ cột đó đi, còn lại một phân hoạch của $n - k$ có nhiều nhất $k$ phần. Đây là một song ánh, và nó cho thừa số $q^k$.
:::

::: lean prop:ptid-at-most-k-parts
:::

Chương 4 tìm ra cùng chuỗi này như giới hạn của một hệ số nhị thức Gauss (@cor:qan-box-limit), và như một hệ số trong các tích của Euler (@thm:qan-euler-infinite). Các phân hoạch thành đúng $k$ phần phân biệt có chuỗi $q^{k(k+1)/2} / (q)_k$ (@eq:qan-distinct-by-parts): bỏ bậc thang $k, k - 1, \dots, 1$ khỏi các phần. Ta dùng cùng bước này với các bậc thang khác trong @sec:ptid-triple-product và @sec:ptid-rogers-ramanujan.

## Hình vuông Durfee

Biểu đồ Ferrers của một phân hoạch bắt đầu bằng một hình vuông các ô ở góc trên bên trái. Hình vuông lớn nhất như vậy cắt biểu đồ thành ba mảnh, và mỗi mảnh là một phân hoạch nhỏ hơn.

::: definition def:ptid-durfee-square (Hình vuông Durfee)
Cho $\lambda = (\lambda_1, \dots, \lambda_\ell)$ là một phân hoạch. **Hình vuông Durfee** của nó là hình vuông $d \times d$ ô lớn nhất ở góc trên bên trái của biểu đồ Ferrers của nó. Cạnh $d$ của nó là $i$ lớn nhất với $\lambda_i \ge i$, và $d = 0$ với phân hoạch rỗng.
:::

::: lean def:ptid-durfee-square
:::

Hình vuông cạnh $i$ nằm vừa trong biểu đồ đúng khi $i$ hàng đầu tiên có ít nhất $i$ ô, tức là khi $\lambda_i \ge i$. Nếu $\lambda_i \ge i$, thì $\lambda_{i-1} \ge \lambda_i \ge i > i - 1$, nên các giá trị của $i$ với $\lambda_i \ge i$ tạo thành một khoảng $1, \dots, d$. Hình vuông Durfee của $\lambda'$ là ảnh đối xứng của hình vuông Durfee của $\lambda$, nên cả hai có cùng cạnh.

@fig:ptid-durfee cho thấy phép cắt với phân hoạch $8 + 7 + 6 + 5 + 3 + 2 + 2 + 1$ của 34. Hình vuông Durfee của nó có cạnh 4, vì $\lambda_4 = 5 \ge 4$ và $\lambda_5 = 3 < 5$. Các ô bên phải hình vuông tạo thành phân hoạch $4 + 3 + 2 + 1$, và các ô bên dưới nó tạo thành $3 + 2 + 2 + 1$.

::: figure fig:ptid-durfee {fig=d2-ptid-durfee width=0.9}
Phân hoạch $8 + 7 + 6 + 5 + 3 + 2 + 2 + 1$ của 34 và hình vuông Durfee cạnh 4 của nó, được tô màu. Các ô bên phải hình vuông tạo thành $4 + 3 + 2 + 1$, có nhiều nhất 4 phần. Các ô bên dưới tạo thành $3 + 2 + 2 + 1$, có các phần nhiều nhất bằng 4. Các kích thước là $16 + 10 + 8 = 34$.
:::

::: theorem thm:ptid-durfee (Đẳng thức hình vuông Durfee) {lean="none: needs the Durfee decomposition with partitions in a box"}
Dưới dạng chuỗi lũy thừa hình thức theo $q$,
$$ \sum_{d \ge 0} \frac{q^{d^2}}{(q)_d^2} = \frac{1}{(q; q)_\infty} . $$ {#eq:ptid-durfee}
:::

::: proof
Cho $\lambda$ có hình vuông Durfee cạnh $d$. Các ô bên phải hình vuông tạo thành phân hoạch $\alpha = (\lambda_1 - d, \dots, \lambda_d - d)$, sau khi bỏ các phần bằng không. Nó có nhiều nhất $d$ phần. Các ô bên dưới hình vuông tạo thành $\beta = (\lambda_{d+1}, \lambda_{d+2}, \dots)$. Các phần của nó nhiều nhất bằng $d$, vì $\lambda_{d+1} \ge d + 1$ sẽ cho một hình vuông lớn hơn. Vậy $\lambda$ cho một bộ ba $(d, \alpha, \beta)$ với $|\lambda| = d^2 + |\alpha| + |\beta|$.

Ngược lại, cho $d \ge 0$, cho $\alpha$ có nhiều nhất $d$ phần và cho $\beta$ có các phần nhiều nhất bằng $d$. Đặt $\lambda_i = d + \alpha_i$ với $i \le d$, với $\alpha_i = 0$ khi $\alpha$ có ít phần hơn, và $\lambda_{d+i} = \beta_i$. Vì $\lambda_d \ge d \ge \beta_1$, đây là một phân hoạch. Hình vuông Durfee của nó có cạnh $d$, vì $\lambda_d \ge d$ và $\lambda_{d+1} = \beta_1 < d + 1$. Hai ánh xạ là ngược của nhau. Theo @prop:ptid-at-most-k-parts, các bộ ba với $d$ cho trước có chuỗi $q^{d^2} \cdot \frac{1}{(q)_d} \cdot \frac{1}{(q)_d}$. Cộng theo $d$, và dùng @eq:ptid-euler-product.
:::

Chỉ các số hạng với $d^2 \le n$ ảnh hưởng đến hệ số của $q^n$, nên với mỗi $n$, vế trái của @eq:ptid-durfee là một tổng của khoảng $\sqrt{n}$ số hạng. Với $n = 4$, số hạng $d = 1$ là $q/(1 - q)^2 = q + 2q^2 + 3q^3 + 4q^4 + \dots$, và số hạng $d = 2$ bắt đầu bằng $q^4$. Hệ số của $q^4$ là $4 + 1 = 5 = p(4)$. Bốn phân hoạch $4$, $3 + 1$, $2 + 1 + 1$ và $1 + 1 + 1 + 1$ có hình vuông cạnh 1, và $2 + 2$ có hình vuông cạnh 2.

Đẳng thức này là một ví dụ của một phương pháp mà chương này còn dùng lại. Một song ánh cắt mỗi đối tượng thành các mảnh có hàm sinh đã biết, và tổng theo hình dạng của phép cắt cho một dạng mới của một chuỗi đã biết. @sec:ptid-triple-product cắt bằng một hình chữ nhật thay vì một hình vuông, và thu được tích ba Jacobi.

::: check chk:ptid-generating-functions
1. Tìm hình vuông Durfee của $6 + 4 + 3 + 3 + 1$, và hai phân hoạch bên phải và bên dưới nó.
2. Tìm hệ số của $q^5$ ở vế trái của @eq:ptid-durfee, và so sánh nó với $p(5)$.
3. Viết hàm sinh của các phân hoạch thành các phần đồng dư với 1 theo modulo 3 bằng một ký hiệu $q$-Pochhammer.
:::

---
title: Phân hoạch số nguyên theo số phần
source: content/D1-discrete-mathematics/08-partitions-stirling/04-partitions-by-parts.md
source_hash: "e60ebac6"
translator: agent
reviewed_by: ""
---

Chương 7 đã định nghĩa các phân hoạch của một số nguyên $n$, là các danh sách $\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_\ell \ge 1$ có tổng bằng $n$ (@def:integer-partition), và đếm tất cả chúng bằng tích Euler. Một phân hoạch tập hợp của $[n]$ bỏ qua thứ tự các khối của nó. Một phân hoạch số nguyên bỏ qua nhiều hơn: nó chỉ giữ lại cỡ của các khối. Phân hoạch $13|24$ của $[4]$ có các cỡ khối $2 + 2$, và $12|34$ cùng $14|23$ cũng vậy. Mục này đếm các phân hoạch của $n$ theo số phần của chúng, như các số Stirling đếm các phân hoạch tập hợp theo số khối của chúng.

## Phân hoạch thành $k$ phần

Như ở Chương 2, $p_k(n)$ là số phân hoạch của $n$ thành đúng $k$ phần. Vậy $p_0(0) = 1$, $p_0(n) = 0$ với $n \ge 1$, $p_k(n) = 0$ với $k > n$, và $p(n) = \sum_k p_k(n)$. Ta cũng đặt $p_k(n) = 0$ với $n < 0$.

::: proposition prop:ptn-parts-recurrence (Hệ thức truy hồi cho $p_k(n)$)
Với mọi số nguyên $n, k \ge 1$,
$$ p_k(n) = p_{k-1}(n - 1) + p_k(n - k) . $$ {#eq:ptn-parts-rule}
:::

::: proof
Sắp xếp các phân hoạch của $n$ thành $k$ phần theo phần nhỏ nhất $\lambda_k$ của chúng.

Nếu $\lambda_k = 1$, bỏ phần này đi. Kết quả là một phân hoạch của $n - 1$ thành $k - 1$ phần. Thêm một phần 1 sẽ hoàn tác việc này, nên có $p_{k-1}(n - 1)$ phân hoạch loại này.

Nếu $\lambda_k \ge 2$, trừ 1 khỏi mỗi phần trong $k$ phần. Các phần vẫn dương và vẫn theo thứ tự, nên kết quả là một phân hoạch của $n - k$ thành $k$ phần. Cộng 1 vào mỗi phần sẽ hoàn tác việc này, nên có $p_k(n - k)$ phân hoạch loại này. Nếu $n < k$ thì không có phân hoạch nào, phù hợp với $p_k(n - k) = 0$.
:::

::: lean prop:ptn-parts-recurrence
:::

Hệ thức truy hồi có cùng dạng với các hệ thức cho $S(n, k)$ và $c(n, k)$, với một bước nhảy $k$ ở số hạng thứ hai. Các hàng $n \le 10$ là:

| $n$ | $p_1$ | $p_2$ | $p_3$ | $p_4$ | $p_5$ | $p_6$ | $p_7$ | $p_8$ | $p_9$ | $p_{10}$ | $p(n)$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | | | | | | | | | | 1 |
| 2 | 1 | 1 | | | | | | | | | 2 |
| 3 | 1 | 1 | 1 | | | | | | | | 3 |
| 4 | 1 | 2 | 1 | 1 | | | | | | | 5 |
| 5 | 1 | 2 | 2 | 1 | 1 | | | | | | 7 |
| 6 | 1 | 3 | 3 | 2 | 1 | 1 | | | | | 11 |
| 7 | 1 | 3 | 4 | 3 | 2 | 1 | 1 | | | | 15 |
| 8 | 1 | 4 | 5 | 5 | 3 | 2 | 1 | 1 | | | 22 |
| 9 | 1 | 4 | 7 | 6 | 5 | 3 | 2 | 1 | 1 | | 30 |
| 10 | 1 | 5 | 8 | 9 | 7 | 5 | 3 | 2 | 1 | 1 | 42 |

Cột cuối cùng lặp lại các số $p(n)$ của Chương 7. Cột $p_2$ là $\lfloor n/2 \rfloor$: một phân hoạch $a + b$ của $n$ với $a \ge b \ge 1$ được xác định bởi $b$, và $1 \le b \le n/2$. Gần cuối mỗi hàng, các số là $1, 1, 2, 3, 5, 7, \dots$ đọc ngược lại, chính là các số $p(m)$ (@exr:ptn-parts-small).

## Phân hoạch liên hợp

Chương 7 đã vẽ một phân hoạch thành một biểu đồ Ferrers: mỗi phần là một hàng gồm $\lambda_i$ ô, căn trái, hàng dài nhất ở trên cùng (@fig:gf-ferrers). Hãy đọc cùng biểu đồ đó theo cột thay vì theo hàng, như trong @fig:ptn-conjugate. Các cột cũng ngắn dần từ trái sang phải, nên độ dài của chúng tạo thành một phân hoạch của cùng số đó.

::: definition def:conjugate-partition (Phân hoạch liên hợp)
Cho $\lambda = (\lambda_1, \dots, \lambda_\ell)$ là một phân hoạch của $n$. **Phân hoạch liên hợp** $\lambda'$ của nó có các phần
$$ \lambda'_j = \text{số các } i \text{ với } \lambda_i \ge j , \qquad j = 1, 2, \dots, \lambda_1 . $$
Biểu đồ Ferrers của nó là biểu đồ của $\lambda$ lấy đối xứng qua đường chéo xuất phát từ góc trên bên trái, sao cho các hàng trở thành các cột.
:::

::: lean def:conjugate-partition
:::

::: figure fig:ptn-conjugate {fig=d1-conjugate-partition width=0.75}
Phân hoạch $5 + 3 + 3 + 1$ và phân hoạch liên hợp $4 + 3 + 3 + 1 + 1$ của nó. Cột đầu tiên của biểu đồ bên trái, được tô bóng, có 4 ô và trở thành hàng đầu tiên của biểu đồ bên phải. Mỗi biểu đồ có 12 ô.
:::

Với $\lambda = 5 + 3 + 3 + 1$, có bốn phần ít nhất bằng 1, ba phần ít nhất bằng 2 và ít nhất bằng 3, và một phần ít nhất bằng 4 và ít nhất bằng 5. Vậy $\lambda' = 4 + 3 + 3 + 1 + 1$, như trong @fig:ptn-conjugate.

::: theorem thm:conjugate-partition (Phép liên hợp)
Cho $\lambda$ là một phân hoạch của $n$ có $\ell$ phần và phần lớn nhất $\lambda_1$.

1. $\lambda'$ là một phân hoạch của $n$ có $\lambda_1$ phần và phần lớn nhất $\ell$.
2. $(\lambda')' = \lambda$, nên phép liên hợp là một song ánh từ tập các phân hoạch của $n$ lên chính nó.
3. Cho $n, k \ge 0$. Số phân hoạch của $n$ thành đúng $k$ phần bằng số phân hoạch của $n$ có phần lớn nhất đúng bằng $k$. Số phân hoạch của $n$ thành nhiều nhất $k$ phần bằng số phân hoạch có mọi phần không vượt quá $k$.
:::

::: proof
1. Mỗi $\lambda'_j$ với $j \le \lambda_1$ ít nhất bằng 1, vì $\lambda_1 \ge j$. Nếu $\lambda_i \ge j + 1$ thì $\lambda_i \ge j$, nên $\lambda'_j \ge \lambda'_{j+1}$. Tổng $\sum_j \lambda'_j$ đếm các cặp $(i, j)$ với $1 \le j \le \lambda_i$, tức là các ô của biểu đồ, nên nó bằng $n$. Các phần của $\lambda'$ là $\lambda'_1, \dots, \lambda'_{\lambda_1}$, và phần lớn nhất là $\lambda'_1 = \ell$.

2. Các phần được xếp theo thứ tự giảm dần, nên các $i$ với $\lambda_i \ge j$ chính là $1, \dots, \lambda'_j$. Do đó $\lambda_i \ge j$ khi và chỉ khi $\lambda'_j \ge i$. Ô $(i, j)$ nằm trong biểu đồ của $\lambda$ khi và chỉ khi ô $(j, i)$ nằm trong biểu đồ của $\lambda'$, và biểu đồ của $(\lambda')'$ là biểu đồ của $\lambda$. Một ánh xạ là nghịch đảo của chính nó thì là một song ánh.

3. Theo phần 1 và phần 2, phép liên hợp là một song ánh từ tập các phân hoạch có $k$ phần lên tập các phân hoạch có phần lớn nhất bằng $k$. Cộng theo số phần từ 0 đến $k$ để được khẳng định thứ hai.
:::

::: lean thm:conjugate-partition
:::

Định lý cho các hàm sinh của các phân hoạch theo số phần của chúng. Theo Chương 7 (@eq:gf-partitions-at-most), các phân hoạch có các phần không vượt quá $k$ có chuỗi $\prod_{j=1}^{k} \frac{1}{1 - x^j}$, và theo phần 3, các phân hoạch thành nhiều nhất $k$ phần cũng vậy. Một phân hoạch có phần lớn nhất đúng bằng $k$ là một phần $k$ cùng với một phân hoạch của $n - k$ thành các phần không vượt quá $k$. Vậy
$$ \sum_{n \ge 0} p_k(n) \, x^n = \frac{x^k}{(1 - x) (1 - x^2) \cdots (1 - x^k)} . $$ {#eq:ptn-parts-series}
Với $k = 2$, đây là $x^2 / ((1 - x)(1 - x^2))$, và phân thức đơn giản lại cho $\lfloor n/2 \rfloor$.

::: example ex:ptn-self-conjugate (Phân hoạch tự liên hợp)
Một phân hoạch là tự liên hợp khi $\lambda' = \lambda$, tức là biểu đồ của nó đối xứng qua đường chéo. Trong các phân hoạch của 8, đó là $4 + 2 + 1 + 1$ và $3 + 3 + 2$. Bóc biểu đồ của $4 + 2 + 1 + 1$ thành các móc, mỗi móc gồm hàng đầu tiên và cột đầu tiên còn lại: các móc có $7$ và $1$ ô. Với $3 + 3 + 2$, các móc có $5$ và $3$ ô. Một móc đối xứng có một số lẻ ô, và các móc nhỏ dần. @exr:ptn-self-conjugate biến điều này thành một song ánh với các phân hoạch thành các phần lẻ phân biệt.
:::

::: check chk:ptn-parts
1. Tìm phân hoạch liên hợp của $4 + 2 + 1$.
2. Dùng @eq:ptn-parts-rule và bảng để tính $p_3(11)$.
3. Có bao nhiêu phân hoạch của 6 có phần lớn nhất bằng 2? Hãy liệt kê chúng.
:::

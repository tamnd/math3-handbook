---
title: Lời giải
source: content/D1-discrete-mathematics/08-partitions-stirling/solutions.md
source_hash: "1b895774"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ptn-set-partitions
1. $S(8, 3) = 3 \, S(7, 3) + S(7, 2) = 3 \cdot 301 + 63 = 966$.
2. Hàng 4 của @fig:ptn-stirling-triangle là $1, 7, 6, 1$, nên $x^4 = x^{\underline{1}} + 7 x^{\underline{2}} + 6 x^{\underline{3}} + x^{\underline{4}}$.
3. Hai nhóm tạo thành một phân hoạch của 5 người thành hai khối, nên có $S(5, 2) = 15$ cách.
:::

::: answer chk:ptn-bell
1. Hàng 7 bắt đầu bằng phần tử cuối 877 của hàng 6, và mỗi phần tử tiếp theo cộng thêm phần tử ở phía trên bên trái. Hàng đó là $877, 1080, 1335, 1657, 2066, 2589, 3263, 4140$. Vậy $B_7 = 877$ và $B_8 = 4140$.
2. Các quan hệ tương đương tương ứng với các phân hoạch, nên có $B_5 = 52$ quan hệ.
3. Gộp 1 và 4 thành một phần tử. Các phân hoạch của $[4]$ có 1 và 4 trong cùng một khối tương ứng với các phân hoạch của một tập 3 phần tử, nên có $B_3 = 5$ phân hoạch.
:::

::: answer chk:ptn-cycles
1. Từ 1 ta đi tới 3, rồi tới 2, và quay về 1. Hai phần tử 4 và 5 đổi chỗ cho nhau. Vậy hoán vị đó là $(1\,3\,2)(4\,5)$.
2. $c(5, 2) = 4 \, c(4, 2) + c(4, 1) = 4 \cdot 11 + 6 = 50$.
3. $x^{\overline{4}} = x (x + 1)(x + 2)(x + 3) = x^4 + 6x^3 + 11x^2 + 6x$. Các hệ số $6, 11, 6, 1$ của $x, x^2, x^3, x^4$ là hàng 4 của bảng, đúng như @prop:ptn-rising-expansion khẳng định.
:::

::: answer chk:ptn-parts
1. Các cột của biểu đồ của $4 + 2 + 1$ có $3, 2, 1, 1$ ô, nên phân hoạch liên hợp là $3 + 2 + 1 + 1$.
2. $p_3(11) = p_2(10) + p_3(8) = 5 + 5 = 10$.
3. Theo phép liên hợp, số các phân hoạch này bằng số phân hoạch của 6 thành 2 phần, nên có $p_2(6) = 3$. Đó là $2 + 2 + 2$, $2 + 2 + 1 + 1$ và $2 + 1 + 1 + 1 + 1$.
:::

::: answer chk:ptn-table
1. Với nhiều nhất hai hộp, ta có $S(5, 1) + S(5, 2) = 1 + 15 = 16$ cách đặt. Số này bằng $2^5 / 2$. Ở đây hai hộp không bao giờ nhận cùng một tập sách, nên mỗi cách đặt đến từ đúng 2 trong $2^5$ ánh xạ từ các cuốn sách vào hai hộp có nhãn.
2. Có $p_3(7) = 4$ cách: $5 + 1 + 1$, $4 + 2 + 1$, $3 + 3 + 1$ và $3 + 2 + 2$.
3. Mỗi phân hoạch của 4 có nhiều nhất 4 phần, nên có $p(4) = 5$ cách đặt.
:::

## Bài tập

::: solution exr:ptn-small-stirling
1. Thành hai khối: $1 \mid 234$, $134 \mid 2$, $124 \mid 3$, $123 \mid 4$, $12 \mid 34$, $13 \mid 24$ và $14 \mid 23$. Thành ba khối: $12 \mid 3 \mid 4$, $13 \mid 2 \mid 4$, $14 \mid 2 \mid 3$, $1 \mid 23 \mid 4$, $1 \mid 24 \mid 3$ và $1 \mid 2 \mid 34$. Mỗi phân hoạch thành ba khối có một khối hai phần tử, và ta chọn khối đó theo $\binom{4}{2} = 6$ cách.
2. Từ hàng 7, tức là $1, 63, 301, 350, 140, 21, 1$, @eq:ptn-second-rule cho $S(8, 2) = 2 \cdot 63 + 1 = 127$, $S(8, 3) = 3 \cdot 301 + 63 = 966$, $S(8, 4) = 4 \cdot 350 + 301 = 1701$, $S(8, 5) = 5 \cdot 140 + 350 = 1050$, $S(8, 6) = 6 \cdot 21 + 140 = 266$, $S(8, 7) = 7 + 21 = 28$ và $S(8, 1) = S(8, 8) = 1$. Tổng là $1 + 127 + 966 + 1701 + 1050 + 266 + 28 + 1 = 4140$.
:::

::: solution exr:ptn-small-bell
1. Đây là phần 1 của @chk:ptn-bell: hàng đó là $877$, $1080$, $1335$, $1657$, $2066$, $2589$, $3263$, $4140$, với $B_7 = 877$ và $B_8 = 4140$.
2. $B_6 = \sum_{i=0}^{5} \binom{5}{i} B_i = 1 \cdot 1 + 5 \cdot 1 + 10 \cdot 2 + 10 \cdot 5 + 5 \cdot 15 + 1 \cdot 52 = 203$.
3. Một sơ đồ vần là một phân hoạch của năm dòng thơ, nên có $B_5 = 52$ sơ đồ. Với đúng hai vần, có $S(5, 2) = 15$ sơ đồ.
:::

::: solution exr:ptn-cycle-notation
1. $2\,3\,1\,5\,4 = (1\,2\,3)(4\,5)$ và $6\,5\,4\,3\,2\,1 = (1\,6)(2\,5)(3\,4)$.
2. Hoán vị đó biến 1 thành 5, 2 thành 1, 3 thành 6, 4 thành 4, 5 thành 2 và 6 thành 3, nên từ tương ứng là $5\,1\,6\,4\,2\,3$.
3. Nghịch đảo chạy ngược mỗi chu trình: $\sigma^{-1} = (1\,3\,4)(2\,7)(5\,8)(6)$, tức là từ $3\,7\,4\,1\,8\,6\,2\,5$. Bình phương đi hai bước dọc theo mỗi chu trình. Trên một chu trình độ dài 2, đó là ánh xạ đồng nhất, nên $\sigma^2 = (1\,3\,4)$, tức là từ $3\,2\,4\,1\,5\,6\,7\,8$.
:::

::: solution exr:ptn-conjugates
1. Các cột của $6 + 4 + 1$ có $3, 2, 2, 2, 1, 1$ ô, nên phân hoạch liên hợp là $3 + 2 + 2 + 2 + 1 + 1$. Biểu đồ của $3 + 3 + 3$ là một hình vuông, và biểu đồ của $5 + 1 + 1 + 1 + 1$ là một móc có hai cánh dài bằng nhau. Cả hai đều tự liên hợp.
2. Với 6, chỉ có một phân hoạch là $3 + 2 + 1$. Với 9, có hai phân hoạch là $5 + 1 + 1 + 1 + 1$ và $3 + 3 + 3$. Để tìm chúng, hãy để ý rằng hàng đầu tiên và cột đầu tiên của một biểu đồ đối xứng có cùng độ dài $a$, và chúng chứa $2a - 1$ ô. Sau đó thử từng giá trị $a$.
:::

::: solution exr:ptn-falling-powers
1. Theo hàng 4 của @fig:ptn-stirling-triangle, $x^4 = x^{\underline{1}} + 7 x^{\underline{2}} + 6 x^{\underline{3}} + x^{\underline{4}}$.
2. Theo @thm:hockey-stick, $\sum_{j=0}^{m-1} \binom{j}{k} = \binom{m}{k+1}$. Nhân với $k!$: $\sum_{j=0}^{m-1} j^{\underline{k}} = \frac{m^{\underline{k+1}}}{k + 1}$. Vậy
$$ \sum_{j=0}^{m-1} j^4 = \frac{m^{\underline{2}}}{2} + \frac{7 m^{\underline{3}}}{3} + \frac{6 m^{\underline{4}}}{4} + \frac{m^{\underline{5}}}{5} . $$
Với $m = 4$, các số hạng là $6 + 56 + 36 + 0 = 98$, và $0 + 1 + 16 + 81 = 98$.
3. Trước hết, $x \cdot x^{\underline{k}} = (x - k) x^{\underline{k}} + k x^{\underline{k}} = x^{\underline{k+1}} + k x^{\underline{k}}$. Với $n = 0$, cả hai vế của @eq:ptn-powers đều bằng 1. Nếu đẳng thức đúng với $n - 1$, thì
$$ x^n = \sum_k S(n - 1, k) \, x \cdot x^{\underline{k}} = \sum_k S(n - 1, k) \bigl( x^{\underline{k+1}} + k \, x^{\underline{k}} \bigr) . $$
Hệ số của $x^{\underline{k}}$ là $S(n - 1, k - 1) + k \, S(n - 1, k)$, và theo @eq:ptn-second-rule, hệ số này bằng $S(n, k)$.
:::

::: solution exr:ptn-one-cycle
1. Theo @eq:ptn-first-rule, $c(n, 1) = (n - 1) \, c(n - 1, 1) + c(n - 1, 0)$, và $c(n - 1, 0) = 0$ với $n \ge 2$. Với $c(1, 1) = 1$, quy nạp cho $c(n, 1) = (n - 1)!$. Để đếm trực tiếp, hãy viết chu trình duy nhất theo dạng chuẩn $(1 \; a_2 \; \cdots \; a_n)$. Các phần tử $a_2, \dots, a_n$ là một thứ tự tùy ý của $2, \dots, n$, nên có $(n - 1)!$ chu trình.
2. Một hoán vị có $n - 1$ chu trình thì có một chu trình độ dài 2 và $n - 2$ điểm bất động. Nó được xác định bởi hai phần tử của chu trình độ dài 2 đó, nên có $\binom{n}{2}$ hoán vị. Tương tự, một phân hoạch thành $n - 1$ khối có một khối hai phần tử và $n - 2$ khối một phần tử, nên $S(n, n - 1) = \binom{n}{2}$.
3. Một hoán vị có $n - 2$ chu trình có tổng các độ dài chu trình bằng $n$, nên nó có một chu trình độ dài 3 hoặc hai chu trình độ dài 2, và các điểm bất động ở những chỗ còn lại. Một chu trình độ dài 3: chọn 3 phần tử của nó và một trong $2! = 2$ thứ tự vòng, điều này cho $2\binom{n}{3}$. Hai chu trình độ dài 2: chọn 4 phần tử và một trong 3 cách ghép cặp chúng, điều này cho $3\binom{n}{4}$.
:::

::: solution exr:ptn-second-column
1. $S(1, 2) = 0 = 2^0 - 1$. Nếu $S(n, 2) = 2^{n-1} - 1$, thì $S(n + 1, 2) = 2 \, S(n, 2) + S(n, 1) = 2^n - 2 + 1 = 2^n - 1$.
2. Viết $H_m = 1 + \frac12 + \dots + \frac1m$. Theo @eq:ptn-first-rule và phần đầu của @exr:ptn-one-cycle, $c(n + 1, 2) = n \, c(n, 2) + (n - 1)!$. Chia cho $n!$:
$$ \frac{c(n + 1, 2)}{n!} = \frac{c(n, 2)}{(n - 1)!} + \frac{1}{n} . $$
Vì $c(2, 2) = 1 = 1! \, H_1$, quy nạp cho $c(n, 2) = (n - 1)! \, H_{n-1}$.
3. $S(5, 2) = 2^4 - 1 = 15$ và $c(5, 2) = 24 \bigl( 1 + \frac12 + \frac13 + \frac14 \bigr) = 24 \cdot \frac{25}{12} = 50$. Cả hai đều khớp với các bảng.
:::

::: solution exr:ptn-parts-small
1. Một phân hoạch của $n$ thành $n - 1$ phần có tổng các phần trừ đi $n - 1$ bằng 1, nên một phần bằng 2 và các phần khác bằng 1. Với $n - 2$ phần, phần dư là 2, nên phân hoạch là $3 + 1 + \dots + 1$ hoặc $2 + 2 + 1 + \dots + 1$. Phân hoạch thứ hai cần $n - 2 \ge 2$.
2. Bỏ cột đầu tiên của biểu đồ của một phân hoạch của $n$ thành $n - m$ phần. Phần còn lại là một phân hoạch của $m$ thành nhiều nhất $n - m$ phần. Mỗi phân hoạch của $m$ có nhiều nhất $m$ phần, và $m \le n - m$, nên mọi phân hoạch của $m$ đều xuất hiện. Thêm lại cột đó để được ánh xạ ngược. Vậy $p_{n-m}(n) = p(m)$.
3. Với $p_3(n) = p_2(n - 1) + p_3(n - 3)$ và $p_2(n) = \lfloor n/2 \rfloor$, các giá trị với $n = 0, \dots, 12$ là $0, 0, 0, 1, 1, 2, 3, 4, 5, 7, 8, 10, 12$. Các số $n^2/12$ là $0, 0.08, 0.33, 0.75, 1.33, 2.08, 3, 4.08, 5.33, 6.75, 8.33, 10.08, 12$. Trong mọi trường hợp, $p_3(n)$ là số nguyên gần $n^2/12$ nhất.
:::

::: solution exr:ptn-no-singletons
1. $N_0 = 1$ và $N_1 = 0$. Với $n = 2, 3$, phân hoạch duy nhất là một khối, nên $N_2 = N_3 = 1$. Với $n = 4$, các cỡ khối là $4$ hoặc $2 + 2$, điều này cho $1 + 3 = 4$. Với $n = 5$, chúng là $5$ hoặc $3 + 2$, điều này cho $1 + \binom{5}{3} = 11$. Vậy bài thơ có 11 sơ đồ vần.
2. Trong một phân hoạch của $[n]$, gọi $J$ là tập các phần tử mà khối của chúng chỉ có một phần tử, với $|J| = j$. Các phần tử còn lại, gồm $n - j$ phần tử, tạo thành một phân hoạch không có khối một phần tử. Chọn $J$ theo $\binom{n}{j}$ cách và phần còn lại theo $N_{n-j}$ cách. Quy tắc cộng theo $j$ cho $B_n$. Với $n = 5$: $11 + 5 \cdot 4 + 10 \cdot 1 + 10 \cdot 1 + 5 \cdot 0 + 1 = 52$.
:::

::: solution exr:ptn-compute
`Second(10)` và `First(10)` của `examples/D1/stirling` cho các tam giác. Phép kiểm thử `TestRowSums` kiểm tra tổng các hàng so với `BellSum` và $n!$ cho tới $n = 100$. Hàng 10 của $S$ là $1, 511, 9330, 34105, 42525, 22827, 5880, 750, 45, 1$ với tổng $B_{10} = 115975$. Tổng hàng 10 của $c$ bằng $10! = 3628800$.

1. Xem ở trên.
2. $B_{25} = 4638590332229999353 < 2^{64}$ và $B_{26} = 49631246523618756274 > 2^{64}$, nên $n$ nhỏ nhất là 26. Đây là kết quả in ra của `ExampleBellTriangle`. Với $c(n, 2)$, $n$ nhỏ nhất là 22.
3. Theo modulo 2, dãy là $1, 1, 0, 1, 1, 0, \dots$ với chu kỳ 3. Theo modulo 3, dãy bắt đầu bằng $1, 1, 2, 2, 0, 1, 2, 1, 0, 0, 1, 0, 1$ và có chu kỳ 13.
:::

::: solution exr:ptn-lean
1. `σ.cycleType` liệt kê các độ dài chu trình ít nhất bằng 2. Số điểm bất động là `Fintype.card α - σ.cycleType.sum`. Thêm chừng ấy phần 1 vào `σ.cycleType` rồi sắp xếp, ta được kiểu chu trình theo nghĩa của chương này. Với $\sigma$ của @fig:ptn-cycles, `σ.cycleType` là đa tập $\{3, 2, 2\}$, với tổng 7. Vậy $\sigma$ có $8 - 7 = 1$ điểm bất động, và kiểu chu trình của nó là $3 + 2 + 2 + 1$.
2. Ánh xạ đồng nhất chỉ có các điểm bất động, nên nó không có chu trình nào độ dài ít nhất 2:
```lean
example : (1 : Equiv.Perm (Fin 5)).cycleType = 0 :=
  Equiv.Perm.cycleType_one
```
3. Hệ thức truy hồi đúng theo định nghĩa, nên trong Mathlib bổ đề được chứng minh bằng `rfl`:
```lean
example (n k : ℕ) :
    Nat.stirlingSecond (n + 1) (k + 1) =
      (k + 1) * Nat.stirlingSecond n (k + 1) + Nat.stirlingSecond n k :=
  Nat.stirlingSecond_succ_succ n k

example : Nat.stirlingSecond 6 3 = 90 := by decide

example : Nat.stirlingFirst 5 2 = 50 := by decide
```
4. Đặt $b_i = \pi(a_i)$. Khi đó $\tau(b_i) = \pi \sigma \pi^{-1} \pi(a_i) = \pi(\sigma(a_i)) = \pi(a_{i+1})= b_{i+1}$, với $a_{\ell+1} = a_1$. Các $b_i$ khác nhau vì $\pi$ là đơn ánh. Vậy $(b_1 \; \cdots \; b_\ell)$ là một chu trình của $\tau$ có độ dài $\ell$. Vì $\pi$ biến các chu trình của $\sigma$ thành các chu trình của $\tau$ theo cách này, $\sigma$ và $\tau$ có cùng kiểu chu trình.
:::

::: hint exr:ptn-stirling-binomial
1. Gọi $j$ là số phần tử của $[n]$ không nằm trong khối của $n + 1$. Chọn chúng theo $\binom{n}{j}$ cách và chia chúng vào $k$ khối còn lại theo $S(j, k)$ cách.
2. Gọi $j$ là số phần tử của $[n]$ không nằm trên chu trình của $n + 1$. Chúng tạo thành $k$ chu trình theo $c(j, k)$ cách. Chu trình của $n + 1$ chứa $n - j + 1$ phần tử, và nó có $(n - j)!$ thứ tự vòng.
3. Tổng theo $k$ của vế trái là $B_{n+1}$, và tổng của vế phải là $\sum_j \binom{n}{j} B_j$. Đây là @eq:ptn-bell-rule.
:::

::: hint exr:ptn-at-most
1. Bỏ cột đầu tiên của biểu đồ. Ánh xạ ngược của nó thêm một cột gồm $k$ ô, và nó điền các phần bằng 0 khi có ít hơn $k$ phần.
2. Theo phép liên hợp, số phân hoạch của $n - k$ thành nhiều nhất $k$ phần bằng số phân hoạch có các phần nhiều nhất bằng $k$. Sau đó nhân @eq:gf-partitions-at-most với $x^k$.
3. Trừ $k - 1, k - 2, \dots, 1, 0$ khỏi các phần của một phân hoạch thành $k$ phần phân biệt, bắt đầu từ phần lớn nhất trở xuống.
:::

::: hint exr:ptn-self-conjugate
Trong một biểu đồ đối xứng, móc của $(i, i)$ có $2(\lambda_i - i) + 1$ ô, một số lẻ, và các số này giảm ngặt theo $i$. Ngược lại, hãy đặt các số lẻ $h_1 > h_2 > \dots$ thành các móc đối xứng, móc này nằm trong móc kia. Với $n = 8$, hai vế là $\{4 + 2 + 1 + 1, \; 3 + 3 + 2\}$ và $\{7 + 1, \; 5 + 3\}$. Với $n = 12$, chúng là $\{6 + 2 + 1 + 1 + 1 + 1, \; 5 + 3 + 2 + 1 + 1, \; 4 + 4 + 2 + 2\}$ và $\{11 + 1, \; 9 + 3, \; 7 + 5\}$.
:::

::: hint exr:ptn-cycle-types
1. Cố định một khuôn có $m_i$ cặp dấu ngoặc độ dài $i$, và điền vào đó từng từ trong $n!$ từ. Mỗi hoán vị thuộc kiểu đó xuất hiện $\prod_i i^{m_i} m_i!$ lần: mỗi chu trình độ dài $i$ có $i$ phép xoay vòng, và $m_i$ chu trình độ dài $i$ có thể đổi chỗ cho nhau theo $m_i!$ cách.
2. Các kiểu $1 + 1 + 1 + 1$, $2 + 1 + 1$, $2 + 2$, $3 + 1$ và $4$ cho $1, 6, 3, 8, 6$, với tổng 24.
3. Các kiểu có $m_1 = 0$ là $2 + 2$ và $4$, nên $D_4 = 3 + 6 = 9$.
:::

::: hint exr:ptn-dobinski
1. Với $m \ge k$, $\frac{m^{\underline{k}}}{m!} = \frac{1}{(m - k)!}$, và với $m < k$, số hạng bằng 0.
2. Với mỗi $m$, $\frac{m^n}{m!} = \sum_{k=0}^{n} S(n, k) \frac{m^{\underline{k}}}{m!}$ là một tổng hữu hạn. Cộng $n + 1$ chuỗi hội tụ theo $m$ từng số hạng một, và dùng phần 1.
3. Tổng $\frac1e \sum_{m=0}^{29} \frac{m^5}{m!}$ khớp với $B_5 = 52$ tới nhiều chữ số thập phân.
4. Phân phối Poisson gán cho $m$ xác suất $e^{-1}/m!$. Các mômen bậc 1 và bậc 2 là $B_1 = 1$ và $B_2 = 2$, nên phương sai là $2 - 1^2 = 1$.
:::

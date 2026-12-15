---
title: Lời giải
source: content/D1-discrete-mathematics/06-recurrence-relations/solutions.md
source_hash: "c917853c"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rec-first-examples
1. $2^{10} - 1 = 1023$ bước.
2. Trong cả hai trường hợp là 6 miền, ít hơn một so với 7 miền của ba đường thẳng ở vị trí tổng quát. Hai đường thẳng song song tạo ra 3 dải, và đường thẳng thứ ba cắt cả ba dải. Ba đường thẳng qua một điểm tạo ra 6 góc quanh điểm đó.
3. $1 + 1 + 1 + 1$, $1 + 1 + 2$, $1 + 2 + 1$, $2 + 1 + 1$ và $2 + 2$.
:::

::: answer chk:rec-distinct
1. $x^2 - 7x + 12 = (x - 3)(x - 4)$, với các nghiệm 3 và 4.
2. $a_n = b_1 3^n + b_2 4^n$ với $b_1 + b_2 = 2$ và $3b_1 + 4b_2 = 7$, nên $b_1 = b_2 = 1$ và $a_n = 3^n + 4^n$.
3. Đa thức đặc trưng là $x^2 - 4$, nên $r = 2$ và $r = -2$.
:::

::: answer chk:rec-repeated
1. $a_n = (b_1 + b_2 n) 2^n$ với $b_1 = 0$ và $2b_2 = 2$, nên $a_n = n 2^n$.
2. $a_n = b_1 + b_2 n + b_3 (-2)^n$.
3. Không. Nghiệm 2 có bội 2, nên đa thức đứng trước $2^n$ phải có bậc không quá 1. Tính trực tiếp: $n^2 - 2(n-1)^2 + (n-2)^2 = 2$, nên $a_n - 4a_{n-1} + 4a_{n-2} = 2 \cdot 2^n \ne 0$.
:::

::: answer chk:rec-inhomogeneous
1. Số hạng thêm là $3 = 3 \cdot 1^n$, và 1 không là nghiệm của $x - 5$. Vậy một hằng số $c$ thỏa mãn: $c = 5c + 3$ cho $c = -\frac34$.
2. Số hạng thêm là $n^2 \cdot 1^n$, và 1 là nghiệm của $x - 1$ với $m = 1$. Vậy dạng nghiệm là $n(\alpha n^2 + \beta n + \gamma)$. Với một đa thức $u$ bậc 2, $u_n - u_{n-1}$ có bậc không quá 1 (@lem:rec-step), nên nó không thể bằng $n^2$.
3. Một nghiệm riêng hằng $c = 2c + 3$ cho $c = -3$. Khi đó $a_n = b 2^n - 3$, và $a_0 = 1$ cho $b = 4$: $a_n = 2^{n+2} - 3$.
:::

::: answer chk:rec-binet
1. $\phi^3 = \phi^2 + \phi = 2\phi + 1$ và $\phi^4 = 2\phi^2 + \phi = 3\phi + 2$.
2. $122.99 / \sqrt{5} \approx 55.004$, nên $F_{10} = 55$.
3. $F_{10} = 5(16 - 5) = 55$, $F_{11} = 25 + 64 = 89$, $F_{20} = 55(178 - 55) = 6765$ và $F_{21} = 55^2 + 89^2 = 10946$.
:::

::: answer chk:rec-nonlinear
1. Với $b_n = \log_2 a_n$, ta có $b_{n+1} = 3b_n$ và $b_0 = 1$, nên $a_n = 2^{3^n}$.
2. $b_{n+1} = b_n + 2$ và $b_0 = 1$, nên $b_n = 2n + 1$ và $a_n = \frac{1}{2n+1}$.
3. Với $m_j = M(2^j)$, ta có $m_j = 2m_{j-1} + 1$ và $m_0 = 0$, nên $m_j = 2^j - 1$ và $M(n) = n - 1$.
:::

## Bài tập

::: solution exr:rec-solve-distinct
1. Các nghiệm của $x^2 - 5x + 6$ là 2 và 3. Từ $b_1 + b_2 = 1$ và $2b_1 + 3b_2 = 4$ ta được $b_2 = 2$ và $b_1 = -1$, nên $a_n = 2 \cdot 3^n - 2^n$. Kiểm tra: $a_2 = 20 - 6 = 14 = 18 - 4$ và $a_3 = 70 - 24 = 46 = 54 - 8$.
2. Các nghiệm của $x^2 - x - 2$ là 2 và $-1$. Từ $b_1 + b_2 = 2$ và $2b_1 - b_2 = 1$ ta được $b_1 = b_2 = 1$, nên $a_n = 2^n + (-1)^n$. Kiểm tra: $a_2 = 1 + 4 = 5$ và $a_3 = 5 + 2 = 7 = 8 - 1$.
3. Các nghiệm của $x^2 - 9$ là 3 và $-3$. Từ $b_1 + b_2 = 0$ và $3b_1 - 3b_2 = 6$ ta được $b_1 = 1$ và $b_2 = -1$, nên $a_n = 3^n - (-3)^n$, bằng 0 khi $n$ chẵn và bằng $2 \cdot 3^n$ khi $n$ lẻ. Kiểm tra: $a_2 = 0$ và $a_3 = 54 = 9 \cdot 6$.
:::

::: solution exr:rec-characteristic
1. $x^2 - 2x - 3 = (x - 3)(x + 1)$, với các nghiệm đơn 3 và $-1$. Các nghiệm của hệ thức là $b_1 3^n + b_2 (-1)^n$.
2. $x^3 - 6x^2 + 11x - 6 = (x - 1)(x - 2)(x - 3)$, với ba nghiệm đơn. Các nghiệm của hệ thức là $b_1 + b_2 2^n + b_3 3^n$.
3. $x^2 - 2x + 1 = (x - 1)^2$, với nghiệm 1 bội 2. Các nghiệm của hệ thức là $b_1 + b_2 n$: các cấp số cộng.
4. $x^3 - x^2 - x + 1 = (x - 1)^2 (x + 1)$. Các nghiệm của hệ thức là $b_1 + b_2 n + b_3 (-1)^n$.
:::

::: solution exr:rec-first-order
1. Một hằng số $c = 3c + 2$ cho $c = -1$, nên $a_n = b 3^n - 1$, và $a_0 = 0$ cho $a_n = 3^n - 1$. Các số hạng là 0, 2, 8.
2. Số hạng thêm $2n - 1$ là một đa thức bậc 1 nhân với $1^n$, và 1 là nghiệm của $x - 1$, nên ta thử $n(\alpha n + \beta)$. Quy tắc đòi hỏi $\alpha(2n - 1) + \beta = 2n - 1$, nên $\alpha = 1$ và $\beta = 0$. Với $a_0 = 0$, $a_n = n^2$. Các số hạng là 0, 1, 4: tổng của $n$ số lẻ đầu tiên là $n^2$.
3. Một hằng số $c = -c + 4$ cho $c = 2$, nên $a_n = 2 + b(-1)^n$, và $a_0 = 1$ cho $b = -1$: $a_n = 2 - (-1)^n$. Các số hạng là 1, 3, 1.
:::

::: solution exr:rec-hanoi-count
1. Trong lời giải, đĩa $n$ di chuyển một lần, ở giữa. Mọi bước khác thuộc về một trong hai lời giải cho $n - 1$ đĩa phía trên. Vậy nếu $c_j(n)$ là số lần di chuyển của đĩa $j$, thì $c_n(n) = 1$ và $c_j(n) = 2 c_j(n-1)$ khi $j < n$. Điều này cho $c_j(n) = 2^{n-j}$, và $2^{n-1} + 2^{n-2} + \dots + 1 = 2^n - 1$.
2. $2^{10} - 1 = 1023$ bước, trong đó $2^9 = 512$ bước di chuyển đĩa nhỏ nhất.
3. Ở các bước lẻ 1, 3, 5, và cứ thế. Chứng minh bằng quy nạp theo $n$. Khối đầu tiên gồm $2^{n-1} - 1$ bước có đĩa nhỏ nhất ở các bước lẻ của nó. Bước $2^{n-1}$ là của đĩa lớn nhất, một bước chẵn khi $n \ge 2$. Khối thứ hai được dịch đi $2^{n-1}$, một số chẵn. Trong @fig:rec-hanoi, đĩa nhỏ nhất di chuyển ở các bước 1, 3, 5 và 7.
:::

::: solution exr:rec-domino-strip
1. Ô trên của cột đầu tiên nằm trong một quân domino đứng hoặc một quân domino nằm. Nếu quân domino đứng, nó lấp đầy cột đầu tiên, và phần còn lại là một cách lát dải $2 \times (n-1)$. Nếu nó nằm, nó lấp phần trên của hai cột đầu, và khi đó ô dưới của cột đầu tiên phải nằm trong một quân domino nằm ngay bên dưới nó. Hai quân domino này lấp đầy hai cột đầu, và phần còn lại là một cách lát dải $2 \times (n-2)$. Vậy $d_n = d_{n-1} + d_{n-2}$, với $d_0 = 1 = F_1$ và $d_1 = 1 = F_2$, và $d_n = F_{n+1}$ theo quy nạp mạnh.
2. Đọc cách lát từ trái sang phải. Thay mỗi quân domino đứng bằng một ô vuông, và mỗi cặp quân domino nằm chồng lên nhau bằng một quân domino. Theo phần 1, đây là một song ánh giữa hai loại cách lát, vì cả hai đều được dựng theo cùng một cách từ mảnh đầu tiên của chúng.
:::

::: solution exr:rec-no-adjacent-ones
1. Lấy một từ độ dài $n \ge 2$ không có hai chữ số 1 nào đứng cạnh nhau. Nếu nó kết thúc bằng 0, thì đứng trước đó có thể là một từ tốt bất kỳ độ dài $n - 1$. Nếu nó kết thúc bằng 1, thì nó kết thúc bằng 01, và đứng trước đó có thể là một từ tốt bất kỳ độ dài $n - 2$. Vậy $w_n = w_{n-1} + w_{n-2}$. Vì $w_0 = 1 = F_2$ và $w_1 = 2 = F_3$, ta có $w_n = F_{n+2}$ theo quy nạp mạnh.
2. Một tập con $S$ của $[n]$ ứng với từ có chữ số 1 ở vị trí $i$ khi và chỉ khi $i \in S$ (Chương 1). Không có hai số liên tiếp nghĩa là không có hai chữ số 1 đứng cạnh nhau. Vậy có $F_{n+2}$ tập con như vậy, và $F_{12} = 144$ khi $n = 10$.
3. Cho $v_n$ là số cần đếm. Một từ tốt kết thúc bằng 0 sau một từ tốt độ dài $n - 1$, hoặc bằng 01 hay 02 sau một từ tốt độ dài $n - 2$. Vậy $v_n = v_{n-1} + 2v_{n-2}$ với $v_0 = 1$ và $v_1 = 3$. Các nghiệm là 2 và $-1$, và $b_1 + b_2 = 1$, $2b_1 - b_2 = 3$ cho $b_1 = \frac43$ và $b_2 = -\frac13$. Vậy $v_n = \frac{2^{n+2} - (-1)^n}{3}$. Kiểm tra: $v_2 = 5$, gồm 00, 01, 02, 10 và 20.
:::

::: solution exr:rec-hanoi-adjacent
1. Đĩa lớn nhất phải đi từ cọc 1 sang cọc 2 rồi từ cọc 2 sang cọc 3. Khi nó đi từ 1 sang 2, các đĩa khác phải nằm hết trên cọc 3, và khi nó đi từ 2 sang 3, chúng phải nằm hết trên cọc 1. Vậy một lời giải chuyển $n - 1$ đĩa phía trên từ cọc 1 sang cọc 3, rồi chuyển đĩa lớn nhất, rồi chuyển $n - 1$ đĩa trở lại cọc 1. Sau đó nó chuyển đĩa lớn nhất một lần nữa và chuyển $n - 1$ đĩa sang cọc 3. Mỗi lần trong ba lần chuyển $n - 1$ đĩa cần ít nhất $a_{n-1}$ bước, theo cùng các quy tắc. Vậy $a_n = 3a_{n-1} + 2$, và số bước này là đủ.
2. Một hằng số $c = 3c + 2$ cho $c = -1$, và $a_0 = 0$ cho $a_n = 3^n - 1$.
3. Lời giải đi qua $3^n - 1 + 1 = 3^n$ cách xếp, kể cả cách xếp ban đầu. Chúng phân biệt. Theo quy nạp, ba lần chuyển $n - 1$ đĩa nhỏ hơn đi qua các cách xếp phân biệt của các đĩa đó. Trong ba lần chuyển đó, đĩa lớn nhất lần lượt nằm ở cọc 1, cọc 2 và cọc 3. Vậy lời giải đi qua $3^n$ cách xếp phân biệt. Một cách xếp không có đĩa nào nằm trên đĩa nhỏ hơn được xác định bởi cọc của mỗi đĩa, nên có đúng $3^n$ cách xếp như vậy, và lời giải đi qua tất cả chúng.
:::

::: solution exr:rec-inhomogeneous
1. Ở đây $s = 1$ không là nghiệm của $x - 2$, và $d = 1$, nên thử $u_n = \alpha n + \beta$. Quy tắc đòi hỏi $\alpha n + \beta = 2\alpha(n - 1) + 2\beta + n$, nên $\alpha = 2\alpha + 1$ và $\beta = -2\alpha + 2\beta$. Do đó $\alpha = -1$, $\beta = -2$, và $a_n = b 2^n - n - 2$. Với $a_0 = 0$, $b = 2$ và $a_n = 2^{n+1} - n - 2$. Kiểm tra: $a_1 = 1$ và $a_2 = 4$.
2. Bây giờ $s = 2$ là nghiệm của $x - 2$ với $m = 1$, nên thử $u_n = c n 2^n$. Quy tắc đòi hỏi $c n = c(n - 1) + 1$, nên $c = 1$. Khi đó $a_n = (b + n) 2^n$, và $a_0 = 1$ cho $a_n = (n + 1) 2^n$. Kiểm tra: $a_1 = 2 + 2 = 4$.
3. Bây giờ $s = 2$ là nghiệm của $(x - 2)^2$ với $m = 2$, nên thử $u_n = c n^2 2^n$. Sau khi chia cho $2^n$, quy tắc đòi hỏi $c n^2 = 2c(n - 1)^2 - c(n - 2)^2 + 1 = c(n^2 - 2) + 1$, nên $c = \frac12$. Khi đó $a_n = (b_1 + b_2 n) 2^n + n^2 2^{n-1}$. Từ $a_0 = 0$ ta có $b_1 = 0$, và từ $a_1 = 0$ ta có $2b_2 + 1 = 0$. Vậy $a_n = (n^2 - n) 2^{n-1} = n(n-1) 2^{n-1}$. Kiểm tra: $a_2 = 4$ và $a_3 = 4 \cdot 4 + 8 = 24 = 3 \cdot 2 \cdot 4$.
:::

::: solution exr:rec-divide-conquer
Với $n = 2^j$, $k_j = 3k_{j-1} + 2^j$ và $k_0 = 1$. Vì 2 không là nghiệm của $x - 3$, thử $c 2^j$: $c = \frac32 c + 1$ cho $c = -2$. Vậy $k_j = b 3^j - 2^{j+1}$, và $k_0 = 1$ cho $b = 3$: $k_j = 3^{j+1} - 2^{j+1}$. Kiểm tra: $k_1 = 3 + 2 = 5 = 9 - 4$. Theo $n$,
$$ K(n) = 3 n^{\log_2 3} - 2n , $$
với $\log_2 3 \approx 1.585$. Với $n = 1024$, số này khoảng $3 \cdot 59049 \approx 1.8 \cdot 10^5$ bước so với $n^2 \approx 10^6$, và lợi thế tăng lên cùng với $n$. Đây là phương pháp của A. Karatsuba.
:::

::: solution exr:rec-fibonacci-compute
Gói `examples/D1/fibonacci` làm phần 1 và phần 3. Các kiểm thử của nó cho thấy lần sai đầu tiên của số dấu phẩy động tại $n = 76$, như Mục 5 trình bày. Vòng lặp với `uint64` đúng cho đến $F_{93} = 12200160415121876738$, và $F_{94}$ bị tràn số, như trong F1 Chương 7. Với phần 2, vòng lặp với số nguyên lớn thực hiện $n$ phép cộng các số khoảng $0.7n$ bit, nên thời gian của nó tăng như $n^2$. Phương pháp nhân đôi nhanh thực hiện khoảng $\log_2 n$ vòng, và thời gian của nó bị chi phối bởi vài phép nhân cuối cùng của các số khoảng $0.7n$ bit. Vậy với $n = 10^6$, vòng lặp chậm hơn nhiều so với phương pháp nhân đôi nhanh. Đẳng thức Cassini đúng với mọi $n$, như kiểm thử `TestCassini` kiểm tra khi $n \le 300$.
:::

::: solution exr:rec-binet-lean
Sau đây là một chứng minh cho phần 1 và phần 2.

```lean
import Mathlib

open Real
open scoped goldenRatio

example : (Nat.fib 10 : ℝ) = (φ ^ 10 - ψ ^ 10) / √5 :=
  Real.coe_fib_eq 10

example : φ ^ 3 = 2 * φ + 1 := by
  linear_combination (φ + 1) * Real.goldenRatio_sq
```

Chứng minh thứ hai đúng vì hai vế khác nhau một lượng $(\phi + 1)(\phi^2 - \phi - 1)$. Với phần 3, viết lại bằng `Nat.fib_add_two` mười lần, từ `Nat.fib 0 = 0` và `Nat.fib 1 = 1`, hoặc để `simp [Nat.fib_add_two]` làm việc đó. Tactic `decide` tính trực tiếp `Nat.fib 12`. Cả hai đều cho 144.
:::

::: solution exr:rec-repeated-root
1. Gợi ý: $a_n = (b_1 + b_2 n) 2^n$ với $b_1 = 1$ và $2(1 + b_2) = 4$. Đáp số là $a_n = (n + 1) 2^n$.
2. Gợi ý: $(\Delta_1 s)_n = s_{n+1} - s_n = (n + 1)^2$, một đa thức bậc 2. Theo @lem:rec-step, thêm ba bước $\Delta_1$ cho không, và theo @lem:rec-peel, $L_{(x-1)^4} s = \Delta_1 \Delta_1 \Delta_1 \Delta_1 s = 0$. Khi đó @thm:repeated-roots-solution cho một đa thức bậc không quá 3. Khớp với $0, 1, 5, 14$ cho $s_n = \frac{n(n+1)(2n+1)}{6}$.
3. Gợi ý: theo @lem:rec-peel, $L_{(x-r)^m} a$ là kết quả của việc áp dụng $\Delta_r$ $m$ lần cho $a$. Theo phần 2 của @lem:rec-step, mỗi bước làm giảm bậc của đa thức đứng trước $r^n$.
:::

::: solution exr:rec-binet-identities
1. Gợi ý: khai triển $(\phi^{n+1} - \psi^{n+1})(\phi^{n-1} - \psi^{n-1}) - (\phi^n - \psi^n)^2$. Các số hạng $\phi^{2n}$ và $\psi^{2n}$ triệt tiêu nhau, và phần còn lại là $(\phi\psi)^{n-1} \bigl( 2\phi\psi - \phi^2 - \psi^2 \bigr) = -(\phi\psi)^{n-1} (\phi - \psi)^2 = (-1)^n \cdot 5$.
2. Gợi ý: các số hạng chéo cho $-2(\phi\psi)^n - 2(\phi\psi)^{n+1} = 0$. Sau đó dùng $1 + \phi^2 = \phi(\phi - \psi) = \sqrt{5}\phi$ và $1 + \psi^2 = -\sqrt{5}\psi$.
3. Gợi ý: $\phi^n + \psi^n$ tuân theo quy tắc Fibonacci theo @prop:rec-geometric-solution, với $L_0 = 2$ và $L_1 = \phi + \psi = 1$. Với $L_n = F_{n-1} + F_{n+1}$, hãy dùng $\phi + \phi^{-1} = \phi - \psi = \sqrt{5}$ và $\psi + \psi^{-1} = -\sqrt{5}$. Đẳng thức cuối là $(\phi^n - \psi^n)(\phi^n + \psi^n) = \phi^{2n} - \psi^{2n}$.
:::

::: solution exr:rec-fibonacci-gcd
1. Gợi ý: một ước chung của $F_n$ và $F_{n+1}$ chia hết $F_{n-1} = F_{n+1} - F_n$; đi xuống tới $F_1 = 1$.
2. Gợi ý: quy nạp theo $k$, với $F_{(k+1)m} = F_{km} F_{m+1} + F_{km-1} F_m$ từ @prop:rec-doubling.
3. Gợi ý: $F_{m+n} = F_m F_{n+1} + F_{m-1} F_n$, và $\gcd(F_m, F_{m-1}) = 1$ theo phần 1, nên một số chia hết $F_{m+n}$ và $F_m$ khi và chỉ khi nó chia hết $F_n$ và $F_m$. Vậy $\gcd(F_a, F_b)$ không đổi khi thay $a$ bằng $a - b$, như trong thuật toán Euclid của F1 Chương 8, thuật toán này kết thúc tại $\gcd(F_g, F_0) = F_g$ với $g = \gcd(m, n)$. Trong Mathlib đây là `Nat.fib_gcd`.
:::

::: solution exr:rec-regions-space
1. Gợi ý: đường tròn thứ $n$ cắt $n - 1$ đường tròn kia tại $2(n - 1)$ điểm, các điểm này chia nó thành $2(n - 1)$ cung khi $n \ge 2$. Mỗi cung chia một miền thành hai, nên $c_n = c_{n-1} + 2(n - 1)$, với $c_1 = 2$.
2. Gợi ý: $n - 1$ mặt phẳng kia cắt mặt phẳng cuối theo $n - 1$ đường thẳng ở vị trí tổng quát trong mặt phẳng đó, các đường thẳng này chia nó thành $L_{n-1}$ miền. Mỗi miền như vậy chia một miền của không gian thành hai. Với $P_0 = 1$, $P_n = 1 + \sum_{j=0}^{n-1} \bigl( 1 + \binom{j+1}{2} \bigr) = 1 + n + \binom{n+1}{3}$, theo đẳng thức gậy khúc côn cầu của Chương 3, và số này bằng $\frac{n^3 + 5n + 6}{6}$.
:::

::: solution exr:rec-squaring-lucas
1. $a_1 = 7$, $a_2 = 47$ và $a_3 = 2207$.
2. Gợi ý: $1/\phi^2 = \psi^2$, vì $\phi\psi = -1$, nên $x + 1/x = \phi^2 + \psi^2 = (\phi + \psi)^2 - 2\phi\psi = 3$. Với bước quy nạp, $(y + 1/y)^2 - 2 = y^2 + 1/y^2$ với $y = x^{2^n}$.
3. Gợi ý: $x^{2^n} = \phi^{2^{n+1}}$ và $x^{-2^n} = \psi^{2^{n+1}}$, số này nằm giữa 0 và $\frac12$.
:::

::: solution exr:rec-pisano
1. Gợi ý: nếu các cặp tại $i < j$ bằng nhau, quy tắc theo chiều thuận cho $F_{n + (j - i)} \equiv F_n$ với $n \ge i$. Quy tắc theo chiều ngược, cũng đúng theo modulo $m$, đưa điều này xuống tới $n \ge 0$.
2. Gợi ý: liệt kê các số dư. Theo modulo 2, chúng là $0, 1, 1, 0, 1, 1, \dots$. Theo modulo 5, danh sách có 20 số hạng trước khi $0, 1$ trở lại; các số không nằm ở $n = 0, 5, 10, 15$.
3. Gợi ý: $F_{n+p} \equiv F_n \pmod{10}$ với mọi $n$ khi và chỉ khi điều đó cũng đúng theo modulo 2 và modulo 5, theo định lý phần dư Trung Hoa của F1 Chương 9. Các chu kỳ $p$ theo modulo $m$ chính là các bội của $\pi(m)$.
4. Gợi ý: $F_{\pi(m)} \equiv F_0$ và $F_{\pi(m)+1} \equiv F_1$. Cặp $(0, 0)$ không bao giờ xuất hiện, vì nếu có thì mọi số hạng sẽ $\equiv 0$, trái với $F_1 = 1$, nên chu kỳ không quá $m^2 - 1$. Wall [@wall1960] cũng nghiên cứu $\pi(m)$ với các lũy thừa của một số nguyên tố và với các tích.
:::

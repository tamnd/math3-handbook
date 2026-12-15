---
title: Bài tập
source: content/F1-proofs/07-induction/exercises.md
source_hash: "3cda1791"
translator: agent
reviewed_by: ""
---

::: exercise exr:ind-closed-sums {level=1}
Hãy chứng minh mỗi công thức sau bằng quy nạp, với mỗi $n \geq 1$. Trước hết hãy kiểm tra nó với $n = 1, 2, 3$.

1. $1^2 + 2^2 + \dots + n^2 = \dfrac{n(n + 1)(2n + 1)}{6}$.
2. $1^3 + 2^3 + \dots + n^3 = \left( \dfrac{n(n + 1)}{2} \right)^2$.
3. $1 \cdot 2 + 2 \cdot 3 + \dots + n(n + 1) = \dfrac{n(n + 1)(n + 2)}{3}$.
:::

::: exercise exr:ind-telescoping {level=1}
Hãy tính $\sum_{i=1}^{n} \frac{1}{i(i + 1)}$ với $n = 1, 2, 3, 4$. Hãy đoán một công thức, và chứng minh nó bằng quy nạp.
:::

::: exercise exr:ind-divisibility {level=1}
Hãy chứng minh bằng quy nạp rằng với mỗi $n \in \mathbb{N}$:

1. 5 chia hết $6^n - 1$;
2. 9 chia hết $10^n - 1$;
3. 6 chia hết $n^3 - n$. (Trong bước quy nạp, hãy khai triển $(k + 1)^3 - (k + 1)$ và dùng sự kiện $k(k + 1)$ là số chẵn.)
:::

::: exercise exr:ind-compute-notation {level=1}
1. Hãy tính $\sum_{i=1}^{5} (2i - 1)$, $\sum_{i=0}^{4} 2^i$ và $\prod_{i=1}^{5} 2$.
2. Hãy tính $\prod_{i=2}^{n} \left( 1 - \frac{1}{i} \right)$ với $n = 2, 3, 4, 5$. Hãy đoán một công thức, và chứng minh nó bằng quy nạp từ $n = 2$.
3. Hãy tính $7!/5!$ và $10!/(8! \, 2!)$ mà không tính các giai thừa.
:::

::: exercise exr:ind-pascal-rows {level=1}
1. Hãy viết các hàng 8, 9 và 10 của tam giác Pascal bằng quy tắc Pascal, và kiểm tra $\binom{10}{4}$ bằng công thức giai thừa.
2. Hãy khai triển $(2x - 1)^5$ bằng @thm:binomial-theorem.
3. Hãy tìm hệ số đứng trước $x^3$ trong $(1 + x)^{12}$.
:::

::: exercise exr:ind-two-pow-square {level=2}
1. Với những $n \in \{0, 1, \dots, 6\}$ nào thì $2^n > n^2$?
2. Hãy chứng minh rằng $2^n > n^2$ với mỗi $n \geq 5$. Trong bước quy nạp, bạn cần $2k^2 > (k + 1)^2$, tức là $k^2 > 2k + 1$; trước hết hãy chứng minh điều này với $k \geq 5$.
:::

::: exercise exr:ind-bernoulli-more {level=2}
1. Hãy chứng minh rằng $(1 + x)^n \geq 1 + nx + \frac{n(n - 1)}{2} x^2$ với mỗi số thực $x \geq 0$ và mỗi $n \in \mathbb{N}$.
2. Hãy dùng @prop:bernoulli-inequality để chứng minh rằng $\left(1 - \frac{1}{2n}\right)^n \geq \frac{1}{2}$ với mỗi $n \geq 1$.
3. Hãy dùng phần 1 để chứng minh rằng $2^n > \frac{n^2}{4}$ với mỗi $n$.
:::

::: exercise exr:ind-power-laws {level=2}
Chỉ dùng định nghĩa đệ quy $x^0 = 1$, $x^{k+1} = x^k \cdot x$, và các quy tắc tính toán với số thực.

1. Hãy chứng minh $x^{m+n} = x^m x^n$ với mỗi $m, n \in \mathbb{N}$, bằng quy nạp theo $n$ với $m$ cố định.
2. Hãy chứng minh $(x^m)^n = x^{mn}$ bằng quy nạp theo $n$.
3. Hãy chứng minh $(xy)^n = x^n y^n$.
:::

::: exercise exr:ind-sqrt-three {level=2}
Hãy điều chỉnh @ex:ind-sqrt-two để chứng minh rằng $\sqrt{3}$ không phải là số hữu tỉ. Lấy $b \geq 1$ nhỏ nhất với $b\sqrt{3} = a \in \mathbb{N}$, và dùng $b' = a - b$. Hãy chỉ ra rằng $0 < b' < b$ và $b'\sqrt{3} = 3b - a$. Chứng minh dùng $1 < \sqrt{3} < 2$ ở đâu?
:::

::: exercise exr:ind-hockey-stick {level=2}
Hãy chứng minh rằng $\sum_{i=k}^{n} \binom{i}{k} = \binom{n + 1}{k + 1}$ với $0 \leq k \leq n$, bằng quy nạp theo $n$ từ $n = k$. Hãy đánh dấu các số hạng của tổng với $k = 2$ và $n = 6$ trên @fig:pascal-triangle, và giải thích cái tên “gậy khúc côn cầu”.
:::

::: exercise exr:ind-find-flaw {level=2}
Hãy tìm chỗ sai trong chứng minh sau đây rằng mọi số tự nhiên đều bằng nhau. “Gọi $P(n)$ là mệnh đề: với mọi $a, b \in \mathbb{N}$ mà $\max(a, b) = n$, ta có $a = b$. Nếu $\max(a, b) = 0$ thì $a = b = 0$. Giả sử $P(k)$, và cho $\max(a, b) = k + 1$. Khi đó $\max(a - 1, b - 1) = k$, nên $a - 1 = b - 1$ theo $P(k)$, và $a = b$.”
:::

::: exercise exr:ind-lean-even-sum {level=2 lean=true}
Hãy chép lại chứng minh `odd_sum` ở @sec:induction-in-lean và chỉ thay đổi mệnh đề của nó, để chứng minh trong Lean rằng $2 + 4 + \dots + 2n = n(n + 1)$:

```lean
theorem even_sum (n : ℕ) :
    ∑ i ∈ Finset.range n, (2 * i + 2) = n * (n + 1) := by
  sorry
```

Trong bước quy nạp, `ring` đóng mục tiêu nào?
:::

::: exercise exr:ind-fib-calls-compute {level=2 compute=true}
Hãy dùng các hàm Go `FibRec` và `FibIter` ở @sec:recursive-definitions.

1. Với $n = 0, 1, \dots, 30$, hãy in ra $F_n$ và số lời gọi của `FibRec`, và kiểm tra @prop:ind-fib-calls.
2. Hãy đo thời gian chạy của `FibRec(35)` và của `FibIter(35)`. Hãy dùng @prop:fibonacci-bound và tỉ số $F_{n+1} / F_n \approx 1.618$ để dự đoán thời gian chạy của `FibRec(n)` tăng theo $n$ như thế nào.
3. Hãy viết một hàm Go đệ quy liệt kê các bước chuyển của trò đố chuyển đĩa ở @sec:recursive-definitions, và kiểm tra rằng nó thực hiện $2^n - 1$ bước chuyển với $n \leq 20$.
:::

::: exercise exr:ind-tromino-count {level=3}
1. Hãy làm theo chứng minh của @prop:ind-tromino để lát kín bàn cờ 8 nhân 8 đã bỏ đi ô vuông ở hàng 3 và cột 6. Hãy vẽ cách lát kín đó.
2. Gọi $t_n$ là số tromino trong cách lát kín bàn cờ $2^n$ nhân $2^n$. Hãy viết một hệ thức đệ quy cho $t_n$, và chứng minh $t_n = (4^n - 1)/3$ bằng quy nạp.
3. Một bàn cờ 6 nhân 6 bỏ đi một ô vuông có 35 ô vuông. Hãy giải thích vì sao chứng minh không dùng được cho bàn cờ này, và vì sao không có cách lát kín nó bằng tromino.
:::

::: exercise exr:ind-stamps-three-five {level=3}
1. Những khoản nào từ 1 đến 15 xu có thể trả bằng tem 3 xu và 5 xu?
2. Hãy chứng minh bằng quy nạp mạnh rằng mỗi khoản $n \geq 8$ đều trả được. Bạn cần bao nhiêu bước cơ sở, và vì sao?
3. Hãy đưa ra một chứng minh thứ hai bằng quy nạp thông thường: chỉ ra cách đổi các con tem cho $k$ xu thành các con tem cho $k + 1$ xu. Hãy dùng hai trường hợp: có một con tem 5 xu, hoặc có ít nhất ba con tem 3 xu.
:::

::: exercise exr:ind-fibonacci-identities {level=3}
Hãy chứng minh các đẳng thức sau cho các số Fibonacci:

1. $F_1 + F_2 + \dots + F_n = F_{n+2} - 1$ với mỗi $n \in \mathbb{N}$.
2. $F_{n+1} F_{n-1} - F_n^2 = (-1)^n$ với mỗi $n \geq 1$ (đẳng thức Cassini).
3. $F_{m+n} = F_m F_{n+1} + F_{m-1} F_n$ với mỗi $m \geq 1$ và $n \in \mathbb{N}$, bằng quy nạp theo $n$.
4. $F_{2n} = F_n (F_{n+1} + F_{n-1})$ với mỗi $n \geq 1$. Sau đó hãy suy ra rằng $F_n$ chia hết $F_{2n}$.
:::

::: exercise exr:ind-binet {level=3}
Cho $\varphi = \frac{1 + \sqrt{5}}{2}$ và $\psi = \frac{1 - \sqrt{5}}{2}$.

1. Hãy chỉ ra rằng $\varphi^2 = \varphi + 1$ và $\psi^2 = \psi + 1$.
2. Hãy chứng minh bằng quy nạp mạnh rằng $F_n = \dfrac{\varphi^n - \psi^n}{\sqrt{5}}$ với mỗi $n \in \mathbb{N}$.
3. Hãy chứng minh rằng $F_n \geq \varphi^{n-2}$ với mỗi $n \geq 1$.
:::

::: exercise exr:ind-binary-unique {level=3}
@ex:ind-powers-of-two cho thấy mỗi $n \geq 1$ là một tổng của các lũy thừa khác nhau của 2. Hãy chứng minh rằng tổng đó là duy nhất: nếu $2^{a_1} + \dots + 2^{a_r} = 2^{b_1} + \dots + 2^{b_s}$ với $a_1 > \dots > a_r$ và $b_1 > \dots > b_s$, thì $r = s$ và $a_i = b_i$ với mỗi $i$. Hãy dùng quy nạp mạnh theo giá trị của tổng, và trước hết hãy chứng minh rằng $2^0 + 2^1 + \dots + 2^{m-1} < 2^m$.
:::

::: exercise exr:ind-lean-geometric {level=3 lean=true}
@sec:induction-in-lean chứng minh các tổng bằng `Finset.sum_range_succ`. Hãy chứng minh trong Lean trường hợp $r = 3$ của @prop:finite-geometric-sum, không dùng phép chia:

```lean
theorem geom_three (n : ℕ) :
    2 * (∑ i ∈ Finset.range n, 3 ^ i) + 1 = 3 ^ n := by
  sorry
```

Trong bước quy nạp, hãy viết lại bằng `Finset.sum_range_succ` và `pow_succ`, rồi viết lại bằng giả thiết quy nạp theo chiều từ phải sang trái, `← ih`. Hãy giải thích lần viết lại cuối cùng này làm gì với mục tiêu trước khi `ring` đóng nó.
:::

::: exercise exr:ind-am-gm {level=4 source=cauchy1821}
Bất đẳng thức giữa trung bình cộng và trung bình nhân nói rằng: với các số thực dương $x_1, \dots, x_n$,
$$ \sqrt[n]{x_1 x_2 \cdots x_n} \leq \frac{x_1 + x_2 + \dots + x_n}{n} . $$
Năm 1821, Cauchy chứng minh nó bằng một phép quy nạp đi tiến rồi đi lùi.

1. Hãy chứng minh trường hợp $n = 2$, từ $(\sqrt{x_1} - \sqrt{x_2})^2 \geq 0$.
2. Đi tiến: hãy chứng minh rằng trường hợp $n$ cho ta trường hợp $2n$. Áp dụng trường hợp $n$ cho $x_1, \dots, x_n$ và cho $x_{n+1}, \dots, x_{2n}$, rồi áp dụng trường hợp 2 cho hai trung bình đó. Hãy suy ra trường hợp $n = 2^m$ với mỗi $m$.
3. Đi lùi: hãy chứng minh rằng trường hợp $n$ cho ta trường hợp $n - 1$, với $n \geq 3$. Áp dụng trường hợp $n$ cho $x_1, \dots, x_{n-1}$ và $x_n = A$, trong đó $A$ là trung bình cộng của $x_1, \dots, x_{n-1}$.
4. Hãy giải thích vì sao phần 2 và phần 3 cùng nhau chứng minh bất đẳng thức với mỗi $n \geq 1$.
:::

## Cùng trao đổi

- Các quân domino ở @fig:dominoes là một hình ảnh của quy nạp. Hình ảnh đó không còn đúng ở chỗ nào? Hãy nghĩ đến một hàng vô hạn, và đến ý nghĩa của câu “tất cả đều đổ”.
- Quy nạp thông thường, quy nạp mạnh và nguyên lý sắp thứ tự tốt chứng minh được cùng những điều. Bạn thấy cách nào tự nhiên nhất, và vì sao một chứng minh có thể đọc dễ hơn ở dạng này so với ở dạng khác?
- Một máy tính có thể kiểm tra một công thức với một triệu giá trị đầu tiên của $n$. Vì sao đó không phải là một chứng minh? Hãy nhớ lại đa thức $n^2 + n + 41$ ở @sec:natural-numbers.
- Hàm đệ quy tính $F_n$ đúng nhưng chậm. Một chương trình đúng đã đủ chưa? Một chứng minh về một chương trình còn nên nói gì nữa?

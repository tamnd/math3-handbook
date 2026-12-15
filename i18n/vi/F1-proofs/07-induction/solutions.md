---
title: Lời giải
source: content/F1-proofs/07-induction/solutions.md
source_hash: "225af490"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ind-principle
1. $S$ là tập các $n \in \mathbb{N}$ mà $P(n)$ đúng. Tính chất 4 của @def:natural-numbers, tức tiên đề quy nạp, cho thấy $S = \mathbb{N}$.
2. Bước cơ sở: $3^0 = 1 \geq 1$. Bước quy nạp: nếu $3^k \geq 2k + 1$ thì $3^{k+1} = 3 \cdot 3^k \geq 6k + 3 \geq 2k + 3 = 2(k + 1) + 1$.
3. Với mỗi $n \geq 5$, theo @cor:ind-start-at-m. Nó không chứng minh được gì về $P(0), \dots, P(4)$.
:::

::: answer chk:ind-proofs
1. Với $r = 3$ và $n = 6$: $(3^7 - 1)/2 = 2186 / 2 = 1093$.
2. Bước cơ sở: $2 = 1 \cdot 2$. Bước quy nạp: $k(k + 1) + 2(k + 1) = (k + 1)(k + 2)$. Không dùng quy nạp: $2 + 4 + \dots + 2n = 2(1 + 2 + \dots + n) = n(n + 1)$.
3. Trong bước quy nạp, chứng minh nhân bất đẳng thức $(1 + x)^k \geq 1 + kx$ với $1 + x$, và việc này cần $1 + x \geq 0$.
4. $16 = 2^4$, nên cần $(4^4 - 1)/3 = 255/3 = 85$ tromino.
:::

::: answer chk:ind-strong
1. Bước quy nạp, trong đó $Q(k)$ cho $P(0), \dots, P(k)$, và giả thiết thứ hai biến chúng thành $P(k + 1)$.
2. Từ 8 trở đi: $8 = 3 + 5$, $9 = 3 + 3 + 3$, $10 = 5 + 5$, còn $7$ thì không trả được. Bước quy nạp thêm một con tem 3 xu vào $k - 2$, nên nó lùi lại 3 vị trí, và chứng minh cần ba bước cơ sở, 8, 9 và 10.
3. Bước quy nạp dùng $2^{k-1} = 1$, tức là khẳng định với $k - 1$. Với $k = 0$, đây là khẳng định với $-1$, nằm ngoài phạm vi của giả thiết quy nạp. Vậy bước quy nạp không chứng minh được gì với $k = 0$, và thật vậy $2^1 = 2 \neq 1$. Với $k \geq 1$, bước quy nạp đúng, nhưng chuỗi bị đứt ở mắt xích đầu tiên.
:::

::: answer chk:ind-well-ordering
1. 10, vì $2^9 = 512$ và $2^{10} = 1024$.
2. Không: với $x > 0$, số $x/2$ là một phần tử nhỏ hơn. Có: 0 là phần tử nhỏ nhất của $\{x \in \mathbb{R} : x \geq 0\}$.
3. Với $a = 7$ và $b = 5$: $b' = 2$ và $2b - a = 3$. Chứng minh cần $b'\sqrt{2} = 2b - a$, và điều này đã dùng $a^2 = 2b^2$. Ở đây $49 \neq 50$, nên $7/5$ không bằng $\sqrt{2}$, và $2\sqrt{2} \neq 3$.
:::

::: answer chk:ind-recursion
1. $1 + 8 + 27 + 64 = 100$ và $1 \cdot 3 \cdot 5 \cdot 7 = 105$.
2. 0, tổng rỗng: không có $i$ nào với $5 \leq i \leq 4$.
3. $F_{11} = 89$ và $F_{12} = 144$. Với $n = 6$: $1 + 1 + 4 + 9 + 25 + 64 = 104 = 8 \cdot 13 = F_6 F_7$.
4. $2F_{11} - 1 = 177$.
:::

::: answer chk:ind-binomial
1. $1, 8, 28, 56, 70, 56, 28, 8, 1$.
2. $\binom{10}{3} = 10!/(3! \, 7!) = (10 \cdot 9 \cdot 8)/6 = 120$, và $\binom{7}{9} = 0$, vì $9 > 7$.
3. $x^4 + 8x^3 + 24x^2 + 32x + 16$.
4. $\binom{6}{3} = 20$ tập con gồm 3 phần tử, và tổng cộng có $2^6 = 64$ tập con.
:::

::: answer chk:ind-lean
1. Mục tiêu `zero`, tức là `P 0`, và mục tiêu `succ k ih`, tức là `P (k + 1)` với giả thiết `ih : P k`.
2. `k * (k + 1) + 2 * (k + 1) = (k + 1) * (k + 1 + 1)`.
3. Phép chia trong `ℕ` làm tròn xuống, nên dạng có $/2$ khó làm việc hơn. Dạng $2 \cdot \operatorname{sumTo}(n) = n(n + 1)$ chỉ dùng phép cộng và phép nhân, và `ring` xử lý được nó.
:::

## Bài tập

::: solution exr:ind-closed-sums
1. Bước cơ sở: $1 = 1 \cdot 2 \cdot 3 / 6$. Bước quy nạp: $\frac{k(k+1)(2k+1)}{6} + (k + 1)^2 = \frac{(k + 1)(2k^2 + k + 6k + 6)}{6} = \frac{(k + 1)(k + 2)(2k + 3)}{6}$.
2. Bước cơ sở: $1 = 1^2$. Bước quy nạp: $\frac{k^2 (k + 1)^2}{4} + (k + 1)^3 = \frac{(k + 1)^2 (k^2 + 4k + 4)}{4} = \left( \frac{(k + 1)(k + 2)}{2} \right)^2$.
3. Bước cơ sở: $2 = 1 \cdot 2 \cdot 3 / 3$. Bước quy nạp: $\frac{k(k + 1)(k + 2)}{3} + (k + 1)(k + 2) = \frac{(k + 1)(k + 2)(k + 3)}{3}$.
:::

::: solution exr:ind-telescoping
Các giá trị là $\tfrac12, \tfrac23, \tfrac34, \tfrac45$, nên ta đoán công thức là $\frac{n}{n + 1}$. Bước cơ sở: $\frac{1}{1 \cdot 2} = \frac12$. Bước quy nạp: $\frac{k}{k + 1} + \frac{1}{(k + 1)(k + 2)} = \frac{k(k + 2) + 1}{(k + 1)(k + 2)} = \frac{(k + 1)^2}{(k + 1)(k + 2)} = \frac{k + 1}{k + 2}$.
:::

::: solution exr:ind-divisibility
1. Bước cơ sở: $6^0 - 1 = 0$. Bước quy nạp: nếu $6^k - 1 = 5m$ thì $6^{k+1} - 1 = 6(6^k - 1) + 5 = 5(6m + 1)$.
2. Bước cơ sở: $10^0 - 1 = 0$. Bước quy nạp: nếu $10^k - 1 = 9m$ thì $10^{k+1} - 1 = 10(10^k - 1) + 9 = 9(10m + 1)$.
3. Bước cơ sở: $0^3 - 0 = 0$. Bước quy nạp: $(k + 1)^3 - (k + 1) = (k^3 - k) + 3k^2 + 3k = (k^3 - k) + 3k(k + 1)$. Số hạng thứ nhất là bội của 6 theo giả thiết quy nạp. Vì $k(k + 1)$ chẵn nên $3k(k + 1)$ là bội của 6.
:::

::: solution exr:ind-compute-notation
1. $1 + 3 + 5 + 7 + 9 = 25$, $1 + 2 + 4 + 8 + 16 = 31$, và $2^5 = 32$.
2. Các giá trị là $\tfrac12, \tfrac13, \tfrac14, \tfrac15$, nên ta đoán công thức là $\frac1n$. Bước cơ sở: $1 - \frac12 = \frac12$. Bước quy nạp: $\frac{1}{k} \left(1 - \frac{1}{k + 1}\right) = \frac{1}{k} \cdot \frac{k}{k + 1} = \frac{1}{k + 1}$.
3. $7!/5! = 7 \cdot 6 = 42$, và $10!/(8! \, 2!) = (10 \cdot 9)/2 = 45$.
:::

::: solution exr:ind-pascal-rows
1. Hàng 8: $1, 8, 28, 56, 70, 56, 28, 8, 1$. Hàng 9: $1, 9, 36, 84, 126, 126, 84, 36, 9, 1$. Hàng 10: $1, 10, 45, 120, 210, 252, 210, 120, 45, 10, 1$. Và $\binom{10}{4} = (10 \cdot 9 \cdot 8 \cdot 7)/24 = 210$.
2. Với $a = 2x$ và $b = -1$: $32x^5 - 80x^4 + 80x^3 - 40x^2 + 10x - 1$.
3. $\binom{12}{3} = 220$.
:::

::: solution exr:ind-two-pow-square
1. Với $n = 0$ và $n = 1$ ($1 > 0$ và $2 > 1$), và không với $n = 2, 3, 4$ ($4 = 4$, $8 < 9$, $16 = 16$). Với $n = 5$ và $n = 6$, bất đẳng thức đúng: $32 > 25$ và $64 > 36$.
2. Trước hết, với $k \geq 5$: $k^2 \geq 5k = 2k + 3k > 2k + 1$. Bây giờ dùng quy nạp từ 5. Bước cơ sở: $32 > 25$. Bước quy nạp: nếu $2^k > k^2$ với $k \geq 5$ thì $2^{k+1} = 2 \cdot 2^k > 2k^2 = k^2 + k^2 > k^2 + 2k + 1 = (k + 1)^2$.
:::

::: solution exr:ind-bernoulli-more
1. Bước cơ sở: cả hai vế đều bằng 1. Bước quy nạp: vì $1 + x > 0$,
$(1 + x)^{k+1} \geq \left(1 + kx + \tfrac{k(k-1)}{2} x^2\right)(1 + x) \geq 1 + (k + 1)x + \left(\tfrac{k(k-1)}{2} + k\right) x^2 = 1 + (k + 1)x + \tfrac{(k+1)k}{2} x^2$, trong đó ta bỏ đi số hạng $\tfrac{k(k-1)}{2} x^3 \geq 0$.
2. Thay $x = -\frac{1}{2n} \geq -1$ vào @prop:bernoulli-inequality: $\left(1 - \frac{1}{2n}\right)^n \geq 1 - \frac{n}{2n} = \frac12$.
3. Thay $x = 1$ vào phần 1: $2^n \geq 1 + n + \frac{n(n - 1)}{2} = 1 + \frac{n}{2} + \frac{n^2}{2} > \frac{n^2}{4}$.
:::

::: solution exr:ind-power-laws
1. Cố định $m$. Bước cơ sở: $x^{m+0} = x^m = x^m \cdot 1 = x^m x^0$. Bước quy nạp: $x^{m+k+1} = x^{m+k} x = x^m x^k x = x^m x^{k+1}$, theo định nghĩa, giả thiết quy nạp và tính kết hợp.
2. Bước cơ sở: $(x^m)^0 = 1 = x^0$. Bước quy nạp: $(x^m)^{k+1} = (x^m)^k x^m = x^{mk} x^m = x^{mk + m} = x^{m(k+1)}$, theo phần 1.
3. Bước cơ sở: $1 = 1 \cdot 1$. Bước quy nạp: $(xy)^{k+1} = (xy)^k (xy) = x^k y^k x y = x^{k+1} y^{k+1}$, theo tính giao hoán.
:::

::: solution exr:ind-sqrt-three
Giả sử $\sqrt{3}$ là số hữu tỉ, khi đó tập $D$ gồm các $b \geq 1$ với $b\sqrt{3} \in \mathbb{N}$ là khác rỗng. Gọi $b$ là phần tử nhỏ nhất của nó và $a = b\sqrt{3}$, nên $a^2 = 3b^2$. Vì $1 < \sqrt{3} < 2$, ta được $b < a < 2b$, nên $b' = a - b$ thỏa mãn $0 < b' < b$. Khi đó $b'\sqrt{3} = a\sqrt{3} - b\sqrt{3} = \frac{a^2}{b} - a = 3b - a$, đây là một số tự nhiên, và nó dương vì $a < 2b$. Vậy $b' \in D$ và $b' < b$, mâu thuẫn. Chặn $1 < \sqrt{3}$ cho $b' > 0$, và $\sqrt{3} < 2$ cho $b' < b$.
:::

::: solution exr:ind-hockey-stick
Bước cơ sở $n = k$: $\binom{k}{k} = 1 = \binom{k+1}{k+1}$, theo @lem:ind-choose-edge. Bước quy nạp: $\sum_{i=k}^{n+1} \binom{i}{k} = \binom{n+1}{k+1} + \binom{n+1}{k} = \binom{n+2}{k+1}$, theo quy tắc Pascal. Với $k = 2$ và $n = 6$: $1 + 3 + 6 + 10 + 15 = 35 = \binom{7}{3}$. Các số hạng chạy xuống dọc theo một đường chéo của tam giác, và tổng nằm lệch một bước so với cuối đường chéo, nên các dấu tạo thành hình một cây gậy khúc côn cầu.
:::

::: solution exr:ind-find-flaw
Bước quy nạp dùng $a - 1$ và $b - 1$, và chúng chỉ là số tự nhiên nếu $a \geq 1$ và $b \geq 1$. Với $k = 0$ và $(a, b) = (1, 0)$, ta có $\max(a, b) = 1$, nhưng $b - 1$ không thuộc $\mathbb{N}$, nên không thể áp dụng $P(0)$. Bước $P(0) \Rightarrow P(1)$ không đúng, và $P(1)$ sai.
:::

::: solution exr:ind-lean-even-sum
Chứng minh của `odd_sum` dùng được mà không cần sửa gì:

```lean
theorem even_sum (n : ℕ) :
    ∑ i ∈ Finset.range n, (2 * i + 2) = n * (n + 1) := by
  induction n with
  | zero => simp
  | succ k ih =>
    rw [Finset.sum_range_succ, ih]
    ring
```

Trong bước quy nạp, `ring` đóng mục tiêu `k * (k + 1) + (2 * k + 2) = (k + 1) * (k + 1 + 1)`.
:::

::: solution exr:ind-fib-calls-compute
1. Số lời gọi là $1, 1, 3, 5, 9, 15, 25, \dots$, và số lời gọi với $n = 30$ là 2692537, bằng $2F_{31} - 1$. Tệp kiểm thử `examples/F1/recursion/recursion_test.go` kiểm tra điều này với $n \leq 30$.
2. Thời gian chạy của `FibRec(n)` gần như tỉ lệ với số lời gọi của nó, $2F_{n+1} - 1$. Vậy nó tăng khoảng 1.6 lần mỗi khi $n$ tăng một đơn vị, và khoảng 11 lần mỗi khi $n$ tăng 5 đơn vị. `FibIter(35)` thực hiện 35 phép cộng, nhanh đến mức không đo được.
3. Một lời giải: một hàm `move(n, from, to, via)` không làm gì khi $n = 0$, còn trong trường hợp khác thì gọi `move(n-1, from, via, to)`, in ra bước chuyển đĩa $n$, rồi gọi `move(n-1, via, to, from)`. Số bước chuyển $m_n$ của nó thỏa mãn $m_0 = 0$, $m_{n+1} = 2m_n + 1$, nên $m_n = 2^n - 1$, như ở đầu @sec:recursive-definitions.
:::

::: hint exr:ind-tromino-count
1. Trước hết hãy đặt tromino ở tâm vào ba phần tư không chứa lỗ hổng, rồi làm như vậy bên trong mỗi phần tư.
2. Chứng minh dùng bốn cách lát kín các phần tư và một tromino ở tâm: $t_1 = 1$ và $t_{n+1} = 4t_n + 1$.
3. Số ô vuông là 35, và $3$ không chia hết 35.
:::

::: hint exr:ind-stamps-three-five
2. Để trả $k + 1$ xu, hãy trả $k - 2$ xu rồi thêm một con tem 3 xu. Vậy bạn cần ba bước cơ sở.
3. Thay một con tem 5 xu bằng hai con tem 3 xu, hoặc thay ba con tem 3 xu bằng hai con tem 5 xu.
:::

::: hint exr:ind-fibonacci-identities
1. Quy nạp theo $n$, với $F_{k+2} - 1 + F_{k+1} = F_{k+3} - 1$.
2. Trong bước quy nạp, hãy viết $F_{k+2} F_k - F_{k+1}^2 = (F_{k+1} + F_k) F_k - F_{k+1} (F_k + F_{k-1})$, và dùng giả thiết quy nạp với $k$.
3. Hai bước cơ sở, $n = 0$ và $n = 1$, rồi cộng các đẳng thức với $n$ và $n + 1$.
4. Thay $m = n$ vào phần 3.
:::

::: hint exr:ind-binet
2. Hãy kiểm tra $n = 0$ và $n = 1$. Trong bước quy nạp, $\varphi^{k+2} = \varphi^{k+1} + \varphi^k$ theo phần 1, và tương tự với $\psi$.
3. Hai bước cơ sở; sau đó $\varphi^{k-1} + \varphi^{k-2} = \varphi^{k-2}(\varphi + 1) = \varphi^k$.
:::

::: hint exr:ind-binary-unique
Lũy thừa lớn nhất trong một tổng các lũy thừa khác nhau của 2 được xác định bởi tổng: theo bất đẳng thức $2^0 + \dots + 2^{m-1} < 2^m$, một tổng có lũy thừa lớn nhất là $2^m$ thì không nhỏ hơn $2^m$ và nhỏ hơn $2^{m+1}$. Vậy $a_1 = b_1$. Hãy bỏ lũy thừa này ở cả hai vế và dùng giả thiết quy nạp cho tổng nhỏ hơn.
:::

::: hint exr:ind-lean-geometric
Sau hai lần viết lại đầu tiên, mục tiêu là `2 * (∑ i ∈ Finset.range k, 3 ^ i + 3 ^ k) + 1 = 3 ^ k * 3`. Lần viết lại `← ih` thay mỗi `3 ^ k` bằng `2 * (∑ i ∈ Finset.range k, 3 ^ i) + 1`. Khi đó cả hai vế là các đa thức theo một tổng duy nhất, và `ring` kiểm tra rằng chúng bằng nhau.
:::

::: hint exr:ind-am-gm
2. Gọi $A$ và $B$ là trung bình cộng của hai nửa. Trường hợp $n$ cho $\sqrt[n]{x_1 \cdots x_n} \leq A$ và $\sqrt[n]{x_{n+1} \cdots x_{2n}} \leq B$. Trường hợp 2 cho $\sqrt{AB} \leq \frac{A + B}{2}$.
3. Với $x_n = A$, trung bình cộng của cả $n$ số là $A$, nên trường hợp $n$ cho $x_1 \cdots x_{n-1} A \leq A^n$. Hãy chia cho $A$.
4. Với mỗi $n$, hãy chọn $m$ với $2^m \geq n$, rồi đi lùi từ $2^m$ xuống $n$.
:::

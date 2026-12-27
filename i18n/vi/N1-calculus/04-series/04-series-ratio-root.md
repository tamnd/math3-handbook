---
title: Tiêu chuẩn tỉ số và tiêu chuẩn căn
source: content/N1-calculus/04-series/04-series-ratio-root.md
source_hash: "9c7ad17a"
translator: agent
reviewed_by: ""
---

Chuỗi hình học là hình mẫu của một chuỗi hội tụ: mỗi số hạng bằng một phần cố định $r$ của số hạng đứng trước. Nhiều chuỗi chỉ có dáng điệu như vậy về lâu dài. Lấy $a_n = n/2^n$. Các số hạng của nó là $\tfrac12, \tfrac24, \tfrac38, \tfrac4{16}, \tfrac5{32}, \dots$, và tỉ số giữa hai số hạng liền nhau là
$$ \frac{a_{n+1}}{a_n} = \frac{n + 1}{2^{n+1}} \cdot \frac{2^n}{n} = \frac{n + 1}{2n} , $$
bằng $1$, $0.75$, $0.667$, $0.625$, $0.6$ với $n = 1, \dots, 5$ và dần tới $\tfrac12$. Từ $n = 2$ trở đi, tỉ số nhiều nhất bằng $\tfrac34$, nên mỗi số hạng nhiều nhất bằng $\tfrac34$ số hạng đứng trước, và các số hạng nằm dưới một chuỗi hình học với công bội $\tfrac34$. Vậy chuỗi hội tụ. Tiêu chuẩn tỉ số thực hiện lập luận này một lần cho mọi chuỗi.

::: theorem thm:ratio-test (Tiêu chuẩn tỉ số)
Cho $a_n > 0$ với mọi $n$, và $\dfrac{a_{n+1}}{a_n} \to q$, trong đó $q$ là một số thực hoặc $\infty$.

1. Nếu $q < 1$, chuỗi $\sum a_n$ hội tụ.
2. Nếu $q > 1$ hoặc $q = \infty$, chuỗi $\sum a_n$ phân kỳ.
3. Nếu $q = 1$, tiêu chuẩn không kết luận được.
:::

::: proof
1. Chọn một số $r$ với $q < r < 1$, chẳng hạn $r = (q + 1)/2$. Vì các tỉ số dần tới $q$ nên có một $N$ sao cho $a_{n+1}/a_n < r$ với mọi $n \ge N$. Khi đó $a_{N+1} < r a_N$, $a_{N+2} < r^2 a_N$, và bằng quy nạp, $a_{N+k} < r^k a_N$ với $k \ge 1$. Chuỗi $\sum_k a_N r^k$ là chuỗi hình học với $0 < r < 1$, nên nó hội tụ, và @thm:comparison-test cùng với @prop:ser-tail cho thấy $\sum a_n$ hội tụ.
2. Nếu $q > 1$, có một $N$ sao cho $a_{n+1}/a_n > 1$ với $n \ge N$. Khi đó $a_n \ge a_N > 0$ với mọi $n \ge N$, nên các số hạng không dần tới 0, và chuỗi phân kỳ theo @prop:ser-terms-to-zero. Trường hợp $q = \infty$ cũng vậy.
3. Với $a_n = 1/n$ và với $a_n = 1/n^2$, các tỉ số $n/(n + 1)$ và $n^2/(n + 1)^2$ đều dần tới 1. Chuỗi thứ nhất phân kỳ còn chuỗi thứ hai hội tụ.
:::

::: lean thm:ratio-test
:::

@fig:ser-ratio-cases cho thấy ba trường hợp. Tiêu chuẩn này hiệu quả nhất khi các số hạng chứa giai thừa hoặc lũy thừa $c^n$, vì khi đó tỉ số triệt tiêu phần lớn biểu thức.

::: figure fig:ser-ratio-cases {fig=n1-ratio-test-cases width=1}
Các tỉ số $a_{n+1}/a_n$ so với mức 1 (nét đứt). (a) $a_n = n/2^n$: các tỉ số dần tới $\tfrac12$, và chuỗi hội tụ. (b) $a_n = 1/n$ và $a_n = 1/n^2$: cả hai dãy tỉ số đều dần tới 1 từ phía dưới, thế nhưng chuỗi thứ nhất phân kỳ còn chuỗi thứ hai hội tụ. (c) $a_n = 2^n/n^2$: các tỉ số dần tới 2, và các số hạng tăng.
:::

::: example ex:ser-ratio (Giai thừa và lũy thừa)
1. Với $a_n = \frac{2^n}{n!}$, $\frac{a_{n+1}}{a_n} = \frac{2}{n + 1} \to 0$, nên $\sum \frac{2^n}{n!}$ hội tụ. Điều đó cũng đúng cho $\sum \frac{c^n}{n!}$ với mọi $c > 0$. Nói riêng, $c^n/n! \to 0$ theo @prop:ser-terms-to-zero: giai thừa tăng nhanh hơn mọi lũy thừa $c^n$.
2. Với $a_n = \frac{n!}{n^n}$,
$$ \frac{a_{n+1}}{a_n} = \frac{(n + 1)!}{(n + 1)^{n+1}} \cdot \frac{n^n}{n!} = \frac{n^n}{(n + 1)^n} = \frac{1}{(1 + 1/n)^n} . $$
Theo @prop:e-limit-exists, mẫu số dần tới số $e \approx 2.718$, nên tỉ số dần tới $1/e < 1$, và $\sum \frac{n!}{n^n}$ hội tụ.
3. Với $a_n = \frac{n^{10}}{3^n}$, tỉ số là $\tfrac13 (1 + \tfrac1n)^{10} \to \tfrac13$. Lũy thừa $n^{10}$ không ảnh hưởng: $\sum n^{10}/3^n$ hội tụ.
:::

::: example ex:ser-ratio-fails (Khi tiêu chuẩn tỉ số không cho câu trả lời)
Với mọi chuỗi $p$, $\frac{a_{n+1}}{a_n} = \bigl(\frac{n}{n + 1}\bigr)^p \to 1$. Vậy tiêu chuẩn tỉ số không phân biệt được $\sum 1/n$ với $\sum 1/n^2$. Với các số hạng là hàm hữu tỉ của $n$, như $\frac{n + 1}{n^3 - 2}$, tỉ số luôn dần tới 1, và so sánh dạng giới hạn với một chuỗi $p$ (@prop:ser-limit-comparison) là công cụ thích hợp.
:::

## Tiêu chuẩn căn

Tiêu chuẩn thứ hai so sánh trực tiếp độ lớn của $a_n$ với $r^n$, thông qua căn bậc $n$.

::: proposition prop:ser-root-test (Tiêu chuẩn căn)
Cho $a_n \ge 0$ với mọi $n$, và $\sqrt[n]{a_n} \to q$. Nếu $q < 1$, chuỗi $\sum a_n$ hội tụ. Nếu $q > 1$, chuỗi phân kỳ. Nếu $q = 1$, tiêu chuẩn không kết luận được.
:::

::: proof
Nếu $q < 1$, chọn $r$ với $q < r < 1$. Với $n \ge N$ ta có $\sqrt[n]{a_n} < r$, nên $a_n < r^n$, và chuỗi hội tụ nhờ so sánh với chuỗi hình học. Nếu $q > 1$ thì $\sqrt[n]{a_n} > 1$, do đó $a_n > 1$ với $n \ge N$, và các số hạng không dần tới 0. Với $q = 1$, các chuỗi $p$ một lần nữa cho cả hai câu trả lời: $\sqrt[n]{n} \to 1$ (@exr:ser-nth-root-n), nên căn của $1/n$ và của $1/n^2$ đều dần tới 1.
:::

::: lean prop:ser-root-test
:::

::: example ex:ser-root (Lũy thừa bậc $n$)
Với $a_n = \bigl(\frac{n}{2n + 1}\bigr)^n$, căn là $\frac{n}{2n + 1} \to \tfrac12$, nên chuỗi hội tụ. Với $a_n = \bigl(1 - \frac1n\bigr)^{n^2}$, căn là $(1 - \frac1n)^n$, dần tới $1/e$ (Chương 16), nên chuỗi này cũng hội tụ.
:::

Tiêu chuẩn căn kết luận được trong mọi trường hợp mà tiêu chuẩn tỉ số kết luận được, và trong một số trường hợp khác nữa (@exr:ser-root-stronger). Tiêu chuẩn tỉ số thường dễ tính hơn.

## Tổng với sai số được bảo đảm

Một tiêu chuẩn cho biết chuỗi có hội tụ hay không. Để tính tổng, ta còn cần biết một tổng riêng có thể cách tổng bao xa. Chứng minh của tiêu chuẩn tỉ số cho ta điều này. Giả sử $a_{k+1} \le q\,a_k$ với mọi $k \ge m$, với $0 < q < 1$. Với $n \ge m$, phần đuôi sau $n$ thỏa
$$ 0 \le L - s_n = a_{n+1} + a_{n+2} + \dots \le a_{n+1}(1 + q + q^2 + \cdots) = \frac{a_{n+1}}{1 - q} . $$ {#eq:ser-ratio-tail}
Vậy ta cộng các số hạng cho tới khi cận $a_{n+1}/(1 - q)$ nhỏ hơn dung sai mong muốn.

::: algorithm alg:series-sum (Tính tổng với cận theo tỉ số)
1. đầu vào: các số hạng $a_k > 0$, một số $q < 1$ và một chỉ số $m$ sao cho $a_{k+1} \le q\,a_k$ với mọi $k \ge m$, và một dung sai $\tau > 0$
2. đặt $s = 0$
3. với $n = 1, 2, 3, \dots$
4. | cộng $a_n$ vào $s$
5. | nếu $n \ge m$ và $a_{n+1}/(1 - q) \le \tau$, trả về $s$ và cận $a_{n+1}/(1 - q)$
:::

Vòng lặp dừng, vì các số hạng dần tới 0. Theo @eq:ser-ratio-tail, tổng $L$ thỏa $s \le L \le s + \tau$. Hàm Go `RatioSum` là thuật toán này.

```go file=examples/N1/series/series.go region=ratio
for n = 1; ; n++ {
    s += a(n)
    if n < m {
        continue
    }
    if bound = a(n+1) / (1 - q); bound <= tol {
        return s, bound, n
    }
}
```

::: example ex:ser-e-digits (Tính $e$)
Ở Chương 16, ta chứng minh rằng $e = \sum_{k=0}^\infty \frac{1}{k!}$. Viết các số hạng là $a_k = 1/(k - 1)!$ với $k \ge 1$. Khi đó $a_{k+1}/a_k = 1/k \le \tfrac12$ với $k \ge 2$, nên $q = \tfrac12$ và $m = 2$. Hàm trả về các giá trị sau:

| dung sai | $n$ | tổng riêng $s$ | cận $a_{n+1}/(1 - q)$ | sai số thật $e - s$ |
|---|---|---|---|---|
| $10^{-2}$ | 6 | 2.716666666667 | $2.8 \times 10^{-3}$ | $1.6 \times 10^{-3}$ |
| $10^{-4}$ | 8 | 2.718253968254 | $5.0 \times 10^{-5}$ | $2.8 \times 10^{-5}$ |
| $10^{-6}$ | 10 | 2.718281525573 | $5.5 \times 10^{-7}$ | $3.0 \times 10^{-7}$ |
| $10^{-10}$ | 14 | 2.718281828447 | $2.3 \times 10^{-11}$ | $1.2 \times 10^{-11}$ |

Mười bốn số hạng cho mười chữ số thập phân đúng. Sai số thật bằng khoảng một nửa cận, vì các tỉ số $1/k$ nhỏ hơn nhiều so với $q = \tfrac12$ khi $k$ lớn. Một $q$ nhỏ hơn, đúng từ một $m$ lớn hơn, cho một cận chặt hơn.
:::

::: pitfall pit:ser-ratio-below-one
Tiêu chuẩn tỉ số cần giới hạn $q$ nhỏ hơn 1, chứ không chỉ cần từng tỉ số nhỏ hơn 1. Với $a_n = 1/n$, mọi tỉ số $n/(n + 1)$ đều nhỏ hơn 1, nhưng các tỉ số tới gần 1 bao nhiêu cũng được, và chuỗi phân kỳ. Lập luận cần một số cố định $r < 1$ chặn các tỉ số từ một chỉ số nào đó trở đi.
:::

::: check chk:ser-ratio-root
1. Áp dụng tiêu chuẩn tỉ số cho $\sum \frac{n^2}{2^n}$, $\sum \frac{3^n}{n!}$ và $\sum \frac{n!}{2^n}$.
2. Áp dụng tiêu chuẩn căn cho $\sum \bigl(\frac{2n}{3n + 1}\bigr)^n$.
3. Với $\sum \frac{1}{2^n}$, $q = \tfrac12$ và $m = 1$, sau bao nhiêu số hạng thì @alg:series-sum dừng với $\tau = 10^{-3}$?
:::

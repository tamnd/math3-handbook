---
title: Bài tập
source: content/N1-calculus/02-sequences/exercises.md
source_hash: "b4c46154"
translator: agent
reviewed_by: ""
---

::: exercise exr:seq-rational-limits {level=1}
Tìm mỗi giới hạn bằng @thm:limit-algebra. Trước hết, chia cả tử và mẫu cho lũy thừa cao nhất của $n$.

1. $\dfrac{3n^2 - n}{2n^2 + 5}$.
2. $\dfrac{n + 1}{n^2 + 1}$.
3. $\dfrac{2n - \sqrt{n}}{n + 3}$.
4. $\dfrac{(1 - 2n)^3}{n^3 + n}$.
:::

::: exercise exr:seq-epsilon-proofs {level=1}
Chứng minh mỗi giới hạn từ @def:sequence-limit. Sau đó tìm $N$ nhỏ nhất đúng với $\varepsilon = 0.01$.

1. $\dfrac{2n + 3}{n} \to 2$.
2. $\dfrac{n^2 - 1}{n^2 + 1} \to 1$.
3. $\dfrac{1}{n + \sqrt{n}} \to 0$.
:::

::: exercise exr:seq-negation {level=1}
1. Viết đầy đủ, bằng lượng từ, điều kiện để $(a_n)$ không hội tụ về $L$.
2. Dùng mệnh đề vừa viết để chứng minh rằng $1/n$ không hội tụ về $0.1$. Cho $\varepsilon$ và giải thích vì sao không $N$ nào đúng.
3. Chứng minh rằng dãy hằng $5, 5, 5, \dots$ không hội tụ về $5.01$.
:::

::: exercise exr:seq-standard-limits {level=1}
Tìm mỗi giới hạn bằng các kết quả của @sec:seq-standard-limits và @thm:limit-algebra.

1. $0.99^n \, n^5$.
2. $\sqrt[n]{5}$ và $\sqrt[n]{n^2}$.
3. $\dfrac{n^3 + 2^n}{3^n}$.
4. $\dfrac{2^n + n}{2^n - n}$.
:::

::: exercise exr:seq-cesaro {level=2}
Cho $a_n \to L$ và cho $s_n = (a_1 + a_2 + \dots + a_n)/n$ là trung bình cộng của $n$ số hạng đầu.

1. Chứng minh rằng $s_n \to L$. Tách tổng tại một chỉ số $K$ mà sau đó $\lvert a_k - L \rvert < \varepsilon/2$.
2. Dùng $a_n = (-1)^n$ để chỉ ra rằng $(s_n)$ có thể hội tụ trong khi $(a_n)$ phân kỳ.
:::

::: exercise exr:seq-abs-limit {level=2}
1. Chứng minh rằng $a_n \to L$ kéo theo $\lvert a_n \rvert \to \lvert L \rvert$. Dùng $\big\lvert \lvert x \rvert - \lvert y \rvert \big\rvert \le \lvert x - y \rvert$.
2. Chỉ ra rằng mệnh đề đảo sai.
3. Chứng minh rằng $\lvert a_n \rvert \to 0$ kéo theo $a_n \to 0$.
:::

::: exercise exr:seq-root-limit {level=2}
Cho $a_n \ge 0$ với mọi $n$ và $a_n \to a$. Chứng minh rằng $\sqrt{a_n} \to \sqrt{a}$. Xét riêng hai trường hợp $a > 0$ và $a = 0$. Trong trường hợp thứ nhất, dùng $\sqrt{x} - \sqrt{y} = (x - y)/(\sqrt{x} + \sqrt{y})$.
:::

::: exercise exr:seq-sqrt-difference {level=2}
1. Chứng minh rằng $\sqrt{n + 1} - \sqrt{n} \to 0$.
2. Tìm $\lim (\sqrt{n^2 + n} - n)$. Hãy tính số hạng với $n = 100$ trước rồi đoán.
3. Giải thích vì sao hai phần trên không mâu thuẫn nhau, dù cả hai đều có dạng $\infty - \infty$.
:::

::: exercise exr:seq-squeeze-roots {level=2}
1. Chứng minh rằng $\sqrt[n]{2^n + 3^n} \to 3$. Tìm các cận dạng $3 \le a_n \le 3 \sqrt[n]{c}$.
2. Chứng minh rằng $\sqrt[n]{n^2 + 5} \to 1$.
3. Tính $\sqrt[n]{2^n + 3^n}$ với $n = 1, 5, 20$, lấy bốn chữ số thập phân.
:::

::: exercise exr:seq-index-compute {level=2 compute=true}
Cho $d_n = 1 + (-1)^n \, 10/n^2$, như vậy $d_n \to 1$.

1. Tìm bằng tay $N$ nhỏ nhất sao cho $\lvert d_n - 1 \rvert < \varepsilon$ với mọi $n \ge N$, với $\varepsilon = 1/10$, $1/100$ và $1/1000$.
2. Viết $d_n$ thành một hàm kiểu `Seq` và kiểm tra các câu trả lời của bạn bằng `Index` của @sec:seq-limit-definition, với `max` bằng $100000$.
3. `Index` trả về gì với $\varepsilon = 1/1000$ khi `max` bằng 20? Vì sao điều đó không chứng tỏ $d_n$ phân kỳ?
:::

::: exercise exr:seq-even-odd {level=2}
Giả sử $a_{2k} \to L$ và $a_{2k+1} \to L$ khi $k \to \infty$. Chứng minh rằng $a_n \to L$. Sau đó cho một ví dụ trong đó $a_{2k}$ và $a_{2k+1}$ hội tụ, nhưng $(a_n)$ phân kỳ.
:::

::: exercise exr:seq-infinity-rules {level=2}
1. Chứng minh từ @def:tends-to-infinity rằng $(n^2 - 3n)/(n + 1) \to \infty$.
2. Chứng minh rằng $2^n/n^2 \to \infty$ bằng @prop:seq-power-over-exp và @prop:seq-reciprocal-infinity.
3. Cho các dãy $a_n \to \infty$ và $b_n \to \infty$ sao cho $a_n / b_n$ lần lượt dần tới 0, tới 5 và tới $\infty$.
:::

::: exercise exr:seq-nth-root-amgm {level=3}
Bất đẳng thức giữa trung bình cộng và trung bình nhân nói rằng $\sqrt[n]{x_1 x_2 \cdots x_n} \le (x_1 + x_2 + \dots + x_n)/n$ với $x_1, \dots, x_n \ge 0$. Áp dụng nó cho $n$ số $\sqrt{n}, \sqrt{n}, 1, 1, \dots, 1$ để chứng minh rằng
$$ 1 \le \sqrt[n]{n} < 1 + \frac{2}{\sqrt{n}} \qquad (n \ge 2) . $$
Từ đó suy ra lại @prop:seq-nth-root-n. So sánh cận này với cận $1 + \sqrt{2/(n - 1)}$ tại $n = 100$.
:::

::: exercise exr:seq-golden-ratio {level=3}
Cho $a_1 = 1$ và $a_{n+1} = 1 + 1/a_n$, và cho $\varphi = (1 + \sqrt{5})/2$, như vậy $\varphi = 1 + 1/\varphi$.

1. Tính $a_1$ đến $a_6$ và so sánh chúng với $\varphi \approx 1.618034$. Những số nào xuất hiện trong các phân số?
2. Chứng minh rằng $a_n \ge 1$ với mọi $n$.
3. Chứng minh rằng $\lvert a_{n+1} - \varphi \rvert \le \lvert a_n - \varphi \rvert / \varphi$, và suy ra $\lvert a_n - \varphi \rvert \le \varphi^{-(n-1)}$.
4. Kết luận rằng $a_n \to \varphi$.
:::

::: exercise exr:seq-ratio-limit {level=3}
Cho $a_n > 0$ với mọi $n$ và $a_{n+1}/a_n \to q$ với $q < 1$. Chứng minh rằng $a_n \to 0$. Dùng kết quả này để tìm giới hạn của $n^5/2^n$ và $10^n/n!$. Dùng $a_n = 1/n$ và $a_n = n$ để chỉ ra rằng trường hợp $q = 1$ không cho kết luận gì.
:::

::: exercise exr:seq-root-ratio {level=3}
Cho $a_n > 0$ với mọi $n$ và $a_{n+1}/a_n \to q$ với $q > 0$. Chứng minh rằng $\sqrt[n]{a_n} \to q$. Dùng kết quả này để tìm lại $\lim \sqrt[n]{n}$ một lần nữa, và tìm $\lim \sqrt[n]{\binom{2n}{n}}$.
:::

::: exercise exr:seq-sine-iteration {level=4 source=polya1972}
Cho $0 < a_1 < \pi$ và $a_{n+1} = \sin a_n$. Chứng minh rằng $a_n \to 0$ và $\sqrt{n} \, a_n \to \sqrt{3}$. Bài toán này có trong tuyển tập của Pólya và Szegő [@polya1972, Part One]. Bạn có thể dùng $\sin x < x$ với $x > 0$ và bất đẳng thức $\lvert \sin x - x + x^3/6 \rvert \le x^5/120$ với $x > 0$.
:::

## Cùng trao đổi

- Hãy giải thích cho một người bạn vì sao thứ tự của “với mọi $\varepsilon$” và “có một $N$” là quan trọng. Tìm một câu nói trong đời sống hằng ngày bị đổi nghĩa khi ta đổi chỗ hai cụm này.
- Chơi trò chơi của @sec:seq-limit-definition với một bạn học cho dãy $(3n + 1)/(n + 2)$. Một người chọn $\varepsilon$, người kia phải đáp lại bằng một $N$ kèm lý do.
- Thảo luận xem máy tính có thể chứng minh một dãy hội tụ hay không. `Index` cho thấy điều gì, và để ngỏ điều gì?
- So sánh hai chứng minh của $\sqrt[n]{n} \to 1$: bằng định lý nhị thức và bằng bất đẳng thức giữa các trung bình. Cận nào tốt hơn, và chứng minh nào dễ nhớ hơn?
- Một dự án nhỏ: đọc mấy trang đầu bài báo của Grabiner về nguồn gốc của ngôn ngữ $\varepsilon$ và $\delta$ [@grabiner1983]. Viết nửa trang về những gì Cauchy đã viết và những gì Weierstrass bổ sung.

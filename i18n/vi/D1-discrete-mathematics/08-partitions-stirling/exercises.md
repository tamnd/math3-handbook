---
title: Bài tập
source: content/D1-discrete-mathematics/08-partitions-stirling/exercises.md
source_hash: "95df497a"
translator: agent
reviewed_by: ""
---

::: exercise exr:ptn-small-stirling {level=1}
1. Liệt kê 7 phân hoạch của $[4]$ thành hai khối và 6 phân hoạch thành ba khối, dưới dạng các từ có vạch ngăn. So sánh với @fig:ptn-set-partitions.
2. Tính hàng 8 của @fig:ptn-stirling-triangle, và kiểm tra rằng tổng của nó là $B_8 = 4140$.
:::

::: exercise exr:ptn-small-bell {level=1}
1. Tính hàng 7 của tam giác Bell và đọc ra $B_7$ và $B_8$.
2. Tính $B_6$ từ @eq:ptn-bell-rule và $B_0, \dots, B_5$.
3. Một bài thơ năm dòng có bao nhiêu sơ đồ vần? Trong số đó, bao nhiêu sơ đồ dùng đúng hai vần?
:::

::: exercise exr:ptn-cycle-notation {level=1}
1. Viết các hoán vị $2\,3\,1\,5\,4$ và $6\,5\,4\,3\,2\,1$ bằng các chu trình, theo dạng chuẩn.
2. Viết hoán vị $(1\,5\,2)(3\,6)(4)$ của $[6]$ thành một từ.
3. Với $\sigma$ của @fig:ptn-cycles, viết $\sigma^{-1}$ và $\sigma^2$ dưới dạng từ và bằng các chu trình.
:::

::: exercise exr:ptn-conjugates {level=1}
1. Tìm phân hoạch liên hợp của $6 + 4 + 1$, $3 + 3 + 3$ và $5 + 1 + 1 + 1 + 1$.
2. Tìm mọi phân hoạch tự liên hợp của 6 và của 9.
:::

::: exercise exr:ptn-falling-powers {level=2}
1. Viết $x^4$ thành tổng của các giai thừa giảm bằng @eq:ptn-powers.
2. Dùng @thm:hockey-stick để tìm $\sum_{j=0}^{m-1} j^4$ dưới dạng tổng của các giai thừa giảm của $m$. Kiểm tra kết quả với $m = 4$.
3. Chứng minh lại @eq:ptn-powers bằng quy nạp theo $n$, từ @eq:ptn-second-rule và $x \cdot x^{\underline{k}} = x^{\underline{k+1}} + k \, x^{\underline{k}}$.
:::

::: exercise exr:ptn-one-cycle {level=2}
1. Chứng tỏ rằng $c(n, 1) = (n - 1)!$ với $n \ge 1$ theo hai cách: bằng @eq:ptn-first-rule, và bằng cách đếm số cách viết một chu trình độ dài $n$ theo dạng chuẩn.
2. Chứng tỏ rằng $c(n, n - 1) = \binom{n}{2}$ và $S(n, n - 1) = \binom{n}{2}$ với $n \ge 1$, bằng phép đếm.
3. Chứng tỏ rằng $c(n, n - 2) = 2\binom{n}{3} + 3\binom{n}{4}$ với $n \ge 2$.
:::

::: exercise exr:ptn-second-column {level=2}
1. Chứng minh $S(n, 2) = 2^{n-1} - 1$ với $n \ge 1$ bằng quy nạp với @eq:ptn-second-rule.
2. Chứng minh $c(n, 2) = (n - 1)! \bigl( 1 + \frac12 + \dots + \frac{1}{n-1} \bigr)$ với $n \ge 2$. Hãy chia @eq:ptn-first-rule cho $(n - 1)!$.
3. Kiểm tra cả hai công thức với các bảng khi $n = 5$.
:::

::: exercise exr:ptn-parts-small {level=2}
1. Chứng minh rằng $p_{n-1}(n) = 1$ với $n \ge 2$ và $p_{n-2}(n) = 2$ với $n \ge 4$.
2. Chứng minh rằng $p_{n-m}(n) = p(m)$ khi $n \ge 2m$. Hãy bỏ một ô khỏi mỗi hàng của biểu đồ.
3. Dùng @eq:ptn-parts-rule để tính $p_3(n)$ với $n \le 12$, và so sánh với số nguyên gần $n^2/12$ nhất.
:::

::: exercise exr:ptn-no-singletons {level=2}
Cho $N_n$ là số phân hoạch của $[n]$ không có khối nào gồm một phần tử, với $N_0 = 1$.

1. Tính $N_n$ với $n \le 5$ bằng cách liệt kê các cỡ khối. Một bài thơ có năm dòng, mỗi dòng vần với ít nhất một dòng khác. Bài thơ đó có thể có bao nhiêu sơ đồ vần?
2. Chứng tỏ rằng $B_n = \sum_{j=0}^{n} \binom{n}{j} N_{n-j}$. Hãy chọn các khối một phần tử trước.
:::

::: exercise exr:ptn-compute {level=2 compute=true}
Dùng gói `examples/D1/stirling`, hoặc tự viết chương trình của bạn với số nguyên lớn.

1. In các tam giác của $S(n, k)$ và $c(n, k)$ với $n \le 10$. Kiểm tra rằng tổng các hàng là $B_n$ và $n!$.
2. Tìm $n$ nhỏ nhất với $B_n \ge 2^{64}$, và $n$ nhỏ nhất với $c(n, 2) \ge 2^{64}$.
3. Tính $B_n$ modulo 2 và modulo 3 với $n \le 100$. Tìm chu kỳ nhỏ nhất của mỗi dãy.
:::

::: exercise exr:ptn-lean {level=2 lean=true}
Trong Mathlib, một hoán vị của một kiểu hữu hạn `α` là `σ : Equiv.Perm α`, và `σ.cycleType : Multiset ℕ` là đa tập các độ dài của các chu trình của `σ` có độ dài ít nhất 2. Mathlib bỏ qua các điểm bất động. Các số $S(n, k)$ và $c(n, k)$ là `Nat.stirlingSecond n k` và `Nat.stirlingFirst n k`.

1. Định lý `Equiv.Perm.card_fixedPoints` nói rằng `Fintype.card (Function.fixedPoints σ) = Fintype.card α - σ.cycleType.sum`. Hãy giải thích cách lấy kiểu chu trình của chương này từ `σ.cycleType` và `Fintype.card α`. Làm điều đó cho $\sigma$ của @fig:ptn-cycles.
2. Chứng minh `(1 : Equiv.Perm (Fin 5)).cycleType = 0` bằng `Equiv.Perm.cycleType_one`, và nói nó có nghĩa là gì.
3. Phát biểu @thm:stirling-second-recurrence trong Lean bằng `Nat.stirlingSecond_succ_succ`, và chứng minh `Nat.stirlingSecond 6 3 = 90` và `Nat.stirlingFirst 5 2 = 50`.
4. Định lý `Equiv.Perm.isConj_iff_cycleType_eq` nói rằng $\sigma$ và $\tau$ có cùng kiểu chu trình khi và chỉ khi $\tau = \pi \sigma \pi^{-1}$ với một hoán vị $\pi$ nào đó. Chứng minh một chiều trên giấy: nếu $\tau = \pi \sigma \pi^{-1}$ và $(a_1 \; \cdots \; a_\ell)$ là một chu trình của $\sigma$, thì $(\pi(a_1) \; \cdots \; \pi(a_\ell))$ là một chu trình của $\tau$.
:::

::: lean exr:ptn-lean
:::

::: exercise exr:ptn-stirling-binomial {level=3}
1. Chứng minh $S(n + 1, k + 1) = \sum_{j=0}^{n} \binom{n}{j} S(j, k)$ bằng phép đếm. Hãy xét khối của $n + 1$.
2. Chứng minh $c(n + 1, k + 1) = \sum_{j=0}^{n} \binom{n}{j} (n - j)! \, c(j, k)$ theo cùng cách đó.
3. Lấy tổng đẳng thức thứ nhất theo $k$ và so sánh với @eq:ptn-bell-rule.
:::

::: exercise exr:ptn-at-most {level=3}
1. Hãy đưa ra một song ánh giữa các phân hoạch của $n$ thành đúng $k$ phần và các phân hoạch của $n - k$ thành nhiều nhất $k$ phần.
2. Từ song ánh này, phần 3 của @thm:conjugate-partition và @eq:gf-partitions-at-most, hãy suy ra lại @eq:ptn-parts-series.
3. Chứng minh rằng số phân hoạch của $n$ thành $k$ phần phân biệt bằng số phân hoạch của $n - \binom{k}{2}$ thành $k$ phần.
:::

::: exercise exr:ptn-self-conjugate {level=3}
Chứng minh rằng số phân hoạch tự liên hợp của $n$ bằng số phân hoạch của $n$ thành các phần lẻ phân biệt. Hãy dùng các móc của @ex:ptn-self-conjugate: móc của ô $(i, i)$ trong một biểu đồ đối xứng là tập các ô $(i, j)$ với $j \ge i$ và $(j, i)$ với $j \ge i$. Kiểm tra kết quả với $n = 8$ và $n = 12$.
:::

::: exercise exr:ptn-cycle-types {level=3}
Cho $m_1, m_2, \dots, m_n \ge 0$ với $\sum_i i \, m_i = n$.

1. Chứng minh rằng số hoán vị của $[n]$ có $m_i$ chu trình độ dài $i$ với mỗi $i$ là
$$ \frac{n!}{\prod_{i} i^{m_i} \, m_i!} . $$
Hãy viết các chu trình theo một khuôn dấu ngoặc cố định và điền vào đó một từ độ dài $n$.
2. Liệt kê năm kiểu chu trình với $n = 4$, đếm số hoán vị của mỗi kiểu, và kiểm tra rằng tổng các số đếm bằng $4! = 24$.
3. Một hoán vị không điểm bất động (@def:derangement) là một hoán vị có $m_1 = 0$. Cộng các số đếm của phần 1 theo các kiểu này với $n = 4$, và kiểm tra rằng tổng bằng $D_4 = 9$.
:::

::: exercise exr:ptn-dobinski {level=4 source=dobinski1877}
Bài tập này chứng minh công thức của G. Dobiński [@dobinski1877]
$$ B_n = \frac{1}{e} \sum_{m \ge 0} \frac{m^n}{m!} . $$
Nó dùng chuỗi $e = \sum_{m \ge 0} \frac{1}{m!}$ từ N1 Giải tích, và sự kiện rằng hai chuỗi hội tụ có thể được cộng từng số hạng một.

1. Chứng tỏ rằng $\sum_{m \ge 0} \frac{m^{\underline{k}}}{m!} = e$ với mỗi $k \ge 0$.
2. Đặt $x = m$ trong @eq:ptn-powers, chia cho $m!$ và lấy tổng theo $m$. Chứng tỏ rằng kết quả là $e \sum_k S(n, k)$.
3. Kiểm tra công thức bằng số với $n = 5$, dùng 30 số hạng của chuỗi.
4. Chứng tỏ rằng $B_n$ là mômen bậc $n$, tức là $\sum_m m^n \, \frac{e^{-1}}{m!}$, của phân phối Poisson với kỳ vọng 1. Từ công thức, hãy tìm các mômen bậc 1 và bậc 2 của phân phối này.
:::

## Cùng trao đổi

- Các hệ thức truy hồi cho $S(n, k)$, $c(n, k)$ và $p_k(n)$ đều đến từ một câu hỏi: điều gì xảy ra với phần tử cuối cùng, hoặc với phần nhỏ nhất? Hãy tìm một số đếm thứ tư cũng giải được bằng cùng câu hỏi đó.
- Một phân hoạch tập hợp của $[n]$ có một danh sách các cỡ khối, và danh sách đó là một phân hoạch số nguyên của $n$. Những phân hoạch số nguyên nào của $n$ đến từ nhiều phân hoạch tập hợp nhất? Hãy thử với $n = 6$.
- Chứng minh của @prop:powers-by-falling-factorials chỉ kiểm tra một đẳng thức đa thức tại các số nguyên dương. Ở đâu khác trong toán học, một khẳng định về mọi số suy ra được từ các số nguyên?
- Trong mười hai cách đếm, những ô nào có công thức dạng đóng, và những ô nào chỉ có một hệ thức truy hồi hoặc một bảng? Điều đó có nói lên gì về chính các câu hỏi không?
- Một cửa hàng bán các hộp không có nhãn. Hãy tìm một câu hỏi đời thường cho mỗi ô trong bốn ô của chương này.

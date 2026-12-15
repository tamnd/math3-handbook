---
title: Bài tập
source: content/N1-calculus/04-series/exercises.md
source_hash: "d206d2be"
translator: agent
reviewed_by: ""
---

::: exercise exr:ser-first-partial-sums {level=1}
Với chuỗi $\sum_{n=1}^\infty \frac{3}{4^n}$, tính $s_1, s_2, s_3, s_4$ dưới dạng số thập phân, tìm công thức của $s_n$, và tìm tổng của chuỗi. Cần bao nhiêu số hạng để $s_n$ lớn hơn $0.999$?
:::

::: exercise exr:ser-decide-basic {level=1}
Xét xem mỗi chuỗi sau có hội tụ không, và nêu tên tiêu chuẩn bạn dùng.

1. $\sum \frac{n}{3n + 1}$.
2. $\sum \frac{1}{n^2 + n + 1}$.
3. $\sum \frac{5}{2^n}$.
4. $\sum \frac{1}{\sqrt[3]{n}}$.
5. $\sum \frac{n + 1}{n^3}$.
:::

::: exercise exr:ser-ratio-basic {level=1}
Dùng tiêu chuẩn tỉ số để xét xem mỗi chuỗi sau có hội tụ không: $\sum \frac{n^3}{3^n}$, $\sum \frac{4^n}{n!}$, $\sum \frac{n!}{10^n}$. Với chuỗi nào trong ba chuỗi đó thì tiêu chuẩn tỉ số không cho câu trả lời?
:::

::: exercise exr:ser-alternating-basic {level=1}
Chứng minh rằng $1 - \frac13 + \frac15 - \frac17 + \cdots$ hội tụ. @thm:alternating-series-test đòi hỏi bao nhiêu số hạng để chắc chắn về tổng với sai số trong phạm vi $10^{-2}$? (Ở Chương 16, tổng này là $\pi/4$.)
:::

::: exercise exr:ser-abs-cond {level=1}
Với mỗi chuỗi sau, cho biết chuỗi hội tụ tuyệt đối, bán hội tụ hay phân kỳ.

1. $\sum \frac{(-1)^n}{\sqrt{n}}$.
2. $\sum \frac{(-1)^n}{n^3}$.
3. $\sum (-1)^n \frac{n}{n^2 + 1}$.
4. $\sum (-1)^n \frac{2^n}{n^2}$.
:::

::: exercise exr:ser-telescoping-two {level=2}
Viết $\frac{1}{n(n + 2)}$ dưới dạng $\frac{A}{n} + \frac{B}{n + 2}$. Tìm $s_n$ của $\sum_{n=1}^\infty \frac{1}{n(n + 2)}$ và tổng của chuỗi.
:::

::: exercise exr:ser-nth-root-n {level=2}
Chứng minh rằng $\sqrt[n]{n} \to 1$. Viết $\sqrt[n]{n} = 1 + h_n$ với $h_n \ge 0$, và dùng định lý nhị thức để chứng minh $n \ge \frac{n(n - 1)}{2} h_n^2$ với $n \ge 2$.
:::

::: exercise exr:ser-limit-comparison {level=2}
Xét xem các chuỗi sau có hội tụ không.

1. $\sum \bigl(\sqrt{n + 1} - \sqrt{n}\bigr)$.
2. $\sum \frac{\sqrt{n + 1} - \sqrt{n}}{n}$.
3. $\sum \frac{1}{n^{1 + 1/n}}$.
:::

::: exercise exr:ser-condensation-log {level=2}
Bài tập này dùng $\ln$, hàm được định nghĩa ở Chương 16; chỉ dùng các tính chất: $\ln$ tăng, dương trên $(1, \infty)$, và $\ln 2^k = k \ln 2$. Dùng @prop:ser-condensation để chứng minh rằng $\sum_{n \ge 2} \frac{1}{n \ln n}$ phân kỳ và $\sum_{n \ge 2} \frac{1}{n (\ln n)^2}$ hội tụ.
:::

::: exercise exr:ser-brackets {level=2}
Cho $\sum a_n$ hội tụ về $L$, và $1 \le n_1 < n_2 < \cdots$. Nhóm các số hạng thành $b_1 = a_1 + \dots + a_{n_1}$, $b_2 = a_{n_1 + 1} + \dots + a_{n_2}$, và cứ thế tiếp tục. Chứng minh rằng $\sum b_k$ hội tụ về $L$. Dùng một ví dụ để chỉ ra rằng chiều đảo không đúng.
:::

::: exercise exr:ser-error-compute {level=2 compute=true}
Dùng hàm `AlternatingSum` của @sec:series-alternating, hoặc chương trình của riêng bạn, cho $1 - \frac13 + \frac15 - \cdots$ (có tổng là $\pi/4$ theo Chương 16).

1. Hàm cộng bao nhiêu số hạng với các dung sai $10^{-2}$, $10^{-4}$ và $10^{-6}$? So sánh các sai số thật với các cận.
2. Dùng `RatioSum` cho $\sum_{n \ge 1} \frac{1}{n^2 2^n}$ với $q = \tfrac12$ và $m = 1$. Vì sao các giá trị $q$ và $m$ này hợp lệ? Cần bao nhiêu số hạng để được tổng với sai số trong phạm vi $10^{-10}$?
:::

::: exercise exr:ser-mertens-check {level=2 compute=true}
Cho $a_n = \frac{(-1)^n}{n + 1}$ và $b_n = \frac{1}{2^n}$ với $n \ge 0$, sao cho $\sum a_n = \ln 2$ (Chương 16) và $\sum b_n = 2$. Dùng một chương trình để tính các số hạng $c_n$ của tích Cauchy và các tổng riêng $C_N = c_0 + \dots + c_N$ với $N = 10, 100, 1000$. So sánh với $2 \ln 2 \approx 1.386294$. Kết quả nào của chương dự đoán rằng $C_N$ hội tụ, mặc dù $\sum a_n$ chỉ bán hội tụ?
:::

::: exercise exr:ser-root-stronger {level=3}
1. Cho $a_n = 2^{-n + (-1)^n}$. Chứng minh rằng các tỉ số $a_{n+1}/a_n$ không có giới hạn, nhưng $\sqrt[n]{a_n} \to \tfrac12$. Chuỗi $\sum a_n$ có hội tụ không?
2. Cho $a_n > 0$ với $a_{n+1}/a_n \to q$, trong đó $0 < q < \infty$. Chứng minh rằng $\sqrt[n]{a_n} \to q$. Như vậy, mỗi khi tiêu chuẩn tỉ số kết luận được thì tiêu chuẩn căn cũng cho cùng kết luận.
:::

::: exercise exr:ser-rearrange-infinity {level=3}
Tìm một chuỗi sắp xếp lại của $1 - \frac12 + \frac13 - \frac14 + \cdots$ có các tổng riêng dần tới $\infty$. Chứng minh rằng mỗi số hạng xuất hiện đúng một lần và các tổng riêng dần tới $\infty$.
:::

::: exercise exr:ser-pos-neg-parts {level=3}
Với một số thực $x$, đặt $x^+ = \max(x, 0)$ và $x^- = \max(-x, 0)$, sao cho $x = x^+ - x^-$ và $|x| = x^+ + x^-$. Chứng minh rằng $\sum a_n$ hội tụ tuyệt đối khi và chỉ khi cả $\sum a_n^+$ và $\sum a_n^-$ đều hội tụ, và khi đó $\sum a_n = \sum a_n^+ - \sum a_n^-$. Chứng minh rằng với một chuỗi bán hội tụ, cả $\sum a_n^+$ và $\sum a_n^-$ đều phân kỳ.
:::

::: exercise exr:ser-sqrt-terms {level=3}
Cho $a_n \ge 0$ và $\sum a_n$ hội tụ. Chứng minh rằng $\sum \frac{\sqrt{a_n}}{n}$ hội tụ. Dùng một ví dụ để chỉ ra rằng $\sum \sqrt{a_n}$ có thể phân kỳ.
:::

::: exercise exr:ser-n-an {level=3}
Cho $(a_n)$ là dãy giảm với $a_n \ge 0$, và $\sum a_n$ hội tụ. Chứng minh rằng $n a_n \to 0$. Dùng một ví dụ để chỉ ra rằng điều kiện “giảm” là cần thiết.
:::

::: exercise exr:ser-primes {level=4 source=aigner2018}
Cho $p_1 = 2, p_2 = 3, p_3 = 5, \dots$ là các số nguyên tố. Chứng minh rằng $\sum_i \frac{1}{p_i}$ phân kỳ bằng lập luận đếm sau đây của Erdős. Giả sử chuỗi hội tụ. Khi đó có một $k$ sao cho $\sum_{i > k} \frac{1}{p_i} < \frac12$. Gọi các số nguyên tố $p_1, \dots, p_k$ là nhỏ và các số nguyên tố còn lại là lớn, và cố định một $N$ lớn.

1. Chứng minh rằng có nhiều nhất $N/2$ số trong các số $1, \dots, N$ có ước nguyên tố lớn.
2. Viết mỗi số $n \le N$ chỉ có ước nguyên tố nhỏ dưới dạng $n = m^2 r$, với $r$ là tích của các số nguyên tố nhỏ phân biệt. Chứng minh rằng có nhiều nhất $2^k \sqrt{N}$ số như vậy.
3. Tìm một $N$ mà với nó phần 1 và phần 2 mâu thuẫn với nhau.
:::

## Cùng trao đổi

- Thảo luận với một người bạn: cộng vô hạn số nghĩa là gì? Đẳng thức $0.999\ldots = 1$ là một sự thật về các số hay là một sự lựa chọn định nghĩa?
- Chuỗi điều hòa phân kỳ, nhưng một máy tính cộng các số hạng của nó bằng số dấu phẩy động sẽ ngừng tăng tại một thời điểm nào đó. Hãy thảo luận vì sao, và điều này nói gì về bằng chứng số cho sự hội tụ.
- Thảo luận vì sao thứ tự các số hạng quan trọng với $1 - \frac12 + \frac13 - \cdots$ nhưng không quan trọng với $1 - \frac14 + \frac19 - \cdots$. Dùng @fig:ser-rearrangement.
- Dùng @fig:ser-harmonic-blocks để giải thích cho một người bạn vì sao $1 + \frac12 + \frac13 + \cdots$ tăng vượt qua mọi cận mặc dù các số hạng của nó dần tới 0.
- Một dự án nhỏ: viết một chương trình chạy quy tắc tham lam của @thm:riemann-rearrangement với một đích $c$ do người dùng chọn, và vẽ các tổng riêng. Cần bao nhiêu số hạng để tổng luôn cách $c = 2$ không quá $0.01$? So sánh với $c = -1$.

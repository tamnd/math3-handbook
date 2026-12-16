---
title: Bài tập
source: content/S20-sequences-and-series/10-infinite-sums/exercises.md
source_hash: "e54a1e5f"
translator: agent
reviewed_by: ""
---

::: exercise exr:inf-first-sums {level=1}
Viết các tổng riêng $S_1, S_2, S_3, S_4$ của mỗi chuỗi. Cho biết những chuỗi nào có vẻ ổn định gần một số. (a) $\frac1{10} + \frac1{100} + \frac1{1000} + \dots$ (b) $1 + 2 + 3 + 4 + \dots$ (c) $1 - 2 + 3 - 4 + \dots$
:::

::: exercise exr:inf-tolerance {level=1}
Với chuỗi $\frac12 + \frac14 + \frac18 + \dots$, tìm $N$ nhỏ nhất dùng được trong @def:inf-sum với các sai số cho phép $\varepsilon = 0.1$, $\varepsilon = 0.01$ và $\varepsilon = 0.0001$.
:::

::: exercise exr:inf-decimals {level=1}
Viết $0.555\dots$ và $0.1212\dots$ thành các chuỗi. Dùng @thm:gsm-sum cho các tổng riêng, và viết mỗi số thập phân dưới dạng phân số.
:::

::: exercise exr:inf-use-rules {level=1}
Tìm tổng của mỗi chuỗi bằng @prop:inf-rules. (a) $\sum_{k=1}^{\infty} \frac7{2^k}$ (b) $\sum_{k=1}^{\infty} \frac4{k(k + 1)}$ (c) $\sum_{k=1}^{\infty} \left(\frac1{2^k} - \frac1{k(k + 1)}\right)$
:::

::: exercise exr:inf-which-test {level=1}
Với mỗi chuỗi, cho biết @thm:inf-term-test nói gì. (a) $\sum_{k=1}^{\infty} \frac{k + 1}{k}$ (b) $\sum_{k=1}^{\infty} (-1)^k \cdot 3$ (c) $\sum_{k=1}^{\infty} \frac1{k + 5}$
:::

::: exercise exr:inf-down {level=1}
Chứng tỏ rằng các tổng riêng của $10 + 7 + 4 + 1 - 2 - \dots$ xuống dưới mọi số. Chuỗi có phân kỳ không?
:::

::: exercise exr:inf-hare {level=2}
Một con thỏ chạy với vận tốc $8$ m/s và một con rùa đi với vận tốc $0.8$ m/s. Con rùa xuất phát ở phía trước $72$ m. Viết thời gian của ba chặng đầu tiên của cuộc đuổi của Zeno, tìm tổng thời gian dưới dạng tổng của một chuỗi, và kiểm tra nó bằng một phương trình.
:::

::: exercise exr:inf-odd-pairs {level=2}
Chương 8 đã chứng minh trong @ex:dmn-guess rằng $\sum_{k=1}^{n} \frac1{(2k - 1)(2k + 1)} = \frac{n}{2n + 1}$. Tìm tổng của chuỗi vô hạn, và tìm $N$ nhỏ nhất với sai số cho phép $\varepsilon = 0.01$.
:::

::: exercise exr:inf-gap-two {level=2}
Chứng tỏ rằng $\frac2{k(k + 2)} = \frac1k - \frac1{k + 2}$. Tìm các tổng riêng của $\sum_{k=1}^{\infty} \frac2{k(k + 2)}$ và tổng của chuỗi.
:::

::: exercise exr:inf-three-factors {level=2}
Chứng tỏ rằng $\frac1{k(k + 1)(k + 2)} = \frac12\left(\frac1{k(k + 1)} - \frac1{(k + 1)(k + 2)}\right)$, và tìm tổng của $\sum_{k=1}^{\infty} \frac1{k(k + 1)(k + 2)}$.
:::

::: exercise exr:inf-upper {level=2}
Nhóm $\frac12 + \frac13$, rồi $\frac14 + \dots + \frac17$, và cứ tiếp tục như vậy. Chứng minh bằng quy nạp rằng $H_{2^{m+1} - 1} \le m + 1$ với mọi $m \ge 0$, và suy ra rằng $H_{2^m} \le 1 + m$.
:::

::: exercise exr:inf-doubling {level=2}
Tom viết: “Đặt $S = 1 + 2 + 4 + 8 + \dots$. Khi đó $S = 1 + 2(1 + 2 + 4 + \dots) = 1 + 2S$, nên $S = -1$.” Tìm chỗ sai, và quyết định xem chuỗi có tổng hay không.
:::

::: exercise exr:inf-odd-harmonic {level=2}
Chứng tỏ rằng $1 + \frac13 + \frac15 + \frac17 + \dots$ là phân kỳ. Hãy so sánh các số hạng của nó với $\frac1{2k}$, và dùng @prop:inf-rules.
:::

::: exercise exr:inf-decide {level=2}
Quyết định xem mỗi chuỗi có tổng hay không, và đưa ra một lý do. (a) $\sum_{k=1}^{\infty} \frac1{k \cdot 2^k}$ (b) $\sum_{k=1}^{\infty} \frac1{2k + 1}$ (c) $\sum_{k=1}^{\infty} \frac{k}{k^2 + 1}$ (d) $\sum_{k=1}^{\infty} \frac{k}{k + 1000}$
:::

::: exercise exr:inf-root-sum {level=3}
Chứng tỏ rằng $\frac1{\sqrt1} + \frac1{\sqrt2} + \dots + \frac1{\sqrt n} \ge \sqrt n$ với mọi $n \ge 1$. Dùng điều này để chứng minh lại rằng $\sum \frac1{\sqrt k}$ là phân kỳ, mà không dùng chuỗi điều hòa.
:::

::: exercise exr:inf-five-thirds {level=3}
Chứng tỏ rằng $\frac1{k^2} < \frac1{k - \frac12} - \frac1{k + \frac12}$ với $k \ge 2$. Chứng minh rằng mọi tổng riêng của $\sum \frac1{k^2}$ đều nhỏ hơn $\frac53$, và so sánh với $\frac{\pi^2}{6}$.
:::

::: exercise exr:inf-squares-of-terms {level=3}
Cho $a_k \ge 0$ với mọi $k$, và cho $\sum a_k$ có tổng. Chứng minh rằng $\sum a_k^2$ cũng có tổng.
:::

## Cùng trao đổi

1. Zeno nói rằng một người chạy phải hoàn thành vô hạn nhiệm vụ. Tổng $\frac12 + \frac14 + \dots = 1$ có trả lời được ông không? Phần nào trong câu hỏi của ông là về các con số, và phần nào là về thời gian và chuyển động?
2. Một số học sinh cảm thấy rằng $0.999\dots$ phải nhỏ hơn 1. Hãy giải thích cho các bạn ấy, bằng các tổng riêng, vì sao hai số này bằng nhau.

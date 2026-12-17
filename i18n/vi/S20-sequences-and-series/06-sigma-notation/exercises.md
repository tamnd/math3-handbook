---
title: "Bài tập"
source: content/S20-sequences-and-series/06-sigma-notation/exercises.md
source_hash: "07d1eeab"
translator: agent
reviewed_by: ""
---

::: exercise exr:sig-expand {level=1}
Viết ra các số hạng và tính: (a) $\sum_{k=1}^{5} k^3$, (b) $\sum_{k=2}^{6} (3k - 1)$, (c) $\sum_{j=0}^{4} 2^j$, (d) $\sum_{k=1}^{4} (-1)^k k$.
:::

::: exercise exr:sig-write {level=1}
Viết mỗi tổng bằng ký hiệu $\sum$: (a) $3 + 6 + 9 + \dots + 90$, (b) $1 + \frac12 + \frac13 + \dots + \frac{1}{50}$, (c) $1 \cdot 2 + 2 \cdot 3 + 3 \cdot 4 + \dots + 19 \cdot 20$, (d) $1 - \frac12 + \frac13 - \frac14 + \dots - \frac{1}{100}$.
:::

::: exercise exr:sig-count {level=1}
Mỗi tổng có bao nhiêu số hạng? (a) $\sum_{k=1}^{40} a_k$, (b) $\sum_{k=0}^{40} a_k$, (c) $\sum_{k=7}^{25} a_k$, (d) $\sum_{k=m}^{2m} a_k$ với một số tự nhiên $m \ge 1$.
:::

::: exercise exr:sig-const {level=1}
Tính (a) $\sum_{k=1}^{12} 5$, (b) $\sum_{k=3}^{10} 4$, (c) $\sum_{k=1}^{n} n$, (d) $\sum_{k=1}^{n} (n - k)$.
:::

::: exercise exr:sig-linear {level=1}
Dùng các quy tắc của @sec:sig-rules và bảng của @sec:sig-known. Tính (a) $\sum_{k=1}^{20} (4k - 3)$, (b) $\sum_{k=1}^{30} (7 - 2k)$, (c) $\sum_{k=11}^{30} k$.
:::

::: exercise exr:sig-shift {level=1}
Viết mỗi tổng với chỉ số bắt đầu từ 0, rồi tính tổng: (a) $\sum_{k=1}^{10} (k - 1)^2$, (b) $\sum_{k=3}^{12} 2^{k-3}$.
:::

::: exercise exr:sig-tele-basic {level=1}
Tính (a) $\sum_{k=1}^{50} \left((k + 1)^2 - k^2\right)$, (b) $\sum_{k=1}^{30} \left(2^{k+1} - 2^k\right)$, (c) $\sum_{k=1}^{9} \left(\frac1k - \frac{1}{k + 1}\right)$.
:::

::: exercise exr:sig-true-false {level=2}
Đúng hay sai? Hãy nêu lý do, hoặc đưa ra một phản ví dụ với $n = 2$.

(a) $\sum_{k=1}^{n} 3a_k = 3\sum_{k=1}^{n} a_k$. (b) $\sum_{k=1}^{n} (a_k + 1) = \sum_{k=1}^{n} a_k + 1$. (c) $\sum_{k=1}^{n} a_k^2 = \left(\sum_{k=1}^{n} a_k\right)^2$. (d) $\sum_{k=1}^{n} a_k = \sum_{k=0}^{n-1} a_{k+1}$. (e) $\sum_{k=1}^{n} a_{k+1} = \sum_{k=1}^{n} a_k + a_{n+1}$.
:::

::: exercise exr:sig-from-data {level=2}
Biết rằng $\sum_{k=1}^{20} a_k = 50$, $\sum_{k=1}^{20} b_k = 30$ và $\sum_{k=1}^{20} a_k^2 = 400$. Tìm (a) $\sum_{k=1}^{20} (2a_k - 3b_k + 1)$, (b) $\sum_{k=1}^{20} (a_k + 2)^2$.
:::

::: exercise exr:sig-up-to-2n {level=2}
Dùng các quy tắc để chứng minh rằng $\sum_{k=1}^{n} 2k = n(n + 1)$. Sau đó tính $\sum_{k=n+1}^{2n} k$, tổng của nửa sau các số từ 1 đến $2n$. Kiểm tra công thức của bạn với $n = 3$.
:::

::: exercise exr:sig-alternating {level=2}
(a) Chứng minh rằng $\sum_{k=1}^{2n} (-1)^k k = n$. Hãy ghép các số hạng thành từng cặp. (b) Tính $\sum_{k=1}^{100} (-1)^{k+1} k^2 = 1 - 4 + 9 - 16 + \dots - 10\,000$. Dùng $(2j - 1)^2 - (2j)^2 = 1 - 4j$.
:::

::: exercise exr:sig-tele-odd {level=2}
Chứng minh rằng $\frac{1}{(2k - 1)(2k + 1)} = \frac12\left(\frac{1}{2k - 1} - \frac{1}{2k + 1}\right)$. Dùng đẳng thức này để chứng minh rằng $\sum_{k=1}^{n} \frac{1}{(2k - 1)(2k + 1)} = \frac{n}{2n + 1}$.
:::

::: exercise exr:sig-roots {level=2}
Chứng minh rằng $\frac{1}{\sqrt{k} + \sqrt{k + 1}} = \sqrt{k + 1} - \sqrt{k}$. Sau đó tính $\sum_{k=1}^{99} \frac{1}{\sqrt{k} + \sqrt{k + 1}}$.
:::

::: exercise exr:sig-factorial {level=2}
Nhớ rằng $k! = 1 \cdot 2 \cdot \ldots \cdot k$. Chứng minh rằng $(k + 1)! - k! = k \cdot k!$, và chứng minh rằng $\sum_{k=1}^{n} k \cdot k! = (n + 1)! - 1$. Kiểm tra với $n = 3$.
:::

::: exercise exr:sig-terms-from-sums {level=2}
Các tổng của một dãy số là $\sum_{k=1}^{n} a_k = n^2(n + 1)$ với mọi $n \ge 1$. Tìm $a_1$, $a_2$ và một công thức cho $a_k$. Dùng @prop:sig-guess để kiểm tra công thức của bạn.
:::

::: exercise exr:sig-tele-three {level=3}
Chứng minh rằng $\frac{1}{k(k + 1)(k + 2)} = \frac12\left(\frac{1}{k(k + 1)} - \frac{1}{(k + 1)(k + 2)}\right)$, và tìm $\sum_{k=1}^{n} \frac{1}{k(k + 1)(k + 2)}$.
:::

::: exercise exr:sig-factorial-fraction {level=3}
Tìm $\sum_{k=1}^{n} \frac{k}{(k + 1)!}$. Trước hết hãy tính tổng với $n = 1, 2, 3$, đoán một công thức, rồi chứng minh nó.
:::

::: exercise exr:sig-k-two-k {level=3}
Cho $S = \sum_{k=1}^{n} k \cdot 2^k$. Viết $2S$ dưới dạng một tổng, dịch chuyển chỉ số của nó, và tính $2S - S$. Chứng minh rằng $S = (n - 1)2^{n+1} + 2$.
:::

## Cùng trao đổi

1. $\sum_{k=1}^{10} k^2$ có dễ đọc hơn $1 + 4 + 9 + \dots + 100$ không? Khi nào bạn sẽ dùng ba dấu chấm, và khi nào dùng ký hiệu?
2. Euler viết $\Delta$ cho một hiệu và $\Sigma$ cho một tổng (xem phần ghi chú). Vì sao các dạng Hy Lạp của S và D (chữ đầu của các từ tiếng Anh “sum” và “difference”) là những lựa chọn tốt? Hãy tìm các ký hiệu khác trong toán học bắt nguồn từ chữ cái đầu của một từ.
3. Một tổng thu gọn gập lại giống như một chiếc kính viễn vọng. Bạn có thể tìm một hình ảnh khác cho nó, từ một cái thang, một cầu thang hay một cuộc đi bộ không?

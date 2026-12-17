---
title: Bài tập
source: content/S24-precalculus/08-sequence-limits/exercises.md
source_hash: "2f054e11"
translator: agent
reviewed_by: ""
---

::: exercise exr:sql-terms {level=1}
Viết năm số hạng đầu của mỗi dãy, vẽ các chấm của nó, và cho biết nó có vẻ có giới hạn hay không: (a) $a_n = \frac{n - 1}{n + 1}$; (b) $b_n = (-2)^n$; (c) $c_n = \cos(n\pi)$; (d) $d_n = \frac{n + (-1)^n}{n}$.
:::

::: exercise exr:sql-find-n {level=1}
Cho $a_n = \frac{n + 2}{n}$. Tính $|a_n - 1|$, tìm $N$ nhỏ nhất sao cho $|a_n - 1| < 0.01$ với mọi $n \ge N$, và chứng minh rằng $a_n \to 1$.
:::

::: exercise exr:sql-rational {level=1}
Tìm các giới hạn, hoặc giải thích vì sao không có giới hạn: (a) $\frac{7n - 2}{3n + 4}$; (b) $\frac{n^2 + 1}{2n^3 - n}$; (c) $\frac{(2n + 1)^2}{n^2 + 5}$; (d) $\frac{n^3}{n^2 + 1}$.
:::

::: exercise exr:sql-cobweb-draw {level=1}
Vẽ hình mạng nhện của $x_{n+1} = \frac{x_n}{2} + 1$ từ $x_0 = 0$ và từ $x_0 = 4$, và liệt kê năm số hạng đầu của mỗi dãy. Cả hai tiến về số nào? Chỉ ra rằng $x_n - 2$ giảm đi một nửa sau mỗi bước, và kết luận rằng $x_n \to 2$.
:::

::: exercise exr:sql-heron5 {level=1}
Dùng công thức Heron $x_{n+1} = \frac12\left(x_n + \frac{5}{x_n}\right)$ từ $x_0 = 2$ để tính $x_1$, $x_2$ và $x_3$. Mỗi số cho đúng bao nhiêu chữ số thập phân của $\sqrt5 = 2.236\,067\,977\ldots$?
:::

::: exercise exr:sql-sign {level=2}
Cho $a_n \ge 0$ với mọi $n$, và cho $a_n \to L$. Chứng minh rằng $L \ge 0$. Dùng dung sai $\varepsilon = -L$ nếu $L < 0$. Sau đó suy ra: nếu $a_n \le b_n$ với mọi $n$, $a_n \to A$ và $b_n \to B$, thì $A \le B$. Chỉ ra bằng một ví dụ rằng $a_n < b_n$ với mọi $n$ không cho $A < B$.
:::

::: exercise exr:sql-squeeze-use {level=2}
Dùng định lý kẹp để tìm các giới hạn: (a) $\frac{2 + \sin n}{n^2}$; (b) $\frac{(-1)^n}{\sqrt{n}}$; (c) $\frac{n + \cos n}{n}$; (d) $\frac{\lfloor 10n/3 \rfloor}{n}$, trong đó $\lfloor x \rfloor$ là số nguyên lớn nhất không vượt quá $x$.
:::

::: exercise exr:sql-conjugate {level=2}
Chỉ ra rằng $\sqrt{n^2 + n} - n \to \frac12$. Nhân và chia cho $\sqrt{n^2 + n} + n$, rồi chia cả tử và mẫu cho $n$. Vì sao lập luận rằng $\sqrt{n^2 + n}$ và $n$ đều xấp xỉ $n$, nên hiệu của chúng dần tới 0, là sai?
:::

::: exercise exr:sql-infinity {level=2}
Chứng minh từ định nghĩa rằng $n^2 - 3n \to \infty$. Sau đó chỉ ra rằng $\frac{n^2 + 1}{n + 1} \to \infty$ bằng cách viết nó thành $n - 1 + \frac{2}{n + 1}$.
:::

::: exercise exr:sql-geometric {level=2}
Cho $|r| < 1$ và $S_n = a + ar + \dots + ar^{n-1} = \frac{a(1 - r^n)}{1 - r}$. Dùng $r^n \to 0$ và @thm:sql-rules để chứng minh rằng $S_n \to \frac{a}{1 - r}$. Đây là @thm:igs-sum của S20, được chứng minh lại bằng các quy tắc.
:::

::: exercise exr:sql-compare {level=2}
(a) Sắp xếp theo tốc độ tăng: $n^3$, $3^n$, $n!$, $\sqrt{n}$, $\log_2 n$, $1.5^n$, $n^n$. (b) Tìm giới hạn của $\frac{2^n}{n^5}$, $\frac{10^n}{n!}$ và $\frac{n^2 \cdot 2^n}{3^n}$.
:::

::: exercise exr:sql-nth-root {level=3}
Chứng minh rằng $n^{1/n} \to 1$. Viết $n^{1/n} = 1 + d_n$ với $d_n \ge 0$, và giữ lại một số hạng của [[binomial-theorem-school|định lý nhị thức]] cho $(1 + d_n)^n$ để chỉ ra rằng $n \ge \frac{n(n - 1)}{2}\,d_n^2$ với $n \ge 2$.
:::

::: exercise exr:sql-nested {level=3}
Cho $x_1 = 1$ và $x_{n+1} = \sqrt{2 + x_n}$. Chứng minh bằng quy nạp rằng $1 \le x_n < x_{n+1} < 2$ với mọi $n$. Dùng @thm:sql-monotone và @ex:sql-fixed để tìm giới hạn. Điều gì thay đổi nếu $x_1 = 3$?
:::

::: exercise exr:sql-e-squared {level=3}
Dùng @prop:sql-e-limit và các quy tắc để tìm giới hạn của $\left(1 + \frac1n\right)^{2n}$ và $\left(1 + \frac{1}{2n}\right)^{n}$. Với giới hạn thứ hai, trước hết chỉ ra rằng $a_{2n} \to e$, trong đó $a_n = \left(1 + \frac1n\right)^n$.
:::

::: exercise exr:sql-fibonacci {level=3}
Cho $F_n$ là các [[fibonacci-sequence|số Fibonacci]] và $r_n = \frac{F_{n+1}}{F_n}$, nên $r_1 = 1$, $r_2 = 2$, $r_3 = 1.5$. Chỉ ra rằng $r_{n+1} = 1 + \frac{1}{r_n}$ và $r_n \ge 1$. Đặt $\varphi = \frac{1 + \sqrt5}{2}$, [[golden-number|tỉ số vàng]], để $\varphi = 1 + \frac{1}{\varphi}$. Chứng minh rằng $|r_{n+1} - \varphi| \le \frac{|r_n - \varphi|}{\varphi}$, và kết luận rằng $r_n \to \varphi$.
:::

::: exercise exr:sql-outside {level=3}
Một đa giác đều $n$ cạnh ngoại tiếp đường tròn đơn vị, tiếp xúc với nó tại trung điểm các cạnh, có nửa chu vi $q_n = n\tan\frac{\pi}{n}$. Tính $q_6$ và $q_{96}$. Chứng minh rằng $q_n \to \pi$, dùng @prop:sql-pi và @prop:sql-inside. Archimedes tìm ra $\pi < 3\frac17$ từ $q_{96}$. Kiểm tra rằng $q_{96} < 3\frac17$.
:::

::: exercise exr:sql-cesaro {level=4}
Cho $a_n \to 0$ và $m_n = \frac{a_1 + a_2 + \dots + a_n}{n}$. Chứng minh rằng $m_n \to 0$. Sau đó chỉ ra rằng $a_n \to L$ cho $m_n \to L$, và đưa ra một ví dụ trong đó $m_n$ có giới hạn nhưng $a_n$ không có.
:::

::: exercise exr:sql-sine-button {level=4}
Bấm nút sin hết lần này đến lần khác: $x_{n+1} = \sin x_n$, với $x_0$ bất kỳ. Chứng minh rằng $x_n \to 0$. Dùng $0 < \sin x < x$ với $0 < x \le 1$, điều này suy ra từ @thm:nfo-sinc. Bắt đầu từ $x_0 = 1$, các số hạng là $x_{10} = 0.463$ và $x_{100} = 0.169$. So sánh tốc độ này với nút cÃ´sin của @prop:sql-cos, và giải thích sự khác biệt từ các chứng minh.
:::

## Cùng thảo luận

1. Một người bạn nói: “$0.999\ldots$ không bao giờ đạt tới 1, nó chỉ càng lúc càng gần hơn.” Dùng định nghĩa giới hạn và dãy $1 - 10^{-n}$ để giải thích số thập phân $0.999\ldots$ có nghĩa là gì và vì sao nó bằng 1.
2. Một triệu số hạng đầu của một dãy có đủ để biết giới hạn của nó không? Thảo luận về @pit:sql-table và bậc thang tăng trưởng.
3. Vì sao định nghĩa giới hạn nói “với mọi $\varepsilon$” trước và “có một $N$” sau? Định nghĩa sẽ có nghĩa gì nếu đổi thứ tự: “có một $N$ sao cho với mọi $\varepsilon$”?

Dự án: Dùng bảng tính để so sánh bốn cách tính $\sqrt{10}$: công thức Heron từ $x_0 = 3$, công thức $x_{n+1} = \frac{10}{x_n}$, công thức $x_{n+1} = \frac{x_n + 10}{x_n + 1}$, và phép chia đôi đoạn $[3, 4]$. Với mỗi cách, ghi lại số chữ số thập phân đúng sau 1, 2, 5 và 10 bước. Vẽ hình mạng nhện của các công thức truy hồi, và giải thích từ các hình vẽ công thức nào hội tụ, công thức nào không, và vì sao công thức Heron nhanh nhất.

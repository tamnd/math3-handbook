---
title: Bài tập
source: content/S18-exponentials-and-logarithms/07-logarithms/exercises.md
source_hash: "a73589ee"
translator: agent
reviewed_by: ""
---

::: exercise exr:logd-compute {level=1}
Tính từ định nghĩa: $\log_2 64$, $\log_5 \frac{1}{125}$, $\log 10^7$, $\log_4 2$, $\log_9 27$ và $\log_{1/2} 16$.
:::

::: exercise exr:logd-forms {level=1}
Viết mỗi dạng lũy thừa dưới dạng lôgarit, và mỗi dạng lôgarit dưới dạng lũy thừa: $7^2 = 49$, $2^{-5} = \frac{1}{32}$, $100^{1/2} = 10$, $\log_3 243 = 5$, $\log 0.1 = -1$ và $\ln 1 = 0$.
:::

::: exercise exr:logd-solve {level=1}
Giải mỗi phương trình: $\log_3 x = 5$, $\log_x 81 = 4$, $\log_2 (x + 1) = 3$, $\log_6 (2x) = 0$ và $2^x = 7$.
:::

::: exercise exr:logd-search {level=1}
Dùng máy tính bỏ túi và phép dò của @sec:logd-question để tìm nghiệm của $3^x = 20$ đến hai chữ số thập phân. So sánh với giá trị của $\frac{\log 20}{\log 3}$ trên máy tính. Chương 8 chứng minh rằng thương này bằng $\log_3 20$.
:::

::: exercise exr:logd-digits {level=1}
Cho $\log 2 \approx 0.30103$, $\log 5 \approx 0.69897$ và $\log 7 \approx 0.84510$, tìm số chữ số của $2^{64}$, $5^{100}$ và $7^{20}$. Hãy làm theo mẫu của @ex:logd-power-digits.
:::

::: exercise exr:logd-domain {level=1}
Cho biết tập xác định và tiệm cận đứng của $y = \log_2 (x + 4)$, $y = \log (5 - x)$ và $y = \ln (2x - 6)$.
:::

::: exercise exr:logd-bounds {level=2}
Chứng minh rằng $2 < \log_3 10 < 2.1$. Dùng $3^2 < 10$ và $3^{21} = 10\,460\,353\,203$ cùng với @prop:logd-estimate.
:::

::: exercise exr:logd-compare-logs {level=2}
Không dùng máy tính, hãy sắp xếp các số $\log_2 10$, $\log_3 25$ và $3$ theo thứ tự. Rồi sắp xếp $\log_2 3$, $\log_3 2$ và $1$ theo thứ tự.
:::

::: exercise exr:logd-irrational-log2 {level=2}
Chứng minh rằng $\log 2$ không phải là một phân số. Hãy làm theo chứng minh của @prop:logd-irrational.
:::

::: exercise exr:logd-irrational-more {level=2}
Chứng minh rằng $\log_2 5$ và $\log_3 2$ không phải là phân số. $\log_4 8$ có phải là một phân số không?
:::

::: exercise exr:logd-slope-three {level=2}
Dùng @prop:logd-slope với $b = 3$ và $k = 10$. Tính $h$, và cho một khoảng chứa hệ số góc của dây cung của $y = 3^x$ từ $(0, 1)$ đến $(h, 3^h)$. Kiểm tra bằng máy tính bỏ túi. Hệ số góc của $y = 10^x$ tại $(0, 1)$ là bao nhiêu?
:::

::: exercise exr:logd-inverse {level=2}
Cho $f(x) = 3 \cdot 2^x - 1$. Cho biết tập giá trị của $f$. Tìm hàm số ngược $f^{-1}$, cùng với tập xác định của nó, và kiểm tra rằng $f\left(f^{-1}(y)\right) = y$.
:::

::: exercise exr:logd-bacteria {level=2}
Một đám vi khuẩn nuôi cấy tăng gấp đôi mỗi 20 phút. Sau bao nhiêu phút nó lớn gấp 1000 lần? Viết câu trả lời bằng một lôgarit. Dùng $2^9 < 1000 < 2^{10}$ để kẹp nó giữa hai số phút nguyên.
:::

::: exercise exr:logd-first-digit {level=3}
Cho $n \ge 1$ là một số tự nhiên, và cho $f$ là phần sau dấu thập phân của $\log n$, sao cho $\log n = k + f$ với $k$ nguyên và $0 \le f < 1$. Chứng minh rằng chữ số đầu tiên của $n$ là chữ số $d$ với $\log d \le f < \log (d + 1)$. Dùng điều này và $\log 2^{100} = 30.103$ để tìm chữ số đầu tiên của $2^{100}$.
:::

::: exercise exr:logd-not-power {level=3}
Cho $n \ge 2$ là một số tự nhiên. Chứng minh rằng $\log_2 n$ là một phân số chỉ khi $n$ là một lũy thừa của 2.
:::

::: exercise exr:logd-slower {level=3}
Chứng minh rằng $\log_2 x < x$ với mọi $x > 0$. Trước hết hãy chứng tỏ $2^x > x$ với mọi số thực $x$, bằng bất đẳng thức Bernoulli cho phần nguyên của $x$.
:::

## Cùng trao đổi

1. Một người bạn nói: “Lôgarit là một lũy thừa.” Điều này có đúng không? Hãy giải thích sự khác nhau giữa một lũy thừa và một số mũ bằng ví dụ $\log_2 8 = 3$.
2. Vì sao máy tính bỏ túi có một nút cho $\log$ và một nút cho $\ln$, nhưng không có nút cho mọi cơ số? Bạn sẽ làm gì để tìm $\log_7 100$ khi không có nút cho cơ số 7?
3. Động đất, độ to của âm thanh và độ axit của nước được đo trên các thang lôgarit thập phân. Hãy tìm hiểu một trong các thang đó, và giải thích một bước bằng 1 trên thang đó có nghĩa là gì.
4. Dự án: liệt kê các cặp $(p, q)$ với $q \le 60$ sao cho $3^q$ và $2^p$ gần nhau. Những phân số $\frac{p}{q}$ nào gần $\log_2 3$ nhất? Hãy giải thích vì sao âm nhạc dùng 12 nốt, và vì sao một số lý thuyết âm nhạc chia quãng tám thành 53 bước.

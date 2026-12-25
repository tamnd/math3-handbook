---
title: "Sàng lớn"
source: content/T3-analytic-number-theory/10-large-sieve/index.md
source_hash: "79a97d45"
translator: agent
reviewed_by: ""
---

Hãy lấy một tổng với 100 số hạng, $S(\alpha) = \sum_{n \le 100} a_n \, e(n\alpha)$, trong đó $e(x) = e^{2\pi i x}$. @fig:anls-opening cho thấy giá trị tuyệt đối của nó với $a_n = \Lambda(n)$. Các đỉnh nằm tại những phân số có mẫu số nhỏ, và ta đã đánh dấu 32 điểm $\frac aq$ với $q \le 10$ và $\gcd(a, q) = 1$.

::: figure fig:anls-opening {fig=t3-anls-opening width=0.98}
Giá trị tuyệt đối của $\sum_{n \le 100} \Lambda(n) e(n\alpha)$ với $0 \le \alpha \le 1$. Các chấm đánh dấu 32 phân số có mẫu số không vượt quá 10. Số ghi ở một đỉnh là phân số của đỉnh đó.
:::

Tại một điểm, một tổng với $N$ số hạng có thể lớn bằng cận tầm thường. Chương này hỏi tổng có thể lớn tới đâu tại nhiều điểm cùng một lúc. Câu trả lời là một bất đẳng thức duy nhất. Các hệ số $a_n$ là tùy ý, và chỉ khoảng cách giữa các điểm mới có vai trò. Từ bất đẳng thức này, ta chặn số các số nguyên tố trong một khoảng ngắn và số các số nguyên tố sinh đôi. Bất đẳng thức này cũng kiểm soát cùng một lúc mọi đặc trưng nguyên thủy theo mọi môđun $q \le Q$.

## Mục tiêu

Sau chương này bạn có thể:

- chứng minh bất đẳng thức sàng lớn với hằng số $N + \frac1\delta$, và chuyển một cận từ một ma trận sang ma trận chuyển vị của nó;
- biến bất đẳng thức này thành một cái sàng, và chặn số các số nguyên tố trong một khoảng và số các số nguyên tố sinh đôi;
- phát biểu và chứng minh bất đẳng thức cho các đặc trưng, và dạng song tuyến tính của nó với một giá trị lớn nhất;
- tìm trung bình bình phương của một đa thức Dirichlet và của $\zeta(\frac12 + it)$, và tính hằng số tốt nhất cho các điểm đã cho.

## Kiến thức cần có

Từ Chương 1, ta dùng định lý về các giá trị trung bình (@thm:ands-mean-value) và công thức Mertens thứ hai (@thm:ands-mertens). Chương 2 cho một tổng hữu hạn cho $\zeta(s)$ (@lem:anzf-approximation), và Chương 4 cho các đặc trưng và các tổng Gauss (@thm:anch-gauss-sum). Mục 10.3 cần giá trị lớn nhất của một dạng toàn phương (@prop:rayleigh-quotient-extremum) và chuỗi cho hàm côtang (@prop:ent-cotangent). Mục 10.4 cần định lý phần dư Trung Hoa (@thm:zn-crt-map).

Như trước đây, $\lVert x \rVert$ là khoảng cách từ số thực $x$ tới số nguyên gần nhất. Một tổng $\sum^*_{a \bmod q}$ chạy trên các lớp modulo $q$ nguyên tố cùng nhau với $q$, và $\sum^*_{\chi \bmod q}$ chạy trên các đặc trưng nguyên thủy modulo $q$.

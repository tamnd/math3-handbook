---
title: "Bài toán Sturm-Liouville"
source: content/N12-spectral-theory/02-self-adjointness/09-sadj-n4-link.md
source_hash: "e47b607d"
translator: agent
reviewed_by: ""
---

## Các bài toán chính quy như các toán tử tự liên hợp {#sec:sadj-link-n4 link=N4}

Mục tùy chọn này nối chương này với Chương 8 của N4, nơi các bài toán Sturm-Liouville được giải bằng các hàm Green. Phần còn lại của cuốn sách không phụ thuộc vào nó.

Một [[regular-sturm-liouville-problem|bài toán Sturm-Liouville chính quy]] (@def:strm-regular) hỏi các $\lambda$ và $y \ne 0$ với $-(p y')' + q y = \lambda w y$ trên $[a, b]$ và các điều kiện tách rời @eq:strm-conditions của @def:strm-problem. Ta lấy $p = w = 1$; trong trường hợp tổng quát, không gian là $L^2([a, b], w \, dx)$. Cả hai đầu mút là chính quy, nên ở trường hợp đường tròn giới hạn. Như trong @sec:sadj-extensions, toán tử cực tiểu $\tau$ trên $C_c^\infty(a, b)$ có các chỉ số $(2, 2)$ và toán tử liên hợp là $\tau$ trên $H^2(a, b)$. Đồng nhất thức Lagrange của N4 (@prop:strm-lagrange) là dạng biên @eq:sadj-boundary-form-interval với một thế.

Điều kiện tại $b$ nói rằng $(y(b), y'(b))$ là một bội của vectơ thực $(\sin\beta, \cos\beta)$, nên dạng biên triệt tiêu tại $b$, và theo cùng cách tại $a$. Vậy mọi bài toán của Chương 8 của N4 là một mở rộng tự liên hợp, và @thm:strm-real-orthogonal suy ra từ @prop:sadj-resolvent-bound. Trên $[0, 1]$, các góc cho các điều kiện của @sec:sadj-extensions:

1. Dirichlet: $\alpha = 0$ và $\beta = \pi$.
2. Neumann: $\alpha = \beta = \frac{\pi}{2}$.
3. Robin, $u'(0) = h u(0)$ và $u'(1) = -h u(1)$: $\cot\alpha = h$ và $\cot\beta = -h$.

Các điều kiện ghép, như điều kiện tuần hoàn, cũng là tự liên hợp, nhưng N4 không xét chúng. Hàm Green của N4 (@prop:strm-green-compact) là nhân của giải thức $R(z)$, và Chương 4 chứng minh lại khai triển @thm:strm-expansion từ tính compact của $R(z)$. Định lý luân phiên Weyl là bước đi tới [[sturm-liouville-problem|các bài toán kỳ dị]].

::: check chk:sadj-link-n4
1. Các góc $\alpha$ và $\beta$ nào cho các điều kiện $u(0) = 0$ và $u'(1) = 0$ trên $[0, 1]$?
2. Vì sao đầu mút $b$ của một bài toán chính quy ở trường hợp đường tròn giới hạn?
:::

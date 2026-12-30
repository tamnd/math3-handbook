---
title: Tóm tắt
source: content/S23-vectors-and-complex-numbers/11-every-polynomial/summary.md
source_hash: "0b68c6c3"
translator: agent
reviewed_by: ""
---

1. Một đa thức bậc $n$ có dạng $a_n z^n + \dots + a_1 z + a_0$ với $a_n \ne 0$. Các hệ số và các nghiệm của nó có thể là số phức.
2. Định lý về nghiệm và nhân tử: $p(c) = 0$ khi và chỉ khi $p(z) = (z - c)\,q(z)$, với $q$ có bậc $n - 1$. Nghiệm $c$ cho nhân tử $z - c$.
3. Một đa thức bậc $n \ge 1$ có nhiều nhất $n$ nghiệm phân biệt.
4. Định lý cơ bản của đại số: mọi đa thức bậc $n \ge 1$ với hệ số phức đều có một nghiệm phức.
5. Do đó $p(z) = a_n(z - z_1) \cdots (z - z_n)$, và $p$ có đúng $n$ nghiệm, đếm theo bội. Môđun $|p(z)|$ bằng $|a_n|$ nhân với tích các khoảng cách từ $z$ đến các nghiệm.
6. Nếu các hệ số là số thực thì số liên hợp của một nghiệm cũng là nghiệm. Một đa thức thực là tích của các nhân tử thực bậc $1$ và bậc $2$, và một đa thức thực bậc lẻ có một nghiệm thực.
7. Ảnh của đường tròn $|z| = r$ qua $p$ quấn $n$ lần quanh $0$ khi $r$ lớn. Nếu $a_0 \ne 0$, nó quấn $0$ lần quanh $0$ khi $r$ nhỏ. Số vòng quấn chỉ có thể thay đổi ở chỗ ảnh đi qua $0$, tức là tại một nghiệm.
8. Chứng minh bằng số vòng quấn cần một acgumen liên tục và một khoảng cách nhỏ nhất dương, và các tập sau sẽ chứng minh những điều này.
9. Hệ thức Vieta: tổng các nghiệm bằng $-\frac{a_{n - 1}}{a_n}$, tích bằng $(-1)^n\frac{a_0}{a_n}$, và tổng các tích của $k$ nghiệm bằng $(-1)^k\frac{a_{n - k}}{a_n}$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\overline{c}$ | số liên hợp của một nghiệm $c$; khi các hệ số là số thực, nó cũng là một nghiệm | @sec:fundamental-theorem |

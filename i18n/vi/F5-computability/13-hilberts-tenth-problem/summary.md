---
title: "Tóm tắt"
source: content/F5-computability/13-hilberts-tenth-problem/summary.md
source_hash: "668470c1"
translator: agent
reviewed_by: ""
---

- Một tập Diophantus là tập các tham số mà với chúng một phương trình đa thức với hệ số nguyên có nghiệm trong $\mathbb{N}$. Các tập như vậy đóng dưới $\vee$, $\wedge$ và $\exists$ (@def:mrdp-diophantine, @prop:mrdp-closure, @fig:mrdp-examples).
- Các tập Diophantus là c.e., và định lý MRDP cho chiều ngược lại. Vậy bài toán thứ mười của Hilbert không có thuật toán, và có một phương trình phổ dụng cùng một đa thức cho các số nguyên tố (@thm:mrdp-ce, @thm:mrdp-mrdp, @thm:mrdp-tenth, @prop:mrdp-primes).
- Các nghiệm của $x^2 - (a^2 - 1) y^2 = 1$ là các dãy Pell. Các đồng dư thức của chúng và bổ đề bước xuống khôi phục một chỉ số từ các số dư (@def:mrdp-pell-sequence, @thm:mrdp-pell-solutions, @prop:mrdp-congruences, @prop:mrdp-step-down).
- $y = y_k(a)$ và $m = n^k$ là Diophantus, và các hệ số nhị thức, giai thừa, tích và $\preceq$ cũng vậy (@thm:mrdp-exponential, @prop:mrdp-binomial).
- Định lý phần dư Trung Hoa gói một $\forall$ bị chặn vào một số duy nhất (@thm:mrdp-bounded, @cor:mrdp-bounded).
- Hai chứng minh của định lý MRDP: bằng quy nạp theo các công thức bị chặn, và bằng các chữ số của một lần chạy máy thanh ghi (@prop:mrdp-register, @alg:mrdp-arithmetize).

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $x_n(a)$, $y_n(a)$ | các dãy Pell, $x_n + y_n \sqrt{a^2 - 1} = (a + \sqrt{a^2 - 1})^n$ | @sec:mrdp-pell |
| $a \preceq b$ | mỗi chữ số nhị phân $1$ của $a$ là một chữ số $1$ của $b$ | @sec:mrdp-exponential |

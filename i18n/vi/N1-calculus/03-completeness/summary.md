---
title: Tóm tắt
source: content/N1-calculus/03-completeness/summary.md
source_hash: "7078b185"
translator: agent
reviewed_by: ""
---

- Một dãy đơn điệu hội tụ khi và chỉ khi nó bị chặn. Một dãy tăng và bị chặn trên dần tới cận trên đúng của các số hạng của nó (@thm:monotone-convergence), còn một dãy tăng không bị chặn trên thì dần tới $\infty$.
- Với hệ thức truy hồi $a_{n+1} = f(a_n)$, trước hết hãy chứng minh dãy bị chặn và đơn điệu, rồi tìm giới hạn từ $L = f(L)$. Riêng phương trình này không chứng minh được gì.
- Phép lặp Heron $x_{n+1} = \tfrac12 (x_n + c/x_n)$ giảm về $\sqrt{c}$ từ bước thứ hai trở đi, và mỗi bước bình phương sai số, sai khác một hệ số. Các số hạng của nó là số hữu tỉ, còn giới hạn thì không nhất thiết.
- $(1 + 1/n)^n$ tăng, $(1 + 1/n)^{n+1}$ giảm, và cả hai dần tới số Euler $e \approx 2.71828$ (@prop:e-limit-exists, @def:euler-number). Mỗi $n$ cho các cận $e_n < e < f_n$.
- Một dãy con giữ nguyên thứ tự và dùng mỗi số hạng một lần. Các dãy con của một dãy hội tụ có cùng giới hạn với dãy đó, nên hai dãy con có giới hạn khác nhau chứng tỏ dãy phân kỳ.
- Mọi dãy bị chặn đều có một dãy con hội tụ (@thm:bolzano-weierstrass), bằng cách chia đôi các khoảng hoặc bằng một dãy con đơn điệu tìm qua các đỉnh.
- Một dãy số thực hội tụ khi và chỉ khi nó là dãy Cauchy (@thm:cauchy-criterion). Tiêu chuẩn này không cần đến giới hạn. Các bước bị chặn bởi $C r^n$ với $r < 1$ cho một dãy Cauchy, nhưng các bước chỉ dần tới 0 thì không. Trong $\mathbb{Q}$, tiêu chuẩn không còn đúng.
- Giới hạn trên và giới hạn dưới là giới hạn của các cận trên đúng và các cận dưới đúng của các phần đuôi. Chúng là giới hạn lớn nhất và nhỏ nhất của các dãy con, và một dãy bị chặn hội tụ khi và chỉ khi chúng bằng nhau.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $e$ | số Euler, giới hạn của $(1 + 1/n)^n$, xấp xỉ 2.71828 | @sec:cpl-number-e |
| $\limsup a_n$ | giới hạn trên của một dãy, giới hạn của các cận trên đúng của các phần đuôi | @sec:cpl-limsup |
| $\liminf a_n$ | giới hạn dưới của một dãy, giới hạn của các cận dưới đúng của các phần đuôi | @sec:cpl-limsup |

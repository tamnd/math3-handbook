---
title: Tóm tắt
source: content/N1-calculus/01-real-numbers/summary.md
source_hash: "d89c1a04"
translator: agent
reviewed_by: ""
---

- Các số hữu tỉ có lỗ hổng: tập các số hữu tỉ dương có bình phương nhỏ hơn 2 không có cận trên nhỏ nhất trong $\mathbb{Q}$ (@prop:reals-rationals-gap).
- Một trường sắp thứ tự tuân theo mười một tiên đề cho $+$, $\cdot$ và $<$. Mọi quy tắc về bất đẳng thức đều suy ra từ chúng. Giá trị tuyệt đối $\lvert x \rvert$ cho khoảng cách $\lvert x - y \rvert$, và $\lvert x - c \rvert < r$ nghĩa là $c - r < x < c + r$.
- Bất đẳng thức tam giác $\lvert x + y \rvert \le \lvert x \rvert + \lvert y \rvert$ đúng trong mọi trường sắp thứ tự (@thm:reals-triangle).
- Cận trên đúng là cận trên nhỏ nhất. $\mathbb{R}$ là một trường sắp thứ tự đầy đủ: mỗi tập khác rỗng bị chặn trên đều có cận trên đúng. Một số $s$ là $\sup A$ khi nó là một cận trên và với mỗi $\varepsilon > 0$ có một phần tử của $A$ vượt qua $s - \varepsilon$ (@prop:reals-sup-approx).
- Tập các số tự nhiên không bị chặn trên, nên $1/n < \varepsilon$ khi $n$ đủ lớn (@thm:reals-archimedean). Mỗi số thực $x$ có phần nguyên $\lfloor x \rfloor$, và giữa hai số thực có một số hữu tỉ (@thm:reals-rationals-dense).
- Mỗi $x > 0$ có đúng một căn bậc $n$ dương (@thm:reals-nth-root). Phương pháp chia đôi trên các số hữu tỉ chính xác tính $\sqrt{2}$ đến bao nhiêu chữ số cũng được.
- Các khoảng đóng bị chặn lồng nhau có một điểm chung, và có đúng một điểm chung khi độ dài của chúng co về 0 (@prop:reals-nested-intervals). Khai triển thập phân là các khoảng lồng nhau có độ dài $10^{-k}$.
- $\mathbb{R}$ không đếm được (@thm:reals-uncountable), nên hầu hết các số thực là số vô tỉ.
- Lát cắt Dedekind hoặc dãy Cauchy dựng $\mathbb{R}$ từ $\mathbb{Q}$, và hai trường sắp thứ tự đầy đủ bất kỳ là như nhau, sai khác một phép đổi tên (@prop:reals-unique-field).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathbb{R}$ | trường các số thực | @sec:completeness-axiom |
| $\lvert x \rvert$ | giá trị tuyệt đối của một số thực | @sec:ordered-field |
| $\sup A$ | cận trên đúng của một tập, cận trên nhỏ nhất của nó | @sec:completeness-axiom |
| $\inf A$ | cận dưới đúng của một tập, cận dưới lớn nhất của nó | @sec:completeness-axiom |
| $\lfloor x \rfloor$ | phần nguyên của một số thực, số nguyên lớn nhất không vượt quá $x$ | @sec:archimedean |
| $\sqrt[n]{x}$ | căn bậc $n$ dương của một số thực dương | @sec:real-roots |
| $[a, b]$ | khoảng đóng từ $a$ đến $b$ | @sec:nested-intervals |
| $(a, b)$ | khoảng mở từ $a$ đến $b$ | @sec:nested-intervals |

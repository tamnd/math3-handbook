---
title: "Tóm tắt"
source: content/G25-incidence-geometry-and-buildings/05-finite-planes/summary.md
source_hash: "67b3a637"
translator: agent
reviewed_by: ""
---

- Ma trận liên thuộc $A$ của một mặt phẳng cấp $n$ thỏa $A A^{\mathsf T} = A^{\mathsf T} A = n I + J$ và $|\det A| = (n + 1) n^{n(n + 1)/2}$ (@prop:fnpl-matrix). Vậy một phép cộng tuyến có số điểm bất động bằng số đường thẳng được cố định (@cor:fnpl-orbits). Một phép đối cực của một mặt phẳng cấp $n$ có $n + 1$ điểm tuyệt đối nếu $n$ không phải là một số chính phương (@thm:fnpl-absolute).
- Nếu $n \equiv 1$ hoặc $2 \pmod 4$ và tồn tại một mặt phẳng cấp $n$, thì $n$ là tổng hai bình phương (@thm:fnpl-bruck-ryser). Chứng minh chỉ dùng @lem:fnpl-four-squares và @lem:fnpl-two-squares. Định lý loại trừ $6, 14, 21, 22, 30, 33, 38$ đến $40$ (@cor:fnpl-excluded).
- Một cung có nhiều nhất $n + 1$ điểm nếu $n$ lẻ và nhiều nhất $n + 2$ điểm nếu $n$ chẵn (@prop:fnpl-arc-bound). Với $n$ chẵn, mọi tiếp tuyến của một oval cùng đi qua một điểm, là hạch, và một oval cùng với hạch của nó là một siêu oval (@thm:fnpl-nucleus). Mỗi cônic của $\mathbf{P}^2(\mathbb{F}_q)$ là một oval (@prop:fnpl-conic-oval).
- Với $q$ lẻ, mỗi oval của $\mathbf{P}^2(\mathbb{F}_q)$ là một cônic (@thm:fnpl-segre). Chứng minh dùng @lem:fnpl-wilson và @lem:fnpl-tangents của Segre. Với $q \ge 8$ chẵn, có các oval không phải là cônic (@prop:fnpl-pointed-conic).
- Mỗi $\mathbf{P}^d(\mathbb{F}_q)$ có một chu trình Singer, một phép cộng tuyến chuyển mọi điểm theo một chu trình (@thm:fnpl-singer). Các mặt phẳng cyclic cấp $n$ tương ứng với các tập hiệu phẳng modulo $n^2 + n + 1$ (@prop:fnpl-cyclic-plane).
- Nếu $p$ chia hết $n$, thì với mỗi tập hiệu phẳng $D$ cấp $n$, $p D$ là một bản tịnh tiến của $D$ (@thm:fnpl-multiplier). Vậy không có mặt phẳng cyclic nào cấp $10$ (@cor:fnpl-cyclic-ten), và cũng không có mặt phẳng cyclic nào cấp $12$ hoặc $15$.
- Nếu $p$ chia hết $n$ đúng một lần, mã $C_p(\Pi)$ có số chiều $(n^2 + n + 2)/2$ (@thm:fnpl-code). Các từ nhỏ nhất của mã này là các bội của các đường thẳng. Với $p = 2$, một từ có trọng số $n + 2$ với $\sigma(c) = 0$ là một siêu oval (@thm:fnpl-weight).
- Mã nhị phân của một mặt phẳng cấp $10$ có số chiều $56$, và các trọng số của mã này bằng $0$ hoặc $3$ modulo $4$ (@cor:fnpl-ten-code). Một cuộc tìm kiếm bằng máy tính trên các từ có trọng số $12$, $15$, $16$ và $19$ cho thấy không tồn tại mặt phẳng nào cấp $10$ (@thm:fnpl-ten). Định lý này chỉ được phát biểu ở đây, không chứng minh.
- Các mặt phẳng cấp $2$, $3$ và $4$ là duy nhất (@thm:fnpl-small). Với các cấp $5$, $7$ và $8$, điều này cũng đã được biết, và có bốn mặt phẳng cấp $9$. Câu hỏi liệu mỗi mặt phẳng hữu hạn có cấp là một lũy thừa của số nguyên tố hay không còn mở tính đến ngày 2026-12-31.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $A$ | ma trận liên thuộc, với một hàng cho mỗi đường thẳng và một cột cho mỗi điểm | @sec:fnpl-matrix |
| $v$ | số $n^2 + n + 1$ các điểm của một mặt phẳng cấp $n$ | @sec:fnpl-matrix |
| $J$ | ma trận $v \times v$ có mọi phần tử bằng $1$ | @sec:fnpl-matrix |
| $\mathbf{1}$ | vectơ cột có mọi phần tử bằng $1$ | @sec:fnpl-matrix |
| $\pi$ | một phép đối cực của một mặt phẳng | @sec:fnpl-matrix |
| $C_0$ | cônic $y^2 = x z$ của $\mathbf{P}^2(\mathbb{F}_q)$ | @sec:fnpl-ovals |
| $D + j$ | bản tịnh tiến của một tập $D$ gồm các số nguyên modulo $v$ | @sec:fnpl-singer |
| $p D$ | tập các phần tử $p d$ modulo $v$ với $d \in D$ | @sec:fnpl-singer |
| $T(x)$ | tổng $1 + x + \dots + x^{v - 1}$ trong $\mathbb{Z}[x]/(x^v - 1)$ | @sec:fnpl-singer |
| $C_p(\Pi)$ | mã của mặt phẳng $\Pi$ trên $\mathbb{F}_p$ | @sec:fnpl-code |
| $\chi_L$ | từ của một đường thẳng $L$, là hàng của $L$ trong $A$ | @sec:fnpl-code |
| $\mathrm{wt}(c)$ | trọng số của một từ, là số tọa độ khác $0$ của từ đó | @sec:fnpl-code |
| $\sigma(c)$ | tổng $\sum_L a_L$ với một từ $c = \sum_L a_L \chi_L$ | @sec:fnpl-code |
| $\hat C$ | mã mở rộng, sinh bởi các từ $(\chi_L, 1)$ | @sec:fnpl-code |
| $w_k$ | số từ có trọng số $k$ trong mã của một mặt phẳng cấp $10$ | @sec:fnpl-ten |

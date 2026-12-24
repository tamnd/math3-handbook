---
title: Tóm tắt
source: content/T1-elementary-number-theory/08-pell/summary.md
source_hash: "7d0ea268"
translator: agent
reviewed_by: ""
---

- Phương trình Pell là $x^2 - d y^2 = 1$ với $d$ dương không chính phương (@def:pell-equation). Các nghiệm của nó là các số $x + y\sqrt d$ có chuẩn 1 trong $\mathbb{Z}[\sqrt d]$, và phép hợp thành của Brahmagupta nhân chúng với nhau (@prop:pell-composition).
- Mọi nghiệm dương của $x^2 - d y^2 = \pm 1$ là một phân số hội tụ của $\sqrt d$, và $p_n^2 - d q_n^2 = (-1)^{n+1} Q_{n+1}$ (@lem:pell-norm-q). Các nghiệm là các phân số hội tụ $p_{jk-1}/q_{jk-1}$ ở cuối các chu kỳ (@thm:pell-from-cf), nên nghiệm luôn tồn tại (@thm:pell-existence).
- Nghiệm cơ bản $\varepsilon = x_1 + y_1\sqrt d$ là nghiệm nhỏ nhất (@def:pell-fundamental). Mọi nghiệm đều là $\pm\varepsilon^n$ (@thm:pell-all-solutions), và $u_{n+1} = 2x_1 u_n - u_{n-1}$ (@prop:pell-recurrence).
- Phương pháp chakravala hợp thành bộ ba hiện tại $a^2 - d b^2 = k$ với $m^2 - d$ rồi chia cho $k^2$ (@prop:pell-chakravala, @alg:pell-chakravala). Nó đến nghiệm cơ bản với ít bước hơn liên phân số.
- Phương trình âm $x^2 - d y^2 = -1$ giải được khi và chỉ khi chu kỳ của $\sqrt d$ lẻ, và khi đó bình phương của nghiệm nhỏ nhất của nó bằng $\varepsilon$ (@thm:pell-negative). Các nghiệm của $x^2 - d y^2 = N$ chia thành hữu hạn lớp, mỗi lớp có một đại diện trong một cửa sổ bị chặn (@prop:pell-general-classes).
- Bài toán đàn gia súc dẫn đến $h^2 - 410286423278424\, t^2 = 1$, mà nghiệm nhỏ nhất của nó cho một đáp số có 206545 chữ số.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathbb{Z}[\sqrt d]$ | vành các số $x + y \sqrt{d}$ với $x$ và $y$ nguyên | @sec:pell-composition |
| $N(x + y\sqrt d)$ | chuẩn $x^2 - d y^2$ của $x + y\sqrt{d}$ | @sec:pell-composition |
| $x_1 + y_1\sqrt d$ | nghiệm cơ bản của $x^2 - d y^2 = 1$, cũng viết là $\varepsilon$ | @sec:pell-all |

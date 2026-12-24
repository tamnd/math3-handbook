---
title: "Tóm tắt"
source: content/N11-elliptic-equations/02-sobolev-embeddings/summary.md
source_hash: "a26967df"
translator: agent
reviewed_by: ""
---

- Phép thay đổi tỉ lệ chỉ cho phép $\lVert u \rVert_{L^q} \le C \lVert \nabla u \rVert_{L^p}$ trên $\mathbb{R}^n$ khi $p < n$ và $\frac1q = \frac1p - \frac1n$ (@prop:esm-scaling). Số $q$ này là số mũ Sobolev $p^* = \frac{np}{n-p}$. Trong không gian ba chiều, $2^* = 6$.
- Một vật có các hình chiếu nhỏ thì có thể tích nhỏ: $|E|^{n-1} \le \prod_i |E_i|$ (@lem:esm-loomis-whitney).
- Với $1 \le p < n$, gradient trong $L^p$ chặn $u$ trong $L^{p^*}(\mathbb{R}^n)$ (@thm:esm-sobolev). Trường hợp $p = 1$ dùng các tích phân dọc theo các đường thẳng, còn trường hợp $p > 1$ dùng trường hợp đó cho một lũy thừa của $|u|$.
- Một hàm trừ đi trung bình của nó trên một tập lồi không vượt quá một hằng số nhân với thế vị Riesz của $|\nabla u|$ (@lem:esm-riesz-potential). Khi $p > n$, điều này cho tính liên tục Hölder với số mũ $1 - \frac np$ (@thm:esm-morrey).
- Trên một miền Lipschitz, số $k - \frac np$ quyết định: dưới $0$, ta được $L^q$ với $\frac1q \ge \frac1p - \frac kn$; tại $0$, mọi $q$ hữu hạn; trên $0$, một không gian $C^{m,\gamma}(\bar U)$ (@thm:esm-embedding).
- Phép nhúng vào $L^q(U)$ là compact khi $q < p^*$ (@thm:esm-rellich-kondrachov). Tập trung, tịnh tiến ra vô cực và dao động là những cách mất tính compact (@ex:esm-lost).
- Trên một miền Lipschitz liên thông, $\lVert u - u_U \rVert_{L^p} \le C \lVert \nabla u \rVert_{L^p}$ (@thm:esm-poincare-wirtinger). Trên các hình cầu, hằng số là $C r$ (@cor:esm-sobolev-poincare). Một hành lang hẹp làm cho nó lớn (@ex:esm-dumbbell). Với một hàm bằng $0$ trên một tập lớn thì không cần trừ trung bình (@prop:esm-zero-set).
- Khi $p = n$, hàm $\exp(c |u|^{n/(n-1)})$ khả tích (@thm:esm-trudinger).
- Hằng số tốt nhất khi $n = 3$ và $p = 2$ là $0.42726$, với hàm cực trị $(1 + |x|^2)^{-1/2}$ (@ex:esm-extremal). Khi $p = 1$, bất đẳng thức Sobolev là một bất đẳng thức đẳng chu (@prop:esm-isoperimetric).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $p^*$ | số mũ Sobolev $np/(n - p)$ của $p < n$ | @sec:esm-opening |
| $K_{n,p}$ | hằng số trong bất đẳng thức Sobolev của chương này | @sec:esm-sobolev |
| $I_1 f$ | thế vị Riesz cấp 1 của $f$ | @sec:esm-morrey |
| $[u]_\gamma$ | nửa chuẩn Hölder của $u$ với số mũ $\gamma$ | @sec:esm-morrey |
| $C^{m,\gamma}(\bar U)$ | các hàm có đạo hàm tới cấp $m$, với các đạo hàm cấp $m$ liên tục Hölder | @sec:esm-morrey |
| $u_E$ | trung bình của $u$ trên tập $E$ | @sec:esm-morrey |
| $S_n$ | hằng số tốt nhất trong bất đẳng thức Sobolev khi $p = 2$ | @sec:esm-best-constant |

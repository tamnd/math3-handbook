---
title: Tóm tắt
source: content/D1-discrete-mathematics/05-inclusion-exclusion/summary.md
source_hash: "12e724bc"
translator: agent
reviewed_by: ""
---

- Với hai tập, $\lvert A \cup B \rvert = \lvert A \rvert + \lvert B \rvert - \lvert A \cap B \rvert$ (@prop:ie-two-sets), còn với ba tập thì cần thêm cả giao của ba tập (@prop:ie-three-sets). Các giao phải được tính cẩn thận: các bội chung của 4 và 6 là các bội của 12.
- Nguyên lý bao hàm và loại trừ đếm các phần tử không có tính chất nào trong $n$ tính chất bằng $\sum_J (-1)^{\lvert J \rvert} \lvert A_J \rvert$ (@thm:inclusion-exclusion). Chứng minh đếm từng phần tử: một phần tử có $m \ge 1$ tính chất đóng góp $(1 - 1)^m = 0$. Khi $\lvert A_J \rvert$ chỉ phụ thuộc vào $\lvert J \rvert$, tổng có $n + 1$ số hạng (@cor:ie-symmetric).
- Số hoán vị không điểm bất động của $[n]$, tức là các hoán vị không có điểm bất động nào (@def:derangement), là $D_n = n! \sum_{k=0}^{n} (-1)^k / k!$ (@thm:derangement-count), và $D_n = n D_{n-1} + (-1)^n$. Có đúng $\binom{n}{k} D_{n-k}$ hoán vị có $k$ điểm bất động. Trong mục Liên kết tới N1, $D_n / n!$ dần tới $1/e$.
- Số toàn ánh từ một tập $n$ phần tử lên một tập $k$ phần tử là $\operatorname{Sur}(n, k) = \sum_j (-1)^j \binom{k}{j} (k-j)^n$ (@def:surjection-count, @thm:surjection-count), và $\operatorname{Sur}(n, k) = k! \, S(n, k)$, trong đó $S(n, k)$ đếm các phân hoạch thành $k$ khối khác rỗng (@prop:ie-stirling-formula).
- Hàm phi Euler $\varphi(n)$ đếm các $m \in [n]$ với $\gcd(m, n) = 1$ (@def:euler-phi), và $\varphi(n) = n \prod_{p \mid n} (1 - 1/p)$, với tích lấy theo các ước nguyên tố của $n$ (@thm:totient-formula). Một cái sàng tính $\varphi(m)$ cho mọi $m \le n$ cùng một lúc (@alg:totient-sieve).
- Nếu tổng đan dấu dừng sau số hạng $(-1)^t S_t$, nó là một cận trên khi $t$ chẵn và một cận dưới khi $t$ lẻ (@thm:bonferroni). Trường hợp $t = 1$ là cận hợp.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $D_n$ | số hoán vị không điểm bất động của $[n]$ | @sec:derangements |
| $\operatorname{Sur}(n, k)$ | số toàn ánh từ một tập $n$ phần tử lên một tập $k$ phần tử | @sec:surjections |

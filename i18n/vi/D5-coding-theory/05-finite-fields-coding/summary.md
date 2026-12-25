---
title: "Tóm tắt"
source: content/D5-coding-theory/05-finite-fields-coding/summary.md
source_hash: "2aeea2b0"
translator: agent
reviewed_by: ""
---

- Một đa thức bậc $m$ trên $\mathbb{F}_q$ là nguyên thủy khi lớp của $x$ sinh ra $\mathbb{F}_{q^m}^\times$. Có $\varphi(q^m - 1)/m$ đa thức như vậy. Thanh ghi của chúng có chu kỳ dài nhất, bằng $q^m - 1$.
- Khi có một phần tử sinh, tích là tổng của các lôgarit, và lôgarit Zech cho các tổng.
- Với $\gcd(n, q) = 1$, đa thức $x^n - 1$ có một nhân tử bất khả quy trên $\mathbb{F}_q$ ứng với mỗi lớp kề chia đường tròn của $q$ modulo $n$. Kích thước của lớp kề là bậc của nhân tử.
- Mỗi ánh xạ tuyến tính từ $\mathbb{F}_{q^m}$ vào $\mathbb{F}_q$ có dạng $x \mapsto \operatorname{Tr}(ax)$ với đúng một $a$.
- Phép biến đổi $V_j = v(\alpha^j)$ khả nghịch và biến tích chập thành tích. Với các từ trên $\mathbb{F}_q$, ta có $V_{qj} = V_j^q$.
- Trong thuật toán Euclid cho $a$ và $b$ với $\deg a \ge \deg b$, ta có $\deg t_i + \deg r_{i-1} = \deg a$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $Z(i)$ | lôgarit Zech của $i$ | @sec:ffc-primitive |
| $K_s$ | lớp kề chia đường tròn của $q$ modulo $n$ chứa $s$ | @sec:ffc-cyclotomic |
| $V_j$ | thành phần thứ $j$ của biến đổi Fourier $V$ của một từ $v$ trên một trường hữu hạn, $V_j = v(\alpha^j)$ | @sec:ffc-fourier |

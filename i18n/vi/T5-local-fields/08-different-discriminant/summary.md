---
title: "Tóm tắt"
source: content/T5-local-fields/08-different-discriminant/summary.md
source_hash: "9f9dced5"
translator: agent
reviewed_by: ""
---

- Iđêan sai phân $\mathfrak{D}_{L/K}$ là nghịch đảo của đối ngẫu của $\mathcal{O}_L$ đối với dạng vết. Nó là $\Pi^d\mathcal{O}_L$ với $d = d(L/K)$, và biệt thức $\mathfrak{d}_{L/K}$ sinh bởi $\pi^{fd}$ (@def:ldif-different, @prop:ldif-rules).
- Trong một tháp $K \subseteq L \subseteq M$, các số mũ thỏa mãn $d(M/K) = d(M/L) + e(M/L)\,d(L/K)$ (@prop:ldif-rules).
- Nếu $\mathcal{O}_L = \mathcal{O}_K[x]$ thì đạo hàm của đa thức tối tiểu của $x$, lấy tại $x$, sinh ra iđêan sai phân (@prop:ldif-derivative). Một mở rộng không phân nhánh khi và chỉ khi $d(L/K) = 0$ (@thm:ldif-unramified).
- Với một mở rộng Galois có mở rộng thặng dư tách được, $d(L/K)$ là tổng của các số $\lvert G_i \rvert - 1$ với $i \geq 0$. Đây là công thức Hilbert (@thm:ldif-hilbert). Theo cách đánh số trên, nó trở thành một tích phân (@cor:ldif-upper).
- Số mũ bằng $e - 1$ với một mở rộng phân nhánh hiền. Với một mở rộng phân nhánh hoang dã, nó nằm giữa $e$ và $e - 1 + v_L(e)$ (@thm:ldif-exponent). Các hệ số của một đa thức Eisenstein cho ngay số mũ này (@prop:ldif-eisenstein).
- Với một mở rộng các trường số, số mũ của iđêan sai phân tại mỗi iđêan nguyên tố bằng số mũ của mở rộng địa phương tương ứng. Do đó $\lvert d_E \rvert$ là một tích lấy theo các chỗ của $E$ (@thm:ldif-local-global).
- Với một số nguyên tố lẻ $p$, biệt thức của $\mathbb{Q}(\sqrt[p]m)$ chỉ phụ thuộc vào các ước nguyên tố của $m$ và vào $m$ modulo $p^2$ (@thm:ldif-pure).
- Chỉ có hữu hạn trường số có bậc $n$ và không phân nhánh bên ngoài một tập hữu hạn cho trước các số nguyên tố (@thm:ldif-finite). Với $\{2, 3\}$, có $7$ trường bậc hai và $9$ trường bậc ba (@ex:ldif-two-three).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{O}_L^\vee$ | đối ngẫu của $\mathcal{O}_L$ đối với dạng vết | @sec:ldif-different |
| $\mathfrak{D}_{L/K}$ | iđêan sai phân của một mở rộng $L/K$ | @sec:ldif-different |
| $\mathfrak{d}_{L/K}$ | biệt thức của một mở rộng $L/K$, một iđêan của $\mathcal{O}_K$ | @sec:ldif-different |
| $d(L/K)$ | số mũ của iđêan sai phân | @sec:ldif-different |
| $s_p$ | số mũ của $p$ trong $d_E$ | @sec:ldif-local-global |

## Các ví dụ chính

| Mở rộng | $e$ | $f$ | $d(L/K)$ |
| --- | --- | --- | --- |
| trường $\mathbb{Q}_2(\sqrt5)$ trên $\mathbb{Q}_2$ | $1$ | $2$ | $0$ |
| trường $\mathbb{Q}_2(\sqrt3)$ trên $\mathbb{Q}_2$ | $2$ | $1$ | $2$ |
| trường $\mathbb{Q}_2(\sqrt2)$ trên $\mathbb{Q}_2$ | $2$ | $1$ | $3$ |
| trường $\mathbb{Q}_p(\zeta_p)$ trên $\mathbb{Q}_p$ | $p - 1$ | $1$ | $p - 2$ |
| trường $\mathbb{Q}_2(\zeta_8)$ trên $\mathbb{Q}_2$ | $4$ | $1$ | $8$ |
| trường $\mathbb{Q}_3(\zeta_9)$ trên $\mathbb{Q}_3$ | $6$ | $1$ | $9$ |
| trường $\mathbb{Q}_3(\sqrt[3]2)$ trên $\mathbb{Q}_3$ | $3$ | $1$ | $3$ |
| trường $\mathbb{Q}_3(\sqrt[3]3)$ trên $\mathbb{Q}_3$ | $3$ | $1$ | $5$ |

---
title: "Tóm tắt"
source: content/D7-extremal-combinatorics/06-set-systems/summary.md
source_hash: "da87b109"
translator: agent
reviewed_by: ""
---

- Một họ Sperner trong $\mathcal{P}([n])$ thỏa mãn $\sum_F 1/\binom{n}{\lvert F \rvert} \le 1$ (@thm:sset-lym). Vậy nó có không quá $\binom{n}{\lfloor n/2 \rfloor}$ thành viên, và đẳng thức chỉ xảy ra với một tầng có kích thước lớn nhất (@thm:sset-sperner).
- Tập $\mathcal{P}([n])$ tách thành $\binom{n}{\lfloor n/2 \rfloor}$ xích đối xứng (@thm:sset-symmetric-chains). Xét các tổng của $n$ vectơ có độ dài ít nhất 1. Cùng phép quy nạp đó cho thấy số các tổng như vậy trong một hình cầu mở có đường kính 1 không vượt quá số xích này (@thm:sset-littlewood-offord).
- Với $n \ge 2k$, một họ giao nhau gồm các tập $k$ phần tử có không quá $\binom{n-1}{k-1}$ thành viên, và với $n > 2k$ chỉ các hình sao đạt được số này (@thm:sset-ekr). Chứng minh xét các cung trên một đường tròn.
- Khi không có phần tử chung, cận với $n > 2k$ là $\binom{n-1}{k-1} - \binom{n-k-1}{k-1} + 1$ (@thm:sset-hilton-milner). Chứng minh dùng các phép dịch (@def:sset-shift) và quy nạp theo $k$.
- Với các họ mà hai thành viên bất kỳ có ít nhất $t$ phần tử chung, câu trả lời là họ tốt nhất trong các họ $\mathcal{F}_r$ (@thm:sset-ahlswede-khachatrian, không chứng minh).
- Mọi $m \ge 1$ có đúng một biểu diễn thác $\binom{a_k}{k} + \dots + \binom{a_s}{s}$ (@prop:sset-cascade). Bóng của họ gồm $m$ tập đầu tiên có kích thước $k$ theo thứ tự colex có $\partial_k(m)$ tập (@prop:sset-first-sets), và không họ nào gồm $m$ tập có bóng nhỏ hơn (@thm:sset-kruskal-katona).
- Nếu $m = \binom{x}{k}$ với $x \ge k$ thực, thì bóng có ít nhất $\binom{x}{k-1}$ tập (@cor:sset-lovasz-form). Điều này cho một chứng minh thứ hai của cận đối với các họ giao nhau.
- Một họ các tập con của $[n]$ tách hoàn toàn một số tập ít nhất bằng số thành viên của nó. Nếu có nhiều hơn $\sum_{i<d} \binom{n}{i}$ thành viên, thì buộc phải có một tập $d$ phần tử bị tách hoàn toàn (@thm:sset-sauer-shelah).
- Một tập đỉnh khác rỗng $\mathcal{A}$ của hình lập phương có không quá $\frac{1}{2} \lvert \mathcal{A} \rvert \log_2 \lvert \mathcal{A} \rvert$ cạnh bên trong (@thm:sset-edge-isoperimetry). Các hình lập phương con đạt được cận này.
- Một vài phép toán trên các bit cho tập kế tiếp theo thứ tự colex (@alg:sset-colex).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $[n]$ | tập $\{1, 2, \dots, n\}$ | @sec:sset-opening |
| $\binom{[n]}{k}$ | họ tất cả các tập $k$ phần tử trong $[n]$ | @sec:sset-opening |
| $S_{ij}(\mathcal{F})$ | phép dịch của $\mathcal{F}$ thay $j$ bằng $i$ | @sec:sset-intersecting |
| $\partial \mathcal{F}$ | bóng của một họ các tập $k$ phần tử | @sec:sset-shadows |
| $\partial_k(m)$ | kích thước bóng của $m$ tập đầu tiên có kích thước $k$ | @sec:sset-shadows |
| $D_x(\mathcal{F})$ | phép dịch xuống của $\mathcal{F}$ tại $x$ | @sec:sset-traces |
| $e(\mathcal{A})$ | số cạnh của hình lập phương có cả hai đầu trong $\mathcal{A}$ | @sec:sset-traces |
| $N(\mathcal{A})$ | tập $\mathcal{A}$ cùng với mọi đỉnh kề của các thành viên của nó | @sec:sset-traces |

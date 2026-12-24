---
title: Tóm tắt
source: content/T1-elementary-number-theory/04-reciprocity/summary.md
source_hash: "31ad5a27"
translator: agent
reviewed_by: ""
---

- Với hai số nguyên tố lẻ phân biệt $p$ và $q$, $\left(\frac{p}{q}\right) \left(\frac{q}{p}\right) = (-1)^{\frac{p-1}{2} \cdot \frac{q-1}{2}}$ (@thm:rcp-reciprocity). Hai ký hiệu bằng nhau trừ khi $p \equiv q \equiv 3 \pmod 4$. Cùng với các luật bổ sung cho $-1$ và 2, luật này tính được mọi ký hiệu Legendre, và việc $a$ có là số chính phương modulo $p$ hay không chỉ phụ thuộc vào $p$ modulo $4|a|$.
- Bổ đề Eisenstein viết $\left(\frac{a}{p}\right)$ với $a$ lẻ dưới dạng $(-1)^T$ với $T = \sum_k \lfloor ka/p \rfloor$ (@thm:rcp-eisenstein). Hai tổng ứng với $p$ và $q$ đếm các điểm nguyên ở dưới và ở trên đường chéo của một hình chữ nhật có $\frac{p-1}{2} \cdot \frac{q-1}{2}$ điểm (@prop:rcp-lattice-count), và điều này chứng minh luật.
- Tổng Gauss $g = \sum_a \left(\frac{a}{p}\right) \zeta^a$ có $g^2 = \left(\frac{-1}{p}\right) p$ (@thm:rcp-gauss-sum-square). Nâng $g$ lên lũy thừa $q$ theo hai cách, với các đa thức modulo $q$ và $\Phi_p$, cho một chứng minh thứ hai.
- Ký hiệu Jacobi mở rộng ký hiệu Legendre cho các môđun dương lẻ (@def:rcp-jacobi). Nó tuân theo cùng luật (@thm:rcp-jacobi-reciprocity), nên @alg:rcp-jacobi tính được nó, và mọi ký hiệu Legendre, mà không cần phân tích ra thừa số, với số bước gần bằng thuật toán Euclid. Ký hiệu Jacobi bằng 1 không cho thấy $a$ là số chính phương (@pit:rcp-jacobi-not-square).
- Luật thuận nghịch quyết định số nguyên tố nào chia hết $n^2 + 1$, $n^2 - 2$ và $n^2 + n + 1$ (@prop:rcp-primes-n2-plus-1), và nó cho phép thử Pépin cho các số Fermat.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\left(\frac{a}{n}\right)$ | ký hiệu Jacobi của $a$ modulo một số dương lẻ $n$, tích các ký hiệu Legendre trên các thừa số nguyên tố của $n$ | @sec:rcp-jacobi |
| $\Phi_p(x)$ | đa thức chia đường tròn $1 + x + \dots + x^{p - 1}$ với $p$ nguyên tố, có các nghiệm là các căn bậc $p$ của đơn vị khác 1 | @sec:rcp-gauss-sums |

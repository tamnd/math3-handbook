---
title: Tóm tắt
source: content/A4-rings/04-factorization-domains/summary.md
source_hash: "70993055"
translator: agent
reviewed_by: ""
---

- Trong một miền nguyên, $b \mid a$ khi và chỉ khi $(a) \subseteq (b)$, và $a \sim b$, tức là $a = ub$ với một phần tử khả nghịch $u$, khi và chỉ khi $(a) = (b)$ (@prop:ufd-associates-ideal). Ước chung lớn nhất không nhất thiết tồn tại: $6$ và $2 + 2\sqrt{-5}$ không có ước chung lớn nhất trong $\mathbb{Z}[\sqrt{-5}]$.
- Một phần tử bất khả quy chỉ có các phân tích tầm thường, và một phần tử nguyên tố thỏa mãn bổ đề Euclid (@def:ufd-irreducible, @def:ufd-prime). Mọi phần tử nguyên tố đều bất khả quy. Trong $\mathbb{Z}[\sqrt{-5}]$ phần tử $2$ bất khả quy và không nguyên tố, và $6 = 2 \cdot 3 = (1 + \sqrt{-5})(1 - \sqrt{-5})$.
- Một miền Euclid có phép chia có dư (@def:ufd-euclidean). Các vành $\mathbb{Z}$, $F[x]$ và $\mathbb{Z}[i]$ là miền Euclid. Trong $\mathbb{Z}[i]$ ta làm tròn $a/b$ tới một điểm lưới gần nhất, và khi đó $N(r) \leq N(b)/2$ (@alg:ufd-gaussian-divmod). Thuật toán Euclid cho ước chung lớn nhất và các hệ số Bézout.
- Mọi miền Euclid đều là một PID (@thm:ufd-euclidean-pid). Trong một PID, ước chung lớn nhất tồn tại và thỏa mãn đẳng thức Bézout, và các phần tử bất khả quy là nguyên tố và sinh ra các iđêan tối đại. Vành $\mathbb{Z}[\tfrac{1 + \sqrt{-19}}{2}]$ là một PID và không phải miền Euclid.
- Một UFD là một miền nguyên trong đó các phân tích thành phần tử bất khả quy tồn tại và duy nhất sai khác thứ tự và các phần tử liên kết (@def:ufd-ufd). Trong một UFD, các phần tử bất khả quy là nguyên tố và ước chung lớn nhất tồn tại. Mọi PID đều là một UFD (@thm:ufd-pid-ufd), vì các xích tăng các iđêan trong một PID đều dừng. Vậy trường $\subset$ miền Euclid $\subset$ PID $\subset$ UFD $\subset$ miền nguyên, và mỗi bao hàm là thực sự.
- Các số nguyên tố Gauss là $1 + i$, các số nguyên tố $q \equiv 3 \pmod 4$, và các nhân tử $a \pm bi$ của các số nguyên tố $p = a^2 + b^2 \equiv 1 \pmod 4$, sai khác các phần tử khả nghịch (@thm:ufd-gaussian-primes). Vậy một số nguyên tố lẻ là tổng của hai bình phương khi và chỉ khi $p \equiv 1 \pmod 4$ (@thm:ufd-two-squares).
- Phân tích không duy nhất trong $\mathbb{Z}[\sqrt{-5}]$, $\mathbb{Z}[\sqrt{-3}]$ và $\mathbb{Z}[x^2, x^3]$. Trong $\mathbb{Z}[\sqrt{-5}]$ các iđêan sửa lại điều đó: $(6) = P^2 Q Q'$ theo một cách duy nhất. Các số lý tưởng của Kummer và các iđêan của Dedekind mở đầu lý thuyết iđêan.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $a \sim b$ | $a$ và $b$ liên kết, $a = ub$ với một phần tử khả nghịch $u$ | @sec:ufd-divisibility |
| $\gcd(a, b)$ | ước chung lớn nhất của $a$ và $b$ | @sec:ufd-divisibility |

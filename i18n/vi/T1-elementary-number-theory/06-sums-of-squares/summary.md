---
title: Tóm tắt
source: content/T1-elementary-number-theory/06-sums-of-squares/summary.md
source_hash: "8ea9e35c"
translator: agent
reviewed_by: ""
---

- Một số nguyên tố lẻ là tổng của hai bình phương khi và chỉ khi nó $\equiv 1 \pmod 4$ (@thm:sqs-two-squares-prime). Một chứng minh dùng bổ đề Thue (@thm:sqs-thue) và một căn bậc hai của $-1$; chứng minh của Zagier dùng một phép đối hợp (@prop:sqs-zagier-involution).
- Đẳng thức Brahmagupta-Fibonacci (@prop:sqs-brahmagupta) cho tiêu chuẩn: $n$ là tổng của hai bình phương khi và chỉ khi mỗi số nguyên tố $q \equiv 3 \pmod 4$ chia hết nó với số mũ chẵn (@thm:sqs-two-squares). Số các biểu diễn là $r_2(n) = 4 \sum_{d \mid n} \chi(d)$ (@prop:sqs-r2).
- Các số nguyên Gauss có phép chia có dư (@prop:sqs-gaussian-division), thuật toán Euclid và tính phân tích duy nhất. Các số nguyên tố của chúng là $1 + i$, các số nguyên tố $q \equiv 3 \pmod 4$, và các thừa số $a \pm bi$ của các số nguyên tố $p \equiv 1 \pmod 4$ (@thm:sqs-gaussian-primes). Một ước chung lớn nhất của $p$ và $a + i$ viết nhanh $p$ dưới dạng $x^2 + y^2$ (@alg:sqs-two-squares).
- Mọi số nguyên không âm là tổng của bốn bình phương (@thm:sqs-four-squares), nhờ đẳng thức Euler (@prop:sqs-euler-identity) và phép xuống thang. Các số $4^a(8b + 7)$ không là tổng của ba bình phương (@prop:sqs-three-squares-obstruction), và mọi số khác đều là tổng như vậy (@prop:sqs-three-squares).
- Trong bài toán Waring, $g(2) = 4$, $g(3) = 9$ và $g(4) = 19$, và $g(k)$ hữu hạn với mọi $k$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $r_2(n)$ | số các cặp số nguyên $(x, y)$ với $x^2 + y^2 = n$ | @sec:sqs-two-all |
| $\chi(d)$ | 0 khi $d$ chẵn, 1 khi $d \equiv 1 \pmod 4$ và $-1$ khi $d \equiv 3 \pmod 4$ | @sec:sqs-two-all |
| $\mathbb{Z}[i]$ | vành các số nguyên Gauss $a + bi$ | @sec:sqs-gaussian |
| $N(\alpha)$ | chuẩn $a^2 + b^2$ của một số nguyên Gauss $a + bi$ | @sec:sqs-gaussian |
| $r_4(n)$ | số các bộ bốn số nguyên có tổng các bình phương bằng $n$ | @sec:sqs-four |
| $g(k)$ | số $s$ nhỏ nhất sao cho mọi số nguyên dương là tổng của $s$ lũy thừa bậc $k$ | @sec:sqs-three-waring |

---
title: Tóm tắt
source: content/T1-elementary-number-theory/01-integers-mod-n/summary.md
source_hash: "a372abad"
translator: agent
reviewed_by: ""
---

- Một hệ thặng dư đầy đủ modulo $n$ có một số nguyên từ mỗi lớp, và $x \mapsto ax + b$ chuyển nó thành một hệ khác khi $\gcd(a, n) = 1$ (@prop:zn-shift-scale). Các lớp cùng với tổng và tích của chúng tạo thành $\mathbb{Z}/n\mathbb{Z}$, mà F1 viết là $\mathbb{Z}_n$.
- Mỗi lớp khác không $a$ là khả nghịch khi $\gcd(a, n) = 1$ và là một ước của không trong trường hợp còn lại (@prop:zn-unit-iff-coprime). $\varphi(n)$ phần tử khả nghịch tạo thành $(\mathbb{Z}/n\mathbb{Z})^{\times}$, đóng với tích và nghịch đảo, và nhân một hệ thặng dư thu gọn với một phần tử khả nghịch thì hoán vị hệ đó.
- Phương trình đồng dư $ax \equiv b \pmod n$ có nghiệm khi và chỉ khi $d = \gcd(a, n)$ chia hết $b$, và khi đó nó có $d$ nghiệm, cách nhau $n/d$ (@thm:zn-linear-congruence).
- Với $m$ và $n$ nguyên tố cùng nhau, ánh xạ $x \mapsto (x \bmod m, x \bmod n)$ là một song ánh giữ nguyên tổng, tích và các phần tử khả nghịch (@thm:zn-crt-map). Vậy số nghiệm nhân lên theo các lũy thừa nguyên tố của $n$ (@prop:zn-root-count). Với các môđun bất kỳ, hệ $x \equiv a \pmod m$, $x \equiv b \pmod n$ có nghiệm khi và chỉ khi $a \equiv b \pmod{\gcd(m, n)}$ (@prop:zn-crt-general).
- Modulo một số nguyên tố, một đa thức bậc $d$ có nhiều nhất $d$ nghiệm (@thm:zn-lagrange); modulo 8, $x^2 \equiv 1$ có bốn nghiệm. Từ đó suy ra $x^{p-1} - 1 \equiv (x - 1) \cdots (x - p + 1)$, và định lý Wilson: $n \geq 2$ là số nguyên tố khi và chỉ khi $(n - 1)! \equiv -1 \pmod n$ (@thm:zn-wilson).
- Một nghiệm $a$ modulo $p$ với $p \nmid f'(a)$ nâng lên thành đúng một nghiệm modulo mỗi $p^k$, mỗi lần một chữ số trong cơ số $p$ (@thm:zn-hensel, @alg:zn-hensel). Khi $p \mid f'(a)$, một nghiệm nâng lên thành $p$ nghiệm hoặc không thành nghiệm nào.
- Bình phương lặp tính $a^e \bmod n$ với nhiều nhất $2 \log_2 e$ tích (@prop:zn-power-cost). Thuật toán Euclid mở rộng cho các nghịch đảo (@alg:zn-inverse), và phương pháp Garner giải các hệ lần lượt từng môđun một (@alg:zn-crt). Gói Go `modarith` cài đặt cả ba và phép nâng nghiệm Hensel.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathbb{Z}/n\mathbb{Z}$ | các số nguyên modulo $n$, các lớp đồng dư modulo $n$ cùng với tổng và tích của chúng | @sec:zn-residues |
| $(\mathbb{Z}/n\mathbb{Z})^{\times}$ | các phần tử khả nghịch modulo $n$, các lớp có nghịch đảo | @sec:zn-units |

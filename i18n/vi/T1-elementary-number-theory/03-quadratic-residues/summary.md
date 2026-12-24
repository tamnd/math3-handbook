---
title: Tóm tắt
source: content/T1-elementary-number-theory/03-quadratic-residues/summary.md
source_hash: "057d795c"
translator: agent
reviewed_by: ""
---

- Một phần tử khả nghịch $a$ modulo một số nguyên tố lẻ $p$ là một thặng dư bậc hai nếu $x^2 \equiv a$ có nghiệm, và là một phi thặng dư trong trường hợp còn lại. Đúng một nửa số phần tử khả nghịch là thặng dư (@prop:qres-half): đó là các lũy thừa chẵn của một căn nguyên thủy.
- Ký hiệu Legendre $\left(\frac{a}{p}\right)$ bằng $1$, $-1$ hoặc $0$. Tiêu chuẩn Euler cho $\left(\frac{a}{p}\right) \equiv a^{(p-1)/2} \pmod p$ (@thm:qres-euler-criterion), nên ký hiệu tốn khoảng $2 \log_2 p$ phép nhân (@alg:qres-legendre), và $\left(\frac{ab}{p}\right) = \left(\frac{a}{p}\right)\left(\frac{b}{p}\right)$ (@prop:qres-multiplicative).
- $-1$ là một thặng dư khi và chỉ khi $p \equiv 1 \pmod 4$, và 2 là thặng dư khi và chỉ khi $p \equiv \pm 1 \pmod 8$ (@thm:qres-supplements). Bổ đề Gauss cho ký hiệu dưới dạng $(-1)^{\mu}$ từ một phép đếm các bội (@thm:qres-gauss-lemma). Có vô hạn số nguyên tố $p \equiv 1 \pmod 4$ (@prop:qres-primes-4k1).
- Với $p \equiv 3 \pmod 4$, $a^{(p+1)/4}$ là một căn bậc hai của $a$. Thuật toán Tonelli-Shanks tìm căn bậc hai modulo mọi số nguyên tố lẻ với khoảng $(\log_2 p)^2$ phép nhân, khi đã có một phi thặng dư (@thm:qres-tonelli-shanks).
- Phép bổ sung bình phương giải $ax^2 + bx + c \equiv 0$ với $1 + \left(\frac{D}{p}\right)$ nghiệm. Các căn nâng được lên $p^k$, và một số lẻ $d$ là số chính phương modulo $2^k$, $k \geq 3$, khi và chỉ khi $d \equiv 1 \pmod 8$ (@prop:qres-mod-2k). Số căn modulo $n$ là một tích theo các lũy thừa nguyên tố (@prop:qres-mod-n-count).
- $\sum_x \left(\frac{x^2 + a}{p}\right) = -1$ với $p \nmid a$ (@prop:qres-quadratic-sum), nên $x^2 + y^2 \equiv a$ có $p - \left(\frac{-1}{p}\right)$ nghiệm (@prop:qres-circle-count). Phi thặng dư nhỏ nhất là một số nguyên tố nhỏ hơn $\sqrt p + 1$ (@prop:qres-least-nonresidue).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\left(\frac{a}{p}\right)$ | ký hiệu Legendre của $a$ modulo một số nguyên tố lẻ $p$, bằng 1 với một thặng dư, $-1$ với một phi thặng dư, 0 khi $p$ chia hết $a$ | @sec:qres-euler |

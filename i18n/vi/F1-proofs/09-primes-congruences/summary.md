---
title: Tóm tắt
source: content/F1-proofs/09-primes-congruences/summary.md
source_hash: "4edb132e"
translator: agent
reviewed_by: ""
---

- Số nguyên tố là một số tự nhiên $p \geq 2$ mà các ước dương duy nhất của nó là 1 và $p$ (@def:prime). Sàng Eratosthenes liệt kê các số nguyên tố không vượt quá $n$, và phép chia thử đến $\sqrt{n}$ kiểm tra một số (@prop:pc-trial-division).
- Bổ đề Euclid: nếu một số nguyên tố chia hết $ab$, thì nó chia hết $a$ hoặc $b$ (@thm:euclid-lemma). Bổ đề suy ra từ đẳng thức Bézout.
- Có vô hạn số nguyên tố (@thm:infinitely-many-primes): một thừa số nguyên tố của $p_1 \cdots p_k + 1$ không nằm trong danh sách. Tuy vậy, giữa các số nguyên tố có những khoảng cách dài tùy ý (@prop:pc-prime-gaps).
- Mỗi $n \geq 2$ có đúng một phân tích ra thừa số nguyên tố (@thm:fundamental-theorem-arithmetic). Các ước, ước chung lớn nhất và bội chung nhỏ nhất đọc được từ các số mũ (@prop:pc-divisors).
- $a \equiv b \pmod{n}$ nghĩa là $n \mid a - b$, tức là $a$ và $b$ có cùng số dư (@def:congruence, @prop:pc-same-remainder). Các lớp đồng dư là $n$ lớp của quan hệ tương đương này (@def:residue-class).
- Đồng dư có thể cộng, nhân và nâng lên lũy thừa (@prop:pc-congruence-arithmetic), nhưng chỉ giản ước được một thừa số khi nó nguyên tố cùng nhau với $n$ (@cor:pc-cancel).
- Số nguyên $a$ có nghịch đảo theo môđun $n$ khi và chỉ khi $\gcd(a, n) = 1$, và thuật toán Euclid mở rộng tìm ra nó (@prop:inverse-mod-n).
- Fermat: $a^{p-1} \equiv 1 \pmod{p}$ với số nguyên tố $p \nmid a$ (@thm:fermat-little). Euler: $a^{\varphi(n)} \equiv 1 \pmod{n}$ khi $\gcd(a, n) = 1$ (@prop:euler-theorem). Phép bình phương và nhân tính nhanh các lũy thừa lớn (@alg:modpow).
- Với $m$ và $n$ nguyên tố cùng nhau, các đồng dư $x \equiv a \pmod{m}$ và $x \equiv b \pmod{n}$ có một nghiệm, duy nhất theo môđun $mn$ (@thm:chinese-remainder). Do đó $\varphi(mn) = \varphi(m) \varphi(n)$ (@prop:pc-phi-multiplicative).
- RSA công bố $n = pq$ và $e$, và giữ bí mật $d$ với $ed \equiv 1 \pmod{(p-1)(q-1)}$. Khi đó $m^{ed} \equiv m \pmod{n}$ (@prop:pc-rsa-correct), và sự an toàn của nó dựa trên niềm tin rằng việc phân tích ra thừa số là khó.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $a \equiv b \pmod{n}$ | $a$ đồng dư với $b$ theo môđun $n$, tức là $n$ chia hết $a - b$ | @sec:congruences |
| $\mathbb{Z}_n$ | các số nguyên theo môđun $n$, tập thương của $\mathbb{Z}$ theo quan hệ đồng dư theo môđun $n$ | @sec:congruences |
| $\varphi(n)$ | hàm phi Euler: số các $k$ với $1 \leq k \leq n$ nguyên tố cùng nhau với $n$ | @sec:fermat-euler |

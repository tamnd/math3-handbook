---
title: Lời giải
source: content/F1-proofs/09-primes-congruences/solutions.md
source_hash: "62a95a01"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pc-primes
1. $51 = 3 \cdot 17$ và $57 = 3 \cdot 19$ là hợp số. 53 và 59 là số nguyên tố: không số nào trong 2, 3, 5 và 7 chia hết chúng, và $7^2 = 49 \leq 59 < 64 = 8^2$, nên các số nguyên tố này là đủ (@prop:pc-trial-division).
2. Vì $14^2 = 196 \leq 199 < 225 = 15^2$, bạn phải thử các số nguyên tố đến 14: 2, 3, 5, 7, 11 và 13. Không số nào trong chúng chia hết 199, nên 199 là số nguyên tố.
3. $a = 4$ và $b = 5$. Bổ đề Euclid nói về một ước nguyên tố, mà 10 không phải là số nguyên tố.
4. Áp dụng @thm:euclid-lemma cho tích $a \cdot a$: $p \mid a$ hoặc $p \mid a$.
:::

::: answer chk:pc-infinite
1. $N = 2 \cdot 7 + 1 = 15 = 3 \cdot 5$. Chứng minh cho ta các số nguyên tố mới 3 và 5.
2. Một số $N \geq 2$ có một ước nguyên tố. Số 1 thì không có.
3. Với $n = 7$: các số từ $7! + 2 = 5042$ đến $7! + 7 = 5047$.
:::

::: answer chk:pc-fta
1. $1001 = 7 \cdot 11 \cdot 13$, $720 = 2^4 \cdot 3^2 \cdot 5$ và $2024 = 2^3 \cdot 11 \cdot 23$.
2. $(4 + 1)(2 + 1)(1 + 1) = 30$.
3. Ước chung lớn nhất là $2 \cdot 3^2 = 18$, và bội chung nhỏ nhất là $2^3 \cdot 3^4 \cdot 5 \cdot 7 = 22680$.
4. $k = 1$ nghĩa là $n$ là số nguyên tố, và $l = 1$ cũng vậy. Một số nguyên tố không thể là tích của hai hay nhiều số nguyên tố, vì một tích như vậy có một ước nằm hẳn giữa 1 và chính nó.
:::

::: answer chk:pc-congruences
1. Cả ba đều đúng: $39 - 4 = 35 = 5 \cdot 7$, $-3 - 11 = -14 = -2 \cdot 7$ và $100 - 1 = 99 = 9 \cdot 11$.
2. $2^3 = 8 \equiv 1 \pmod{7}$, nên $2^{20} = (2^3)^6 \cdot 2^2 \equiv 4$. Số dư là 4.
3. $3^4 = 81 \equiv 1 \pmod{10}$ và $2026 = 4 \cdot 506 + 2$, nên $3^{2026} \equiv 3^2 = 9$. Chữ số tận cùng là 9.
4. Nếu $n = 2k$ thì $n^2 = 4k^2 \equiv 0$. Nếu $n = 2k + 1$ thì $n^2 = 4(k^2 + k) + 1 \equiv 1 \pmod{4}$.
:::

::: answer chk:pc-fermat
1. $4 \cdot 7 = 28 = 3 \cdot 9 + 1$, nên nghịch đảo là 7.
2. Các lớp nguyên tố cùng nhau với 12: 1, 5, 7 và 11. Mỗi lớp là nghịch đảo của chính nó: $5^2 = 25$, $7^2 = 49$ và $11^2 = 121$ đều $\equiv 1 \pmod{12}$.
3. $5^{12} \equiv 1 \pmod{13}$ theo định lý Fermat nhỏ, và $100 = 8 \cdot 12 + 4$. Vậy $5^{100} \equiv 5^4 = 625 = 48 \cdot 13 + 1 \equiv 1$.
4. $\varphi(15) = 8$, đếm 1, 2, 4, 7, 8, 11, 13 và 14.
:::

::: answer chk:pc-crt
1. Các số $\equiv 2 \pmod{5}$ là 2, 7, 12, 17, và cứ thế. Số đầu tiên $\equiv 1 \pmod{4}$ là 17. Vậy $x \equiv 17 \pmod{20}$.
2. Các điều kiện theo môđun 2, 3, 4 và 6 suy ra từ $x \equiv 1 \pmod{12}$, nên hệ là $x \equiv 1 \pmod{60}$ và $x \equiv 0 \pmod{7}$. Thử $61, 121, 181, 241, 301$: bội đầu tiên của 7 là $301 = 43 \cdot 7$.
3. Trong các số từ 1 đến 100, có 50 số chẵn, 20 số là bội của 5, và 10 số thuộc cả hai loại. Vậy $50 + 20 - 10 = 60$ số có thừa số chung với 100, và $100 - 60 = 40$ số nguyên tố cùng nhau với 100.
:::

::: answer chk:pc-rsa
1. $n = 55$ và $\varphi(n) = 4 \cdot 10 = 40$. Vì $3 \cdot 27 = 81 = 2 \cdot 40 + 1$, nên $d = 27$. Phép mã hóa cho $2^3 = 8$, và phép giải mã cho $8^{27} \bmod 55 = 2$.
2. Bob cần một nghịch đảo $d$ của $e$ theo môđun $\varphi(n)$, và theo @prop:inverse-mod-n, nghịch đảo đó chỉ tồn tại khi $\gcd(e, \varphi(n)) = 1$.
3. Định lý Fermat nhỏ cần $p \nmid m$, nên trường hợp $p \mid m$ cần một lập luận riêng. Ví dụ: $m = 61$.
:::

## Bài tập

::: solution exr:pc-compute-mod
1. $1234 \equiv 1 + 2 + 3 + 4 = 10 \equiv 1 \pmod{9}$, nên $-1234 \equiv -1 \equiv 8$. Ngoài ra $1234 = 112 \cdot 11 + 2$, nên $1234 \equiv 2$ và $-1234 \equiv 9 \pmod{11}$.
2. $5 \cdot 8 = 40 = 3 \cdot 13 + 1$, nên 8 là nghịch đảo của 5. Nhân với 8: $x \equiv 24 \equiv 11$. Nghiệm duy nhất là $x = 11$, và $5 \cdot 11 = 55 = 4 \cdot 13 + 3$.
3. Nếu $9 \mid 6x - 4$ thì $3 \mid 6x - 4$, và do đó $3 \mid 6x - (6x - 4) = 4$. Điều này sai.
4. $50 = 3 \cdot 16 + 2$, nên $2^{50} \equiv 2^2 = 4$. Bằng cách bình phương: $2^2 \equiv 4$, $2^4 \equiv 2$, $2^8 \equiv 4$, $2^{16} \equiv 2$, $2^{32} \equiv 4$, và $50 = 32 + 16 + 2$ cho $2^{50} \equiv 4 \cdot 2 \cdot 4 = 32 \equiv 4$.
:::

::: solution exr:pc-last-digits
1. $7^4 \equiv 1 \pmod{10}$ và $2026 \equiv 2 \pmod{4}$, nên $7^{2026} \equiv 7^2 \equiv 9$. Các lũy thừa $2^1, 2^2, 2^3, 2^4, \dots$ tận cùng bằng $2, 4, 8, 6$, rồi lặp lại. Vậy $2^{2026}$ tận cùng bằng 4.
2. $3^{10} = 59049 \equiv 49 \pmod{100}$, nên $3^{20} \equiv 49^2 = 2401 \equiv 1$. Khi đó $3^{100} = (3^{20})^5 \equiv 1 \pmod{100}$.
3. Theo môđun 5, $2^{2026} \equiv 4$, nên $2^{2026} + 1 \equiv 0$: có. Theo môđun 3, $2 \equiv -1$, nên $2^{2026} + 1 \equiv 1 + 1 = 2$: không.
:::

::: solution exr:pc-factor
1. $2310 = 2 \cdot 3 \cdot 5 \cdot 7 \cdot 11$, $4096 = 2^{12}$ và $9999 = 3^2 \cdot 11 \cdot 101$.
2. Lần lượt có $2^5 = 32$, $13$ và $3 \cdot 2 \cdot 2 = 12$ ước.
3. Ước chung lớn nhất là $3 \cdot 11 = 33$, và bội chung nhỏ nhất là $2 \cdot 3^2 \cdot 5 \cdot 7 \cdot 11 \cdot 101 = 699930$. Theo thuật toán Euclid: $9999 = 4 \cdot 2310 + 759$, $2310 = 3 \cdot 759 + 33$ và $759 = 23 \cdot 33$.
:::

::: solution exr:pc-sieve-hand
Vì $13^2 = 169 > 150$, một hợp số không vượt quá 150 có một thừa số nguyên tố không lớn hơn 11 (@prop:pc-trial-division). Vậy hãy gạch bỏ các bội của 2, 3, 5, 7 và 11. Các số nguyên tố là 101, 103, 107, 109, 113, 127, 131, 137, 139 và 149. Các bội của 11 trong đoạn này là 110, 121, 132 và 143. Trong số đó, 110 và 132 là số chẵn, nên chỉ $121 = 11^2$ và $143 = 11 \cdot 13$ bị gạch lần đầu bởi 11.
:::

::: solution exr:pc-n5-n
1. Theo môđun 2, $n \equiv 0$ hoặc 1, và cả hai đều thỏa $n^5 = n$. Theo môđun 3, $n^3 \equiv n$ theo định lý Fermat ở dạng $a^p \equiv a$, nên $n^5 = n^3 n^2 \equiv n^3 \equiv n$. Theo môđun 5, đó chính là định lý Fermat.
2. Vậy 2, 3 và 5 chia hết $n^5 - n$. Chúng đôi một nguyên tố cùng nhau, nên $30 \mid n^5 - n$ theo @cor:div-coprime-product, dùng hai lần.
3. Theo môđun 7, đây là định lý Fermat. Theo môđun 3, $n^7 = (n^3)^2 n \equiv n^2 \cdot n = n^3 \equiv n$. Theo môđun 2, $n^7 \equiv n$ như ở phần 1. Vì $42 = 2 \cdot 3 \cdot 7$, nên $42 \mid n^7 - n$.
:::

::: solution exr:pc-4k3
1. $(4a + 1)(4b + 1) = 4(4ab + a + b) + 1$. Bằng quy nạp, điều này mở rộng cho số thừa số bất kỳ.
2. Cho $p_1, \dots, p_r$ là các số nguyên tố có dạng $4k + 3$, và đặt $N = 4 p_1 \cdots p_r - 1$. Khi đó $N \equiv 3 \pmod{4}$, và $N$ lẻ, nên mỗi thừa số nguyên tố của $N$ có dạng $4k + 1$ hoặc $4k + 3$. Theo phần 1, chúng không thể đều có dạng $4k + 1$. Vậy có một số nguyên tố $q \equiv 3 \pmod{4}$ chia hết $N$. Nếu $q = p_i$, thì $q$ chia hết $4 p_1 \cdots p_r - N = 1$, điều không thể xảy ra. Vậy $q$ là một số nguyên tố mới có dạng $4k + 3$. Hãy bắt đầu với danh sách 3.
3. Một số $4k + 1$ không nhất thiết có thừa số nguyên tố dạng $4k + 1$: chẳng hạn $21 = 3 \cdot 7$. Vậy lập luận không tìm ra số nguyên tố mới nào có dạng đó.
:::

::: solution exr:pc-div-tests
1. $10 \equiv 1 \pmod{3}$, nên $10^i \equiv 1$, và $n = \sum d_i 10^i \equiv \sum d_i$. Vậy $3 \mid n$ khi và chỉ khi 3 chia hết tổng các chữ số.
2. $10 \equiv -1 \pmod{11}$, nên $10^i \equiv (-1)^i$, và $n \equiv \sum (-1)^i d_i$. Vậy $11 \mid n$ khi và chỉ khi 11 chia hết tổng đan dấu của các chữ số, tính từ chữ số cuối cùng.
3. Tổng các chữ số là 28, và $28 \equiv 1 \pmod{3}$ và $\pmod{9}$, nên 918082 không chia hết cho 3 và cũng không chia hết cho 9. Tổng đan dấu là $2 - 8 + 0 - 8 + 1 - 9 = -22$, nên 11 chia hết nó. Quả thật $918082 = 11 \cdot 83462$.
:::

::: solution exr:pc-lean-euclid
```lean
theorem exists_prime_gt (n : ℕ) : ∃ p, n < p ∧ p.Prime := by
  have hp : (n.factorial + 1).minFac.Prime :=
    Nat.minFac_prime (by have := Nat.factorial_pos n; omega)
  refine ⟨(n.factorial + 1).minFac, ?_, hp⟩
  by_contra h
  push_neg at h
  have h1 : (n.factorial + 1).minFac ∣ n.factorial := (hp.dvd_factorial).mpr h
  have h2 := Nat.minFac_dvd (n.factorial + 1)
  have h3 := (Nat.dvd_add_right h1).mp h2
  exact hp.one_lt.ne' (Nat.dvd_one.mp h3)
```

Nói bằng lời: cho $p$ là thừa số nguyên tố nhỏ nhất của $n! + 1$; nó là số nguyên tố vì $n! + 1 \neq 1$. Giả sử $p \leq n$. Khi đó $p \mid n!$ (`h1`). Ngoài ra $p \mid n! + 1$ (`h2`), nên $p \mid 1$ (`h3`). Khi đó $p = 1$, nhưng một số nguyên tố thì lớn hơn 1.
:::

::: solution exr:pc-rsa-compute
1. $n = 11413$, $\varphi(n) = 100 \cdot 112 = 11200$, và $d = 7467$, vì $3 \cdot 7467 = 22401 = 2 \cdot 11200 + 1$.
2. Vòng lặp qua mọi $m < 11413$ không tìm thấy lỗi nào, đúng như @prop:pc-rsa-correct bảo đảm.
3. Có 9 tin nhắn như vậy: 0, 1, 1920, 4746, 4747, 6666, 6667, 9493 và 11412. Luôn có $0^e = 0$ và $1^e = 1$. Vì $e$ lẻ, nên $(n - 1)^e \equiv (-1)^e = -1 \equiv n - 1$.
4. $\gcd(5, 11200) = 5$, nên 5 không có nghịch đảo theo môđun 11200, và `NewKey` trả về một lỗi. Phép mã hóa với $e = 5$ cũng gửi các tin nhắn khác nhau tới cùng một $c$, nên không $d$ nào có thể hoàn tác nó.
:::

::: solution exr:pc-sqrt-irrational
1. Nếu $\sqrt{p} = a/b$ thì $a^2 = p b^2$. Số mũ của $p$ trong $a^2$ là số chẵn, còn trong $p b^2$ là số lẻ. Điều này mâu thuẫn với @thm:fundamental-theorem-arithmetic.
2. Nếu $n$ không phải là số chính phương, thì có một số nguyên tố $p$ có số mũ lẻ trong $n$. Trong $a^2 = n b^2$, số mũ của $p$ là chẵn ở vế trái và lẻ ở vế phải.
3. Trong $a^3 = 2 b^3$, số mũ của 2 là một bội của 3 ở vế trái, và lớn hơn một bội của 3 đúng 1 đơn vị ở vế phải.
:::

::: hint exr:pc-wilson
Với phần 2, $p \mid a^2 - 1 = (a - 1)(a + 1)$, và bổ đề Euclid áp dụng được. Với phần 3, các số $2, \dots, p - 2$ chia thành các cặp $\{a, a^{-1}\}$ với $a \neq a^{-1}$, và tích của mỗi cặp $\equiv 1$. Phần còn lại là $1 \cdot (p - 1) \equiv -1$. Với phần 4, nếu $n = ab$ với $1 < a < n$, thì $a \mid (n - 1)!$, nên $a \nmid (n-1)! + 1$.
:::

::: hint exr:pc-divisor-count
Hãy dùng @prop:pc-divisors: một ước là một cách chọn mỗi số mũ $b_i$ trong $0, \dots, a_i$. Với phần 2, tích $(a_1 + 1) \cdots (a_r + 1)$ lẻ khi và chỉ khi mỗi $a_i$ chẵn. Phép ghép cặp $d \leftrightarrow n/d$ có một điểm bất động chỉ khi $d^2 = n$. Với phần 3, hãy khai triển tích: mỗi số hạng là một ước. $\sigma(28) = 56$, và số $n$ nhỏ nhất với $\tau(n) = 12$ là 60.
:::

::: hint exr:pc-necklace-proof
Với phần 2, xoay đi $k$ rồi lại xoay đi $k$ là xoay đi $2k$. Nếu $kx \equiv 1 \pmod{p}$, thì xoay đi $kx$ là xoay đi 1. Với phần 4, hãy thử chuỗi có các màu $A, B, A, B$.
:::

::: hint exr:pc-lean-congr
`congr_iff_modEq` là `Int.modEq_iff_dvd.symm`. Với `Congr.add`, hãy dùng nhân chứng `k + l` và `linear_combination hk + hl`. Với `Congr.mul`, hãy viết $bd - ac = c(b - a) + b(d - c)$. Điều này gợi ý nhân chứng `c * k + b * l` và `linear_combination c * hk + b * hl`.
:::

::: hint exr:pc-phi-formula
Với phần 1, hãy dùng @prop:pc-phi-multiplicative và $\varphi(p^k) = p^k (1 - 1/p)$. Với phần 2, mỗi số nguyên tố $p \mid n$ cho một thừa số $p - 1$ của $\varphi(n)$, nên $p \in \{2, 3, 5\}$. Các đáp số là 5, 8, 10 và 12. Với phần 3, một thừa số $p - 1$ với $p$ lẻ là số chẵn, và $\varphi(2^k) = 2^{k-1}$. Với phần 4, các phân số tối giản có mẫu số $d$ là $a/d$ với $\gcd(a, d) = 1$.
:::

::: hint exr:pc-zagier
Với phần 2, các trường hợp $x = y - z$ và $x = 2y$ không thể xảy ra: chúng cho $p = (y + z)^2$ hoặc $p = 4y(y + z)$. Với phần 3, một điểm bất động nằm trong trường hợp ở giữa với $x = y$, nên $p = x(x + 4z)$, và $x = 1$. Với phần 5, $g$ cũng là một phép đối hợp của $S$, và một phép đối hợp của một tập có số lẻ phần tử thì có một điểm bất động. Khi đó $p = x^2 + (2y)^2$. Với $p = 13$ bạn được $9 + 4$, và với $p = 29$ bạn được $25 + 4$.
:::

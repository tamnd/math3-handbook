---
title: Lời giải
source: content/T1-elementary-number-theory/12-olympiad-methods/solutions.md
source_hash: "59377dd3"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:oly-orders
1. Các lũy thừa của 3 modulo 7 là $3, 2, 6, 4, 5, 1$, nên cấp bằng 6, và $7 \mid 3^n - 1$ khi và chỉ khi $6 \mid n$.
2. $2^7 - 1 = 127$ là số nguyên tố, và $127 = 18 \cdot 7 + 1$. Tổng quát, với số nguyên tố $p \mid 2^7 - 1$ thì $2$ có cấp 7, nên $7 \mid p - 1$.
3. Nếu $p \mid 3^{16} + 1$, thì $3^{16} \equiv -1$ và $3^{32} \equiv 1$, nên 3 có cấp 32 và $32 \mid p - 1$. Thật vậy, $3^{16} + 1 = 2 \cdot 21523361$ với $21523361 \equiv 1 \pmod{32}$.
:::

::: answer chk:oly-lte
1. $v_7(8^{49} - 1) = v_7(7) + v_7(49) = 3$ và $v_5(6^{100} - 1) = v_5(5) + v_5(100) = 3$.
2. $v_2(5^{12} - 1) = 2 + 1 + 2 - 1 = 4$, và $244140624 = 16 \cdot 15258789$ với thừa số thứ hai lẻ.
3. $6^3 - 3^3 = 189 = 3^3 \cdot 7$, nên $v_3 = 3$, nhưng công thức sẽ cho $v_3(3) + v_3(3) = 2$. Chứng minh cần $p \nmid b$ để các số hạng $a^{n-1-i} b^i \equiv b^{n-1}$ là phần tử khả nghịch.
:::

::: answer chk:oly-vieta
1. $27^2 + 240^2 = 58329 = 9 \cdot 6481$ và $27 \cdot 240 + 1 = 6481$, nên $k = 9$. Các bước nhảy cho $(240, 27) \to (3, 27) \to (0, 3)$.
2. $(5, 433, 6466)$ và $(29, 433, 37666)$, vì $3 \cdot 5 \cdot 433 - 29 = 6466$ và $3 \cdot 29 \cdot 433 - 5 = 37666$.
3. Một bước nhảy thay $z$ bằng $z' = 3xy - z$, và $\gcd(x, z') = \gcd(x, z)$, $\gcd(y, z') = \gcd(y, z)$. Vậy ba ước chung lớn nhất của từng cặp không đổi dọc theo cây. Chúng bằng 1 tại $(1, 1, 1)$, và theo @thm:oly-markov-tree mọi bộ ba đều nằm trong cây.
:::

::: answer chk:oly-zsigmondy
1. $2^{10} - 1 = 3 \cdot 11 \cdot 31$, trong đó 3 chia hết $2^2 - 1$ và 31 chia hết $2^5 - 1$. Chỉ có 11 là nguyên thủy. $3^4 - 1 = 2^4 \cdot 5$, và 5 là nguyên thủy.
2. Nếu $a$ lẻ, thì $2 \mid a - 1$. Nếu $a$ chẵn, thì $a^n - 1$ lẻ.
3. $5^2 - 3^2 = 16$, và $2 \mid 5 - 3$. Ở đây $a + b = 8$ là một lũy thừa của 2.
:::

::: answer chk:oly-moduli
1. Modulo 7 vế trái nằm trong $\{0, \pm 1, \pm 2\}$, không bao giờ bằng 3.
2. Các số chính phương modulo 8 là 0, 1, 4, và không có ba số nào trong chúng có tổng bằng 7 modulo 8.
3. Nếu $y = 0$, thì $x = 1$. Nếu $y \geq 1$, thì $2^x \equiv 1 \pmod 3$, nên $x = 2t$ và $(2^t - 1)(2^t + 1) = 3^y$. Hai lũy thừa của 3 hơn kém nhau 2 là 1 và 3, nên $t = 1$. Đáp số là $(1, 0)$ và $(2, 1)$.
:::

## Bài tập

::: solution exr:oly-valuations
$v_3(10^{27} - 1) = v_3(9) + v_3(27) = 5$. Vì $2^{42} - 1 = 8^{14} - 1$, nên $v_7 = v_7(7) + v_7(14) = 2$. Cuối cùng $v_2(5^{1024} - 1) = v_2(4) + v_2(6) + v_2(1024) - 1 = 2 + 1 + 10 - 1 = 12$.
:::

::: solution exr:oly-power-residues
Các lập phương modulo 13 là $0, \pm 1, \pm 5$, và các lũy thừa bậc bốn modulo 5 là 0 và 1. Vậy $x^4 + y^4 \in \{0, 1, 2\} \pmod 5$, không bao giờ bằng 3.
:::

::: solution exr:oly-order-13
Cấp của 3 modulo 13 là 3, một số lẻ. Nếu $3^n \equiv -1$, thì $3^{2n} \equiv 1$, nên $3 \mid 2n$, $3 \mid n$, và $3^n \equiv 1 \neq -1$. Cấp của 2 là 12 và $2^6 = 64 \equiv -1$, nên $13 \mid 2^n + 1$ khi và chỉ khi $n \equiv 6 \pmod{12}$.
:::

::: solution exr:oly-markov-descend
$(13, 34, 1325) \to (1, 13, 34) \to (1, 5, 13) \to (1, 2, 5) \to (1, 1, 2) \to (1, 1, 1)$, vì $3 \cdot 13 \cdot 34 - 1325 = 1$, $3 \cdot 1 \cdot 13 - 34 = 5$, và cứ thế tiếp tục.
:::

::: solution exr:oly-2n-3n
Với $n$ lẻ, $v_2(3^n - 1) = 1$, nên chỉ có $n = 1$ thỏa. Với $n$ chẵn, $v_2(3^n - 1) = 1 + 2 + v_2(n) - 1 = 2 + v_2(n)$. Ta cần $2 + v_2(n) \geq n$, điều này đúng với $n = 2$ và $n = 4$ và sai với $n \geq 6$, vì $v_2(n) \leq \log_2 n$. Đáp số là $n = 1, 2, 4$.
:::

::: solution exr:oly-n2n1
Cho $p \mid n^2 + n + 1$. Khi đó $p \mid n^3 - 1$. Nếu $p \mid n - 1$, thì $n^2 + n + 1 \equiv 3$, nên $p = 3$. Ngược lại, $n$ có cấp 3 modulo $p$, và $3 \mid p - 1$. Cho trước các số nguyên tố $p_1, \dots, p_k \equiv 1 \pmod 3$, đặt $n = 3 p_1 \cdots p_k$. Khi đó $n^2 + n + 1 \equiv 1 \pmod 3$ nguyên tố cùng nhau với 3 và với mỗi $p_i$, nên các ước nguyên tố của nó là những số nguyên tố mới $\equiv 1 \pmod 3$.
:::

::: solution exr:oly-n-divides-2n-plus-2
$2^6 + 2 = 66 = 6 \cdot 11$. Với 66, $2^{66} + 2$ bằng $0$ modulo 2, $1 + 2 \equiv 0$ modulo 3, và $2^{66} = 2^{60} \cdot 2^6 \equiv 64 \equiv -2$ modulo 11. Bây giờ cho $n > 1$ lẻ với $n \mid 2^n + 2$, nên $2^{n-1} \equiv -1 \pmod n$. Đặt $s = v_2(n - 1) \geq 1$. Với số nguyên tố $p \mid n$, cấp $d$ của 2 modulo $p$ chia hết $2(n - 1)$ nhưng không chia hết $n - 1$, nên $v_2(d) = s + 1$. Vì $d \mid p - 1$, nên $p \equiv 1 \pmod{2^{s+1}}$. Khi đó tích $n$ của các số nguyên tố như vậy là $\equiv 1 \pmod{2^{s+1}}$, mâu thuẫn với $v_2(n - 1) = s$.
:::

::: solution exr:oly-2n-plus-1
$n = 1$ cho $k = 1$. Cho $n \geq 2$. Nếu $2n \neq 6$, thì $2^{2n} - 1$ có một ước nguyên tố nguyên thủy $p$. Nó không chia hết $2^n - 1$, nên $p \mid 2^n + 1$, và $p \equiv 1 \pmod{2n}$, nên $p \neq 3$. Điều đó không thể xảy ra. Với $n = 3$, $2^3 + 1 = 9 = 3^2$. Đáp số là $(1, 1)$ và $(3, 2)$.
:::

::: solution exr:oly-fifth-powers
Các số mũ là 2 và 5, nên thử $p = 11$, với $10 = 2 \cdot 5$. Các lũy thừa bậc năm modulo 11 là $0, \pm 1$, nên $x^5 - 4 \in \{6, 7, 8\}$. Các số chính phương modulo 11 là $0, 1, 3, 4, 5, 9$, và không số nào trong 6, 7, 8 nằm trong số đó.
:::

::: solution exr:oly-vieta-fib
Với $y$ cố định, $x$ là một nghiệm của $t^2 - 3yt + y^2 + 1 = 0$. Nghiệm còn lại là $x' = 3y - x = (y^2 + 1)/x$, một số nguyên dương. Nếu $x > y \geq 2$, thì $x' < y$, vì $x' = (y^2 + 1)/x \leq (y^2 + 1)/(y + 1) < y$. Vậy mọi nghiệm đều đi xuống tới một nghiệm với $y = 1$, và khi đó $x \in \{1, 2\}$. Các bước nhảy đi lên từ $(1, 1)$ cho $(2, 1), (5, 2), (13, 5), (34, 13), \dots$, tức là các cặp $(F_{2j+1}, F_{2j-1})$. Biệt thức $9y^2 - 4(y^2 + 1) = 5y^2 - 4$ là một số chính phương vì các nghiệm là số nguyên.
:::

::: solution exr:oly-vieta-k4
Các cặp là $(2, 0)$, $(8, 2)$, $(30, 8)$, $(112, 30)$, $(418, 112)$, $(1560, 418)$. Một bước nhảy đưa $(x, y)$ với $x > y > 0$ tới $(y, 4y - x)$, và chứng minh của @prop:oly-imo1988 cho thấy $4y - x < y$, nên mọi cặp đều đi xuống tới một cặp có phần tử 0, và cặp đó phải là $(2, 0)$. Cặp tiếp theo sau $(x, y)$ là $(4x - y, x)$.
:::

::: solution exr:oly-markov-primes
Các ước chung lớn nhất của từng cặp bằng 1 theo lời giải của @chk:oly-vieta. Cho $p$ là một ước nguyên tố lẻ của $z$. Khi đó $x^2 + y^2 \equiv 0 \pmod p$ và $p \nmid x$, nên $(y x^{-1})^2 \equiv -1 \pmod p$. Do đó $-1$ là số chính phương modulo $p$, và $p \equiv 1 \pmod 4$.
:::

::: solution exr:oly-lte-two
Cho $n = 2^s m$ với $s \geq 1$ và $m$ lẻ. Khi đó
$$
a^n - b^n = (a^m - b^m)(a^m + b^m)(a^{2m} + b^{2m}) \cdots (a^{2^{s-1} m} + b^{2^{s-1} m}) .
$$
Theo trường hợp lẻ, $v_2(a^m - b^m) = v_2(a - b)$. Vì $a^m + b^m = (a + b)(a^{m-1} - \dots + b^{m-1})$ với $m$ số hạng lẻ ở thừa số thứ hai, nên $v_2(a^m + b^m) = v_2(a + b)$. Mỗi thừa số trong $s - 1$ thừa số cuối là tổng của hai số chính phương lẻ, do đó $2 \pmod 4$, và góp thêm 1. Tổng cộng là $v_2(a - b) + v_2(a + b) + s - 1$.
:::

::: solution exr:oly-imo1990
Theo @sec:oly-orders, $n$ lẻ với ước nguyên tố nhỏ nhất là 3. Theo @thm:oly-lte, $v_3(2^n + 1) = 1 + v_3(n)$, và số này phải ít nhất bằng $2 v_3(n)$, nên $v_3(n) = 1$. Viết $n = 3m$ với $3 \nmid m$, và giả sử $m > 1$ với ước nguyên tố nhỏ nhất $q \geq 5$. Cấp của 2 modulo $q$ chia hết $2n$ và $q - 1$. Các ước nguyên tố của $\gcd(2n, q - 1)$ là 2 và 3, mỗi số với số mũ một, nên cấp chia hết 6, và $q \mid 2^6 - 1 = 63$. Vậy $q = 7$, nhưng $2^n \not\equiv -1 \pmod 7$ theo @ex:oly-imo1964. Do đó $n = 3$, và $9 \mid 2^3 + 1$.
:::

::: solution exr:oly-imo2007
Đặt $M = 4ab - 1$. Vì $4ab \equiv 1$, nên $4b(4a^2 - 1) = 4a \cdot 4ab - 4b \equiv 4(a - b) \pmod M$. Vì $\gcd(M, 4b) = 1$, nên $M \mid (4a^2 - 1)^2$ cho $M \mid 16(a - b)^2$, do đó $M \mid (a - b)^2$. Giả sử $(a - b)^2 = k(4ab - 1)$ với $k \geq 1$, và chọn một cặp như vậy với $a > b$ và $a + b$ nhỏ nhất. Khi đó $a$ là một nghiệm của $t^2 - (2b + 4kb)t + b^2 + k = 0$. Nghiệm còn lại $a' = (b^2 + k)/a$ là một số nguyên dương. Vì $k < (a - b)^2 \leq a^2 - b^2$, ta được $a' < a$. Ngoài ra $a' \neq b$, vì $k > 0$. Vậy $\{a', b\}$ là một cặp nhỏ hơn, mâu thuẫn. Do đó $k = 0$ và $a = b$.
:::

::: solution exr:oly-pq
Đáp số là $(2, 2)$, $(2, 3)$ và $(3, 2)$. Nếu $p = 2$ và $q$ lẻ, thì $2^q \equiv 2 \pmod q$, nên $q \mid 4 + 2 = 6$ và $q = 3$. Nếu $p = q$ lẻ, thì $p^2 \mid 2^{p+1}$ là không thể. Cho $p \neq q$ đều lẻ. Modulo $q$, $2^p + 2 \equiv 0$, nên $2^{p-1} \equiv -1$. Như trong @exr:oly-n-divides-2n-plus-2, cấp của 2 modulo $q$ cho thấy $v_2(q - 1) > v_2(p - 1)$. Tương tự, $v_2(p - 1) > v_2(q - 1)$, mâu thuẫn.
:::

::: solution exr:oly-zsigmondy-source
Viết $2^d - 1 = 2^d (1 - 2^{-d})$. Vì $\sum_{d \mid n} \mu(n/d)\, d = \varphi(n)$,
$$
\Phi_n(2) = 2^{\varphi(n)} \prod_{d \mid n} (1 - 2^{-d})^{\mu(n/d)} .
$$
Các thừa số với $\mu(n/d) = -1$ đều lớn hơn 1. Các thừa số còn lại gộp chung thì ít nhất bằng $\prod_{d \geq 1} (1 - 2^{-d}) > 0.28$. Vậy $\Phi_n(2) > 0.28 \cdot 2^{\varphi(n)}$. Nếu $2^n - 1$ không có ước nguyên tố nguyên thủy, thì $\Phi_n(2) \mid P$ theo @prop:oly-zsigmondy-weak, nên $2^{\varphi(n)} < 3.6 P$. Với $\varphi(n) \geq P - 1$ điều này cho $P \leq 5$, rồi $\varphi(n) \leq 4$, nên $n \in \{3, 4, 5, 6, 8, 10, 12\}$. Các giá trị $\Phi_n(2)$ là $7, 5, 31, 3, 17, 11, 13$, và chỉ có $\Phi_6(2) = 3$ chia hết $P$. Bài báo của Zsigmondy xử lý mọi $b$ [@zsigmondy1892].
:::

::: solution exr:oly-markov-source
Với $p/q$ gần $\sqrt 2$, $p^2 - 2q^2$ là một số nguyên khác không, nên
$$
\left| \sqrt 2 - \frac pq \right| = \frac{|p^2 - 2q^2|}{q^2 (\sqrt 2 + p/q)} \geq \frac{1}{q^2 (\sqrt 2 + p/q)} .
$$
Khi $q$ lớn và phân số đủ gần, $\sqrt 2 + p/q$ nhỏ hơn $\sqrt 8 + \epsilon$. Các hằng số là $\sqrt{9 - 4/m^2}$, chúng tăng theo $m$ và dần tới 3.
:::

::: solution exr:oly-booker-source
$x^3 + y^3 = (x + y)(x^2 - xy + y^2) = 33 - z^3$, nên $d = x + y$ chia hết $33 - z^3$. Vì $x^2 - xy + y^2 = d^2 - 3xy$, ta được $xy = (d^2 - (33 - z^3)/d)/3$. Khi đó $x$ và $y$ là các nghiệm của $t^2 - dt + xy = 0$. Phép tìm kiếm thử từng $z$ và từng ước $d$, và kiểm tra xem biệt thức có là số chính phương hay không.
:::

::: solution exr:oly-compute-primitive
Có đúng một ước như vậy với 34 giá trị $n \leq 60$: $n = 2, 3, 4, 5, 7, 8, 9, 10, 12$ đến $22$, và $24, 26, 27, 30, 31, 32, 33, 34, 38, 40, 42, 46, 49, 54, 56$. Không có ước nào với $n = 6$. Với $n$ lẻ, $2 \equiv (2^{(n+1)/2})^2$ là số chính phương modulo $p$, nên cấp $n$ chia hết $(p - 1)/2$, và $p \equiv 1 \pmod{2n}$. Ví dụ, $2^{49} - 1$ có đúng một ước nguyên tố nguyên thủy là $4432676798593 = 1 + 98 \cdot 45231395904$.
:::

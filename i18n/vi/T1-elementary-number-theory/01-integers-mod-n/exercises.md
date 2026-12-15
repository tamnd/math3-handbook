---
title: Bài tập
source: content/T1-elementary-number-theory/01-integers-mod-n/exercises.md
source_hash: "5727dbd2"
translator: agent
reviewed_by: ""
---

::: exercise exr:zn-inverses {level=1}
Tìm nghịch đảo, hoặc chứng minh rằng không có nghịch đảo: $7$ modulo 31, $11$ modulo 26, $9$ modulo 40, và $12$ modulo 30.
:::

::: exercise exr:zn-solve-linear {level=1}
1. Giải $5x \equiv 3 \pmod{17}$, $12x \equiv 18 \pmod{30}$ và $14x \equiv 9 \pmod{21}$.
2. Chứng minh rằng $ab \equiv ac \pmod n$ khi và chỉ khi $b \equiv c \pmod{n/\gcd(a, n)}$.
:::

::: exercise exr:zn-small-tables {level=1}
Viết bảng nhân của $\mathbb{Z}/5\mathbb{Z}$ và $\mathbb{Z}/6\mathbb{Z}$. Đánh dấu các phần tử khả nghịch và các ước của không, và cho biết nghịch đảo của mỗi phần tử khả nghịch.
:::

::: exercise exr:zn-residue-systems {level=1}
Tập nào sau đây là hệ thặng dư đầy đủ modulo 7? Hãy giải thích cho từng tập.

1. $\{0, 8, 16, 24, 32, 40, 48\}$.
2. $\{1^2, 2^2, 3^2, 4^2, 5^2, 6^2, 7^2\}$.
3. $\{-3, -2, -1, 0, 1, 2, 3\}$.
:::

::: exercise exr:zn-crt-noncoprime {level=2}
Giải từng hệ sau, hoặc chứng minh rằng hệ vô nghiệm.

1. $x \equiv 5 \pmod{12}$, $x \equiv 11 \pmod{18}$.
2. $x \equiv 3 \pmod{10}$, $x \equiv 8 \pmod{15}$.
3. $x \equiv 1 \pmod 6$, $x \equiv 2 \pmod 4$.
:::

::: exercise exr:zn-square-roots-of-one {level=2}
Gọi $N(n)$ là số nghiệm của $x^2 \equiv 1 \pmod n$.

1. Chứng minh rằng $N(p^k) = 2$ với $p$ là số nguyên tố lẻ và $k \geq 1$.
2. Chứng minh rằng $N(2) = 1$, $N(4) = 2$ và $N(2^k) = 4$ với $k \geq 3$.
3. Tìm một công thức cho $N(n)$, và đối chiếu nó với @fig:zn-root-counts.
:::

::: exercise exr:zn-wilson-13 {level=2}
Không dùng máy tính, hãy tìm $10! \bmod 11$, $12! \bmod 13$ và $11! \bmod 13$. Dùng các cặp trong @fig:zn-wilson-pairs cho hai giá trị cuối.
:::

::: exercise exr:zn-half-factorial {level=2}
Cho $p$ là một số nguyên tố lẻ và $h = (p - 1)/2$. Ghép cặp $k$ với $p - k$ trong $(p - 1)!$ để chứng minh $(h!)^2 \equiv (-1)^{(p+1)/2} \pmod p$. Suy ra rằng $x^2 \equiv -1 \pmod p$ có nghiệm khi $p \equiv 1 \pmod 4$, và tìm một nghiệm với $p = 13$.
:::

::: exercise exr:zn-many-roots {level=2}
1. Chứng minh rằng $x^2 \equiv x \pmod 6$ có bốn nghiệm, mặc dù bậc là 2.
2. Tìm một đa thức bậc 2 nhận mọi lớp modulo 4 làm nghiệm. Tại sao điều này không mâu thuẫn với @thm:zn-lagrange?
:::

::: exercise exr:zn-idempotents {level=2}
Một lớp $e$ được gọi là lũy đẳng nếu $e^2 = e$. Tìm tất cả các lớp lũy đẳng modulo 10, 12 và 30. Dùng @prop:zn-root-count để chứng minh rằng có $2^r$ lớp như vậy khi $n$ có $r$ ước nguyên tố khác nhau.
:::

::: exercise exr:zn-power-chain {level=2}
1. Đếm số phép bình phương và số phép nhân của @alg:zn-power-mod với $e = 23$ và $e = 1000$.
2. Tính $x^{23}$ bằng sáu phép nhân theo một dãy số mũ.
3. Tính $3^{2002} \bmod 100$ bằng tay, trước hết bằng định lý Euler, rồi bằng cách bình phương liên tiếp.
:::

::: exercise exr:zn-hensel-singular {level=3}
Tìm tất cả các nghiệm của $x^3 \equiv 1$ modulo 3, 9 và 27. Dùng đạo hàm để giải thích tại sao nghiệm modulo 3 không nâng lên đúng một nghiệm modulo 9, như @thm:zn-hensel sẽ cho đối với một nghiệm đơn.
:::

::: exercise exr:zn-wolstenholme {level=3}
Cho $p \geq 5$ là một số nguyên tố. Chứng minh rằng tử số của
$$ 1 + \frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{p - 1} $$
chia hết cho $p^2$. Đây là định lý Wolstenholme.
:::

::: exercise exr:zn-product-of-units {level=3}
Cho $n \geq 3$. Chứng minh rằng tích của tất cả các phần tử khả nghịch modulo $n$ đồng dư với tích các nghiệm của $x^2 \equiv 1 \pmod n$. Tính cả hai tích với $n = 15$ và $n = 18$.
:::

::: exercise exr:zn-gauss-product {level=4 source=gauss1801}
Trong *Disquisitiones*, Gauss đã chứng minh rằng tích của tất cả các phần tử khả nghịch modulo $n \geq 3$ bằng $-1$ nếu $n$ là 4, $p^k$ hoặc $2p^k$ với $p$ là một số nguyên tố lẻ, và bằng $+1$ trong các trường hợp còn lại. Hãy chứng minh điều này bằng @exr:zn-product-of-units và @exr:zn-square-roots-of-one.
:::

::: exercise exr:zn-wilson-history {level=4 source=weil1984}
Edward Waring công bố định lý Wilson năm 1770 mà không có chứng minh, và Lagrange chứng minh nó năm 1771. Chứng minh của Lagrange so sánh các hệ số của $(x + 1)(x + 2) \cdots (x + p - 1)$ với các hệ số của $x^{p-1} - 1$. Chứng minh rằng các tổng đối xứng sơ cấp $e_j$ của $1, 2, \dots, p - 1$ thỏa mãn $e_j \equiv 0 \pmod p$ với $1 \leq j \leq p - 2$, và suy ra định lý Wilson từ $e_{p-1} = (p - 1)!$.
:::

::: exercise exr:zn-roots-compute {level=2 compute=true}
Viết một chương trình đếm số nghiệm của $x^2 \equiv a \pmod n$ với mọi $n \leq 200$ và mọi $a$. Dùng @prop:zn-root-count để tính mỗi số đếm từ các số đếm modulo lũy thừa của số nguyên tố, và so sánh với cách đếm trực tiếp. Với $n$ nào thì $x^2 \equiv 1$ có nhiều nghiệm nhất? Cặp $(n, a)$ nào cho nhiều nghiệm nhất?
:::

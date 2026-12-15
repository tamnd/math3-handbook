---
title: Bài tập
source: content/T1-elementary-number-theory/02-primitive-roots/exercises.md
source_hash: "47ccd296"
translator: agent
reviewed_by: ""
---

::: exercise exr:ord-by-hand {level=1}
Hãy tìm cấp của 2, 3 và 5 modulo 17, và cấp của 3 và 7 modulo 20. Dùng @prop:ord-divides để chỉ phải tính các lũy thừa có số mũ chia hết $\varphi(n)$.
:::

::: exercise exr:ord-find-roots {level=1}
Hãy tìm tất cả các căn nguyên thủy modulo 13, modulo 17 và modulo 25. Với mỗi môđun, kiểm tra rằng số căn nguyên thủy bằng $\varphi(\varphi(n))$.
:::

::: exercise exr:ord-small-periods {level=1}
Hãy tìm chu kỳ thập phân của $1/7$, $1/13$ và $1/17$. Viết biểu diễn thập phân của $2/7, 3/7, \dots, 6/7$, và giải thích vì sao chúng dùng cùng sáu chữ số theo cùng một thứ tự vòng.
:::

::: exercise exr:ord-index-solve {level=1}
Dùng các chỉ số theo cơ số 2 modulo 13 trong @fig:ord-index-table để giải $x^2 \equiv 10 \pmod{13}$ và $5^x \equiv 8 \pmod{13}$.
:::

::: exercise exr:ord-product-roots {level=2}
Cho $p > 3$ là một số nguyên tố. Chứng minh rằng tích của tất cả các căn nguyên thủy modulo $p$ nằm trong $1, \dots, p - 1$ là $\equiv 1 \pmod p$. Điều gì xảy ra với $p = 3$?
:::

::: exercise exr:ord-inverse-order {level=2}
Cho $n \geq 3$ và $\gcd(a, n) = 1$. Chứng minh rằng $\operatorname{ord}_n(n - 1) = 2$ và $\operatorname{ord}_n(a^{-1}) = \operatorname{ord}_n(a)$. Nếu $\operatorname{ord}_n(a)$ lẻ thì $\operatorname{ord}_n(-a)$ bằng bao nhiêu?
:::

::: exercise exr:ord-fifth-powers {level=2}
Dùng @thm:ord-power-residue để chứng minh rằng $x^5 \equiv 3 \pmod{11}$ vô nghiệm, còn $x^3 \equiv 3 \pmod{11}$ có đúng một nghiệm. Hãy tìm nghiệm đó. Có bao nhiêu lớp modulo 11 là lũy thừa bậc năm của các phần tử khả nghịch?
:::

::: exercise exr:ord-fermat-primes {level=2}
Cho $p = 2^{2^m} + 1$ là một số nguyên tố, với $m \geq 1$. Chứng minh rằng một phần tử khả nghịch modulo $p$ là căn nguyên thủy khi và chỉ khi nó không là số chính phương modulo $p$, và tìm số các căn nguyên thủy. Kiểm tra rằng 3 là một căn nguyên thủy modulo 17. (Chương 4 chỉ ra rằng 3 là căn nguyên thủy modulo mọi số nguyên tố như vậy.)
:::

::: exercise exr:ord-order-crt {level=2}
Cho $\gcd(m, n) = 1$ và $\gcd(a, mn) = 1$. Chứng minh rằng $\operatorname{ord}_{mn}(a) = \operatorname{lcm}(\operatorname{ord}_m(a), \operatorname{ord}_n(a))$. Hãy tìm $\operatorname{ord}_{91}(2)$ và $\operatorname{ord}_{143}(3)$.
:::

::: exercise exr:ord-safe-prime {level=3}
Cho $p$ và $q = 2p + 1$ là các số nguyên tố lẻ. Chứng minh rằng mỗi $a$ với $1 < a < q - 1$ có cấp $p$ hoặc $2p$ modulo $q$, và trong hai số $a$ và $-a$ có đúng một số là căn nguyên thủy modulo $q$. Kiểm tra điều này với $q = 23$ và $a = 5$.
:::

::: exercise exr:ord-power-sums {level=3}
Cho $p$ là một số nguyên tố và $k \geq 1$. Chứng minh rằng
$$
1^k + 2^k + \dots + (p - 1)^k \equiv \begin{cases} -1 \pmod p & \text{if } (p - 1) \mid k, \\ 0 \pmod p & \text{otherwise.} \end{cases}
$$
:::

::: exercise exr:ord-universal-exponent {level=3}
1. Chứng minh rằng $\lambda_C(n) \mid \varphi(n)$ với mọi $n \geq 2$, và $\lambda_C(n)$ chẵn với $n \geq 3$.
2. Chứng minh rằng $\lambda_C(n) = 2$ khi và chỉ khi $n$ là 3, 4, 6, 8, 12 hoặc 24. Như vậy, với $n \geq 2$, $a^2 \equiv 1 \pmod n$ với mọi phần tử khả nghịch $a$ khi và chỉ khi $n \mid 24$.
:::

::: exercise exr:ord-midy {level=3}
1. Cho $\gcd(n, 10) = 1$ và $\gcd(a, n) = 1$. Chứng minh rằng chu kỳ thập phân của $a/n$ là $\operatorname{ord}_n(10)$. Hãy tìm chu kỳ của $1/49$ và $1/77$.
2. Cho $p$ là một số nguyên tố có chu kỳ thập phân $2k$ chẵn. Chứng minh rằng $10^k \equiv -1 \pmod p$. Từ đó suy ra rằng hai nửa của khối chữ số của $1/p$ có tổng bằng $10^k - 1$, như $142 + 857 = 999$ với $p = 7$.
:::

::: exercise exr:ord-hooley {level=4 source=hooley1967}
Hooley đã chứng minh rằng, với giả thiết giả thuyết Riemann tổng quát, số các số nguyên tố $p \leq x$ nhận 2 làm căn nguyên thủy xấp xỉ bằng $A \cdot x/\log x$, với $A = \prod_q \bigl(1 - \frac{1}{q(q - 1)}\bigr)$ lấy trên mọi số nguyên tố $q$. Hãy tính $A$ từ các số nguyên tố nhỏ hơn 1000, và so sánh với tỉ lệ 37.6% các số nguyên tố nhỏ hơn $10^5$ nhận 2 làm căn nguyên thủy. Hãy giải thích thừa số ứng với $q$: 2 không là căn nguyên thủy modulo $p$ vì lý do $q$ khi $q \mid p - 1$ và 2 là một thặng dư lũy thừa bậc $q$.
:::

::: exercise exr:ord-heath-brown {level=4 source=heathbrown1986}
Heath-Brown đã chứng minh rằng có nhiều nhất hai số nguyên tố không thỏa mãn giả thuyết Artin.

1. Suy ra rằng ít nhất một trong các số 2, 3 và 5 là căn nguyên thủy modulo vô hạn số nguyên tố.
2. Cho $p$ là một số nguyên tố lẻ và $a$, $b$ là các phần tử khả nghịch modulo $p$ không phải số chính phương. Dùng chỉ số, chứng minh rằng $ab$ là số chính phương. Như vậy nhiều nhất hai trong các số $a$, $b$ và $ab$ là căn nguyên thủy modulo $p$.
:::

::: exercise exr:ord-diffie-hellman-paper {level=4 source=diffie1976}
Diffie và Hellman đề xuất phương pháp trao đổi khóa của họ năm 1976. Hãy giải thích vì sao một người nghe lén tính được chỉ số modulo $p$ thì có thể tìm ra khóa. Chưa ai biết liệu một người nghe lén tìm được $g^{ab}$ từ $p$, $g$, $g^a$ và $g^b$ thì có tính được chỉ số hay không. Sau đó hãy thực hiện trao đổi khóa với $p = 101$ và $g = 2$, với các số bí mật $a = 37$ và $b = 58$.
:::

::: exercise exr:ord-least-roots-compute {level=2 compute=true}
Dùng hàm `PrimitiveRoot` của `modarith`, hãy tính căn nguyên thủy nhỏ nhất của mỗi số nguyên tố nhỏ hơn $10^5$. Số nguyên tố nào có căn nguyên thủy nhỏ nhất lớn nhất? Với tỉ lệ bao nhiêu các số nguyên tố thì căn đó bằng 2, và tỉ lệ này so với hằng số $0.3739558$ của @sec:ord-decimals thế nào? Sau đó hãy tính tỉ lệ các số nguyên tố nhỏ hơn $10^5$ nhận 10 làm căn nguyên thủy.
:::

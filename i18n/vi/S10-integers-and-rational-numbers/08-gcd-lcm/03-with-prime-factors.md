---
title: "Dùng thừa số nguyên tố"
source: content/S10-integers-and-rational-numbers/08-gcd-lcm/03-with-prime-factors.md
source_hash: "2634d06b"
translator: agent
reviewed_by: ""
---

Các danh sách ước và bội dùng được cho các số nhỏ. Với $\gcd(360, 84)$, các danh sách rất dài. [[factorization-into-primes|Phân tích ra thừa số nguyên tố]] cho một cách nhanh hơn. Viết $360 = 2^3 \times 3^2 \times 5$ và $84 = 2^2 \times 3 \times 7$. Theo Chương 7, một ước chung chỉ có thể dùng các số nguyên tố có trong cả hai số, và mỗi số nguyên tố không nhiều lần hơn trong mỗi số. Vậy ước chung lớn nhất lấy các số nguyên tố chung, mỗi số với số lần nhiều nhất có thể: $2^2 \times 3 = 12$.

@fig:gcl-primes đặt các số nguyên tố vào hai vòng tròn. Các số nguyên tố chung nằm trong phần chung. Tích của chúng là ước chung lớn nhất. Tích của tất cả các số trong hình là bội chung nhỏ nhất: $2^3 \times 3^2 \times 5 \times 7 = 2520$.

::: figure fig:gcl-primes {fig=s10-gcl-primes width=0.55}
Các số nguyên tố của $360 = 2^3 \times 3^2 \times 5$ và của $84 = 2^2 \times 3 \times 7$. Phần chung chứa các số nguyên tố chung 2, 2 và 3. Tích của chúng là $\gcd(360, 84) = 12$. Tích của tất cả các số nguyên tố trong hình là $\operatorname{lcm}(360, 84) = 2520$.
:::

::: proposition prop:gcl-exponents (Ước chung lớn nhất và bội chung nhỏ nhất từ các số mũ)
Viết phân tích ra thừa số nguyên tố của $a$ và $b$. Khi đó:

1. $\gcd(a, b)$ là tích của các số nguyên tố có trong cả hai phân tích, mỗi số với số mũ nhỏ hơn trong hai số mũ của nó;
2. $\operatorname{lcm}(a, b)$ là tích của các số nguyên tố có trong ít nhất một phân tích, mỗi số với số mũ lớn hơn trong hai số mũ của nó.

Một số nguyên tố vắng mặt trong một phân tích có số mũ 0 ở đó.
:::

::: proof
Theo Chương 7, $d$ chia hết $a$ khi và chỉ khi mỗi số nguyên tố có mặt trong $d$ không nhiều lần hơn trong $a$. Vậy $d$ chia hết cả $a$ và $b$ khi mỗi số mũ của $d$ không lớn hơn số mũ nhỏ hơn trong $a$ và $b$. Số $d$ lớn nhất như vậy dùng đúng số mũ nhỏ hơn cho mỗi số nguyên tố. Tương tự, cả $a$ và $b$ đều chia hết $m$ khi mỗi số mũ của $m$ không nhỏ hơn số mũ lớn hơn trong hai số mũ. Số $m$ nhỏ nhất như vậy dùng đúng số mũ lớn hơn.
:::

::: proposition prop:gcl-product (Ước chung lớn nhất nhân bội chung nhỏ nhất)
Với mọi số $a$ và $b$, $\gcd(a, b) \times \operatorname{lcm}(a, b) = a \times b$.
:::

::: proof
Hãy nhìn một số nguyên tố. Giả sử nó có số mũ $i$ trong $a$ và $j$ trong $b$. Trong $\gcd(a, b)$ nó có số mũ nhỏ hơn trong $i$ và $j$, và trong $\operatorname{lcm}(a, b)$ nó có số mũ lớn hơn. Số nhỏ hơn cộng số lớn hơn bằng $i + j$. Vậy số nguyên tố đó có số mũ $i + j$ ở cả hai vế của đẳng thức. Điều này đúng với mọi số nguyên tố, nên hai vế bằng nhau.
:::

::: example ex:gcl-exponents (Dùng các số mũ)
1. $12 = 2^2 \times 3$ và $18 = 2 \times 3^2$. Khi đó $\gcd(12, 18) = 2 \times 3 = 6$ và $\operatorname{lcm}(12, 18) = 2^2 \times 3^2 = 36$. Kiểm tra: $6 \times 36 = 216 = 12 \times 18$.
2. $\gcd(360, 84) = 12$ và $\operatorname{lcm}(360, 84) = 2520$. Kiểm tra: $12 \times 2520 = 30{,}240 = 360 \times 84$.
3. $45 = 3^2 \times 5$ và $28 = 2^2 \times 7$ không có số nguyên tố chung, nên $\gcd(45, 28) = 1$ và $\operatorname{lcm}(45, 28) = 45 \times 28 = 1260$.
:::

::: example ex:gcl-exponents-non (Một ví dụ sai)
Ben tìm $\gcd(12, 18)$ bằng các số mũ lớn hơn: $2^2 \times 3^2 = 36$. Nhưng 36 không chia hết 12, nên nó không thể là một ước chung. Các số mũ lớn hơn cho bội chung nhỏ nhất. Ước chung lớn nhất dùng các số mũ nhỏ hơn.
:::

## Cách làm: dùng thừa số nguyên tố

::: example ex:gcl-method-primes (Ước chung lớn nhất và bội chung nhỏ nhất của 120 và 252)
Tìm $\gcd(120, 252)$ và $\operatorname{lcm}(120, 252)$.

Bước 1. Viết các phân tích ra thừa số nguyên tố: $120 = 2^3 \times 3 \times 5$ và $252 = 2^2 \times 3^2 \times 7$.

Bước 2. Lập một bảng các số mũ. Với 2: 3 và 2. Với 3: 1 và 2. Với 5: 1 và 0. Với 7: 0 và 1.

Bước 3. Lấy các số mũ nhỏ hơn cho ước chung lớn nhất: $2^2 \times 3 = 12$.

Bước 4. Lấy các số mũ lớn hơn cho bội chung nhỏ nhất: $2^3 \times 3^2 \times 5 \times 7 = 2520$.

Bước 5. Kiểm tra bằng @prop:gcl-product: $12 \times 2520 = 30{,}240$ và $120 \times 252 = 30{,}240$.
:::

::: pitfall pit:gcl-missing-prime (Đừng bỏ sót một số nguyên tố khỏi bội chung nhỏ nhất)
Một số nguyên tố chỉ có trong một trong hai số thì không có trong ước chung lớn nhất, nhưng có trong bội chung nhỏ nhất. Trong ví dụ trên, 5 và 7 mỗi số chỉ có trong một số. Chúng phải có trong bội chung nhỏ nhất, nếu không bội chung nhỏ nhất sẽ không phải là bội của cả hai số.
:::

::: check chk:gcl-with-prime-factors
1. Tìm $\gcd(2^3 \times 3^2, 2 \times 3^3 \times 5)$ và bội chung nhỏ nhất của cùng hai số đó.
2. Dùng thừa số nguyên tố để tìm $\gcd(90, 84)$ và $\operatorname{lcm}(90, 84)$.
3. $\gcd(a, b) = 4$ và $a \times b = 960$. Tìm $\operatorname{lcm}(a, b)$.
4. Vì sao ước chung lớn nhất dùng số mũ nhỏ hơn mà không dùng số mũ lớn hơn?
:::

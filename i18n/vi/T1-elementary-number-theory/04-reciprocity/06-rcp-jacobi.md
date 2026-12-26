---
title: Ký hiệu Jacobi
source: content/T1-elementary-number-theory/04-reciprocity/06-rcp-jacobi.md
source_hash: "b6ecd50e"
translator: agent
reviewed_by: ""
---

Phương pháp của @sec:rcp-statement phân tích số ở trên ra thừa số ở mỗi bước. Với các số có hàng trăm chữ số, điều đó không làm được. Mở rộng của Jacobi cho ký hiệu này bỏ đi bước phân tích: luật vẫn đúng cho các số trên và số dưới lẻ không phải số nguyên tố, nên ta có thể lật mà không cần phân tích.

::: definition def:rcp-jacobi
Cho $n$ là một số nguyên dương lẻ với các thừa số nguyên tố $n = p_1 p_2 \cdots p_r$, mỗi thừa số lặp lại đúng số lần nó chia hết $n$. Với một số nguyên $a$, **ký hiệu Jacobi** là
$$
\left(\frac{a}{n}\right) = \left(\frac{a}{p_1}\right) \left(\frac{a}{p_2}\right) \cdots \left(\frac{a}{p_r}\right),
$$
một tích các ký hiệu Legendre, với $\left(\frac{a}{1}\right) = 1$.
:::

::: lean def:rcp-jacobi
:::

Với $n$ nguyên tố, nó là ký hiệu Legendre. Ví dụ, $\left(\frac{2}{15}\right) = \left(\frac{2}{3}\right)\left(\frac{2}{5}\right) = (-1)(-1) = 1$.

::: pitfall pit:rcp-jacobi-not-square (Ký hiệu Jacobi bằng 1 không cho một số chính phương)
Nếu $\left(\frac{a}{n}\right) = -1$, thì $a$ là một phi thặng dư modulo một $p_i$ nào đó, nên nó không là số chính phương modulo $n$. Nhưng $\left(\frac{a}{n}\right) = 1$ không làm cho $a$ là số chính phương. Bình phương của các phần tử khả nghịch modulo 15 là 1 và 4, nên 2 không là số chính phương modulo 15, dù $\left(\frac{2}{15}\right) = 1$. Hai dấu trừ triệt tiêu nhau.
:::

## Các quy tắc

Hai sự kiện về các số lẻ $u$ và $v$ chuyển các quy tắc từ số nguyên tố sang mọi số lẻ:
$$
\frac{uv - 1}{2} \equiv \frac{u - 1}{2} + \frac{v - 1}{2}, \qquad \frac{u^2 v^2 - 1}{8} \equiv \frac{u^2 - 1}{8} + \frac{v^2 - 1}{8} \pmod 2.
$$
Với sự kiện thứ nhất, $(uv - 1) - (u - 1) - (v - 1) = (u - 1)(v - 1)$ chia hết cho 4. Với sự kiện thứ hai, $(u^2 - 1)(v^2 - 1)$ chia hết cho $8 \cdot 8$. Theo quy nạp, $\frac{n - 1}{2} \equiv \sum_i \frac{p_i - 1}{2}$ và $\frac{n^2 - 1}{8} \equiv \sum_i \frac{p_i^2 - 1}{8}$ modulo 2.

::: proposition prop:rcp-jacobi-rules (Các quy tắc của ký hiệu Jacobi)
Cho $m$ và $n$ là các số nguyên dương lẻ, và $a$, $b$ là các số nguyên.

1. $\left(\frac{a}{n}\right)$ chỉ phụ thuộc vào $a$ modulo $n$. Nó bằng 0 khi $\gcd(a, n) > 1$, và bằng $\pm 1$ trong trường hợp còn lại.
2. $\left(\frac{ab}{n}\right) = \left(\frac{a}{n}\right)\left(\frac{b}{n}\right)$ và $\left(\frac{a}{mn}\right) = \left(\frac{a}{m}\right)\left(\frac{a}{n}\right)$.
3. $\left(\frac{-1}{n}\right) = (-1)^{(n-1)/2}$ và $\left(\frac{2}{n}\right) = (-1)^{(n^2-1)/8}$.
:::

::: proof
Phần 1 và 2 suy ra từ các quy tắc tương ứng cho mỗi ký hiệu Legendre và từ định nghĩa. Với phần 3, $\left(\frac{-1}{n}\right) = \prod_i (-1)^{(p_i-1)/2} = (-1)^{\sum_i (p_i - 1)/2} = (-1)^{(n-1)/2}$, theo @thm:qres-supplements và sự kiện thứ nhất. Sự kiện thứ hai cho công thức với 2 theo cùng cách.
:::

::: lean prop:rcp-jacobi-rules
:::

::: theorem thm:rcp-jacobi-reciprocity (Luật thuận nghịch cho ký hiệu Jacobi)
Cho $m$ và $n$ là các số nguyên dương lẻ với $\gcd(m, n) = 1$. Khi đó
$$
\left(\frac{m}{n}\right) \left(\frac{n}{m}\right) = (-1)^{\frac{m-1}{2} \cdot \frac{n-1}{2}}.
$$
:::

::: proof
Viết $m = p_1 \cdots p_r$ và $n = q_1 \cdots q_s$ với các số nguyên tố, mọi $p_i \neq q_j$. Theo phần 2 của @prop:rcp-jacobi-rules và @thm:rcp-reciprocity,
$$
\left(\frac{m}{n}\right) \left(\frac{n}{m}\right) = \prod_{i,j} \left(\frac{p_i}{q_j}\right)\left(\frac{q_j}{p_i}\right) = (-1)^{E}, \qquad E = \sum_{i,j} \frac{p_i - 1}{2} \cdot \frac{q_j - 1}{2} = \Bigl(\sum_i \frac{p_i - 1}{2}\Bigr) \Bigl(\sum_j \frac{q_j - 1}{2}\Bigr).
$$
Theo sự kiện thứ nhất, $E \equiv \frac{m-1}{2} \cdot \frac{n-1}{2} \pmod 2$.
:::

::: lean thm:rcp-jacobi-reciprocity
:::

## Thuật toán

Với các quy tắc này, một ký hiệu Jacobi được tính giống như một ước chung lớn nhất: rút gọn, tách các thừa số 2, và lật.

::: algorithm alg:rcp-jacobi (Ký hiệu Jacobi bằng luật thuận nghịch)
1. cho một số lẻ $n > 0$ và một số nguyên $a$
2. đặt $a = a \bmod n$ và $t = 1$
3. khi $a \neq 0$
4. | khi $a$ chẵn, thay $a$ bằng $a/2$, và đổi dấu $t$ nếu $n \equiv 3$ hoặc $5 \pmod 8$
5. | đổi chỗ $a$ và $n$; đổi dấu $t$ nếu cả hai đều $\equiv 3 \pmod 4$
6. | thay $a$ bằng $a \bmod n$
7. trả về $t$ nếu $n = 1$, và 0 trong trường hợp còn lại
:::

Bước 4 dùng $\left(\frac{2}{n}\right)$, bước 5 dùng @thm:rcp-jacobi-reciprocity, và bước 6 dùng phần 1 của @prop:rcp-jacobi-rules. Khi vòng lặp kết thúc, $n$ là $\gcd(a, n)$ của đầu vào, nên kết quả là 0 khi và chỉ khi số này khác 1. Số ở dưới giảm ít nhất một nửa sau hai vòng. Gọi $n$ là số ở dưới khi bắt đầu một vòng và $a'$ là phần lẻ của số ở trên. Sau vòng này, số ở dưới là $a'$ và số ở trên là $n \bmod a'$. Sau vòng tiếp theo, số ở dưới không vượt quá $n \bmod a'$, số này nhỏ hơn $a'$ và không vượt quá $n - a'$, do đó nhỏ hơn $n/2$. Vậy thuật toán cần khoảng $2 \log_2 n$ vòng, giống thuật toán Euclid. Gói `qres` cài đặt nó.

```go file=examples/T1/qres/jacobi.go region=jacobi
    a %= n
    t := 1
    for a != 0 {
        for a%2 == 0 {
            a /= 2
            if r := n % 8; r == 3 || r == 5 {
                t = -t // (2/n) = -1
            }
        }
        a, n = n, a // reciprocity
        if a%4 == 3 && n%4 == 3 {
            t = -t
        }
        a %= n
    }
    if n == 1 {
        return t
    }
    return 0 // gcd(a, n) > 1
```

::: example ex:rcp-jacobi-1001
Tính $\left(\frac{1001}{9907}\right)$, trong đó 9907 là số nguyên tố và $1001 = 7 \cdot 11 \cdot 13$. Ta không bao giờ dùng phân tích này. Vì $1001 \equiv 1 \pmod 4$, ta lật: $\left(\frac{9907}{1001}\right) = \left(\frac{898}{1001}\right)$. Khi đó $898 = 2 \cdot 449$ và $1001 \equiv 1 \pmod 8$, nên ký hiệu này bằng $\left(\frac{449}{1001}\right)$. Các lần lật tiếp theo đổi chỗ $449$ và $1001$, rồi $103$ và $449$, rồi $37$ và $103$, rồi $29$ và $37$. Trong mỗi cặp có ít nhất một số $\equiv 1 \pmod 4$, nên không có lần đổi dấu nào:
$$
\left(\frac{449}{1001}\right) = \left(\frac{103}{449}\right) = \left(\frac{37}{103}\right) = \left(\frac{29}{37}\right) = \left(\frac{8}{29}\right) = \left(\frac{2}{29}\right)^3 = -1,
$$
vì $29 \equiv 5 \pmod 8$. Vậy 1001 không là số chính phương modulo 9907. @fig:rcp-jacobi-steps so sánh các bước với thuật toán Euclid cho cùng cặp số.
:::

::: figure fig:rcp-jacobi-steps {fig=t1-rcp-jacobi-steps width=0.9}
Bên trái: các cặp số của @alg:rcp-jacobi với $\left(\frac{1001}{9907}\right)$, cùng dấu $t$ sau mỗi bước. Bên phải: thuật toán Euclid cho $\gcd(9907, 1001)$. Cả hai đều chỉ cần vài bước cùng loại.
:::

Ký hiệu Jacobi là công cụ của Chương 11: với $n$ nguyên tố, tiêu chuẩn Euler cho $a^{(n-1)/2} \equiv \left(\frac{a}{n}\right) \pmod n$, và với hầu hết các $n$ hợp số, điều này sai với nhiều $a$. Đó là phép thử Solovay-Strassen.

::: check chk:rcp-jacobi
1. Hãy tính $\left(\frac{21}{55}\right)$ bằng các quy tắc, và bằng định nghĩa từ $55 = 5 \cdot 11$.
2. Hãy tính $\left(\frac{2}{21}\right)$. 2 có là số chính phương modulo 21 không?
3. Vì sao số ở dưới của một ký hiệu Jacobi phải lẻ và dương?
:::

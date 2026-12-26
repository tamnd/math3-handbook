---
title: Ký hiệu Legendre và tiêu chuẩn Euler
source: content/T1-elementary-number-theory/03-quadratic-residues/02-qres-euler.md
source_hash: "9a20bae4"
translator: agent
reviewed_by: ""
---

Legendre viết câu trả lời cho câu hỏi “$a$ có là số chính phương modulo $p$ không?” dưới dạng một số.

::: definition def:qres-legendre (Ký hiệu Legendre)
Cho $p$ là một số nguyên tố lẻ và $a$ là một số nguyên. **Ký hiệu Legendre** của $a$ modulo $p$ là
$$
\left(\frac{a}{p}\right) = \begin{cases} 1 & \text{if } a \text{ is a quadratic residue modulo } p, \\ -1 & \text{if } a \text{ is a quadratic nonresidue modulo } p, \\ 0 & \text{if } p \mid a. \end{cases}
$$
:::

::: lean def:qres-legendre
:::

Ký hiệu này không phải là một phân số, và được đọc là “$a$ trên $p$”. Nó chỉ phụ thuộc vào $a \bmod p$. Với nó, phương trình đồng dư $x^2 \equiv a \pmod p$ có đúng $1 + \left(\frac{a}{p}\right)$ nghiệm modulo $p$, theo @prop:qres-half: hai nghiệm với một thặng dư, không nghiệm nào với một phi thặng dư, và một nghiệm, $x \equiv 0$, khi $p \mid a$.

Để tính một ký hiệu từ định nghĩa, ta phải tìm một căn bậc hai. Euler tìm ra một phép thử chỉ với một lũy thừa, nay gọi là **tiêu chuẩn Euler**.

::: theorem thm:qres-euler-criterion (Tiêu chuẩn Euler)
Cho $p$ là một số nguyên tố lẻ và $a$ là một số nguyên. Khi đó
$$
\left(\frac{a}{p}\right) \equiv a^{(p-1)/2} \pmod p.
$$
:::

::: proof
Nếu $p \mid a$, cả hai vế đều $\equiv 0$. Cho $p \nmid a$ và $b = a^{(p-1)/2}$. Khi đó $b^2 = a^{p-1} \equiv 1$ theo định lý Fermat nhỏ, nên $b \equiv 1$ hoặc $b \equiv -1$ theo @prop:qres-half. Nếu $a \equiv x^2$ là một thặng dư, thì $b \equiv x^{p-1} \equiv 1$. Vậy $(p - 1)/2$ thặng dư là nghiệm của $x^{(p-1)/2} - 1$. Theo @thm:zn-lagrange, đa thức này có nhiều nhất $(p - 1)/2$ nghiệm modulo $p$, nên không phi thặng dư nào là nghiệm. Do đó, với một phi thặng dư $a$, $b \not\equiv 1$, và $b \equiv -1$.
:::

::: lean thm:qres-euler-criterion
:::

Chứng minh không dùng căn nguyên thủy. Với một căn nguyên thủy $g$, tiêu chuẩn cũng rõ ràng: $g^{(p-1)/2} \equiv -1$, vì bình phương của nó là 1 và nó khác 1, nên $(g^k)^{(p-1)/2} \equiv (-1)^k$. Giá trị này là $1$ với $k$ chẵn và $-1$ với $k$ lẻ, như @prop:qres-even-index nói. @fig:qres-euler minh họa tiêu chuẩn modulo 11.

::: figure fig:qres-euler {fig=t1-qres-euler width=0.7}
Tiêu chuẩn Euler modulo 11. Với mỗi $a$, thanh dọc cho thấy $a^5 \bmod 11$, là $1$ hoặc $10 \equiv -1$. Các thanh hướng lên tại 1, 3, 4, 5 và 9, các số chính phương modulo 11.
:::

::: example ex:qres-euler-19 (5 có là số chính phương modulo 19 không?)
Ta tính $5^9 \bmod 19$ bằng bình phương lặp: $5^2 = 25 \equiv 6$, $5^4 \equiv 36 \equiv 17$ và $5^8 \equiv 289 \equiv 4$. Vậy $5^9 = 5^8 \cdot 5 \equiv 20 \equiv 1$, và $\left(\frac{5}{19}\right) = 1$. Thật vậy, $9^2 = 81 = 4 \cdot 19 + 5$. Tiêu chuẩn Euler nói rằng có một căn, nhưng không cho ra căn đó; @sec:qres-roots tìm nó.
:::

Các quy tắc của @prop:qres-even-index trở thành một công thức.

::: proposition prop:qres-multiplicative (Ký hiệu Legendre có tính nhân)
Cho $p$ là một số nguyên tố lẻ và $a$, $b$ là các số nguyên. Khi đó
$$
\left(\frac{ab}{p}\right) = \left(\frac{a}{p}\right) \left(\frac{b}{p}\right),
$$
và $\left(\frac{a}{p}\right) = \left(\frac{b}{p}\right)$ khi $a \equiv b \pmod p$. Ngoài ra $\sum_{a=0}^{p-1} \left(\frac{a}{p}\right) = 0$.
:::

::: proof
Theo tiêu chuẩn Euler, cả hai vế của công thức đều $\equiv (ab)^{(p-1)/2} = a^{(p-1)/2} b^{(p-1)/2}$ modulo $p$. Cả hai đều thuộc $0, 1, -1$, và hai số trong đó đồng dư modulo $p \geq 3$ thì bằng nhau. Khẳng định thứ hai đúng vì ký hiệu phụ thuộc vào lớp của $a$. Tổng có $(p - 1)/2$ số hạng bằng 1 và $(p - 1)/2$ số hạng bằng $-1$, theo @prop:qres-half.
:::

::: lean prop:qres-multiplicative
:::

Vậy ký hiệu của một tích là tích các ký hiệu, và chỉ cần biết $\left(\frac{q}{p}\right)$ với $q = -1$ và các số nguyên tố $q$. Chẳng hạn, $\left(\frac{12}{13}\right) = \left(\frac{4}{13}\right) \left(\frac{3}{13}\right) = \left(\frac{3}{13}\right)$, vì $\left(\frac{b^2}{p}\right) = 1$ với $p \nmid b$. Và $\left(\frac{3}{13}\right) = 1$, vì $3^6 = 729 = 56 \cdot 13 + 1$. Chương 4 tính $\left(\frac{q}{p}\right)$ với các số nguyên tố $q$ bằng luật thuận nghịch bậc hai. Theo ngôn ngữ [[unit-mod-n|phần tử khả nghịch]], mệnh đề nói rằng $a \mapsto \left(\frac{a}{p}\right)$ ánh xạ các phần tử khả nghịch modulo $p$ lên $\{1, -1\}$ và bảo toàn tích.

## Một thuật toán

Tiêu chuẩn Euler cho một thuật toán không cần bảng và không cần tìm kiếm.

::: algorithm alg:qres-legendre (Ký hiệu Legendre bằng tiêu chuẩn Euler)
1. cho một số nguyên tố lẻ $p$ và một số nguyên $a$
2. tính $r = a^{(p-1)/2} \bmod p$ bằng bình phương lặp
3. nếu $r = 0$, trả về 0; nếu $r = 1$, trả về 1; nếu không thì $r = p - 1$, và trả về $-1$
:::

Nó tốn một lũy thừa, khoảng $2 \log_2 p$ phép nhân modulo $p$ (@prop:zn-power-cost). Gói `qres` cài đặt nó bằng `PowMod` của gói `modarith`.

```go file=examples/T1/qres/qres.go region=legendre
    r := modarith.PowMod(a%p, (p-1)/2, p) // Euler's criterion
    switch r {
    case 0:
        return 0
    case 1:
        return 1
    }
    return -1 // r = p - 1
```

Các phép kiểm thử so sánh `Legendre` với `big.Jacobi` của thư viện Go với mọi $a$ và mọi số nguyên tố $p < 2000$, và kiểm tra rằng một nửa số phần tử khả nghịch là thặng dư. Chương 4 đưa ra một phương pháp nhanh hơn, không cần lũy thừa và hoạt động giống thuật toán Euclid.

::: check chk:qres-euler
1. Hãy dùng tiêu chuẩn Euler để tính $\left(\frac{2}{7}\right)$, $\left(\frac{3}{7}\right)$ và $\left(\frac{6}{7}\right)$, và kiểm tra quy tắc tích.
2. Hãy tính $\left(\frac{10}{13}\right)$ từ $\left(\frac{2}{13}\right) = -1$ và $\left(\frac{5}{13}\right) = -1$.
3. Hãy tính $\left(\frac{50}{13}\right)$ và $\left(\frac{-36}{17}\right)$ với ít công sức nhất có thể.
:::

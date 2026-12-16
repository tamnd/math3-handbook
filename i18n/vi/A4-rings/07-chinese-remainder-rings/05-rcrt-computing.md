---
title: Tính toán với các số dư
source: content/A4-rings/07-chinese-remainder-rings/05-rcrt-computing.md
source_hash: "8f384f14"
translator: agent
reviewed_by: ""
---

Một máy tính cộng và nhân các số dài một từ máy trong một bước. Các số nguyên lớn hơn cần nhiều bước. Định lý cho một cách khác để tính toán với chúng. Chọn các số nguyên tố $p_1, \dots, p_k$, mỗi số dài một từ, và đặt $M = p_1 \cdots p_k$. Theo @cor:rcrt-f1,
$$ \mathbb{Z}/M \cong \mathbb{Z}/p_1 \times \dots \times \mathbb{Z}/p_k . $$
Một tổng hay một tích trong $\mathbb{Z}/M$ trở thành $k$ tổng hay tích của các từ đơn, mỗi số nguyên tố một phép. Chúng không phụ thuộc vào nhau, nên có thể chạy song song. Cuối cùng, @alg:rcrt-integers dựng lại kết quả modulo $M$.

## Một tích qua bốn số nguyên tố

Phương pháp cho kết quả modulo $M$. Nếu ta biết rằng kết quả thật $c$ thỏa mãn $0 \leq c < M$, thì số dư modulo $M$ chính là $c$. Với một tích $ab$ của hai số nguyên không âm, điều này đúng khi $M > ab$.

::: example ex:rcrt-four-primes (Một tích qua bốn số nguyên tố)
Lấy $a = 1234$ và $b = 5678$, và các số nguyên tố $97$, $101$, $103$ và $107$. Tích của chúng là $M = 107972737$, lớn hơn $ab$. Các số dư là
$$ \begin{aligned} a \bmod 97 &= 70, & b \bmod 97 &= 52, & 70 \cdot 52 &\equiv 51 \pmod{97}, \\ a \bmod 101 &= 22, & b \bmod 101 &= 22, & 22 \cdot 22 &\equiv 80 \pmod{101}, \\ a \bmod 103 &= 101, & b \bmod 103 &= 13, & 101 \cdot 13 &\equiv 77 \pmod{103}, \\ a \bmod 107 &= 57, & b \bmod 107 &= 7, & 57 \cdot 7 &\equiv 78 \pmod{107}. \end{aligned} $$
@alg:rcrt-integers dựng lại số từ các số dư $51$, $80$, $77$, $78$, và cho $7006652$. Đây là $1234 \cdot 5678$.
:::

@fig:rcrt-multimodular cho thấy ba giai đoạn của ví dụ.

::: figure fig:rcrt-multimodular {fig=a4-rcrt-multimodular width=0.9}
Tích $1234 \cdot 5678$ qua bốn số nguyên tố $97$, $101$, $103$ và $107$. Các số được rút gọn modulo mỗi số nguyên tố, và mỗi ô nhân hai số dư modulo số nguyên tố của nó. Bốn kết quả dựng lại tích $7006652$.
:::

Gói `crt` nhân theo cách này. Mỗi số nguyên tố nhỏ hơn $2^{31}$, nên hai số dư và tích của chúng vừa trong một số nguyên 64 bit:

```go file=examples/A4/crt/crt.go region=multimodular
rs := make([]*big.Int, len(ps))
ms := make([]*big.Int, len(ps))
t := new(big.Int)
for i, p := range ps {
    ms[i] = big.NewInt(p)
    x := t.Mod(a, ms[i]).Int64()
    y := t.Mod(b, ms[i]).Int64()
    rs[i] = big.NewInt(x * y % p) // the product in Z/p
}
c, err := Solve(rs, ms)
if err != nil {
    panic(err) // the primes are distinct, so they are coprime
}
return c
```

Nếu có quá ít số nguyên tố, tức là $M \leq ab$, phương pháp vẫn chạy, và nó trả về $ab \bmod M$. Các phép thử của gói so sánh kết quả với tích của `math/big` cho các số ngẫu nhiên có $1000$ chữ số. Một tích của hai số như vậy có tối đa $2000$ chữ số. Một số nguyên tố gần $2^{31}$ có khoảng $9.3$ chữ số, nên khoảng $215$ số nguyên tố là đủ.

## Đa thức và số âm

Tích của các đa thức với hệ số nguyên được tính theo cùng cách. Rút gọn các hệ số modulo mỗi số nguyên tố, nhân trong $\mathbb{F}_p[x]$, và dựng lại từng hệ số của tích. Các hệ số có thể âm. Vì vậy ta lấy số dư modulo $M$ trong khoảng đối xứng từ $-M/2$ đến $M/2$. Điều này cho hệ số thật khi giá trị tuyệt đối của nó nhỏ hơn $M/2$.

::: example ex:rcrt-poly-product (Một tích của các đa thức)
Nhân $f = 2x - 3$ và $g = x + 5$ qua các số nguyên tố $5$ và $7$, với $M = 35$. Modulo $5$, $f = 2x + 2$ và $g = x$, nên $fg = 2x^2 + 2x$. Modulo $7$, $f = 2x + 4$ và $g = x + 5$, nên $fg = 2x^2 + 14x + 20 = 2x^2 + 6$. Dựng lại từng hệ số modulo $35$:

- $x^2$: $2$ modulo $5$ và $2$ modulo $7$, nên là $2$.
- $x$: $2$ modulo $5$ và $0$ modulo $7$, nên là $7$.
- $1$: $0$ modulo $5$ và $6$ modulo $7$, nên là $20$, tức là $-15$ trong khoảng từ $-17.5$ đến $17.5$.

Vậy $fg = 2x^2 + 7x - 15$. Ở đây hai số nguyên tố là đủ, nhưng ta không biết trước điều đó. Các hệ số của $f$ và $g$ có giá trị tuyệt đối không quá $5$, và mỗi hệ số của $fg$ là một tổng của tối đa hai tích. Vậy giá trị tuyệt đối của nó không quá $50$, và $M > 100$ là an toàn. Một số nguyên tố thứ ba $11$ cho $M = 385$.
:::

## Chi phí

Cho $a$ và $b$ mỗi số có $n$ từ, và cho $k$ vào khoảng $2n$, để $M > ab$. Phương pháp có ba giai đoạn.

- Rút gọn: mỗi số dư của một số $n$ từ modulo một số nguyên tố một từ tốn khoảng $n$ phép toán trên từ. Vậy $2k$ số dư tốn khoảng $2kn$, là một bội của $n^2$.
- Nhân: $k$ tích của các từ đơn, nên khoảng $k$ bước.
- Dựng lại: @alg:rcrt-integers lập các số $e_i$ dài khoảng $k$ từ. Làm trực tiếp, nó tốn một bội của $k^2$ phép toán trên từ.

Vậy cả phép nhân tốn một bội của $n^2$, giống như phép nhân của các tập phổ thông. Phương pháp có lợi theo hai cách khác. Thứ nhất, $k$ tích chạy song song. Thứ hai, một phép tính dài có thể chạy hoàn toàn trên các số dư và chỉ dựng lại một lần ở cuối. Một định thức của một ma trận nguyên, hay một tích của nhiều đa thức, cần một lần rút gọn và một lần dựng lại, với mọi công việc ở giữa được làm trên các từ đơn.

Phương pháp Garner dựng lại số bằng một dạng khác của cùng định lý [@garner1959; @knuth1997, Section 4.3.2]. Nó viết kết quả dưới dạng
$$ x = v_1 + v_2 p_1 + v_3 p_1 p_2 + \dots + v_k p_1 \cdots p_{k-1}, \qquad 0 \leq v_i < p_i , $$
và tìm các chữ số $v_1, v_2, \dots$ lần lượt từng cái, chỉ với các từ đơn cho đến tổng cuối cùng. @exr:rcrt-garner giải chi tiết điều này.

::: check chk:rcrt-computing
1. Nhân $123$ với $45$ qua các số nguyên tố $7$, $11$ và $13$. $M = 1001$ có đủ lớn không?
2. Một tích của hai số có $100$ chữ số phải được dựng lại từ các số nguyên tố gần $10^4$. Cần bao nhiêu số nguyên tố?
3. Tìm số nguyên giữa $-17$ và $17$ đồng dư với $3$ modulo $5$ và với $4$ modulo $7$.
:::

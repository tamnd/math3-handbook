---
title: Tính toán modulo n
source: content/T1-elementary-number-theory/01-integers-mod-n/07-zn-computing.md
source_hash: "fe915707"
translator: agent
reviewed_by: ""
---

Các phép thử tính nguyên tố và RSA ở Chương 11 tính toán với những số có hàng trăm chữ số. Ba phép toán gánh toàn bộ công việc đó: lũy thừa, nghịch đảo và định lý phần dư Trung Hoa. Mục này đưa ra một thuật toán cho mỗi phép, đếm số bước của nó, và trình bày mã Go của gói `modarith`. Mỗi tích của hai số dư nhỏ hơn $n < 2^{64}$ được `MulMod` tạo ra trong 128 bit, nên không có gì bị tràn số.

## Lũy thừa

Phép tính $a^e \bmod n$ là **lũy thừa môđun**. F1 đã làm điều này với các chữ số nhị phân của $e$ đọc từ phải sang (@alg:modpow). Ở đây ta đọc chúng từ trái sang, đó là dạng mà phần lớn các chương trình dùng. Viết $e = (d_{L-1} \dots d_1 d_0)_2$ với $d_{L-1} = 1$. Đọc các chữ số từ trái sang cho các số $1, (d_{L-1} d_{L-2})_2, \dots$, và mỗi số bằng hai lần số trước nó, cộng với chữ số mới. Vậy mỗi chữ số mới tốn một phép bình phương, và thêm một phép nhân với $a$ khi chữ số đó là 1.

::: algorithm alg:zn-power-mod (Bình phương lặp từ trái sang)
1. cho $a$, $n \geq 2$ và $e = (d_{L-1} \dots d_0)_2 \geq 1$ với $d_{L-1} = 1$
2. cho $r = a \bmod n$
3. với $i = L - 2$ giảm dần đến 0
4. | thay $r$ bằng $r^2 \bmod n$
5. | nếu $d_i = 1$, thay $r$ bằng $ra \bmod n$
6. trả về $r$, chính là $a^e \bmod n$
:::

```go file=examples/T1/modarith/modarith.go region=powmod
    r := a // the power of a whose exponent is the first digit of e
    for i := bits.Len64(e) - 2; i >= 0; i-- {
        r = MulMod(r, r, n) // the exponent doubles
        if e>>uint(i)&1 == 1 {
            r = MulMod(r, a, n) // the exponent grows by 1
        }
    }
    return r
```

@fig:zn-square-multiply theo dõi thuật toán với $3^{45} \bmod 101$. Trong hệ nhị phân $45 = (101101)_2$, và số mũ của $r$ lần lượt là $1, 2, 5, 11, 22, 45$.

::: figure fig:zn-square-multiply {fig=t1-zn-square-multiply width=0.95}
Bình phương lặp cho $3^{45} \bmod 101$. Mỗi chữ số nhị phân của $45 = (101101)_2$ sau chữ số đầu tiên tốn một phép bình phương (S), và một chữ số 1 còn tốn thêm một phép nhân với 3 (M). Các số mũ $1, 2, 5, 11, 22, 45$ cho các lũy thừa $3, 9, 41, 94, 49, 32$ modulo 101: năm phép bình phương và ba phép nhân.
:::

::: proposition prop:zn-power-cost (Chi phí của bình phương lặp)
Cho $e \geq 1$ có $L$ chữ số nhị phân, trong đó $s$ chữ số bằng 1. Khi đó @alg:zn-power-mod tính $a^e \bmod n$ với $L - 1$ phép bình phương và $s - 1$ phép nhân, nên với nhiều nhất $2 \log_2 e$ tích modulo $n$.
:::

::: proof
Cho $e_i = (d_{L-1} \dots d_i)_2$ là số tạo bởi $L - i$ chữ số đầu tiên của $e$, nên $e_{L-1} = 1$ và $e_{i} = 2 e_{i+1} + d_i$. Trước bước ứng với $i$, $r = a^{e_{i+1}}$. Bước đó làm cho $r = a^{2 e_{i+1}}$ và sau đó $a^{2 e_{i+1} + d_i} = a^{e_i}$. Vậy ở cuối $r = a^{e_0} = a^e$. Có $L - 1$ bước, mỗi bước có một phép bình phương, và một phép nhân cho mỗi chữ số trong $s - 1$ chữ số 1 sau chữ số đầu tiên. Cuối cùng $L - 1 \leq \log_2 e$, vì $2^{L-1} \leq e$, và $s \leq L$.
:::

Một số nguyên có 600 chữ số thập phân có khoảng 2000 chữ số nhị phân, nên một lũy thừa với số mũ như vậy tốn nhiều nhất khoảng 4000 tích. Bình phương lặp không phải lúc nào cũng là cách ngắn nhất. Nó tính $x^{15}$ với sáu tích, nhưng năm tích là đủ: $x^2$, $x^3 = x^2 x$, $x^6$, $x^{12}$ và $x^{15} = x^{12} x^3$. Tìm dãy số mũ ngắn nhất như vậy là một bài toán khó, nhưng lợi ích nhỏ, và các chương trình dùng bình phương lặp.

## Nghịch đảo

Theo @prop:inverse-mod-n, thuật toán Euclid mở rộng (@alg:extended-euclid) tìm nghịch đảo của $a$ modulo $n$. Ta chỉ cần hệ số của $a$, nên thuật toán giữ ít hơn một hệ số.

::: algorithm alg:zn-inverse (Nghịch đảo modulo n)
1. cho $n \geq 2$ và $a$
2. cho $(r_0, s_0) = (n, 0)$ và $(r_1, s_1) = (a \bmod n, 1)$
3. khi $r_1 \neq 0$
4. | cho $q = \lfloor r_0 / r_1 \rfloor$
5. | thay $(r_0, s_0, r_1, s_1)$ bằng $(r_1, s_1, r_0 - q r_1, s_0 - q s_1)$
6. nếu $r_0 > 1$, trả về “không có nghịch đảo”, vì $\gcd(a, n) = r_0$
7. trả về $s_0 \bmod n$
:::

```go file=examples/T1/modarith/modarith.go region=inverse
    // At each step r0 ≡ s0·a and r1 ≡ s1·a (mod n).
    r0, r1 := int64(n), int64(a%n)
    s0, s1 := int64(0), int64(1)
    for r1 != 0 {
        q := r0 / r1
        r0, r1 = r1, r0-q*r1
        s0, s1 = s1, s0-q*s1
    }
    if r0 != 1 {
        return 0, false // r0 = gcd(a, n) > 1
    }
    if s0 < 0 {
        s0 += int64(n)
    }
    return uint64(s0), true
```

Các cặp giữ $r_0 \equiv s_0 a$ và $r_1 \equiv s_1 a \pmod n$, nên ở cuối $1 \equiv s_0 a$. Với $a = 7$ và $n = 20$ các số dư là $20, 7, 6, 1, 0$ và các hệ số là $0, 1, -2, 3, -20$, nên $7^{-1} \equiv 3$. Theo @prop:div-euclid-halving vòng lặp chạy nhiều nhất khoảng $2 \log_2 n$ lần.

## Hệ đồng dư

Với các môđun nguyên tố cùng nhau $m_0, \dots, m_{k-1}$, phương pháp Garner dựng nghiệm của $x \equiv a_i \pmod{m_i}$ lần lượt từng đồng dư thức một. Giả sử $x$ là nghiệm của $i$ đồng dư thức đầu tiên, modulo $M = m_0 \cdots m_{i-1}$. Mọi nghiệm của chúng có dạng $x + vM$, và đồng dư thức tiếp theo đòi hỏi $vM \equiv a_i - x \pmod{m_i}$. Vậy $v \equiv (a_i - x) M^{-1} \pmod{m_i}$, một nghịch đảo và một tích modulo số nhỏ $m_i$.

::: algorithm alg:zn-crt (Phương pháp Garner)
1. cho $m_0, \dots, m_{k-1} \geq 2$ nguyên tố cùng nhau và các số dư $a_0, \dots, a_{k-1}$
2. cho $x = a_0 \bmod m_0$ và $M = m_0$
3. với $i = 1$ đến $k - 1$
4. | cho $v = (a_i - x) \cdot M^{-1} \bmod m_i$, dùng @alg:zn-inverse
5. | thay $x$ bằng $x + vM$, và $M$ bằng $M m_i$
6. trả về $x$, nghiệm với $0 \leq x < M$
:::

```go file=examples/T1/modarith/modarith.go region=garner
    x, M := a[0]%m[0], m[0] // x solves the first i congruences, modulo M
    for i := 1; i < len(m); i++ {
        u, ok := Inverse(M%m[i], m[i])
        if !ok {
            return 0, false
        }
        d := (a[i]%m[i] + m[i] - x%m[i]) % m[i] // a[i] - x modulo m[i]
        v := MulMod(d, u, m[i])                 // the next mixed-radix digit
        x += v * M                              // now x ≡ a[i] (mod m[i]) too
        M *= m[i]
    }
    return x, true
```

Với bài toán của Sunzi (@ex:pc-sunzi), $x \equiv 2$, $3$ và $2$ modulo 3, 5 và 7. Bắt đầu với $x = 2$, $M = 3$. Khi đó $v \equiv (3 - 2) \cdot 3^{-1} \equiv 2 \pmod 5$, nên $x = 8$ và $M = 15$. Tiếp theo $v \equiv (2 - 8) \cdot 15^{-1} \equiv 1 \pmod 7$, nên $x = 8 + 15 = 23$. Các số $v$ là các chữ số của $x$ trong cơ số hỗn hợp $1, m_0, m_0 m_1, \dots$: ở đây $23 = 2 + 2 \cdot 3 + 1 \cdot 15$. Mọi nghịch đảo đều được lấy modulo một số $m_i$ nhỏ, điều này làm cho phương pháp nhanh khi các môđun vừa một từ máy.

::: check chk:zn-computing
1. @alg:zn-power-mod thực hiện bao nhiêu phép bình phương và phép nhân với $e = 1000$?
2. Hãy chạy @alg:zn-inverse với $a = 11$ và $n = 26$.
3. Hãy giải $x \equiv 1 \pmod 4$, $x \equiv 2 \pmod 5$, $x \equiv 3 \pmod 9$ bằng phương pháp Garner.
:::

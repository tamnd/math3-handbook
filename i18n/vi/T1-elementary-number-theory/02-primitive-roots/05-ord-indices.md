---
title: Chỉ số
source: content/T1-elementary-number-theory/02-primitive-roots/05-ord-indices.md
source_hash: "7c50b7fe"
translator: agent
reviewed_by: ""
---

Khi $g$ là một căn nguyên thủy modulo $n$, mọi phần tử khả nghịch là một lũy thừa của $g$. Khi đó số mũ đóng vai trò của một lôgarit, và nó biến tích thành tổng.

::: definition def:ord-index (Chỉ số)
Cho $g$ là một căn nguyên thủy modulo $n$ và $a$ là một phần tử khả nghịch. **Chỉ số** của $a$ theo cơ số $g$ là số $k$ duy nhất với $0 \leq k < \varphi(n)$ và $g^k \equiv a \pmod n$. Ta viết nó là $\operatorname{ind}_g(a)$. Nó còn được gọi là lôgarit rời rạc của $a$.
:::

::: lean def:ord-index
:::

::: proposition prop:ord-index-rules (Các quy tắc cho chỉ số)
Cho $g$ là một căn nguyên thủy modulo $n$, và $a$, $b$ là các phần tử khả nghịch. Khi đó $g^i \equiv g^j$ khi và chỉ khi $i \equiv j \pmod{\varphi(n)}$, và
$$
\operatorname{ind}_g(ab) \equiv \operatorname{ind}_g(a) + \operatorname{ind}_g(b), \qquad \operatorname{ind}_g(a^m) \equiv m \operatorname{ind}_g(a) \pmod{\varphi(n)}.
$$
:::

::: proof
Khẳng định thứ nhất là @prop:ord-divides với $d = \varphi(n)$. Khi đó $g^{\operatorname{ind}(a) + \operatorname{ind}(b)} = g^{\operatorname{ind}(a)} g^{\operatorname{ind}(b)} \equiv ab \equiv g^{\operatorname{ind}(ab)}$ cho quy tắc thứ nhất, và quy tắc thứ hai suy ra theo cùng cách.
:::

Đây là các quy tắc của lôgarit, với số mũ lấy modulo $\varphi(n)$. Trước khi có máy tính bỏ túi, một bảng lôgarit biến một tích thành một tổng, và một bảng chỉ số làm điều tương tự modulo $p$. @fig:ord-index-table cho cả hai bảng với $p = 13$ và $g = 2$.

::: figure fig:ord-index-table {fig=t1-ord-index-table width=0.95}
Lũy thừa và chỉ số modulo 13. Bảng trên cho $2^k \bmod 13$ với $k = 0, \dots, 11$. Bảng dưới cho $\operatorname{ind}_2(a)$ với $a = 1, \dots, 12$. Mỗi bảng đảo ngược bảng kia, như một bảng lũy thừa và một bảng lôgarit.
:::

::: example ex:ord-solve-with-indices (Giải phương trình đồng dư bằng chỉ số)
Modulo 13, với $g = 2$, hãy giải ba phương trình đồng dư. Các chỉ số được đọc từ @fig:ord-index-table, và mọi số mũ đều lấy modulo 12.

1. $x^5 \equiv 7$. Đặt $y = \operatorname{ind}_2(x)$. Khi đó $5y \equiv \operatorname{ind}_2(7) = 11$. Nghịch đảo của 5 modulo 12 là 5, nên $y \equiv 55 \equiv 7$, và $x \equiv 2^7 \equiv 11$. Kiểm tra: $11 \equiv -2$ và $(-2)^5 = -32 \equiv 7$.
2. $x^3 \equiv 5$. Lúc này $3y \equiv 9 \pmod{12}$, nên $y \equiv 3 \pmod 4$, và $y = 3, 7, 11$. Vậy $x \equiv 8, 11, 7$, ba nghiệm.
3. $6^x \equiv 5$. Lúc này $5x \equiv \operatorname{ind}_2(5) = 9$, vì $\operatorname{ind}_2(6) = 5$. Vậy $x \equiv 45 \equiv 9 \pmod{12}$.
:::

## Thặng dư lũy thừa

Ví dụ cho thấy một quy luật chung. Một phương trình đồng dư $x^k \equiv a$ trở thành phương trình đồng dư bậc nhất $ky \equiv \operatorname{ind}_g(a)$ modulo $\varphi(n)$, và @thm:zn-linear-congruence giải quyết nó.

::: definition def:ord-power-residue (Thặng dư lũy thừa)
Cho $n \geq 2$ và $k \geq 1$. Một phần tử khả nghịch $a$ là một **thặng dư lũy thừa bậc k** modulo $n$ nếu $x^k \equiv a \pmod n$ có nghiệm, và là một phi thặng dư lũy thừa bậc $k$ trong trường hợp còn lại.
:::

::: lean def:ord-power-residue
:::

::: theorem thm:ord-power-residue (Thặng dư lũy thừa và phép thử)
Cho $n$ có một căn nguyên thủy, $a$ là một phần tử khả nghịch modulo $n$, $k \geq 1$ và $d = \gcd(k, \varphi(n))$. Khi đó $a$ là một thặng dư lũy thừa bậc $k$ khi và chỉ khi
$$
a^{\varphi(n)/d} \equiv 1 \pmod n,
$$
và khi đó $x^k \equiv a$ có đúng $d$ nghiệm modulo $n$. Có đúng $\varphi(n)/d$ lớp thặng dư lũy thừa bậc $k$.
:::

::: proof
Cho $g$ là một căn nguyên thủy và $b = \operatorname{ind}_g(a)$. Mỗi nghiệm $x$ là khả nghịch, nên $x = g^y$, và $x^k \equiv a$ nghĩa là $ky \equiv b \pmod{\varphi(n)}$, theo @prop:ord-index-rules. Theo @thm:zn-linear-congruence phương trình này có nghiệm khi và chỉ khi $d \mid b$, và khi đó nó có $d$ nghiệm $y$ modulo $\varphi(n)$, nên có $d$ nghiệm $x$. Bây giờ $a^{\varphi(n)/d} = g^{b\varphi(n)/d}$, và nó $\equiv 1$ khi và chỉ khi $\varphi(n)$ chia hết $b\varphi(n)/d$, tức là khi và chỉ khi $d \mid b$. Các chỉ số $b$ với $d \mid b$ là $0, d, 2d, \dots$, và có $\varphi(n)/d$ chỉ số như vậy.
:::

Với $k = 2$ và một số nguyên tố lẻ $p$, $d = 2$, và định lý nói rằng $a$ là một số chính phương modulo $p$ khi và chỉ khi $a^{(p-1)/2} \equiv 1$. Đây là tiêu chuẩn Euler, điểm xuất phát của Chương 3. Đúng một nửa số phần tử khả nghịch là số chính phương.

## Tính chỉ số: bước nhỏ và bước lớn

Tìm $\operatorname{ind}_g(h)$ bằng cách tính $g, g^2, g^3, \dots$ cho đến khi gặp $h$ có thể tốn $N - 1$ phép nhân, trong đó $N$ là cấp của $g$. **Phương pháp bước nhỏ bước lớn** chỉ cần khoảng $2\sqrt{N}$. Chọn $m$ với $m^2 \geq N$, và viết số mũ chưa biết dưới dạng $x = im + j$ với $0 \leq i, j < m$. Khi đó $g^x \equiv h$ khi và chỉ khi
$$
g^j \equiv h \cdot (g^{-m})^i \pmod n.
$$
Lưu $m$ bước nhỏ $g^j$ vào một bảng. Sau đó tính các bước lớn $h, hg^{-m}, hg^{-2m}, \dots$, và dừng khi một bước lớn nằm trong bảng.

::: algorithm alg:ord-bsgs (Bước nhỏ bước lớn)
1. cho một phần tử khả nghịch $g$ cấp $N$ modulo $n$, và một phần tử khả nghịch $h$
2. cho $m$ là một số nguyên với $m^2 \geq N$
3. với $j = 0$ đến $m - 1$, lưu $g^j \bmod n$ cùng với $j$ vào một bảng
4. cho $y = h$ và $s = g^{-m} \bmod n$
5. với $i = 0$ đến $m - 1$
6. | nếu $y = g^j$ nằm trong bảng, trả về $im + j$
7. | thay $y$ bằng $ys \bmod n$
8. trả về “không có nghiệm”: $h$ không là một lũy thừa của $g$
:::

Nếu $h \equiv g^x$ với $0 \leq x < N \leq m^2$, thì $x = im + j$ với $i, j < m$, và ở bước $i$ giá trị $y = hg^{-im} \equiv g^j$ nằm trong bảng. Vậy phương pháp tìm ra $x$ sau nhiều nhất $2m$ phép nhân và $m$ lần tra bảng. Hàm Go `DLog` dùng một bảng băm làm bảng. Các phép thử của nó tính lôgarit modulo số nguyên tố 1000003 và kiểm tra chúng bằng `PowMod`.

```go file=examples/T1/modarith/order.go region=bsgs
    m := uint64(math.Sqrt(float64(N))) + 1
    baby := make(map[uint64]uint64, m) // g^j -> the least such j
    x := uint64(1)
    for j := uint64(0); j < m; j++ {
        if _, seen := baby[x]; !seen {
            baby[x] = j
        }
        x = MulMod(x, g, n)
    }
    step, _ := Inverse(PowMod(g, m, n), n) // a giant step multiplies by g^(-m)
    y := h % n
    for i := uint64(0); i < m; i++ {
        if j, ok := baby[y]; ok {
            return i*m + j, true // h ≡ g^(im + j)
        }
        y = MulMod(y, step, n)
    }
    return 0, false
```

@fig:ord-bsgs theo dõi phương pháp với $2^x \equiv 3 \pmod{101}$ và $m = 10$. Ở đây $2^{10} = 1024 \equiv 14$, và nghịch đảo của nó là 65, vì $14 \cdot 65 = 910 = 9 \cdot 101 + 1$.

::: figure fig:ord-bsgs {fig=t1-ord-bsgs width=0.95}
Các bước nhỏ và bước lớn cho $2^x \equiv 3 \pmod{101}$. Các bước nhỏ (màu xanh) là $2^j$ với $j = 0, \dots, 9$. Các bước lớn (màu cam) bắt đầu tại 3 và nhân với $2^{-10} \equiv 65$. Bước lớn thứ bảy, 7, bằng bước nhỏ $2^9$, nên $x = 6 \cdot 10 + 9 = 69$.
:::

## Trao đổi khóa Diffie-Hellman

Hai người, Alice và Bob, muốn thống nhất một khóa bí mật, nhưng mọi tin nhắn họ gửi đều có thể bị người khác đọc. **Trao đổi khóa Diffie-Hellman** giải quyết điều này bằng các lũy thừa modulo một số nguyên tố.

1. Alice và Bob thống nhất công khai một số nguyên tố lớn $p$ và một căn nguyên thủy $g$.
2. Alice chọn một số bí mật $a$ và gửi $A = g^a \bmod p$. Bob chọn một số bí mật $b$ và gửi $B = g^b \bmod p$.
3. Alice tính $B^a$ và Bob tính $A^b$. Cả hai đều bằng $g^{ab}$, khóa chung.

Một người nghe lén thấy $p$, $g$, $A$ và $B$. Cách tốt nhất đã biết để tìm khóa từ chúng là tính một chỉ số, $a = \operatorname{ind}_g(A)$. Với một số nguyên tố $p$ có khoảng 600 chữ số, phương pháp bước nhỏ bước lớn cần khoảng $10^{300}$ bước, và các phương pháp nhanh hơn hiện có cho số nguyên tố vẫn còn quá chậm. Ngược lại, tính $A$ từ $a$ chỉ tốn vài nghìn phép nhân theo @alg:zn-power-mod. @fig:ord-diffie-hellman cho thấy một cuộc trao đổi đồ chơi.

::: figure fig:ord-diffie-hellman {fig=t1-ord-diffie-hellman width=0.95}
Một cuộc trao đổi Diffie-Hellman với $p = 23$ và $g = 5$. Alice giữ $a = 6$ và gửi $A = 5^6 \bmod 23 = 8$. Bob giữ $b = 15$ và gửi $B = 5^{15} \bmod 23 = 19$. Cả hai tính được khóa $19^6 \equiv 8^{15} \equiv 2$. Các số trong ô ở giữa là công khai.
:::

::: check chk:ord-indices
1. Với @fig:ord-index-table, hãy tìm $\operatorname{ind}_2(10)$ và $\operatorname{ind}_2(12)$, và kiểm tra rằng tổng của chúng cho $\operatorname{ind}_2(10 \cdot 12 \bmod 13)$ modulo 12.
2. Số nào trong các số 2, 5 và 8 là lập phương modulo 13?
3. Trong cuộc trao đổi của @fig:ord-diffie-hellman, Alice dùng $a = 3$ thay vào đó, và Bob vẫn gửi $B = 19$. Khóa là gì?
:::

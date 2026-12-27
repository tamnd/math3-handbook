---
title: Nghịch đảo, Fermat và Euler
source: content/F1-proofs/09-primes-congruences/05-fermat-euler.md
source_hash: "808b1f4a"
translator: agent
reviewed_by: ""
---

Theo môđun 10, số 3 có một số đi cặp với nó: $3 \cdot 7 = 21 \equiv 1$. Phép nhân với 7 hoàn tác phép nhân với 3, nên 7 đóng vai trò của $1/3$. Số 2 không có số đi cặp, vì $2x$ là số chẵn và $2x - 1$ là số lẻ, nên 10 không bao giờ chia hết $2x - 1$. Mục này tìm xem những số nào có số đi cặp, rồi dùng các số đi cặp để chứng minh hai định lý cổ điển về lũy thừa.

## Nghịch đảo theo môđun n

::: definition def:pc-inverse (Nghịch đảo theo môđun n)
Cho $n \geq 2$. Một số nguyên $x$ là một nghịch đảo của $a$ theo môđun $n$ nếu $ax \equiv 1 \pmod{n}$. Ta gọi một số $x$ như vậy là một **nghịch đảo môđun** của $a$.
:::

::: lean def:pc-inverse
:::

::: proposition prop:inverse-mod-n (Nghịch đảo theo môđun n)
Cho $n \geq 2$. Một số nguyên $a$ có nghịch đảo theo môđun $n$ khi và chỉ khi $\gcd(a, n) = 1$. Nghịch đảo là duy nhất theo môđun $n$: nếu $ax \equiv 1$ và $ay \equiv 1$ thì $x \equiv y \pmod{n}$.
:::

::: proof
Cho $\gcd(a, n) = 1$. Theo đẳng thức Bézout (@thm:bezout), có các số nguyên $x$ và $y$ với $ax + ny = 1$. Khi đó $ax - 1 = -ny$, nên $ax \equiv 1 \pmod{n}$.

Ngược lại, cho $ax \equiv 1 \pmod{n}$, tức là $ax - 1 = nk$ với một $k$ nào đó. Đặt $d = \gcd(a, n)$. Khi đó $d$ chia hết $a$ và $n$, nên $d$ chia hết $ax - nk = 1$. Do đó $d = 1$.

Về tính duy nhất, nhân $ay \equiv 1$ với $x$. Khi đó $x \equiv x(ay) = (ax)y \equiv y \pmod{n}$ theo @prop:pc-congruence-arithmetic.
:::

::: lean prop:inverse-mod-n
:::

Chứng minh này cũng là một cách làm: thuật toán Euclid, chạy ngược lại, cho ta nghịch đảo. Chẳng hạn, hãy tìm nghịch đảo của 17 theo môđun 60. Thuật toán Euclid cho $60 = 3 \cdot 17 + 9$, $17 = 1 \cdot 9 + 8$ và $9 = 1 \cdot 8 + 1$. Đi ngược lại, $1 = 9 - 8 = 9 - (17 - 9) = 2 \cdot 9 - 17 = 2(60 - 3 \cdot 17) - 17 = 2 \cdot 60 - 7 \cdot 17$. Vậy $17 \cdot (-7) \equiv 1$, và nghịch đảo là $-7 \equiv 53 \pmod{60}$. Kiểm tra: $17 \cdot 53 = 901 = 15 \cdot 60 + 1$.

@fig:units-mod-10 cho thấy các lớp theo môđun 10 có nghịch đảo. Đó là 1, 3, 7 và 9, các lớp nguyên tố cùng nhau với 10. Ở đây 3 và 7 là nghịch đảo của nhau, còn 1 và 9 là nghịch đảo của chính chúng, vì $9 \cdot 9 = 81 \equiv 1$.

::: figure fig:units-mod-10 {fig=f1-units-mod-10 width=0.4}
Mười lớp theo môđun 10. Chỉ 1, 3, 7 và 9, được tô màu, là có nghịch đảo. Dây cung nối cặp nghịch đảo 3 và 7, và các vòng khuyên cho biết 1 và 9 là nghịch đảo của chính chúng. Các lớp để rỗng có chung thừa số 2 hoặc 5 với 10.
:::

Có nghịch đảo thì ta giản ước được. Điều này sửa lại @pit:pc-no-division trong trường hợp thừa số nguyên tố cùng nhau với $n$.

::: corollary cor:pc-cancel (Giản ước một thừa số nguyên tố cùng nhau)
Nếu $\gcd(a, n) = 1$ và $ab \equiv ac \pmod{n}$ thì $b \equiv c \pmod{n}$.
:::

::: proof
Cho $x$ là một nghịch đảo của $a$ (@prop:inverse-mod-n). Nhân cả hai vế với $x$: $b \equiv (xa)b = x(ab) \equiv x(ac) = (xa)c \equiv c \pmod{n}$.
:::

::: lean cor:pc-cancel
:::

## Định lý Fermat nhỏ

Hãy xem lại các lũy thừa của 3 theo môđun 7: $3^6 \equiv 1$. Thử với 2: $2^6 = 64 = 9 \cdot 7 + 1$, nên cũng có $2^6 \equiv 1$. Thử với 5: $5^2 = 25 \equiv 4$, $5^3 \equiv 20 \equiv 6$, và $5^6 \equiv 6^2 = 36 \equiv 1$. Năm 1640, Pierre de Fermat nhận ra rằng đây là một quy luật.

::: theorem thm:fermat-little (Định lý Fermat nhỏ)
Cho $p$ là một số nguyên tố, và cho $a$ là một số nguyên với $p \nmid a$. Khi đó $a^{p-1} \equiv 1 \pmod{p}$.
:::

::: lean thm:fermat-little
:::

Chứng minh dựa trên một nhận xét, mà @fig:multiplication-mod-7 minh họa với $p = 7$. Mỗi hàng của bảng nhân theo môđun 7 chứa các số $1, 2, \dots, 6$, mỗi số một lần, theo một thứ tự mới.

::: figure fig:multiplication-mod-7 {fig=f1-multiplication-mod-7 width=0.42}
Bảng nhân theo môđun 7 trên các lớp từ 1 đến 6. Độ đậm nhạt cho biết giá trị. Mỗi hàng là một hoán vị của $1, \dots, 6$. Hàng của 3, được đóng khung, là 3, 6, 2, 5, 1, 4.
:::

::: proof
Vì $p$ là số nguyên tố và $p \nmid a$, nên $\gcd(a, p) = 1$. Xét $p - 1$ số
$$ a \cdot 1, \; a \cdot 2, \; \dots, \; a \cdot (p - 1) . $$
Không số nào trong chúng $\equiv 0$, vì $p \nmid a$ và $p \nmid k$ với $1 \leq k \leq p - 1$ (@thm:euclid-lemma). Không có hai số nào trong chúng đồng dư với nhau: nếu $ak \equiv al$ thì $k \equiv l$ theo @cor:pc-cancel, và do đó $k = l$. Vậy các số dư của chúng là $p - 1$ số khác nhau trong $1, \dots, p - 1$, tức là tất cả các số đó, theo một thứ tự nào đó. Nhân hai danh sách lại:
$$ a^{p-1} \cdot (p - 1)! \equiv (p - 1)! \pmod{p} . $$
Thừa số $(p - 1)!$ là tích của các số mà $p$ không chia hết, nên $p \nmid (p-1)!$ theo bổ đề Euclid. Giản ước nó bằng @cor:pc-cancel, ta còn lại $a^{p-1} \equiv 1$.
:::

Đây là **định lý Fermat nhỏ**. Nhân cả hai vế với $a$, ta được một dạng đúng với mọi số nguyên $a$, kể cả khi $p \mid a$:
$$ a^p \equiv a \pmod{p} . $$
Có một chứng minh thứ hai cho dạng này, bằng cách đếm. Hãy làm các chuỗi gồm $p$ hạt, mỗi hạt mang một trong $a$ màu. Có $a^p$ chuỗi. Đúng $a$ chuỗi trong số đó chỉ dùng một màu. Nối hai đầu của mỗi chuỗi còn lại thành một vòng, rồi xoay vòng. Khi $p$ là số nguyên tố, một vòng dùng từ hai màu trở lên trông khác nhau ở mỗi vị trí trong $p$ vị trí của nó, nên các chuỗi còn lại chia thành các nhóm $p$ chuỗi. Do đó $p \mid a^p - a$. @fig:necklaces cho thấy các nhóm với $a = 2$ và $p = 3$ hoặc $p = 5$. @exr:pc-necklace-proof yêu cầu bạn viết đầy đủ chứng minh này.

::: figure fig:necklaces {fig=f1-necklaces width=0.95}
Các chuỗi hạt hai màu, $a = 2$. (a) $2^3 = 8$ chuỗi ba hạt. Một chuỗi toàn hạt rỗng và một chuỗi toàn hạt tô màu. Sáu chuỗi còn lại chia thành hai nhóm, mỗi nhóm gồm ba phép xoay. (b) Với năm hạt, $2^5 - 2 = 30$ chuỗi chia thành sáu nhóm năm chuỗi. Mỗi vòng đại diện cho nhóm của nó.
:::

## Định lý Euler

Định lý Fermat cần một môđun nguyên tố. Leonhard Euler tìm ra dạng đúng cho mọi $n$. Trong dạng đó, $p - 1$ được thay bằng số các lớp có nghịch đảo.

::: definition def:euler-phi (Hàm phi Euler)
Với $n \geq 1$, gọi $\varphi(n)$ là số các số nguyên $k$ với $1 \leq k \leq n$ và $\gcd(k, n) = 1$. Đây là **hàm phi Euler**.
:::

::: lean def:euler-phi
:::

Chẳng hạn, $\varphi(10) = 4$, đếm 1, 3, 7 và 9, và $\varphi(12) = 4$, đếm 1, 5, 7 và 11. Với một số nguyên tố $p$, mỗi số trong $1, \dots, p - 1$ đều nguyên tố cùng nhau với $p$, nên $\varphi(p) = p - 1$. Theo @prop:inverse-mod-n, $\varphi(n)$ là số các lớp theo môđun $n$ có nghịch đảo.

::: proposition prop:euler-theorem (Định lý Euler)
Cho $n \geq 2$ và $\gcd(a, n) = 1$. Khi đó $a^{\varphi(n)} \equiv 1 \pmod{n}$.
:::

::: proof
Lặp lại chứng minh của định lý Fermat với ít số hơn. Cho $r_1, \dots, r_m$, với $m = \varphi(n)$, là các số từ 1 đến $n$ nguyên tố cùng nhau với $n$. Các số $ar_1, \dots, ar_m$ cũng nguyên tố cùng nhau với $n$ (@thm:euclid-lemma). Không có hai số nào trong chúng đồng dư với nhau, theo @cor:pc-cancel. Vậy các số dư của chúng là $r_1, \dots, r_m$ theo một thứ tự nào đó, và
$$ a^m \cdot r_1 \cdots r_m \equiv r_1 \cdots r_m \pmod{n} . $$
Tích $r_1 \cdots r_m$ nguyên tố cùng nhau với $n$, nên ta giản ước được nó, và còn lại $a^m \equiv 1$.
:::

::: lean prop:euler-theorem
:::

Đây là **định lý Euler**. Với $n = p$ nguyên tố, nó là định lý Fermat. Với $n = 10$, nó nói rằng $a^4 \equiv 1 \pmod{10}$ khi $a$ lẻ và không phải là bội của 5. Đó là lý do chữ số tận cùng của $7^{100}$ trong @ex:pc-last-digit là 1. Bây giờ @pit:pc-no-division đã có nghĩa: khi $\gcd(a, n) = 1$, các số mũ của $a$ có thể rút gọn theo môđun $\varphi(n)$, không phải theo môđun $n$.

## Tính các lũy thừa lớn

Định lý Euler không giúp được gì khi số mũ nhỏ hơn $\varphi(n)$, hay khi $\gcd(a, n) > 1$. Khi đó máy tính dùng phép bình phương lặp. Để tìm $3^{100} \bmod 7$, hãy bình phương nhiều lần: $3^2 \equiv 2$, $3^4 \equiv 4$, $3^8 \equiv 2$, $3^{16} \equiv 4$, $3^{32} \equiv 2$, $3^{64} \equiv 4$. Vì $100 = 64 + 32 + 4$, ta được $3^{100} = 3^{64} \cdot 3^{32} \cdot 3^4 \equiv 4 \cdot 2 \cdot 4 = 32 \equiv 4 \pmod{7}$, như trong @ex:pc-powers-of-three. Các chữ số nhị phân của số mũ cho biết cần nhân những bình phương nào.

::: algorithm alg:modpow (Bình phương và nhân)
1. cho các số nguyên $a \geq 0$, $k \geq 0$ và $n \geq 2$
2. đặt $r = 1$ và $s = a \bmod n$
3. trong khi $k > 0$
4. | nếu $k$ lẻ, thay $r$ bằng $rs \bmod n$
5. | thay $s$ bằng $s^2 \bmod n$, và $k$ bằng $\lfloor k/2 \rfloor$
6. trả về $r$, đó là $a^k \bmod n$
:::

::: lean alg:modpow
:::

Ở mỗi bước, $r \cdot s^k \bmod n$ không đổi, và cuối cùng $k = 0$, nên $r$ là đáp số. Vòng lặp chạy một lần cho mỗi chữ số nhị phân của $k$, nên một số mũ có 600 chữ số chỉ cần khoảng 2000 bước, không phải $10^{600}$ bước. Trong Go, các tích có thể vượt quá 64 bit, nên chương trình dùng một tích 128 bit ở mỗi bước.

```go file=examples/F1/modpow/modpow.go region=modpow
// Pow returns a^k mod n for n >= 1. It reads the bits of k from the right:
// each step squares the power a^(2^i), and multiplies it into the result
// when bit i of k is 1. So it makes about 2 log2(k) multiplications.
func Pow(a, k, n uint64) uint64 {
    result := 1 % n
    a %= n
    for k > 0 {
        if k&1 == 1 {
            result = mulMod(result, a, n)
        }
        a = mulMod(a, a, n)
        k >>= 1
    }
    return result
}
```

::: pitfall pit:pc-fermat-converse
Mệnh đề đảo của định lý Fermat là sai. Nếu $a^{n-1} \equiv 1 \pmod{n}$, thì $n$ không nhất thiết là số nguyên tố. Trường hợp nhỏ nhất với $a = 2$ là $n = 341 = 11 \cdot 31$, khi đó $2^{340} \equiv 1 \pmod{341}$. Tệ hơn nữa, $561 = 3 \cdot 11 \cdot 17$ thỏa $a^{560} \equiv 1 \pmod{561}$ với mọi $a$ nguyên tố cùng nhau với 561. Những số như vậy được gọi là số Carmichael. Một phép thử dựa trên định lý Fermat có thể chứng minh một số là hợp số, nhưng không thể chứng minh một số là số nguyên tố.
:::

::: check chk:pc-fermat
1. Hãy tìm nghịch đảo của 4 theo môđun 9.
2. Những lớp nào theo môđun 12 có nghịch đảo? Nghịch đảo của mỗi lớp là gì?
3. Hãy tìm $5^{100} \bmod 13$.
4. Hãy tính $\varphi(15)$.
:::

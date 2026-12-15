---
title: Một số phương trình bậc ba và bậc cao hơn
source: content/T1-elementary-number-theory/09-diophantine/05-dio-cubic.md
source_hash: "1e0e7376"
translator: agent
reviewed_by: ""
---

Phương trình $y^2 = x^3 + k$ hỏi khi nào một số chính phương và một lập phương sai khác nhau $k$. Với mỗi $k \neq 0$ nó có hữu hạn nghiệm nguyên, một định lý của Mordell nằm ngoài phạm vi cuốn sách này. Ta giải hai trường hợp bằng tay.

## Phương trình $y^2 = x^3 - 2$

Fermat khẳng định rằng $25 + 2 = 27$ là trường hợp duy nhất mà một số chính phương cộng 2 là một lập phương. Euler đưa ra một lập luận trong cuốn Algebra năm 1770 [@euler1770]. Ông phân tích $y^2 + 2 = (y + \sqrt{-2})(y - \sqrt{-2})$ và xử lý các nhân tử như thể chúng tuân theo tính phân tích duy nhất. Chúng tuân theo thật, nhưng điều này cần một chứng minh.

Vành $\mathbb{Z}[\sqrt{-2}]$ gồm các số $\alpha = a + b\sqrt{-2}$ với $a$ và $b$ nguyên, với chuẩn $N(\alpha) = a^2 + 2b^2$. Chuẩn có tính nhân, và các đơn vị là $\pm 1$, các phần tử có chuẩn 1. Như trong $\mathbb{Z}[i]$, có phép chia có dư. Viết $\alpha / \beta = s + t\sqrt{-2}$ với $s, t$ hữu tỉ, và làm tròn cả hai đến các số nguyên gần nhất $m, n$. Với $\kappa = m + n\sqrt{-2}$, phần dư $\rho = \alpha - \kappa\beta$ thỏa
$$
N(\rho) \leq \left( \tfrac14 + 2 \cdot \tfrac14 \right) N(\beta) = \tfrac34 N(\beta) .
$$
Vậy lập luận của @sec:sqs-gaussian chuyển sang nguyên văn: thuật toán Euclid, đẳng thức Bézout, bổ đề Euclid, và tính phân tích duy nhất thành tích các số nguyên tố sai khác một đơn vị (@exr:dio-sqrt-minus-two).

::: proposition prop:dio-mordell-minus-two (Fermat, Euler)
Các nghiệm nguyên duy nhất của $y^2 = x^3 - 2$ là $(3, 5)$ và $(3, -5)$.
:::

::: proof
Nếu $y$ chẵn, thì $x$ chẵn, và $y^2 + 2 \equiv 2 \pmod 4$ trong khi $x^3 \equiv 0 \pmod 8$. Vậy $y$ và $x$ lẻ. Trong $\mathbb{Z}[\sqrt{-2}]$,
$$
(y + \sqrt{-2})(y - \sqrt{-2}) = x^3 .
$$
Một ước chung $\delta$ của hai nhân tử chia hết hiệu của chúng $2\sqrt{-2} = -(\sqrt{-2})^3$. Phần tử $\sqrt{-2}$ có chuẩn 2, nên nó là phần tử nguyên tố. Nếu $\delta$ không là một đơn vị, thì $\sqrt{-2}$ chia hết $y + \sqrt{-2}$, và 2 chia hết $N(y + \sqrt{-2}) = y^2 + 2$, là một số lẻ. Vậy các nhân tử nguyên tố cùng nhau. Tích của chúng là một lập phương, nên theo tính phân tích duy nhất mỗi nhân tử là một đơn vị nhân với một lập phương. Bản thân các đơn vị $\pm 1$ là lập phương, nên
$$
y + \sqrt{-2} = (a + b\sqrt{-2})^3 = (a^3 - 6ab^2) + (3a^2 b - 2b^3)\sqrt{-2} .
$$
So sánh các hệ số của $\sqrt{-2}$ cho $b(3a^2 - 2b^2) = 1$. Vậy $b = \pm 1$ và $3a^2 - 2 = \pm 1$, điều này buộc $b = 1$ và $a = \pm 1$. Khi đó $y = a^3 - 6a = \mp 5$ và $x = 3$.
:::

@fig:dio-mordell cho thấy đường cong. Giữa $x = 2^{1/3}$ và $x = 4$ nó đi gần nhiều điểm lưới nhưng chỉ đi qua hai điểm.

::: figure fig:dio-mordell {fig=t1-dio-mordell width=0.45}
Đường cong $y^2 = x^3 - 2$ cùng các điểm lưới ở gần. Trong số đó, chỉ $(3, 5)$ và $(3, -5)$ nằm trên đường cong.
:::

## Phương trình $y^2 = x^3 + 7$

Một số trường hợp chỉ cần một đồng dư thức và một thặng dư bậc hai. Năm 1850, V. A. Lebesgue chứng minh, bằng số nguyên Gauss, rằng $x^m = y^2 + 1$ không có nghiệm với $y \neq 0$ [@lebesgue1850]. Chứng minh tiếp theo dùng $y^2 + 1$ theo cách tương tự.

::: proposition prop:dio-lebesgue
Phương trình $y^2 = x^3 + 7$ không có nghiệm nguyên.
:::

::: proof
Nếu $x$ chẵn, thì $y^2 \equiv 7 \pmod 8$, điều này không thể xảy ra. Vậy $x$ lẻ. Cộng 1 vào hai vế:
$$
y^2 + 1 = x^3 + 8 = (x + 2)(x^2 - 2x + 4) .
$$
Nhân tử thứ hai là $(x - 1)^2 + 3$. Vì $x$ lẻ, $(x - 1)^2 \equiv 0 \pmod 4$, nên nhân tử này dương và $\equiv 3 \pmod 4$. Một số nguyên dương đồng dư $3 \pmod 4$ có một ước nguyên tố $q \equiv 3 \pmod 4$, vì một tích các số nguyên tố đồng dư $1 \pmod 4$ thì đồng dư $1 \pmod 4$. Khi đó $q$ chia hết $y^2 + 1$, nên $-1$ là một số chính phương modulo $q$. Điều này mâu thuẫn với @thm:qres-supplements.
:::

## Tìm điểm

Một phép tìm kiếm bằng máy tính tìm được các nghiệm nhỏ của $y^2 = x^3 + k$, dù nó không chứng minh được rằng không còn nghiệm nào khác. Một bộ lọc rẻ làm nó nhanh hơn: $x^3 + k$ chỉ có thể là số chính phương nếu nó là số chính phương modulo các môđun nhỏ.

::: algorithm alg:dio-search (Các điểm nguyên của $y^2 = x^3 + k$)
1. cho $k$ và một cận $B$
2. với $x = -B, \dots, B$
3. | đặt $n = x^3 + k$; nếu $n < 0$, chuyển sang $x$ tiếp theo
4. | nếu $n$ không là số chính phương modulo 64, 63, 65 hoặc 11, chuyển sang $x$ tiếp theo
5. | nếu $n = y^2$ với $y = \lfloor \sqrt n \rfloor$, xuất ra $(x, \pm y)$
:::

Một số nguyên ngẫu nhiên vượt qua bốn phép thử với xác suất khoảng $1/120$, nên căn bậc hai hiếm khi phải tính. Hàm Go `Search` làm theo thuật toán, và các phép thử của nó xác nhận rằng $y^2 = x^3 - 2$ chỉ có $(3, \pm 5)$ với $|x| \leq 10^4$:

```go file=examples/T1/dio/dio.go region=search
// Search returns the integer points (x, y) of y^2 = x^3 + k with
// |x| <= bound, ordered by x and then by y. A value n = x^3 + k is
// tested for being a square only if it is a square modulo 64, 63, 65
// and 11; most values fail one of these tests and cost no square root.
func Search(k, bound int64) []Point {
    var out []Point
    for x := -bound; x <= bound; x++ {
        n := x*x*x + k
        if n < 0 {
            continue
        }
        ok := true
        for _, m := range filterMods {
            if !squareMod[m][n%m] {
                ok = false
                break
            }
        }
        if !ok {
            continue
        }
        if y := isqrt(n); y*y == n {
            if y > 0 {
                out = append(out, Point{x, -y})
            }
            out = append(out, Point{x, y})
        }
    }
    return out
}
```

Phép tìm kiếm cho những điều bất ngờ. Với $k = 17$ có tám nghiệm với $y > 0$, nghiệm lớn nhất là $5234^3 + 17 = 378661^2$.

## Giả thuyết Catalan

Các số 8 và 9 liên tiếp nhau, và cả hai đều là lũy thừa. Năm 1844, Catalan phát biểu, không kèm chứng minh, rằng điều này không xảy ra ở đâu khác [@catalan1844]. Nói cách khác, $x^p - y^q = 1$ có nghiệm duy nhất $3^2 - 2^3 = 1$ với các số nguyên $x, y, p, q \geq 2$. Định lý Lebesgue là trường hợp $q = 2$. Preda Mihăilescu chứng minh giả thuyết này năm 2002, dùng số học của các trường chia đường tròn, và chứng minh được công bố năm 2004 [@mihailescu2004].

::: check chk:dio-cubic
1. Tính $(1 + \sqrt{-2})^3$ và đọc ra một nghiệm của $y^2 = x^3 - 2$.
2. Chứng tỏ, bằng cách làm việc modulo 4, rằng $y^2 = x^3 + 7$ không có nghiệm với $x$ chẵn.
3. Vì sao một số nguyên dương $\equiv 3 \pmod 4$ có một ước nguyên tố $\equiv 3 \pmod 4$?
:::

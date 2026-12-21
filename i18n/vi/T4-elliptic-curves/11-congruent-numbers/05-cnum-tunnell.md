---
title: "Định lý Tunnell"
source: content/T4-elliptic-curves/11-congruent-numbers/05-cnum-tunnell.md
source_hash: "364dfa0e"
translator: agent
reviewed_by: ""
---

Hạng rất khó tính, và phép xuống thang 2 có thể thất bại, như với $n = 17$ trong @sec:tdsc-selmer. Năm 1983, Tunnell tìm ra một phép thử chỉ dùng số nghiệm nguyên của hai phương trình ba ẩn [@tunnell1983].

::: definition def:cnum-tunnell-counts (Các số đếm của Tunnell)
Với một số nguyên $m \geq 1$, đặt
$$ A(m) = \#\{ (x, y, z) \in \mathbb{Z}^3 : x^2 + 2y^2 + 8z^2 = m \} , \qquad B(m) = \#\{ (x, y, z) \in \mathbb{Z}^3 : x^2 + 2y^2 + 32z^2 = m \} , $$
$$ C(m) = \#\{ (x, y, z) \in \mathbb{Z}^3 : x^2 + 4y^2 + 8z^2 = m \} , \qquad D(m) = \#\{ (x, y, z) \in \mathbb{Z}^3 : x^2 + 4y^2 + 32z^2 = m \} . $$
:::

Mỗi số đếm đều hữu hạn, vì $|x|$, $|y|$ và $|z|$ không vượt quá $\sqrt m$. Dấu được tính đến: một nghiệm có $k$ tọa độ khác không đại diện cho $2^k$ bộ ba.

::: theorem thm:cnum-tunnell (Tunnell, chỉ phát biểu)
Cho $n \geq 1$ là một số nguyên không có ước chính phương.

1. Nếu $n$ lẻ và là số đồng dư thì $A(n) = 2B(n)$.
2. Nếu $n$ chẵn và là số đồng dư thì $C(n/2) = 2D(n/2)$.
3. Giả sử dạng yếu của giả thuyết Birch và Swinnerton-Dyer đúng cho $E_n$: hạng bằng cấp triệt tiêu của hàm L tại $s = 1$. Khi đó các mệnh đề đảo của 1 và 2 đúng.
:::

Kết quả này được gọi là **định lý Tunnell**. Đọc theo chiều ngược lại, các phần 1 và 2 cho một phép thử không cần điều kiện: nếu $A(n) \neq 2B(n)$ với $n$ lẻ, hoặc $C(n/2) \neq 2D(n/2)$ với $n$ chẵn, thì $n$ không là số đồng dư.

Ta không chứng minh định lý này. Đây là con đường chứng minh [@koblitz1993, Chapter IV]. Tunnell dựng hai dạng modula có trọng số $3/2$ mà các hệ số tại $n$ và tại $n/2$ là $A(n) - 2B(n)$ và $C(n/2) - 2D(n/2)$, sai khác một thừa số. Một định lý của Waldspurger liên hệ bình phương của hệ số đó với giá trị $L(E_n, 1)$ của hàm L trong Chương 12. Vậy hệ số triệt tiêu đúng khi $L(E_n, 1) = 0$. Nếu $L(E_n, 1) \neq 0$, định lý của Coates và Wiles về các đường cong có phép nhân phức cho hạng 0, nên $n$ không là số đồng dư theo @thm:cnum-congruent-rank. Nếu $L(E_n, 1) = 0$, giả thuyết dự đoán một hạng dương.

Các số đếm đến từ các chuỗi theta. Khai triển tích của ba chuỗi, hệ số của $q^m$ trong
$$ \sum_{x \in \mathbb{Z}} q^{x^2} \sum_{y \in \mathbb{Z}} q^{2y^2} \sum_{z \in \mathbb{Z}} q^{8z^2} = \sum_{m \geq 0} A(m)\, q^m $$
là $A(m)$. Với $q = e^{-\pi t}$ và $t > 0$, vế trái là $\theta(t)\,\theta(2t)\,\theta(8t)$, với [[theta-function|hàm theta]] của N5 (@def:gz-theta). Mỗi thừa số theta là một dạng có trọng số $1/2$, và đó là cách trọng số $3/2$ xuất hiện.

## Đếm bằng tay

Với $n = 1$, các nghiệm duy nhất của $x^2 + 2y^2 + 8z^2 = 1$ là $(\pm 1, 0, 0)$, và điều tương tự đúng cho $x^2 + 2y^2 + 32z^2 = 1$. Vậy $A(1) = B(1) = 2$, và $A(1) \neq 2B(1)$. Đây lại là định lý của Fermat: 1 không là số đồng dư.

Với $n = 17$, ta liệt kê các nghiệm của $x^2 + 2y^2 + 8z^2 = 17$ theo $z$.

- $z = 0$: $x^2 + 2y^2 = 17$ cần $y = \pm 2$ và $x = \pm 3$, cho 4 nghiệm.
- $z = \pm 1$: $x^2 + 2y^2 = 9$ cho $(\pm 3, 0)$ và $(\pm 1, \pm 2)$, nên có $2 \cdot (2 + 4) = 12$ nghiệm.

Vậy $A(17) = 16$. Với $B(17)$ chỉ $z = 0$ là phù hợp, vì $32 > 17$, và $B(17) = 4$. Vì $16 \neq 8$, số 17 không là số đồng dư. Đây là lời hứa của @sec:tdsc-selmer: $E_{17}$ có hạng 0, dù nhóm Selmer của nó có 16 phần tử. @fig:cnum-ellipsoid vẽ 16 nghiệm này.

::: figure fig:cnum-ellipsoid {fig=t4-cnum-ellipsoid width=0.8}
Elipxoit $x^2 + 2y^2 + 8z^2 = 17$, trong một phép chiếu cùng ba elip chính của nó, và 16 điểm nguyên của nó. Bốn điểm $(\pm 3, \pm 2, 0)$ nằm trên elip $z = 0$. Bốn điểm $(\pm 3, 0, \pm 1)$ và tám điểm $(\pm 1, \pm 2, \pm 1)$ nằm phía trên và phía dưới elip đó.
:::

Với $n = 5$, phương trình $x^2 + 2y^2 = 5$ vô nghiệm và $8z^2 \leq 5$ buộc $z = 0$. Vậy $A(5) = B(5) = 0$, và đẳng thức đúng, như phải xảy ra với số đồng dư 5. Đây là một trường hợp của một sự kiện tổng quát.

::: proposition prop:cnum-tunnell-zero (Các lớp 5, 6 và 7)
Nếu $n$ lẻ và $n \equiv 5$ hoặc $7 \pmod 8$ thì $A(n) = B(n) = 0$. Nếu $n \equiv 6 \pmod 8$ thì $C(n/2) = D(n/2) = 0$.
:::

::: proof
Cho $n$ lẻ. Trong một nghiệm của $x^2 + 2y^2 + 8z^2 = n$ hoặc $x^2 + 2y^2 + 32z^2 = n$, số $x$ lẻ, nên $x^2 \equiv 1 \pmod 8$. Ngoài ra $2y^2 \equiv 0$ hoặc $2 \pmod 8$, vì $y^2 \equiv 0, 1, 4 \pmod 8$. Vậy $n \equiv 1$ hoặc $3 \pmod 8$. Nếu $n \equiv 6 \pmod 8$ thì $n/2 \equiv 3 \pmod 4$, trong khi $x^2 + 4y^2 + 8z^2$ và $x^2 + 4y^2 + 32z^2$ đều $\equiv x^2 \equiv 0$ hoặc $1 \pmod 4$.
:::

Vậy tiêu chuẩn đúng với mọi $n \equiv 5, 6, 7 \pmod 8$ không có ước chính phương, như tính chẵn lẻ của @thm:cnum-parity dự đoán. Phép thử chỉ có nội dung khi $n \equiv 1, 2, 3 \pmod 8$.

::: example ex:cnum-ten (Số 10)
Lấy $n = 10$, nên $n/2 = 5$. Trong $x^2 + 4y^2 + 8z^2 = 5$, số hạng $8z^2$ buộc $z = 0$, và $x^2 + 4y^2 = 5$ buộc $y = \pm 1$ và $x = \pm 1$. Vậy $C(5) = 4$. Cùng bốn bộ ba đó là nghiệm của $x^2 + 4y^2 + 32z^2 = 5$, và không có nghiệm nào khác, nên $D(5) = 4$. Khi đó $C(5) = 4 \neq 8 = 2D(5)$, và phần 2 của @thm:cnum-tunnell cho thấy 10 không là số đồng dư. Chương 5 đã đi đến cùng câu trả lời bằng phép xuống thang 2: hạng Selmer của $E_{10}$ bằng 0. Ở đây phép đếm chỉ mất vài dòng, còn phép xuống thang phải thử 64 cặp ứng viên.
:::

## Bảng đến 50

::: proposition prop:cnum-tunnell-table (Các số không có ước chính phương đến 50)
Trong 31 số $n \leq 50$ không có ước chính phương, các số đồng dư là 19 số
$$ 5, 6, 7, 13, 14, 15, 21, 22, 23, 29, 30, 31, 34, 37, 38, 39, 41, 46, 47 , $$
và chúng đúng là các số thỏa tiêu chuẩn của @thm:cnum-tunnell.
:::

17 số $n \equiv 5, 6, 7 \pmod 8$ có cả hai số đếm bằng 0 theo @prop:cnum-tunnell-zero. 14 số còn lại có các số đếm sau, $A(n)$ và $B(n)$ với $n$ lẻ, $C(n/2)$ và $D(n/2)$ với $n$ chẵn:

| $n$ | $n \bmod 8$ | số đếm | tiêu chuẩn | $n$ | $n \bmod 8$ | số đếm | tiêu chuẩn |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 2, 2 | không thỏa | 26 | 2 | 12, 4 | không thỏa |
| 2 | 2 | 2, 2 | không thỏa | 33 | 1 | 16, 12 | không thỏa |
| 3 | 3 | 4, 4 | không thỏa | 34 | 2 | 8, 4 | thỏa |
| 10 | 2 | 4, 4 | không thỏa | 35 | 3 | 24, 8 | không thỏa |
| 11 | 3 | 12, 4 | không thỏa | 41 | 1 | 32, 16 | thỏa |
| 17 | 1 | 16, 4 | không thỏa | 42 | 2 | 8, 0 | không thỏa |
| 19 | 3 | 12, 4 | không thỏa | 43 | 3 | 12, 12 | không thỏa |

::: proof
Các số đếm được tính bằng @alg:cnum-tunnell dưới đây. Với 12 số không thỏa tiêu chuẩn, @thm:cnum-tunnell cho thấy $n$ không là số đồng dư. Với 19 số thỏa tiêu chuẩn, @alg:cnum-search với $H = 200$ tìm được một điểm có $y \neq 0$, trừ $n = 47$. Khi đó điểm có $x = 16851025/261121$ của @sec:tdsc-selmer đáp ứng yêu cầu. Theo @thm:cnum-triangles-points, mỗi điểm cho một tam giác.
:::

Vậy chứng minh này không dùng giả thuyết. Nó chỉ dùng @thm:cnum-tunnell (được trích dẫn) cho 12 trường hợp không thỏa, và 11 trong số đó đã được phép xuống thang 2 giải quyết ở Chương 5. Chỉ $n = 17$ cần đến định lý Tunnell. Với $n = 34$, $C(17) = 8$ đếm $(\pm 1, \pm 2, 0)$ và $(\pm 3, 0, \pm 1)$, còn $D(17) = 4$. Một tam giác có diện tích 34 đến từ điểm $(-2, 48)$ của $E_{34}$. @fig:cnum-tunnell vẽ hai số đếm đến 200.

::: pitfall pit:cnum-tunnell-holds (Khi tiêu chuẩn thỏa)
Một đẳng thức $A(n) = 2B(n)$ không chứng minh được $n$ là số đồng dư. Không có giả thuyết, @thm:cnum-tunnell không nói gì về một $n$ như vậy. Với 34, 41 và 65, đẳng thức đúng, và ta biết chúng là số đồng dư chỉ vì một phép tìm kiếm đã tìm được một điểm. Với $n \equiv 1, 2, 3 \pmod 8$, số gốc bằng $+1$. Vậy nếu Ш hữu hạn, một số đồng dư $n$ trong các lớp này có hạng chẵn, ít nhất là 2, theo @thm:cnum-parity. Một điểm vẫn đủ để giải quyết câu hỏi, nhưng không có gì bảo đảm rằng một phép tìm kiếm ngắn sẽ tìm ra nó.
:::

::: figure fig:cnum-tunnell {fig=t4-cnum-tunnell width=0.95}
Các số đếm của Tunnell cho 122 số $n \leq 200$ không có ước chính phương. Với mỗi $n$, cột bên trái là số đếm thứ nhất, $A(n)$ hoặc $C(n/2)$, và cột bên phải là hai lần số đếm thứ hai. Hai cột bằng nhau với 73 số. Đó là các $n \equiv 5, 6, 7 \pmod 8$, nơi cả hai cột bằng 0, và chín số 34, 41, 65, 137, 138, 145, 154, 161 và 194, được đánh dấu bằng các chấm.
:::

## Thuật toán

::: algorithm alg:cnum-tunnell (Các số đếm của Tunnell)
Đầu vào: một số nguyên $m \geq 1$ và các hệ số $\beta, \gamma \geq 1$ của $x^2 + \beta y^2 + \gamma z^2$.
1. $N \gets 0$
2. với $z = 0, 1, \dots$ chừng nào $\gamma z^2 \leq m$:
3. | với $y = 0, 1, \dots$ chừng nào $\gamma z^2 + \beta y^2 \leq m$:
4. | | $r \gets m - \gamma z^2 - \beta y^2$; nếu $r = x^2$ với $x \geq 0$: $N \gets N + 2^k$, trong đó $k$ là số thành phần khác không của $(x, y, z)$
5. trả về $N$
:::

Các vòng lặp mất khoảng $m/\sqrt{\beta\gamma}$ bước, nên cả bốn số đếm với $n < 1000$ chỉ mất một thoáng (@exr:cnum-compute).

```go file=examples/T4/congruent/tunnell.go region=tunnell
// Reps counts the triples (x, y, z) of integers with x^2 + b y^2 + c z^2 = m,
// for b, c >= 1. It runs over z and y and tests whether the rest is a square.
func Reps(m, b, c int64) int64 {
    var count int64
    for z := int64(0); c*z*z <= m; z++ {
        for y := int64(0); c*z*z+b*y*y <= m; y++ {
            r := m - c*z*z - b*y*y
            x := isqrt(r)
            if x*x != r {
                continue
            }
            k := int64(1) // the sign choices of the nonzero coordinates
            for _, v := range []int64{x, y, z} {
                if v != 0 {
                    k *= 2
                }
            }
            count += k
        }
    }
    return count
}

// Counts returns the two counts of Tunnell's theorem for n >= 1: the
// representations of n by x^2 + 2y^2 + 8z^2 and x^2 + 2y^2 + 32z^2 when n is
// odd, and of n/2 by x^2 + 4y^2 + 8z^2 and x^2 + 4y^2 + 32z^2 when n is even.
func Counts(n int64) (first, second int64) {
    if n%2 == 1 {
        return Reps(n, 2, 8), Reps(n, 2, 32)
    }
    return Reps(n/2, 4, 8), Reps(n/2, 4, 32)
}

// Criterion reports whether the first count is twice the second. For
// squarefree n, Tunnell's theorem says that n is not congruent when it fails.
func Criterion(n int64) bool {
    first, second := Counts(n)
    return first == 2*second
}

```

::: check chk:cnum-tunnell
1. Hãy tính $A(3)$ và $B(3)$, và xác định xem 3 có là số đồng dư không.
2. Vì sao $A(n) = 0$ với $n = 13$ mà không cần tìm kiếm?
3. Với $n = 42$, hãy tìm $C(21)$ và $D(21)$.
:::

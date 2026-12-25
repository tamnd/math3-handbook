---
title: "Địa phương và toàn cục"
source: content/T2-algebraic-number-theory/11-p-adic-numbers/06-padl-local-global.md
source_hash: "e1bd84bb"
translator: agent
reviewed_by: ""
---

## Một đường cônic tại mọi chỗ

Nếu một phương trình trên $\mathbb{Q}$ có một nghiệm trong $\mathbb{Q}$ thì nó có một nghiệm trong $\mathbb{R}$ và trong mọi $\mathbb{Q}_p$, vì các trường này chứa $\mathbb{Q}$. Ta gọi các nghiệm trong các bổ sung đầy đủ là *địa phương* và các nghiệm trong $\mathbb{Q}$ là *toàn cục*. Câu hỏi địa phương dễ hơn, vì dấu và các đồng dư quyết định nó. Với các đường cônic, các câu trả lời địa phương cùng nhau cho câu trả lời toàn cục.

::: theorem thm:padl-ternary (Các đường cônic) {lean="none: chứng minh dùng định lý Legendre về các phương trình toàn phương ba biến, mà Mathlib không có"}
Cho $a$, $b$, $c$ là các số hữu tỉ khác không. Phương trình
$$ ax^2 + by^2 + cz^2 = 0 $$ {#eq:padl-conic}
có một nghiệm trong $\mathbb{Q}$, với $x, y, z$ không cùng bằng không, khi và chỉ khi nó có một nghiệm như vậy trong $\mathbb{R}$ và trong $\mathbb{Q}_p$ với mọi số nguyên tố $p$.
:::

::: proof
Một chiều đã được chứng tỏ ở trên. Bây giờ giả sử có các nghiệm khác không trong $\mathbb{R}$ và trong mọi $\mathbb{Q}_p$.

*Rút gọn.* Các bước sau không làm đổi câu hỏi địa phương lẫn câu hỏi toàn cục.

- Nhân phương trình với một mẫu số chung. Vậy $a, b, c$ là các số nguyên.
- Nếu $d^2$ chia hết $a$ thì thay $a$ bởi $a/d^2$ và $x$ bởi $dx$. Làm như vậy với $b$ và $c$. Vậy $a, b, c$ không có ước chính phương.
- Nếu một số nguyên tố $p$ chia hết $a$, $b$ và $c$ thì chia phương trình cho $p$.
- Nếu $p$ chia hết $a$ và $b$ nhưng không chia hết $c$ thì thay $z$ bởi $pz$ và chia cho $p$. Các hệ số mới là $a/p$, $b/p$ và $pc$. Chúng không có ước chính phương, và $\lvert abc \rvert$ giảm đi $p$ lần. Các cặp khác cũng làm như vậy.

Sau hữu hạn bước, $a$, $b$, $c$ là các số nguyên không có ước chính phương và đôi một nguyên tố cùng nhau.

*Các điều kiện của Legendre.* Nghiệm trong $\mathbb{R}$ cho thấy $a$, $b$, $c$ không cùng một dấu. Cho $p$ là một số nguyên tố chia hết $a$, và cho $(x, y, z)$ là một nghiệm khác không trong $\mathbb{Q}_p$. Ta nhân nó với một lũy thừa của $p$, để $\max(\lvert x \rvert_p, \lvert y \rvert_p, \lvert z \rvert_p) = 1$. Khi đó $by^2 + cz^2 \equiv 0 \pmod p$, và $p$ không chia hết $bc$.

Giả sử $p$ chia hết $z$. Khi đó nó chia hết $y$, nên $p^2$ chia hết $ax^2 = -by^2 - cz^2$. Vì $a$ không có ước chính phương, $p$ chia hết $x$, và giá trị lớn nhất không phải $1$. Vậy $z$ khả nghịch, và $-bc \equiv (by/z)^2 \pmod p$. Do đó $-bc$ là một bình phương modulo mỗi ước nguyên tố của $\lvert a \rvert$. Vì $a$ không có ước chính phương, định lý phần dư Trung Hoa cho thấy $-bc$ là một bình phương modulo $\lvert a \rvert$. Tương tự $-ca$ là một bình phương modulo $\lvert b \rvert$, và $-ab$ là một bình phương modulo $\lvert c \rvert$. Theo @thm:qfld-legendre, có một nghiệm nguyên khác không.
:::

Chứng minh dùng các nghiệm trong $\mathbb{R}$ và trong $\mathbb{Q}_p$ với các số nguyên tố $p$ chia hết tích $abc$ đã rút gọn. Với $p = 2$, điều kiện là rỗng, vì mọi số nguyên là một bình phương modulo $2$. Vậy phép thử chỉ cần $\mathbb{R}$ và các số nguyên tố lẻ chia hết $abc$.

::: algorithm alg:padl-legendre (Các chỗ mà một đường cônic không có điểm) {lean="none: đặc tả của thuật toán là tiêu chuẩn địa phương cho các đường cônic, mà chứng minh dùng định lý Legendre mà Mathlib không có"}
Đầu vào: các số nguyên khác không $a$, $b$, $c$, không có ước chính phương và đôi một nguyên tố cùng nhau. Đầu ra: các số nguyên tố lẻ $p$ mà @eq:padl-conic chỉ có nghiệm không trong $\mathbb{Q}_p$, và $0$ nếu điều này đúng trong $\mathbb{R}$. Phương trình có một nghiệm hữu tỉ khác không khi và chỉ khi danh sách rỗng.

```go file=examples/T2/padic/padic.go region=legendre
// Fails returns the places of Q where a x^2 + b y^2 + c z^2 = 0 has only the
// zero solution. The place 0 is the real field, and the place 2 is left out.
// The coefficients are nonzero, squarefree and pairwise coprime.
func Fails(a, b, c int64) []int64 {
    var bad []int64
    if (a > 0) == (b > 0) && (b > 0) == (c > 0) {
        bad = append(bad, 0)
    }
    for _, t := range [][2]int64{{a, -b * c}, {b, -c * a}, {c, -a * b}} {
        for _, p := range oddPrimes(t[0]) {
            if !isSquare(t[1], p) {
                bad = append(bad, p)
            }
        }
    }
    return bad
}
```
:::

Danh sách là đúng. Với $p$ chia hết $a$, chứng minh cho thấy điều kiện là cần. Nếu $-bc$ là một bình phương modulo $p$ thì $x = 0$ và $y^2/z^2 = -c/b$ cho một nghiệm theo @prop:padl-squares. Với một số nguyên tố lẻ $p$ không chia hết $abc$, luôn có một nghiệm. Thật vậy $ax^2$ và $-c - by^2$ mỗi biểu thức nhận $(p + 1)/2$ giá trị modulo $p$, nên chúng có một giá trị chung. Điều này cho một nghiệm modulo $p$ với $z = 1$ mà trong đó $x$ hoặc $y$ khả nghịch, và @thm:padl-hensel nâng nó lên.

Chẳng hạn $3x^2 + 5y^2 - 7z^2 = 0$ có danh sách $3, 7$. Modulo $3$, ta cần $5 \cdot 7 = 35 \equiv 2$ là một bình phương, modulo $5$ ta cần $21 \equiv 1$ là một bình phương, và modulo $7$ ta cần $-15 \equiv 6$ là một bình phương. Chỉ điều thứ hai đúng. Phương trình $5x^2 + 7y^2 - 3z^2 = 0$ có danh sách rỗng và nghiệm $(1, 1, 2)$. Một chương trình xác nhận @thm:padl-ternary bằng cách tìm kiếm với mọi hệ số có $\lvert a \rvert, \lvert b \rvert, \lvert c \rvert \leq 20$.

## Nguyên lý tổng quát

Ý tưởng rằng các nghiệm tại mọi chỗ phải cho một nghiệm toàn cục là *nguyên lý địa phương-toàn cục*, cũng gọi là *nguyên lý Hasse*. Với các dạng toàn phương, nó đúng với số biến bất kỳ.

::: theorem thm:padl-hasse-minkowski (Hasse và Minkowski, được phát biểu) {lean="none: định lý Hasse và Minkowski cần lý thuyết dạng toàn phương trên các số p-adic, mà Mathlib không có"}
Cho $Q(x_1, \dots, x_n) = \sum_{i, j} a_{ij}x_ix_j$ với $a_{ij} = a_{ji} \in \mathbb{Q}$. Phương trình $Q(x_1, \dots, x_n) = 0$ có một nghiệm khác không trong $\mathbb{Q}^n$ khi và chỉ khi nó có một nghiệm như vậy trong $\mathbb{R}^n$ và trong $\mathbb{Q}_p^n$ với mọi số nguyên tố $p$.
:::

Đây là **định lý Hasse-Minkowski**. Mọi dạng toàn phương trên $\mathbb{Q}$ là một tổng $\sum a_iX_i^2$ trong các tọa độ thích hợp, nên @thm:padl-ternary là trường hợp $n = 3$, nếu không $a_i$ nào là $0$. Nếu một $a_i$ nào đó là $0$ thì ở đâu cũng có nghiệm. Với $n = 2$, định lý nói rằng một số hữu tỉ là một bình phương nếu nó là một bình phương tại mọi chỗ, và điều này suy ra từ $\lvert x \rvert_p = p^{-v_p(x)}$ và dấu. Về chứng minh với $n \geq 4$, xem [@serre1973]. Nó dùng định lý Dirichlet về các số nguyên tố trong cấp số cộng.

Với các phương trình khác, nguyên lý có thể sai. Trước hết ta lấy một biến.

::: example ex:padl-three-quadratics (Một nghiệm tại mọi chỗ và không có nghiệm trong $\mathbb{Q}$)
Cho $f(x) = (x^2 - 13)(x^2 - 17)(x^2 - 221)$, trong đó $221 = 13 \cdot 17$. Nó có một nghiệm trong $\mathbb{R}$. Cho $p$ là một số nguyên tố khác $2, 13, 17$. Tích của hai số không phải bình phương modulo $p$ là một bình phương modulo $p$, nên một trong các số $13, 17, 221$ là một bình phương modulo $p$. Theo @prop:padl-squares, nó là một bình phương trong $\mathbb{Q}_p$. Với $p = 2$, ta có $17 \equiv 1 \pmod 8$. Với $p = 13$, ta có $17 \equiv 2^2$, và với $p = 17$, ta có $13 \equiv 8^2$. Vậy $f(x)$ có một nghiệm tại mọi chỗ. Nó không có nghiệm trong $\mathbb{Q}$, vì $13$, $17$ và $221$ không phải bình phương.
:::

Đa thức này khả quy. Một ví dụ với một đường cong là của Selmer. Phương trình $3x^3 + 4y^3 + 5z^3 = 0$ có một nghiệm khác không trong $\mathbb{R}$ và trong mọi $\mathbb{Q}_p$, nhưng không có nghiệm nào như vậy trong $\mathbb{Q}$ [@selmer1951]. Ta phát biểu điều này mà không chứng minh.

::: check chk:padl-local-global
1. Rút gọn $6x^2 + 10y^2 - 15z^2 = 0$ để được các hệ số không có ước chính phương và đôi một nguyên tố cùng nhau.
2. Tại những chỗ nào thì $x^2 + y^2 = 3z^2$ chỉ có nghiệm không?
:::

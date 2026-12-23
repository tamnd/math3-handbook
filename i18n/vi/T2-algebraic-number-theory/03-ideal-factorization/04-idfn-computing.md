---
title: "Tính toán với các iđêan"
source: content/T2-algebraic-number-theory/03-ideal-factorization/04-idfn-computing.md
source_hash: "1c339fce"
translator: agent
reviewed_by: ""
---

Hai danh sách phần tử sinh có thể cho cùng một iđêan, như $(3, 1 + \sqrt{-26}) = (3, 2 - \sqrt{-26})$ cho thấy. Một chương trình cần một dạng cho mỗi iđêan. A6 có dạng này cho các nhóm con của $\mathbb{Z}^n$, và theo @cor:nfld-ideal-rank một iđêan là một nhóm con như vậy.

## Một ma trận cho mỗi iđêan

Cố định một cơ sở nguyên $\omega_1, \dots, \omega_n$ của $K$ với $\omega_1 = 1$. Có một cơ sở như vậy, vì nhóm $\mathcal{O}_K/\mathbb{Z}$ không có phần tử nào có cấp hữu hạn ngoài $0$. Ta viết các tọa độ của một phần tử theo thứ tự $\omega_n, \dots, \omega_1$, nên tọa độ của $1$ đứng cuối. Khi đó một cơ sở của một iđêan khác không $\mathfrak{a}$ cho một ma trận $n \times n$ gồm các số nguyên, với các hàng ứng với các phần tử của cơ sở. Mọi cơ sở của $\mathfrak{a}$ cho các ma trận mà các hàng sinh ra cùng một nhóm. Theo A6, @thm:pidm-hermite, chúng có chung một [[hermite-normal-form|dạng chuẩn Hermite]].

::: definition def:idfn-hermite (Dạng chuẩn Hermite của iđêan) {lean="none: Mathlib không có dạng chuẩn Hermite của các ma trận nguyên"}
Ta gọi **dạng chuẩn Hermite của iđêan** $\mathfrak{a} \neq 0$ ứng với cơ sở nguyên $1 = \omega_1, \dots, \omega_n$ là dạng chuẩn Hermite của ma trận của một cơ sở của $\mathfrak{a}$ trong các tọa độ $\omega_n, \dots, \omega_1$.
:::

Nó là một ma trận tam giác trên có đường chéo dương, và các phần tử nằm phía trên một phần tử đường chéo $h$ thuộc $\{0, \dots, h - 1\}$. Hai iđêan bằng nhau khi và chỉ khi các ma trận của chúng bằng nhau. Theo @prop:idfn-norm-determinant chuẩn là tích của đường chéo. Hàng cuối ứng với một số nguyên hữu tỉ, số nguyên dương nhỏ nhất trong $\mathfrak{a}$. @fig:idfn-hermite cho một ví dụ có chuẩn $9$.

::: figure fig:idfn-hermite {fig=t2-idfn-hermite width=0.8}
Iđêan $(2 + \sqrt{-5})$ của $\mathbb{Z}[\sqrt{-5}]$ với hai cơ sở. Bên trái: $\gamma = 2 + \sqrt{-5}$ và $\gamma\sqrt{-5} = -5 + 2\sqrt{-5}$. Bên phải: cơ sở $2 + \sqrt{-5}, 9$ của dạng chuẩn Hermite. Cả hai ô có diện tích gấp $9$ lần một ô của vành.
:::

Trong một trường bậc hai ta có thể liệt kê mọi ma trận này. Cho $\omega$ là $\sqrt d$ hoặc $(1 + \sqrt d)/2$, sao cho $1, \omega$ là cơ sở nguyên của @ex:nfld-quadratic.

::: proposition prop:idfn-quadratic-ideals (Các iđêan của một trường bậc hai) {lean="none: mô tả các iđêan của một trường bậc hai bằng ba số nguyên cần dạng chuẩn Hermite và một phép tính chuẩn, và Mathlib không có cả hai"}
Cho $K$ là một trường bậc hai với cơ sở nguyên $1, \omega$. Các iđêan khác không của $\mathcal{O}_K$ là các nhóm
$$ c\,\bigl(\mathbb{Z}a + \mathbb{Z}(b + \omega)\bigr), \qquad a, c \geq 1, \quad 0 \leq b < a, \quad a \mid \operatorname{N}(b + \omega) , $$ {#eq:idfn-quadratic-ideal}
mỗi nhóm ứng với đúng một bộ ba $(a, b, c)$. Chuẩn là $ac^2$.
:::

::: proof
Cho $\omega^2 = t\omega - m$ với các số nguyên $t$ và $m$. Cho dạng chuẩn Hermite của một iđêan có các hàng $c, b_1$ và $0, a_1$. Khi đó $a_1\omega$ và $\omega(b_1 + c\omega) = (b_1 + ct)\omega - cm$ nằm trong iđêan. Các hệ số của $\omega$ trong iđêan là các bội của $c$. Vậy $c \mid a_1$ và $c \mid b_1$, và iđêan có dạng @eq:idfn-quadratic-ideal với $a_1 = ca$, $b_1 = cb$ và $0 \leq b < a$. Bây giờ $\mathbb{Z}a + \mathbb{Z}(b + \omega)$ cũng là một iđêan. Nó chứa tích của $b + \omega$ và liên hợp của nó, đó là số nguyên $\operatorname{N}(b + \omega)$. Các số nguyên hữu tỉ trong nó là các bội của $a$, nên $a \mid \operatorname{N}(b + \omega)$.

Ngược lại giả sử có bốn điều kiện, và cho $\delta = b + \omega$. Nhóm $\mathbb{Z}a + \mathbb{Z}\delta$ chứa $a\delta$ và $\delta^2 = \operatorname{Tr}(\delta)\delta - \operatorname{N}(\delta)$. Vậy nó đóng với phép nhân với $\delta$, và với $\omega = \delta - b$. Do đó nó là một iđêan. Ma trận có các hàng $c, cb$ và $0, ca$ ở dạng chuẩn Hermite, nên nó xác định bộ ba, và định thức của nó là $ac^2$.
:::

::: example ex:idfn-norm-six (Các iđêan có chuẩn 2, 3 và 6)
Trong $\mathbb{Z}[\sqrt{-5}]$ điều kiện là $a \mid b^2 + 5$, và $ac^2 \in \{2, 3, 6\}$ buộc $c = 1$. Với $a = 2$ chỉ $b = 1$ dùng được, với $a = 3$ có $b = 1, 2$, và với $a = 6$ có $b = 1, 5$. Vậy ta được $\mathfrak{p}_2$ có chuẩn $2$, $\mathfrak{p}_3$ và $\mathfrak{p}_3'$ có chuẩn $3$, và hai iđêan có chuẩn $6$. Chúng là $\mathbb{Z}6 + \mathbb{Z}(1 + \sqrt{-5}) = (1 + \sqrt{-5})$ và $\mathbb{Z}6 + \mathbb{Z}(5 + \sqrt{-5}) = (1 - \sqrt{-5})$. Như một nhóm, vành có $12$ nhóm con chỉ số $6$ (A4, @prop:snf-sublattice-count), và chỉ hai trong số đó là iđêan. @fig:idfn-ideals vẽ $\mathfrak{p}_2$, $\mathfrak{p}_3$ và tích $(1 + \sqrt{-5})$ của chúng.
:::

::: figure fig:idfn-ideals {fig=t2-idfn-ideals width=1.0}
Ba iđêan của $\mathbb{Z}[\sqrt{-5}]$ như các dàn con, với các chuẩn $2$, $3$ và $6$. Ô tô đậm ứng với cơ sở $b + \sqrt{-5}, a$. Iđêan thứ ba là tích của hai iđêan đầu.
:::

## Tổng, tích, giao, thương

Các phép toán khác là các phép rút gọn hàng. Nếu $\mathfrak{a}$ và $\mathfrak{b}$ có các cơ sở $\alpha_i$ và $\beta_j$, thì $\mathfrak{a} + \mathfrak{b}$ sinh bởi mọi $\alpha_i$ và $\beta_j$, còn $\mathfrak{a}\mathfrak{b}$ sinh bởi $n^2$ tích $\alpha_i\beta_j$. A6, @alg:pidm-hermite, đưa ma trận gồm các hàng này về dạng chuẩn Hermite.

::: algorithm alg:idfn-ideal (Tổng, tích và chuẩn của các iđêan) {lean="none: thuật toán làm việc trên dạng chuẩn Hermite của các iđêan, mà Mathlib không có"}
Đầu vào: các iđêan khác không $\mathfrak{a}$ và $\mathfrak{b}$ của $\mathcal{O}_K$ ở dạng chuẩn Hermite. Đầu ra: $\mathfrak{a} + \mathfrak{b}$ và $\mathfrak{a}\mathfrak{b}$ ở dạng chuẩn Hermite, và $\operatorname{N}\mathfrak{a}$.

```go file=examples/T2/ideals/ideals.go region=arithmetic
// Sum returns a + b, the ideal that a and b generate.
func (r Ring) Sum(a, b Ideal) Ideal {
    return echelon(slices.Concat(clone(a), clone(b)), r.N())
}

// Prod returns the product ab. It is spanned by the products of basis elements.
func (r Ring) Prod(a, b Ideal) Ideal {
    var rows []Elem
    for _, x := range a {
        for _, y := range b {
            rows = append(rows, r.Mul(x, y))
        }
    }
    return echelon(rows, r.N())
}

// Norm returns the norm of a, the product of the diagonal entries.
func (a Ideal) Norm() int64 {
    m := int64(1)
    for i := range a {
        m *= a[i][i]
    }
    return m
}
```
:::

Chương trình lưu các tọa độ theo thứ tự $\omega_1, \dots, \omega_n$, nên các ma trận của nó là các ma trận ở trên với các hàng và các cột theo thứ tự ngược lại. Các tích của các phần tử cơ sở dùng phép nhân của vành, như trong @alg:nfld-arithmetic.

Với giao, ta viết một hàng $(x, x)$ có độ dài $2n$ cho mỗi phần tử cơ sở $x$ của $\mathfrak{a}$, và một hàng $(y, 0)$ cho mỗi phần tử cơ sở $y$ của $\mathfrak{b}$. Trong nhóm sinh bởi $2n$ hàng này, một vectơ $(0, z)$ có $z \in \mathfrak{a}$ nhờ nửa sau, và $z \in \mathfrak{b}$ vì nửa đầu triệt tiêu. Mọi $z \in \mathfrak{a} \cap \mathfrak{b}$ đều xuất hiện. Trong dạng chuẩn Hermite các hàng có nửa đầu bằng $0$ là một cơ sở của các vectơ này, nên chúng cho $\mathfrak{a} \cap \mathfrak{b}$. Cùng thủ thuật đó với các hàng $(x\beta_j, x)$ với $x$ trong cơ sở nguyên và $(y, 0)$ với $y$ trong cơ sở của $\mathfrak{a}$ tìm ra các $x$ có $x\beta_j \in \mathfrak{a}$. Với mọi $j$ cùng lúc, điều này cho thương $(\mathfrak{a} : \mathfrak{b}) = \{x \in \mathcal{O}_K : x\mathfrak{b} \subseteq \mathfrak{a}\}$. Nó là $\mathfrak{a}\mathfrak{b}^{-1}$ khi $\mathfrak{b}$ chia hết $\mathfrak{a}$. Một phép thử của gói chương trình so sánh các chương trình này với các quy tắc
$$ \operatorname{N}(\mathfrak{a}\mathfrak{b}) = \operatorname{N}\mathfrak{a}\operatorname{N}\mathfrak{b}, \qquad (\mathfrak{a} + \mathfrak{b})(\mathfrak{a} \cap \mathfrak{b}) = \mathfrak{a}\mathfrak{b}, \qquad (\mathfrak{a}\mathfrak{b} : \mathfrak{b}) = \mathfrak{a} $$
với các iđêan ngẫu nhiên của bốn vành.

## Hai phần tử sinh và các thặng dư cho trước

Theo A7, @prop:dede-two-generators, mọi iđêan khác không $\mathfrak{a}$ có hai phần tử sinh, và phần tử thứ nhất có thể là một phần tử khác không bất kỳ của $\mathfrak{a}$. Một lựa chọn tốt là số nguyên dương nhỏ nhất của $\mathfrak{a}$, mà ma trận cho thấy. Trong một trường bậc hai @eq:idfn-quadratic-ideal cho ngay phần tử sinh thứ hai, $\mathfrak{a} = (ca, c(b + \omega))$.

[[chinese-remainder-theorem|Định lý phần dư Trung Hoa]] đúng với các iđêan theo A7, @prop:dede-crt. Với các nguyên tố khác nhau $\mathfrak{p}_1, \dots, \mathfrak{p}_r$ của $K$ ta có thể cho trước một phần tử modulo một lũy thừa của mỗi $\mathfrak{p}_i$. Để tính phần tử đó với hai iđêan nguyên tố cùng nhau, ta tìm $u \in \mathfrak{a}$ và $v \in \mathfrak{b}$ với $u + v = 1$. Phép rút gọn tìm ra $\mathfrak{a} + \mathfrak{b} = (1)$ cho chúng. Khi đó $rv + su$ đồng dư với $r$ modulo $\mathfrak{a}$ và với $s$ modulo $\mathfrak{b}$.

::: example ex:idfn-crt (Hai thặng dư cùng một lúc)
Tìm $x \in \mathbb{Z}[\sqrt{-5}]$ với $x \equiv 1 \pmod{\mathfrak{p}_3}$ và $x \equiv 2 \pmod{\mathfrak{p}_3'}$. Số $u = 2 - \sqrt{-5} = 3 - (1 + \sqrt{-5})$ thuộc $\mathfrak{p}_3$, số $v = -1 + \sqrt{-5}$ thuộc $\mathfrak{p}_3'$, và $u + v = 1$. Vậy $x = 1 \cdot v + 2 \cdot u = 3 - \sqrt{-5}$ là nghiệm của cả hai. Các nghiệm khác sai khác nó bởi các phần tử của $\mathfrak{p}_3 \cap \mathfrak{p}_3' = (3)$, và nghiệm ngắn nhất là $-\sqrt{-5}$.
:::

::: check chk:idfn-computing
1. Tìm dạng chuẩn Hermite của $(3)$ và của $\mathfrak{p}_7 = (7, 3 + \sqrt{-5})$ trong $\mathbb{Z}[\sqrt{-5}]$.
2. Liệt kê các iđêan có chuẩn $4$ trong $\mathbb{Z}[\sqrt{-5}]$ bằng @prop:idfn-quadratic-ideals.
3. Cho $\theta = \sqrt[3]{2}$. Tìm dạng chuẩn Hermite của iđêan $(\theta)$ của $\mathbb{Z}[\theta]$ ứng với cơ sở $1, \theta, \theta^2$.
:::

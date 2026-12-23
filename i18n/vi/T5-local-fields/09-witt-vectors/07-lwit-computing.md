---
title: "Tính toán với các vectơ Witt"
source: content/T5-local-fields/09-witt-vectors/07-lwit-computing.md
source_hash: "1ec621f7"
translator: agent
reviewed_by: ""
---

Ta có hai cách để cộng trong $W_n(\mathbb{F}_q)$. Cách thứ nhất dùng các đa thức $S_i$. Cách thứ hai dùng các chữ số Teichmüller. Cách thứ nhất dùng được với mọi vành $A$, còn cách thứ hai nhanh hơn.

## Các đa thức

::: algorithm alg:lwit-polynomials (Các đa thức của một phép toán)
1. cho trước một số nguyên tố $p$, một độ dài $N$ và một đa thức $\Phi \in \mathbb{Z}[X, Y]$
2. với $n = 0, \dots, N - 1$: tính $r = \Phi(w_n(X_0, \dots, X_n), w_n(Y_0, \dots, Y_n)) - \sum_{i < n} p^i\Phi_i^{p^{n - i}}$
3. chia mỗi hệ số của $r$ cho $p^n$ và gọi kết quả là $\Phi_n$; nếu có số dư khác $0$ thì điều đó mâu thuẫn với @thm:lwit-integral
4. trả về $\Phi_0, \dots, \Phi_{N - 1}$
:::

```go file=examples/T5/witt/witt.go region=polynomials
// Structure returns f_0, ..., f_(size-1) with w_n(f) = phi(w_n(X), w_n(Y)).
func Structure(p, size int, phi func(x, y Poly) Poly) ([]Poly, error) {
    var x, y, f []Poly
    for n := 0; n < size; n++ {
        x, y = append(x, X(n)), append(y, Y(n))
        r := phi(Ghost(p, n, x), Ghost(p, n, y))
        r.AddTo(Ghost(p, n, f), big.NewInt(-1)) // f has only n entries here
        q := big.NewInt(int64(pow(p, n)))
        for m, a := range r {
            b, rest := new(big.Int).QuoRem(a, q, new(big.Int))
            if rest.Sign() != 0 {
                return nil, fmt.Errorf("witt: %v is not divisible by %v", a, q)
            }
            r[m] = b
        }
        f = append(f, r)
    }
    return f, nil
}
```

Ở đây `Ghost(p, n, f)` là $w_n(f_0, \dots, f_n)$, và nếu thiếu $f_n$ thì nó được tính là $0$. Các kết quả lớn đến mức nào? Ta gán cho các biến $X_i$ và $Y_i$ trọng số $p^i$. Trọng số của một đơn thức là tổng các trọng số của các thừa số của nó.

::: proposition prop:lwit-weight (Trọng số và bậc của $S_n$) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Mọi đơn thức của $S_n$ đều có trọng số $p^n$. Với $n \geq 1$, hệ số của $X_0^{p^n - 1}Y_0$ trong $S_n$ là $-1$. Do đó $S_n$ có bậc $p^n$.
:::

::: proof
Ta dùng quy nạp theo $n$, bắt đầu từ $S_0 = X_0 + Y_0$. Các đa thức $w_n(X_0, \dots, X_n)$ và $w_n(Y_0, \dots, Y_n)$ chỉ có các đơn thức với trọng số $p^n$. Điều này cũng đúng với $S_i^{p^{n - i}}$ khi $i < n$, vì $S_i$ có trọng số $p^i$. Do đó nó đúng với $p^nS_n$.

Để tìm hệ số, ta đặt $X_i = Y_i = 0$ với $i \geq 1$ và tính modulo $Y_0^2$. Theo phần đầu, với $i \geq 1$, đa thức $S_i$ trở thành $c_iX_0^{p^i - 1}Y_0$ modulo $Y_0^2$. Không có hạng tử $X_0^{p^i}$, vì $S_i(X; 0) = X_i$. Với $1 \leq i < n$, lũy thừa $S_i^{p^{n - i}}$ bằng $0$ modulo $Y_0^2$. Phần còn lại của @eq:lwit-integral là
$$ X_0^{p^n} + p^nX_0^{p^n - 1}Y_0 + p^nc_nX_0^{p^n - 1}Y_0 \equiv X_0^{p^n} \pmod{Y_0^2} . $$
Do đó $c_n = -1$. Các biến có trọng số ít nhất là $1$, nên không có đơn thức nào với trọng số $p^n$ có bậc lớn hơn $p^n$.
:::

Trong mỗi bước, bậc được nhân với $p$. Số hạng tử tăng nhanh hơn nhiều, như ta thấy trong @fig:lwit-growth. Khi $p = 5$, các đa thức $S_0, S_1, S_2$ có $2$, $6$ và $134$ hạng tử. Các hệ số cũng tăng: khi $p = 3$, giá trị tuyệt đối lớn nhất của một hệ số trong $S_3$ là $735103$.

::: figure fig:lwit-growth {fig=t5-lwit-growth width=0.8}
Số hạng tử của $S_n$ trên $\mathbb{Z}$ theo thang lôgarit. Khi $p = 2$ và $n = 0, \dots, 5$, số này là $2, 3, 8, 40, 454, 12576$. Khi $p = 3$ và $n = 0, \dots, 3$, số này là $2, 4, 24, 640$. Trên thang như vậy, một tỉ lệ tăng không đổi sẽ cho các điểm nằm trên một đường thẳng. Ở đây dãy điểm cong lên phía trên.
:::

## Các chữ số Teichmüller

Đặt $q = p^f$ và $\mathbb{F}_q = \mathbb{F}_p[z]/(\bar g)$ với $\bar g$ là một đa thức bất khả quy có hệ số cao nhất 1, và cho $g \in \mathbb{Z}[z]$ là một đa thức nâng có hệ số cao nhất 1. Khi đó $\mathcal{O} = \mathbb{Z}_p[z]/(g)$ là vành các số nguyên của mở rộng không phân nhánh $K_f$, và $\mathcal{O}/p^n\mathcal{O}$ là một vành gồm các đa thức có hệ số trong $\mathbb{Z}/p^n$. Theo @cor:lwit-unramified, đó là $W_n(\mathbb{F}_q)$. Đẳng cấu được cho bởi @eq:lwit-teichmuller-series.

::: algorithm alg:lwit-add (Tính tổng trong $W_n(\mathbb{F}_q)$ bằng các chữ số)
1. cho trước $x, y \in W_n(\mathbb{F}_q)$
2. tính $s = \sum_{i < n} [x_i^{1/p^i}]\,p^i + \sum_{i < n} [y_i^{1/p^i}]\,p^i$ trong $\mathcal{O}/p^n\mathcal{O}$
3. với $i = 0, \dots, n - 1$: gọi $a_i$ là lớp của $s$ modulo $p$, và thay $s$ bằng $(s - [a_i])/p$
4. trả về $(a_0, a_1^p, \dots, a_{n - 1}^{p^{n - 1}})$
:::

Trong bước 3, ta biết phần tử $s$ modulo $p^{n - i}$ trước phép chia và modulo $p^{n - i - 1}$ sau phép chia. Như vậy là đủ cho các chữ số còn lại. Ta tìm đại diện $[a]$ như trong @thm:lcdv-teichmuller: lấy một phần tử nâng bất kỳ rồi lấy lũy thừa bậc $q$ liên tiếp $n - 1$ lần. Căn $x_i^{1/p^i}$ là một lũy thừa của $x_i$, vì lũy thừa thứ $f$ của ánh xạ Frobenius là ánh xạ đồng nhất trên $\mathbb{F}_q$.

```go file=examples/T5/witt/witt.go region=add
// Value is the element of O with the components x: the sum of the terms
// p^i * [x_i^(1/p^i)].
func (r *Ring) Value(x Vec) []int {
    s := make([]int, r.F)
    for i := r.N - 1; i >= 0; i-- {
        for j, c := range r.Teichmuller(r.frob(x[i], -i)) {
            s[j] = r.mod(r.P*s[j]+c, r.M)
        }
    }
    return s
}

// Components is the inverse of Value: it splits off one digit at a time.
func (r *Ring) Components(s []int) Vec {
    x := make(Vec, r.N)
    s = append([]int(nil), s...)
    for i := range x {
        a := make([]int, r.F)
        for j := range a {
            a[j] = s[j] % r.P
        }
        x[i] = r.frob(a, i)
        for j, c := range r.Teichmuller(a) {
            s[j] = r.mod(s[j]-c, r.M) / r.P
        }
    }
    return x
}
```

Tổng là `Components` của tổng hai giá trị, và tích là `Components` của tích hai giá trị đó. Để tính một tổng, ta cần $3n$ đại diện. Với mỗi đại diện, ta tính $n - 1$ lũy thừa với số mũ $q$, tức là khoảng $n f\log_2 p$ phép bình phương trong $\mathcal{O}/p^n\mathcal{O}$. Vậy khối lượng tính toán chỉ tăng như một lũy thừa của $n$, trong khi riêng bậc của $S_n$ đã là $p^n$.

::: example ex:lwit-both-ways (Một tổng tính theo hai cách)
Lấy $p = 2$ và $\mathbb{F}_4 = \{0, 1, \omega, \omega^2\}$. Ta tính $(1, 0, 0) + (\omega, 0, 0)$ trong $W_3(\mathbb{F}_4)$.

*Bằng các đa thức.* Ta có $S_0 = 1 + \omega = \omega^2$ và $S_1 = -1 \cdot \omega = \omega$. Nếu mọi biến trừ $X_0$ và $Y_0$ đều bằng $0$ thì
$$ S_2 = - X_0^3Y_0 - 2X_0^2Y_0^2 - X_0Y_0^3 , $$ {#eq:lwit-s-two-short}
như bạn sẽ thấy trong @exr:lwit-s-two. Giá trị là $\omega + \omega^3 = \omega + 1 = \omega^2$. Do đó tổng là $(\omega^2, \omega, \omega^2)$.

*Bằng các chữ số.* Trong $\mathcal{O} = \mathbb{Z}_2[\omega]$, tổng của các giá trị là $1 + \omega = -\omega^2$. Modulo $8$, tổng này là $7\omega^2 = \omega^2 + 2\omega^2 + 4\omega^2$, và $\omega^2$ là một đại diện Teichmüller. Các chữ số là $a_0 = a_1 = a_2 = \omega^2$. Các thành phần là $\omega^2$, $(\omega^2)^2 = \omega$ và $(\omega^2)^4 = \omega^2$.
:::

::: check chk:lwit-computing
1. Trong một đơn thức của $P_n$, chỉ lấy các thừa số $X_i$. Chúng có tổng trọng số là bao nhiêu?
2. Hãy thực hiện các bước từ 2 đến 4 của @alg:lwit-add cho $(2, 0) + (2, 0)$ trong $W_2(\mathbb{F}_3)$.
3. Vì sao kết quả của @alg:lwit-add không phụ thuộc vào cách chọn đa thức nâng $g$?
:::

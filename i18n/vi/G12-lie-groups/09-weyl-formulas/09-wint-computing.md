---
title: "Tính toán"
source: content/G12-lie-groups/09-weyl-formulas/09-wint-computing.md
source_hash: "7f668198"
translator: agent
reviewed_by: ""
---

Một chương trình có thể lưu một đặc trưng như một bảng từ các trọng đến các số nguyên, không có sai số làm tròn. Cho $G$ nửa đơn. Ta lưu một trọng $\mu$ bằng các số $\mu(\alpha_1^\vee), \dots, \mu(\alpha_\ell^\vee)$. Khi đó $\rho = (1, \dots, 1)$, và $s_i\mu = \mu - \mu(\alpha_i^\vee)\alpha_i$.

## Đặc trưng

Cho $n$ là bảng của $e^{-\rho}A_{\lambda + \rho}$. Theo @eq:wint-a-rho, ta phải chia nó cho $1 - e^{-\alpha}$ với mỗi $\alpha \in \Phi^+$. Nếu $q$ là thương thì $q(\mu) - q(\mu + \alpha) = n(\mu)$. Vậy
$$ q(\mu) = \sum_{j \ge 0} n(\mu + j\alpha) . $$ {#eq:wint-division}

::: algorithm alg:wint-character (Các trọng cùng với bội của chúng)
Đầu vào: một cơ sở nghiệm của hệ nghiệm và một trọng trội $\lambda$. Đầu ra: bảng của $\chi_\lambda$.

1. Tìm các điểm $w(\lambda + \rho)$ với các dấu $\det(w)$: bắt đầu với $\lambda + \rho$ và áp dụng các $s_i$ cho đến khi không có gì mới xuất hiện. Mỗi bước đổi dấu.
2. Cho $n$ là bảng có giá trị $\det(w)$ tại $w(\lambda + \rho) - \rho$.
3. Với mỗi nghiệm dương $\alpha$, thay $n$ bằng các tổng @eq:wint-division.
:::

Theo @lem:wint-dominant, các điểm trong bước 1 đều khác nhau, nên các dấu được định nghĩa tốt. Sau mỗi phép chia, bảng là hữu hạn: tích của đặc trưng với các nhân tử còn lại là một tổng hữu hạn, và một thương theo $1 - e^{-\alpha}$ có hữu hạn số hạng là duy nhất. Trong đoạn mã, `Orbit` làm bước 1.

```go file=examples/G12/weyl/weyl.go region=character
func (g Group) Character(lambda Weight) map[Weight]int {
    n := map[Weight]int{} // the numerator times e^(-rho)
    for x, sign := range g.Orbit(add(lambda, 1, g.rho())) {
        n[add(x, -1, g.rho())] = sign
    }
    for _, alpha := range g.PositiveRoots() {
        n = g.divide(n, alpha)
    }
    return n
}

// divide returns n/(1 - e^(-alpha)).
func (g Group) divide(n map[Weight]int, alpha Weight) map[Weight]int {
    q := map[Weight]int{}
    done := map[Weight]bool{}
    for _, x := range g.descending(n) {
        for sum := 0; !done[x]; x = add(x, -1, alpha) {
            done[x] = true
            sum += n[x] // the sum of n over x, x + alpha, x + 2 alpha, ...
            if sum == 0 {
                break
            }
            q[x] = sum
        }
    }
    return q
}
```

Các khóa đến theo thứ tự giảm dần, nên mỗi tổng bắt đầu ở đầu trên của đường thẳng của nó theo hướng $\alpha$. Các phép kiểm thử so sánh tổng của các bội với @cor:wint-dimension cho $SU(n)$ với $n \le 5$, $Sp(n)$ với $n \le 4$, $SO(m)$ với $m \le 9$ và $G_2$. Với $SO(m)$, chương trình cũng kiểm tra những trọng nào nằm trong $X^*(T)$.

## Tích tensor

Một cách để tách $V(\lambda) \otimes V(\mu)$ là lấy ra các trọng cao nhất: tìm một trọng tối đại trong tích của hai đặc trưng, trừ đi đặc trưng của biểu diễn ứng với nó, và lặp lại. Có một cách nhanh hơn. Như trong @eq:wint-add-box
$$ \chi_\lambda\,A_{\mu + \rho} = \sum_\nu (\dim V(\lambda)_\nu)\,A_{\mu + \nu + \rho} , $$ {#eq:wint-tensor}
vì $W$ hoán vị các trọng $\nu$ của $V(\lambda)$ và giữ nguyên các bội. Đây là @lem:wchf-tensor cho nhóm. Vế trái là $\sum_\kappa n_\kappa A_{\kappa + \rho}$, trong đó $n_\kappa$ là bội của $V(\kappa)$ trong tích.

::: algorithm alg:wint-tensor (Các thành phần của một tích tensor)
Đầu vào: các trọng trội $\lambda$ và $\mu$. Đầu ra: các bội $n_\kappa$ của các $V(\kappa)$ trong $V(\lambda) \otimes V(\mu)$.

1. Tính các trọng $\nu$ của $V(\lambda)$ với các bội $m$ của chúng.
2. Với mỗi $\nu$, cho $x = \mu + \nu + \rho$. Áp dụng một $s_i$ với $x(\alpha_i^\vee) < 0$ cho đến khi không còn $s_i$ nào như vậy, và mỗi lần thì đổi dấu. Nếu một $x(\alpha_i^\vee)$ nào đó bằng $0$ thì $A_x = 0$, và $\nu$ không đóng góp gì.
3. Trong trường hợp còn lại, cộng $\pm m$ vào $n_{x - \rho}$.
:::

```go file=examples/G12/weyl/weyl.go region=tensor
func (g Group) Tensor(lambda, mu Weight) map[Weight]int {
    parts := map[Weight]int{}
    for nu, m := range g.Character(lambda) {
        x := add(add(mu, 1, nu), 1, g.rho())
        if sign := g.toChamber(&x); sign != 0 {
            x = add(x, -1, g.rho())
            parts[x] += sign * m
            if parts[x] == 0 {
                delete(parts, x)
            }
        }
    }
    return parts
}

// toChamber moves x into the open chamber and returns det(w) of the element
// that was used, or 0 if x lies on a mirror.
func (g Group) toChamber(x *Weight) int {
    sign := 1
    for i := 0; i < len(g.Cartan); i++ {
        switch {
        case x[i] == 0:
            return 0
        case x[i] < 0:
            *x = add(*x, -x[i], g.Cartan[i])
            sign, i = -sign, -1 // start again
        }
    }
    return sign
}
```

Bước 2 kết thúc, vì mỗi $s_i$ làm cho $x$ lớn hơn theo thứ tự này, và quỹ đạo là hữu hạn. Trong các phép kiểm thử, hai cách cho cùng kết quả với mọi nhóm có hạng nhiều nhất là $3$ trong danh sách và với các trọng nhỏ. Một số kết quả, với các biểu diễn được gọi tên theo số chiều của chúng:

| Nhóm | Tích | Các thành phần |
| --- | --- | --- |
| $SU(3)$ | $3 \otimes 3$ | $6 + \bar3$ |
| $SU(3)$ | $3 \otimes 3 \otimes 3$ | $10 + 8 + 8 + 1$ |
| $SU(3)$ | $8 \otimes 8$ | $27 + 10 + \overline{10} + 8 + 8 + 1$ |
| $Sp(2)$ | $4 \otimes 4$ | $10 + 5 + 1$ |
| $G_2$ | $7 \otimes 7$ | $27 + 14 + 7 + 1$ |

## Mẫu và trung bình

Tệp `unitary.go` liệt kê các mẫu có hàng trên cùng cho trước. Với cả $66$ phân hoạch $\lambda$ của các số không quá $6$ thành nhiều nhất $n$ phần, với $n = 2, 3, 4$, các mẫu cho cùng các bội như @alg:wint-character. Hàm `Moment` tính $M_k(n)$ từ @eq:wint-paths, và các giá trị của nó lấp đầy bảng của Mục 9.1. Phép kiểm thử cũng đếm các hoán vị của $k$ vật không có dãy con tăng nào dài hơn $n$. Hai bảng trùng nhau, và Bài tập 15 nói tại sao.

::: check chk:wint-computing
1. Thực hiện @alg:wint-character bằng tay cho $SU(2)$ và $\lambda = m\frac\alpha2$.
2. Thực hiện @alg:wint-tensor cho $SU(3)$ và $V(1, 0) \otimes V(1, 0)$.
3. Tại sao trong @alg:wint-tensor, lấy các trọng của biểu diễn nhỏ hơn thì tốt hơn?
:::

---
title: "Tính giới hạn bằng máy"
source: content/G13-schemes/11-flat-morphisms/10-flm-computing.md
source_hash: "c94af35f"
translator: agent
reviewed_by: ""
---

## Iđêan của một giới hạn

@cor:flm-limit-ideal biến một giới hạn phẳng thành một phép bão hòa, và một [[groebner-basis|cơ sở Gröbner]] tính nó.

::: algorithm alg:flm-limit (Giới hạn phẳng và hàm Hilbert của nó)
*Đầu vào:* các đa thức $F_1, \dots, F_r \in k[t, x_0, \dots, x_n]$, thuần nhất theo $x_0, \dots, x_n$, xác định một họ phẳng trên $t \neq 0$, và một cận $d$. *Đầu ra:* các phần tử sinh của iđêan $J_0$ của giới hạn phẳng tại $t = 0$, và các hàm Hilbert của thớ tổng quát và của $J_0$ đến bậc $d$.

1. Thêm một biến $u$ và tính một cơ sở Gröbner của $(F_1, \dots, F_r, 1 - ut)$ theo một thứ tự từ điển với $u$ là biến lớn nhất. Giữ lại các phần tử không chứa $u$.
2. Đặt $t = 0$ trong các phần tử này. Các kết quả khác $0$ sinh ra $J_0$.
3. Tính một cơ sở Gröbner của $J_0$, và với mỗi $m \le d$ đếm các đơn thức bậc $m$ không chia hết cho đơn thức cao nhất nào.
4. Làm như vậy với $F_1, \dots, F_r$ trên trường $k(t)$.
:::

*Vì sao thuật toán đúng.* Cho $I = (F_1, \dots, F_r)$. Vành $k[t, u, x_0, \dots, x_n]/(1 - ut)$ là $k[t, 1/t, x_0, \dots, x_n]$. Vậy một đa thức không chứa $u$ nằm trong $(I, 1 - ut)$ khi và chỉ khi nó nằm trong $I k[t, 1/t, x_0, \dots, x_n]$, tức là trong $(I : t^\infty)$. Theo @thm:grob-elimination, bước 1 tìm được các phần tử sinh của iđêan này. Vậy bước 2 là @cor:flm-limit-ideal. Các số đếm được là các hàm Hilbert theo @prop:grob-macaulay. Theo @eq:flm-limit-hilbert, các số đếm được trong bước 3 và bước 4 phải bằng nhau trong mỗi bậc.

Trong `examples/G13/flat/`, bước 1 và bước 2 là hàm sau đây, với $k = \mathbb{Q}$. Nó dùng phép bão hòa `Quotient` của Chương 7.

```go file=examples/G13/flat/flat.go region=limit
// Limit returns generators of the ideal of the flat limit at t = 0. The polynomials fs in t, x_1, ..., x_n are forms in
// the x_i. The limit is given by forms in x_1, ..., x_n.
func Limit(n int, fs []groebner.Poly) []groebner.Poly {
    var out []groebner.Poly
    for _, f := range proj.Quotient(n+1, fs, 0) { // the ideal of all F with t^N F in (fs)
        var g groebner.Poly
        for _, s := range f {
            if s.E[0] == 0 { // the terms without t
                g = append(g, groebner.Term{C: s.C, E: s.E[1:]})
            }
        }
        if len(g) > 0 {
            out = append(out, g)
        }
    }
    return out
}
```

Với đường bậc ba xoắn, đầu vào là $z^2 - t^2w(x + w)$, $xz - tyw$, $yz - tx(x + w)$. Phép bão hòa tìm được dạng bậc ba $y^2w - x^2(x + w)$, mà ta sẽ mất nếu đặt $t = 0$ ngay từ đầu. Chương trình trả về iđêan @eq:flm-cubic-limit và các giá trị $1, 4, 7, 10, 13, 16, 19$ trong các bậc từ $0$ đến $6$, cho cả hai thớ. Đó là $3m + 1$. Với hai đường thẳng, các giá trị là $1, 4, 6, 8, 10, 12, 14$, tức là $2m + 2$ với $m \ge 1$.

## Các vectơ cố định trên một trường hữu hạn

Cho $q = p^n$. Nhóm Galois của $\mathbb{F}_q$ trên $\mathbb{F}_p$ được sinh bởi $\sigma(c) = c^p$. Vậy một tác động nửa tuyến tính lên $\mathbb{F}_q^d$ được cho bởi một ánh xạ $\Phi(v) = M\sigma(v)$ với một ma trận $M$ cỡ $d \times d$, trong đó $\sigma$ tác động lên từng tọa độ. Điều kiện $\Phi^n = \operatorname{id}$ là
$$ M \cdot \sigma(M) \cdot \sigma^2(M) \cdots \sigma^{n - 1}(M) = 1 . $$ {#eq:flm-norm}

::: algorithm alg:flm-descend (Các vectơ cố định của một ánh xạ nửa tuyến tính)
*Đầu vào:* một ma trận $M$ trên $\mathbb{F}_q$ thỏa mãn @eq:flm-norm. *Đầu ra:* một cơ sở trên $\mathbb{F}_p$ của tập các vectơ $v$ với $M\sigma(v) = v$.

1. Chọn một cơ sở $a_1, \dots, a_n$ của $\mathbb{F}_q$ trên $\mathbb{F}_p$, và cho $e_1, \dots, e_d$ là cơ sở chuẩn của $\mathbb{F}_q^d$.
2. Viết các vectơ $M\sigma(a_ie_j) - a_ie_j$ theo cơ sở $a_le_m$. Chúng là các cột của một ma trận cỡ $nd \times nd$ trên $\mathbb{F}_p$.
3. Tính hạt nhân của ma trận này bằng phép khử.
:::

*Vì sao thuật toán đúng.* Ánh xạ $\Phi - \operatorname{id}$ là tuyến tính trên $\mathbb{F}_p$, và hạt nhân của nó là tập các vectơ cố định. Theo @thm:flm-galois, hạt nhân có số chiều $d$ trên $\mathbb{F}_p$, và cơ sở của nó là một cơ sở của $\mathbb{F}_q^d$ trên $\mathbb{F}_q$. Các phép kiểm thử lấy các ma trận khả nghịch ngẫu nhiên $g$ trên $\mathbb{F}_4$, $\mathbb{F}_8$, $\mathbb{F}_9$ và $\mathbb{F}_{25}$ cùng với $M = g\sigma(g)^{-1}$, và lần nào chúng cũng tìm được $d$.

Điều kiện @eq:flm-norm là cần thiết. Với $d = 1$ và $M = (c)$ trên $\mathbb{F}_9$, một vectơ $v \neq 0$ là cố định nếu $cv^2 = 1$. Phương trình này chỉ có nghiệm với bốn bình phương $c$ trong $\mathbb{F}_9^\times$. Đó là các phần tử với $c \cdot c^3 = 1$, đúng như @eq:flm-norm nói.

::: check chk:flm-computing
1. Làm bằng tay bước 1 và bước 2 cho điểm $(t : 1)$ trong $\mathbb{P}^1$ và cho $F = tx_0 - t^2x_1$.
2. Vì sao các phương trình phải là thuần nhất? Cho $F_1 = tx - 1$ trên đường thẳng afin và làm cho nó trở thành thuần nhất.
3. Tìm một cơ sở của các vectơ cố định với $q = 4$, $d = 1$ và $M = (\omega)$, trong đó $\omega^2 + \omega + 1 = 0$.
4. Giả sử các số đếm được ở bước 3 và bước 4 khác nhau với một $m$ nào đó. Điều này chứng minh điều gì về chương trình hoặc đầu vào của nó?
:::

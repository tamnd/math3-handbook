---
title: "Phép hợp thành"
source: content/T2-algebraic-number-theory/08-quadratic-fields/05-qfld-composition.md
source_hash: "9aa9ab2d"
translator: agent
reviewed_by: ""
---

Ta có thể nhân các lớp iđêan. Theo @thm:qfld-forms, ta cũng có thể nhân các lớp dạng. Ta có làm được điều đó với sáu hệ số, mà không cần các iđêan không?

## Công thức

Với các iđêan @eq:qfld-standard-ideal của hai dạng, tích lại là một bội của một iđêan như vậy, theo @prop:idfn-quadratic-ideals. Ta chỉ phải tìm các số.

::: proposition prop:qfld-composition (Phép hợp thành các dạng) {lean="none: phép hợp thành các dạng dựa trên các lớp dạng toàn phương nhị phân, mà Mathlib không có"}
Cho $[a_1, b_1, c_1]$ và $[a_2, b_2, c_2]$ là các dạng có cùng biệt thức cơ bản $d$ với $a_1, a_2 > 0$, và cho $\mathfrak{a}_1, \mathfrak{a}_2$ là các iđêan @eq:qfld-standard-ideal của chúng. Cho $e = \gcd\bigl(a_1, a_2, \frac{b_1 + b_2}{2}\bigr) = ua_1 + va_2 + w\frac{b_1 + b_2}{2}$ với $u, v, w \in \mathbb{Z}$. Khi đó
$$ \mathfrak{a}_1\mathfrak{a}_2 = e\Bigl(\mathbb{Z}A + \mathbb{Z}\frac{B + \sqrt d}{2}\Bigr), \qquad A = \frac{a_1a_2}{e^2}, \quad B \equiv \frac1e\Bigl(ua_1b_2 + va_2b_1 + w\frac{b_1b_2 + d}{2}\Bigr) \pmod{2A} . $$ {#eq:qfld-composition}
Vậy tích của hai lớp là lớp của $[A, B, (B^2 - d)/(4A)]$.
:::

Chứng minh là @exr:qfld-composition. Phép toán này trên các lớp được gọi là **phép hợp thành các dạng**. Các lớp dạng có biệt thức $d$ với phép toán này là **nhóm lớp các dạng**. Theo @thm:qfld-forms, nó đẳng cấu với $\operatorname{Cl}^+(K)$. Phần tử đơn vị của nó là lớp của dạng chính. Nghịch đảo của lớp của $[a, b, c]$ là lớp của $[a, -b, c]$.

Công thức chứa một đẳng thức cổ. Giả sử $e = 1$. Số $(B + \sqrt d)/2$ nằm trong $\mathfrak{a}_1\mathfrak{a}_2$, nên nó nằm trong $\mathfrak{a}_1$ và trong $\mathfrak{a}_2$. Do đó $B \equiv b_1 \pmod{2a_1}$ và $B \equiv b_2 \pmod{2a_2}$. Vậy ta có thể dịch cả hai dạng tới cùng một hệ số giữa $B$. Với $c = (B^2 - d)/(4a_1a_2)$, chúng trở thành $[a_1, B, a_2c]$ và $[a_2, B, a_1c]$. Tích của hai giá trị là một giá trị của $[a_1a_2, B, c]$:
$$ (a_1x_1^2 + Bx_1y_1 + a_2cy_1^2)(a_2x_2^2 + Bx_2y_2 + a_1cy_2^2) = a_1a_2X^2 + BXY + cY^2 , $$ {#eq:qfld-united}
trong đó $X = x_1x_2 - cy_1y_2$ và $Y = a_1x_1y_2 + a_2x_2y_1 + By_1y_2$. Với $a_1 = a_2 = 1$ và $B = 0$, đó là đẳng thức cho tích của hai số $x^2 + cy^2$.

::: algorithm alg:qfld-compose (Hợp thành hai lớp) {lean="none: thuật toán thực hiện phép hợp thành các dạng toàn phương nhị phân, mà Mathlib không có"}
Đầu vào: hai dạng có cùng biệt thức cơ bản, với hệ số thứ nhất dương. Đầu ra: một dạng trong tích của hai lớp, với hệ số thứ nhất dương.

```go file=examples/T2/quadratic/quadratic.go region=compose
// Compose returns a form in the product of the classes of f and g, two forms
// of the same fundamental discriminant with positive first coefficients.
func Compose(f, g Form) Form {
    d, s := f.Disc(), (f.B+g.B)/2
    r, u, v := gcdext(f.A, g.A)
    e, t, w := gcdext(r, s) // e = tu a1 + tv a2 + w s
    a := f.A / e * (g.A / e)
    b := t*u*f.A*g.B + t*v*g.A*f.B + w*((f.B*g.B+d)/2)
    b = mod(b/e, 2*a)
    return Form{a, b, (b*b - d) / (4 * a)}
}
```
:::

Chương trình tính $e$ bằng hai lần gọi thuật toán Euclid mở rộng. Với $d < 0$, ta rút gọn kết quả bằng @alg:qfld-class-number, và nhóm lớp là một bảng hữu hạn.

## Ba bảng

::: example ex:qfld-group-23 (Một nhóm cấp 3)
Cho $d = -23$ và cho $C$ là lớp của $[2, 1, 3]$. Với $C \cdot C$ ta có $a_1 = a_2 = 2$ và $(b_1 + b_2)/2 = 1$, nên $e = 1$ với $u = v = 0$, $w = 1$. Khi đó $A = 4$ và $B \equiv (1 - 23)/2 = -11 \equiv 5 \pmod 8$. Dạng thu được là $[4, 5, 3]$, và nó rút gọn như sau:
$$ [4, 5, 3] \sim [4, -3, 2] \sim [2, 3, 4] \sim [2, -1, 3] . $$
Vậy $C^2 = C^{-1}$, và nhóm là cyclic cấp $3$. Theo ngôn ngữ iđêan, điều này nói rằng $\mathfrak{p}_2^3$ là iđêan chính, trong đó $\mathfrak{p}_2 = \mathbb{Z}2 + \mathbb{Z}(1 + \sqrt{-23})/2$. Thật vậy, $(3 + \sqrt{-23})/2$ và liên hợp của nó có chuẩn $8$. @fig:qfld-composition cho thấy $C^2 = C^{-1}$ như sự bằng nhau của các hình dạng.
:::

::: figure fig:qfld-composition {fig=t2-qfld-composition width=0.95}
Tích của lớp của $\mathfrak{p}_2$ với chính nó, với $d = -23$. Hình bên trái cho thấy $\mathfrak{p}_2$ trong dàn các số nguyên của trường, hình giữa cho thấy $\mathfrak{p}_2^2$, và hình bên phải cho thấy $\mathfrak{p}_2'$. Ô của $\mathfrak{p}_2^2$ là ô của $\mathfrak{p}_2'$, được quay và giãn theo hệ số $\sqrt 2$.
:::

::: example ex:qfld-group-56 (Một nhóm cyclic cấp 4)
Với $d = -56$, các dạng rút gọn là $[1, 0, 14]$, $[2, 0, 7]$ và $[3, \pm 2, 5]$. Cho $C$ là lớp của $[3, 2, 5]$. Bây giờ $e = \gcd(3, 3, 2) = 1 = 3 - 2$, nên $u = 1$, $v = 0$, $w = -1$. Ta được $A = 9$ và $B \equiv 6 - (4 - 56)/2 = 32 \equiv 14 \pmod{18}$. Dạng $[9, 14, 7]$ rút gọn thành $[2, 0, 7]$. Lớp này có cấp $2$, vì $[2, 0, 7]$ là dạng đối của chính nó. Vậy $C$ có cấp $4$, và nhóm là cyclic.
:::

::: example ex:qfld-group-84 (Bốn lớp có cấp nhiều nhất là 2)
Với $d = -84$, các dạng rút gọn là $[1, 0, 21]$, $[2, 2, 11]$, $[3, 0, 7]$ và $[5, 4, 5]$. Mỗi dạng tương đương với dạng đối của nó, do $b = 0$, $a = b$ hoặc $a = c$. Vậy mọi lớp có cấp nhiều nhất là $2$, và nhóm là $\mathbb{Z}/2 \times \mathbb{Z}/2$. Chỉ có một bảng khả dĩ: tích của hai lớp khác nhau và khác phần tử đơn vị là lớp thứ ba. Vậy $[2, 2, 11] \cdot [3, 0, 7]$ là lớp của $[5, 4, 5]$.
:::

Các nhóm ứng với $-56$ và $-84$ có cùng cấp và có cấu trúc khác nhau. Số các lớp có cấp nhiều nhất là $2$ bằng $2$ trong một trường hợp và bằng $4$ trong trường hợp kia. Ta sẽ thấy trong @sec:qfld-genus rằng số này chỉ phụ thuộc vào số các số nguyên tố chia hết $d$.

::: check chk:qfld-composition
1. Tính tích của các lớp của $[2, 1, 3]$ và $[2, -1, 3]$ bằng công thức. Số $e$ là gì?
2. Các lớp với $d = -47$ là các lớp của $[1, 1, 12]$, $[2, \pm 1, 6]$ và $[3, \pm 1, 4]$. Tính bình phương của lớp của $[2, 1, 6]$.
3. Dùng @eq:qfld-united để viết $21 \cdot 6$ dưới dạng $x^2 + 5y^2$ từ $21 = 4^2 + 5 \cdot 1^2$ và $6 = 1^2 + 5 \cdot 1^2$.
:::

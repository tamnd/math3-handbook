---
title: "Khử biến"
source: content/A7-commutative-algebra/13-groebner-bases/06-grob-elimination.md
source_hash: "9c11782a"
translator: agent
reviewed_by: ""
---

Cơ sở @eq:grob-cubic-lex chứa $y^3 - z^2$, một phương trình không có $x$. Ta chứng minh rằng một cơ sở Gröbner theo lex tìm ra mọi phương trình như vậy.

::: definition def:grob-elimination-ideal (Iđêan khử)
Cho $I$ là một iđêan của $P = k[x_1, \dots, x_n]$, và cho $0 \le l < n$. **Iđêan khử** thứ $l$ của $I$ là $I_l = I \cap k[x_{l + 1}, \dots, x_n]$. Nó là một iđêan của $k[x_{l + 1}, \dots, x_n]$, và $I_0 = I$.
:::

::: lean def:grob-elimination-ideal
:::

::: theorem thm:grob-elimination (Khử biến)
Cho $G$ là một cơ sở Gröbner của $I$ theo lex với $x_1 > x_2 > \dots > x_n$, và cho $0 \le l < n$. Khi đó $G_l = G \cap k[x_{l + 1}, \dots, x_n]$ là một cơ sở Gröbner của $I_l$ theo lex với $x_{l + 1} > \dots > x_n$. Nếu $G$ rút gọn, thì $G_l$ rút gọn.
:::

::: proof
Gọi $x_{l + 1}, \dots, x_n$ là các biến cuối. Theo lex, một đơn thức chứa một trong các biến $x_1, \dots, x_l$ lớn hơn mọi đơn thức theo các biến cuối. Vậy nếu $\mathrm{LM}(g)$ chỉ có các biến cuối, thì mọi hạng tử của $g$ chỉ có các biến cuối, và $g \in k[x_{l + 1}, \dots, x_n]$.

Tập $G_l$ hữu hạn và gồm các phần tử khác không của $I_l$. Cho $f \in I_l$ khác không. Vì $f \in I$, có một $\mathrm{LM}(g)$ với $g \in G$ chia hết $\mathrm{LM}(f)$. Vậy $\mathrm{LM}(g)$ chỉ có các biến cuối, và $g \in G_l$. Điều này cho thấy $G_l$ là một cơ sở Gröbner của $I_l$. Các điều kiện của @def:grob-reduced đúng với $G$, nên chúng đúng với tập con $G_l$.
:::

::: lean thm:grob-elimination
:::

Chứng minh chỉ dùng một tính chất của lex, và @exr:grob-elimination dùng tính chất ấy để nghiên cứu các thứ tự khác. Nói chung, một thứ tự phân bậc không có tính chất này.

::: algorithm alg:grob-eliminate (Khử biến)
Đầu vào: một số nguyên `l` với $0 \le l < n$, và một danh sách `fs` các đa thức trong $k[x_1, \dots, x_n]$ với $k = \mathbb{Q}$. Đầu ra: cơ sở Gröbner rút gọn theo lex của $I_l$, trong đó $I$ sinh bởi `fs`.

```go file=examples/A7/groebner/groebner.go region=eliminate
// Eliminate returns the reduced lex Gröbner basis of the elimination ideal
// of the polynomials without the first l variables.
func Eliminate(l int, fs []Poly) []Poly {
    var out []Poly
    for _, g := range Order(Lex).Reduced(fs) {
        if degree(g[0].E[:l]) == 0 {
            out = append(out, g)
        }
    }
    return out
}
```
:::

## Phương trình từ một phép tham số hóa

Cho $p, q \in k[t]$. Một đường cong trong mặt phẳng được cho bởi $y = p(t)$, $z = q(t)$. Những đa thức $F \in k[y, z]$ nào thỏa mãn $F(p, q) = 0$? Chúng tạo thành hạt nhân của đồng cấu vành $k[y, z] \to k[t]$ với $y \mapsto p$ và $z \mapsto q$. Ta khẳng định rằng hạt nhân này là một iđêan khử:
$$ \{F \in k[y, z] : F(p, q) = 0\} = (y - p,\ z - q) \cap k[y, z] , $$ {#eq:grob-implicit}
trong đó $(y - p, z - q)$ là một iđêan của $k[t, y, z]$. Thế $y = p$ và $z = q$ vào một phần tử $F$ của vế phải. Các phần tử sinh trở thành $0$, nên $F(p, q) = 0$. Ngược lại, modulo iđêan này ta có thể thay $y$ bằng $p$ và $z$ bằng $q$, nên $F - F(p, q)$ nằm trong iđêan với mọi $F \in k[y, z]$. Nếu $F(p, q) = 0$, thì $F$ nằm trong đó. Chứng minh này cũng đúng cho số tham số và số tọa độ bất kỳ.

*Điểm lùi.* Với $p = t^2$ và $q = t^3$, ta cần một cơ sở Gröbner của $(y - t^2, z - t^3)$ theo lex với $t > y > z$. Đây là lần chạy của @fig:grob-buchberger với $t$ thay cho $x$. Vậy cơ sở rút gọn là
$$ t^2 - y, \qquad ty - z, \qquad tz - y^2, \qquad y^3 - z^2 , $$
và $I_1 = (y^3 - z^2)$. Mọi đa thức triệt tiêu đồng nhất theo $t$ trên các điểm $(t^2, t^3)$ là một bội của $y^3 - z^2$. @fig:grob-elimination cho thấy ý nghĩa hình học: quên $t$ đi chính là chiếu đường cong không gian $(t, t^2, t^3)$ xuống mặt phẳng. Ở đây các điểm này lấp đầy đường cong. Một không điểm $(a, b)$ của $y^3 - z^2$ với $a \ne 0$ đến từ $t = b/a$, vì $t^2 = b^2/a^2 = a$ và $t^3 = ab/a = b$. Nếu $a = 0$, thì $b = 0$, và $t = 0$ cho điểm này.

::: figure fig:grob-elimination {fig=a7-grob-elimination width=0.65}
Đường cong $(t, t^2, t^3)$ trong không gian với các tọa độ $t, y, z$, với $-1 \le t \le 1$. Bóng của nó trên một bức tường song song với mặt phẳng $(y, z)$ là đường cong có điểm lùi $y^3 = z^2$. Các đường nét đứt chạy theo hướng của $t$ và nối ba điểm với bóng của chúng.
:::

## Giải phương trình

Phép khử cũng giải các hệ có hữu hạn nghiệm. Lấy $x^2 + y^2 = 5$ và $xy = 2$ trên $\mathbb{Q}$. Theo lex, S-đa thức của $x^2 + y^2 - 5$ và $xy - 2$ là
$$ y(x^2 + y^2 - 5) - x(xy - 2) = 2x + y^3 - 5y . $$
Với nó, thuật toán kết thúc ở cơ sở rút gọn
$$ x + \tfrac{1}{2}y^3 - \tfrac{5}{2}y , \qquad y^4 - 5y^2 + 4 . $$ {#eq:grob-triangular}
Phần tử thứ hai không có $x$, và nó phân tích được thành $(y^2 - 1)(y^2 - 4)$. Vậy $y \in \{1, -1, 2, -2\}$. Phần tử thứ nhất cho $x = (5y - y^3)/2$ với mỗi $y$, lần lượt là $2, -2, 1, -1$. Mỗi lần một biến, như với hệ tuyến tính, ta tìm được cả bốn nghiệm.

## Phép chiếu

Cho $K$ là một trường chứa $k$. Nếu $(a_1, \dots, a_n) \in K^n$ là một không điểm chung của $I$, thì $(a_{l + 1}, \dots, a_n)$ là một không điểm chung của $I_l$. Vậy hình chiếu của tập không điểm của $I$ nằm trong tập không điểm của $I_l$. Hai tập này không nhất thiết bằng nhau. Với $I = (xy - 1)$ trong $k[x, y]$, tập $\{xy - 1\}$ là một cơ sở Gröbner, nên $I_1 = (0)$ theo @thm:grob-elimination. Nhưng không điểm $y = 0$ của $I_1$ không đến từ không điểm nào của $I$, vì $x \cdot 0 = 1$ không có nghiệm.

Trên $K = \overline{k}$, không tập nào chứa hình chiếu và nhỏ hơn tập không điểm của $I_l$ được cho bởi các phương trình trên $k$. Thật vậy, cho $F \in k[x_{l + 1}, \dots, x_n]$ triệt tiêu trên hình chiếu. Khi đó $F$ triệt tiêu trên tập không điểm của $I$ trong $\overline{k}^n$. Theo định lý không điểm mạnh ở dạng cho một trường bất kỳ (@sec:nlst-strong), $F^N \in I$ với một $N \ge 1$ nào đó. Vậy $F^N \in I_l$, và $F$ triệt tiêu trên toàn bộ tập không điểm của $I_l$.

::: check chk:grob-elimination
1. Tính $I_1$ với $I = (xy - 1, y^2 - 1)$ trong $k[x, y]$, và từ đó tìm mọi không điểm của $I$.
2. Khử $t$ khỏi $x = t + 1$, $y = t^2$, trước hết bằng tay rồi bằng một cơ sở Gröbner theo lex.
3. Cho $I = (x^2 - y)$ trong $\mathbb{R}[x, y]$. Tìm $I_1$ và hình chiếu của các không điểm thực của $I$ lên trục $y$.
:::

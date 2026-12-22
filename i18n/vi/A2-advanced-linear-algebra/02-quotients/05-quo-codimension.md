---
title: Đối chiều
source: content/A2-advanced-linear-algebra/02-quotients/05-quo-codimension.md
source_hash: "a59cabce"
translator: agent
reviewed_by: ""
---

Số chiều của $V/W$ đo xem phần của $V$ nằm ngoài $W$ lớn đến đâu. Nó có tên gọi riêng, vì nó có thể hữu hạn khi $V$ và $W$ vô hạn chiều.

::: definition def:quo-codimension (Đối chiều)
**Đối chiều** của một không gian con $W$ của $V$ là $\operatorname{codim} W = \dim V/W$.
:::

::: lean def:quo-codimension
:::

Khi $V$ hữu hạn chiều, @thm:quo-dimension cho $\operatorname{codim} W = \dim V - \dim W$. Một đường thẳng trong $\mathbb{R}^3$ có đối chiều 2, một mặt phẳng có đối chiều 1, và $\{0\}$ có đối chiều 3. Đối chiều đếm số điều kiện tuyến tính độc lập cắt $W$ ra khỏi $V$, còn số chiều đếm số tham số tự do bên trong $W$.

## Đối chiều hữu hạn trong không gian vô hạn chiều

Trong một không gian vô hạn chiều, công thức $\dim V - \dim W$ không có nghĩa, nhưng đối chiều vẫn có thể nhỏ.

::: example ex:quo-polys-vanishing (Đa thức với các giá trị cho trước)
Trong $V = \mathbb{R}[x]$ cho $W$ là tập các đa thức với $p(1) = p(2) = p(3) = 0$. Ánh xạ $p \mapsto (p(1), p(2), p(3))$ từ $V$ vào $\mathbb{R}^3$ là tuyến tính, hạt nhân của nó là $W$, và nó là toàn ánh. Đa thức $(x - 2)(x - 3)/2$ đi tới $(1, 0, 0)$, và tương tự, các đa thức bậc 2 cho $(0, 1, 0)$ và $(0, 0, 1)$. Vậy $V/W \cong \mathbb{R}^3$, và $\operatorname{codim} W = 3$, mặc dù $W$ vô hạn chiều.
:::

Ví dụ này được tổng quát hóa. Nếu $W$ là hạt nhân của một ánh xạ tuyến tính lên $F^k$, thì $\operatorname{codim} W = k$ theo @thm:quo-first-isomorphism. Ngược lại, một không gian con đối chiều $k$ là hạt nhân của ánh xạ $V \to V/W \cong F^k$. Vậy các không gian con đối chiều $k$ chính là các tập nghiệm của $k$ phương trình tuyến tính độc lập, trong mọi số chiều.

## Đa thức modulo một đa thức

Cho $p$ là một đa thức bậc $d \geq 1$ trên $F$, và cho $(p)$ là tập các bội $p g$ của nó, $g \in F[x]$. Nó là một không gian con của $F[x]$. Phép chia có dư viết mỗi $a$ thuộc $F[x]$ dưới dạng $a = p g + r$ với $\deg r < d$, và số dư $r$ là duy nhất.

::: proposition prop:quo-polys-mod-p (Đa thức modulo p)
Các lớp kề $1 + (p), x + (p), \dots, x^{d-1} + (p)$ tạo thành một cơ sở của $F[x]/(p)$. Vậy $\operatorname{codim} (p) = \deg p$.
:::

::: proof
Lớp kề $a + (p)$ bằng $r + (p)$, trong đó $r$ là số dư của $a$, nên các lớp kề của $1, x, \dots, x^{d-1}$ sinh ra không gian. Nếu $\sum_{i<d} c_i x^i$ thuộc $(p)$, thì nó là một bội của $p$ có bậc nhỏ hơn $d$, nên nó bằng 0 và mọi $c_i$ bằng 0.
:::

::: lean prop:quo-polys-mod-p
:::

Số dư là dạng chuẩn của $a$ modulo $(p)$: nó đóng vai trò của @alg:quo-normal-form. Đoạn mã Go loại bỏ số hạng bậc cao nhất của $a$ bằng một bội của $p$ cho đến khi bậc nhỏ hơn $d$. Các hệ số được lưu từ hệ số tự do trở lên, và `inv` là nghịch đảo của hệ số cao nhất của $p$.

```go file=examples/A2/quotient/quotient.go region=polyrem
for k := len(r) - 1; k >= d; k-- {
    if f.IsZero(r[k]) {
        continue
    }
    c := f.Neg(f.Mul(r[k], inv)) // subtract (r_k / p_d) x^(k-d) p
    for i := 0; i <= d; i++ {
        r[k-d+i] = f.Add(r[k-d+i], f.Mul(c, p[i]))
    }
}
```

Với $p = x^2 + 1$ trên $\mathbb{R}$, không gian thương có cơ sở $1 + (p)$, $x + (p)$, và $x^2 + (p) = -1 + (p)$. Ở đây tích của các lớp kề cũng được xác định tốt, vì $(p)$ đóng với phép nhân với một đa thức bất kỳ, và $\mathbb{R}[x]/(x^2 + 1)$ là một bản sao của $\mathbb{C}$ với $x + (p)$ đóng vai $i$. Chương 5 dùng $F[x]/(p)$ với $p$ là đa thức tối tiểu của một toán tử. Trên $\mathbb{F}_2$, không gian thương theo $x^2 + x + 1$ là trường có bốn phần tử của @exr:fld-four-elements, với $x + (x^2 + x + 1)$ đóng vai $a$.

## Siêu phẳng và xích

Một không gian con đối chiều 1 là một [[hyperplane>|siêu phẳng]] qua 0. Theo lập luận ở trên, đó chính là các hạt nhân của các ánh xạ tuyến tính khác không $V \to F$, trong mọi số chiều. Chương 3 nghiên cứu các ánh xạ này, các phiếm hàm tuyến tính, và chứng minh rằng một siêu phẳng xác định phiếm hàm của nó sai khác một nhân tử khác không.

Đối chiều cộng dồn dọc theo một xích các không gian con. Nếu $U \subseteq W \subseteq V$, thì @thm:quo-third-isomorphism cho $(V/U)/(W/U) \cong V/W$, và do đó
$$ \operatorname{codim}_V U = \operatorname{codim}_V W + \operatorname{codim}_W U . $$ {#eq:quo-codim-add}
Ở đây $\operatorname{codim}_V U$ là đối chiều của $U$ trong $V$. Cơ sở của @thm:quo-dimension cho thấy $\dim X = \dim Y + \dim X/Y$ với mọi không gian con $Y$ của một không gian $X$, như các bản số. Áp dụng điều này cho $X = V/U$ và $Y = W/U$, không gian con này có số chiều $\operatorname{codim}_W U$.

::: check chk:quo-codimension
1. Đối chiều của tập các đa thức $p$ trong $\mathbb{R}[x]$ với $p(0) = p'(0) = 0$ là bao nhiêu?
2. Tìm số dư của $x^4 + x + 1$ modulo $x^2 + 1$ trên $\mathbb{R}$, và viết $x^4 + x + 1 + (x^2 + 1)$ trong cơ sở của @prop:quo-polys-mod-p.
:::

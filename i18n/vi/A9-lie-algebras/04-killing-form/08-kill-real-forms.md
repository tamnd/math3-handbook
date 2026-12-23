---
title: "Các dạng thực"
source: content/A9-lie-algebras/04-killing-form/08-kill-real-forms.md
source_hash: "040dc89d"
translator: agent
reviewed_by: ""
---

Trên $\mathbb{C}$, một dạng đối xứng không suy biến có số chiều cho trước trông như nhau trong một cơ sở thích hợp. Trên $\mathbb{R}$ nó có một ký số, và với dạng Killing đây là một bất biến của đại số Lie.

## Ký số là một bất biến

::: proposition prop:kill-iso (Đẳng cấu bảo toàn dạng Killing)
Cho $\varphi \colon L \to L'$ là một đẳng cấu giữa các đại số Lie trên một trường $k$. Khi đó $\kappa_{L'}(\varphi(x), \varphi(y)) = \kappa_L(x, y)$ với mọi $x, y \in L$. Nếu $k = \mathbb{R}$, thì $\kappa_L$ và $\kappa_{L'}$ có cùng ký số.
:::

::: proof
Với $z \in L'$, $[\varphi(x), z] = \varphi([x, \varphi^{-1}(z)])$. Vậy $\operatorname{ad} \varphi(x) = \varphi \operatorname{ad} x\, \varphi^{-1}$, và
$$ \operatorname{tr}(\operatorname{ad} \varphi(x) \operatorname{ad} \varphi(y)) = \operatorname{tr}(\varphi \operatorname{ad} x \operatorname{ad} y\, \varphi^{-1}) = \operatorname{tr}(\operatorname{ad} x \operatorname{ad} y) . $$
Cho $k = \mathbb{R}$. Một không gian con $U$ của $L$ mà trên đó $\kappa_L(x, x) > 0$ với $x \neq 0$ đi đến một không gian con $\varphi(U)$ có cùng tính chất, và đi ngược lại bằng $\varphi^{-1}$. Điều tương tự đúng với $< 0$. Theo định luật Sylvester (@thm:form-sylvester) ký số là cặp các số chiều lớn nhất của những không gian con như vậy.
:::

::: lean prop:kill-iso
:::

Ta viết ký số thành cặp (số bình phương dương, số bình phương âm), như trong A2 (@def:form-signature). Với $\mathfrak{sl}_2(\mathbb{R})$, các vectơ $h$, $e + f$ và $e - f$ trực giao đối với $\kappa$, với các giá trị $8$, $8$ và $-8$. Với $\mathfrak{so}_3$ ta có $\kappa(u, u) = -2|u|^2$. Vậy các ký số là $(2, 1)$ và $(0, 3)$ (@fig:kill-signature).

::: figure fig:kill-signature {fig=a9-kill-signature width=0.95}
Các mặt $\kappa(x, x) = -1$. Trái (a): trong $\mathfrak{so}_3$ với các tọa độ $u_1, u_2, u_3$ nó là $2(u_1^2 + u_2^2 + u_3^2) = 1$, một mặt cầu bán kính $1/\sqrt2$. Phải (b): trong $\mathfrak{sl}_2(\mathbb{R})$, với $x = ph + q(e + f) + r(e - f)$, nó là $8(r^2 - p^2 - q^2) = 1$, một hyperboloid hai tầng quanh trục $r$.
:::

[[complexification|Phức hóa]] của một đại số Lie thực $L$ là không gian vectơ phức $L_{\mathbb{C}}$ của A2 (@def:tp-complexification), với mở rộng song tuyến tính phức của móc.

::: corollary cor:kill-real-forms (Hai đại số thực với cùng một phức hóa) {lean="none: needs real forms and complexification of Lie algebras, which Mathlib does not have"}
Các đại số Lie thực $\mathfrak{sl}_2(\mathbb{R})$ và $\mathfrak{so}_3$ không đẳng cấu, nhưng các phức hóa của chúng đều đẳng cấu với $\mathfrak{sl}_2(\mathbb{C})$.
:::

::: proof
Các ký số $(2, 1)$ và $(0, 3)$ khác nhau, nên hai đại số không đẳng cấu theo @prop:kill-iso. Cơ sở $e$, $h$, $f$ của $\mathfrak{sl}_2(\mathbb{R})$ là một cơ sở phức của phức hóa của nó, với các móc của $\mathfrak{sl}_2(\mathbb{C})$. Với $\mathfrak{so}_3$ đẳng cấu nằm trong ví dụ sau.
:::

::: example ex:kill-same-complexification (Phức hóa của $\mathfrak{so}_3$)
Cho $e_1, e_2, e_3$ là cơ sở của $\mathfrak{so}_3$ với $[e_1, e_2] = e_3$, $[e_2, e_3] = e_1$, $[e_3, e_1] = e_2$. Trong phức hóa đặt $h' = 2ie_3$, $e' = e_1 + ie_2$ và $f' = -e_1 + ie_2$. Chúng tạo thành một cơ sở phức, và
$$ \begin{aligned} [h', e'] &= 2i[e_3, e_1] - 2[e_3, e_2] = 2ie_2 + 2e_1 = 2e', \\ [h', f'] &= -2i[e_3, e_1] - 2[e_3, e_2] = -2ie_2 + 2e_1 = -2f', \\ [e', f'] &= i[e_1, e_2] - i[e_2, e_1] = 2ie_3 = h' . \end{aligned} $$
Vậy $e \mapsto e'$, $h \mapsto h'$, $f \mapsto f'$ là một đẳng cấu từ $\mathfrak{sl}_2(\mathbb{C})$. Dạng Killing khớp với điều này: $\kappa(h', h') = (2i)^2 \cdot (-2) = 8$. Thừa số $i$ biến một bình phương âm thành một bình phương dương.
:::

## Tính ký số

Phép khử đối xứng của A2 (@alg:form-inertia) tìm ra ký số chỉ bằng số học hữu tỉ.

::: algorithm alg:kill-signature (Ký số của một dạng đối xứng)
Đầu vào: ma trận đối xứng trên $\mathbb{Q}$ của một dạng trong một cơ sở $x_1, \dots, x_d$. Đầu ra: số các phần tử chéo dương, âm và bằng không trong một cơ sở trực giao.

1. tìm một vectơ cơ sở $x_p$ với $(x_p, x_p) \neq 0$. Nếu không có, tìm $i < j$ với $(x_i, x_j) \neq 0$, thay $x_i$ bằng $x_i + x_j$ và lấy $p = i$. Bây giờ $(x_i, x_i)$ bằng hai lần $(x_i, x_j)$ cũ. Nếu không có cặp nào như vậy, dạng trên các vectơ còn lại bằng $0$. Khi đó đếm chúng là các số không và dừng lại.
2. đếm dấu của $(x_p, x_p)$.
3. thay mỗi $x_i$ khác bằng $x_i - \frac{(x_i, x_p)}{(x_p, x_p)} x_p$, vectơ này trực giao với $x_p$, và bỏ $x_p$. Trở lại bước 1 với các vectơ còn lại.
:::

Các số đếm không phụ thuộc vào các lựa chọn, theo @thm:form-sylvester. Chương trình chỉ giữ ma trận `a` của dạng.

```go file=examples/A9/killing/killing.go region=signature
for len(a) > 0 {
    p := pivot(a) // the first p with a[p][p] != 0, or -1
    if p < 0 {
        i, j := entry(a) // the first i < j with a[i][j] != 0, or -1, -1
        if i < 0 {
            break // the form that is left is 0
        }
        addVector(a, i, j) // x_i becomes x_i + x_j, and a[i][i] becomes 2 a[i][j]
        p = i
    }
    if a[p][p].Sign() > 0 {
        plus++
    } else {
        minus++
    }
    a = split(a, p) // the form on the orthogonal space of x_p
}
return plus, minus, len(a)
```

Gói Go cho bảng dưới đây. Hàng cuối lấy đại số phức $\mathfrak{sl}_2(\mathbb{C})$ như một đại số thực có số chiều $6$, với cơ sở $e, h, f, ie, ih, if$.

| Đại số Lie thực | số chiều | ký số của $\kappa$ |
| --- | --- | --- |
| $\mathfrak{so}_3$ | $3$ | $(0, 3)$ |
| $\mathfrak{sl}_2(\mathbb{R})$ | $3$ | $(2, 1)$ |
| $\mathfrak{so}_4$ | $6$ | $(0, 6)$ |
| $\mathfrak{sl}_3(\mathbb{R})$ | $8$ | $(5, 3)$ |
| $\mathfrak{so}_5$ | $10$ | $(0, 10)$ |
| $\mathfrak{sl}_2(\mathbb{C})$ trên $\mathbb{R}$ | $6$ | $(3, 3)$ |

## Các dạng Killing xác định âm

Với $n \ge 3$, dạng $\kappa(x, x) = (n - 2)\operatorname{tr}(x^2) = -(n - 2)\sum_{i,j} x_{ij}^2$ trên $\mathfrak{so}_n$ trên $\mathbb{R}$ là xác định âm. Cho $L$ là một đại số Lie thực bất kỳ có dạng Killing xác định âm. Khi đó $L$ nửa đơn, hoặc bằng $0$, và $-\kappa$ là một tích trong trên $L$. Theo @eq:kill-skew mỗi $\operatorname{ad} x$ là một ma trận phản đối xứng trong một cơ sở trực chuẩn đối với $-\kappa$. Vậy $\operatorname{ad} x$ chéo hóa được trên $\mathbb{C}$ với các trị riêng thuần ảo (@cor:spec-real-normal-form). Với $x \neq 0$ nó không lũy linh, vì $\operatorname{tr}((\operatorname{ad} x)^2) = \kappa(x, x) < 0$. Trong $\mathfrak{sl}_2(\mathbb{R})$ ánh xạ $\operatorname{ad} e$ lũy linh.

Một đại số Lie thực $L$ được gọi là một dạng thực của một đại số Lie phức $M$ khi $L_{\mathbb{C}} \cong M$. Vậy $\mathfrak{sl}_2(\mathbb{C})$ có các dạng thực $\mathfrak{sl}_2(\mathbb{R})$ và $\mathfrak{so}_3$. Cartan đã phân loại các dạng thực của mọi đại số Lie phức đơn. Cuốn sách này không dùng phân loại của ông. Từ Chương 5 trở đi ta làm việc trên $\mathbb{C}$.

::: check chk:kill-real-forms
1. Tìm ký số của $\kappa$ trên $\mathfrak{so}_3 \times \mathfrak{sl}_2(\mathbb{R})$.
2. $\mathfrak{sl}_2(\mathbb{C})$ trên $\mathbb{R}$ có đẳng cấu với $\mathfrak{so}_4$ không? Nó có đẳng cấu với $\mathfrak{sl}_2(\mathbb{R}) \times \mathfrak{sl}_2(\mathbb{R})$ không?
3. Đại số thực $\mathfrak{b}_2$ có ma trận của @ex:kill-b2. @alg:kill-signature trả về ký số nào?
:::

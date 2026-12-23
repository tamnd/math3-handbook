---
title: "Các trường khác và tính toán"
source: content/G7-algebraic-varieties/01-affine-varieties/08-avar-computing.md
source_hash: "1413048f"
translator: agent
reviewed_by: ""
---

Từ điển của @sec:avar-dictionary cần một trường đóng đại số. Mục này cho thấy điều gì không còn đúng trên $\mathbb{R}$ và trên một trường hữu hạn, và ở đó có thể tính được gì.

## Các điểm thực

Cho $V_{\mathbb{R}}(f)$ là tập các không điểm thực của một đa thức $f \in \mathbb{R}[x, y]$. @fig:avar-real cho thấy nó với $f = x^2 + y^2 - c$ và ba giá trị của $c$.

::: figure fig:avar-real {fig=g7-avar-real width=0.95}
Các điểm thực của $x^2 + y^2 = c$ với $c = 1$, $c = 0$ và $c = -1$: một đường tròn, một điểm, không có điểm nào. Trên $\mathbb{C}$ ba tập không điểm là vô hạn, và các đường thẳng $x = a$ cắt mỗi tập tại hai điểm, trừ khi $a^2 = c$.
:::

Với $c = -1$ iđêan $(x^2 + y^2 + 1)$ là nguyên tố trong $\mathbb{R}[x, y]$, và nó không phải là iđêan đơn vị, nhưng tập không điểm của nó là rỗng. Với $c = 0$ tập không điểm là gốc tọa độ, và iđêan của gốc tọa độ là $(x, y)$, không phải $(x^2 + y^2)$. Vậy các iđêan nguyên tố không còn tương ứng với các tập đóng bất khả quy. Một iđêan tối đại cũng không nhất thiết đến từ một điểm: iđêan $(x^2 + 1)$ của $\mathbb{R}[x]$ có trường thặng dư $\mathbb{C}$.

Một hình vẽ các điểm thực cũng có thể đánh lừa ta. Các không điểm thực của $f = y^2 - x^2(x - 1)$ là gốc tọa độ và một nhánh với $x \geq 1$. Thế nhưng $f$ là bất khả quy, ngay cả trên $\mathbb{C}$, theo @exr:avar-square-irreducible. Trên $\mathbb{C}$ đẳng cấu $(x, y) \mapsto (-x, iy)$ của mặt phẳng mang đường cong này đến đường bậc ba có điểm nút, và gốc tọa độ là điểm tự cắt của nó.

Trên $\mathbb{R}$ mọi tập không điểm của hữu hạn đa thức là tập không điểm của một đa thức, là tổng các bình phương của chúng. Vậy $V_{\mathbb{R}}(x, y) = V_{\mathbb{R}}(x^2 + y^2)$. @exr:avar-real-one-equation cho thấy với những trường nào có một mẹo kiểu này.

## Các điểm trên một trường hữu hạn

Trên $\mathbb{F}_q$ đa thức $x^q - x$ triệt tiêu tại mọi phần tử của trường và không bằng $0$. Vậy một đa thức nhiều hơn hàm của nó trên các $\mathbb{F}_q$-điểm, và iđêan của tập $\mathbb{F}_q$ là $(x^q - x)$. Mọi tập điểm trong $\mathbb{F}_q^n$ là hữu hạn, nên mọi tập đều đóng. Tôpô không mang thông tin nào.

Việc còn lại là đếm. Cho $f_1, \dots, f_r$ có các hệ số trong $\mathbb{F}_q$, và cho $X = V(f_1, \dots, f_r)$ trên bao đóng đại số của $\mathbb{F}_q$. Các điểm của $X$ có tọa độ trong $\mathbb{F}_q$ tạo thành tập hữu hạn $X(\mathbb{F}_q)$.

::: algorithm alg:avar-points (Các điểm của một đa tạp trên $\mathbb{F}_p$)
Đầu vào: một số nguyên tố $p$, và các đa thức $f_1, \dots, f_r$ theo $n$ biến trên $\mathbb{F}_p$. Đầu ra: danh sách các điểm của $X(\mathbb{F}_p)$.

1. Bắt đầu với điểm $a = (0, \dots, 0)$.
2. Nếu $f_1(a) = \dots = f_r(a) = 0$, thêm $a$ vào danh sách.
3. Đi đến điểm tiếp theo theo thứ tự của các chữ số: tăng tọa độ cuối thêm $1$, và khi nó đạt giá trị $p$ thì đặt nó bằng $0$ và tăng tọa độ đứng trước nó. Nếu tọa độ đầu tiên đạt $p$, dừng lại. Nếu không, lặp lại bước 2.
:::

```go file=examples/G7/affine/affine.go region=points
a := make([]int, n) // the point (0, ..., 0)
for {
    if allZero(fs, a, p) {
        out = append(out, slices.Clone(a))
    }
    i := n - 1
    for i >= 0 && a[i] == p-1 {
        a[i] = 0
        i--
    }
    if i < 0 {
        return out
    }
    a[i]++
}
```

Thuật toán thử $p^n$ điểm, nên nó chỉ dùng được với $p$ và $n$ nhỏ. Chương trình cho bảng sau.

| Đa tạp | $p = 3$ | $p = 5$ | $p = 7$ | $p = 11$ | mọi $p$ lẻ |
|---|---|---|---|---|---|
| đường thẳng $\mathbb{A}^1$ | 3 | 5 | 7 | 11 | $p$ |
| điểm lùi $y^2 = x^3$ | 3 | 5 | 7 | 11 | $p$ |
| điểm nút $y^2 = x^3 + x^2$ | 2 | 4 | 6 | 10 | $p - 1$ |
| hypebol $xy = 1$ | 2 | 4 | 6 | 10 | $p - 1$ |
| $\mathrm{SL}_2$ | 24 | 120 | 336 | 1320 | $p^3 - p$ |

Các công thức có chứng minh ngắn. Hypebol có một điểm cho mỗi $x \neq 0$. Ánh xạ $t \mapsto (t^2, t^3)$ của @ex:avar-cusp và ánh xạ ngược của nó, bằng $0$ tại điểm lùi và bằng $y/x$ ở nơi khác, đưa các điểm trên $\mathbb{F}_p$ đến các điểm trên $\mathbb{F}_p$. Vậy đường cong có điểm lùi có $p$ điểm. Tương tự, @prop:avar-node-points đếm các điểm của đường cong có điểm nút: có $p$ giá trị của $t$, và hai trong số đó cho gốc tọa độ. Với $\mathrm{SL}_2$ ta đếm các nghiệm của $ad - bc = 1$. Nếu $a \neq 0$ thì $b$ và $c$ tùy ý và $d = (1 + bc)/a$, cho $(p - 1)p^2$ ma trận. Nếu $a = 0$ thì $bc = -1$ và $d$ tùy ý, cho $(p - 1)p$ ma trận. Tổng là $p^3 - p$.

Các đa tạp đẳng cấu có cùng số điểm nếu đẳng cấu và ánh xạ ngược của nó có các hệ số trong $\mathbb{F}_p$. Điểm lùi cho thấy điều ngược lại là sai.

## Phương trình của một đường cong đa thức

Cho $u, v \in k[t]$ là các đa thức, không cùng là hằng số. Ánh xạ $t \mapsto (u(t), v(t))$ đưa đường thẳng vào mặt phẳng. Phương trình của ảnh của nó là gì? Ta cần điều kiện trên $(a, b)$ để các đa thức $u(t) - a$ và $v(t) - b$ có một nghiệm chung. Kết thức của A5, @def:splf-resultant, kiểm tra điều này.

::: proposition prop:avar-implicit (Phương trình ẩn) {lean="none: Mathlib has the resultant of two polynomials, but not that its zero set is the image of a parametrized curve"}
Cho $u, v \in k[t]$ khác hằng số, và cho
$$ R(x, y) = \operatorname{Res}_t(u(t) - x, \, v(t) - y) \in k[x, y] . $$ {#eq:avar-implicit}
Khi đó $V(R)$ là ảnh của ánh xạ $\varphi(t) = (u(t), v(t))$. Vậy ảnh là đóng. Có một đa thức bất khả quy $F$, một hằng số $c \neq 0$ và một $e \geq 1$ với $R = cF^e$, và $I(\varphi(\mathbb{A}^1)) = (F)$.
:::

::: proof
Các hệ số cao nhất của $u(t) - x$ và $v(t) - y$, xem như các đa thức theo $t$, là các hằng số, vì $u$ và $v$ khác hằng số. Kết thức là một đa thức theo các hệ số, đó là định thức Sylvester (A5, @sec:splf-symmetric). Vậy giá trị $R(a, b)$ là kết thức của $u(t) - a$ và $v(t) - b$. Nó bằng $0$ khi và chỉ khi hai đa thức này có một nghiệm chung $t$ trong $k$, tức là khi $(a, b) = \varphi(t)$ với một $t$ nào đó. Vậy $V(R) = \varphi(\mathbb{A}^1)$.

Tập này là bất khả quy, vì là ảnh của một không gian bất khả quy qua một ánh xạ liên tục. Nó là vô hạn, vì $u$ nhận mọi giá trị, và nó không phải là mặt phẳng, vì chỉ có hữu hạn $t$ thỏa mãn $u(t) = 0$. Vậy $R$ không bằng $0$ và cũng không là hằng số. Theo @prop:avar-hypersurface, $V(R)$ có bao nhiêu thành phần thì $R$ có bấy nhiêu nhân tử bất khả quy khác nhau. Vậy $R = cF^e$ và iđêan của $V(R)$ là $(F)$.
:::

Số mũ $e$ có thể lớn hơn $1$. Với $\varphi(t) = (t^2, t^4)$ mọi điểm của ảnh trừ gốc tọa độ đến từ hai giá trị của $t$ (khi đặc số khác $2$), và $R = (y - x^2)^2$.

Nhờ định thức Sylvester, một chương trình có thể tính $R$ mà không cần các nghiệm.

::: algorithm alg:avar-implicit (Phương trình của một đường cong đa thức)
Đầu vào: các đa thức khác hằng số $u, v \in \mathbb{Z}[t]$ có bậc $m$ và $n$. Đầu ra: đa thức $R(x, y) = \operatorname{Res}_t(u(t) - x, v(t) - y)$ trong $\mathbb{Z}[x, y]$.

1. Lập ma trận Sylvester cỡ $m + n$. Nó có $n$ hàng với các hệ số của $u(t) - x$ và $m$ hàng với các hệ số của $v(t) - y$, mỗi hàng dịch sang phải một chỗ so với hàng đứng trước nó.
2. Duyệt các tập $S$ gồm các cột, với mỗi tập con của $S$ đứng trước $S$. Với một tập $S$ gồm $s$ cột, tính định thức con $d(S)$ của $s$ hàng đầu và các cột trong $S$. Bắt đầu với $d(\emptyset) = 1$, và khai triển theo hàng cuối.
3. Trả về $d(S)$ với tập $S$ gồm mọi cột.
:::

```go file=examples/G7/affine/affine.go region=implicit
mat := sylvester(u, v) // the entries are polynomials in x and y
size := len(mat)
minor := make([]Poly, 1<<size) // S is a set of columns, as a bit mask
minor[0] = Poly{{0, 0}: 1}
for S := 1; S < 1<<size; S++ {
    row := mat[bits.OnesCount(uint(S))-1] // the last row of the minor
    d, sign := Poly{}, int64(1)
    for j := size - 1; j >= 0; j-- {
        if S>>j&1 == 1 {
            d.addMul(sign, row[j], minor[S&^(1<<j)])
            sign = -sign
        }
    }
    minor[S] = d
}
return minor[1<<size-1]
```

Không có phép chia nào, nên kết quả có thể rút gọn modulo một số nguyên tố bất kỳ không là ước của các hệ số cao nhất của $u$ và $v$. Chương trình trả về $y^2 - x^3 - x^2$ cho điểm nút và $y^2 - x^3$ cho điểm lùi.

::: check chk:avar-computing
1. Tính $\operatorname{Res}_t(t^2 - x, t^3 - y)$ bằng công thức tích của A5.
2. Tìm iđêan của mọi đa thức trong $\mathbb{F}_3[x]$ triệt tiêu tại mỗi điểm của $\mathbb{F}_3$.
3. So sánh tập không điểm của $x^2 + y^2$ trên $\mathbb{R}$ và trên $\mathbb{C}$. Các thành phần là gì?
:::

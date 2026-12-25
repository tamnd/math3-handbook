---
title: "Các ví dụ"
source: content/A7-commutative-algebra/07-principal-ideal-theorem/07-kpit-examples.md
source_hash: "8651aa2d"
translator: agent
reviewed_by: ""
---

## Đường bậc ba xoắn

Ta trở lại đường cong của @sec:kpit-opening. Cho $k$ là một trường, $R = k[x, y, z, w]$, và $\varphi : R \to k[s, t]$ là đồng cấu với
$$ \varphi(x) = s^3 , \quad \varphi(y) = s^2 t , \quad \varphi(z) = s t^2 , \quad \varphi(w) = t^3 . $$
Cho $\mathfrak{P}$ là hạt nhân của nó. Với một trường vô hạn $k$, hạt nhân này gồm các đa thức triệt tiêu trên nón trên đường bậc ba xoắn.

::: proposition prop:kpit-twisted-cubic (Đường bậc ba xoắn)
1. Ta có $\mathfrak{P} = (xz - y^2, xw - yz, yw - z^2)$, và $\mathfrak{P}$ là nguyên tố.
2. Ta có $\operatorname{ht}(\mathfrak{P}) = 2$.
3. Iđêan $\mathfrak{P}$ không thể sinh bởi hai phần tử.
:::

::: proof
1. Cho $I$ là iđêan sinh bởi ba định thức con của @eq:kpit-minors. Mỗi định thức con nằm trong $\mathfrak{P}$. Theo môđun $I$, ta có thể thay $y^2$ bởi $xz$, thay $yz$ bởi $xw$ và thay $z^2$ bởi $yw$. Mỗi bước làm giảm tổng bậc theo $y$ và $z$ của một đơn thức, nên mọi đa thức đồng dư theo môđun $I$ với một tổ hợp của các đơn thức
$$ x^i w^j , \qquad x^i y w^j , \qquad x^i z w^j . $$
Ảnh của chúng là $s^{3i} t^{3j}$, $s^{3i + 2} t^{3j + 1}$ và $s^{3i + 1} t^{3j + 2}$. Đây là các đơn thức đôi một khác nhau, vì số mũ của $s$ theo môđun $3$ cho biết loại đơn thức, và sau đó $i$ và $j$ được xác định. Vậy một tổ hợp nằm trong $\mathfrak{P}$ thì bằng không, và $\mathfrak{P} = I$. Vành $R/\mathfrak{P}$ đẳng cấu với một vành con của miền nguyên $k[s, t]$, nên $\mathfrak{P}$ là nguyên tố.
2. Vành $B = k[s^3, s^2 t, s t^2, t^3] \cong R/\mathfrak{P}$ chứa $k[s^3, t^3]$, một vành đa thức theo hai biến, và $s$ và $t$ nguyên trên vành này. Vậy $B$ nguyên trên $k[s^3, t^3]$, và $\dim B = 2$ theo @cor:intx-dimension và @cor:nlst-polynomial-dimension. Theo @eq:nlst-height-dim, $\operatorname{ht}(\mathfrak{P}) = 4 - 2 = 2$.
3. Cho $\mathfrak{m} = (x, y, z, w)$. Iđêan $\mathfrak{P}$ không chứa dạng khác không nào có bậc dưới $2$, và các dạng bậc $2$ của nó là các tổ hợp của ba định thức con, vốn độc lập tuyến tính. Mọi phần tử của $\mathfrak{m}\mathfrak{P}$ chỉ có các hạng tử bậc từ $3$ trở lên. Vậy phép lấy phần bậc $2$ ánh xạ $\mathfrak{P}/\mathfrak{m}\mathfrak{P}$ lên một không gian có chiều $3$. Nếu $\mathfrak{P} = (g_1, g_2)$ thì các lớp của $g_1$ và $g_2$ sẽ sinh ra $\mathfrak{P}/\mathfrak{m}\mathfrak{P}$, điều này không thể xảy ra.
:::

::: lean prop:kpit-twisted-cubic
:::

Các định thức con của một ma trận cỡ $2 \times n$ gồm các dạng tuyến tính là các dạng bậc hai, và một chương trình ngắn liệt kê chúng.

::: algorithm alg:kpit-minors (Các định thức con cấp $2 \times 2$ của một ma trận cỡ $2 \times n$)
Đầu vào: hai hàng $a_1, \dots, a_n$ và $b_1, \dots, b_n$ gồm các dạng tuyến tính, cho bởi các vectơ hệ số của chúng. Đầu ra: các dạng bậc hai $a_p b_q - a_q b_p$ với $p < q$.

1. Với mỗi cặp $p < q$, khai triển $a_p b_q$ và trừ đi $a_q b_p$, gom hệ số của mỗi tích $x_i x_j$ với $i \le j$.
:::

```go file=examples/A7/height/height.go region=minors
mul := func(f, g []int64, sign int64, out Quadric) { // add sign * f * g to out
    for i, c := range f {
        for j, d := range g {
            key := [2]int{min(i, j), max(i, j)}
            out[key] += sign * c * d
        }
    }
}
var minors []Quadric
for p := range a {
    for q := p + 1; q < len(a); q++ {
        m := Quadric{}
        mul(a[p], b[q], 1, m)
        mul(a[q], b[p], -1, m)
        minors = append(minors, m)
    }
}
```

Các phép kiểm thử trong `examples/A7/height/height_test.go` tìm lại ba định thức con của @eq:kpit-minors, theo thứ tự $xz - y^2$, $xw - yz$, $yw - z^2$.

Vậy định lý độ cao không sắc đối với chính $\mathfrak{P}$: độ cao là $2$ còn số phần tử sinh ít nhất là $3$. Nếu chỉ xét đến căn thì hai phương trình là đủ. Cho $k$ là trường đóng đại số. Như $\varphi$ cho thấy, các đa thức $y^2 - xz$ và $z^3 - 2yzw + xw^2$ nằm trong $\mathfrak{P}$. Ngược lại, cho $(x, y, z, w)$ là một không điểm chung. Cả hai đa thức đều thuần nhất, nên nếu $w \neq 0$ ta có thể co giãn để $w = 1$. Khi đó đa thức thứ hai cho $x = 2yz - z^3$, và đa thức thứ nhất cho $(y - z^2)^2 = 0$. Vậy điểm đó là $(z^3, z^2, z, 1)$, một không điểm của ba định thức con. Với $w = 0$ ta được $z = y = 0$, cũng là một không điểm của các định thức con. Theo @thm:nlst-strong,
$$ \operatorname{rad}(y^2 - xz, \ z^3 - 2yzw + xw^2) = \mathfrak{P} . $$
Hai mặt bậc hai của @fig:kpit-opening làm được ít hơn: theo cùng định lý đó và phép tính của @sec:kpit-opening, các iđêan nguyên tố tối tiểu của $(xz - y^2, yw - z^2)$ là $\mathfrak{P}$ và $(y, z)$.

::: example ex:kpit-converse-cubic (Định lý đảo cho đường bậc ba xoắn)
Trên một trường bất kỳ, chứng minh định lý đảo trong @sec:kpit-converse cho thấy cả hai iđêan nguyên tố đều tối tiểu. Đa thức $xz - y^2$ bất khả quy, vì nó có bậc $1$ theo $x$ với các hệ số nguyên tố cùng nhau $z$ và $-y^2$. Vậy $(xz - y^2)$ là một iđêan nguyên tố có độ cao $1$. Các dạng bậc $2$ trong iđêan nguyên tố này là các bội hằng của $xz - y^2$, nên $yw - z^2$ không nằm trong nó. Theo chứng minh đó, mọi iđêan nguyên tố tối tiểu trên $(xz - y^2, yw - z^2)$ đều có độ cao $2$. Iđêan nguyên tố $\mathfrak{P}$ chứa iđêan này và có độ cao $2$, nên nó tối tiểu trên iđêan này. Điều tương tự đúng với $(y, z)$. Vậy $\mathfrak{P}$ là tối tiểu trên hai phần tử, nhưng nó không phải căn của iđêan mà chúng sinh ra.
:::

## Một vành Noether có chiều vô hạn

Theo @cor:kpit-local-finite, mọi vành địa phương của một vành Noether đều có chiều hữu hạn. Bản thân vành thì không nhất thiết như vậy. Nagata đã đưa ra ví dụ sau [@nagata1962].

Cho $k$ là một trường và $A = k[x_1, x_2, x_3, \dots]$, với đếm được vô hạn biến. Chia các biến thành các khối có cỡ $1, 2, 3, \dots$, và cho $\mathfrak{p}_i$ là iđêan sinh bởi khối thứ $i$:
$$ \mathfrak{p}_1 = (x_1) , \quad \mathfrak{p}_2 = (x_2, x_3) , \quad \mathfrak{p}_3 = (x_4, x_5, x_6) , \quad \dots $$
Mỗi $\mathfrak{p}_i$ là nguyên tố, và $S = A \setminus \bigcup_i \mathfrak{p}_i$ đóng với phép nhân. Vành $S^{-1}A$ là Noether. Các iđêan tối đại của nó là các iđêan $\mathfrak{p}_i S^{-1}A$, và $\mathfrak{p}_i S^{-1}A$ có độ cao $i$. Vậy $\dim S^{-1}A = \infty$ (@fig:kpit-nagata). @exr:kpit-nagata chứng minh các sự kiện này.

::: figure fig:kpit-nagata {fig=a7-kpit-nagata width=0.9}
Ví dụ của Nagata. Các biến được chia thành các khối có cỡ $1, 2, 3, 4$, và cứ thế tiếp tục. Trên khối thứ $i$ là một xích iđêan nguyên tố có độ dài $i$, kết thúc tại iđêan tối đại sinh bởi khối đó. Mỗi xích đều hữu hạn, nhưng độ dài của chúng không bị chặn.
:::

::: check chk:kpit-examples
1. Rút gọn đơn thức $x y^2 w$ theo môđun các định thức con như trong chứng minh, và so sánh các ảnh qua $\varphi$.
2. Trong vành của Nagata, hãy cho một xích iđêan nguyên tố có độ dài $3$ kết thúc tại $\mathfrak{p}_3 S^{-1}A$.
:::

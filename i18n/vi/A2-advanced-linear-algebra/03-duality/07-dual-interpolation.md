---
title: Siêu phẳng và nội suy
source: content/A2-advanced-linear-algebra/03-duality/07-dual-interpolation.md
source_hash: "b97c2487"
translator: agent
reviewed_by: ""
---

Mục này dùng đối ngẫu cho hai việc cụ thể. Việc thứ nhất là mô tả tập nghiệm của một hệ tuyến tính như một giao của các hạt nhân của phiếm hàm. Việc thứ hai là tìm một đa thức đi qua các giá trị cho trước và lấy tích phân nó. Cả hai quy về một sự kiện: một cơ sở của $V^{*}$ có một cơ sở đối ngẫu trong $V$.

## Siêu phẳng

N2 định nghĩa một [[hyperplane>|siêu phẳng]] qua gốc tọa độ của $\mathbb{R}^n$ là tập nghiệm của một phương trình $a \cdot x = 0$ với $a \neq 0$. Theo ngôn ngữ của chương này, nó là hạt nhân của một phiếm hàm khác không. Mô tả đó dùng được trong mọi không gian vectơ.

::: proposition prop:dual-hyperplane (Siêu phẳng là hạt nhân của phiếm hàm)
Cho $H$ là một không gian con của $V$. Khi đó $H$ là hạt nhân của một phiếm hàm khác không đúng khi $H$ có đối chiều 1. Hai phiếm hàm khác không có cùng hạt nhân đúng khi mỗi phiếm hàm là một bội khác không của phiếm hàm kia.
:::

::: proof
Nếu $\varphi \neq 0$ thì $V / \ker \varphi \cong F$, như @sec:dual-functionals đã chỉ ra, nên $\ker \varphi$ có đối chiều 1. Ngược lại, nếu $V/H$ có số chiều 1, chọn một đẳng cấu $\lambda \colon V/H \to F$. Với ánh xạ thương $q \colon V \to V/H$, phiếm hàm $\varphi = \lambda \circ q$ khác không và có hạt nhân $H$.

Cho $\varphi$ và $\psi$ khác không có cùng hạt nhân $H$, và chọn $v$ với $\varphi(v) \neq 0$. Khi đó $v \notin H$, và $V = H + Fv$ vì $H$ có đối chiều 1. Phiếm hàm $\psi - \frac{\psi(v)}{\varphi(v)} \varphi$ bằng không trên $H$ và tại $v$, nên nó bằng không. Ở đây $\psi(v) \neq 0$, vì $v \notin \ker \psi$.
:::

::: lean prop:dual-hyperplane
:::

Bây giờ lấy $m$ phiếm hàm $\varphi_1, \dots, \varphi_m$ trên một không gian $V$ có số chiều $n$. Tập nghiệm của hệ thuần nhất
$$ \varphi_1(v) = 0, \quad \dots, \quad \varphi_m(v) = 0 $$
là giao của các hạt nhân, tức là tập không điểm chung $Z(U)$ của bao tuyến tính $U$ của các $\varphi_i$. Theo chứng minh của @prop:dual-annihilator-match, số chiều của nó là $n - \dim U$. Nói bằng lời: mỗi phương trình độc lập với các phương trình trước làm số chiều giảm 1. Các phương trình là tổ hợp của các phương trình trước không làm giảm gì. Đây lại là định lý hạng và số khuyết, nhìn từ phía các phương trình.

::: example ex:dual-two-planes (Hai mặt phẳng cắt nhau theo một đường thẳng)
Trong $\mathbb{R}^3$ lấy $\varphi_1 = x - z$ và $\varphi_2 = y - z$. Chúng độc lập, nên hệ $\varphi_1 = \varphi_2 = 0$ có tập nghiệm số chiều $3 - 2 = 1$. Đó là đường thẳng sinh bởi $(1, 1, 1)$, nằm trong cả hai hạt nhân. Thêm phương trình $x - y = 0$ không thay đổi gì, vì $x - y = \varphi_1 - \varphi_2$. @fig:dual-hyperplanes-meet vẽ hai mặt phẳng và đường thẳng chung của chúng.
:::

::: figure fig:dual-hyperplanes-meet {fig=a2-dual-hyperplanes-meet width=0.55}
Hạt nhân của $\varphi_1 = x - z$ và $\varphi_2 = y - z$ là hai mặt phẳng qua gốc tọa độ của $\mathbb{R}^3$. Chúng cắt nhau theo đường thẳng sinh bởi $(1, 1, 1)$, là tập nghiệm của hai phương trình.
:::

Đường thẳng đó là $Z(U)$ với $U$ là mặt phẳng các phiếm hàm sinh bởi $\varphi_1$ và $\varphi_2$. Vì $x - z = (x - y) + (y - z)$, không gian $U$ này là linh hóa tử $L^0$ của @ex:dual-annihilator-line, và đúng là $Z(L^0) = L$.

## Nội suy Lagrange như một cơ sở đối ngẫu

Cho $\mathcal{P}_n$ là không gian các đa thức trên $F$ có bậc không quá $n$. Nó có số chiều $n + 1$. Cố định $n + 1$ nút phân biệt $t_0, \dots, t_n$ trong $F$. Các phép lấy giá trị $\operatorname{ev}_{t_0}, \dots, \operatorname{ev}_{t_n}$ là $n + 1$ phiếm hàm trên $\mathcal{P}_n$. Nếu chúng tạo thành một cơ sở của $\mathcal{P}_n^{*}$, thì theo @thm:dual-double-dual chúng là cơ sở đối ngẫu của đúng một cơ sở của $\mathcal{P}_n$: các đa thức $l_0, \dots, l_n$ với $l_i(t_j) = \delta_{ij}$. Các đa thức như vậy dễ viết ra:
$$ l_i(x) = \prod_{k \neq i} \frac{x - t_k}{t_i - t_k} . $$ {#eq:dual-lagrange}
Tích có $n$ thừa số bậc 1, nên $l_i$ nằm trong $\mathcal{P}_n$. Tại $x = t_i$ mỗi thừa số bằng 1. Tại một nút khác $t_j$, thừa số với $k = j$ bằng 0.

::: definition def:dual-lagrange-basis (Cơ sở Lagrange)
Các đa thức $l_0, \dots, l_n$ của @eq:dual-lagrange tạo thành **cơ sở Lagrange** của $\mathcal{P}_n$ ứng với các nút $t_0, \dots, t_n$.
:::

::: lean def:dual-lagrange-basis
:::

::: proposition prop:dual-lagrange (Nội suy Lagrange)
Cho $t_0, \dots, t_n$ là các phần tử phân biệt của $F$. Các đa thức $l_0, \dots, l_n$ tạo thành một cơ sở của $\mathcal{P}_n$, và các phép lấy giá trị $\operatorname{ev}_{t_0}, \dots, \operatorname{ev}_{t_n}$ tạo thành cơ sở đối ngẫu của nó. Do đó với mọi $p$ trong $\mathcal{P}_n$ và mọi phiếm hàm $\Lambda$ trên $\mathcal{P}_n$
$$ p = \sum_{i=0}^{n} p(t_i) \, l_i , \qquad \Lambda = \sum_{i=0}^{n} \Lambda(l_i) \, \operatorname{ev}_{t_i} . $$ {#eq:dual-lagrange-expansions}
:::

::: proof
Các $l_i$ độc lập: nếu $\sum_i c_i l_i = 0$, lấy giá trị tại $t_j$ để được $c_j = 0$. Chúng là $n + 1$ vectơ độc lập trong một không gian có số chiều $n + 1$, nên chúng tạo thành một cơ sở. Các phương trình $\operatorname{ev}_{t_j}(l_i) = l_i(t_j) = \delta_{ij}$ nói rằng các phép lấy giá trị là cơ sở đối ngẫu. Hai công thức là @eq:dual-expansions cho cặp cơ sở này.
:::

::: lean prop:dual-lagrange
:::

Công thức thứ nhất của @eq:dual-lagrange-expansions là định lý nội suy của S17 (@thm:rft-interpolation), giờ đây trên mọi trường. Cho các giá trị $y_0, \dots, y_n$, đa thức $\sum_i y_i l_i$ là đa thức duy nhất trong $\mathcal{P}_n$ nhận các giá trị đó tại các nút. Chứng minh ở đây không cần lập luận về tính duy nhất dùng nghiệm: tính duy nhất chính là tính độc lập của các phép lấy giá trị. @fig:dual-lagrange-basis cho thấy cơ sở Lagrange ứng với các nút 0, 1, 2, 3.

::: figure fig:dual-lagrange-basis {fig=a2-dual-lagrange-basis width=0.85}
Cơ sở Lagrange của $\mathcal{P}_3$ ứng với các nút 0, 1, 2, 3. Đa thức bậc ba $l_i$ nhận giá trị 1 tại nút $i$ và 0 tại ba nút còn lại. Chẳng hạn $l_0 = 1 - \frac{11}{6} x + x^2 - \frac{1}{6} x^3$.
:::

Chương trình tính các hệ số của mỗi $l_i$ bằng cách khai triển tích @eq:dual-lagrange, trên mọi trường của Chương 1. Mỗi $l_i$ tốn khoảng $n^2$ phép toán trên trường.

::: algorithm alg:dual-lagrange (Cơ sở Lagrange và trọng số cầu phương)
1. với $i = 0, \dots, n$
2. | đặt $p = 1$ và $d = 1$
3. | với mỗi $k \neq i$
4. | | thay $p$ bởi $p \cdot (x - t_k)$ và $d$ bởi $d \cdot (t_i - t_k)$
5. | đặt $l_i = p / d$
6. | đặt trọng số $w_i = \Lambda(l_i)$ cho phiếm hàm $\Lambda$ cần viết qua các phép lấy giá trị
7. trả về $l_0, \dots, l_n$ và $w_0, \dots, w_n$
:::

```go file=examples/A2/dual/dual.go region=lagrange
for i := 0; i < n; i++ {
    p := []E{f.One()} // the product of (x - t_k) over k != i
    den := f.One()    // the product of (t_i - t_k) over k != i
    for k := 0; k < n; k++ {
        if k == i {
            continue
        }
        q := make([]E, len(p)+1)
        for j := range q {
            q[j] = f.Zero()
        }
        for j, c := range p { // q = p * (x - t_k)
            q[j+1] = f.Add(q[j+1], c)
            q[j] = f.Add(q[j], f.Neg(f.Mul(t[k], c)))
        }
        p = q
        den = f.Mul(den, f.Add(t[i], f.Neg(t[k])))
    }
    inv := f.Inv(den) // nonzero, since the nodes are distinct
    for j := range p {
        p[j] = f.Mul(inv, p[j])
    }
    l[i] = p
}
```

## Công thức cầu phương

Công thức thứ hai của @eq:dual-lagrange-expansions nói rằng mọi phiếm hàm trên $\mathcal{P}_n$ là một tổ hợp của các phép lấy giá trị tại các nút. Lấy $\Lambda$ là tích phân trên $[a, b]$, trên các đa thức thực. Khi đó
$$ \int_a^b p(x) \, dx = \sum_{i=0}^{n} w_i \, p(t_i) , \qquad w_i = \int_a^b l_i(x) \, dx , $$ {#eq:dual-quadrature}
với mọi $p$ có bậc không quá $n$. Một công thức có dạng này là một công thức cầu phương. Các trọng số $w_i$ là tọa độ của tích phân trong cơ sở đối ngẫu gồm các phép lấy giá trị, nên chúng tồn tại và duy nhất.

::: example ex:dual-simpson (Công thức Simpson)
Lấy $[a, b] = [0, 1]$ và các nút $0, \frac12, 1$. Khi đó $l_0 = 2(x - \frac12)(x - 1)$, $l_1 = -4x(x - 1)$ và $l_2 = 2x(x - \frac12)$. Tích phân của chúng là
$$ w_0 = 2 \Big( \frac13 - \frac34 + \frac12 \Big) = \frac16 , \qquad w_1 = -4 \Big( \frac13 - \frac12 \Big) = \frac23 , \qquad w_2 = \frac16 , $$
giá trị cuối có được nhờ tính đối xứng. Vậy
$$ \int_0^1 p(x) \, dx = \frac{p(0) + 4p(\frac12) + p(1)}{6} $$
với mọi $p$ có bậc không quá 2. Đây là [[simpson-rule>|công thức Simpson]] của N1. @fig:dual-simpson cho thấy nó cũng chính xác trên một đa thức bậc ba.
:::

Công thức cũng chính xác trên các đa thức bậc ba, vì một lý do mà đối ngẫu làm cho rõ ràng. Đa thức bậc ba $c(x) = x(x - \frac12)(x - 1)$ bằng 0 tại cả ba nút, nên công thức cho giá trị 0 với nó. Tích phân của nó cũng là $\frac14 - \frac12 + \frac14 = 0$. Các đa thức bậc không quá 2 cùng với $c$ sinh ra $\mathcal{P}_3$, và cả hai vế của công thức đều tuyến tính. Vậy công thức chính xác trên $\mathcal{P}_3$. Với $x^4$ thì nó sai: công thức cho $\frac{0 + 4/16 + 1}{6} = \frac{5}{24}$, trong khi tích phân là $\frac15$.

::: figure fig:dual-simpson {fig=a2-dual-simpson width=0.8}
Một đa thức bậc ba $g = \frac12 + 3x - 6x^2 + \frac72 x^3$ và parabol $p$ trùng với $g$ tại $0$, $\frac12$ và $1$. Hiệu $g - p$ là một bội của $x(x - \frac12)(x - 1)$, có tích phân trên $[0, 1]$ bằng 0. Vậy diện tích tô đậm dưới $g$ bằng diện tích dưới $p$, và công thức Simpson cho cả hai.
:::

Hình vẽ cho thấy điều này với một đa thức bậc ba. Các phép thử của gói Go kiểm tra các trọng số $\frac16, \frac23, \frac16$, tính chính xác trên $1, x, x^2, x^3$, và giá trị $\frac{5}{24}$ với $x^4$, tất cả bằng số học hữu tỉ chính xác.

::: pitfall pit:dual-equal-nodes (Nhiều nút hơn không phải lúc nào cũng tốt hơn)
@eq:dual-quadrature chính xác trên $\mathcal{P}_n$ với $n + 1$ nút phân biệt bất kỳ. Dễ muốn lấy nhiều nút cách đều nhau. Khi $n$ lớn, một số trọng số trở nên âm và lớn, và khi đó sai số làm tròn trong các giá trị $p(t_i)$ bị nhân với những số lớn. Các công thức thực hành dùng ít nút trên nhiều khoảng ngắn, hoặc các nút được đặt cẩn thận, như trong các công thức Gauss của một bài tập mức 3.
:::

::: check chk:dual-interpolation
1. Tìm cơ sở Lagrange của $\mathcal{P}_1$ ứng với các nút 0 và 1, và viết $p(x) = 3 + 5x$ trong cơ sở đó.
2. Viết phiếm hàm $p \mapsto p(2)$ trên $\mathcal{P}_1$ thành tổ hợp của $\operatorname{ev}_0$ và $\operatorname{ev}_1$.
3. Tìm các trọng số của công thức $\int_0^1 p = w_0 p(0) + w_1 p(1)$ chính xác trên $\mathcal{P}_1$. Đó là công thức nào của N1?
:::

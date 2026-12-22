---
title: "Các điểm của một vành"
source: content/A7-commutative-algebra/01-prime-spectrum/01-prsp-opening.md
source_hash: "adbbc581"
translator: agent
reviewed_by: ""
---

Hãy bắt đầu với vành $\mathbb{C}[x]$. Mọi iđêan của $\mathbb{C}[x]$ đều là iđêan chính (A4, @cor:ufd-polynomial-field), và một đa thức bất khả quy trên $\mathbb{C}$ có bậc $1$. Vậy các iđêan nguyên tố của $\mathbb{C}[x]$ (A4, @def:rquo-prime-ideal) là iđêan $(0)$ và các iđêan $(x - a)$ với $a \in \mathbb{C}$. Iđêan $(x - a)$ là hạt nhân của phép tính giá trị $f \mapsto f(a)$, nên nó là tối đại, và ảnh của $f$ trong $\mathbb{C}[x]/(x - a) \cong \mathbb{C}$ là số $f(a)$. Vậy điểm $a$ chính là iđêan $(x - a)$, và giá trị của $f$ tại đó là lớp của $f$ theo môđun iđêan ấy.

Vành $\mathbb{Z}$ cũng hành xử như vậy. Các iđêan nguyên tố của nó là $(0)$ và $(p)$ với các số nguyên tố $p$, và $\mathbb{Z}/(p) = \mathbb{F}_p$. Giá trị của một số nguyên $n$ tại $(p)$ là $n \bmod p$. Vậy $n$ triệt tiêu tại $(p)$ đúng khi $p$ chia hết $n$, và $12$ triệt tiêu tại $(2)$ và $(3)$ và không ở đâu khác. Tại điểm $(0)$ giá trị của $n$ chính là $n$, trong $\mathbb{Z} \subseteq \mathbb{Q}$, và chỉ có $0$ triệt tiêu ở đó. Các giá trị của một số nguyên nằm trong những trường khác nhau, các $\mathbb{F}_p$ và $\mathbb{Q}$.

Vì sao lại giữ điểm $(0)$, vốn không tối đại? Một đồng cấu vành $\varphi : A \to B$ kéo lùi một iđêan nguyên tố của $B$ thành một iđêan nguyên tố của $A$ (A4, @exr:rquo-preimage-prime), nhưng nó không nhất thiết kéo lùi một iđêan tối đại thành một iđêan tối đại. Phép nhúng $\mathbb{Z} \to \mathbb{Q}$ kéo lùi iđêan tối đại $(0)$ của $\mathbb{Q}$ thành $(0)$. Vậy ta lấy mọi iđêan nguyên tố làm điểm. Khi đó mọi đồng cấu vành cho một ánh xạ giữa các tập điểm theo chiều ngược lại.

::: definition def:prsp-spectrum (Phổ nguyên tố)
Cho $A$ là một vành giao hoán. Ta gọi **phổ nguyên tố** của $A$ là tập $\operatorname{Spec} A$ gồm các iđêan nguyên tố của $A$. Ta gọi các phần tử của nó là các điểm của $\operatorname{Spec} A$, và viết chúng là $\mathfrak{p}$, $\mathfrak{q}$, hoặc $\mathfrak{m}$ cho một iđêan tối đại. Giá trị của $f \in A$ tại $\mathfrak{p}$ là ảnh $f(\mathfrak{p})$ của $f$ trong miền nguyên $A/\mathfrak{p}$, được đọc bên trong trường các thương của $A/\mathfrak{p}$. Phần tử $f$ triệt tiêu tại $\mathfrak{p}$ khi $f(\mathfrak{p}) = 0$, tức là khi $f \in \mathfrak{p}$.
:::

::: lean def:prsp-spectrum
:::

Trường các thương của $A/\mathfrak{p}$ là trường thặng dư tại $\mathfrak{p}$. Tại một iđêan tối đại $\mathfrak{m}$ nó chính là trường $A/\mathfrak{m}$ (A4, @thm:rquo-prime-maximal). Trong chương này mọi vành đều giao hoán và có $1$. Vành không không có iđêan nguyên tố nào, nên phổ của nó là rỗng. Mọi vành khác đều có một iđêan tối đại (A4, @prop:rquo-maximal-exists), nên phổ của nó khác rỗng.

@fig:prsp-spec-z vẽ $\operatorname{Spec}\mathbb{Z}$ như một đường gồm các chấm, mỗi chấm cho một số nguyên tố, cùng một điểm nữa là $(0)$ trải ra trên cả đường. @fig:prsp-spec-cx vẽ $\operatorname{Spec}\mathbb{C}[x]$ như đường thẳng phức cùng với điểm thêm $(0)$. Mục 1.4 cho thấy vì sao $(0)$ đứng riêng: bao đóng của điểm $(0)$ là toàn bộ phổ, nên ta gọi nó là điểm tổng quát. Lúc này, hãy để ý rằng $f$ triệt tiêu tại $(0)$ chỉ khi $f = 0$.

::: figure fig:prsp-spec-z {fig=a7-prsp-spec-z width=0.9}
$\operatorname{Spec}\mathbb{Z}$: một điểm đóng $(p)$ cho mỗi số nguyên tố, và điểm tổng quát $(0)$, được vẽ như một đám mây phủ trên cả đường. Số nguyên $12$ triệt tiêu tại hai điểm được đánh dấu $(2)$ và $(3)$.
:::

::: figure fig:prsp-spec-cx {fig=a7-prsp-spec-cx width=0.8}
$\operatorname{Spec}\mathbb{C}[x]$: một điểm đóng $(x - a)$ cho mỗi $a \in \mathbb{C}$, được vẽ như mặt phẳng các số phức, và điểm tổng quát $(0)$. Đa thức $x^2 + 1$ triệt tiêu tại hai điểm được đánh dấu $(x - i)$ và $(x + i)$.
:::

Một phần tử không phải lúc nào cũng được xác định bởi các giá trị của nó. Đây là điểm khác biệt đầu tiên so với các hàm.

::: example ex:prsp-dual-numbers (Một vành chỉ có một điểm)
Cho $k$ là một trường và $A = k[x]/(x^2)$. Viết $\varepsilon$ cho lớp của $x$. Một iđêan nguyên tố $\mathfrak{p}$ chứa $\varepsilon^2 = 0$, nên nó chứa $\varepsilon$. Iđêan $(\varepsilon)$ là tối đại, vì $A/(\varepsilon) \cong k$. Vậy $\operatorname{Spec} A$ chỉ gồm một điểm $(\varepsilon)$, và giá trị của $a + b\varepsilon$ tại đó là $a \in k$. Phần tử $\varepsilon$ có giá trị $0$ tại mọi điểm, nhưng $\varepsilon \neq 0$. Mục 1.2 cho thấy các phần tử có mọi giá trị bằng $0$ chính là các phần tử lũy linh.
:::

## Các điểm của $\mathbb{Z}[x]$

Bây giờ lấy $A = \mathbb{Z}[x]$. Sau đây là một số iđêan nguyên tố; @exr:prsp-dim-zx chứng minh rằng danh sách này là đầy đủ.

- Iđêan $(0)$, vì $\mathbb{Z}[x]$ là một miền nguyên.
- Iđêan $(p)$ với mỗi số nguyên tố $p$, vì $\mathbb{Z}[x]/(p) \cong \mathbb{F}_p[x]$ là một miền nguyên.
- Iđêan $(f)$ với mỗi $f \in \mathbb{Z}[x]$ bất khả quy có bậc dương, như $(x)$ hoặc $(x^2 + 1)$. Vì $\mathbb{Z}[x]$ là một miền phân tích duy nhất, một phần tử bất khả quy sinh ra một iđêan nguyên tố.
- Iđêan $(p, f)$, với một số nguyên tố $p$ và một đa thức monic $f \in \mathbb{Z}[x]$ mà rút gọn $\bar{f}$ của nó theo môđun $p$ là bất khả quy. Ở đây $\mathbb{Z}[x]/(p, f) \cong \mathbb{F}_p[x]/(\bar{f})$ là một trường có $p^{\deg f}$ phần tử, nên $(p, f)$ là tối đại.

Theo định lý tương ứng (A4, @thm:rquo-correspondence), các iđêan nguyên tố chứa một số nguyên tố $p$ là các nghịch ảnh ngược của các iđêan nguyên tố của $\mathbb{Z}[x]/(p) \cong \mathbb{F}_p[x]$. Đó là $(p)$ và các iđêan $(p, f)$. Mumford vẽ chúng thành một đường thẳng đứng phía trên điểm $(p)$ của $\operatorname{Spec}\mathbb{Z}$, gọi là thớ trên $p$, như trong @fig:prsp-opening. Trên đường này $(p)$ là điểm tổng quát và các iđêan $(p, f)$ là các điểm đóng.

Một đa thức $g \in \mathbb{Z}[x]$ có bậc dương cho một đường cong, là tập các iđêan nguyên tố chứa $g$. Nếu $p$ không chia hết mọi hệ số của $g$, đường cong cắt thớ trên $p$ tại các điểm $(p, f)$ với $\bar{f}$ là một nhân tử bất khả quy của $\bar{g}$. Lấy $g = x^2 + 1$.

- Theo môđun $2$, $x^2 + 1 = (x + 1)^2$, nên đường cong cắt thớ trên $2$ tại đúng một điểm $(2, x + 1)$, và lũy thừa bậc hai làm nó tiếp xúc với thớ tại đó.
- Theo môđun $3$, $x^2 + 1$ không có nghiệm, nên nó bất khả quy, và đường cong cắt thớ tại đúng một điểm $(3, x^2 + 1)$, với trường thặng dư $\mathbb{F}_9$.
- Theo môđun $5$, $x^2 + 1 = (x - 2)(x - 3)$, và đường cong cắt thớ tại hai điểm $(5, x - 2)$ và $(5, x - 3)$.
- Theo môđun $7$, $x^2 + 1$ không có nghiệm, và đường cong cắt thớ tại đúng một điểm $(7, x^2 + 1)$.

Đây là ba cách một số nguyên tố hành xử trong các số nguyên Gauss, vì $\mathbb{Z}[x]/(x^2 + 1) \cong \mathbb{Z}[i]$. Số nguyên tố $2$ phân nhánh, $3$ và $7$ vẫn nguyên tố, còn $5 = (2 + i)(2 - i)$ phân rã. Chương 10 sẽ quay lại điều này.

Với $p$ nhỏ, một phép tìm kiếm trên các đa thức monic phân tích $\bar{g}$ và tìm ra các điểm này.

::: algorithm alg:prsp-fibre-zx (Các điểm của một đường cong trong một thớ của $\operatorname{Spec}\mathbb{Z}[x]$)
Đầu vào: một đa thức $g \in \mathbb{Z}[x]$ và một số nguyên tố $p$. Đầu ra: các điểm đóng $(p, f)$ chứa $g$, mỗi điểm kèm bội của $\bar{f}$ trong $\bar{g}$, hoặc câu trả lời rằng $p$ chia hết mọi hệ số của $g$.

1. Rút gọn các hệ số của $g$ theo môđun $p$ để được $h$. Nếu $h = 0$, báo rằng mọi điểm của thớ đều chứa $g$, và dừng.
2. Nhân $h$ với nghịch đảo của hệ số cao nhất của nó, để $h$ là monic.
3. Với $d = 1, 2, \dots$ chừng nào $2d \le \deg h$, và với mỗi $f$ monic bậc $d$ trên $\mathbb{F}_p$: chia $h$ cho $f$ chừng nào phần dư còn bằng $0$, và ghi lại $f$ cùng số lần đó nếu nó dương.
4. Nếu cuối cùng $\deg h > 0$, ghi lại $h$ với bội $1$.
:::

Mỗi $f$ được ghi lại đều bất khả quy, vì mọi nhân tử có bậc nhỏ hơn đã rời khỏi $h$ khi phép tìm kiếm đến $f$. Cũng vậy, $h$ ở bước 4 không có nhân tử nào bậc không quá $\frac12\deg h$, nên nó bất khả quy. Phép tìm kiếm thử nhiều nhất $p + p^2 + \dots + p^{n/2}$ ước khi $\deg g = n$.

```go file=examples/A7/spec/spec.go region=fibre-zx
h := reduce(f, p)
if h.Deg() < 0 {
    return nil, false // f is 0 modulo p
}
c := inverse(h[h.Deg()], p)
for i := range h {
    h[i] = h[i] * c % p // make h monic; a unit does not change the ideal (p, f)
}
var out []Factor
for d := 1; 2*d <= h.Deg(); d++ {
    for k := 0; k < pow(p, d); k++ {
        g := monic(d, k, p) // every monic g of degree d, in turn
        m := 0
        for {
            q, r := divmod(h, g, p)
            if r.Deg() >= 0 {
                break
            }
            h, m = q, m+1
        }
        if m > 0 { // g has no factor of smaller degree left in h, so g is irreducible
            out = append(out, Factor{G: g, Mult: m})
        }
    }
}
if h.Deg() > 0 { // what is left has no factor of degree at most half its own, so it is irreducible
    out = append(out, Factor{G: h, Mult: 1})
}
return out, true
```

Các phép kiểm thử trong `examples/A7/spec/spec_test.go` chạy hàm này cho $x^2 + 1$ và $p = 2, 3, 5, 7, 13$. Nó viết các hệ số trong $\{0, \dots, p - 1\}$, nên nó in ra $x + 3$ thay cho $x - 2$ theo môđun $5$.

::: check chk:prsp-opening
1. Tại những điểm nào của $\operatorname{Spec}\mathbb{Z}$ thì $60$ triệt tiêu? Giá trị của nó tại $(7)$ là gì?
2. Liệt kê các điểm của $\operatorname{Spec}\mathbb{Z}[x]$ trong thớ trên $13$ nằm trên đường cong của $x^2 + 1$.
3. $(x^2 + 1)$ có phải là một điểm của $\operatorname{Spec}\mathbb{R}[x]$ không? Nó có phải là một điểm của $\operatorname{Spec}\mathbb{C}[x]$ không?
:::

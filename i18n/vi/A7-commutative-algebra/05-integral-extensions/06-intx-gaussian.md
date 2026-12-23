---
title: "Số nguyên Gauss"
source: content/A7-commutative-algebra/05-integral-extensions/06-intx-gaussian.md
source_hash: "376b86e1"
translator: agent
reviewed_by: ""
---

Mở rộng $\mathbb{Z} \subseteq \mathbb{Z}[i]$ là mô hình cho các định lý của @sec:intx-going-up và @sec:intx-going-down. Nó nguyên, vì $i$ là nghiệm của $x^2 + 1$, và $\mathbb{Z}[i]$ là bao đóng nguyên của $\mathbb{Z}$ trong $\mathbb{Q}(i)$ theo @prop:intx-quadratic với $d = -1$. A4 đã tìm ra các số nguyên tố Gauss (A4, @thm:ufd-gaussian-primes), và @sec:lclz-fibres đã tính các vành thớ $\mathbb{F}_p[x]/(x^2 + 1)$. Mục này đọc cùng các dữ liệu đó như tính nằm trên và tính không so sánh được, và đếm các iđêan nguyên tố nằm trên $p$ cùng với bội của chúng.

## Thớ dưới dạng iđêan

Thớ trên $(0)$ là một điểm $(0)$. Một iđêan nguyên tố khác không $\mathfrak{q}$ của $\mathbb{Z}[i]$ chứa một $\alpha \ne 0$ nào đó, và khi đó số nguyên $N(\alpha) = \alpha\bar\alpha \ne 0$ nằm trong $\mathfrak{q} \cap \mathbb{Z}$. Vậy $\mathfrak{q}$ nằm trên một số nguyên tố $p$, chứa $p$, và là tối đại theo @prop:intx-field, áp dụng cho $\mathbb{F}_p \subseteq \mathbb{Z}[i]/\mathfrak{q}$. Trên một số nguyên tố $p$, các iđêan nguyên tố của $\mathbb{Z}[i]$ là các iđêan tối đại chứa $p$. Phát biểu tiếp theo viết chúng dưới dạng iđêan và cho biết $p$ phân tích thành tích của chúng như thế nào. Với một iđêan nguyên tố $\mathfrak{q}$ nằm trên $p$, lý thuyết số gọi $f = \dim_{\mathbb{F}_p} \mathbb{Z}[i]/\mathfrak{q}$ là *bậc thặng dư*, và số mũ $e$ của $\mathfrak{q}$ trong $(p)$ là *chỉ số phân nhánh*.

::: proposition prop:intx-gaussian-fibres (Các iđêan nguyên tố của $\mathbb{Z}[i]$ nằm trên $p$)
Cho $p$ là một số nguyên tố của $\mathbb{Z}$, và ký hiệu $g$ là số iđêan nguyên tố của $\mathbb{Z}[i]$ nằm trên $p$.

1. Với $p = 2$, iđêan nguyên tố duy nhất nằm trên $2$ là $\mathfrak{q} = (1 + i)$, và $(2) = \mathfrak{q}^2$ với $\mathbb{Z}[i]/\mathfrak{q} \cong \mathbb{F}_2$. Vậy $e = 2$, $f = 1$ và $g = 1$.
2. Với $p \equiv 3 \pmod 4$, iđêan nguyên tố duy nhất nằm trên $p$ là $(p)$, và $\mathbb{Z}[i]/(p) \cong \mathbb{F}_{p^2}$. Vậy $e = 1$, $f = 2$ và $g = 1$.
3. Với $p \equiv 1 \pmod 4$, chọn $r$ với $r^2 \equiv -1 \pmod p$. Các iđêan nguyên tố nằm trên $p$ là $\mathfrak{q}_1 = (p, i - r)$ và $\mathfrak{q}_2 = (p, i + r)$. Chúng khác nhau, $(p) = \mathfrak{q}_1 \mathfrak{q}_2$, và cả hai trường thặng dư đều là $\mathbb{F}_p$. Vậy $e = 1$, $f = 1$ và $g = 2$.

Trong mỗi trường hợp, $efg = 2 = [\mathbb{Q}(i) : \mathbb{Q}]$.
:::

::: proof
Theo A4, @prop:ufd-gaussian-mod-p, $\mathbb{Z}[i]/(p) \cong \mathbb{F}_p[x]/(x^2 + 1)$, với $i$ được gửi tới $x$. Các iđêan nguyên tố nằm trên $p$ tương ứng với các iđêan nguyên tố của vành này, tức là với các nhân tử bất khả quy monic của $x^2 + 1$ trên $\mathbb{F}_p$. Một nhân tử $h$ cho iđêan nguyên tố $(p, h(i))$, với trường thặng dư $\mathbb{F}_p[x]/(h)$.

Với $p = 2$, ta có $x^2 + 1 = (x - 1)^2$, nên iđêan nguyên tố là $(2, i - 1)$. Vì $(1 + i)^2 = 2i$ và $i - 1 = i(1 + i)$, iđêan này là $(1 + i)$, và $(1 + i)^2 = (2)$. Với $p \equiv 3 \pmod 4$, đa thức $x^2 + 1$ không có nghiệm theo A4, @lem:ufd-minus-one-square, nên nó bất khả quy, và vành thương là một trường có $p^2$ phần tử.

Với $p \equiv 1 \pmod 4$, nghiệm $r$ tồn tại theo A4, @lem:ufd-minus-one-square, và $x^2 + 1 = (x - r)(x + r)$ trên $\mathbb{F}_p$. Hai nghiệm khác nhau, vì $p$ lẻ và $r \not\equiv 0$. Tích $\mathfrak{q}_1 \mathfrak{q}_2$ được sinh bởi $p^2$, $p(i + r)$, $p(i - r)$ và $(i - r)(i + r) = -(1 + r^2)$. Mỗi phần tử này là bội của $p$, vì $p$ chia hết $1 + r^2$. Tích đó cũng chứa $p(i + r) - p(i - r) = 2rp$ và $p^2$. Vì $2r$ và $p$ nguyên tố cùng nhau, $1 = 2ru + pv$ với các số nguyên $u$ và $v$ nào đó, nên $p = u \cdot 2rp + v \cdot p^2$ nằm trong $\mathfrak{q}_1 \mathfrak{q}_2$. Do đó $\mathfrak{q}_1 \mathfrak{q}_2 = (p)$.
:::

::: lean prop:intx-gaussian-fibres
:::

Với $p = 5$, lấy $r = 2$. Khi đó $\mathfrak{q}_1 = (5, i - 2) = (2 - i)$, vì $5 = (2 - i)(2 + i)$ và $i - 2 = -(2 - i)$. Tương tự, $\mathfrak{q}_2 = (5, i + 2) = (2 + i)$. A4 đã viết $5 = (2 + i)(2 - i)$ thành một tích các phần tử. Ở đây cùng tích đó là $(5) = \mathfrak{q}_1 \mathfrak{q}_2$, một tích các iđêan, và Chương 10 mở rộng điều này cho các vành mà ở đó iđêan phân tích được nhưng phần tử thì không.

Con số $efg = 2$ có lý do của nó. Vành $\mathbb{Z}[i]/(p)$ có số chiều 2 trên $\mathbb{F}_p$, vì $1$ và $i$ tạo thành một $\mathbb{Z}$-cơ sở của $\mathbb{Z}[i]$. Trong trường hợp phân rã, định lý phần dư Trung Hoa (A4, @thm:rcrt-crt) cho $\mathbb{Z}[i]/(p) \cong \mathbb{Z}[i]/\mathfrak{q}_1 \times \mathbb{Z}[i]/\mathfrak{q}_2$, có số chiều $1 + 1$. Trong trường hợp phân nhánh, xích $\mathfrak{q}^2 \subset \mathfrak{q} \subset \mathbb{Z}[i]$ có hai bước, mỗi bước có số chiều $1$.

## Spec của số nguyên Gauss trên Spec Z

@fig:intx-gaussian vẽ $\operatorname{Spec}\mathbb{Z}[i]$ như một đường cong nằm trên đường thẳng $\operatorname{Spec}\mathbb{Z}$, theo phong cách của Mumford. Mỗi phần của hai mục trước đều thấy được trong hình. Chỉ có các điểm tổng quát $(0)$ là không được vẽ.

- Tính nằm trên (@thm:intx-lying-over): mọi điểm của $\operatorname{Spec}\mathbb{Z}$ đều có một điểm nằm trên nó, nên ánh xạ là toàn ánh.
- Tính không so sánh được (@prop:intx-incomparability): các điểm nằm trên $p$ đều tối đại, và không có hai điểm nào lồng nhau.
- Tính đi lên và tính đi xuống: xích $(0) \subset (p)$ được nâng thành $(0) \subset \mathfrak{q}$ với mỗi $\mathfrak{q}$ nằm trên $p$. Tính đi xuống đúng theo @thm:intx-going-down, vì $\mathbb{Z}$ đóng nguyên.
- Số chiều (@cor:intx-dimension): $\dim \mathbb{Z}[i] = \dim \mathbb{Z} = 1$.

Trên một số nguyên tố $p \equiv 1 \pmod 4$, đường cong có hai điểm tách rời nhau. Hai lá gặp nhau trên $2$, nơi vành thớ $\mathbb{F}_2[x]/((x + 1)^2)$ có một phần tử lũy linh. Trên một số nguyên tố $p \equiv 3 \pmod 4$, chúng đi qua cùng một điểm. Trường thặng dư của điểm đó có $p^2$ phần tử, nên nó có bậc $2$ trên $\mathbb{F}_p$. Điểm tổng quát $(0)$ nằm trên điểm tổng quát của $\operatorname{Spec}\mathbb{Z}$, và trường thặng dư của nó là $\mathbb{Q}(i)$, có bậc 2 trên $\mathbb{Q}$.

::: figure fig:intx-gaussian {fig=a7-intx-gaussian width=0.95}
Phổ $\operatorname{Spec}\mathbb{Z}[i]$ trên $\operatorname{Spec}\mathbb{Z}$ như một phủ hai lá. Hai lá chạm nhau trên $2$, nơi $(2) = (1 + i)^2$. Trên $3$, $7$ và $11$, chúng đi qua cùng một điểm lớn có trường thặng dư $\mathbb{F}_{p^2}$. Trên $5$ và $13$, chúng mang hai điểm, $(2 \pm i)$ và $(3 \pm 2i)$. Giữa các số nguyên tố được đánh dấu, các đường cong không mang ý nghĩa gì.
:::

Chương trình dưới đây đọc thớ từ các nghiệm của $x^2 + 1$ modulo $p$, như trong chứng minh. Nó trả về các nghiệm $r$, mỗi nghiệm gọi tên iđêan nguyên tố $(p, i - r)$, cùng với $e$, $f$ và $g$. Các bài kiểm thử chạy nó trên mọi số nguyên tố nhỏ hơn $30$, và kiểm tra rằng $2$ phân nhánh, $3$ trơ và $5$ phân rã với các nghiệm $2$ và $3$.

::: algorithm alg:intx-fibre (Các iđêan nguyên tố của $\mathbb{Z}[i]$ nằm trên $p$)
Đầu vào: một số nguyên tố $p$. Đầu ra: phân rã, trơ hay phân nhánh, các nghiệm $r$ của $x^2 + 1$ modulo $p$, và $e$, $f$ và $g$.

```go file=examples/A7/integral/integral.go region=fibre
pts := rings.Fibre(0, 1, p) // the roots of x^2 + 1 in F_p, or one point with Root -1 when there is none
switch {
case pts[0].Root < 0:
    return Over{Kind: "inert", E: 1, F: 2, G: 1} // the fibre ring F_p[x]/(x^2 + 1) is a field of p^2 elements
case pts[0].Double:
    r := pts[0].Root // x^2 + 1 = (x - r)^2: (p) = (p, i - r)^2
    return Over{Kind: "ramified", Roots: []int{r}, E: 2, F: 1, G: 1}
default:
    r, s := pts[0].Root, pts[1].Root // (p) = (p, i - r)(p, i - s), two primes with residue field F_p
    return Over{Kind: "split", Roots: []int{r, s}, E: 1, F: 1, G: 2}
}
```
:::

::: check chk:intx-gaussian
1. Viết hai iđêan nguyên tố của $\mathbb{Z}[i]$ nằm trên $13$ dưới dạng $(13, i - r)$, và tìm các phần tử sinh $a + bi$ của chúng.
2. Chứng minh rằng $(3)$ không phải là tích của hai iđêan thực sự của $\mathbb{Z}[i]$.
3. Trong $\mathbb{Z}[\sqrt{-5}]$, tìm $g$ và $f$ trên $7$ và trên $11$, từ cách phân tích $x^2 + 5$ modulo $p$.
:::

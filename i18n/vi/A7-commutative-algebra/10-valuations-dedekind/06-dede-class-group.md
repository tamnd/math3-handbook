---
title: "Nhóm lớp iđêan"
source: content/A7-commutative-algebra/10-valuations-dedekind/06-dede-class-group.md
source_hash: "bc85e6a4"
translator: agent
reviewed_by: ""
---

Mỗi số khác không cho một iđêan chính, và iđêan $P$ của $\mathbb{Z}[\sqrt{-5}]$ cho thấy rằng không phải iđêan nào cũng sinh ra theo cách này. Sự khác biệt là một nhóm.

::: definition def:dede-class-group (Nhóm lớp iđêan)
Cho $A$ là một miền Dedekind có trường các thương $K$. **Nhóm lớp iđêan** $\operatorname{Cl}(A)$ là nhóm các iđêan phân khác không của $A$ chia theo nhóm con gồm các iđêan phân chính $\alpha A$ với $\alpha \in K^\times$. Ta viết $[I]$ cho lớp của $I$.
:::

::: lean def:dede-class-group
:::

Vậy $[I] = [J]$ đúng khi $J = \alpha I$ với một $\alpha \in K^\times$ nào đó. Nhân với một mẫu số chung, ta thấy mọi lớp đều chứa một iđêan của $A$.

::: proposition prop:dede-class-trivial (Nhóm lớp tầm thường)
Với một miền Dedekind $A$, các điều sau là tương đương: $\operatorname{Cl}(A)$ là tầm thường; $A$ là một miền iđêan chính; $A$ là một miền phân tích duy nhất.
:::

::: proof
Hai điều đầu trùng nhau, vì mọi iđêan khác không là iđêan chính đúng khi mọi iđêan phân khác không là iđêan phân chính. Một miền iđêan chính là một miền phân tích duy nhất (A4, @thm:ufd-pid-ufd). Cho $A$ là một miền phân tích duy nhất và $\mathfrak{p}$ là một iđêan nguyên tố khác không. Một phần tử khác không của $\mathfrak{p}$ là một tích các phần tử nguyên tố, nên một phần tử $\pi$ trong số đó nằm trong $\mathfrak{p}$. Iđêan $(\pi)$ là một iđêan nguyên tố khác không, nên nó tối đại, và $\mathfrak{p} = (\pi)$. Theo @thm:dede-factorization, mọi iđêan khác không là một tích các iđêan chính.
:::

::: lean prop:dede-class-trivial
:::

Mọi trường, $\mathbb{Z}$, $\mathbb{Z}[i]$, $k[x]$ và mọi DVR đều có nhóm lớp tầm thường. Đích tiếp theo là nhóm lớp của $\mathbb{Z}[\sqrt{-5}]$.

## Chuẩn của một iđêan

Với một iđêan khác không $I$ của một miền Dedekind $A$, cho $N(I)$ là số phần tử của $A/I$. Chuẩn biến các câu hỏi về iđêan thành các câu hỏi về số nguyên.

::: lemma lem:dede-norm (Chuẩn có tính nhân)
1. Cho $A$ là một miền Dedekind sao cho $A/\mathfrak{p}$ hữu hạn với mọi iđêan nguyên tố khác không $\mathfrak{p}$. Khi đó $N(I)$ hữu hạn và $N(IJ) = N(I)N(J)$ với mọi iđêan khác không $I$, $J$.
2. Cho $A = \mathbb{Z}[\sqrt d]$ với $d$ không phải là số chính phương. Khi đó $\alpha A$ có chỉ số $|N(\alpha)|$ trong $A$ với mọi $\alpha \in A$ khác không.
:::

::: proof
1. Theo @thm:dede-factorization, chỉ cần chứng minh $N(I\mathfrak{p}) = N(I)N(\mathfrak{p})$ với một iđêan nguyên tố khác không $\mathfrak{p}$. Điều này nghĩa là $I/I\mathfrak{p}$ có $N(\mathfrak{p})$ phần tử. Nó là một không gian vectơ trên trường $A/\mathfrak{p}$, và nó khác $0$ theo sự phân tích duy nhất. Một iđêan $J$ với $I\mathfrak{p} \subseteq J \subseteq I$ cho $\mathfrak{p} \subseteq I^{-1}J \subseteq A$, nên $J$ là $I\mathfrak{p}$ hoặc $I$. Do đó số chiều của $I/I\mathfrak{p}$ là $1$.
2. Với $\alpha = a + b\sqrt d$, phép nhân với $\alpha$ gửi các phần tử cơ sở $1$, $\sqrt d$ tới $a + b\sqrt d$ và $bd + a\sqrt d$. Định thức là $a^2 - db^2 = N(\alpha)$. Chỉ số của ảnh của một ma trận nguyên là giá trị tuyệt đối của định thức của nó, khi số này khác $0$, theo dạng chuẩn Smith (A4, @thm:snf-smith).
:::

::: lean lem:dede-norm
:::

Nếu $N(I) = n$, thì $n \cdot 1 = 0$ trong $A/I$, nên $n \in I$ và $I$ chia hết $(n)$. Vậy để tìm các iđêan có chuẩn nhỏ, ta phân tích các số nguyên tố.

::: proposition prop:dede-quadratic-primes (Các số nguyên tố trong $\mathbb{Z}[\sqrt d]$)
Cho $d \ne 0, 1$ không có ước chính phương với $d \equiv 2, 3 \pmod 4$, cho $A = \mathbb{Z}[\sqrt d]$, và cho $p$ là một số nguyên tố.

1. Nếu $r^2 \equiv d \pmod p$ với một số nguyên $r$, thì $\mathfrak{p} = (p, \sqrt d - r)$ và $\mathfrak{p}' = (p, \sqrt d + r)$ là các iđêan nguyên tố có chuẩn $p$, và $(p) = \mathfrak{p}\mathfrak{p}'$. Chúng bằng nhau đúng khi $p \mid 2r$.
2. Nếu $d$ không phải là một số chính phương modulo $p$, thì $(p)$ là một iđêan nguyên tố có chuẩn $p^2$.
:::

::: proof
Theo @prop:intx-quadratic, $A$ đóng nguyên, nên nó là một miền Dedekind, và $A/(p) \cong \mathbb{F}_p[x]/(x^2 - d)$.

1. Gửi $\sqrt d$ tới $r$ xác định một đồng cấu vành $A \to \mathbb{F}_p$ có hạt nhân $\mathfrak{p}$, nên $\mathfrak{p}$ là một iđêan nguyên tố có chuẩn $p$. Điều tương tự đúng cho $\mathfrak{p}'$ với $-r$. Tích $\mathfrak{p}\mathfrak{p}'$ được sinh bởi $p^2$, $p(\sqrt d + r)$, $p(\sqrt d - r)$ và $d - r^2$, tất cả đều nằm trong $(p)$. Cả $\mathfrak{p}\mathfrak{p}'$ và $(p)$ đều có chuẩn $p^2$, nên chúng bằng nhau. Nếu $\mathfrak{p} = \mathfrak{p}'$, thì $2r \in \mathfrak{p} \cap \mathbb{Z} = p\mathbb{Z}$. Nếu $p \mid 2r$, thì $\sqrt d + r = (\sqrt d - r) + 2r \in \mathfrak{p}$, và hai iđêan trùng nhau.
2. Đa thức $x^2 - d$ bất khả quy trên $\mathbb{F}_p$, nên $A/(p)$ là một trường có $p^2$ phần tử.
:::

::: lean prop:dede-quadratic-primes
:::

::: algorithm alg:dede-factor (Các nhân tử nguyên tố của $(p)$ trong $\mathbb{Z}[\sqrt d]$)
Đầu vào: một số nguyên tố $p$ và một số $d \ne 0, 1$ không có ước chính phương. Đầu ra: các nhân tử nguyên tố của $(p)$ kể cả lặp lại, hoặc một lỗi nếu $\mathbb{Z}[\sqrt d]$ không đóng nguyên.

```go file=examples/A7/dedekind/dedekind.go region=factor
if mod(d, 4) == 1 {
    return nil, fmt.Errorf("Z[√%d] is not integrally closed", d)
}
for r := int64(0); r < p; r++ {
    if mod(r*r-d, p) == 0 { // a root r of x^2 - d modulo p
        one := Generated(d, Elem{p, 0}, Elem{-r, 1})
        two := Generated(d, Elem{p, 0}, Elem{r, 1})
        return []Ideal{one, two}, nil // equal when 2r = 0 modulo p
    }
}
return []Ideal{Generated(d, Elem{p, 0})}, nil // no root: (p) is prime
```
:::

Với $d \equiv 1 \pmod 4$, vành $\mathbb{Z}[\sqrt d]$ không phải là một miền Dedekind, và sự phân tích thất bại tại $2$. Iđêan nguyên tố duy nhất chứa $2$ là $I = (2, 1 + \sqrt d)$. Vì $(1 + \sqrt d)^2 = 2(1 + \sqrt d) + (d - 1)$ và $4 \mid d - 1$, ta được $I^2 = 2I$. Nếu $(2)$ là một tích các iđêan nguyên tố, nó sẽ là một lũy thừa của $I$. Nhưng $I$ và $I^2 = 2I$ có chỉ số $2$ và $8$, còn $(2)$ có chỉ số $4$.

## Nhóm lớp của $\mathbb{Z}[\sqrt{-5}]$

Xem $\mathbb{Z}[\sqrt{-5}]$ trong mặt phẳng phức. Một iđêan khác không $I$ là một dàn, và bình phương giá trị tuyệt đối của $\alpha$ là $N(\alpha)$. Trong $\mathbb{Z}[\sqrt d]$ với $d > 0$, chuẩn không phải là bình phương của một giá trị tuyệt đối, nên lập luận dưới đây chỉ áp dụng cho $d < 0$. *Diện tích* của một dàn là diện tích của hình bình hành dựng trên một cơ sở. Với cả vành, diện tích này là $\sqrt 5$, còn với $I$ nó là $\sqrt 5\,N(I)$.

::: lemma lem:dede-short-vector (Một vectơ ngắn trong một dàn)
Cho $\Lambda = \mathbb{Z}\alpha_1 + \mathbb{Z}\alpha_2 \subset \mathbb{C}$ là một dàn có diện tích $\Delta > 0$. Một $\alpha \in \Lambda$ khác không có giá trị tuyệt đối nhỏ nhất thỏa $|\alpha|^2 \le \frac{2}{\sqrt 3}\Delta$.
:::

::: proof
Vì $\alpha$ ngắn nhất, $\alpha/m \notin \Lambda$ với $m \ge 2$. Vậy các tọa độ của nó trong cơ sở $\alpha_1, \alpha_2$ nguyên tố cùng nhau, và $\alpha$ là một phần của một cơ sở $\alpha, \beta$ của $\Lambda$. Cho $h$ là khoảng cách từ $\beta$ đến đường thẳng $\mathbb{R}\alpha$, nên $\Delta = |\alpha|h$. Cộng một bội của $\alpha$ vào $\beta$, ta có thể giả sử chân đường vuông góc hạ từ $\beta$ xuống đường thẳng này cách $0$ một khoảng không quá $|\alpha|/2$. Khi đó
$$ |\alpha|^2 \le |\beta|^2 \le \tfrac14|\alpha|^2 + h^2 , $$
nên $h \ge \frac{\sqrt 3}{2}|\alpha|$, và $\Delta = |\alpha|h \ge \frac{\sqrt 3}{2}|\alpha|^2$.
:::

::: lean lem:dede-short-vector
:::

Vậy mọi iđêan khác không $I$ của $\mathbb{Z}[\sqrt{-5}]$ chứa một $\alpha$ khác không với
$$ N(\alpha) \le \frac{2}{\sqrt 3}\sqrt 5\,N(I) < 3N(I) , $$ {#eq:dede-short-bound}
vì $2\sqrt 5/\sqrt 3 = \sqrt{20/3} < 3$. @fig:dede-lattice-bound cho thấy trường hợp $I = Q$.

::: figure fig:dede-lattice-bound {fig=a7-dede-lattice-bound width=0.62}
Iđêan $Q$ dưới dạng một dàn, với hình tròn bán kính $r$ quanh $0$, trong đó $r^2 = \sqrt{20/3} \cdot N(Q)$ vào khoảng $7.75$. Cận này bảo đảm một điểm khác không của $Q$ nằm trong hình tròn. Các điểm ngắn nhất là $\pm(1 + \sqrt{-5})$, có chuẩn $6$.
:::

::: proposition prop:dede-class-z-sqrt-5 (Nhóm lớp của $\mathbb{Z}[\sqrt{-5}]$)
Nhóm lớp của $\mathbb{Z}[\sqrt{-5}]$ có cấp $2$. Nó được sinh bởi lớp của $P = (2, 1 + \sqrt{-5})$.
:::

::: proof
Cho $A = \mathbb{Z}[\sqrt{-5}]$, và lấy một lớp. Cho $I$ là một iđêan của $A$ trong lớp nghịch đảo. Chọn $\alpha \in I$ như trong @eq:dede-short-bound, và đặt $J = \alpha I^{-1}$. Đây là một iđêan của $A$, vì $\alpha A \subseteq I$, và nó nằm trong lớp đã cho. Từ $IJ = \alpha A$ và @lem:dede-norm, ta được $N(J) = N(\alpha)/N(I) < 3$. Nếu $N(J) = 1$, thì $J = A$. Nếu $N(J) = 2$, thì $J$ chia hết $(2) = P^2$, nên $J = P$. Vậy mọi lớp là $[A]$ hoặc $[P]$.

Hai lớp này khác nhau. Một phần tử sinh của $P$ sẽ có chuẩn $2$, mà phương trình $a^2 + 5b^2 = 2$ không có nghiệm nguyên.
:::

::: lean prop:dede-class-z-sqrt-5
:::

Chứng minh này là một phương pháp: @fig:dede-class-group xếp loại các iđêan có chuẩn nhỏ bằng nó. Nếu $I$ và $J$ không phải là iđêan chính, thì $IJ$ là iđêan chính. Trong @eq:dede-four-products, mọi iđêan chính có một số chẵn nhân tử thuộc lớp của $P$. Một số bất khả quy của $\mathbb{Z}[\sqrt{-5}]$ cho hoặc một iđêan nguyên tố chính, hoặc một tích của hai iđêan nguyên tố không phải là iđêan chính.

::: figure fig:dede-class-group {fig=a7-dede-class-group width=0.9}
Tất cả các iđêan của $\mathbb{Z}[\sqrt{-5}]$ có chuẩn không quá $10$, xếp theo lớp. Bên trái là các iđêan chính, cùng một phần tử sinh. Bên phải là lớp của $P$, trong đó $S = (7, \sqrt{-5} - 3)$ và $S' = (7, \sqrt{-5} + 3)$. Đường nét đứt nằm phía trên chuẩn $2$: theo @prop:dede-class-z-sqrt-5, mỗi lớp đã có một iđêan ở phía dưới nó.
:::

Với một iđêan có chuẩn là một số nguyên tố $p$, phép kiểm tra chỉ là một phương trình: nó là iđêan chính đúng khi $a^2 + 5b^2 = p$ có nghiệm. Nếu có, các iđêan sinh bởi $a \pm b\sqrt{-5}$ là các iđêan nguyên tố có chuẩn $p$, và theo @prop:dede-quadratic-primes thì không còn iđêan nào khác.

::: algorithm alg:dede-principal (Các iđêan nguyên tố chính có chuẩn $p$ trong $\mathbb{Z}[\sqrt{-5}]$)
Đầu vào: một số nguyên tố $p$. Đầu ra: một số $a + b\sqrt{-5}$ có chuẩn $p$, nếu có.

```go file=examples/A7/dedekind/dedekind.go region=principal
for b := int64(0); 5*b*b <= p; b++ {
    for a := int64(0); a*a+5*b*b <= p; a++ {
        if a*a+5*b*b == p {
            return Elem{a, b}, true // a + b√-5 has norm p
        }
    }
}
return Elem{}, false
```
:::

Các phép thử tìm được các phần tử sinh $\sqrt{-5}$ với $p = 5$ và $3 + 2\sqrt{-5}$ với $p = 29$, và không tìm được phần tử nào với $2$, $3$, $7$ và $23$. Định lý Minkowski về các điểm dàn mở rộng lập luận này cho mọi trường số, và chỉ ra rằng nhóm lớp của $\mathcal{O}_L$ luôn hữu hạn. Đây là một định lý của T2 Algebraic Number Theory. Với các miền Dedekind khác, nhóm lớp có thể vô hạn.

::: check chk:dede-class-group
1. Iđêan $PQ$ có phải là iđêan chính không? Còn $PQQ'$ thì sao?
2. Chứng minh rằng $Q^2$ là iđêan chính, và tìm một phần tử sinh.
3. Với $\mathbb{Z}[i]$, chứng minh trên cho cận nào của $N(J)$? Cận đó nói gì về $\operatorname{Cl}(\mathbb{Z}[i])$?
:::

---
title: "Các lớp iđêan"
source: content/T2-algebraic-number-theory/03-ideal-factorization/05-idfn-classes.md
source_hash: "e35b6610"
translator: agent
reviewed_by: ""
---

Iđêan $\mathfrak{q}$ của @sec:idfn-opening không có phần tử sinh, nhưng lập phương của nó thì có. Trong mục này một nhóm ghi lại những sự kiện như vậy cho mọi iđêan của $K$ cùng một lúc.

## Nhóm lớp

Hai iđêan phân khác không $\mathfrak{a}$ và $\mathfrak{b}$ của $\mathcal{O}_K$ thuộc cùng một lớp, $\mathfrak{a} \sim \mathfrak{b}$, khi $\mathfrak{a} = \lambda\mathfrak{b}$ với một phần tử khác không $\lambda \in K$. Các lớp là các phần tử của [[ideal-class-group|nhóm lớp iđêan]] $\operatorname{Cl}(\mathcal{O}_K)$ của A7, @def:dede-class-group. Ta viết nó là $\operatorname{Cl}(K)$. Phép nhân của nó là $[\mathfrak{a}][\mathfrak{b}] = [\mathfrak{a}\mathfrak{b}]$, và phần tử đơn vị của nó là lớp của các iđêan chính. Mỗi lớp chứa một iđêan của $\mathcal{O}_K$, vì $m\mathfrak{a} \subseteq \mathcal{O}_K$ với một số nguyên dương $m$ nào đó.

::: proposition prop:idfn-exact (Phần tử khả nghịch, phần tử, iđêan, lớp)
Cho $\mathcal{I}_K$ là nhóm các iđêan phân khác không của $\mathcal{O}_K$. Dãy các nhóm
$$ 1 \to \mathcal{O}_K^\times \to K^\times \to \mathcal{I}_K \to \operatorname{Cl}(K) \to 1 $$ {#eq:idfn-exact}
là khớp, trong đó các ánh xạ là phép bao hàm, $\alpha \mapsto \alpha\mathcal{O}_K$ và $\mathfrak{a} \mapsto [\mathfrak{a}]$.
:::

::: proof
Ta phải chứng tỏ rằng mỗi hạt nhân là ảnh của ánh xạ đứng trước. Điều này đúng tại $\mathcal{O}_K^\times$, vì phép bao hàm là đơn ánh. Tại $K^\times$, $\alpha\mathcal{O}_K = \mathcal{O}_K$ khi và chỉ khi $\alpha$ và $\alpha^{-1}$ thuộc $\mathcal{O}_K$. Tại $\mathcal{I}_K$, hạt nhân của ánh xạ cuối gồm các iđêan phân chính theo định nghĩa của $\operatorname{Cl}(K)$, và ánh xạ cuối là toàn ánh.
:::

::: lean prop:idfn-exact
:::

Vậy bước đi từ các số đến các iđêan làm mất các phần tử khả nghịch, và nó được thêm các lớp. Một số được biết từ iđêan của nó, sai khác một phần tử khả nghịch. Một iđêan đến từ một số khi và chỉ khi lớp của nó là $1$. Hai đầu của @eq:idfn-exact là hai trở ngại trong @sec:idfn-dedekind.

::: lemma lem:idfn-power-principal (Khi nào một lũy thừa là iđêan chính)
Cho $\mathfrak{a}$ là một iđêan phân khác không và cho $\mathfrak{a}^m$ là iđêan chính, $m \geq 1$. Khi đó cấp của $[\mathfrak{a}]$ hữu hạn và chia hết $m$. Nếu $\operatorname{Cl}(K)$ hữu hạn và cấp của nó nguyên tố cùng nhau với $m$, thì $\mathfrak{a}$ là iđêan chính.
:::

::: proof
Ta có $[\mathfrak{a}]^m = 1$, nên cấp $e$ của $[\mathfrak{a}]$ chia hết $m$. Trong một nhóm hữu hạn $e$ cũng chia hết cấp của nhóm. Nếu cấp này nguyên tố cùng nhau với $m$, thì $e = 1$.
:::

::: lean lem:idfn-power-principal
:::

Đây là bước mà chứng minh sai đã bỏ qua. Trong $\mathbb{Z}[\sqrt{-5}]$ nhóm lớp có cấp $2$ (A7, @prop:dede-class-z-sqrt-5), và $2$ nguyên tố cùng nhau với $3$. Vậy ở đó một iđêan có lập phương là iđêan chính thì là iđêan chính, và chứng minh cho $y^2 + 5 = x^3$ có thể được sửa lại.

## Những iđêan nào là iđêan chính

Theo @prop:idfn-norm-principal một phần tử sinh của $\mathfrak{a}$ là một phần tử của $\mathfrak{a}$ có chuẩn $\pm\operatorname{N}\mathfrak{a}$. Trong một trường bậc hai ảo chỉ có hữu hạn phần tử có một chuẩn cho trước, nên một phép tìm kiếm quyết định được câu hỏi.

::: algorithm alg:idfn-generator (Một phần tử sinh của một iđêan, trường hợp bậc hai ảo) {lean="none: đầu vào là dạng chuẩn Hermite của một iđêan, mà Mathlib không có"}
Đầu vào: một iđêan khác không $\mathfrak{a}$ của $\mathcal{O}_K = \mathbb{Z}[\omega]$ ở dạng chuẩn Hermite, trong đó $\omega^2 = t\omega - m$ và $t^2 < 4m$. Đầu ra: một phần tử sinh của $\mathfrak{a}$, hoặc câu trả lời rằng không có phần tử nào.

```go file=examples/T2/ideals/ideals.go region=principal
// Generator looks for a generator of a in the ring Z[w] of integers of an
// imaginary quadratic field, where w^2 = t*w - m. The norm of u + vw is
// u^2 + tuv + mv^2, and 4 times it is (2u + tv)^2 + (4m - t^2)v^2.
func (r Ring) Generator(a Ideal) (Elem, bool) {
    m, t := r.F[0], -r.F[1]
    size := a.Norm()
    for v := int64(0); (4*m-t*t)*v*v <= 4*size; v++ {
        s := isqrt(4*size - (4*m-t*t)*v*v)
        for _, w := range []int64{s, -s} { // the candidates for 2u + tv
            g := Elem{(w - t*v) / 2, v}
            if g[0]*g[0]+t*g[0]*v+m*v*v == size && a.Has(g) {
                return g, true
            }
        }
    }
    return nil, false
}
```
:::

Với $4$ lần chuẩn của $u + v\omega$ ta có $4(u^2 + tuv + mv^2) = (2u + tv)^2 + (4m - t^2)v^2$. Vậy $v$ bị chặn, và mỗi $v \geq 0$ để lại nhiều nhất hai ứng viên. Chương trình bỏ qua $v < 0$, vì $-\alpha$ sinh ra cùng iđêan với $\alpha$. Khi $4\operatorname{N}\mathfrak{a} - (4m - t^2)v^2$ không phải là số chính phương, ứng viên có chuẩn sai, và phép thử loại nó.

Phép tìm kiếm này cũng so sánh các lớp, nhờ bổ đề sau. Phép liên hợp của một trường bậc hai biến một iđêan $\mathfrak{b}$ thành một iđêan $\mathfrak{b}'$ có cùng chuẩn.

::: lemma lem:idfn-conjugate (Một iđêan nhân với liên hợp của nó) {lean="none: Mathlib không có bổ đề rằng một iđêan nhân với liên hợp Galois của nó được sinh bởi chuẩn của nó, và chứng minh cần sự phân tích các iđêan trong một trường bậc hai"}
Cho $K$ là một trường bậc hai và $\mathfrak{b}$ là một iđêan khác không của $\mathcal{O}_K$. Khi đó $\mathfrak{b}\mathfrak{b}' = (\operatorname{N}\mathfrak{b})$. Vậy $[\mathfrak{b}'] = [\mathfrak{b}]^{-1}$, và $\mathfrak{a} \sim \mathfrak{b}$ khi và chỉ khi $\mathfrak{a}\mathfrak{b}'$ là iđêan chính.
:::

::: proof
Cho $N = \operatorname{N}\mathfrak{b}$. Với $x \in \mathfrak{b}$ ta có $x\mathcal{O}_K \subseteq \mathfrak{b}$, nên $N$ chia hết $\operatorname{N}(x) = xx'$. Cho $x, y \in \mathfrak{b}$. Khi đó $N$ cũng chia hết $xy' + x'y = \operatorname{N}(x + y) - \operatorname{N}(x) - \operatorname{N}(y)$. Vậy $xy'/N$ là một nghiệm của đa thức monic
$$ T^2 - \frac{xy' + x'y}{N}\,T + \frac{\operatorname{N}(x)}{N} \cdot \frac{\operatorname{N}(y)}{N} $$
có các hệ số trong $\mathbb{Z}$, và nó nằm trong $\mathcal{O}_K$. Các tích $xy'$ sinh ra $\mathfrak{b}\mathfrak{b}'$, nên $\mathfrak{b}\mathfrak{b}' \subseteq N\mathcal{O}_K$. Cả hai iđêan có chuẩn $N^2$, nên chúng bằng nhau.
:::

## Các iđêan nhỏ trong mỗi lớp

::: proposition prop:idfn-class-bound (Các iđêan nhỏ trong một trường bậc hai ảo) {lean="none: chứng minh rút gọn một cơ sở của một iđêan trong một trường bậc hai ảo để chặn chuẩn của nó, một phép rút gọn mà Mathlib không có"}
Cho $K$ là một trường bậc hai ảo có biệt thức $d_K$. Mỗi lớp của $\operatorname{Cl}(K)$ chứa một iđêan $\mathfrak{b}$ của $\mathcal{O}_K$ với $\operatorname{N}\mathfrak{b} \leq \sqrt{\lvert d_K \rvert/3}$. Vậy $\operatorname{Cl}(K)$ hữu hạn.
:::

::: proof
Cố định một phép nhúng của $K$ vào $\mathbb{C}$. Khi đó $\mathcal{O}_K$ là một dàn với cơ sở $1, \omega$. Diện tích của nó là phần ảo của $\omega$, sai khác dấu, và số này là $\sqrt{\lvert d_K \rvert}/2$ trong cả hai trường hợp của @ex:nfld-quadratic. Cho trước một lớp, chọn một iđêan $\mathfrak{a}$ của $\mathcal{O}_K$ trong lớp nghịch đảo. Nó là một dàn có diện tích $\operatorname{N}\mathfrak{a} \cdot \sqrt{\lvert d_K \rvert}/2$. Theo A7, @lem:dede-short-vector, nó chứa $\alpha \neq 0$ với
$$ \operatorname{N}(\alpha) = \lvert \alpha \rvert^2 \leq \frac{2}{\sqrt 3} \cdot \operatorname{N}\mathfrak{a} \cdot \frac{\sqrt{\lvert d_K \rvert}}{2} = \operatorname{N}\mathfrak{a}\,\sqrt{\lvert d_K \rvert/3} . $$
Vì $\alpha \in \mathfrak{a}$, iđêan $\mathfrak{b} = \alpha\mathfrak{a}^{-1}$ nằm trong $\mathcal{O}_K$. Nó thuộc lớp đã cho, và $\operatorname{N}\mathfrak{b} = \operatorname{N}(\alpha)/\operatorname{N}\mathfrak{a}$ thỏa mãn cận trên đó. Chỉ có hữu hạn iđêan như vậy theo @prop:idfn-finite.
:::

Chương 6 dùng hình học của các số để chứng minh rằng $\operatorname{Cl}(K)$ hữu hạn với mọi trường số $K$.

::: proposition prop:idfn-class-26 (Các lớp cho $-26$ và $-13$) {lean="none: chứng minh là một phép tính tường minh các nhóm lớp cho -26 và -13 với nhiều đẳng thức giữa các iđêan, mà Mathlib không có"}
1. Nhóm $\operatorname{Cl}(\mathbb{Q}(\sqrt{-26}))$ là nhóm cyclic cấp $6$. Lớp của $\mathfrak{q} = (3, 1 + \sqrt{-26})$ có cấp $3$, và lớp của $\mathfrak{t} = (2, \sqrt{-26})$ có cấp $2$. Các lớp $c$ với $c^3 = 1$ là $1$, $[\mathfrak{q}]$ và $[\mathfrak{q}'] = [\mathfrak{q}]^{-1}$.
2. Nhóm $\operatorname{Cl}(\mathbb{Q}(\sqrt{-13}))$ có cấp $2$.
:::

::: proof
1. Ở đây $d_K = -104$, và $\sqrt{104/3} < 6$. Vậy các iđêan có chuẩn nhiều nhất $5$ đại diện cho mọi lớp. Theo @prop:idfn-quadratic-ideals chúng đến từ $a \mid b^2 + 26$ và $ac^2 \leq 5$. Với $a = 1, \dots, 5$ các giá trị của $b$ là $0$; $0$; $1, 2$; không có; $2, 3$. Với $c = 2$ ta chỉ được $(2)$, là iđêan chính. Còn lại $(1)$, $\mathfrak{t}$, $\mathfrak{q}$, $\mathfrak{q}'$ và hai iđêan có chuẩn $5$, nên có nhiều nhất $6$ lớp. Theo @sec:idfn-opening, $\mathfrak{q}$ không phải là iđêan chính còn $\mathfrak{q}^3$ thì phải, nên $[\mathfrak{q}]$ có cấp $3$. Theo A7, @prop:dede-quadratic-primes, $\mathfrak{t}^2 = (2)$, và $\mathfrak{t}$ không phải là iđêan chính, vì $a^2 + 26b^2 = 2$ không có nghiệm. Vậy $[\mathfrak{t}]$ có cấp $2$. Cấp của nhóm chia hết cho $6$ và nhiều nhất là $6$. Một nhóm abel cấp $6$ là cyclic, và nó có đúng ba phần tử với $c^3 = 1$. Đẳng thức cuối cùng là @lem:idfn-conjugate.
2. Ở đây $d_K = -52$, và $\sqrt{52/3} < 5$. Điều kiện $a \mid b^2 + 13$ có các nghiệm $b = 0$ với $a = 1$, $b = 1$ với $a = 2$, và không có nghiệm với $a = 3$ và $a = 4$. Vậy mỗi lớp là lớp của $(1)$, $(2)$ hoặc $(2, 1 + \sqrt{-13})$. Iđêan cuối cùng không phải là iđêan chính, vì $a^2 + 13b^2 = 2$ không có nghiệm.
:::

Với $\mathbb{Q}(\sqrt{-5})$ @fig:idfn-classes xếp các iđêan có chuẩn nhiều nhất $50$ vào hai lớp. Đến chuẩn này, không số nào là chuẩn trong cả hai lớp. Chương 8 giải thích điều này bằng các dạng toàn phương.

::: figure fig:idfn-classes {fig=t2-idfn-classes width=1.0}
$73$ iđêan của $\mathbb{Z}[\sqrt{-5}]$ có chuẩn nhiều nhất $50$, mỗi iđêan một chấm. $36$ iđêan chính nằm phía trên đường thẳng, và $37$ iđêan trong lớp của $\mathfrak{p}_2$ nằm phía dưới nó.
:::

::: check chk:idfn-classes
1. Tìm lớp của $\mathfrak{q}\mathfrak{t}$ trong $\operatorname{Cl}(\mathbb{Q}(\sqrt{-26}))$ và cấp của nó.
2. Iđêan $\mathfrak{p}_3\mathfrak{p}_7 = (3, 1 + \sqrt{-5})(7, 3 + \sqrt{-5})$ của $\mathbb{Z}[\sqrt{-5}]$ có phải là iđêan chính không? Chỉ dùng cấp của nhóm lớp.
3. Dùng @alg:idfn-generator bằng tay để chứng tỏ rằng $(2, \sqrt{-26})$ không phải là iđêan chính.
:::

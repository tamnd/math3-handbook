---
title: "Phân tích một đa thức thay cho iđêan"
source: content/T2-algebraic-number-theory/04-ramification/03-ramk-kummer-dedekind.md
source_hash: "2f3e787f"
translator: agent
reviewed_by: ""
---

Một iđêan là một tập các số, và một iđêan nguyên tố là một điều kiện trên tập này. Để tìm mọi nguyên tố trên $p$, ta muốn làm ít việc hơn. Nếu $\mathcal{O}_K = \mathbb{Z}[a]$ thì một nguyên tố của $K$ trên $p$ là hạt nhân của một đồng cấu từ $\mathbb{Z}[a]$ tới một trường hữu hạn, và đồng cấu này gửi $a$ tới một nghiệm của một đa thức modulo $p$. Vậy các nguyên tố trên $p$ là các nhân tử của một đa thức. Trong mục này ta làm cho điều đó chính xác, và xem còn lại bao nhiêu khi $\mathbb{Z}[a]$ nhỏ hơn $\mathcal{O}_K$.

## Dẫn tử

::: definition def:ramk-conductor (Dẫn tử)
Cho $R$ là một thứ tự trong trường số $K$. Ta gọi **dẫn tử của thứ tự** $R$ là
$$ \mathfrak{f} = \{x \in \mathcal{O}_K : x\mathcal{O}_K \subseteq R\} . $$ {#eq:ramk-conductor}
:::

::: lean def:ramk-conductor
:::

Dẫn tử là một iđêan của $\mathcal{O}_K$ và nó nằm trong $R$, vì $1 \in \mathcal{O}_K$. Mọi iđêan của $\mathcal{O}_K$ nằm trong $R$ đều nằm trong $\mathfrak{f}$. Vậy $\mathfrak{f}$ là iđêan lớn nhất như thế. Nó chứa chỉ số $[\mathcal{O}_K : R]$, nên nó khác $0$. Với $R = \mathbb{Z} + m\mathcal{O}_K$ trong một trường bậc hai, dẫn tử là $m\mathcal{O}_K$. Dẫn tử gom lại các nguyên tố mà tại đó $R$ và $\mathcal{O}_K$ khác nhau, như bổ đề tiếp theo nói.

::: lemma lem:ramk-conductor (Bên ngoài dẫn tử) {lean="none: sự tương đương cho các nguyên tố nằm ngoài dẫn tử cần một lập luận địa phương hóa mà Mathlib không có"}
Cho $R$ là một thứ tự trong $K$ với chỉ số $m = [\mathcal{O}_K : R]$, và cho $p$ là một số nguyên tố. Các điều sau tương đương:

1. $p$ không chia hết $m$;
2. không nguyên tố nào của $K$ trên $p$ chia hết dẫn tử của $R$;
3. ánh xạ $R/pR \to \mathcal{O}_K/p\mathcal{O}_K$ là một đẳng cấu.
:::

::: proof
Nếu 1 đúng thì $1 = sm + tp$ với các số nguyên $s, t$. Một nguyên tố trên $p$ chia hết $\mathfrak{f}$ thì chứa $p$ và $m \in \mathfrak{f}$, nên nó chứa $1$. Điều này không thể xảy ra, và ta có 2.

Nếu 2 đúng thì $p\mathcal{O}_K$ và $\mathfrak{f}$ nguyên tố cùng nhau. Vậy $\mathcal{O}_K = p\mathcal{O}_K + \mathfrak{f} \subseteq p\mathcal{O}_K + R$, và ánh xạ trong 3 là toàn ánh. Cả hai vành có $p^n$ phần tử, vì $R$ và $\mathcal{O}_K$ tự do hạng $n$. Vậy ánh xạ là một đẳng cấu.

Nếu 3 đúng thì $\mathcal{O}_K = p\mathcal{O}_K + R$. Vậy phép nhân với $p$ biến nhóm hữu hạn $\mathcal{O}_K/R$ lên chính nó. Một toàn ánh từ một tập hữu hạn vào chính nó là đơn ánh, nên nhóm này không có phần tử cấp $p$. Theo định lý Cauchy (A3), $p$ không chia hết cấp $m$ của nó.
:::

## Định lý

Cho $K = \mathbb{Q}(a)$ với $a \in \mathcal{O}_K$, cho $f(x)$ là đa thức tối tiểu của $a$, và cho $p$ là một số nguyên tố. Dấu gạch ngang chỉ phép rút gọn của một đa thức modulo $p$. Hãy phân tích $\bar f(x)$ trong $\mathbb{F}_p[x]$, và nâng các nhân tử lên thành các đa thức monic $h_1(x), \dots, h_r(x)$ với hệ số nguyên:
$$ \bar f(x) = \bar h_1(x)^{e_1} \cdots \bar h_r(x)^{e_r} , \qquad \bar h_i(x) \text{ bất khả quy và khác nhau.} $$ {#eq:ramk-factors}

::: theorem thm:ramk-kummer-dedekind (Kummer và Dedekind)
Giả sử $p$ không chia hết chỉ số $[\mathcal{O}_K : \mathbb{Z}[a]]$. Khi đó các iđêan
$$ \mathfrak{p}_i = (p, h_i(a)) , \qquad i = 1, \dots, r , $$ {#eq:ramk-kd-primes}
là các nguyên tố của $K$ trên $p$, và chúng khác nhau. Chỉ số phân nhánh của $\mathfrak{p}_i$ là $e_i$, và bậc thặng dư của nó là bậc của $h_i(x)$. Vậy
$$ p\mathcal{O}_K = \mathfrak{p}_1^{e_1} \cdots \mathfrak{p}_r^{e_r} , \qquad \operatorname{N}\mathfrak{p}_i = p^{\deg h_i} . $$ {#eq:ramk-kd}
:::

::: lean thm:ramk-kummer-dedekind
:::

Đây là **định lý Kummer-Dedekind**. Chứng minh đọc các nguyên tố từ một đẳng cấu và đọc các số mũ từ một phép đếm.

::: proof
*Bước 1.* Phép chia có dư cho đa thức monic $f(x)$ cho thấy $\mathbb{Z}[a] \cong \mathbb{Z}[x]/(f(x))$. Cùng với @lem:ramk-conductor ta được các đẳng cấu vành
$$ \mathcal{O}_K/p\mathcal{O}_K \cong \mathbb{Z}[a]/p\mathbb{Z}[a] \cong \mathbb{F}_p[x]/(\bar f(x)) , $$ {#eq:ramk-kd-ring}
trong đó lớp của $a$ ứng với lớp của $x$.

*Bước 2.* Các nguyên tố của $K$ trên $p$ ứng với các iđêan tối đại của $\mathcal{O}_K/p\mathcal{O}_K$. Vành $\mathbb{F}_p[x]$ là một miền iđêan chính, nên các iđêan tối đại của $\mathbb{F}_p[x]/(\bar f(x))$ được sinh bởi các lớp của các nhân tử bất khả quy $\bar h_i(x)$, mỗi $i$ cho một iđêan. Iđêan của $\mathcal{O}_K$ ứng với $\bar h_i(x)$ được sinh bởi $p$ và $h_i(a)$. Trường thặng dư của nó là $\mathbb{F}_p[x]/(\bar h_i(x))$, có $p^{\deg h_i}$ phần tử. Điều này chứng minh mọi thứ trừ các số mũ.

*Bước 3.* Theo @eq:ramk-factors có một đa thức $u(x)$ với hệ số nguyên và
$$ f(x) = h_1(x)^{e_1} \cdots h_r(x)^{e_r} + p\,u(x) . $$ {#eq:ramk-remainder}
Tại $x = a$ vế trái là $0$. Vậy tích của các số $h_i(a)^{e_i}$ thuộc $p\mathcal{O}_K$. Iđêan $\mathfrak{p}_1^{e_1} \cdots \mathfrak{p}_r^{e_r}$ được sinh bởi các tích trong đó một thừa số nào đó là $p$, và bởi riêng tích này. Do đó nó nằm trong $p\mathcal{O}_K$. Chuẩn của nó là $p^{\sum e_i\deg h_i} = p^n$, vì $\bar f(x)$ có bậc $n$. Chuẩn của $p\mathcal{O}_K$ cũng là $p^n$. Vậy hai iđêan bằng nhau.
:::

::: pitfall pit:ramk-index
Giả thiết về chỉ số là cần thiết. Modulo $2$ ta có $x^2 - 5 \equiv (x + 1)^2$, nhưng $2$ không phân nhánh trong $K = \mathbb{Q}(\sqrt5)$. Chỉ số của $\sqrt5$ là $2$. Số $\omega = (1 + \sqrt5)/2$ có chỉ số $1$, và đa thức $x^2 - x - 1$ của nó bất khả quy modulo $2$. Vậy $2$ trơ.
:::

Với các trường $K \subseteq L = K(a)$, cùng chứng minh đó vẫn đúng khi $\mathcal{O}_K$ thay cho $\mathbb{Z}$ và một nguyên tố $\mathfrak{p}$ thay cho $p$, nếu không nguyên tố nào trên $\mathfrak{p}$ chia hết dẫn tử của $\mathcal{O}_K[a]$ trong $\mathcal{O}_L$. Ta không cần tới dạng này.

## Các trường bậc hai

::: proposition prop:ramk-quadratic (Các nguyên tố trong một trường bậc hai) {lean="none: Mathlib không có phép tính biệt thức của một trường bậc hai và không có luật phân rã trong một trường như vậy"}
Cho $d \neq 0, 1$ không có ước chính phương, $K = \mathbb{Q}(\sqrt d)$ và $p$ là một số nguyên tố. Khi đó $p$ phân nhánh trong $K$ khi và chỉ khi $p$ chia hết $d_K$. Nếu $p$ không chia hết $d_K$ thì:

1. một $p$ lẻ phân rã hoàn toàn khi $d$ là một bình phương modulo $p$, và nó trơ khi $d$ không là một bình phương modulo $p$;
2. $p = 2$ phân rã hoàn toàn khi $d \equiv 1 \pmod 8$, và nó trơ khi $d \equiv 5 \pmod 8$.
:::

::: proof
Chỉ số của $\sqrt d$ là $1$ hoặc $2$ (@ex:nfld-quadratic). Với $p$ lẻ ta dùng $x^2 - d$ modulo $p$. Nó là $x^2$ khi $p \mid d$, còn nếu không thì nó có hai nghiệm khác nhau hoặc không có nghiệm nào. Một $p$ lẻ chia hết $d$ khi và chỉ khi nó chia hết $d_K$, số bằng $d$ hoặc $4d$. Với $p = 2$ và $d \equiv 2, 3 \pmod 4$, chỉ số của $\sqrt d$ là $1$, và $x^2 - d$ là $x^2$ hoặc $(x + 1)^2$ modulo $2$. Ở đây $2$ chia hết $d_K = 4d$. Với $d \equiv 1 \pmod 4$ ta dùng $\omega = (1 + \sqrt d)/2$ với đa thức $x^2 - x + (1 - d)/4$. Khi $d \equiv 1 \pmod 8$, đa thức này là $x(x + 1)$ modulo $2$. Khi $d \equiv 5 \pmod 8$, nó là $x^2 + x + 1$, một đa thức không có nghiệm trong $\mathbb{F}_2$. Ở đây $d_K = d$ là số lẻ.
:::

## Một trường bậc ba và một trường chia đường tròn

::: example ex:ramk-cbrt2 (Trường của căn bậc ba của 2)
Cho $\theta = \sqrt[3]{2}$ và $K = \mathbb{Q}(\theta)$, nên $\mathcal{O}_K = \mathbb{Z}[\theta]$ (@ex:nrmd-cube-root-10). Định lý áp dụng được cho mọi $p$.

- Modulo $5$, $x^3 - 2 \equiv (x + 2)(x^2 + 3x + 4)$, và nhân tử thứ hai không có nghiệm. Vậy $(5) = \mathfrak{p}\mathfrak{q}$ với $\mathfrak{p} = (5, \theta + 2)$ có chuẩn $5$ và $\mathfrak{q} = (5, \theta^2 + 3\theta + 4)$ có chuẩn $25$.
- Modulo $7$, các lập phương là $0, 1, 6$. Vậy $x^3 - 2$ không có nghiệm, và một đa thức bậc ba không có nghiệm thì bất khả quy. Do đó $7$ trơ, và $(7)$ có chuẩn $343$.
- Modulo $31$, số $2$ là một lập phương, vì $4^3 = 64 \equiv 2$. Các nghiệm là $4$, $7$ và $20$, nên $31$ phân rã hoàn toàn.
- Modulo $2$ đa thức là $x^3$, và modulo $3$ nó là $(x + 1)^3$. Vậy $2$ và $3$ phân nhánh hoàn toàn: $(2) = (\theta)^3$ và $(3) = (3, \theta + 1)^3$. Số $\theta + 1$ có chuẩn $3$, nên $(3) = (\theta + 1)^3$.

@fig:ramk-factors cho thấy ba số nguyên tố đầu tiên. Iđêan $\mathfrak{p}$ có một phần tử sinh, vì $\operatorname{N}(1 + \theta^2) = 1 + 4 = 5$ và chỉ có một iđêan có chuẩn $5$.
:::

::: figure fig:ramk-factors {fig=t2-ramk-factors width=0.95}
Bên trái: các nhân tử của $x^3 - 2$ modulo $5$, $7$ và $31$. Bên phải: các nguyên tố của $\mathbb{Z}[\sqrt[3]{2}]$ trên các số này. Một nhân tử bậc $f$ cho một nguyên tố có chuẩn $p^f$.
:::

::: example ex:ramk-zeta5 (Các căn bậc năm của đơn vị)
Cho $\zeta = \zeta_5$ và $K = \mathbb{Q}(\zeta)$, với $\mathcal{O}_K = \mathbb{Z}[\zeta]$ (@ex:nrmd-cyclotomic). Ta phân tích $\Phi_5(x) = x^4 + x^3 + x^2 + x + 1$.

- Modulo $2$, $3$ và $7$ nó bất khả quy, nên các số nguyên tố này trơ, với $f = 4$.
- Modulo $5$ nó là $(x - 1)^4$, vì $x^5 - 1 \equiv (x - 1)^5$. Vậy $5$ phân nhánh hoàn toàn, $(5) = (5, \zeta - 1)^4$.
- Modulo $11$ các nghiệm của nó là $3$, $4$, $5$ và $9$, các phần tử cấp $5$ trong $\mathbb{F}_{11}^\times$. Vậy $11$ phân rã hoàn toàn.
- Modulo $19$ nó là $(x^2 + 5x + 1)(x^2 + 15x + 1)$, nên có hai nguyên tố với $f = 2$.

Cấp của $p$ modulo $5$ là $4$ với $p = 2, 3, 7$, là $1$ với $p = 11$, và là $2$ với $p = 19$. Trong mọi trường hợp này nó bằng $f$. @sec:ramk-frobenius chứng minh rằng đây không phải là ngẫu nhiên.
:::

## Thuật toán

Chương trình cần một phép thử trước khi nó có thể tin vào các nhân tử, và mục tiếp theo chứng minh phép thử đó (@thm:ramk-criterion). Nó dùng đa thức $u(x)$ của @eq:ramk-remainder.

::: algorithm alg:ramk-factor (Các nguyên tố trên một số nguyên tố) {lean="none: Mathlib không có phép phân tích đa thức chạy được trên các số nguyên modulo p"}
Đầu vào: đa thức tối tiểu $f(x)$ của một số nguyên $a$ với $K = \mathbb{Q}(a)$, và một số nguyên tố $p$. Đầu ra: các cặp $h_i(x), e_i$ của @thm:ramk-kummer-dedekind, hoặc câu trả lời rằng $p$ chia hết chỉ số của $a$.

```go file=examples/T2/splitting/splitting.go region=factor
// Over returns the primes (p, H(a)) over p with their exponents E. The
// residue degree is the degree of H. It returns ok = false when p divides
// the index of a, and then the list says nothing.
func Over(f Poly, p int64) (list []Factor, ok bool) {
    list = Factorize(f, p)
    prod := Poly{1}
    for _, c := range list {
        for range c.E {
            prod = prod.Mul(c.H) // with integer coefficients
        }
    }
    u := f.Sub(prod)
    for i := range u {
        u[i] /= p // exact
    }
    for _, c := range list {
        if _, r := u.DivMod(c.H, p); c.E > 1 && len(r) == 0 {
            return nil, false
        }
    }
    return list, true
}
```
:::

Hàm `Factorize` lần lượt chia cho các đa thức monic bậc $1, 2, \dots$, và như vậy là đủ nhanh với $p$ nhỏ và bậc nhỏ. Với $p$ lớn, người ta dùng các lũy thừa của $x$ modulo $f(x)$, như trong A5, @alg:cgal-patterns.

::: check chk:ramk-kummer-dedekind
1. Trong các số nguyên tố $2, 3, 5, 7, 11$, những số nào phân rã hoàn toàn trong $\mathbb{Q}(\sqrt{-7})$, những số nào trơ và những số nào phân nhánh?
2. Chứng tỏ rằng $x^3 - 2 \equiv (x + 4)(x^2 + 7x + 5) \pmod{11}$, và cho biết các nguyên tố của $\mathbb{Q}(\sqrt[3]{2})$ trên $11$ cùng với chuẩn của chúng.
3. Dẫn tử của $\mathbb{Z}[2i]$ trong $\mathbb{Z}[i]$ là gì?
:::

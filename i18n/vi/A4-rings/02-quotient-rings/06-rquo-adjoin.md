---
title: Trường mới từ trường cũ
source: content/A4-rings/02-quotient-rings/06-rquo-adjoin.md
source_hash: "7b6c66d4"
translator: agent
reviewed_by: ""
---

Một đa thức trên một trường có thể không có nghiệm trong trường đó. Đa thức $x^2 + 1$ không có nghiệm thực, và $x^2 + x + 1$ không có nghiệm trong $\mathbb{F}_2$. Phép dựng thương tạo ra một trường lớn hơn trong đó đa thức có một nghiệm. Nghiệm đó là lớp của $x$. Mục này dựng các trường như vậy và tính toán trong chúng.

Trong suốt mục này, $F$ là một trường. Nhắc lại từ A2, Chương 5 rằng một đa thức $f \in F[x]$ bậc ít nhất 1 là [[irreducible-polynomial|bất khả quy]] nếu nó không phải là tích của hai đa thức có bậc nhỏ hơn.

## Thương nào của F[x] là trường

::: proposition prop:rquo-irreducible-maximal (Đa thức bất khả quy cho trường)
Cho $f \in F[x]$ có bậc $n \geq 1$. Các điều sau là tương đương:

1. $f$ bất khả quy;
2. $(f)$ là một iđêan tối đại của $F[x]$;
3. $F[x]/(f)$ là một trường;
4. $F[x]/(f)$ là một miền nguyên.
:::

::: proof
Phần 2 và phần 3 tương đương theo @thm:rquo-prime-maximal, và một trường là một miền nguyên.

Giả sử $f$ bất khả quy, và cho $g \notin (f)$. Một ước đơn khởi của $f$ là $1$ hoặc là một bội hằng của $f$, nên ước chung lớn nhất $d$ của $f$ và $g$ (@def:minp-gcd) là $1$ hoặc là $f$ chia cho hệ số cao nhất của nó. Trường hợp thứ hai không thể xảy ra, vì $f$ không chia hết $g$. Vậy $d = 1$, và theo @prop:minp-bezout có $s$ và $t$ trong $F[x]$ với
$$ sf + tg = 1 . $$
Trong $F[x]/(f)$ lớp của $sf$ bằng không, nên $\bar t \bar g = \bar 1$. Vậy mỗi lớp khác không đều có nghịch đảo, và $F[x]/(f)$ là một trường.

Giả sử $f$ không bất khả quy, chẳng hạn $f = gh$ với $g$ và $h$ có bậc từ 1 tới $n - 1$. Các lớp $\bar g$ và $\bar h$ khác không, vì $f$ không chia hết một đa thức khác không có bậc nhỏ hơn. Nhưng $\bar g \bar h = \bar f = \bar 0$. Vậy $F[x]/(f)$ không phải là một miền nguyên.
:::

::: lean prop:rquo-irreducible-maximal
:::

Chứng minh cũng là một phương pháp. Để nghịch đảo $\bar g$, chạy [[extended-euclidean-algorithm|thuật toán Euclid mở rộng]] trên $f$ và $g$, và đọc ra $t$.

## Phép dựng của Kronecker

::: theorem thm:rquo-adjoin-root (Một trường chứa một nghiệm)
Cho $f \in F[x]$ bất khả quy bậc $n$. Cho $K = F[x]/(f)$, và cho $\alpha = x + (f)$ là lớp của $x$. Khi đó:

1. $K$ là một trường;
2. ánh xạ $F \to K$, $a \mapsto a + (f)$, là một đồng cấu vành đơn ánh, nên $K$ chứa một bản sao của $F$;
3. $f(\alpha) = 0$ trong $K$;
4. các phần tử $1, \alpha, \dots, \alpha^{n-1}$ tạo thành một cơ sở của $K$ trên $F$, nên $[K : F] = n$.
:::

::: proof
1. Đây là @prop:rquo-irreducible-maximal.
2. Ánh xạ này là phép nhúng $F \to F[x]$ theo sau bởi ánh xạ thương, nên nó là một đồng cấu vành. Nguồn của nó là một trường và $K$ không phải là vành không, nên nó là đơn ánh theo @prop:rng-hom-from-field.
3. Ánh xạ thương $\pi$ là một đồng cấu vành, nên $f(\pi(x)) = \pi(f(x))$. Tức là $f(\alpha) = \overline{f} = \bar 0$.
4. Đây là @prop:quo-polys-mod-p: các lớp của $1, x, \dots, x^{n-1}$ tạo thành một cơ sở của $F[x]/(f)$.
:::

::: lean thm:rquo-adjoin-root
:::

Ta đồng nhất $F$ với bản sao của nó trong $K$, và viết $K = F(\alpha)$. Lớp $\alpha$ là một **nghiệm ghép thêm** của $f$. Mỗi phần tử của $K$ bằng $a_0 + a_1\alpha + \cdots + a_{n-1}\alpha^{n-1}$ với đúng một cách chọn các $a_i$ trong $F$. Để nhân hai phần tử, nhân chúng như các đa thức theo $\alpha$ rồi rút gọn bằng quy tắc $f(\alpha) = 0$. Số $n$ là [[extension-degree|bậc]] của $K$ trên $F$.

::: corollary cor:rquo-root-exists (Mọi đa thức đều có nghiệm ở đâu đó)
Cho $g \in F[x]$ có bậc ít nhất 1. Khi đó có một trường $K$ chứa $F$ trong đó $g$ có một nghiệm.
:::

::: proof
Một nhân tử bất khả quy $f$ của $g$ tồn tại: lấy một nhân tử của $g$ có bậc nhỏ nhất $\geq 1$. Khi đó $f$ có một nghiệm $\alpha$ trong $K = F[x]/(f)$ theo @thm:rquo-adjoin-root, và $g(\alpha) = 0$ vì $f$ chia hết $g$.
:::

::: lean cor:rquo-root-exists
:::

Lặp lại hệ quả, mỗi lần một nghiệm, và $g$ tách thành các nhân tử tuyến tính trên một trường đủ lớn. A5 bắt đầu từ điểm này.

::: example ex:rquo-q-sqrt2 (Trường $\mathbb{Q}(\sqrt 2)$)
Đa thức $x^2 - 2$ không có nghiệm hữu tỉ, và một đa thức bậc 2 không có nghiệm thì bất khả quy. Vậy $K = \mathbb{Q}[x]/(x^2 - 2)$ là một trường với cơ sở $1, \alpha$ và quy tắc $\alpha^2 = 2$. Phép lấy giá trị tại $\sqrt 2$ ánh xạ $\mathbb{Q}[x]$ vào $\mathbb{R}$. Hạt nhân của nó chứa iđêan tối đại $(x^2 - 2)$ và không phải là toàn bộ $\mathbb{Q}[x]$, nên hạt nhân là $(x^2 - 2)$. Vậy
$$ \mathbb{Q}[x]/(x^2 - 2) \cong \mathbb{Q}(\sqrt 2) = \{a + b\sqrt 2 : a, b \in \mathbb{Q}\} . $$
Để nghịch đảo $1 + \alpha$, chia: $x^2 - 2 = (x + 1)(x - 1) - 1$. Vậy $1 = (x + 1)(x - 1) - (x^2 - 2)$, và $(1 + \alpha)^{-1} = \alpha - 1$.
:::

## Trường hữu hạn

Với $F = \mathbb{F}_p$ và $f$ bất khả quy bậc $n$, trường $\mathbb{F}_p[x]/(f)$ có $p^n$ phần tử, mỗi phần tử ứng với một cách chọn $n$ hệ số $a_0, \dots, a_{n-1}$. Một đa thức bậc 2 hoặc 3 trên một trường là bất khả quy khi và chỉ khi nó không có nghiệm, vì một phân tích sẽ có một nhân tử bậc 1. Trên $\mathbb{F}_p$ ta thử lần lượt $p$ phần tử.

::: example ex:rquo-f4 (Một trường có bốn phần tử)
Đa thức $x^2 + x + 1$ trên $\mathbb{F}_2$ nhận giá trị 1 tại cả 0 và 1, nên nó bất khả quy. Trường $\mathbb{F}_4 = \mathbb{F}_2[x]/(x^2 + x + 1)$ có bốn phần tử $0$, $1$, $\alpha$ và $\alpha + 1$, với quy tắc $\alpha^2 = \alpha + 1$, vì $-1 = 1$ trong $\mathbb{F}_2$. Chẳng hạn,
$$ \alpha(\alpha + 1) = \alpha^2 + \alpha = 2\alpha + 1 = 1, \qquad (\alpha + 1)^2 = \alpha^2 + 2\alpha + 1 = \alpha . $$
@fig:rquo-f4-table cho cả hai bảng. Vành $\mathbb{Z}/4$ cũng có bốn phần tử, nhưng nó không phải là một trường, vì $\bar 2 \cdot \bar 2 = \bar 0$. Trong $\mathbb{F}_4$ ta có $1 + 1 = 0$, nên nhóm cộng của nó là $\mathbb{Z}/2 \times \mathbb{Z}/2$, không phải $\mathbb{Z}/4$.
:::

::: figure fig:rquo-f4-table {fig=a4-rquo-f4-table width=0.9}
Các bảng của $\mathbb{F}_4 = \mathbb{F}_2[x]/(x^2 + x + 1)$, với $\alpha$ là lớp của $x$. Bên trái: phép cộng. Mỗi phần tử là phần tử đối của chính nó, nên đường chéo là $0$. Bên phải: phép nhân. Mỗi hàng khác không chứa mỗi phần tử khác không đúng một lần, nên mỗi phần tử khác không có nghịch đảo.
:::

::: example ex:rquo-f8 (Một trường có tám phần tử)
Đa thức $x^3 + x + 1$ trên $\mathbb{F}_2$ có giá trị 1 tại 0 và tại 1, và nó có bậc 3, nên nó bất khả quy. Trong $\mathbb{F}_8 = \mathbb{F}_2[x]/(x^3 + x + 1)$ quy tắc là $\alpha^3 = \alpha + 1$. Các lũy thừa của $\alpha$ là
$$ 1, \ \alpha, \ \alpha^2, \ \alpha^3 = \alpha + 1, \ \alpha^4 = \alpha^2 + \alpha, \ \alpha^5 = \alpha^2 + \alpha + 1, \ \alpha^6 = \alpha^2 + 1, $$
và $\alpha^7 = \alpha^3 + \alpha = 1$. Bảy lũy thừa này là bảy phần tử khác không. Vậy nhóm các phần tử khả nghịch của $\mathbb{F}_8$ là nhóm xyclic cấp 7, sinh bởi $\alpha$, và các tích trở nên dễ tính: $\alpha^i \alpha^j = \alpha^{i + j}$ với $i + j$ lấy modulo 7. Chẳng hạn, $(\alpha^2 + 1)^{-1} = \alpha^{-6} = \alpha$, và thật vậy $\alpha(\alpha^2 + 1) = \alpha^3 + \alpha = 1$.
:::

::: example ex:rquo-f9 (Một trường có chín phần tử)
Trên $\mathbb{F}_3$, đa thức $x^2 + 1$ nhận các giá trị $1$, $2$, $2$ tại $0$, $1$, $2$. Vậy nó bất khả quy, và $\mathbb{F}_9 = \mathbb{F}_3[x]/(x^2 + 1)$ là một trường với quy tắc $\alpha^2 = -1 = 2$. Ở đây $\alpha$ có cấp 4, nên các lũy thừa của nó bỏ sót bốn trong tám phần tử khác không. Phần tử $\beta = 1 + \alpha$ tốt hơn:
$$ \beta^2 = 1 + 2\alpha + \alpha^2 = 2\alpha, \qquad \beta^4 = (2\alpha)^2 = 4\alpha^2 = -4 = 2, \qquad \beta^8 = 4 = 1 . $$
Vậy $\beta$ có cấp 8, và các lũy thừa của nó là mọi phần tử khác không (@fig:rquo-f9-cycle). Theo @ex:rquo-two-steps, $\mathbb{Z}[i]/(3) \cong \mathbb{F}_9$. Vậy $(3)$ là một iđêan tối đại của $\mathbb{Z}[i]$.
:::

::: figure fig:rquo-f9-cycle {fig=a4-rquo-f9-cycle width=0.75}
Tám phần tử khác không của $\mathbb{F}_9 = \mathbb{F}_3[x]/(x^2 + 1)$ trên một đường tròn, dưới dạng các lũy thừa $\beta^k$ của $\beta = 1 + \alpha$. Mỗi mũi tên là phép nhân với $\beta$. Các lũy thừa chẵn, $1$, $2\alpha$, $2$ và $\alpha$, là các bình phương.
:::

Trên $\mathbb{F}_5$, $x^2 + 1 = (x - 2)(x + 2)$, nên $\mathbb{Z}[i]/(5)$ không phải là một trường: ở đó $(2 + i)(2 - i) = 0$. Một trường có 25 phần tử đến từ $x^2 + 2$, đa thức không có nghiệm trong $\mathbb{F}_5$.

::: example ex:rquo-f2-not-field (Một thương có ước của không)
Trên $\mathbb{F}_2$, $x^2 + 1 = (x + 1)^2$, vì $2x = 0$. Trong $\mathbb{F}_2[x]/(x^2 + 1)$ lớp $\alpha + 1$ khác không, nhưng $(\alpha + 1)^2 = 0$. Vậy nó là một [[nilpotent-element|phần tử lũy linh]], và thương không phải là một miền nguyên.
:::

## Tính toán trong thương

Gói Go `examples/A4/fpoly` tính toán trong $\mathbb{F}_p[x]$ và trong các thương của nó. Một đa thức là một slice các hệ số modulo $p$, với hệ số tự do đứng đầu. Mỗi phép toán trong $\mathbb{F}_p[x]/(f)$ rút gọn kết quả của nó bằng phép chia có dư.

::: algorithm alg:rquo-divmod (Phép chia có dư trên một trường nguyên tố)
1. đặt $m = \deg g$ và cho $u$ là nghịch đảo modulo $p$ của hệ số cao nhất của $g$
2. đặt $q = 0$ và $r = f$
3. khi $\deg r \geq m$
4. | đặt $k = \deg r - m$ và $a = u \cdot (\text{hệ số cao nhất của } r)$
5. | cộng $a x^k$ vào $q$, và thay $r$ bằng $r - a x^k g$
6. trả về $q$ và $r$
:::

```go file=examples/A4/fpoly/fpoly.go region=divmod
for r.Deg() >= m {
    k := r.Deg() - m      // the degree of the next term of q
    a := r.Lead() * u % p // its coefficient
    qc[k] = a
    for j, b := range g.C { // r = r - a x^k g
        r.C[j+k] = mod(r.C[j+k]-a*b, p)
    }
    r.C = trim(r.C) // the term of degree k + m is now 0
}
```

Mỗi lượt của vòng lặp xóa số hạng cao nhất của $r$, nên $\deg r$ giảm và vòng lặp kết thúc. Cuối cùng $f = qg + r$ với $\deg r < m$. Chẳng hạn, trên $\mathbb{F}_3$ thuật toán cho
$$ x^4 + 1 = (x^2 + 2)(x^2 + 1) + 2 . $$
Vậy trong $\mathbb{F}_9$ ta có $\alpha^4 + 1 = 2$, phù hợp với $\alpha^4 = 1$.

::: algorithm alg:rquo-quotient-field (Nghịch đảo trong $\mathbb{F}_p[x]/(f)$)
1. chạy thuật toán Euclid mở rộng trên $a$ và $f$, để được $d$, $s$ và $t$ với $sa + tf = d$ và $d$ đơn khởi
2. nếu $\deg d \geq 1$
3. | trả về “không có nghịch đảo”: $d$ là một nhân tử chung của $a$ và $f$
4. trả về số dư của $s$ khi chia cho $f$
:::

```go file=examples/A4/fpoly/quotient.go region=inverse
d, s, _ := ExtGCD(a, q.F) // s a + t f = d
if d.Deg() != 0 {
    return Poly{}, false // d is a factor of f of degree at least 1
}
return q.Reduce(s), true // d = 1, so s a = 1 modulo f
```

Nếu $d$ có bậc ít nhất 1 thì $a$ và $f / d$ có bậc nhỏ hơn $\deg f$, và $a \cdot (f/d)$ là một bội của $f$. Vậy $\bar a$ là một ước của không. Kiểu `Quotient` cũng dựng các bảng, tìm cấp của một phần tử, và kiểm tra xem thương có phải là một trường không.

Các phép thử của gói kiểm tra rằng các thương cho $\mathbb{F}_4$, $\mathbb{F}_8$, $\mathbb{F}_9$ và $\mathbb{F}_{25}$ là các trường, và $\mathbb{F}_2[x]/(x^2 + 1)$ có một ước của không. Chúng cũng kiểm tra @prop:rquo-irreducible-maximal với mọi $f$ đơn khởi bậc nhiều nhất 3 trên $\mathbb{F}_2$, $\mathbb{F}_3$ và $\mathbb{F}_5$.

::: check chk:rquo-adjoin
1. $x^2 + 1$ có bất khả quy trên $\mathbb{F}_7$ không? $\mathbb{Z}[i]/(7)$ có phải là một trường không?
2. Trong $\mathbb{F}_8$ của @ex:rquo-f8, tính $(\alpha + 1)(\alpha^2 + \alpha)$ bằng bảng các lũy thừa.
3. Trong $\mathbb{Q}(\sqrt 2)$, tìm nghịch đảo của $3 + \sqrt 2$.
4. $\mathbb{F}_3[x]/(x^3 + 2x + 1)$ có bao nhiêu phần tử, nếu nó là một trường?
:::

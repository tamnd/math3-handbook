---
title: Sự tồn tại và tính duy nhất
source: content/A5-galois-theory/05-finite-fields/02-ffld-exist.md
source_hash: "d299889f"
translator: agent
reviewed_by: ""
---

Các trường của @sec:ffld-order phụ thuộc vào việc chọn một đa thức bất khả quy. Mục này chứng tỏ rằng lựa chọn đó không quan trọng. Mọi trường có $q$ phần tử đều là trường phân rã của cùng một đa thức $x^q - x$ trên $\mathbb{F}_p$.

## Mọi phần tử là nghiệm của x^q − x

::: proposition prop:ffld-roots-xq (Các phần tử của một trường hữu hạn là các nghiệm của x^q − x)
Cho $F$ là một trường hữu hạn có $q$ phần tử. Khi đó $a^q = a$ với mọi $a \in F$, và
$$ x^q - x = \prod_{a \in F} (x - a) \quad \text{trong } F[x] . $$
:::

::: proof
Nhóm $F^\times$ có cấp $q - 1$. Theo định lý Lagrange, cấp của mỗi $a \in F^\times$ chia hết $q - 1$, nên $a^{q-1} = 1$ và $a^q = a$. Ngoài ra $0^q = 0$. Vậy mỗi phần tử trong $q$ phần tử của $F$ là một nghiệm của $x^q - x$, và $x - a$ chia hết nó với mỗi $a$. Các nhân tử này phân biệt và monic, nên tích của chúng chia hết $x^q - x$. Cả hai vế đều monic bậc $q$, nên chúng bằng nhau.
:::

::: lean prop:ffld-roots-xq
:::

Với $F = \mathbb{F}_p$, mệnh đề này là định lý Fermat nhỏ, $a^p = a$ (@cor:idom-fermat). Với $\mathbb{F}_4$ của @ex:ffld-f4, nó nói rằng $x^4 - x = x(x + 1)(x + \alpha)(x + \alpha + 1)$, điều bạn có thể kiểm tra bằng cách nhân ra.

## Sự tồn tại

::: theorem thm:ffld-existence (Một trường có p^n phần tử tồn tại)
Cho $p$ là một số nguyên tố, $n \geq 1$ và $q = p^n$. Cho $L$ là một trường phân rã của $x^q - x$ trên $\mathbb{F}_p$. Khi đó các nghiệm của $x^q - x$ trong $L$ phân biệt và tạo thành một trường con, và trường con này là $L$. Vậy $L$ là một trường có đúng $q$ phần tử.
:::

::: proof
Đặt $f = x^q - x$. Đạo hàm hình thức của nó là $f' = qx^{q-1} - 1 = -1$, vì $q = 0$ trong $\mathbb{F}_p$. Vậy $\gcd(f, f') = 1$, và $f$ có $q$ nghiệm phân biệt trong $L$ theo @thm:sepn-multiple-root. Gọi $R$ là tập các nghiệm này.

$R$ là một trường con của $L$. Ánh xạ $\psi(a) = a^q$ là ánh xạ Frobenius $a \mapsto a^p$ của A4 áp dụng $n$ lần, nên nó là một đồng cấu vành theo @prop:idom-frobenius-hom. Tập $R$ là tập các $a$ với $\psi(a) = a$. Nếu $a, b \in R$ thì $\psi(a \pm b) = a \pm b$ và $\psi(ab) = ab$. Nếu $a \neq 0$ thì $\psi(a^{-1}) = \psi(a)^{-1} = a^{-1}$. Ngoài ra $0, 1 \in R$.

Vậy $R$ là một trường chứa $\mathbb{F}_p$, và $f$ phân rã trên $R$. Một trường phân rã được sinh bởi các nghiệm, nên $L = R$, và $L$ có $q$ phần tử.
:::

::: lean thm:ffld-existence
:::

Chứng minh đã tìm ra trường mà không cần chọn một đa thức bất khả quy bậc $n$. Cái giá phải trả là các phần tử không được cho bằng tọa độ. Để tính toán, ta vẫn chọn một $f$ bất khả quy bậc $n$ và làm việc trong $\mathbb{F}_p[x]/(f)$.

## Tính duy nhất

::: theorem thm:ffld-uniqueness (Các trường có cùng số phần tử thì đẳng cấu)
Cho $F$ và $F'$ là các trường hữu hạn có cùng số phần tử $q$. Khi đó $F \cong F'$.
:::

::: proof
Cả hai trường đều có đặc số $p$, với $q = p^n$, và cả hai đều chứa trường nguyên tố $\mathbb{F}_p$. Theo @prop:ffld-roots-xq, $x^q - x$ phân rã trên $F$, và các nghiệm của nó là toàn bộ $F$. Vậy $F$ được sinh trên $\mathbb{F}_p$ bởi các nghiệm, và $F$ là một trường phân rã của $x^q - x$ trên $\mathbb{F}_p$. Điều tương tự đúng với $F'$. Hai trường phân rã của cùng một đa thức trên $\mathbb{F}_p$ thì đẳng cấu (@cor:splf-unique-over-k).
:::

::: lean thm:ffld-uniqueness
:::

Vậy ta có thể nói về trường có $q$ phần tử, và viết $\mathbb{F}_q$. Các sách cũ viết $\mathrm{GF}(q)$, theo tên trường Galois (Galois field). Đẳng cấu không duy nhất. Chẳng hạn, $\mathbb{F}_4$ có tự đẳng cấu $\alpha \mapsto \alpha + 1$, và @sec:ffld-frobenius tìm mọi tự đẳng cấu.

::: example ex:ffld-f9-two-ways (Hai mô tả của trường có chín phần tử)
Trong @ex:ffld-f9, $\mathbb{F}_3[x]/(x^2 + 1)$ và $\mathbb{F}_3[x]/(x^2 + x + 2)$ đều có chín phần tử, nên chúng đẳng cấu theo @thm:ffld-uniqueness. Chứng minh của @thm:splf-uniqueness dựng một đẳng cấu bằng cách gửi lớp của $x$ trong trường thứ hai tới một nghiệm của $x^2 + x + 2$ trong trường thứ nhất. Nghiệm $1 + i$ cho ánh xạ $a + bx \mapsto a + b(1 + i)$, và nghiệm còn lại cho một đẳng cấu thứ hai. Nghiệm còn lại là $1 + 2i$, vì tổng hai nghiệm bằng $-1 = 2$.
:::

@fig:ffld-xq-factor nhìn trước. Vì $\mathbb{F}_{16}$ là tập các nghiệm của $x^{16} - x$, mọi phần tử có một đa thức tối tiểu chia hết $x^{16} - x$. Nhóm các phần tử theo đa thức tối tiểu sẽ phân tích $x^{16} - x$ trên $\mathbb{F}_2$.

::: figure fig:ffld-xq-factor {fig=a5-ffld-xq-factor width=0.95}
Mười sáu nghiệm của $x^{16} - x$ trên $\mathbb{F}_2$, được nhóm theo các đa thức tối tiểu của chúng: hai đa thức bậc 1, một đa thức bậc 2 và ba đa thức bậc 4, với $2 + 2 + 12 = 16$. Các phần tử của $\mathbb{F}_{16}$ là các nghiệm, và @sec:ffld-irreducible chứng minh rằng cách nhóm này là một phân tích thành mọi đa thức bất khả quy bậc 1, 2 và 4.
:::

::: check chk:ffld-exist
1. Kiểm tra đẳng thức $x^4 - x = x(x + 1)(x + \alpha)(x + \alpha + 1)$ trong $\mathbb{F}_4[x]$.
2. Vì sao $x^q - x$ tách được trên $\mathbb{F}_p$, còn $x^q - 1$ thì không?
3. Dùng @prop:ffld-roots-xq để chứng tỏ rằng một trường có 8 phần tử không có trường con nào có 4 phần tử.
:::

---
title: Ánh xạ Frobenius
source: content/A4-rings/03-domains-fractions/04-idom-frobenius.md
source_hash: "287506cc"
translator: agent
reviewed_by: ""
---

Trong $\mathbb{Z}$, $(a + b)^2 = a^2 + 2ab + b^2$, và số hạng ở giữa thật phiền. Trong một vành có đặc số $2$ nó bằng $0$, nên $(a + b)^2 = a^2 + b^2$. Điều tương tự xảy ra với mọi số nguyên tố $p$: ở đặc số $p$, lũy thừa bậc $p$ bảo toàn tổng. Mục này nghiên cứu ánh xạ $x \mapsto x^p$ và thu được định lý Fermat nhỏ như một hệ quả.

## Các hệ số nhị thức modulo p

Định lý nhị thức của tập sách đi kèm (@thm:binomial-theorem) đúng trong mọi vành giao hoán $R$, với cùng chứng minh bằng quy nạp:
$$ (a + b)^n = \sum_{k=0}^{n} \binom{n}{k} a^k b^{n-k} , $$
trong đó [[binomial-coefficient|hệ số nhị thức]] nguyên $\binom{n}{k}$ tác động như bội $\binom{n}{k} \cdot 1$ của $1$. Chứng minh dùng $ab = ba$ để gom các số hạng. Trong $M_2(\mathbb{R})$ công thức sai với $n = 2$.

::: lemma lem:idom-binomial-mod-p (Các hệ số ở giữa)
Cho $p$ là một số nguyên tố và $0 < k < p$. Khi đó $p$ chia hết $\binom{p}{k}$.
:::

::: proof
Ta có $p! = \binom{p}{k} \, k! \, (p - k)!$. Số nguyên tố $p$ chia hết vế trái. Nó không chia hết $k!$ hay $(p - k)!$, là tích của các số nhỏ hơn $p$, theo bổ đề Euclid (@thm:euclid-lemma). Vậy, lại theo bổ đề Euclid, $p$ chia hết $\binom{p}{k}$.
:::

::: lean lem:idom-binomial-mod-p
:::

Với $p = 5$ các hệ số là $1, 5, 10, 10, 5, 1$, và bốn hệ số ở giữa là bội của $5$. Với $n = 4$, không phải số nguyên tố, chúng là $1, 4, 6, 4, 1$, và $6$ không phải là bội của $4$.

## Ánh xạ Frobenius

Cho $R$ là một vành giao hoán có đặc số nguyên tố $p$. Khi đó $\binom{p}{k} \cdot a = 0$ với $0 < k < p$, nên mọi số hạng ở giữa của định lý nhị thức đều triệt tiêu:
$$ (a + b)^p = a^p + b^p . $$ {#eq:idom-freshman}
Ngoài ra $(ab)^p = a^p b^p$, vì $R$ giao hoán, và $1^p = 1$.

::: definition def:idom-frobenius (Ánh xạ Frobenius)
Cho $R$ là một vành giao hoán có đặc số nguyên tố $p$. **Ánh xạ Frobenius** của $R$ là ánh xạ $\operatorname{Fr} : R \to R$ với $\operatorname{Fr}(x) = x^p$.
:::

::: lean def:idom-frobenius
:::

::: proposition prop:idom-frobenius-hom (Ánh xạ Frobenius là một đồng cấu)
Cho $R$ là một vành giao hoán có đặc số nguyên tố $p$.

1. $\operatorname{Fr}$ là một đồng cấu vành từ $R$ vào $R$.
2. Nếu $R$ là một miền nguyên thì $\operatorname{Fr}$ là đơn ánh.
3. Nếu $R$ là một trường hữu hạn thì $\operatorname{Fr}$ là một đẳng cấu từ $R$ lên $R$, một [[automorphism|tự đẳng cấu]] của $R$.
:::

::: proof
1. Đây là @eq:idom-freshman cùng với $(ab)^p = a^p b^p$ và $1^p = 1$.
2. Hạt nhân của $\operatorname{Fr}$ là tập các $x$ với $x^p = 0$. Trong một miền nguyên, $x^p = 0$ cho $x = 0$, bằng quy nạp theo số mũ. Một đồng cấu có hạt nhân $0$ là đơn ánh.
3. Một trường là một miền nguyên, nên $\operatorname{Fr}$ là đơn ánh theo phần 2. Một đơn ánh từ một tập hữu hạn vào chính nó là toàn ánh.
:::

::: lean prop:idom-frobenius-hom
:::

Bằng quy nạp, $(a + b)^{p^k} = a^{p^k} + b^{p^k}$ với mọi $k \geq 1$: ánh xạ $x \mapsto x^{p^k}$ là lũy thừa $\operatorname{Fr}^k$ của $\operatorname{Fr}$. Ngoài ra $(a - b)^p = a^p - b^p$, vì $\operatorname{Fr}$ bảo toàn hiệu. Ở đặc số $0$ không có quy tắc như vậy: trong $\mathbb{Z}$, $(1 + 1)^2 = 4 \neq 2$.

## Định lý Fermat nhỏ

Trên $\mathbb{F}_p$ ánh xạ Frobenius là ánh xạ đồng nhất. Đây là định lý Fermat nhỏ.

::: corollary cor:idom-fermat (Định lý Fermat nhỏ)
Cho $p$ là một số nguyên tố. Khi đó $a^p = a$ với mọi $a$ trong $\mathbb{F}_p$. Vậy $a^p \equiv a \pmod p$ với mọi số nguyên $a$.
:::

::: proof
Ánh xạ Frobenius của $\mathbb{F}_p$ là một đồng cấu, nên nó giữ cố định $1$ và bảo toàn tổng. Vậy với $m \geq 0$, $\operatorname{Fr}(m \cdot 1) = \operatorname{Fr}(1 + \dots + 1) = \operatorname{Fr}(1) + \dots + \operatorname{Fr}(1) = m \cdot 1$. Mọi phần tử của $\mathbb{F}_p$ đều là một bội $m \cdot 1$ như vậy.
:::

::: lean cor:idom-fermat
:::

Viết thành một phép quy nạp theo $a$, chứng minh nói rằng $(a + 1)^p = a^p + 1 = a + 1$. Tập sách đi kèm đã chứng minh cùng định lý này dưới dạng $a^{p-1} \equiv 1$ với $p \nmid a$ (@thm:fermat-little), bằng một hoán vị của các lớp khác không. Hai dạng là như nhau: nhân với $a$, hoặc giản ước $a$ trong miền nguyên $\mathbb{F}_p$. Vậy [[fermat-little-theorem|định lý Fermat nhỏ]] là một sự kiện về ánh xạ Frobenius, và @exr:idom-gauss-fermat cho phiên bản của Gauss cho chứng minh ở trên.

Trong một trường $F$ có đặc số $p$, các phần tử mà $\operatorname{Fr}$ giữ cố định là các nghiệm của $x^p - x$. $p$ phần tử của trường nguyên tố $\mathbb{F}_p$ là nghiệm theo @cor:idom-fermat. Theo @prop:idom-roots không có nghiệm nào khác. Vậy các phần tử của $F$ mà ánh xạ Frobenius giữ cố định tạo thành đúng trường nguyên tố.

::: example ex:idom-frobenius-f9 (Ánh xạ Frobenius của $\mathbb{F}_9$)
Cho $\mathbb{F}_9 = \mathbb{F}_3[x]/(x^2 + 1)$ như trong @ex:rquo-f9, với $\alpha^2 = -1$. Khi đó $\alpha^3 = \alpha^2 \alpha = -\alpha$, và với $a$, $b$ trong $\mathbb{F}_3$,
$$ \operatorname{Fr}(a + b\alpha) = a^3 + b^3 \alpha^3 = a - b\alpha , $$
theo @eq:idom-freshman và @cor:idom-fermat. Vậy $\operatorname{Fr}$ giữ cố định $0$, $1$ và $2$, và nó hoán đổi $\alpha$ với $2\alpha$, $1 + \alpha$ với $1 + 2\alpha$, và $2 + \alpha$ với $2 + 2\alpha$ (@fig:idom-frobenius). Nó là một hoán vị, như @prop:idom-frobenius-hom khẳng định, và $\operatorname{Fr}^2$ là ánh xạ đồng nhất. Với $\beta = 1 + \alpha$, $\beta^3 = 1 - \alpha = 1 + 2\alpha$. Thật vậy, $\beta^3 = \beta \cdot \beta^2 = (1 + \alpha) \cdot 2\alpha = 2\alpha + 2\alpha^2 = 1 + 2\alpha$.
:::

::: figure fig:idom-frobenius {fig=a4-idom-frobenius width=0.6}
Chín phần tử $a + b\alpha$ của $\mathbb{F}_9$, với $a$ chỉ cột và $b$ chỉ hàng. Ánh xạ Frobenius $x \mapsto x^3$ giữ cố định hàng thấp nhất được tô màu, là trường nguyên tố $\mathbb{F}_3$. Nó hoán đổi hai hàng trên, như các mũi tên hai chiều cho thấy.
:::

Ánh xạ Frobenius giống phép liên hợp phức. Ở đây cả hai đều là các tự đẳng cấu cấp $2$: $\mathbb{F}_9$ thu được từ $\mathbb{F}_3$, như $\mathbb{C}$ thu được từ $\mathbb{R}$, bằng một căn bậc hai của $-1$. Cả hai giữ cố định trường nhỏ hơn và đổi dấu căn.

::: pitfall pit:idom-frobenius-not-onto (Ánh xạ Frobenius không nhất thiết là toàn ánh)
Với một miền nguyên vô hạn có đặc số $p$, ánh xạ Frobenius có thể bỏ sót phần tử. Trong $\mathbb{F}_p[x]$, @cor:idom-fermat cho
$$ \operatorname{Fr}(a_0 + a_1 x + \dots + a_n x^n) = a_0 + a_1 x^p + \dots + a_n x^{np} . $$
Vậy ảnh của $\operatorname{Fr}$ là tập các đa thức theo $x^p$, và $x$ không thuộc ảnh đó. @exr:idom-frobenius-onto chỉ ra rằng điều tương tự xảy ra trong trường $\mathbb{F}_p(x)$ của @sec:idom-fractions.
:::

::: check chk:idom-frobenius
1. Khai triển $(a + b)^3$ trong một vành giao hoán có đặc số $3$, và $(a + b)^4$ trong một vành có đặc số $2$.
2. Tính $3^{13}$ modulo $13$ và $2^{100}$ modulo $7$ mà không dùng máy tính.
3. Trong $\mathbb{F}_9$ của @ex:idom-frobenius-f9, tìm $\operatorname{Fr}(2 + \alpha)$ và $(1 + \alpha)^9$.
4. Trong $\mathbb{Z}/6$, ánh xạ $x \mapsto x^2$ có phải là một đồng cấu vành không? Còn $x \mapsto x^3$?
:::

---
title: "Các số nguyên tố phân rã như thế nào"
source: content/T2-algebraic-number-theory/09-cyclotomic-fields/03-cyfd-splitting.md
source_hash: "c9b6936e"
translator: agent
reviewed_by: ""
---

Với một số nguyên tố $p$ không chia hết $n$, ta biết sự phân rã từ @thm:ramk-cyclotomic. Bậc thặng dư là cấp của $p$ modulo $n$. Trong mục này, ta thêm các số nguyên tố chia hết $n$, rồi xét các trường con.

## Mọi số nguyên tố

::: proposition prop:cyfd-splitting (Sự phân rã trong một trường chia đường tròn)
Cho $p$ là một số nguyên tố, và cho $n = p^a m$ với $a \geq 0$ và $p \nmid m$. Cho $f$ là cấp của $p$ modulo $m$, và cho $g = \varphi(m)/f$. Khi đó trong $\mathbb{Q}(\zeta_n)$
$$ (p) = (\mathfrak{P}_1 \cdots \mathfrak{P}_g)^e \quad \text{với} \quad e = \varphi(p^a) , $$
và mọi $\mathfrak{P}_i$ khác nhau với bậc thặng dư $f$.
:::

::: proof
Trường $L = \mathbb{Q}(\zeta_n)$ là mở rộng Galois của $\mathbb{Q}$, nên mọi nguyên tố trên $p$ có cùng $e$ và cùng $f$. Ta gọi chúng là $e_L$ và $f_L$, và $g_L$ là số các nguyên tố đó, nên $e_L f_L g_L = \varphi(n) = \varphi(p^a)\varphi(m)$. Trường này chứa $\mathbb{Q}(\zeta_{p^a})$, trong đó $p$ có chỉ số phân nhánh $\varphi(p^a)$ theo @lem:cyfd-lambda (với $p^a \leq 2$ thì chỉ số này là $1$). Nó cũng chứa $\mathbb{Q}(\zeta_m)$, trong đó $p$ có bậc thặng dư $f$ và $g$ nguyên tố theo @thm:ramk-cyclotomic. Các số $e$ và $f$ có tính nhân trong các tháp (@eq:ramk-tower-ef), và trên mỗi nguyên tố của trường nhỏ có một nguyên tố của trường lớn. Do đó $e_L \geq \varphi(p^a)$, $f_L \geq f$ và $g_L \geq g$. Tích của ba cận dưới là $\varphi(p^a)fg = \varphi(n)$. Vậy cả ba là đẳng thức.
:::

::: lean prop:cyfd-splitting
:::

::: example ex:cyfd-splitting (Các số nguyên tố chia hết $n$)
- Trong $\mathbb{Q}(\zeta_{12})$, số nguyên tố $2$ có $n = 2^2 \cdot 3$. Vậy $e = \varphi(4) = 2$, và $f = 2$ là cấp của $2$ modulo $3$, và $g = 1$. Số nguyên tố $3$ có $e = \varphi(3) = 2$, $f = 2$ và $g = 1$. Số nguyên tố $5$ không phân nhánh với $f = 2$ và $g = 2$, vì $5^2 = 25 \equiv 1 \pmod{12}$.
- Trong $\mathbb{Q}(\zeta_{15})$, với $p = 3$ ta có các giá trị $e = 2$, $f = 4$, $g = 1$, và với $p = 5$ các giá trị $e = 4$, $f = 2$, $g = 1$.
- Trong $\mathbb{Q}(\zeta_{28})$, số nguyên tố $2$ có $e = 2$. Cấp của $2$ modulo $7$ là $3$, nên $f = 3$ và $g = 2$.
:::

@fig:cyfd-splitting cho thấy các số nguyên tố dưới $50$ với ba trường. Với $n = 23$, ta thấy có ít giá trị có thể của $f$, vì cấp là một ước của $22$.

::: figure fig:cyfd-splitting {fig=t2-cyfd-splitting width=0.95}
Các số nguyên tố $p$ dưới $50$ trong $\mathbb{Q}(\zeta_n)$ với $n = 5$, $7$ và $23$. Số trong ô là bậc thặng dư $f$. Một ô tô đậm là một số nguyên tố phân rã hoàn toàn, và chữ $R$ là số nguyên tố phân nhánh.
:::

::: corollary cor:cyfd-norms (Chuẩn của các nguyên tố)
Cho $\mathfrak{P}$ là một nguyên tố của $\mathbb{Q}(\zeta_n)$ không chứa $n$. Khi đó $\operatorname{N}\mathfrak{P} \equiv 1 \pmod n$.
:::

::: proof
Chuẩn là $p^f$, trong đó $f$ là cấp của $p$ modulo $n$.
:::

::: lean cor:cyfd-norms
:::

Vậy các ước nguyên tố của một chuẩn từ $\mathbb{Z}[\zeta_5]$ là $5$, các số nguyên tố $p \equiv 1 \pmod 5$, và các số nguyên tố khác với số mũ ít nhất là $2$. Chẳng hạn chuẩn của $3 + \zeta_5$ là $\frac{3^5 + 1}{4} = 61$, chuẩn của $4 + \zeta_5$ là $\frac{4^5 + 1}{5} = 205 = 5 \cdot 41$, và $61$ và $41$ bằng $1$ modulo $5$.

## Các trường con

Cho $G = (\mathbb{Z}/n\mathbb{Z})^\times$. Theo tương ứng Galois, mỗi trường con $E$ của $\mathbb{Q}(\zeta_n)$ ứng với một nhóm con $H$ của $G$, và $\operatorname{Gal}(E/\mathbb{Q}) = G/H$. Sự phân rã của $p \nmid n$ trong $E$ là một phép tính trong nhóm thương này.

::: proposition prop:cyfd-subfield (Sự phân rã trong một trường con) {lean="none: các bậc thặng dư trong trường con cố định bởi một nhóm con cần nhóm phân rã trong trường chia đường tròn, mà Mathlib không có"}
Cho $E$ là trường con của $\mathbb{Q}(\zeta_n)$ cố định bởi $H$, và cho $p \nmid n$. Khi đó bậc thặng dư của $p$ trong $E$ là $j \geq 1$ nhỏ nhất với $p^j \in H$, trong đó $p$ thay cho lớp của nó modulo $n$.
:::

::: proof
Phần tử Frobenius của $p$ trong $E$ là thu hẹp của $\sigma_p$ lên $E$ (@sec:ramk-frobenius), và đây là lớp của $p$ trong $G/H$. Bậc thặng dư là cấp của nó.
:::

@fig:cyfd-subfields cho thấy các trường con với $n = 7$ và $n = 15$. Với $n = 7$, nhóm là cyclic cấp $6$. Trường bậc $3$ được sinh bởi $\zeta_7 + \zeta_7^{-1} = 2\cos\frac{2\pi}{7}$, và trường bậc $2$ là $\mathbb{Q}(\sqrt{-7})$. Với $n = 15$, nhóm là tích của các nhóm cyclic cấp $2$ và $4$. Có ba trường con bậc hai và ba trường con bậc $4$. Trường $\mathbb{Q}(\sqrt{-15})$ ứng với $H = \{1, 2, 4, 8\}$. Nó được sinh bởi $\zeta_{15} + \zeta_{15}^2 + \zeta_{15}^4 + \zeta_{15}^8$, một nghiệm của $x^2 - x + 4$.

::: figure fig:cyfd-subfields {fig=t2-cyfd-subfields width=0.95}
Các trường con của $\mathbb{Q}(\zeta_7)$ và của $\mathbb{Q}(\zeta_{15})$, với bậc của chúng ở bên cạnh. Một đường đi từ một trường lên một trường chứa nó. Ở đây $\theta_n = \zeta_n + \zeta_n^{-1}$, là một số thực.
:::

::: example ex:cyfd-subfield (Số nguyên tố $2$ trong các trường con)
Trong $\mathbb{Q}(\zeta_{15})$, số nguyên tố $2$ có $f = 4$ và $g = 2$. Lớp của $2$ nằm trong $H = \{1, 2, 4, 8\}$, nên $2$ phân rã hoàn toàn trong $\mathbb{Q}(\sqrt{-15})$. Nó không nằm trong $\{1, 4, 11, 14\}$, nhóm con của $\mathbb{Q}(\sqrt5)$, và không nằm trong $\{1, 4, 7, 13\}$, nhóm con của $\mathbb{Q}(\sqrt{-3})$. Trong hai trường này $2$ là trơ. Điều này khớp với @prop:ramk-quadratic, vì $-15 \equiv 1$ và $5 \equiv -3 \equiv 5 \pmod 8$.
:::

## Trường con bậc hai và các chu kỳ Gauss

Cho $p$ lẻ. Nhóm $(\mathbb{Z}/p\mathbb{Z})^\times$ là cyclic, nên $\mathbb{Q}(\zeta_p)$ có đúng một trường con cho mỗi bậc $d \mid p - 1$. Trường con bậc hai là $\mathbb{Q}(\sqrt{p^*})$ với $p^* = (-1)^{(p-1)/2}p$, theo công thức $\tau^2 = p^*$ cho tổng Gauss (A5, @prop:cycl-quadratic-subfield). Ta cũng có thể thấy điều này mà không cần tổng Gauss. Chỉ $p$ có thể phân nhánh trong trường con, nên biệt thức của nó là $p$ hoặc $-p$, và chỉ một trong hai số bằng $1$ modulo $4$. @exr:cyfd-quadratic-subfield yêu cầu các chi tiết.

Với $d \mid p - 1$, cho $H$ là nhóm con cấp $f = (p-1)/d$. Chu kỳ Gauss $\eta = \sum_{h \in H}\zeta_p^h$ sinh ra trường con bậc $d$, và các liên hợp của nó là các tổng trên các lớp kề của $H$ (A5, @prop:cycl-periods-fixed). Kummer dùng chúng để định nghĩa các nhân tử nguyên tố lý tưởng của ông, vì lý do sau.

::: proposition prop:cyfd-periods (Các chu kỳ modulo một nguyên tố) {lean="none: Mathlib không có đồng dư Kummer cho các chu kỳ Gauss, và chứng minh là một phép tính dài"}
Cho $\ell \neq p$ là một số nguyên tố, cho $f$ là cấp của nó modulo $p$, và cho $\eta$ là một chu kỳ Gauss có $f$ số hạng. Với mỗi nguyên tố $\mathfrak{P}$ của $\mathbb{Q}(\zeta_p)$ trên $\ell$, có một số nguyên $u$ với $\eta \equiv u \pmod{\mathfrak{P}}$.
:::

::: proof
Nhóm con $H$ cấp $f$ của nhóm cyclic được sinh bởi lớp của $\ell$. Vậy $\sigma_\ell(\eta) = \eta$. Theo định nghĩa của phần tử Frobenius, $\eta = \sigma_\ell(\eta) \equiv \eta^\ell \pmod{\mathfrak{P}}$. Vậy lớp của $\eta$ là một nghiệm của $x^\ell - x$ trong trường thặng dư, và các nghiệm này là các lớp của các số nguyên.
:::

::: example ex:cyfd-periods (Số nguyên tố $2$ với $p = 7$ và $p = 23$)
Với $p = 7$, số nguyên tố $2$ có $f = 3$, và $\eta = \zeta_7 + \zeta_7^2 + \zeta_7^4$ là một nghiệm của $x^2 + x + 2$. Modulo $2$, đây là $x(x + 1)$. Vậy $\eta$ là $0$ modulo một trong hai nguyên tố trên $2$ và là $1$ modulo nguyên tố kia. Hơn nữa $\eta\bar\eta = 2$. Vậy $(2) = (\eta)(\bar\eta)$, và cả hai nguyên tố trên $2$ là iđêan chính.

Với $p = 23$, số nguyên tố $2$ có $f = 11$. Chu kỳ $\eta$ có $11$ số hạng là một nghiệm của $x^2 + x + 6$, vì $2\eta + 1 = \pm\sqrt{-23}$. Modulo $2$, đây lại là $x(x + 1)$. Nhưng bây giờ $\eta\bar\eta = 6$, nên $\eta$ không sinh ra một nguyên tố trên $2$. Hai nguyên tố trên $2$ là $(2, \eta)$ và $(2, \eta + 1)$. Trong Mục 5, ta chứng minh rằng chúng không phải iđêan chính.
:::

::: check chk:cyfd-splitting
1. Tìm $e$, $f$ và $g$ cho $p = 2, 3, 5, 7$ trong $\mathbb{Q}(\zeta_{20})$.
2. Những số nguyên tố $p \neq 7$ nào phân rã hoàn toàn trong $\mathbb{Q}(\cos\frac{2\pi}{7})$?
3. Vì sao không có phần tử nào của $\mathbb{Z}[\zeta_5]$ có chuẩn $7$?
:::

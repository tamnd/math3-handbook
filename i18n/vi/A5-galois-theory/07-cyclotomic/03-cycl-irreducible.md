---
title: Tính bất khả quy trên trường số hữu tỉ
source: content/A5-galois-theory/07-cyclotomic/03-cycl-irreducible.md
source_hash: "2f14ecac"
translator: agent
reviewed_by: ""
---

A4 đã chứng minh rằng $\Phi_p$ bất khả quy với $p$ nguyên tố, bằng tiêu chuẩn Eisenstein sau một phép tịnh tiến (@prop:irrt-cyclotomic-prime). Cùng phép tịnh tiến đó xử lý được các lũy thừa của số nguyên tố (@lem:rcc-prime-power). Với $n = 15$, không phép tịnh tiến $x \mapsto x + a$ nào cho một đa thức dạng Eisenstein, và A4 đã hứa một chứng minh khác. Chứng minh đó ở đây. Nó rút gọn modulo nhiều số nguyên tố, mỗi lần một số, và dùng ánh xạ Frobenius tại mỗi số.

::: theorem thm:cycl-irreducible (Các đa thức chia đường tròn bất khả quy)
Với mọi $n \geq 1$, đa thức $\Phi_n$ bất khả quy trên $\mathbb{Q}$. Vậy $\Phi_n$ là đa thức tối tiểu của mỗi căn nguyên thủy bậc $n$ của đơn vị, và $[\mathbb{Q}(\zeta_n) : \mathbb{Q}] = \varphi(n)$.
:::

::: lean thm:cycl-irreducible
:::

Chứng minh có ba bước. Cho $\zeta$ là một căn nguyên thủy bậc $n$ của đơn vị và $f$ là đa thức tối tiểu của nó trên $\mathbb{Q}$. Bước thứ nhất đưa $f$ vào $\mathbb{Z}[x]$. Bước thứ hai chỉ ra rằng $\zeta^p$ là một nghiệm của $f$ với mọi số nguyên tố $p \nmid n$. Bước thứ ba đi tới mọi căn nguyên thủy bằng một dãy các lũy thừa bậc $p$ như vậy.

::: proof
*Bước 1.* Vì $\Phi_n(\zeta) = 0$, $f$ chia hết $\Phi_n$ trong $\mathbb{Q}[x]$. Viết $\Phi_n = fg$ với $g \in \mathbb{Q}[x]$ monic. Theo @thm:cycl-integer-coeffs và @prop:pring-irreducible-over-fraction-field, $\Phi_n = (af)(a^{-1}g)$ với cả hai nhân tử thuộc $\mathbb{Z}[x]$, với một $a \in \mathbb{Q}$ nào đó. Các hệ số cao nhất $a$ và $a^{-1}$ là số nguyên, nên $a = \pm 1$, và $f, g \in \mathbb{Z}[x]$.

*Bước 2.* Cho $p$ là một số nguyên tố với $p \nmid n$. Ta chỉ ra $f(\zeta^p) = 0$. Giả sử điều đó sai. Số $\zeta^p$ là một căn nguyên thủy bậc $n$, nên nó là một nghiệm của $\Phi_n = fg$, và $g(\zeta^p) = 0$. Khi đó $\zeta$ là một nghiệm của $g(x^p)$, nên $f$ chia hết $g(x^p)$. Vì $f$ monic, thương nằm trong $\mathbb{Z}[x]$.

Rút gọn modulo $p$, và viết $\bar h$ cho ảnh của $h$ trong $\mathbb{F}_p[x]$. Với $\bar g = \sum c_i x^i$, ánh xạ Frobenius (@prop:idom-frobenius-hom) và $c_i^p = c_i$ (@cor:idom-fermat) cho
$$ \bar g(x)^p = \sum c_i^p x^{ip} = \bar g(x^p) . $$
Vậy $\bar f$ chia hết $\bar g^p$. Cho $h$ là một nhân tử bất khả quy của $\bar f$, đa thức có bậc $\deg f \geq 1$. Khi đó $h$ chia hết $\bar g$, nên $h^2$ chia hết $\bar f\bar g = \bar\Phi_n$, đa thức này chia hết $x^n - 1$ trong $\mathbb{F}_p[x]$. Theo @lem:irrt-squarefree, $h$ chia hết đạo hàm $nx^{n-1}$. Nhưng $n \neq 0$ trong $\mathbb{F}_p$, nên nhân tử bất khả quy duy nhất của $nx^{n-1}$ là $x$, và $x$ không chia hết $x^n - 1$. Đây là một mâu thuẫn.

*Bước 3.* Cho $\zeta^a$ là một căn nguyên thủy bậc $n$ bất kỳ, với $\gcd(a, n) = 1$. Viết $a = p_1 p_2 \cdots p_r$ thành tích các số nguyên tố, không số nào chia hết $n$. Theo bước 2, $\zeta^{p_1}$ là một nghiệm của $f$. Nó là một căn nguyên thủy bậc $n$ có đa thức tối tiểu $f$, nên bước 2 áp dụng được cho nó, và $\zeta^{p_1p_2}$ là một nghiệm của $f$. Sau $r$ bước, $\zeta^a$ là một nghiệm của $f$. Vậy $f$ có đủ $\varphi(n)$ nghiệm của $\Phi_n$, và $f = \Phi_n$.
:::

Chứng minh không bao giờ đưa chính $\Phi_n$ về một đa thức bất khả quy modulo $p$. Nó không thể làm thế, vì có những $\Phi_n$ phân tích được modulo mọi số nguyên tố.

::: pitfall pit:cycl-mod-p-test (Phép thử modulo p không áp dụng được)
Phép thử của @thm:irrt-mod-p chứng minh một $f \in \mathbb{Z}[x]$ nguyên bản là bất khả quy trên $\mathbb{Q}$ khi $f$ bất khả quy modulo một số nguyên tố nào đó không chia hết hệ số cao nhất của nó. Với $\Phi_8 = x^4 + 1$ không có số nguyên tố nào như vậy, vì $x^4 + 1$ phân tích được modulo mọi số nguyên tố (@exr:ffld-x4-plus-1). Chứng minh ở trên dùng một sự kiện khác về mỗi số nguyên tố: ánh xạ Frobenius đưa $\zeta$ tới $\zeta^p$.
:::

::: example ex:cycl-phi15 (Trường của các căn bậc mười lăm)
Theo định lý, $\Phi_{15}$ bất khả quy bậc $\varphi(15) = 8$, và $[\mathbb{Q}(\zeta_{15}) : \mathbb{Q}] = 8$. Trường này chứa $\zeta_{15}^5 = \zeta_3$ và $\zeta_{15}^3 = \zeta_5$, nên nó chứa $\mathbb{Q}(\zeta_3)$ bậc 2 và $\mathbb{Q}(\zeta_5)$ bậc 4. Ngược lại $2 \cdot 5 - 3 \cdot 3 = 1$, nên $\zeta_{15} = \zeta_{15}^{10}\zeta_{15}^{-9} = \zeta_3^2\zeta_5^{-3}$. Vậy $\mathbb{Q}(\zeta_{15})$ là trường hợp thành $\mathbb{Q}(\zeta_3)\mathbb{Q}(\zeta_5)$, và bậc $8 = 2 \cdot 4$ của nó là tích các bậc.
:::

::: check chk:cycl-irreducible
1. Bậc của $\zeta_{12}$ trên $\mathbb{Q}$ là bao nhiêu? Của $\zeta_{20}$?
2. Ở bước 2, vì sao $\zeta^p$ có cùng đa thức tối tiểu với $\zeta$ một khi ta biết nó là một nghiệm của $f$?
3. Chứng minh dùng $p \nmid n$ ở đâu?
:::

---
title: Bài tập
source: content/A5-galois-theory/07-cyclotomic/exercises.md
source_hash: "dffd08d8"
translator: agent
reviewed_by: ""
---

::: exercise exr:cycl-small-phi {level=1}
Tính $\Phi_6$, $\Phi_8$ và $\Phi_{12}$ từ công thức tích của @prop:cycl-product. Sau đó chứng minh rằng $\Phi_{p^k}(x) = \Phi_p(x^{p^{k-1}})$ với một số nguyên tố $p$ và $k \geq 1$, và rằng $\Phi_{2m}(x) = \Phi_m(-x)$ với $m > 1$ lẻ. (Hãy so sánh các nghiệm của hai vế.)
:::

::: exercise exr:cycl-degree-15 {level=1}
Tìm $[\mathbb{Q}(\zeta_{15}) : \mathbb{Q}]$ và viết $(\mathbb{Z}/15\mathbb{Z})^\times$ thành tích của các nhóm cyclic. $\mathbb{Q}(\zeta_{15})$ có bao nhiêu trường con bậc hai? Hãy chỉ ra chúng, dùng $\mathbb{Q}(\zeta_3)$ và $\mathbb{Q}(\zeta_5)$.
:::

::: exercise exr:cycl-sqrt5 {level=1}
Cho $\zeta = \zeta_5$. Chứng minh rằng $(1 + 2\zeta + 2\zeta^4)^2 = 5$. Suy ra $\mathbb{Q}(\sqrt 5)$ là trường con bậc hai của $\mathbb{Q}(\zeta_5)$, và tìm nhóm con của $(\mathbb{Z}/5\mathbb{Z})^\times$ cố định nó.
:::

::: exercise exr:cycl-roots-fq {level=1}
Chứng minh rằng $\mathbb{F}_q$ chứa đúng $\gcd(n, q - 1)$ căn bậc $n$ của đơn vị. Có bao nhiêu căn bậc sáu của đơn vị nằm trong $\mathbb{F}_7$, $\mathbb{F}_{11}$ và $\mathbb{F}_{25}$?
:::

::: exercise exr:cycl-value-at-one {level=2}
Cho $n \geq 2$. Chứng minh rằng $\Phi_n(1) = p$ khi $n$ là một lũy thừa của một số nguyên tố $p$, và $\Phi_n(1) = 1$ trong các trường hợp còn lại. (Hãy chia công thức tích cho $x - 1$ và đặt $x = 1$.)
:::

::: exercise exr:cycl-subfields-13 {level=2}
Vẽ dàn các trường con của $\mathbb{Q}(\zeta_{13})$, kèm các bậc. Với mỗi trường con, hãy chỉ ra một chu kỳ Gauss sinh ra nó. Chứng minh rằng trường con bậc hai là $\mathbb{Q}(\sqrt{13})$.
:::

::: exercise exr:cycl-roots-in-field {level=2}
Chứng minh rằng các căn của đơn vị trong $\mathbb{Q}(\zeta_n)$ là các căn bậc $2n$ của đơn vị khi $n$ lẻ, và là các căn bậc $n$ của đơn vị khi $n$ chẵn. (Nếu $\zeta_m \in \mathbb{Q}(\zeta_n)$, hãy so sánh $\varphi(n)$ với $\varphi(\operatorname{lcm}(m, n))$.)
:::

::: exercise exr:cycl-cubic-7 {level=2}
Chứng minh rằng $\mathbb{Q}(\cos(2\pi/7))$ là trường con bậc ba duy nhất của $\mathbb{Q}(\zeta_7)$, và rằng nó Galois trên $\mathbb{Q}$ với nhóm cyclic cấp 3. Với $\lambda = 2\cos(2\pi/7)$, hãy viết hai nghiệm còn lại của $x^3 + x^2 - 2x - 1$ thành các đa thức theo $\lambda$.
:::

::: exercise exr:cycl-phi8-mod-q {level=2}
Dùng @thm:cycl-mod-q để chứng minh rằng $x^4 + 1$ phân rã thành bốn nhân tử bậc nhất modulo một số nguyên tố $q \equiv 1 \pmod 8$, và thành hai đa thức bậc hai modulo mọi số nguyên tố lẻ khác. So sánh với @exr:ffld-x4-plus-1.
:::

::: exercise exr:cycl-periods-17-compute {level=2 compute=true}
Dùng `Periods` và `PeriodPolynomial` của gói `examples/A5/cyclotomic` để tính các chu kỳ Gauss độ dài 8, 4 và 2 với $p = 17$, và các đa thức mà chúng thỏa mãn. Kiểm tra bằng số bốn phương trình bậc hai của @prop:cycl-periods-17, và tính giá trị của căn thức lồng nhau của @ex:cycl-gauss-formula. Làm tương tự với $p = 257$ và các độ dài 128 và 64.
:::

::: exercise exr:cycl-lean-phi12 {level=2 lean=true}
Chứng minh trong Lean rằng $\Phi_{12}$ có bậc $\varphi(12) = 4$. Bổ đề `Polynomial.natDegree_cyclotomic` cho bậc là `Nat.totient 12`, và `decide` hoặc `rfl` tính được nó.

```lean
example : (Polynomial.cyclotomic 12 ℚ).natDegree = 4 := by
  sorry
```
:::

::: lean exr:cycl-lean-phi12
:::

::: exercise exr:cycl-integer-galois {level=3}
Hãy đưa ra một chứng minh thứ hai cho @thm:cycl-integer-coeffs. Trước hết chứng minh rằng mỗi tự đẳng cấu của $\mathbb{Q}(\zeta_n)$ hoán vị các căn nguyên thủy bậc $n$, mà không dùng @thm:cycl-irreducible. Suy ra các hệ số của $\Phi_n$ là số hữu tỉ. Sau đó dùng @prop:pring-irreducible-over-fraction-field để chứng minh rằng chúng là số nguyên.
:::

::: exercise exr:cycl-phi12-direct {level=3}
Chứng minh rằng $\Phi_{12} = x^4 - x^2 + 1$ bất khả quy trên $\mathbb{Q}$ mà không dùng @thm:cycl-irreducible: hãy chứng tỏ rằng nó không có nghiệm hữu tỉ, và không phân tích được thành hai đa thức bậc hai monic trong $\mathbb{Z}[x]$. Sau đó lấy $n = 12$ và $p = 2$ trong bước 2 của chứng minh @thm:cycl-irreducible, và tìm hai chỗ mà lập luận đổ vỡ.
:::

::: exercise exr:cycl-wantzel-tower {level=3}
Chứng minh phần “nếu” của @thm:cycl-gauss-wantzel mà không dùng @thm:ftgt-constructible-2group. Giả sử $\varphi(n) = 2^k$. Lấy một dây chuyền các nhóm con của $(\mathbb{Z}/n\mathbb{Z})^\times$, mỗi nhóm có chỉ số 2 trong nhóm đứng trước (@prop:jh-p-group-series). Chứng minh rằng các trường cố định của chúng tạo thành một tháp gồm các bước bậc hai từ $\mathbb{Q}$ đến $\mathbb{Q}(\zeta_n)$, và áp dụng @thm:rcc-tower.
:::

::: exercise exr:cycl-fermat-factors {level=3}
Cho $F_m = 2^{2^m} + 1$. Chứng minh rằng $F_m = \Phi_{2^{m+1}}(2)$. Từ @prop:cycl-primes-1-mod-n, suy ra mọi ước nguyên tố của $F_m$ đều $\equiv 1 \pmod{2^{m+1}}$. Kiểm tra điều này với ước $641$ của $F_5$ do Euler tìm ra, và suy ra có vô số số nguyên tố $\equiv 1 \pmod{2^k}$ với mỗi $k$.
:::

::: exercise exr:cycl-real-subfield {level=3}
Cho $n \geq 3$. Chứng minh rằng $\mathbb{Q}(\zeta_n) \cap \mathbb{R} = \mathbb{Q}(\cos(2\pi/n))$, rằng nó có bậc $\varphi(n)/2$ trên $\mathbb{Q}$, và rằng nhóm Galois của nó là $(\mathbb{Z}/n\mathbb{Z})^\times/\{\pm 1\}$. Tìm mọi $n$ để $\cos(2\pi/n)$ có bậc 3.
:::

::: exercise exr:cycl-gauss-17 {level=4 source=gauss1801}
Hãy đọc Phần VII của Disquisitiones Arithmeticae của Gauss [@gauss1801], ở đó ông chia đường tròn và xét đa giác đều 17 cạnh. Gauss viết các chu kỳ bằng ký hiệu $(f, \lambda)$, chu kỳ gồm $f$ số hạng đi qua $\zeta^\lambda$. Hãy chuyển các bước của ông sang @prop:cycl-periods-17. Sau đó thực hiện phương pháp của ông với $p = 257$ cho đến các chu kỳ độ dài 64. Tìm phương trình bậc hai mà hai chu kỳ độ dài 128 thỏa mãn. Sau đó tìm các phương trình bậc hai trên trường đó cho bốn chu kỳ độ dài 64.
:::

::: exercise exr:cycl-kummer {level=4 source=kummer1847}
Kummer [@kummer1847] nghiên cứu vành $\mathbb{Z}[\zeta_p]$ các số nguyên chia đường tròn. Chứng minh rằng $\prod_{a=1}^{p-1}(1 - \zeta_p^a) = p$, và rằng $(1 - \zeta_p^a)/(1 - \zeta_p)$ là một phần tử khả nghịch của $\mathbb{Z}[\zeta_p]$ khi $p \nmid a$. Suy ra $p = u(1 - \zeta_p)^{p-1}$ với $u$ là một phần tử khả nghịch. Sau đó hãy đọc trình bày của Kummer về các số lý tưởng, và giải thích điều gì sai với tính phân tích duy nhất trong $\mathbb{Z}[\zeta_{23}]$.
:::

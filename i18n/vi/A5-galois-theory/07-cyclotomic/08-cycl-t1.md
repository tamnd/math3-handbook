---
title: Tổng Gauss và luật thuận nghịch trong T1
source: content/A5-galois-theory/07-cyclotomic/08-cycl-t1.md
source_hash: "28b2a0bf"
translator: agent
reviewed_by: ""
---

## Tổng Gauss và luật thuận nghịch trong T1 {#sec:cycl-link-t1 link=T1}

Mục này nối chương với tập lý thuyết số, và phần còn lại của sách không phụ thuộc vào nó. T1, Chương 4 chứng minh [[quadratic-reciprocity|luật thuận nghịch bậc hai]] (@thm:rcp-reciprocity) bằng một [[gauss-sum|tổng Gauss]] (@def:rcp-gauss-sum). Nhìn từ chương này, chứng minh đó là một phép tính trong trường $\mathbb{Q}(\zeta_p)$.

Với một số nguyên tố lẻ $p$, [[legendre-symbol|ký hiệu Legendre]] $\left(\frac{a}{p}\right)$ của T1 chính là đồng cấu $\chi$ của @sec:cycl-quadratic. Vậy tổng Gauss $g = \sum_a \left(\frac{a}{p}\right)\zeta_p^a$ là số $\tau = \eta_0 - \eta_1$ của @prop:cycl-quadratic-subfield. T1 chứng minh $g^2 = \left(\frac{-1}{p}\right)p$ (@thm:rcp-gauss-sum-square) bằng các đa thức modulo $x^p - 1$. Ở đây cùng đẳng thức đó nói rằng $\mathbb{Q}(\sqrt{p^*})$ là trường con bậc hai của $\mathbb{Q}(\zeta_p)$.

Luật thuận nghịch khi đó so sánh hai cách áp dụng một số nguyên tố lẻ $q \neq p$ lên $\tau$. Tự đẳng cấu $\sigma_q$ của @thm:cycl-galois-group cho
$$ \sigma_q(\tau) = \sum_a \chi(a)\zeta^{qa} = \chi(q)\sum_a \chi(qa)\zeta^{qa} = \chi(q)\tau . $$
Vậy $\sigma_q$ cố định $\sqrt{p^*}$ đúng khi $q$ là một bình phương modulo $p$. Ở phía bên kia, nâng lên lũy thừa $q$ là ánh xạ Frobenius modulo $q$. T1 viết điều này là $G(x)^q \equiv G(x^q) \pmod q$ (@prop:rcp-frobenius-sum), tức là $\tau^q \equiv \sigma_q(\tau)$ modulo $q$ trong $\mathbb{Z}[\zeta]$. Ngoài ra $\tau^q = \tau(p^*)^{(q-1)/2}$, và tiêu chuẩn Euler (@thm:qres-euler-criterion) cho $(p^*)^{(q-1)/2} \equiv \left(\frac{p^*}{q}\right) \pmod q$. So sánh, rồi giản ước $\tau$, là phần tử khả nghịch modulo $q$ vì $\tau^2 = p^*$ nguyên tố cùng nhau với $q$, ta được
$$ \left(\frac{q}{p}\right) = \left(\frac{p^*}{q}\right) , $$
chính là luật thuận nghịch bậc hai trong một dòng. Trong ngôn ngữ của chương này: tự đẳng cấu $\sigma_q$, phần tử Frobenius của $q$, cố định $\sqrt{p^*}$ đúng khi $p^*$ là một bình phương modulo $q$, tức là khi $x^2 - p^*$ phân rã modulo $q$.

T1 cũng định nghĩa [[cyclotomic-polynomial|đa thức chia đường tròn]] (@def:cheb-cyclotomic) và chứng minh rằng có vô số số nguyên tố $\equiv 1 \pmod n$ (@thm:cheb-primes-one-mod-n). Chứng minh đó chính là chứng minh của @prop:cycl-primes-1-mod-n. Trong T1, cấp của $a$ modulo $q$ là [[multiplicative-order|cấp nhân]]. Chứng minh phần 1 của @prop:cycl-primes-1-mod-n chứng tỏ rằng $a$ có cấp $n$ modulo một ước nguyên tố $q \nmid n$ của $\Phi_n(a)$.

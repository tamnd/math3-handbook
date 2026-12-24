---
title: Tóm tắt
source: content/A5-galois-theory/07-cyclotomic/summary.md
source_hash: "8238e35f"
translator: agent
reviewed_by: ""
---

- Các căn bậc $n$ của đơn vị trong một trường tạo thành một nhóm cyclic. Có $n$ căn như vậy trong một trường phân rã của $x^n - 1$ khi đặc số không chia hết $n$ (@prop:cycl-roots-cyclic). Trường chia đường tròn $\mathbb{Q}(\zeta_n)$ là trường phân rã của $x^n - 1$ trên $\mathbb{Q}$ (@sec:cycl-roots).
- Đa thức chia đường tròn $\Phi_n$ là tích của các $x - \zeta$ trên các căn nguyên thủy bậc $n$ $\zeta$ (@def:cycl-cyclotomic-polynomial). Nó thỏa mãn $x^n - 1 = \prod_{d \mid n}\Phi_d$ (@prop:cycl-product), và nó monic với hệ số nguyên (@thm:cycl-integer-coeffs).
- Các hệ số của $\Phi_n$ là $0$ và $\pm 1$ khi $n < 105$, nhưng $\Phi_{105}$ có $-2$ tại $x^7$ và $x^{41}$ (@prop:cycl-phi105).
- $\Phi_n$ bất khả quy trên $\mathbb{Q}$, nên $[\mathbb{Q}(\zeta_n) : \mathbb{Q}] = \varphi(n)$ (@thm:cycl-irreducible). Chứng minh rút gọn modulo mỗi số nguyên tố $p \nmid n$ và dùng ánh xạ Frobenius để chứng tỏ rằng $\zeta^p$ là một liên hợp của $\zeta$.
- $\operatorname{Gal}(\mathbb{Q}(\zeta_n)/\mathbb{Q}) \cong (\mathbb{Z}/n\mathbb{Z})^\times$, với $\sigma_a(\zeta) = \zeta^a$ (@thm:cycl-galois-group). Trường hợp thành của $\mathbb{Q}(\zeta_m)$ và $\mathbb{Q}(\zeta_n)$ là $\mathbb{Q}(\zeta_{\operatorname{lcm}(m,n)})$, và giao của chúng là $\mathbb{Q}(\zeta_{\gcd(m,n)})$ (@prop:cycl-compositum).
- Một chu kỳ Gauss là tổng các $\zeta_p^a$ trên một lớp kề của một nhóm con $H$ của $(\mathbb{Z}/p\mathbb{Z})^\times$ (@def:cycl-gauss-period). Nó sinh ra trường cố định của $H$, và các liên hợp của nó là các chu kỳ còn lại (@prop:cycl-periods-fixed).
- Với $p = 17$, các chu kỳ độ dài 8, 4 và 2 được tìm bằng bốn phương trình bậc hai (@prop:cycl-periods-17), cho công thức của Gauss cho $16\cos(2\pi/17)$ (@ex:cycl-gauss-formula). Đa giác đều $n$ cạnh dựng được đúng khi $\varphi(n)$ là một lũy thừa của 2 (@thm:cycl-gauss-wantzel).
- Với một số nguyên tố lẻ $p$, bình phương của hiệu giữa chu kỳ của các bình phương và chu kỳ của các số không phải bình phương bằng $p^* = (-1)^{(p-1)/2}p$, nên trường con bậc hai của $\mathbb{Q}(\zeta_p)$ là $\mathbb{Q}(\sqrt{p^*})$ (@prop:cycl-quadratic-subfield). Mọi trường bậc hai đều nằm trong một trường chia đường tròn (@cor:cycl-quadratic-cyclotomic).
- Một mở rộng abel là một mở rộng Galois có nhóm abel (@def:cycl-abelian-extension). Mọi trường con của một trường chia đường tròn đều abel trên $\mathbb{Q}$, và định lý Kronecker-Weber, được phát biểu mà không chứng minh, cho chiều ngược lại (@thm:cycl-kronecker-weber).
- Modulo một số nguyên tố $q \nmid n$, $\Phi_n$ là tích của $\varphi(n)/e$ đa thức bất khả quy phân biệt bậc $e$, là cấp của $q$ modulo $n$ (@thm:cycl-mod-q). Một số nguyên tố $q \nmid n$ chia hết $\Phi_n(a)$ thì $\equiv 1 \pmod n$, và có vô số số nguyên tố như vậy (@prop:cycl-primes-1-mod-n).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\Phi_n(x)$ | đa thức chia đường tròn thứ $n$, tích của $x - \zeta$ trên các căn nguyên thủy bậc $n$ của đơn vị $\zeta$ | @sec:cycl-polynomials |
| $\varphi(n)$ | hàm phi Euler: số các $k$ với $1 \le k \le n$ nguyên tố cùng nhau với $n$ | @sec:cycl-roots |
| $(\mathbb{Z}/n\mathbb{Z})^{\times}$ | các phần tử khả nghịch modulo $n$, tức các lớp có nghịch đảo | @sec:cycl-galois |

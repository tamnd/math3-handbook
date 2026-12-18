---
title: Lời giải
source: content/A5-galois-theory/07-cyclotomic/solutions.md
source_hash: "3213b43e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cycl-roots
1. Các căn nguyên thủy bậc tám trong $\mathbb{C}$ là $e^{2\pi ik/8}$ với $k = 1, 3, 5, 7$, tức là $(\pm 1 \pm i)/\sqrt 2$. Trong $\mathbb{F}_{13}$, $5^2 = 25 = -1$, nên 5 có cấp 4. Các căn nguyên thủy bậc bốn là 5 và $5^3 = 8$.
2. Nhóm $\mathbb{F}_{17}^\times$ là cyclic cấp 16, nên nó có $\gcd(n, 16)$ phần tử với $a^n = 1$. Điều đó cho 8 căn với $n = 8$ và 4 căn với $n = 12$. Với $n = 17$, $x^{17} - 1 = (x - 1)^{17}$, nên 1 là căn duy nhất.
3. $\zeta_{10}^2$ là một căn nguyên thủy bậc năm, nên $\mathbb{Q}(\zeta_5) \subseteq \mathbb{Q}(\zeta_{10})$. Ngược lại, $-\zeta_5$ có cấp $\operatorname{lcm}(2, 5) = 10$, nên nó là một căn nguyên thủy bậc mười trong $\mathbb{Q}(\zeta_5)$. Mọi căn nguyên thủy bậc mười đều là một lũy thừa của nó.
:::

::: answer chk:cycl-polynomials
1. Các ước của 15 là 1, 3, 5, 15, nên
$$ \Phi_{15} = \frac{(x^{15} - 1)(x - 1)}{(x^3 - 1)(x^5 - 1)} = x^8 - x^7 + x^5 - x^4 + x^3 - x + 1 . $$
2. $\Phi_2(1) = 2$, $\Phi_3(1) = 3$, $\Phi_4(1) = 1^2 + 1 = 2$ và $\Phi_6(1) = 1 - 1 + 1 = 1$.
3. Phép chia có dư cho $g$ trong $\mathbb{Z}[x]$ chia cho hệ số cao nhất của $g$ ở mỗi bước. Với $g$ monic, đó là phép chia cho 1, không bao giờ ra khỏi $\mathbb{Z}$. Với $g = 2x - 1$, thương của $x$ cho $g$ là $1/2$.
:::

::: answer chk:cycl-irreducible
1. Theo @thm:cycl-irreducible, các bậc là $\varphi(12) = 4$ và $\varphi(20) = 8$.
2. $f$ monic và bất khả quy, và nó có $\zeta^p$ là một nghiệm. Đa thức tối tiểu của $\zeta^p$ chia hết $f$, nên nó bằng $f$.
3. Hai lần. Thứ nhất, $\zeta^p$ là một căn nguyên thủy bậc $n$ chỉ khi $p \nmid n$. Thứ hai, đạo hàm $nx^{n-1}$ khác không trong $\mathbb{F}_p[x]$ chỉ khi $p \nmid n$.
:::

::: answer chk:cycl-galois
1. Phép liên hợp phức gửi $\zeta$ tới $\zeta^{-1} = \zeta^{11}$, nên nó là $\sigma_{11}$. Nhóm $\{1, 5, 7, 11\}$ không cyclic: $5^2 = 25$, $7^2 = 49$ và $11^2 = 121$ đều bằng $1$ modulo 12, nên nó là $V_4$.
2. Nhóm $\{1, 11\}$ được sinh bởi phép liên hợp phức, nên trường cố định là $\mathbb{Q}(\zeta_{12}) \cap \mathbb{R}$, có bậc 2. Nó chứa $\zeta + \zeta^{-1} = 2\cos(\pi/6) = \sqrt 3$, nên nó là $\mathbb{Q}(\sqrt 3)$.
3. Theo @prop:cycl-compositum, nó là $\mathbb{Q}(\zeta_6) = \mathbb{Q}(\sqrt{-3})$, vì $\gcd(12, 18) = 6$.
:::

::: answer chk:cycl-periods
1. Nhóm con cấp 3 trong $(\mathbb{Z}/13\mathbb{Z})^\times$ là $H = \{1, 3, 9\}$, vì $3^3 = 27 \equiv 1$. Các lớp kề của nó là $\{1, 3, 9\}$, $\{2, 5, 6\}$, $\{4, 10, 12\}$ và $\{7, 8, 11\}$. Bốn chu kỳ là $\zeta + \zeta^3 + \zeta^9$, $\zeta^2 + \zeta^5 + \zeta^6$, $\zeta^4 + \zeta^{10} + \zeta^{12}$ và $\zeta^7 + \zeta^8 + \zeta^{11}$. Theo @prop:cycl-periods-fixed, mỗi chu kỳ có bậc $e = 4$.
2. $\varphi(51) = 2 \cdot 16 = 32$, nên đa giác đều 51 cạnh dựng được. $\varphi(63) = 6 \cdot 6 = 36$, nên đa giác đều 63 cạnh không dựng được. $\varphi(1020) = \varphi(4)\varphi(3)\varphi(5)\varphi(17) = 2 \cdot 2 \cdot 4 \cdot 16 = 256$, nên đa giác đều 1020 cạnh dựng được.
3. Theo phần 2, $\xi_0\xi_2 = -1$ và $\xi_1\xi_3 = -1$, là các hệ số tự do của hai phương trình bậc hai. Vậy tích của cả bốn chu kỳ là $1$.
:::

::: answer chk:cycl-quadratic
1. $p^* = -3, 5, -11, 13$. Trường con bậc hai của $\mathbb{Q}(\zeta_{11})$ là $\mathbb{Q}(\sqrt{-11})$.
2. Vì $\sqrt{-5} = i\sqrt 5$ với $i \in \mathbb{Q}(\zeta_4)$ và $\sqrt 5 \in \mathbb{Q}(\zeta_5)$, ta có $\sqrt{-5} \in \mathbb{Q}(\zeta_{20})$. Giả sử $\sqrt{-5} \in \mathbb{Q}(\zeta_n)$. Theo @prop:cycl-compositum, nó nằm trong $\mathbb{Q}(\zeta_n) \cap \mathbb{Q}(\zeta_{20}) = \mathbb{Q}(\zeta_d)$ với $d = \gcd(n, 20)$. Với $d \neq 20$, $d$ chia hết 4 hoặc 10, và $\mathbb{Q}(\zeta_d)$ là $\mathbb{Q}$, $\mathbb{Q}(i)$ hoặc $\mathbb{Q}(\zeta_5)$. Hai trường đầu không chứa $\sqrt{-5}$. Trường con bậc hai duy nhất của $\mathbb{Q}(\zeta_5)$ là $\mathbb{Q}(\sqrt 5)$. Vậy $d = 20$, $20 \mid n$, và $n$ nhỏ nhất là 20.
3. Có. Nó là trường phân rã của $(x^2 - 2)(x^2 - 3)$, và nhóm của nó là $V_4$, là abel. Vì $\sqrt 2 \in \mathbb{Q}(\zeta_8)$ và $\sqrt 3 = -i\sqrt{-3} \in \mathbb{Q}(\zeta_{12})$, nó nằm trong $\mathbb{Q}(\zeta_{24})$.
:::

::: answer chk:cycl-mod-q
1. Modulo 12, $5^2 = 25 \equiv 1$, nên $e = 2$ và $\Phi_{12}$ là tích của $4/2 = 2$ đa thức bậc hai bất khả quy modulo 5. Vì $13 \equiv 1 \pmod{12}$, nó phân rã thành bốn nhân tử bậc nhất modulo 13.
2. Theo @thm:cycl-mod-q, $\Phi_5$ bất khả quy modulo $q \neq 5$ đúng khi $q$ sinh ra $(\mathbb{Z}/5\mathbb{Z})^\times$, tức là khi $q \equiv 2$ hoặc $3 \pmod 5$. Modulo 5, $\Phi_5 \equiv (x - 1)^4$.
3. 31 là số nguyên tố và $31 = 6 \cdot 5 + 1$. Tiếp theo $\Phi_5(3) = 81 + 27 + 9 + 3 + 1 = 121 = 11^2$, và $11 = 2 \cdot 5 + 1$.
:::

## Bài tập

::: solution exr:cycl-small-phi
$\Phi_6 = (x^6 - 1)/(\Phi_1\Phi_2\Phi_3) = (x^6 - 1)/((x^3 - 1)(x + 1)) = (x^3 + 1)/(x + 1) = x^2 - x + 1$. Tiếp theo $\Phi_8 = (x^8 - 1)/(x^4 - 1) = x^4 + 1$, vì các ước của 4 là các ước của 8 khác 8. Cuối cùng, các ước của 12 không chia hết 6 là 4 và 12, nên
$$ \Phi_{12} = \frac{x^{12} - 1}{(x^6 - 1)(x^2 + 1)} = \frac{x^6 + 1}{x^2 + 1} = x^4 - x^2 + 1 . $$

Với $p^k$, các ước của $p^k$ khác $p^k$ là các ước của $p^{k-1}$. Vậy với $y = x^{p^{k-1}}$,
$$ \Phi_{p^k}(x) = \frac{x^{p^k} - 1}{x^{p^{k-1}} - 1} = \frac{y^p - 1}{y - 1} = \Phi_p(y) . $$
Với $m$ lẻ, $\zeta$ có cấp $m$ đúng khi $-\zeta$ có cấp $2m$, và $\varphi(2m) = \varphi(m)$. Vì $m > 1$ lẻ, $\varphi(m)$ chẵn, và
$$ \Phi_m(-x) = \prod (-x - \zeta) = \prod (x + \zeta) = \prod (x - (-\zeta)) = \Phi_{2m}(x) , $$
trong đó các tích lấy trên các căn nguyên thủy bậc $m$ $\zeta$.
:::

::: solution exr:cycl-degree-15
Bậc là $\varphi(15) = 8$. Theo @cor:sdp-units-crt, $(\mathbb{Z}/15\mathbb{Z})^\times \cong (\mathbb{Z}/3\mathbb{Z})^\times \times (\mathbb{Z}/5\mathbb{Z})^\times \cong \mathbb{Z}/2 \times \mathbb{Z}/4$. Các trường con bậc hai tương ứng với các nhóm con chỉ số 2. Một nhóm con chỉ số 2 chứa mọi bình phương, và các bình phương tạo thành $\{0\} \times 2\mathbb{Z}/4$. Thương theo nhóm đó là $\mathbb{Z}/2 \times \mathbb{Z}/2$, có ba nhóm con cấp 2. Vậy có ba trường con bậc hai. Chúng là $\mathbb{Q}(\sqrt{-3}) = \mathbb{Q}(\zeta_3)$, $\mathbb{Q}(\sqrt 5) \subset \mathbb{Q}(\zeta_5)$ (@exr:cycl-sqrt5), và $\mathbb{Q}(\sqrt{-15})$, được sinh bởi tích $\sqrt{-3}\sqrt 5$.
:::

::: solution exr:cycl-sqrt5
Khai triển, với $\zeta^5 = 1$:
$$ (1 + 2\zeta + 2\zeta^4)^2 = 1 + 4\zeta + 4\zeta^4 + 4\zeta^2 + 8\zeta^5 + 4\zeta^8 = 9 + 4(\zeta + \zeta^2 + \zeta^3 + \zeta^4) = 9 - 4 = 5 . $$
Vậy $\sqrt 5 = \pm(1 + 2\zeta + 2\zeta^4)$ nằm trong $\mathbb{Q}(\zeta_5)$. Nhóm $(\mathbb{Z}/5\mathbb{Z})^\times$ là cyclic cấp 4, nên nó có một nhóm con chỉ số 2, và $\mathbb{Q}(\zeta_5)$ có một trường con bậc hai. Đó là $\mathbb{Q}(\sqrt 5)$. Ánh xạ $\sigma_4$ hoán đổi $\zeta$ và $\zeta^4$, nên nó cố định $\sqrt 5$. Ánh xạ $\sigma_2$ gửi $1 + 2\zeta + 2\zeta^4$ tới $1 + 2\zeta^2 + 2\zeta^3 = -(1 + 2\zeta + 2\zeta^4)$. Vậy nhóm con là $\{1, 4\}$.
:::

::: solution exr:cycl-roots-fq
Các căn bậc $n$ của đơn vị trong $\mathbb{F}_q$ là các $a \in \mathbb{F}_q^\times$ với $a^n = 1$. Nhóm $\mathbb{F}_q^\times$ là cyclic cấp $q - 1$ (@prop:fab-field-cyclic). Trong một nhóm cyclic cấp $m$, phương trình $a^n = 1$ có đúng $\gcd(n, m)$ nghiệm. Vậy $\mathbb{F}_7$ có $\gcd(6, 6) = 6$ căn bậc sáu của đơn vị, $\mathbb{F}_{11}$ có $\gcd(6, 10) = 2$, và $\mathbb{F}_{25}$ có $\gcd(6, 24) = 6$.
:::

::: solution exr:cycl-value-at-one
Chia $x^n - 1 = \prod_{d \mid n}\Phi_d$ cho $\Phi_1 = x - 1$ và đặt $x = 1$:
$$ n = \prod_{d \mid n, \ d > 1} \Phi_d(1) . $$
Với $n = p^k$, @exr:cycl-small-phi cho $\Phi_{p^k}(1) = \Phi_p(1) = p$. Với các $n$ khác, dùng quy nạp mạnh. Nhóm các ước $d > 1$ của $n$. Với mỗi số nguyên tố $p$, gọi $p^a$ là lũy thừa chính xác của $p$ trong $n$; các ước $p, \dots, p^a$ đóng góp $p^a$. Trên mọi $p$, các ước này đóng góp $n$. Mọi ước $d > 1$ khác có ít nhất hai ước nguyên tố phân biệt, và với $d < n$, quy nạp cho $\Phi_d(1) = 1$. Phần còn lại là $\Phi_n(1) = 1$.
:::

::: solution exr:cycl-subfields-13
Nhóm là $(\mathbb{Z}/13\mathbb{Z})^\times$, cyclic cấp 12 với phần tử sinh 2, vì $2^4 = 16 \equiv 3 \neq 1$ và $2^6 = 64 \equiv -1$. Nó có một nhóm con cho mỗi cấp $f \mid 12$, nên $\mathbb{Q}(\zeta_{13})$ có một trường con cho mỗi bậc $12/f$. Trường con bậc $a$ nằm trong trường con bậc $b$ đúng khi $a \mid b$. Vậy dàn các trường con là dàn các ước của 12.

Theo @prop:cycl-periods-fixed, trường con bậc $e$ được sinh bởi một chu kỳ độ dài $f = 12/e$:

- bậc 6: $\zeta + \zeta^{12}$, ứng với $H = \{1, 12\}$;
- bậc 4: $\zeta + \zeta^3 + \zeta^9$, ứng với $\{1, 3, 9\}$;
- bậc 3: $\zeta + \zeta^5 + \zeta^8 + \zeta^{12}$, ứng với $\{1, 5, 8, 12\}$;
- bậc 2: tổng các $\zeta^a$ trên các bình phương $a = 1, 3, 4, 9, 10, 12$.

Vì $13 \equiv 1 \pmod 4$, ta có $p^* = 13$, và theo @prop:cycl-quadratic-subfield trường con bậc hai là $\mathbb{Q}(\sqrt{13})$.
:::

::: solution exr:cycl-roots-in-field
Cho $K = \mathbb{Q}(\zeta_n)$. Nếu $n$ lẻ, $-\zeta_n$ là một căn nguyên thủy bậc $2n$ trong $K$. Vậy $K$ chứa các căn bậc $2n$ khi $n$ lẻ và các căn bậc $n$ khi $n$ chẵn.

Ngược lại, cho $\zeta_m \in K$ và $L = \operatorname{lcm}(m, n)$. Theo @prop:cycl-compositum, $\mathbb{Q}(\zeta_L) = \mathbb{Q}(\zeta_m)\mathbb{Q}(\zeta_n) = K$, nên $\varphi(L) = \varphi(n)$. So sánh các ước nguyên tố. Một số nguyên tố $p$ chia hết $n$ và có lũy thừa cao hơn trong $L$ nhân $\varphi$ với ít nhất $p$. Một số nguyên tố mới $p$ nhân $\varphi$ với $(p - 1)p^{j-1}$, bằng 1 chỉ khi $p = 2$ và $j = 1$. Vậy $L = n$, hoặc $n$ lẻ và $L = 2n$. Trong cả hai trường hợp, $\zeta_m$ nằm trong số các căn đã liệt kê ở trên.
:::

::: solution exr:cycl-cubic-7
Nhóm $(\mathbb{Z}/7\mathbb{Z})^\times$ là cyclic cấp 6, nên nó có một nhóm con cấp 2, cụ thể là $\{1, 6\}$. Các trường con bậc ba tương ứng với các nhóm con chỉ số 3, nên có đúng một trường như vậy. Nhóm con $\{1, 6\}$ được sinh bởi phép liên hợp phức, và trường cố định của nó chứa $\lambda = \zeta + \zeta^6 = 2\cos(2\pi/7)$. Theo @prop:cycl-periods-fixed, trường đó là $\mathbb{Q}(\lambda)$. Nhóm là abel, nên nhóm con là chuẩn tắc, và $\mathbb{Q}(\lambda)$ là Galois với nhóm $(\mathbb{Z}/7\mathbb{Z})^\times/\{\pm 1\}$, cyclic cấp 3.

Các nghiệm còn lại là $\sigma_2(\lambda) = \zeta^2 + \zeta^5 = \lambda^2 - 2$ và $\sigma_3(\lambda) = \zeta^3 + \zeta^4$. Tổng của ba nghiệm là $\zeta + \dots + \zeta^6 = -1$, nên $\zeta^3 + \zeta^4 = -1 - \lambda - (\lambda^2 - 2) = 1 - \lambda - \lambda^2$.
:::

::: solution exr:cycl-phi8-mod-q
Ở đây $\varphi(8) = 4$, và mọi bình phương trong $(\mathbb{Z}/8\mathbb{Z})^\times = \{1, 3, 5, 7\}$ đều bằng 1. Vậy một số nguyên tố lẻ $q$ có cấp $e = 1$ modulo 8 khi $q \equiv 1 \pmod 8$, và $e = 2$ trong các trường hợp còn lại. Theo @thm:cycl-mod-q, $x^4 + 1$ là tích của bốn nhân tử bậc nhất trong trường hợp thứ nhất, và của hai đa thức bậc hai bất khả quy trong trường hợp thứ hai. Với $q = 2$, $x^4 + 1 = (x + 1)^4$. Không trường hợp nào $x^4 + 1$ bất khả quy, như @exr:ffld-x4-plus-1 đã tìm ra.
:::

::: solution exr:cycl-periods-17-compute
`PeriodPolynomial(17, 8)` trả về $-4, 1, 1$, tức là $x^2 + x - 4$, và `Periods(17, 8)` cho $1.5616$ và $-2.5616$. Bốn chu kỳ độ dài 4 xấp xỉ $2.0495$, $0.3442$, $-0.4879$ và $-2.9057$. Chúng thỏa mãn $x^4 + x^3 - 6x^2 - x + 1$. Ta kiểm tra được $\xi_0 + \xi_2 = 1.5616 = \eta_0$ và $\xi_0\xi_2 = -1$, và tương tự với $\xi_1$ và $\xi_3$. Chu kỳ độ dài 2 thứ nhất là $\lambda_0 = 1.8649$, nên $8\lambda_0 = 14.9196 = 16\cos(2\pi/17)$. Căn thức lồng nhau của @ex:cycl-gauss-formula cho cùng giá trị.

Với $p = 257$, hai chu kỳ độ dài 128 là $7.5156$ và $-8.5156$, các nghiệm của $x^2 + x - 64$. Bốn chu kỳ độ dài 64 xấp xỉ $9.2461$, $1.5842$, $-1.7305$ và $-10.0998$, các nghiệm của $x^4 + x^3 - 96x^2 - 16x + 256$. Chu kỳ thứ nhất và thứ ba có tổng $7.5156$, và chu kỳ thứ hai và thứ tư có tổng $-8.5156$. Mỗi cặp có tích $-16$.
:::

::: solution exr:cycl-lean-phi12
Bổ đề viết lại bậc thành `Nat.totient 12`, và nhân của Lean tính được nó.

```lean
example : (Polynomial.cyclotomic 12 ℚ).natDegree = 4 := by
  rw [Polynomial.natDegree_cyclotomic]
  decide
```

Tactic `rfl` thay cho `decide` cũng đóng được mục tiêu.
:::

::: solution exr:cycl-integer-galois
Trường $K = \mathbb{Q}(\zeta_n)$ là trường phân rã của $x^n - 1$, nên nó Galois trên $\mathbb{Q}$ (@thm:ftgt-galois-equiv). Một tự đẳng cấu $\sigma$ biến nhóm các căn bậc $n$ của đơn vị trong $K$ vào chính nó, và nó là đơn ánh. Vậy $\sigma(\zeta)$ có cùng cấp với $\zeta$, và $\sigma$ hoán vị các căn nguyên thủy bậc $n$. Do đó nó hoán vị các nhân tử của $\Phi_n = \prod (x - \zeta)$ và cố định mỗi hệ số. Theo @thm:ftgt-fundamental, trường cố định của cả nhóm là $\mathbb{Q}$, nên $\Phi_n \in \mathbb{Q}[x]$.

Bây giờ $x^n - 1 = \Phi_n g$ với $g = \prod_{d \mid n, d < n} \Phi_d$ monic trong $\mathbb{Q}[x]$, và $x^n - 1$ là nguyên bản trong $\mathbb{Z}[x]$. Theo @prop:pring-irreducible-over-fraction-field, $a\Phi_n \in \mathbb{Z}[x]$ và $a^{-1}g \in \mathbb{Z}[x]$ với một $a \in \mathbb{Q}$ nào đó. Các hệ số cao nhất $a$ và $a^{-1}$ của chúng là số nguyên, nên $a = \pm 1$ và $\Phi_n \in \mathbb{Z}[x]$.
:::

::: solution exr:cycl-phi12-direct
Một nghiệm hữu tỉ của đa thức monic $x^4 - x^2 + 1$ phải là một số nguyên chia hết 1, và $\pm 1$ cho giá trị 1. Theo @prop:pring-irreducible-over-fraction-field, chỉ cần loại trừ $(x^2 + ax + b)(x^2 + cx + d)$ trong $\mathbb{Z}[x]$. So sánh các hệ số cho $c = -a$, $a(d - b) = 0$, $b + d - a^2 = -1$ và $bd = 1$. Vậy $b = d = \pm 1$, và $a^2 = 1 + b + d$ bằng 3 hoặc $-1$. Không có số nguyên $a$ nào thỏa mãn, nên $\Phi_{12}$ bất khả quy.

Với $n = 12$ và $p = 2$, bước 2 đổ vỡ hai lần. Thứ nhất, $\zeta^2$ có cấp 6, nên nó không là nghiệm của $\Phi_{12} = fg$, và không suy ra được $g(\zeta^2) = 0$. Thứ hai, đạo hàm $12x^{11}$ bằng 0 trong $\mathbb{F}_2[x]$, nên @lem:irrt-squarefree không cho gì. Thật vậy, $\Phi_{12} \equiv x^4 + x^2 + 1 = (x^2 + x + 1)^2$ modulo 2 có một nhân tử lặp.
:::

::: solution exr:cycl-wantzel-tower
Cho $G = (\mathbb{Z}/n\mathbb{Z})^\times$, có cấp $\varphi(n) = 2^k$; theo @thm:cycl-galois-group đây là nhóm Galois. Theo @prop:jh-p-group-series, có các nhóm con $G = G_0 \supseteq G_1 \supseteq \dots \supseteq G_k = \{1\}$ với $|G_i| = 2^{k-i}$. Cho $K_i$ là trường cố định của $G_i$. Theo @thm:ftgt-fundamental,
$$ \mathbb{Q} = K_0 \subseteq K_1 \subseteq \dots \subseteq K_k = \mathbb{Q}(\zeta_n) , $$
và $[K_{i+1} : K_i] = [G_i : G_{i+1}] = 2$. Vậy mỗi bước là bậc hai. Theo @thm:rcc-tower, $\zeta_n$ dựng được, và do đó đa giác đều $n$ cạnh cũng dựng được.
:::

::: solution exr:cycl-fermat-factors
Theo @exr:cycl-small-phi, $\Phi_{2^{m+1}}(x) = \Phi_2(x^{2^m}) = x^{2^m} + 1$, nên $F_m = \Phi_{2^{m+1}}(2)$. Một ước nguyên tố $q$ của $F_m$ là số lẻ, nên $q \nmid 2^{m+1}$, và theo @prop:cycl-primes-1-mod-n, $q \equiv 1 \pmod{2^{m+1}}$. Với $m = 5$, $641 = 5 \cdot 128 + 1 \equiv 1 \pmod{64}$, đúng như dự đoán.

Các số $F_m$ đôi một nguyên tố cùng nhau. Thật vậy, theo quy nạp $F_0F_1 \cdots F_{m-1} = F_m - 2$, nên một ước chung của $F_j$ và $F_m$ chia hết 2, và mọi $F_m$ đều lẻ. Vậy các $F_m$ với $m \geq k - 1$ có các ước nguyên tố phân biệt, và mỗi ước đều $\equiv 1 \pmod{2^k}$.
:::

::: solution exr:cycl-real-subfield
Phép liên hợp phức thu hẹp thành $\sigma_{-1}$ trên $K = \mathbb{Q}(\zeta_n)$. Với $n \geq 3$, $\zeta_n$ không là số thực, nên $\sigma_{-1}$ có cấp 2. Trường cố định của nó là $K \cap \mathbb{R}$, có bậc $\varphi(n)/2$ theo @thm:ftgt-fundamental. Trường này chứa $\cos(2\pi/n) = (\zeta_n + \zeta_n^{-1})/2$. Tiếp theo, $\zeta_n$ là một nghiệm của $x^2 - 2\cos(2\pi/n)x + 1$, nên $[K : \mathbb{Q}(\cos(2\pi/n))] \leq 2$. Vậy $\mathbb{Q}(\cos(2\pi/n)) = K \cap \mathbb{R}$. Nhóm con $\{\pm 1\}$ là chuẩn tắc, nên nhóm Galois của $K \cap \mathbb{R}$ là $(\mathbb{Z}/n\mathbb{Z})^\times/\{\pm 1\}$.

Bậc là 3 khi $\varphi(n) = 6$, tức là với $n = 7, 9, 14, 18$.
:::

::: solution exr:cycl-gauss-17
Chu kỳ $(f, \lambda)$ của Gauss là chu kỳ độ dài $f$ chứa $\zeta^\lambda$. Với $p = 17$, $(8, 1) = \eta_0$, $(8, 3) = \eta_1$, $(4, 1) = \xi_0$, $(4, 3) = \xi_1$ và $(2, 1) = \lambda_0$. Các bước của ông là bốn phần của @prop:cycl-periods-17, được giải theo thứ tự của @ex:cycl-gauss-formula.

Với $p = 257$, $(\mathbb{Z}/257\mathbb{Z})^\times$ là cyclic cấp $256 = 2^8$, nên tám bước bậc hai dẫn tới $\zeta$. Hai chu kỳ độ dài 128 có tổng $-1$. Theo @prop:cycl-quadratic-subfield, bình phương hiệu của chúng là $p^* = 257$, nên tích của chúng là $(1 - 257)/4 = -64$. Vậy chúng là các nghiệm của $x^2 + x - 64$, tức là $(-1 \pm \sqrt{257})/2$. Bốn chu kỳ độ dài 64 là các nghiệm của $x^4 + x^3 - 96x^2 - 16x + 256$. Để tính tích, cho $\xi_0$ và $\xi_2$ là hai chu kỳ độ dài 64 nằm trong $\eta_0$. Tích của chúng là tổng của $64^2 = 4096$ lũy thừa của $\zeta$. Không số mũ nào bằng 0, vì $-1$ là một lũy thừa bậc bốn modulo 257. Đếm như trong phần 2 của @prop:cycl-periods-17, mỗi số mũ trong 256 số mũ khác không xuất hiện 16 lần. Vậy $\xi_0\xi_2 = 16 \cdot (-1) = -16$, và tương tự bên trong $\eta_1$. Chúng ghép cặp thành các nghiệm của $x^2 - \eta_0x - 16$ và $x^2 - \eta_1x - 16$, trong đó $\eta_0 = (-1 + \sqrt{257})/2$. Các giá trị có trong @exr:cycl-periods-17-compute.
:::

::: solution exr:cycl-kummer
Đặt $x = 1$ trong $\Phi_p(x) = \prod_{a=1}^{p-1}(x - \zeta^a) = 1 + x + \dots + x^{p-1}$ để được $\prod_a (1 - \zeta^a) = p$. Với $p \nmid a$,
$$ \frac{1 - \zeta^a}{1 - \zeta} = 1 + \zeta + \dots + \zeta^{a-1} \in \mathbb{Z}[\zeta] . $$
Chọn $b$ với $ab \equiv 1 \pmod p$. Khi đó $\zeta = (\zeta^a)^b$, và nghịch đảo $(1 - \zeta)/(1 - \zeta^a) = 1 + \zeta^a + \dots + \zeta^{a(b-1)}$ cũng nằm trong $\mathbb{Z}[\zeta]$. Vậy thương là một phần tử khả nghịch $u_a$, và $p = \prod_a (1 - \zeta)u_a = u(1 - \zeta)^{p-1}$ với $u = \prod_a u_a$.

Với $p = 23$, lấy số nguyên tố $47 \equiv 1 \pmod{23}$. Theo @thm:cycl-mod-q, $\Phi_{23}$ phân rã thành 22 nhân tử bậc nhất modulo 47. Lý thuyết của Kummer cho 47 một nhân tử ứng với mỗi nhân tử đó. Nhưng không phần tử nào của $\mathbb{Z}[\zeta_{23}]$ có chuẩn 47, nên không nhân tử nào trong số đó là một phần tử thực sự. Chúng là các số lý tưởng, và lập phương của chúng là thực sự. Sự phân tích thành các phần tử bất khả quy của $\mathbb{Z}[\zeta_{23}]$ không duy nhất, trong khi sự phân tích thành các nhân tử nguyên tố lý tưởng là duy nhất.
:::

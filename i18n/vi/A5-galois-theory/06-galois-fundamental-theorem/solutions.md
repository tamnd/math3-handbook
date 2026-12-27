---
title: Lời giải
source: content/A5-galois-theory/06-galois-fundamental-theorem/solutions.md
source_hash: "e5e16bbe"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ftgt-group
1. Trường phân rã là $\mathbb{Q}(i)$, và $\operatorname{Gal}_{\mathbb{Q}}(x^2 + 1) = \{1, \kappa\} \cong \mathbb{Z}/2$, trong đó phép liên hợp phức $\kappa$ hoán đổi $i$ và $-i$. Trên $\mathbb{R}$, trường phân rã là $\mathbb{C}$, và nhóm lại là $\{1, \kappa\}$, có cấp 2.
2. Phép liên hợp phức gửi $\zeta$ tới $\bar\zeta = \zeta^{-1} = \zeta^6$, nên nó là $\sigma_6$. Cấp của nó là 2, vì $6^2 = 36 \equiv 1 \pmod 7$.
3. Nhóm $V_4$ có hai quỹ đạo $\{\pm\sqrt 2\}$ và $\{\pm\sqrt 3\}$ trên bốn nghiệm. Nó không bắc cầu, nên theo phần 2, đa thức là khả quy.
:::

::: answer chk:ftgt-fixed
1. Vì $\sqrt 6 = \sqrt 2\sqrt 3$ nên $\sigma\tau(a) = c_0 - c_1\sqrt 2 - c_2\sqrt 3 + c_3\sqrt 6$. Số này bằng $a$ đúng khi $c_1 = c_2 = 0$. Vậy trường cố định là $\mathbb{Q}(\sqrt 6)$.
2. $\zeta + \sigma_6(\zeta) = \zeta + \zeta^{-1} = 2\cos(2\pi/7)$. Theo @thm:ftgt-artin, $[L : L^H] = 2$, nên $[L^H : \mathbb{Q}] = 6/2 = 3$.
3. Với $k = 0$ và $k = 1$, hệ thức cho $c_1 + c_2 = 0$ và $2c_1 + 3c_2 = 0$. Định thức bằng $3 - 2 = 1 \neq 0$, nên $c_1 = c_2 = 0$.
:::

::: answer chk:ftgt-galois
1. Có. Nó là trường phân rã của $(x^2 - 2)(x^2 + 1)$, đa thức có bốn nghiệm $\pm\sqrt 2$, $\pm i$ phân biệt.
2. Cho $a = \sqrt 2 + \sqrt 3 + \sqrt 6$. Khi đó $\sigma(a) = -\sqrt 2 + \sqrt 3 - \sqrt 6$, và $a - \sigma(a) = 2\sqrt 2 + 2\sqrt 6 \neq 0$. Một số hữu tỉ được mọi tự đẳng cấu giữ cố định, nên $a \notin \mathbb{Q} = L^G$.
3. Quỹ đạo của $\omega\theta$ dưới $S_3$ là $\{\theta, \omega\theta, \omega^2\theta\}$, ba nghiệm của $x^3 - 2$. Vậy đa thức tối tiểu của nó là $(x - \theta)(x - \omega\theta)(x - \omega^2\theta) = x^3 - 2$.
:::

::: answer chk:ftgt-fundamental
1. $S_3$ có sáu nhóm con, nên có sáu trường trung gian, kể cả $K$ và $L$. Các nhóm con chuẩn tắc là $\{1\}$, $A_3$ và $S_3$, nên ba trong số các trường là Galois trên $K$: $L$, trường bậc hai được $A_3$ giữ cố định, và $K$.
2. $\lvert\operatorname{Gal}(L/E)\rvert = [L : E] = 12/3 = 4$.
3. $\mathbb{Q}(\sqrt 2) = L^{\langle\tau\rangle}$ và $\mathbb{Q}(\sqrt 6) = L^{\langle\sigma\tau\rangle}$. Nhóm con sinh bởi $\tau$ và $\sigma\tau$ là toàn bộ $V_4$, nên $\mathbb{Q}(\sqrt 2) \cap \mathbb{Q}(\sqrt 6) = L^{V_4} = \mathbb{Q}$. Giao $\langle\tau\rangle \cap \langle\sigma\tau\rangle$ là $\{1\}$, nên trường hợp thành là $L$.
:::

::: answer chk:ftgt-worked
1. Quỹ đạo là $\{\sqrt 2 + \sqrt 3, -\sqrt 2 + \sqrt 3\}$, có tổng $2\sqrt 3$. Tổng này sinh ra $\mathbb{Q}(\sqrt 3) = L^{\langle\sigma\rangle}$.
2. $\theta + \omega\theta = (1 + \omega)\theta = -\omega^2\theta$, và $(-\omega^2\theta)^3 = -\omega^6\theta^3 = -2$. Vậy nó là một nghiệm của $x^3 + 2$.
3. $\sqrt{-7} = 2\eta + 1$ với $\eta = \zeta + \zeta^2 + \zeta^4$, nên nó được $\{1, \sigma_2, \sigma_4\}$ giữ cố định. Số $\cos(2\pi/7) = (\zeta + \zeta^6)/2$ được $\{1, \sigma_6\}$ giữ cố định.
:::

::: answer chk:ftgt-x4-minus-2
1. $\sigma^3\tau$ gửi $\delta \mapsto \sigma^3(\delta) = -i\delta$ và $i \mapsto -i$. Vậy $\sigma^3\tau((1 - i)\delta) = (1 + i)(-i\delta) = (1 - i)\delta$. Đa thức tối tiểu của nó là $x^4 + 8$, vì $((1 - i)\delta)^4 = (-2i)^2 \cdot 2 = -8$.
2. $\mathbb{Q}(\sqrt 2)$ ứng với $\langle\sigma^2, \tau\rangle$. Các nhóm con cấp 2 của nhóm này là $\langle\sigma^2\rangle$, $\langle\tau\rangle$ và $\langle\sigma^2\tau\rangle$, với các trường $\mathbb{Q}(\sqrt 2, i)$, $\mathbb{Q}(\delta)$ và $\mathbb{Q}(i\delta)$.
3. Nhóm con $\langle\sigma^2\tau\rangle$ của nó không chuẩn tắc. Cụ thể, $\sigma(i\delta) = i \cdot i\delta = -\delta$, nên $\sigma$ biến $\mathbb{Q}(i\delta)$ thành trường thực $\mathbb{Q}(\delta)$, trường này không chứa $i\delta$.
:::

::: answer chk:ftgt-consequences
1. $[L^P : \mathbb{R}] = [G : P] = 2^km/2^k = m$, và $m$ lẻ.
2. Không. $c = 2\cos(2\pi/7)$ có đa thức tối tiểu $x^3 + x^2 - 2x - 1$ (@exr:ftgt-zeta7-real). Trường phân rã của nó là $\mathbb{Q}(c)$, trường cố định của một nhóm con chuẩn tắc của nhóm abel $\operatorname{Gal}(\mathbb{Q}(\zeta_7)/\mathbb{Q})$. Bậc của trường này là 3, không phải một lũy thừa của 2.
3. Lấy $L = \mathbb{Q}(\sqrt 2)$ và $F = \mathbb{Q}(i)$. Khi đó $L \cap F \subseteq \mathbb{R} \cap \mathbb{Q}(i) = \mathbb{Q}$, nên $[\mathbb{Q}(\sqrt 2, i) : \mathbb{Q}(i)] = [L : \mathbb{Q}] = 2$.
:::

## Bài tập

::: solution exr:ftgt-x2-minus-3
Trên $\mathbb{Q}$, trường phân rã là $\mathbb{Q}(\sqrt 3)$ bậc 2, và nhóm là $\mathbb{Z}/2$, sinh bởi $\sqrt 3 \mapsto -\sqrt 3$, phép hoán đổi hai nghiệm. Trên $\mathbb{Q}(\sqrt 3)$, đa thức phân rã, nên nhóm là tầm thường và giữ cố định cả hai nghiệm. Trên $\mathbb{Q}(\sqrt 2)$, đa thức bất khả quy, vì $\sqrt 3 \notin \mathbb{Q}(\sqrt 2)$ theo @prop:ftgt-v4. Vậy nhóm là $\mathbb{Z}/2$, hoán đổi các nghiệm, như trên $\mathbb{Q}$.
:::

::: solution exr:ftgt-galois-or-not
- $\mathbb{Q}(\sqrt 2 + \sqrt 3) = \mathbb{Q}(\sqrt 2, \sqrt 3)$ theo @prop:ftgt-v4, là trường phân rã của $(x^2 - 2)(x^2 - 3)$. Galois.
- $\mathbb{Q}(\sqrt[3]{5})$ là trường thực, còn hai nghiệm kia của $x^3 - 5$ không thực. Nó không chuẩn tắc, nên không Galois.
- $E = \mathbb{Q}(i, \sqrt[3]{2})$ có bậc 6, vì $\mathbb{Q}(\sqrt[3]{2})$ là trường thực bậc 3 và $i$ không thực. Nếu $E$ chứa $\omega\sqrt[3]{2}$ thì nó chứa $\omega$ và $2\omega + 1 = i\sqrt 3$, nên cũng chứa $\sqrt 3$. Khi đó $E \supseteq \mathbb{Q}(\sqrt[3]{2}, \omega, i)$, một trường có bậc 12, vì $i \notin \mathbb{Q}(\sqrt[3]{2}, \omega)$ theo danh sách của @prop:ftgt-s3. Vậy $E$ không chuẩn tắc, và không Galois.
- $\mathbb{Q}(e^{2\pi i/5})$ là trường phân rã của $x^5 - 1$, đa thức có các nghiệm phân biệt. Galois.
- $\mathbb{F}_9$ là trường phân rã của $x^9 - x$ trên $\mathbb{F}_3$, với các nghiệm phân biệt. Galois, với nhóm $\mathbb{Z}/2$ sinh bởi ánh xạ Frobenius.
:::

::: solution exr:ftgt-fourth-root-2
Một tự đẳng cấu gửi $\delta$ tới một nghiệm của $x^4 - 2$ nằm trong trường thực $\mathbb{Q}(\delta)$, tức là tới $\pm\delta$. Cả hai lựa chọn đều cho tự đẳng cấu, nên $\operatorname{Aut}(\mathbb{Q}(\delta)/\mathbb{Q}) = \{1, \varepsilon\}$ với $\varepsilon(\delta) = -\delta$. Trường cố định chứa $\delta^2 = \sqrt 2$. Theo @thm:ftgt-artin, nó có chỉ số 2 trong $\mathbb{Q}(\delta)$, nên có bậc 2 trên $\mathbb{Q}$, và nó là $\mathbb{Q}(\sqrt 2)$.

Cả bốn điều kiện đều không thỏa mãn. (a) và (b): mở rộng không chuẩn tắc, vì thiếu $i\delta$, nên nó không là trường phân rã của đa thức nào. (c): nhóm có cấp $2 \neq 4$. (d): trường cố định là $\mathbb{Q}(\sqrt 2) \neq \mathbb{Q}$.
:::

::: solution exr:ftgt-orbit-v4
Bốn tự đẳng cấu gửi $\sqrt 2 + \sqrt 6$ tới $\sqrt 2 + \sqrt 6$, $-\sqrt 2 - \sqrt 6$, $\sqrt 2 - \sqrt 6$ và $-\sqrt 2 + \sqrt 6$, vì cả $\sigma$ và $\tau$ đều đổi dấu $\sqrt 6$. Đây là bốn số phân biệt. Theo @prop:ftgt-orbit-minpoly, đa thức tối tiểu là
$$ \bigl(x^2 - (\sqrt 2 + \sqrt 6)^2\bigr)\bigl(x^2 - (\sqrt 2 - \sqrt 6)^2\bigr) = (x^2 - 8 - 4\sqrt 3)(x^2 - 8 + 4\sqrt 3) = (x^2 - 8)^2 - 48 = x^4 - 16x^2 + 16 . $$
Nó có bậc 4, nên $\sqrt 2 + \sqrt 6$ sinh ra $L$. Phần tử $\sqrt 2\sqrt 3 = \sqrt 6$ được $1$ và $\sigma\tau$ giữ cố định, và bị $\sigma$ và $\tau$ di chuyển.
:::

::: solution exr:ftgt-zeta7-real
Phép liên hợp phức gửi $\zeta$ tới $\bar\zeta = \zeta^{-1} = \zeta^6$, nên nó là $\sigma_6$, và nó giữ cố định $c = \zeta + \zeta^6$. Dưới $\sigma_a$, $c \mapsto \zeta^a + \zeta^{-a} = 2\cos(2\pi a/7)$. Với $a = 1, \dots, 6$, điều này cho ba giá trị phân biệt $c_k = \zeta^k + \zeta^{-k}$, $k = 1, 2, 3$, chính là quỹ đạo trong đề bài. Theo @prop:ftgt-orbit-minpoly, $c$ có bậc 3, đúng bằng chỉ số của $\langle\sigma_6\rangle$. Vậy $\mathbb{Q}(c) = L^{\langle\sigma_6\rangle}$.

Tổng của quỹ đạo là $\zeta + \dots + \zeta^6 = -1$. Ba tích từng cặp là
$$ c_1c_2 = \zeta + \zeta^3 + \zeta^4 + \zeta^6, \quad c_1c_3 = \zeta^2 + \zeta^3 + \zeta^4 + \zeta^5, \quad c_2c_3 = \zeta + \zeta^2 + \zeta^5 + \zeta^6 , $$
có tổng $2(\zeta + \dots + \zeta^6) = -2$. Tích là $c_1c_2c_3 = (\zeta + \zeta^3 + \zeta^4 + \zeta^6)(\zeta^3 + \zeta^4) = 2 + (\zeta + \dots + \zeta^6) = 1$. Vậy đa thức tối tiểu là
$$ x^3 + x^2 - 2x - 1 . $$
:::

::: solution exr:ftgt-three-quadratics
Theo @ex:ftgt-compositum, $L = \mathbb{Q}(\sqrt 2, \sqrt 3, \sqrt 5)$ có bậc 8, và $G = \operatorname{Gal}(L/\mathbb{Q})$ có cấp 8. Một tự đẳng cấu gửi mỗi số $\sqrt 2$, $\sqrt 3$, $\sqrt 5$ tới chính nó hoặc số đối của nó, và ba dấu này xác định tự đẳng cấu. Vậy $G$ là nhóm của 8 phép đổi dấu, và $G \cong (\mathbb{Z}/2)^3$.

Viết $G$ dưới dạng không gian vectơ $\mathbb{F}_2^3$. Một nhóm con chỉ số 2 là hạt nhân của một đồng cấu toàn ánh $G \to \mathbb{Z}/2$, và các đồng cấu này là 7 dạng tuyến tính khác không trên $\mathbb{F}_2^3$. Vậy có 7 nhóm con chỉ số 2, và $L$ có 7 trường con bậc hai. Các số $\sqrt d$ với $d = 2, 3, 5, 6, 10, 15, 30$ là tích của các số $\sqrt 2$, $\sqrt 3$, $\sqrt 5$, nên chúng nằm trong $L$. Không có thương nào của hai số $d$ trong số này là số chính phương, nên bảy trường $\mathbb{Q}(\sqrt d)$ phân biệt, và chúng là tất cả các trường con bậc hai.

Bài kiểm thử `TestExerciseThreeQuadratics` đưa cho `Correspondence` các nghiệm $\pm\sqrt 2, \pm\sqrt 3, \pm\sqrt 5$ và ba phép đổi dấu. Nó tìm ra 16 nhóm con: 1 nhóm cấp 1, 7 nhóm cấp 2, 7 nhóm cấp 4 và 1 nhóm cấp 8. Với 7 nhóm con cấp 4, nó tìm ra các phần tử sinh có đa thức tối tiểu $x^2 + bx + c$. Phần không có ước chính phương của các số $b^2 - 4c$ đúng là 2, 3, 5, 6, 10, 15 và 30.
:::

::: solution exr:ftgt-zeta8
$\zeta$ là một nghiệm của $x^4 + 1$, đa thức bất khả quy trên $\mathbb{Q}$, nên $[\mathbb{Q}(\zeta) : \mathbb{Q}] = 4$. Như trong @ex:ftgt-zeta7, các tự đẳng cấu là $\sigma_a \colon \zeta \mapsto \zeta^a$ với $a = 1, 3, 5, 7$, và $\sigma_a \mapsto a$ là một đẳng cấu lên $(\mathbb{Z}/8)^\times$. Vì $a^2 \equiv 1 \pmod 8$ với $a$ lẻ, mỗi phần tử có cấp nhiều nhất là 2, và nhóm là một nhóm bốn Klein. Các nhóm con cấp 2 của nó là $\langle\sigma_3\rangle$, $\langle\sigma_5\rangle$ và $\langle\sigma_7\rangle$.

- $\sigma_7$ là phép liên hợp phức. Tổng quỹ đạo của $\zeta$ là $\zeta + \zeta^7 = 2\cos(\pi/4) = \sqrt 2$. Trường cố định là $\mathbb{Q}(\sqrt 2)$.
- $\sigma_3$: tổng quỹ đạo của $\zeta$ là $\zeta + \zeta^3 = e^{i\pi/4} + e^{3i\pi/4} = i\sqrt 2$. Trường cố định là $\mathbb{Q}(\sqrt{-2})$.
- $\sigma_5$ gửi $\zeta$ tới $\zeta^5 = -\zeta$, nên tổng quỹ đạo của $\zeta$ bằng 0, không sinh ra gì. Lũy thừa tiếp theo thì được: $\sigma_5(\zeta^2) = \zeta^{10} = \zeta^2 = i$, nên quỹ đạo của $\zeta^2$ là $\{i\}$, và tổng quỹ đạo của nó là $i$. Trường cố định là $\mathbb{Q}(i)$.

Mỗi phần tử sinh có hai liên hợp, là $\pm$ chính nó, nên mỗi trường có bậc 2, bằng chỉ số của nhóm con của nó.
:::

::: solution exr:ftgt-x4-minus-5-over-i
Cho $\beta = \sqrt[4]{5}$ là số thực và $L = \mathbb{Q}(\beta, i)$, trường phân rã của $x^4 - 5$. Như với $x^4 - 2$ ở @sec:ftgt-x4-minus-2, $[\mathbb{Q}(\beta) : \mathbb{Q}] = 4$ theo Eisenstein tại 5, và $i \notin \mathbb{Q}(\beta) \subset \mathbb{R}$, nên $[L : \mathbb{Q}] = 8$ và $[L : \mathbb{Q}(i)] = 4$. Cả tám lựa chọn $\beta \mapsto i^k\beta$, $i \mapsto \pm i$ đều cho tự đẳng cấu. Các tự đẳng cấu trên $\mathbb{Q}(i)$ giữ cố định $i$, nên chúng là các lũy thừa của $\sigma \colon \beta \mapsto i\beta$, $i \mapsto i$, phần tử có cấp 4. Vậy $\operatorname{Gal}(L/\mathbb{Q}(i)) = \langle\sigma\rangle \cong \mathbb{Z}/4$.

Một nhóm cyclic cấp 4 có một nhóm con cấp 2, ở đây là $\langle\sigma^2\rangle$, với $\sigma^2(\beta) = -\beta$. Nhóm con này giữ cố định $\beta^2 = \sqrt 5$, và $\sqrt 5 \notin \mathbb{Q}(i)$, nên trường cố định của nó là $\mathbb{Q}(i, \sqrt 5)$. Các trường nằm giữa $\mathbb{Q}(i)$ và $L$ là $\mathbb{Q}(i)$, $\mathbb{Q}(i, \sqrt 5)$ và $L$.
:::

::: solution exr:ftgt-cyclic-four
Nhóm cyclic $\mathbb{Z}/4$ có đúng ba nhóm con, $\{0\}$, $\{0, 2\}$ và chính nó. Theo @thm:ftgt-fundamental, có đúng một trường nằm thực sự giữa $K$ và $L$, là trường cố định của $\{0, 2\}$. Nhóm là abel, nên nhóm con này chuẩn tắc và trường đó là Galois trên $K$.

Với $\zeta = e^{2\pi i/5}$, nhóm là $(\mathbb{Z}/5)^\times$, cyclic cấp 4 với phần tử sinh 2: các lũy thừa của 2 là $2, 4, 3, 1$. Nhóm con cấp 2 là $\{1, 4\}$, sinh bởi phép liên hợp phức. Tổng quỹ đạo $\eta = \zeta + \zeta^4$ và $\eta' = \zeta^2 + \zeta^3$ có $\eta + \eta' = -1$ và $\eta\eta' = \zeta^3 + \zeta^4 + \zeta + \zeta^2 = -1$. Vậy chúng là các nghiệm của $x^2 + x - 1$, $\eta = (-1 + \sqrt 5)/2$, và trường đó là $\mathbb{Q}(\sqrt 5)$.
:::

::: solution exr:ftgt-a4-fields
Các nhóm con của $A_4$ như sau. Có $\{1\}$ và $A_4$, và ba nhóm con cấp 2, sinh bởi $(1\,2)(3\,4)$, $(1\,3)(2\,4)$ và $(1\,4)(2\,3)$. Có bốn nhóm con cấp 3, sinh bởi các chu trình độ dài 3. Có nhóm Klein $V$ cấp 4, gồm 1 và ba tích của hai phép chuyển vị rời nhau. Một nhóm con cấp 4 không có phần tử cấp 3, nên nó là $V$. Không có nhóm con cấp 6. Một nhóm con như vậy sẽ có chỉ số 2, nên sẽ chứa bình phương của mọi phần tử. Mọi chu trình độ dài 3 đều là một bình phương, $(a\,b\,c) = (a\,c\,b)^2$, nên nhóm con đó sẽ chứa cả tám chu trình độ dài 3, quá nhiều.

Theo @thm:ftgt-fundamental, $[L^H : K] = [A_4 : H]$. Vậy có: $L$, bậc 12; ba trường bậc 6; bốn trường bậc 4; một trường bậc 3, được $V$ giữ cố định; và $K$. Tổng cộng là mười trường, và không có trường nào bậc 2, vì không có nhóm con chỉ số 2.

Các nhóm con chuẩn tắc là $\{1\}$, $V$ và $A_4$. Phép liên hợp bởi $(1\,2\,3)$ hoán vị ba tích của hai phép chuyển vị rời nhau, nên các nhóm con cấp 2 không chuẩn tắc. Các nhóm con cấp 3 là bốn 3-nhóm con Sylow, liên hợp với nhau theo định lý Sylow thứ hai (A3, @thm:syl-second), nên chúng không chuẩn tắc. Do đó các trường Galois trên $K$ là $L$, $L^V$ và $K$. Trường $L^V$ có nhóm $A_4/V \cong \mathbb{Z}/3$.
:::

::: solution exr:ftgt-sylow-subfield
Cho $G = \operatorname{Gal}(L/K)$, có cấp $2^km$. Theo @thm:syl-first, nó có một nhóm con $P$ cấp $2^k$. Theo @thm:ftgt-fundamental, trường cố định $E = L^P$ của nhóm con này có $[E : K] = [G : P] = m$.

Với $S_4$, có cấp $24 = 2^3 \cdot 3$, $E$ có bậc 3, được giữ cố định bởi một nhóm nhị diện cấp 8, chẳng hạn $P = \langle(1\,2\,3\,4), (1\,3)\rangle$. Các phần tử của nó là $1$, $(1\,2\,3\,4)$, $(1\,3)(2\,4)$, $(1\,4\,3\,2)$, $(1\,3)$, $(2\,4)$, $(1\,2)(3\,4)$ và $(1\,4)(2\,3)$. Phép liên hợp bởi $(1\,2)$ gửi $(1\,3)$ tới $(2\,3)$, phần tử không nằm trong $P$. Vậy $P$ không chuẩn tắc, và $E$ không Galois trên $K$.
:::

::: solution exr:ftgt-lean-card-aut
```lean
example (K L : Type*) [Field K] [Field L] [Algebra K L] [FiniteDimensional K L]
    [IsGalois K L] (h : Module.finrank K L = 6) :
    Nat.card (L ≃ₐ[K] L) = 6 := by
  rw [IsGalois.card_aut_eq_finrank, h]
```
`IsGalois.card_aut_eq_finrank` nói rằng số tự đẳng cấu của một mở rộng Galois bằng bậc của nó, tức là điều kiện (c) của @thm:ftgt-galois-equiv. Sau phép viết lại, mục tiêu là `Module.finrank K L = 6`, chính là giả thiết `h`.
:::

::: solution exr:ftgt-dedekind-embeddings
1. Mỗi $\sigma_i$ thu hẹp thành một đặc trưng $L^\times \to M^\times$, vì nó có tính nhân và gửi các phần tử khác không tới các phần tử khác không. Các đồng cấu phân biệt khác nhau tại một $a \neq 0$ nào đó, vì tất cả đều gửi 0 tới 0, nên các đặc trưng là phân biệt. Nếu $\sum c_i\sigma_i(a) = 0$ với mọi $a \in L$ thì @thm:ftgt-dedekind với $G = L^\times$ cho $c_i = 0$.
2. Cho $m = [L : K]$ với cơ sở $w_1, \dots, w_m$, và giả sử $n > m$. Hệ $m$ phương trình $\sum_{i=1}^n \sigma_i(w_j)x_i = 0$ với $n$ ẩn có một nghiệm $x \in M^n$ với $x \neq 0$. Viết $\tau$ cho thu hẹp chung của các $\sigma_i$ lên $K$. Với $a = \sum_j b_jw_j$ và $b_j \in K$,
$$ \sum_i x_i\sigma_i(a) = \sum_j \tau(b_j)\sum_i x_i\sigma_i(w_j) = 0 . $$
Đây là một hệ thức không tầm thường, điều mà phần 1 loại trừ. Vậy $n \leq m$.
:::

::: solution exr:ftgt-rational-functions
Các phép thế $t \mapsto 1 - t$ và $t \mapsto 1/t$ sinh ra $H$, nên chỉ cần cả hai giữ cố định $j$. Dưới $t \mapsto 1 - t$, $t^2 - t + 1 \mapsto (1 - t)^2 - (1 - t) + 1 = t^2 - t + 1$, và $t^2(t - 1)^2 \mapsto (1 - t)^2t^2$. Vậy $j$ được giữ cố định. Dưới $t \mapsto 1/t$, tử số trở thành $(t^2 - t + 1)^3/t^6$ và mẫu số trở thành $(1 - t)^2/t^4$. Thương của chúng lại là $j$.

Vậy $k(j) \subseteq L^H$. Theo @thm:ftgt-artin, $[L : L^H] = 6$, nên $[L : k(j)] \geq 6$. Mặt khác, $t$ là một nghiệm của
$$ P(X) = (X^2 - X + 1)^3 - jX^2(X - 1)^2 \in k(j)[X] . $$
Hạng tử đầu có bậc 6 và hạng tử thứ hai có bậc 4, nên $P$ là monic bậc 6. Vì $L = k(j)(t)$ nên $[L : k(j)] \leq 6$. Do đó $[L : k(j)] = 6 = [L : L^H]$, và công thức tháp cho $L^H = k(j)$.
:::

::: solution exr:ftgt-normal-closure-core
$M$ là trường phân rã trên $K$ của tích các đa thức tối tiểu phân biệt của các phần tử sinh của $L$, và các đa thức này tách được. Vậy $M/K$ là Galois.

1. Cho $N$ là trường hợp thành của các trường $\sigma(L)$, $\sigma \in G$. Khi đó $L \subseteq N \subseteq M$. Với $\tau \in G$, $\tau$ biến mỗi $\sigma(L)$ thành $\tau\sigma(L)$, một trường khác trong số đó, nên $\tau(N) = N$. Theo @prop:ftgt-conjugate-fields, $\tau\operatorname{Gal}(M/N)\tau^{-1} = \operatorname{Gal}(M/\tau(N)) = \operatorname{Gal}(M/N)$. Vậy $\operatorname{Gal}(M/N)$ chuẩn tắc, và $N/K$ là Galois theo phần 3 của @thm:ftgt-fundamental. Đặc biệt, $N/K$ chuẩn tắc. Theo định nghĩa của bao đóng chuẩn tắc (@def:sepn-normal-closure), không có trường nào nằm thực sự giữa $L$ và $M$ mà chuẩn tắc trên $K$. Vậy $N = M$.
2. Theo @prop:ftgt-conjugate-fields, $\operatorname{Gal}(M/\sigma(L)) = \sigma H\sigma^{-1}$. Một tự đẳng cấu giữ cố định trường hợp thành $N$ đúng khi nó giữ cố định mọi $\sigma(L)$. Vậy $\bigcap_\sigma \sigma H\sigma^{-1} = \operatorname{Gal}(M/N) = \operatorname{Gal}(M/M) = \{1\}$.
3. $M = \mathbb{Q}(\theta, \omega)$ với $\theta = \sqrt[3]{2}$, và các trường $\sigma(L)$ là $\mathbb{Q}(\theta)$, $\mathbb{Q}(\omega\theta)$ và $\mathbb{Q}(\omega^2\theta)$. Trường hợp thành của chúng chứa $\theta$ và $\omega = \omega\theta/\theta$, nên nó là $M$. Nhóm con $H = \langle\kappa\rangle$ có các liên hợp $\langle\kappa\rangle$, $\langle\rho\kappa\rangle$ và $\langle\rho^2\kappa\rangle$, với giao là $\{1\}$.
:::

::: solution exr:ftgt-finitely-many-fields
1. Cho $M$ là một bao đóng chuẩn tắc của $L/K$. Như trong @exr:ftgt-normal-closure-core, $M/K$ là Galois. Mọi trường trung gian của $L/K$ đều là một trường trung gian của $M/K$. Theo @thm:ftgt-fundamental, các trường này tương ứng với các nhóm con của nhóm hữu hạn $\operatorname{Gal}(M/K)$, nên chỉ có hữu hạn trường như vậy.
2. Giả sử $V = V_1 \cup \dots \cup V_r$ với các không gian con thực sự $V_i$, và $r$ nhỏ nhất có thể. Khi đó $r \geq 2$, và có $u \in V_1$ không nằm trong $V_i$ nào khác, do tính nhỏ nhất của $r$. Lấy $v \notin V_1$. Các vectơ $v + cu$, với $c$ thuộc trường, là vô hạn, và không vectơ nào nằm trong $V_1$, vì nếu không thì $v \in V_1$. Vậy có hai vectơ trong số đó, $v + cu$ và $v + c'u$ với $c \neq c'$, nằm trong cùng một $V_i$ với $i \geq 2$. Hiệu $(c - c')u$ của chúng nằm trong $V_i$, nên $u \in V_i$, mâu thuẫn.
3. Các trường trung gian $E \neq L$ là các $K$-không gian con thực sự của $L$, và theo phần 1, có hữu hạn trường như vậy. Theo phần 2, có một $\alpha \in L$ không nằm trong trường nào trong số đó. Khi đó $K(\alpha)$ là một trường trung gian không trùng với trường nào trong số đó, nên $K(\alpha) = L$.
:::

::: solution exr:ftgt-galois1846
1. Cho $\sigma \in \operatorname{Gal}(f)$ và $\pi = \pi_\sigma$. Nếu $P(\alpha_1, \dots, \alpha_n) = 0$, hãy áp dụng $\sigma$. Nó giữ cố định các hệ số của $P$, nên $0 = \sigma(P(\alpha_1, \dots, \alpha_n)) = P(\alpha_{\pi(1)}, \dots, \alpha_{\pi(n)})$. Vậy $\pi$ là chấp nhận được.

Ngược lại, cho $\pi$ chấp nhận được. Mọi phần tử của $L = K(\alpha_1, \dots, \alpha_n)$ đều có dạng $Q(\alpha_1, \dots, \alpha_n)$ với một đa thức $Q$ nào đó trên $K$, vì các $\alpha_i$ là đại số. Định nghĩa $\sigma(Q(\alpha_1, \dots, \alpha_n)) = Q(\alpha_{\pi(1)}, \dots, \alpha_{\pi(n)})$. Nếu $Q(\alpha) = Q'(\alpha)$ thì $P = Q - Q'$ là một hệ thức, nên $Q(\alpha_\pi) = Q'(\alpha_\pi)$, và $\sigma$ được định nghĩa tốt. Nó bảo toàn tổng và tích và giữ cố định $K$, nên nó là một đồng cấu trường $L \to L$ trên $K$. Nó đơn ánh, và $L$ hữu hạn chiều trên $K$, nên nó toàn ánh. Vậy $\sigma \in \operatorname{Gal}(f)$, với $\sigma(\alpha_i) = \alpha_{\pi(i)}$, tức là $\pi = \pi_\sigma$.

2. Cho $a = Q(\alpha_1, \dots, \alpha_n)$, và giả sử $Q(\alpha_{\pi(1)}, \dots, \alpha_{\pi(n)}) = a$ với mọi $\pi$ chấp nhận được. Theo phần 1, $\sigma(a) = a$ với mọi $\sigma \in G = \operatorname{Gal}(f)$. Vì $L$ là trường phân rã của đa thức tách được $f$, điều kiện (d) của @thm:ftgt-galois-equiv cho $L^G = K$, nên $a \in K$.
:::

::: solution exr:ftgt-artin1944
Mỗi $h' \in H$ hoán vị các nhân tử $x - h(\gamma)$, vì $h'h$ chạy qua $H$ giống như $h$. Vậy $h'$ giữ cố định các hệ số của $g_H$, và trường $F$ mà các hệ số này sinh ra trên $K$ nằm trong $L^H$. Phần tử $\gamma$ là một nghiệm của $g_H \in F[x]$, đa thức có bậc $\lvert H\rvert$, và $L = F(\gamma)$. Vậy $[L : F] \leq \lvert H\rvert = [L : L^H]$, theo @thm:ftgt-artin. Vì $F \subseteq L^H$, công thức tháp cho $F = L^H$.

Mọi trường trung gian $E$ đều là $L^H$ với $H = \operatorname{Gal}(L/E)$, theo @thm:ftgt-fundamental, nên nó được sinh bởi các hệ số của $g_H$. Các $\sigma(\gamma)$, $\sigma \in G$, là phân biệt, vì $\gamma$ sinh ra $L$. Theo @prop:ftgt-orbit-minpoly, $m_\gamma = \prod_{\sigma \in G}(x - \sigma(\gamma))$, và $g_H$ là tích của một số trong $n = [L : K]$ nhân tử tuyến tính này. Có $2^n$ tích như vậy, và các trường phân biệt cần các $g_H$ phân biệt. Vậy có nhiều nhất $2^n$ trường trung gian.
:::

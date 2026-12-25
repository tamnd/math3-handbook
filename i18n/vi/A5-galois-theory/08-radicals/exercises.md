---
title: Bài tập
source: content/A5-galois-theory/08-radicals/exercises.md
source_hash: "114901af"
translator: agent
reviewed_by: ""
---

::: exercise exr:kumm-cardano-example {level=1}
Giải $x^3 - 6x - 9$ bằng công thức Cardano (@prop:kumm-cardano). Kiểm tra rằng ba giá trị khớp với phân tích $(x - 3)(x^2 + 3x + 3)$.
:::

::: exercise exr:kumm-pure-degree {level=1}
Trường $K = \mathbb{Q}(\omega)$ chứa căn nguyên thủy bậc sáu của đơn vị $-\omega^2$. Tìm bậc $d$ của @thm:kumm-pure và nhóm Galois trên $K$ cho $x^6 - 8$ và cho $x^6 - 9$. Trong mỗi trường hợp, phân tích đa thức trên $\mathbb{Q}$ và kiểm tra rằng $\alpha^d \in K$ với một nghiệm $\alpha$.
:::

::: exercise exr:kumm-ferrari-exercise {level=1}
Giải $x^4 - 4x^2 + 8x - 4$ bằng phương pháp Ferrari (@alg:kumm-ferrari). Tìm đa thức bậc ba $R$ của @thm:kumm-quartic và các nghiệm của nó, hai nhân tử bậc hai và bốn nghiệm.
:::

::: exercise exr:kumm-norm-examples {level=1}
1. Trong $\mathbb{Q}(\sqrt 2)/\mathbb{Q}$, chứng minh rằng $17 + 12\sqrt 2$ có chuẩn 1, và tìm $\gamma$ với $17 + 12\sqrt 2 = \gamma/\sigma(\gamma)$.
2. Trong $\mathbb{Q}(i)/\mathbb{Q}$, làm tương tự cho $(-7 + 24i)/25$.
:::

::: exercise exr:kumm-cyclic-quartic {level=2}
Cho $\beta = \sqrt{2 + \sqrt 2}$ và $L = \mathbb{Q}(\beta)$. Chứng minh rằng $L$ là một mở rộng căn của $\mathbb{Q}$ có bậc 4. Chứng minh rằng $\sqrt{2 - \sqrt 2} \in L$, và suy ra $L/\mathbb{Q}$ là Galois với nhóm cyclic cấp 4. Vì sao @thm:kumm-cyclic không viết $L$ thành $\mathbb{Q}(\sqrt[4]{a})$?
:::

::: exercise exr:kumm-x6-minus-2 {level=2}
Chứng minh rằng trường phân rã của $x^6 - 2$ trên $\mathbb{Q}$ có bậc 12. Chứng minh rằng nhóm Galois của nó là toàn bộ nhóm các ánh xạ $k \mapsto ak + b$ của $\mathbb{Z}/6$ với $a \in (\mathbb{Z}/6)^\times$. Cho một dây chuyền nhóm con với các thương abel.
:::

::: exercise exr:kumm-x7-minus-3 {level=2}
Tìm cấp của nhóm Galois của $x^7 - 3$ trên $\mathbb{Q}$, và dãy dẫn xuất của nó. Nhóm con nào có trường cố định là $\mathbb{Q}(\zeta_7)$, và nhóm con nào có trường cố định là $\mathbb{Q}(\sqrt[7]{3})$?
:::

::: exercise exr:kumm-pythagorean-triples {level=2}
1. Tìm các số $m, n$ nguyên tố cùng nhau cho các bộ ba $(5, 12, 13)$, $(8, 15, 17)$ và $(20, 21, 29)$ theo @prop:kumm-pythagorean, sai khác thứ tự của hai cạnh góc vuông.
2. Chứng minh rằng nếu $m, n$ nguyên tố cùng nhau và $m - n$ lẻ thì $m^2 - n^2$, $2mn$ và $m^2 + n^2$ không có nhân tử chung.
:::

::: exercise exr:kumm-casus-x3-3x-1 {level=2}
Áp dụng công thức Cardano cho $x^3 - 3x + 1$. Chứng minh rằng $u^3 = \omega$, để $u$ là một căn bậc ba của một căn của đơn vị. Chọn $u = e^{2\pi i/9}$ và tìm ba nghiệm. So sánh với @ex:kumm-cyclic-cubic.
:::

::: exercise exr:kumm-norm-f9 {level=2}
Cho $\mathbb{F}_9 = \mathbb{F}_3[i]$ với $i^2 = -1$, và cho $\sigma$ là tự đẳng cấu Frobenius trên $\mathbb{F}_3$. Chứng minh rằng $N(\beta) = \beta^4$, và liệt kê các phần tử có chuẩn 1. Với mỗi phần tử đó, tìm $\gamma$ với $\beta = \gamma/\sigma(\gamma)$, như @thm:kumm-hilbert90 hứa hẹn.
:::

::: exercise exr:kumm-artin-schreier-fp {level=2}
Cho $p$ là một số nguyên tố và $a \in \mathbb{F}_p$ với $a \neq 0$. Chứng minh rằng $x^p - x - a$ bất khả quy trên $\mathbb{F}_p$, và trường phân rã của nó là $\mathbb{F}_{p^p}$. Chứng minh rằng phần tử sinh $\beta \mapsto \beta + 1$ của @prop:kumm-artin-schreier là một lũy thừa của tự đẳng cấu Frobenius, và tìm lũy thừa đó.
:::

::: exercise exr:kumm-compute-formulas {level=2 compute=true}
Dùng `Cubic` và `Ferrari` của gói `examples/A5/radicals` để giải các đa thức bậc ba $x^3 + x^2 - 2x + 5$ và $x^3 - 3x^2 + 7$ và các đa thức bậc bốn $x^4 + x^3 + x^2 + x + 1$ và $x^4 + 5x^2 + 4$. So sánh kết quả với `NewtonRoots`, như phép kiểm thử `TestAgainstNewton` làm. Với đa thức bậc bốn thứ nhất, kiểm tra rằng bốn nghiệm là các căn nguyên thủy bậc năm của đơn vị.
:::

::: exercise exr:kumm-lean-x5-minus-2 {level=2 lean=true}
Mathlib chứng minh rằng nhóm Galois của $x^n - a$ giải được trên mọi trường, trong bổ đề `gal_X_pow_sub_C_isSolvable`. Dùng nó để chứng minh rằng nhóm của $x^5 - 2$ trên $\mathbb{Q}$ giải được, đó là nhóm $F_{20}$ của @prop:kumm-x5-minus-2.

```lean
open Polynomial in
example : Group.IsSolvable ((X ^ 5 - C (2 : ℚ)).Gal) := by
  sorry
```
:::

::: lean exr:kumm-lean-x5-minus-2
:::

::: exercise exr:kumm-xp-minus-a {level=3}
Cho $K$ là một trường có đặc số 0, cho $p$ là một số nguyên tố và cho $a \in K$. Chứng minh rằng $x^p - a$ hoặc bất khả quy trên $K$, hoặc có một nghiệm trong $K$. (Cho $\alpha$ là một nghiệm trong một trường phân rã. Nếu $g$ là một nhân tử monic bậc $d$ với $0 < d < p$ thì hệ số tự do của nó là $\pm\eta\alpha^d$ với một căn bậc $p$ của đơn vị $\eta$. Dùng $ud + vp = 1$.)
:::

::: exercise exr:kumm-same-field {level=3}
Cho $p$ là một số nguyên tố, cho $K$ có đặc số 0 và chứa một căn nguyên thủy bậc $p$ của đơn vị, và cho $a, b \in K$ khác 0 và không phải lũy thừa bậc $p$ trong $K$. Cho $\alpha^p = a$ và $\beta^p = b$ trong một mở rộng nào đó. Chứng minh rằng $K(\alpha) = K(\beta)$ đúng khi $b = a^kc^p$ với một $c \in K$ và một $k$ nào đó với $1 \leq k < p$.
:::

::: exercise exr:kumm-casus {level=3}
Cho $K \subseteq \mathbb{R}$ là một trường, và cho $f \in K[x]$ là một đa thức bậc ba bất khả quy có ba nghiệm thực. Chứng minh rằng không nghiệm nào của $f$ nằm trong một mở rộng căn $R/K$ với $R \subseteq \mathbb{R}$. Vậy với một đa thức bậc ba bất khả quy, như $x^3 - 3x + 1$ của @exr:kumm-casus-x3-3x-1, không thể tránh đường vòng qua $\mathbb{C}$ của Cardano. Với đa thức bậc ba khả quy của @ex:kumm-bombelli thì có thể tránh, vì các nghiệm của nó nằm trong $\mathbb{Q}(\sqrt 3)$. (Thêm $\delta$ trước. Lấy một tháp căn nằm trong $\mathbb{R}$ với các số mũ nguyên tố, và trường đầu tiên mà trên đó $f$ có một nghiệm. Dùng @exr:kumm-xp-minus-a.)
:::

::: exercise exr:kumm-prime-degree {level=3}
Cho $p \geq 5$ là một số nguyên tố, và cho $f \in \mathbb{Q}[x]$ bất khả quy bậc $p$ có đúng $p - 2$ nghiệm thực. Chứng minh rằng một chu trình độ dài $p$ và một chuyển vị sinh ra $S_p$, như @exr:solv-generate-s5 làm với $p = 5$. Suy ra nhóm Galois của $f$ là $S_p$, và $f$ không giải được bằng căn thức. Áp dụng điều này cho $x^5 - 6x + 3$.
:::

::: exercise exr:kumm-ars-magna {level=4 source=cardano1545}
Trong Ars Magna [@cardano1545], Cardano đặt ra một bài toán mà chỉ phương pháp Ferrari giải được. Chia 10 thành ba phần lập thành cấp số nhân, sao cho tích của phần thứ nhất và phần thứ hai bằng 6.

1. Với phần ở giữa là $x$, chứng minh rằng các phần là $6/x$, $x$ và $x^3/6$, và $x^4 + 6x^2 + 36 = 60x$.
2. Tìm đa thức bậc ba theo $m$ của phương pháp Ferrari, nghiệm thực $m$ của nó với bốn chữ số thập phân, và hai nghiệm thực $x$.
:::

::: exercise exr:kumm-lagrange-quartic {level=4 source=lagrange1771}
Lagrange [@lagrange1771] giải phương trình bậc bốn qua ba giá trị của $x_1x_2 + x_3x_4$ dưới các hoán vị của các nghiệm. Cho $f = x^4 + px^2 + qx + r$ có các nghiệm $x_1, \dots, x_4$, và đặt $\varphi_1 = x_1x_2 + x_3x_4$, $\varphi_2 = x_1x_3 + x_2x_4$ và $\varphi_3 = x_1x_4 + x_2x_3$.

1. Chứng minh rằng $\varphi_i = p - \theta_i$, với $\theta_i$ như trong @thm:kumm-quartic.
2. Suy ra các $\varphi_i$ là các nghiệm của $z^3 - pz^2 - 4rz + 4pr - q^2$.
3. Chứng minh rằng nhóm con ổn định của $\varphi_1$ trong $S_4$ là một nhóm nhị diện cấp 8.
:::

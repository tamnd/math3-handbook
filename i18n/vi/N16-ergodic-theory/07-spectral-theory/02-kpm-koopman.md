---
title: "Toán tử nhớ được những gì"
source: content/N16-ergodic-theory/07-spectral-theory/02-kpm-koopman.md
source_hash: "4a3825ba"
translator: agent
reviewed_by: ""
---

Toán tử $U f = f \circ T$ của một hệ là một phép đẳng cự của $L^2(\mu)$, và nó là unita nếu $T$ khả nghịch (@prop:mps-koopman). Từ không gian Hilbert và toán tử này, bạn có thể tìm ra những tính chất nào của hệ?

::: definition def:kpm-spectral-isomorphism (Đẳng cấu phổ)
Một **đẳng cấu phổ** giữa các hệ $(X, \mathcal{B}, \mu, T)$ và $(Y, \mathcal{C}, \nu, S)$ là một ánh xạ unita $W : L^2(\nu) \to L^2(\mu)$ với $W U_S = U_T W$. Hai hệ là *đẳng cấu phổ* nếu có một ánh xạ như vậy.
:::

Điều này yếu hơn việc là cùng một hệ. Ta gọi hai hệ là *đẳng cấu sai khác các tập không* nếu có hai tập và một ánh xạ như sau. Các tập $X' \subseteq X$ và $Y' \subseteq Y$ đo được, có độ đo $1$, và $TX' \subseteq X'$, $SY' \subseteq Y'$. Ánh xạ $\varphi : X' \to Y'$ là một song ánh, đo được theo cả hai chiều, với
$$ \varphi_*\mu = \nu , \qquad \varphi(Tx) = S\varphi(x) \quad \text{với } x \in X' . $$ {#eq:kpm-isomorphic}
Chương 9 nghiên cứu quan hệ này. Nó cho một đẳng cấu phổ theo $Wg = g \circ \varphi$. Ánh xạ $W$ này là unita vì $\varphi_*\mu = \nu$ và $f = (f \circ \varphi^{-1}) \circ \varphi$, và $W U_S g = g \circ S \circ \varphi = g \circ \varphi \circ T = U_T W g$.

Các phép quay theo $\alpha$ và theo $-\alpha$ đẳng cấu qua $\varphi(x) = -x$. Ánh xạ nhân đôi và phép dịch Bernoulli một phía với các trọng số $(\frac12, \frac12)$ đẳng cấu qua các chữ số nhị phân (@prop:mps-digits).

::: proposition prop:kpm-spectral-properties (Các tính chất phổ)
Cho hai hệ đẳng cấu phổ, khả nghịch hay không và chuẩn hay không. Nếu một hệ là ergodic, trộn yếu hoặc trộn, thì hệ kia cũng vậy. Chúng có cùng các trị riêng, và các không gian của các hàm riêng có cùng số chiều.
:::

::: proof
Cho $W$ như trong @def:kpm-spectral-isomorphism. Nếu $U_S g = \lambda g$, thì $U_T W g = W U_S g = \lambda W g$, và điều tương tự đúng với $W^{-1}$. Vậy $W$ là một song ánh từ các hàm riêng của $S$ với trị riêng $\lambda$ lên các hàm riêng của $T$ với trị riêng này. Đây là khẳng định cuối.

Theo @thm:mps-ergodic-forms, một hệ là ergodic khi và chỉ khi không gian các hàm bất biến của nó trong $L^2$ có số chiều $1$. Theo @thm:wmx-eigenfunctions, nó trộn yếu khi và chỉ khi các hằng số là các hàm riêng duy nhất của nó, tức là khi nó ergodic và không có trị riêng nào ngoài $1$.

Cho $S$ là trộn. Khi đó cả hai hệ đều ergodic, nên $W$ đưa các hằng số tới các hằng số. Vậy nó đưa phần bù trực giao của chúng tới phần bù trực giao của các hằng số trong $L^2(\mu)$. Theo @prop:wmx-dense-family, một hệ là trộn khi và chỉ khi $\langle U^n f, h \rangle \to 0$ với mọi $f, h$ trong phần bù này. Ánh xạ $W$ bảo toàn điều kiện đó.
:::

Một tính chất được truyền qua các đẳng cấu phổ gọi là một tính chất phổ. Một phép quay vô tỉ có trị riêng $e^{2\pi i\alpha}$, còn ánh xạ con mèo chỉ có trị riêng $1$, nên chúng không đẳng cấu phổ. Ánh xạ nhân đôi cũng không đẳng cấu phổ với ánh xạ con mèo: trong hai ánh xạ này, chỉ ánh xạ con mèo có toán tử $U$ là unita.

::: pitfall pit:kpm-spectral
Một đẳng cấu phổ là một ánh xạ giữa các hàm, và nó không nhất thiết đến từ một ánh xạ giữa các điểm. Toán tử $U_T$ thỏa mãn $U_T(fg) = U_T f \cdot U_T g$, nhưng $W$ không nhất thiết bảo toàn các tích. @sec:kpm-lebesgue chứng tỏ rằng các phép dịch Bernoulli hai phía với các trọng số $(\frac12, \frac12)$ và $(\frac13, \frac13, \frac13)$ đẳng cấu phổ. Chúng không đẳng cấu sai khác các tập không, vì chúng có entropy khác nhau (Chương 8).
:::

Nếu $W$ bảo toàn các tích của các hàm bị chặn, và các không gian là chuẩn, thì $W$ đúng là đến từ một đẳng cấu (@exr:kpm-multiplicative).

::: check chk:kpm-koopman
1. Vì sao các phép quay theo $\frac14$ và theo $\frac34$ đẳng cấu với nhau?
2. Phép quay của đường tròn theo $\frac14$ có đẳng cấu phổ với hệ tuần hoàn $x \mapsto x + 1$ trên $\{0, 1, 2, 3\}$ với các trọng số bằng nhau không?
3. Tính chất “$U_T$ là unita” có phải là một tính chất phổ không? Còn tính chất “$T$ khả nghịch” thì sao?
:::

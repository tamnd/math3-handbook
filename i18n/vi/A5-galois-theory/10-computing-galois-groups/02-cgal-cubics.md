---
title: Đa thức bậc ba
source: content/A5-galois-theory/10-computing-galois-groups/02-cgal-cubics.md
source_hash: "cad3c84c"
translator: agent
reviewed_by: ""
---

Một đa thức bậc ba bất khả quy có nhóm tác động bắc cầu lên ba nghiệm của nó (@prop:ftgt-transitive). Cấp của một nhóm bắc cầu bậc 3 chia hết cho 3, vì quỹ đạo của một nghiệm có 3 phần tử. Các nhóm con của $S_3$ có cấp chia hết cho 3 là $A_3$ và $S_3$. Vậy @thm:cgal-discriminant-square quyết định giữa hai nhóm này.

::: theorem thm:cgal-cubic (Nhóm của một đa thức bậc ba) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $K$ có đặc số 0, và cho $f \in K[x]$ là một đa thức bậc ba bất khả quy với các nghiệm $\alpha_1, \alpha_2, \alpha_3$ và biệt thức $\Delta$. Khi đó $L = K(\alpha_1, \sqrt\Delta)$ là trường phân rã của $f$, và
$$ \operatorname{Gal}(f) = \begin{cases} A_3, & \text{nếu } \Delta \text{ là một bình phương trong } K, \text{ và khi đó } [L : K] = 3, \\ S_3, & \text{trong trường hợp còn lại, và khi đó } [L : K] = 6 . \end{cases} $$
:::

::: proof
Nhóm $G$ là $A_3$ hoặc $S_3$, theo các nhận xét ở trên, và @thm:cgal-discriminant-square, phần 2, cho biết là nhóm nào. Theo @thm:ftgt-fundamental, $[L : K] = \lvert G\rvert$.

Về các phần tử sinh, viết $f = a(x - \alpha_1)(x - \alpha_2)(x - \alpha_3)$ và $\delta = (\alpha_1 - \alpha_2)(\alpha_1 - \alpha_3)(\alpha_2 - \alpha_3)$. Khi đó $f'(\alpha_1) = a(\alpha_1 - \alpha_2)(\alpha_1 - \alpha_3)$, nên
$$ \alpha_2 - \alpha_3 = \frac{a\delta}{f'(\alpha_1)}, \qquad \alpha_2 + \alpha_3 = -\frac{b}{a} - \alpha_1 , $$
trong đó $b$ là hệ số của $x^2$. Cả hai nằm trong $K(\alpha_1, \delta)$, nên $\alpha_2$ và $\alpha_3$ cũng vậy, và $L = K(\alpha_1, \delta)$. Cuối cùng $K(\alpha_1, \delta) = K(\alpha_1, \sqrt\Delta)$, vì $\sqrt\Delta = \pm a^2\delta$.
:::

Vậy với một đa thức bậc ba, phép thử ngắn gọn: kiểm tra rằng $f$ không có nghiệm trong $K$, tính $\Delta$, và hỏi nó có phải là một bình phương không.

::: example ex:cgal-cubic-groups (Hai đa thức bậc ba từ Chương 2)
Trong Chương 2, @sec:splf-splitting đã so sánh $x^3 - 2$ với $x^3 - 3x + 1$ và hứa rằng biệt thức phân biệt được chúng. Cả hai đều bất khả quy trên $\mathbb{Q}$: chúng không có nghiệm trong số $\pm 1, \pm 2$.

1. $x^3 - 3x + 1$ có $\Delta = 81 = 9^2$, nên nhóm của nó là $A_3$ và $L = \mathbb{Q}(\alpha_1)$ có bậc 3. Các nghiệm là $2\cos(2\pi k/9)$ với $k = 1, 2, 4$, vì $(2\cos t)^3 - 3(2\cos t) = 2\cos 3t$ và $2\cos(2\pi k/3) = -1$. Ánh xạ $\alpha \mapsto \alpha^2 - 2$ biến $2\cos t$ thành $2\cos 2t$, nên nó biến mỗi nghiệm thành một nghiệm khác, và nó sinh ra nhóm. Trường $L$ là trường con thực $\mathbb{Q}(\zeta_9 + \zeta_9^{-1})$ của trường chia đường tròn thứ chín (@thm:cycl-galois-group).
2. $x^3 - 2$ có $\Delta = -108 = (6\sqrt{-3})^2$. Đây không phải là một bình phương trong $\mathbb{Q}$, nên nhóm của nó là $S_3$, như @prop:splf-cbrt2-s3 đã tìm bằng tay. Trường cố định của $A_3$ là $\mathbb{Q}(\sqrt{-3}) = \mathbb{Q}(\omega)$, với $\omega = e^{2\pi i/3}$, chính là trường mà @prop:ftgt-s3 gắn với $\langle\rho\rangle$.
:::

Số nghiệm thực không quyết định nhóm: $x^3 - 3x + 1$ có ba nghiệm thực, còn $x^3 - 2$ có một. Cả hai nhóm, cùng với dàn trường con của chúng, có trong @fig:cgal-cubic-lattices. Trong mỗi trường hợp, $\sqrt\Delta$ đánh dấu trường cố định của $G \cap A_3$.

::: figure fig:cgal-cubic-lattices {fig=a5-cgal-cubic-lattices width=0.95}
Các nhóm con của $G$ và các trường con của $L$ với hai đa thức bậc ba. Trái: $x^3 - 3x + 1$, với $\sqrt\Delta = 9 \in \mathbb{Q}$, nên $G = A_3$ và không có trường nào nằm thật sự giữa $\mathbb{Q}$ và $L$. Phải: $x^3 - 2$, với $\sqrt\Delta = 6\sqrt{-3}$, nên $G = S_3$ và $A_3$ ứng với $\mathbb{Q}(\sqrt{-3})$, vẽ bằng màu nhấn. Ba trường bậc ba của dàn bên phải được bỏ qua.
:::

Một biệt thức dương cho ba nghiệm thực nhưng không nhất thiết là một bình phương. Đa thức bậc ba $x^3 - 4x + 2$ bất khả quy theo tiêu chuẩn Eisenstein tại 2, và $\Delta = 256 - 108 = 148 = 2^2 \cdot 37$. Vậy nó có ba nghiệm thực và nhóm $S_3$.

::: pitfall pit:cgal-cubic-reducible (Đa thức bậc ba phải bất khả quy)
Phép thử cần $f$ bất khả quy. Đa thức bậc ba $x^3 - x = x(x - 1)(x + 1)$ có $\Delta = -4(-1)^3 = 4 = 2^2$, một bình phương, nhưng nhóm của nó tầm thường, không phải $A_3$. Đa thức bậc ba $x(x^2 - 2)$ có $\Delta = 32$, không phải một bình phương, và nhóm của nó có cấp 2, không phải 6. Với một đa thức bậc ba khả quy, nhóm là nhóm của nhân tử bậc hai của nó.
:::

Càng có nhiều ví dụ, các đa thức bậc ba cyclic càng nổi bật. Trong sáu đa thức bậc ba của @ex:cgal-cubic-discriminants, ba đa thức có biệt thức là bình phương: $x^3 - 3x + 1$, $x^3 - 7x + 7$ và $x^3 + x^2 - 2x - 1$. Mỗi đa thức trong số đó có ba nghiệm thực, và điều này là tất yếu: một trường bậc ba cyclic chứa một nghiệm thì chứa cả ba, và một nghiệm thực làm cho nó là một trường thực.

::: check chk:cgal-cubics
1. Tìm nhóm của $x^3 - 3x - 1$ trên $\mathbb{Q}$.
2. Tìm nhóm của $x^3 - 2$ trên $\mathbb{Q}(\sqrt{-3})$.
3. Có một đa thức bậc ba bất khả quy trên $\mathbb{Q}$ với $\Delta < 0$ và nhóm $A_3$ không?
:::

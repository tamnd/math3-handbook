---
title: "Các lớp của Mahler"
source: content/T8-diophantine-approximation/03-liouville-e-pi/08-dliu-classes.md
source_hash: "d60a54cf"
translator: agent
reviewed_by: ""
---

Các phân số là nghiệm của các đa thức hệ số nguyên bậc $1$. Mahler phân loại các số thực theo giá trị của các đa thức hệ số nguyên thuộc mọi bậc. Nếu $\lvert P(\xi)\rvert$ nhỏ và khác $0$, thì các hệ số của $P$ phải lớn đến mức nào?

Độ cao $H(P)$ của một đa thức hệ số nguyên $P$ là giá trị tuyệt đối lớn nhất của các hệ số của nó. Với một số thực $\xi$ và $n \geq 1$, gọi $w_n(\xi) \in [0, \infty]$ là cận trên đúng của các $w \geq 0$ mà với chúng
$$ 0 < \lvert P(\xi)\rvert < H(P)^{-w} $$ {#eq:dliu-mahler}
đúng với vô hạn đa thức hệ số nguyên $P$ có bậc không quá $n$, và là $0$ nếu không có $w$ nào như vậy. Đặt $w(\xi) = \limsup_{n \to \infty}w_n(\xi)/n$.

::: definition def:dliu-mahler-classes (Các lớp của Mahler)
Một số thực $\xi$ là

- một số $A$ nếu $w(\xi) = 0$;
- một số $S$ nếu $0 < w(\xi) < \infty$;
- một số $T$ nếu $w(\xi) = \infty$ và $w_n(\xi) < \infty$ với mọi $n$;
- một số $U$ nếu $w_n(\xi) = \infty$ với một $n$ nào đó.
:::

Một số thực thuộc đúng một lớp, vì $w_n(\xi) = \infty$ cho $w_{n'}(\xi) = \infty$ với mọi $n' \geq n$. Các số $A$ là các số đại số thực [@ooto2019]. Các số Liouville thuộc lớp cuối cùng.

::: proposition prop:dliu-u-numbers (Bậc một) {lean="none: Mathlib has no classes of Mahler"}
Cho $\xi$ vô tỉ. Khi đó $w_1(\xi) = \mu(\xi) - 1$. Nói riêng, mỗi số Liouville là một số $U$.
:::

::: proof
Cho $P = qx - p$ với $q \geq 1$ và $\lvert P(\xi)\rvert < 1$. Khi đó $\lvert P(\xi)\rvert = q\lvert\xi - p/q\rvert$, và $q \leq H(P) \leq (\lvert\xi\rvert + 1)q$. Vậy sai khác một thừa số hằng, $H(P)$ là $q$. Hằng số này không làm thay đổi số mũ, vì $H(P)$ không bị chặn trong cả hai bài toán.

Nếu $\nu < \mu(\xi)$ và $\nu > 1$, thì vô hạn $p/q$ tối giản thỏa mãn $q\lvert\xi - p/q\rvert < q^{-(\nu-1)}$. Vậy $w_1(\xi) \geq \mu(\xi) - 1$.

Ngược lại, cho $w > 0$, và giả sử vô hạn $P$ có bậc không quá $1$ thỏa mãn @eq:dliu-mahler. Các hằng số không thỏa mãn nó, vì giá trị tuyệt đối của chúng ít nhất là $1$. Lấy $-P$ thay cho $P$ nếu cần, ta có thể giả sử $q \geq 1$. Viết $P = kP_0$ với $k \geq 1$ và các hệ số của $P_0$ nguyên tố cùng nhau. Khi đó $P_0$ cũng thỏa mãn @eq:dliu-mahler. Nếu chỉ có hữu hạn $P_0$ xuất hiện, thì một trong chúng xuất hiện với vô hạn $k$. Nhưng $\lvert P_0(\xi)\rvert < k^{-1-w}H(P_0)^{-w}$ không thể đúng với mọi $k$ này, vì $P_0(\xi) \neq 0$. Vậy có vô hạn phân số tối giản, và $\mu(\xi) \geq w + 1$.

Với một số Liouville, $\mu(\xi) = \infty$ theo @prop:dliu-measure-exponent, nên $w_1(\xi) = \infty$.
:::

Lớp nào là lớp điển hình? Theo @thm:dliu-residual-null, hầu như không có số nào là số Liouville. Còn có một điều mạnh hơn nhiều.

::: theorem thm:dliu-almost-s (Hầu mọi số là số $S$, phát biểu mà không chứng minh) {lean="none: not in Mathlib"}
Hầu mọi số thực, theo nghĩa của độ đo Lebesgue, là số $S$.
:::

::: theorem thm:dliu-e-s (Popken, phát biểu mà không chứng minh) {lean="none: not in Mathlib"}
Số $e$ là một số $S$.
:::

Cả hai nằm trong phần mở đầu của [@ooto2019], cùng với các nguồn. Định lý thứ nhất thuộc về lý thuyết của Mahler [@mahler1932], và định lý thứ hai đến từ công trình của Popken [@popken1929]. Lớp của một số là ổn định. Hai số thực siêu việt thuộc cùng một lớp nếu chúng thỏa mãn một phương trình đa thức $P(x, y) = 0$ với hệ số nguyên, $P \neq 0$ [@ooto2019]. Vì $L$ là một số $U$ và $e$ là một số $S$, không có phương trình nào như vậy giữa $e$ và hằng số Liouville. Các số $T$ đầu tiên được Schmidt tìm ra, hơn ba mươi năm sau định nghĩa của Mahler.

::: remark rem:dliu-transcendence-measure (Độ đo tính siêu việt)
Cho $\xi$ siêu việt. Một **độ đo tính siêu việt** (measure of transcendence) của $\xi$ là một cận dưới $\lvert P(\xi)\rvert \geq \Phi(n, H)$ với một hàm $\Phi > 0$. Cận này đúng với mọi đa thức hệ số nguyên $P \neq 0$ có bậc không quá $n$ và độ cao không quá $H$. Với $n = 1$, nó chứa một độ đo tính vô tỉ. Bất đẳng thức @eq:dliu-eta cho một hàm như vậy với $\xi = e$. Ta chia mỗi $P$ trong số hữu hạn các $P$ cho một lũy thừa của $x$, chọn số nguyên tố cho nó như ở trước @eq:dliu-eta, và lấy cận nhỏ nhất. Mahler cũng đưa ra các cận tường minh cho phép xấp xỉ $\pi$ [@mahler1953].
:::

::: check chk:dliu-classes
1. Cho $\xi$ là một số đại số thực bậc $2$. Lớp nào chứa nó, và $w_1(\xi)$ bằng bao nhiêu?
2. Số $\pi$ có phải là một số $U$ nhờ một đa thức bậc $1$ không? Dùng @cor:dliu-pi-measure.
3. Số $L + e$ có thể là số đại số không?
:::

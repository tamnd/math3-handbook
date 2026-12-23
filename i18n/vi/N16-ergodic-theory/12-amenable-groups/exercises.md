---
title: "Bài tập"
source: content/N16-ergodic-theory/12-amenable-groups/exercises.md
source_hash: "e95be4cc"
translator: agent
reviewed_by: ""
---

::: exercise exr:flr-intervals {level=1}
Chứng minh rằng các khoảng $[0, n)$ và các khoảng $[n^2, n^2 + n]$ với $n \ge 1$ là hai dãy Følner của $\mathbb{Z}$.
:::

::: exercise exr:flr-finite {level=1}
Cho $\Gamma$ là một nhóm hữu hạn. Tìm mọi trung bình bất biến trên $\Gamma$.
:::

::: exercise exr:flr-sphere {level=1}
Có bao nhiêu phần tử của nhóm tự do trên $a$ và $b$ có đúng $n$ chữ cái? Từ đó tính số phần tử của hình cầu $B_n$.
:::

::: exercise exr:flr-diagonal {level=1}
Tỉ lệ của hình vuông $[0, n)^2$ bị thay đổi bởi bước $(1, 1)$ là bao nhiêu?
:::

::: exercise exr:flr-not-tempered {level=2}
Chứng minh rằng các khoảng $F_n = [n^2, n^2 + n]$ không phải là một dãy ôn hòa.
:::

::: exercise exr:flr-tempered-subsequence {level=2}
Chứng minh rằng mỗi dãy Følner có một dãy con ôn hòa.
:::

::: exercise exr:flr-subexponential {level=2}
Cho $S$ là một tập hữu hạn sinh ra $\Gamma$ và chứa phần tử nghịch đảo của mỗi phần tử của nó, và gọi $B_n$ là các hình cầu của nó. Giả sử với mỗi $c > 1$ ta có $\lvert B_n \rvert \le c^n$ với mọi $n$ đủ lớn. Chứng minh rằng một dãy con của các hình cầu là một dãy Følner.
:::

::: exercise exr:flr-translates {level=2}
Cho $(F_n)$ là một dãy Følner, và cho $g_1, g_2, \dots$ là các phần tử bất kỳ của $\Gamma$. Chứng minh rằng $(F_ng_n)$ là một dãy Følner.
:::

::: exercise exr:flr-two-rotations {level=2}
Cho $T_{(i,j)}x = x + i\alpha + j\beta$ trên đường tròn $\mathbb{T}$ với độ đo Lebesgue. Chứng minh rằng tác động này của $\mathbb{Z}^2$ là ergodic khi và chỉ khi $\alpha$ hoặc $\beta$ vô tỉ.
:::

::: exercise exr:flr-lamplighter {level=3}
Gọi $B_n$ là các hình cầu của nhóm người thắp đèn ứng với danh sách $t, t^{-1}, a$. Chứng minh rằng $\lvert B_{2n} \rvert \ge 2^n$, và các hình cầu không phải là một dãy Følner.
:::

::: exercise exr:flr-sl2 {level=3}
Chứng minh rằng $\mathrm{SL}_2(\mathbb{Z})$ không phải là amenable. Gợi ý: đặt $A = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}$ và $B = \begin{pmatrix} 1 & 0 \\ 2 & 1 \end{pmatrix}$. Các lũy thừa của $A$ làm gì với các vectơ có $\lvert x \rvert < \lvert y \rvert$?
:::

::: exercise exr:flr-heisenberg {level=3}
Cho $\Gamma$ là nhóm các ma trận nguyên tam giác trên $3 \times 3$ với các số $1$ trên đường chéo. Viết $(x, y, z)$ cho ma trận có hàng thứ nhất $1, x, z$ và hàng thứ hai $0, 1, y$. Tìm các hình hộp $0 \le x, y < n$, $0 \le z < h_n$ tạo thành một dãy Følner, và tính tỉ lệ bị thay đổi ứng với ba phần tử sinh.
:::

::: exercise exr:flr-ledrappier-patterns {level=3}
Chứng minh rằng các điểm của hệ Ledrappier có đúng $2^{2n-1}$ mẫu trên hình vuông $[0, n)^2$, mỗi mẫu với cùng một xác suất. Cho $\zeta$ là một phân hoạch hữu hạn của $X$, và gọi $\zeta^F$ là phân hoạch mịn chung của các $T_u^{-1}\zeta$ với $u \in F$. Chứng minh rằng $\frac{1}{n^2} H(\zeta^{[0, n)^2}) \to 0$.
:::

::: exercise exr:flr-uniform {level=3}
Cho nhóm amenable $\Gamma$ tác động bằng các phép đồng phôi lên không gian mêtric compact $X$, và giả sử chỉ có một độ đo xác suất bất biến $\mu$. Chứng minh rằng với mỗi dãy Følner và mỗi $f \in C(X)$ ta có $A_{F_n}f \to \int f \, d\mu$ đều trên $X$.
:::

::: exercise exr:flr-lindenstrauss {level=4 source=lindenstrauss2001}
Cho $(F_n)$ là một dãy Følner của $\Gamma$. Ta nói rằng cận yếu đúng nếu có một $C$ sao cho $\mu\{ \sup_n A_{F_n}\lvert f \rvert > \lambda \} \le \frac C\lambda \lVert f \rVert_1$ với mỗi tác động của $\Gamma$ bảo toàn một độ đo xác suất $\mu$, mỗi $f \in L^1(\mu)$ và mỗi $\lambda > 0$.

1. Chứng minh cận yếu nếu $F_1 \subseteq F_2 \subseteq \cdots$ và $\lvert F_n^{-1}F_n \rvert \le C \lvert F_n \rvert$ với mọi $n$.
2. Chứng minh @thm:flr-lindenstrauss cho mỗi dãy mà cận yếu đúng.
:::

::: exercise exr:flr-intermediate {level=4 source=grigorchuk1985}
Cho $a$ đổi chữ cái đầu tiên của mỗi từ hữu hạn gồm các chữ cái $0$ và $1$. Định nghĩa $b, c, d$ bởi $b(0w) = c(0w) = 0a(w)$, $d(0w) = 0w$, $b(1w) = 1c(w)$, $c(1w) = 1d(w)$ và $d(1w) = 1b(w)$. Cả bốn ánh xạ đều đưa từ rỗng tới chính nó. Gọi $G$ là nhóm mà chúng sinh ra, với các hình cầu $B_n$. Gọi $H$ là nhóm con các phần tử không làm thay đổi chữ cái đầu tiên của mỗi từ. Với $g \in H$ ta viết $g(0w) = 0g_0(w)$ và $g(1w) = 1g_1(w)$.

1. Chứng minh $a^2 = b^2 = c^2 = d^2 = 1$ và $bc = d$, $cd = b$, $db = c$. Chứng minh rằng $g \mapsto (g_0, g_1)$ là một đồng cấu đơn ánh từ $H$ vào $G \times G$, và tính ảnh của $b, c, d, aba, aca, ada$.
2. Cho $0 < \eta < 1$ và $\eta^3 + \eta^2 + \eta = 2$. Cho các chữ cái $a, b, c, d$ các trọng số $1 - \eta^3, \eta^3, 1 - \eta^2, 1 - \eta$, và gọi $\lVert g \rVert$ là trọng số nhỏ nhất của một từ biểu diễn $g$. Chứng minh $\lVert g_0 \rVert + \lVert g_1 \rVert \le \eta (\lVert g \rVert + 1 - \eta^3)$ với $g \in H$. Suy ra rằng $\lvert B_n \rvert$ tăng chậm hơn mọi hàm mũ.
3. Chứng minh rằng $\lvert B_n \rvert$ tăng nhanh hơn mọi lũy thừa của $n$. Gợi ý: gọi $N$ là nhóm con chuẩn tắc nhỏ nhất chứa $b$. Chỉ số của nó không quá $8$, và ảnh của $H$ chứa $N \times N$.
:::

::: exercise exr:flr-shares {level=2 compute=true}
Tính số phần tử và tỉ lệ bị thay đổi của các hình cầu của nhóm người thắp đèn ứng với danh sách $t, t^{-1}, a$ và các bán kính tới $12$.
:::

::: exercise exr:flr-lean {level=2 lean=true}
Cho $n \ge 1$ và $F = [0, n) \subset \mathbb{Z}$. Phát biểu và chứng minh trong Lean rằng $\lvert (F + 1) \triangle F \rvert / \lvert F \rvert = \frac2n$.
:::

## Cùng trao đổi

Các hình cầu của nhóm người thắp đèn không phải là một dãy Følner. Từ đó có suy ra rằng nhóm này không phải là amenable không? Trong một nhóm khác, tỉ lệ bị thay đổi của hình cầu bán kính $1000$ là $0.01$. Từ đó có suy ra rằng nhóm này là amenable không?

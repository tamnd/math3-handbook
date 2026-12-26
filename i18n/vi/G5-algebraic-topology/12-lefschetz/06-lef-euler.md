---
title: "Điểm bất động và đặc trưng Euler"
source: content/G5-algebraic-topology/12-lefschetz/06-lef-euler.md
source_hash: "c7c31e81"
translator: agent
reviewed_by: ""
---

Với một ánh xạ đồng luân với ánh xạ đồng nhất, số Lefschetz là đặc trưng Euler. Vậy định lý trở thành các khẳng định về $\chi$: về các ánh xạ di chuyển mọi điểm, về các dòng, và về các tác động tự do của các nhóm.

## Các ánh xạ đồng luân với ánh xạ đồng nhất

Với một co rút $X$ của một phức đơn hình hữu hạn, đặt $\chi(X) = \sum_k (-1)^k b_k(X)$. Theo @eq:cell-euler-betti, đây là đặc trưng Euler của @def:cell-euler khi $X$ là một phức CW hữu hạn.

::: theorem thm:lef-euler (Các ánh xạ đồng luân với ánh xạ đồng nhất) {lean="none: chứng minh cần định lý điểm bất động Lefschetz, mà Mathlib không có"}
Cho $X$ là một co rút của một phức đơn hình hữu hạn, và cho $f \colon X \to X$ đồng luân với ánh xạ đồng nhất. Nếu $\chi(X) \neq 0$ thì $f$ có một điểm bất động. Đặc biệt, nếu một đa tạp đóng $M$ có một ánh xạ đồng luân với ánh xạ đồng nhất mà không có điểm bất động thì $\chi(M) = 0$.
:::

::: proof
Theo các phần 1 và 2 của @prop:lef-homotopy-invariance, $L(f) = L(\mathrm{id}) = \chi(X)$. Áp dụng @thm:lef-lefschetz. Một đa tạp đóng là compact, nên nó là một co rút của một phức đơn hình hữu hạn theo sự kiện được dẫn ở Mục 12.4.
:::

Mặt xuyến có $\chi = 0$ và các phép tịnh tiến của Mục 12.1 di chuyển mọi điểm. Mặt cầu $S^{2n}$ có $\chi = 2$, nên mỗi ánh xạ đồng luân với ánh xạ đồng nhất có một điểm bất động. Một mặt đóng định hướng được $M_g$ với $g \ge 2$ có $\chi = 2 - 2g < 0$, nên điều tương tự cũng đúng ở đó. Hopf chứng minh một chiều đảo cho các đa tạp trơn đóng liên thông: nếu $\chi(M) = 0$ thì có một trường tiếp xúc không có không điểm [@hopf1927]. Dời mỗi điểm một đoạn ngắn dọc theo trường đó cho một ánh xạ đồng luân với ánh xạ đồng nhất mà không có điểm bất động.

## Các dòng

Một dòng trên một không gian $X$ là một ánh xạ $\varphi \colon X \times \mathbb{R} \to X$, viết là $\varphi_t(x)$, với $\varphi_0 = \mathrm{id}$ và $\varphi_{s + t} = \varphi_s \circ \varphi_t$. Một điểm $x$ là điểm dừng nếu $\varphi_t(x) = x$ với mọi $t$. Các nghiệm của một phương trình vi phân ôtônôm trên một đa tạp compact cho một dòng, và các điểm dừng của nó là các không điểm của trường.

::: corollary cor:lef-flow (Dòng và đặc trưng Euler) {lean="none: chứng minh cần định lý điểm bất động Lefschetz, mà Mathlib không có"}
Cho $X$ là một co rút của một phức đơn hình hữu hạn với $\chi(X) \neq 0$. Khi đó mỗi dòng trên $X$ có một điểm dừng.
:::

::: proof
Mỗi $\varphi_t$ đồng luân với $\varphi_0 = \mathrm{id}$, qua $s \mapsto \varphi_{s t}$. Theo @thm:lef-euler, tập $F_k$ các điểm bất động của $\varphi_{1/2^k}$ khác rỗng. Nó đóng, vì là tập nơi hai ánh xạ vào một không gian Hausdorff trùng nhau. Một điểm bất động của $\varphi_{1/2^{k+1}}$ cũng bất động dưới $\varphi_{1/2^k} = \varphi_{1/2^{k+1}} \circ \varphi_{1/2^{k+1}}$, nên $F_{k+1} \subseteq F_k$. Không gian $X$ compact, nên có một điểm $x$ nằm trong mọi $F_k$. Khi đó $\varphi_t(x) = x$ với mọi số nhị phân hữu hạn $t = m / 2^k$ với $m \in \mathbb{Z}$. Các số nhị phân hữu hạn trù mật trong $\mathbb{R}$, và $t \mapsto \varphi_t(x)$ liên tục, nên $\varphi_t(x) = x$ với mọi $t$.
:::

Vậy một dòng trên mặt xuyến có thể không có điểm dừng, như dòng $\varphi_t(x) = x + t c$ của @fig:lef-flow cho thấy, còn một dòng trên $S^2$ hay trên $M_2$ thì không thể. Với $S^{2n}$, đây lại là định lý quả cầu lông, với dòng thay cho trường. Một trường $v$ trên $S^{2n}$ không có không điểm cũng sẽ cho $f(x) = (x + v(x)) / |x + v(x)|$, đồng luân với ánh xạ đồng nhất qua $(x + s v(x)) / |x + s v(x)|$. Một điểm bất động của $f$ sẽ cần $v(x)$ song song với $x$, nên $v(x) = 0$. Khi đó $L(f) = \chi(S^{2n}) = 2$ mâu thuẫn với @thm:lef-lefschetz.

::: figure fig:lef-flow {fig=g5-lef-flow width=0.85}
(a) Dòng $\varphi_t(x) = x + t c$ trên mặt xuyến $\mathbb{R}^2 / \mathbb{Z}^2$, với $c = (1, \sqrt{2})$, được vẽ trên hình vuông đơn vị. Mỗi quỹ đạo là một đường thẳng có hệ số góc $\sqrt{2}$, và không điểm nào là điểm dừng. (b) Dòng của trường $v(x) = (-x_2, x_1, 0)$ trên $S^2$, quay quanh trục thẳng đứng. Hai cực là các điểm dừng, như @cor:lef-flow đòi hỏi vì $\chi(S^2) = 2$.
:::

## Tác động tự do của các nhóm hữu hạn

Một nhóm $G$ tác động tự do lên $X$ nếu $g x \neq x$ với mọi $x$ và mọi $g \neq 1$. Khi đó mỗi ánh xạ $x \mapsto g x$ với $g \neq 1$ không có điểm bất động. Nếu $G$ hữu hạn và $X$ Hausdorff thì ánh xạ thương $X \to X / G$ là một ánh xạ phủ (@lem:covr-finite-free).

::: proposition prop:lef-free-action (Tác động tự do) {lean="none: chứng minh cần định lý điểm bất động Lefschetz, mà Mathlib không có"}
Cho một nhóm hữu hạn $G$ tác động tự do lên một co rút $X$ của một phức đơn hình hữu hạn.

1. Với mỗi $g \neq 1$, ánh xạ $x \mapsto g x$ có $L(g) = 0$.
2. Cho $X$ là một phức CW hữu hạn liên thông. Giả sử mỗi $g \in G$ biến mỗi ô lên một ô, và không $g \neq 1$ nào biến một ô lên chính nó. Khi đó $X / G$ là một phức CW hữu hạn có các ô là ảnh của các ô của $X$, và $\chi(X) = |G| \, \chi(X / G)$.
3. Nếu $X = S^{2n}$ với $n \ge 1$ thì $|G| \le 2$. Vậy một nhóm có cấp ít nhất $3$ không có tác động tự do nào lên $S^{2n}$.
:::

::: proof
Phần 1 là @thm:lef-lefschetz. Ở phần 2, $G$ hoán vị các ô $n$ chiều của $X$, và mỗi quỹ đạo có $|G|$ ô, vì không $g \neq 1$ nào cố định một ô. Ta thừa nhận rằng các quỹ đạo là các ô của một cấu trúc CW trên $X / G$. Vậy $X / G$ có $c_n / |G|$ ô số chiều $n$, trong đó $c_n$ đếm các ô $n$ chiều của $X$, và công thức suy ra. Nó khớp với @prop:cell-covering-euler cho phép phủ $X \to X / G$ có $|G|$ lá. Với phần 3, mỗi $g$ tác động bằng một đồng phôi của $S^{2n}$, có bậc $\pm 1$. Theo phần 1 và @eq:lef-sphere, $0 = L(g) = 1 + \deg g$ với $g \neq 1$, nên $\deg g = -1$. Ánh xạ $g \mapsto \deg g$ từ $G$ vào $\{ \pm 1 \}$ là một đồng cấu theo @thm:cell-degree-properties, và hạt nhân của nó là $\{ 1 \}$. Vậy $|G| \le 2$.
:::

Ánh xạ xuyên tâm cho một tác động tự do của $\mathbb{Z}/2$ lên $S^{2n}$, với thương $\mathbb{R}P^{2n}$. Với cấu trúc CW gồm hai ô ở mỗi số chiều, được ánh xạ xuyên tâm đổi chỗ cho nhau, phần 2 thành $2 = 2 \cdot 1$. Với các mặt cầu chiều lẻ, cận này không còn đúng: $\mathbb{Z}/m$ tác động tự do lên $S^3 \subseteq \mathbb{C}^2$ bởi $(z_1, z_2) \mapsto (\zeta z_1, \zeta z_2)$ với $\zeta = e^{2 \pi i / m}$, với một không gian thấu kính làm thương (@eq:covr-lens-action). Ở đó mỗi $g$ có bậc $1$ và $L(g) = 1 - 1 = 0$.

::: check chk:lef-euler
1. Những mặt đóng định hướng được nào có một dòng không có điểm dừng?
2. Hãy chứng minh rằng $\mathbb{Z}/2 \times \mathbb{Z}/2$ không có tác động tự do nào lên $S^2$.
3. Cho $\mathbb{Z}/3$ tác động tự do lên một phức CW hữu hạn liên thông $X$, với mỗi phần tử biến mỗi ô lên một ô. Hãy chứng minh rằng $3$ chia hết $\chi(X)$.
:::

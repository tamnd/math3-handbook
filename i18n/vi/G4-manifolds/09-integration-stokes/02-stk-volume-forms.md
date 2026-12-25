---
title: Dạng thể tích và định hướng biên
source: content/G4-manifolds/09-integration-stokes/02-stk-volume-forms.md
source_hash: "a7990868"
translator: agent
reviewed_by: ""
---

Dạng diện tích $\omega_p(v, w) = \det(p, v, w)$ của $S^2$ (@eq:dfm-area-form) là dương trên một cơ sở $(v, w)$ của $T_pS^2$ đúng khi cơ sở đó quay ngược chiều kim đồng hồ khi nhìn từ bên ngoài. Vậy một dạng duy nhất, không bằng $0$ tại đâu cả, ghi lại định hướng hướng ra ngoài tại mọi điểm cùng một lúc. Mục này chỉ ra rằng mọi định hướng đều đến từ một dạng như vậy, rồi định hướng biên của một đa tạp.

## Dạng thể tích

::: definition def:stk-volume-form (Dạng thể tích)
Một **dạng thể tích** trên một đa tạp $M$ có số chiều $n \ge 1$ là một $n$-dạng $\mu \in \Omega^n(M)$ với $\mu_p \ne 0$ tại mỗi điểm $p$. Nó là dương đối với một định hướng của $M$ nếu $\mu_p(v_1, \dots, v_n) > 0$ với mỗi cơ sở dương của mỗi $T_pM$.
:::

::: lean def:stk-volume-form
:::

Trong một bản đồ, $\mu = f \, dx^1 \wedge \dots \wedge dx^n$ với $f = \mu(\partial_1, \dots, \partial_n)$ và $f \ne 0$. Trên $S^2$, dạng diện tích là $\sin\varphi \, d\varphi \wedge d\theta$ trong tọa độ cầu (@eq:dfm-area-spherical), với $\sin\varphi > 0$, và là $-4(1 + u^2 + v^2)^{-2} \, du \wedge dv$ trong bản đồ $\varphi_N$ (@eq:dfm-area-stereo). Vậy bản đồ cầu $(\varphi, \theta)$ là dương đối với định hướng hướng ra ngoài, và $\varphi_N$ là âm.

::: theorem thm:stk-volume-form-orientable (Dạng thể tích và định hướng) {lean="none: thư viện này có định hướng và dạng thể tích, nhưng không có kết quả này"}
Một đa tạp $M$ có số chiều $n \ge 1$, có biên hoặc không có biên, là định hướng được khi và chỉ khi nó có một dạng thể tích. Mỗi dạng thể tích là dương đối với đúng một định hướng, và hai dạng thể tích là dương đối với cùng một định hướng khi và chỉ khi thương của chúng là một hàm dương.
:::

::: proof
Cho $\mu$ là một dạng thể tích. Tại mỗi $p$, chọn định hướng của $T_pM$ mà các cơ sở dương của nó có $\mu_p > 0$. Cho $(U, x)$ là một bản đồ với $U$ liên thông. Khi đó $f = \mu(\partial_1, \dots, \partial_n)$ không có không điểm trên $U$, nên nó có một dấu. Vậy bản đồ là dương nếu $f > 0$ và âm nếu $f < 0$, và định hướng theo từng điểm là liên tục. Mỗi định hướng khác mà $\mu$ dương đối với nó đều bằng định hướng này tại mỗi điểm. Nếu $\nu$ là một dạng thể tích thứ hai, thì $\nu = g \mu$ với hàm trơn $g = \nu(\partial_1, \dots, \partial_n) / f$, và $\nu$ là dương đối với cùng định hướng đó đúng khi $g > 0$.

Ngược lại, cho $M$ đã được định hướng. Phủ $M$ bằng các bản đồ $(U_\alpha, x_\alpha)$ có miền liên thông, mỗi bản đồ dương hoặc âm, với dấu $\epsilon_\alpha = \pm 1$, và cho $\{\rho_\alpha\}$ là một phân hoạch đơn vị với $\operatorname{supp} \rho_\alpha \subseteq U_\alpha$ (@thm:pou-partition-exists). Đặt
$$ \mu = \sum_\alpha \epsilon_\alpha \rho_\alpha \, dx_\alpha^1 \wedge \dots \wedge dx_\alpha^n , $$ {#eq:stk-volume-glue}
trong đó mỗi số hạng được mở rộng bằng $0$ bên ngoài $U_\alpha$. Tổng này là hữu hạn địa phương, nên $\mu$ trơn. Cho $(v_1, \dots, v_n)$ là một cơ sở dương của $T_pM$. Mỗi số hạng cho $\epsilon_\alpha \rho_\alpha(p) \det(dx_\alpha^i(v_j)) \ge 0$, và các số hạng có $\rho_\alpha(p) > 0$ cho một giá trị dương. Có ít nhất một số hạng như vậy, vì tổng các $\rho_\alpha(p)$ bằng $1$. Vậy $\mu_p(v_1, \dots, v_n) > 0$, và $\mu$ là một dạng thể tích.
:::

Mặt xuyến $T^2$ có dạng thể tích $d\theta \wedge d\varphi$ của các bản đồ góc của nó. Dải Möbius mở không có dạng thể tích nào, theo @prop:stk-mobius.

## Ánh xạ bảo toàn định hướng

::: definition def:stk-orientation-preserving (Ánh xạ bảo toàn định hướng)
Cho $M$ và $N$ là các đa tạp đã định hướng có cùng số chiều, và cho $F \colon M \to N$ là một vi phôi địa phương. Khi đó $F$ là **bảo toàn định hướng** nếu mỗi $dF_p$ biến các cơ sở dương của $T_pM$ thành các cơ sở dương của $T_{F(p)}N$, và là đảo ngược định hướng nếu nó biến chúng thành các cơ sở âm.
:::

::: lean def:stk-orientation-preserving
:::

Nếu $\mu$ là một dạng thể tích dương trên $N$, thì theo định nghĩa của kéo lùi, $F$ bảo toàn định hướng đúng khi $F^*\mu$ là dương trên $M$. Với một ánh xạ giữa các tập mở của $\mathbb{R}^n$, đây là dấu của định thức Jacobi, theo @prop:dfm-top-pullback. Một bản đồ là dương đúng khi nó bảo toàn định hướng với tư cách một ánh xạ vào $\mathbb{R}^n$. Ánh xạ xuyên tâm đối của $S^n$ bảo toàn định hướng hướng ra ngoài nếu $n$ lẻ và đảo ngược nó nếu $n$ chẵn, như trong @sec:stk-orientation.

## Phủ kép định hướng

Một đa tạp không thể định hướng có một phủ hai lá có thể định hướng. Một điểm của phủ là một điểm của $M$ cùng với một trong hai định hướng của không gian tiếp xúc của nó.

::: definition def:stk-orientation-cover (Phủ kép định hướng)
Cho $M$ là một đa tạp có số chiều $n \ge 1$. **Phủ kép định hướng** của nó là tập $\widetilde{M}$ gồm các cặp $(p, o)$, trong đó $p \in M$ và $o$ là một định hướng của $T_pM$, cùng với ánh xạ $\pi(p, o) = p$. Với mỗi bản đồ $(U, x)$ của $M$, hai tập $U^\pm = \{(p, \pm o_x(p)) : p \in U\}$, trong đó $o_x(p)$ là lớp của cơ sở tọa độ, là miền của các bản đồ $x \circ \pi$ của $\widetilde{M}$.
:::

::: lean def:stk-orientation-cover
:::

::: proposition prop:stk-double-cover (Phủ kép định hướng) {lean="none: thư viện này có phủ kép định hướng như một tập hợp, nhưng không có cấu trúc trơn của nó"}
Các bản đồ của @def:stk-orientation-cover tạo thành một tập bản đồ trơn của một tôpô Hausdorff đếm được thứ hai trên $\widetilde{M}$. Ánh xạ $\pi$ là một vi phôi địa phương, hai đối một. Không gian tiếp xúc tại $(p, o)$ có định hướng mà $d\pi$ biến thành $o$, và đây là một định hướng của $\widetilde{M}$.
:::

::: proof
Hai bản đồ $x \circ \pi$ trên $U^+$ và $y \circ \pi$ trên $V^+$ gặp nhau trong tập các điểm $(p, o_x(p))$ với $o_x(p) = o_y(p)$. Đây là phần của $U \cap V$ nơi ánh xạ chuyển $y \circ x^{-1}$ có định thức dương, là một tập mở, và ánh xạ chuyển của hai bản đồ của $\widetilde{M}$ là $y \circ x^{-1}$ ở đó. Các trường hợp khác cũng như vậy. Vậy các bản đồ tạo thành một tập bản đồ trơn, và $\pi$ là một vi phôi địa phương trong các bản đồ này. Hai điểm phân biệt của $\widetilde{M}$ trên cùng một $p$ nằm trong các tập rời nhau $U^+$ và $U^-$, và các điểm nằm trên những điểm phân biệt của $M$ được tách bởi nghịch ảnh của các tập mở của $M$. Một tập bản đồ đếm được của $M$ cho một tập bản đồ đếm được của $\widetilde{M}$. Cuối cùng, bản đồ $x \circ \pi$ trên $U^+$ biến định hướng đã cho tại $(p, o_x(p))$ thành định hướng tọa độ $o_x(p)$, nên nó là một bản đồ dương. Trên $U^-$, bản đồ trở thành dương sau khi ta đổi dấu tọa độ đầu tiên của nó.
:::

Nếu $M$ đã được định hướng, $\widetilde{M}$ là hai bản sao của $M$, mỗi bản sao ứng với một định hướng. Các trường hợp đáng quan tâm là các trường hợp còn lại.

::: example ex:stk-projective-cover (Phủ của $\mathbb{R}P^2$)
Ánh xạ $p \mapsto (\pi(p), d\pi_p(o_p))$, trong đó $o_p$ là định hướng hướng ra ngoài của $T_pS^2$, là một vi phôi từ $S^2$ lên phủ kép định hướng của $\mathbb{R}P^2$. Nó là đơn ánh vì $a$ đảo ngược định hướng: các điểm $p$ và $-p$ cho hai định hướng khác nhau tại $\pi(p)$. Trong các bản đồ, nó chính là $\pi$, nên nó là một vi phôi địa phương. Vậy phủ của @def:stk-orientation-cover là mặt cầu, và ánh xạ xuyên tâm đối hoán đổi hai lá của nó.
:::

Với dải Möbius $E_1$, phủ là hình trụ $S^1 \times \mathbb{R}$, đi quanh dải hai lần, như @fig:stk-double-cover cho thấy. Một điểm $[t, v]$ của dải với định hướng đến từ $(\partial_t, \partial_v)$ tại $(t, v)$ chính là $[t + 2\pi, -v]$ với định hướng ngược, nên phủ là thương của mặt phẳng theo $(t, v) \sim (t + 4\pi, v)$.

::: figure fig:stk-double-cover {fig=g4-stk-double-cover width=1.0}
Phủ kép định hướng của dải Möbius. (a) Dải, với đường tròn ở giữa và một đường tròn nhỏ đang quay, quay trở lại bị đảo chiều sau một vòng. (b) Hình trụ phía trên nó, với các góc $t \in [0, 4\pi]$. Các cung được đánh dấu $t \in [0, 2\pi]$ và $t \in [2\pi, 4\pi]$ đều phủ toàn bộ dải, và đường tròn đang quay giữ nguyên chiều quay của nó trên hình trụ.
:::

## Định hướng biên

Trên đĩa đơn vị đóng, đường tròn biên thường được đi theo ngược chiều kim đồng hồ, với đĩa nằm bên trái. Trên hình vành khăn $1 \le |x| \le 2$, đường tròn ngoài đi theo ngược chiều kim đồng hồ và đường tròn trong đi theo cùng chiều kim đồng hồ. Một quy tắc duy nhất cho cả hai.

Cho $M$ có biên, và cho $p \in \partial M$. Một vectơ $v \in T_pM$ hướng ra ngoài nếu $dx^n(v) < 0$ trong một bản đồ biên có giá trị trong nửa không gian $\mathbb{H}^n = \{x^n \ge 0\}$ (@def:smf-half-space). Điều này không phụ thuộc vào bản đồ biên, vì một ánh xạ chuyển biến $\partial \mathbb{H}^n$ vào chính nó và phần trong vào phần trong, nên $\partial y^n / \partial x^n > 0$ trên biên.

::: definition def:stk-boundary-orientation (Định hướng biên) {lean="none: định nghĩa dùng cấu trúc trơn của biên, mà Mathlib không có"}
Cho $M$ là một đa tạp đã định hướng có số chiều $n \ge 1$ có biên. **Định hướng biên** của $\partial M$ coi một cơ sở $(v_1, \dots, v_{n-1})$ của $T_p\partial M$ là dương nếu $(N, v_1, \dots, v_{n-1})$ là một cơ sở dương của $T_pM$ với một vectơ hướng ra ngoài $N$. Với $n = 1$, một điểm biên nhận dấu $+1$ nếu một vectơ hướng ra ngoài là một cơ sở dương của $T_pM$, và nhận $-1$ trong trường hợp ngược lại.
:::

Nói gọn, pháp tuyến hướng ra ngoài đứng đầu. Hai vectơ hướng ra ngoài sai khác nhau một bội dương cộng với một vectơ tiếp xúc của $\partial M$, nên quy tắc này không phụ thuộc vào $N$. Trên $[a, b]$ với định hướng của $\partial_t$, điểm $b$ nhận $+1$ và $a$ nhận $-1$. Với đĩa đóng, tại $p = (1, 0)$ vectơ hướng ra ngoài là $e_1$ và $(e_1, e_2)$ là dương, nên $e_2$ là dương: đường tròn đi theo ngược chiều kim đồng hồ. Trên đường tròn trong của hình vành khăn tại $(1, 0)$, vectơ hướng ra ngoài là $-e_1$, và $(-e_1, -e_2)$ là dương, nên đường tròn đi theo cùng chiều kim đồng hồ. @fig:stk-boundary minh họa các quy tắc này.

::: figure fig:stk-boundary {fig=g4-stk-boundary width=1.0}
Pháp tuyến hướng ra ngoài đứng đầu. (a) Đĩa đóng: tại mỗi điểm biên, pháp tuyến hướng ra ngoài $N$ và tiếp tuyến dương $v$ tạo thành một cặp ngược chiều kim đồng hồ. (b) Hình vành khăn: đường tròn ngoài đi theo ngược chiều kim đồng hồ và đường tròn trong đi theo cùng chiều kim đồng hồ, và trong cả hai trường hợp miền nằm bên trái. (c) Một hình trụ đặc: ở mặt trên, định hướng biên quay ngược chiều kim đồng hồ khi nhìn từ phía trên, ở mặt dưới thì quay cùng chiều kim đồng hồ khi nhìn từ phía trên, và ở mặt bên nó quay ngược chiều kim đồng hồ khi nhìn từ bên ngoài.
:::

Định hướng biên là liên tục. Cho $(U, x)$ là một bản đồ biên dương. Tại một điểm biên, $-\partial_n$ hướng ra ngoài, và $(-\partial_n, \partial_1, \dots, \partial_{n-1})$ nhận được từ $(\partial_1, \dots, \partial_n)$ bằng $n - 1$ phép đổi chỗ và một phép đổi dấu. Vậy bản đồ $(x^1, \dots, x^{n-1})$ của $\partial M$ có dấu $(-1)^n$ tại mỗi điểm. Nói riêng,
$$ \partial \mathbb{H}^n = \mathbb{R}^{n-1} \text{ với dấu } (-1)^n . $$ {#eq:stk-half-space-boundary}
Với $M \times [0, 1]$ cùng định hướng tích, trong đó $\partial_t$ đứng cuối, vectơ hướng ra ngoài là $\partial_t$ tại $t = 1$ và $-\partial_t$ tại $t = 0$. Vậy $\partial(M \times [0, 1]) = (-1)^{m} (M \times \{1\} - M \times \{0\})$ với $\dim M = m$, và với $[0, 1] \times M$ thì nó là $M \times \{1\}$ trừ $M \times \{0\}$, không có dấu.

::: proposition prop:stk-boundary-sphere (Mặt cầu như một biên) {lean="none: phát biểu dùng định hướng biên, mà thư viện này chưa định nghĩa"}
Định hướng biên của $S^{n-1} = \partial \bar B^n$, đối với định hướng chuẩn của quả cầu đóng, là định hướng của $S^{n-1}$ bằng pháp tuyến hướng ra ngoài của @sec:stk-orientation.
:::

::: proof
Tại $p \in S^{n-1}$, vectơ $p$ hướng ra ngoài quả cầu. Một cơ sở $(v_1, \dots, v_{n-1})$ của $T_pS^{n-1}$ là dương đối với định hướng biên nếu $(p, v_1, \dots, v_{n-1})$ là một cơ sở dương của $\mathbb{R}^n$, và đó chính là định nghĩa của định hướng hướng ra ngoài.
:::

::: check chk:stk-volume-forms
1. $x \, dy \wedge dz + y \, dz \wedge dx + z \, dx \wedge dy$ có phải là một dạng thể tích trên $\mathbb{R}^3$ không? Trên $S^2$, sau khi kéo lùi theo phép bao hàm thì sao?
2. Định hướng dải $[0, 1] \times \mathbb{R}$ bằng $(\partial_t, \partial_v)$. Mỗi đường biên trong hai đường biên của nó chạy theo chiều nào?
3. Chứng minh rằng ánh xạ $(x, y, z) \mapsto (x, y, -z)$ của $S^2$ đảo ngược định hướng hướng ra ngoài.
:::

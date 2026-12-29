---
title: "Bất đẳng thức đẳng chu"
source: content/G26-convex-geometry/08-isoperimetric/03-isym-theorem.md
source_hash: "b770d8d2"
translator: agent
reviewed_by: ""
---

Chương 6 đã chứng minh bất đẳng thức thứ nhất của Minkowski, bất đẳng thức so sánh một thể tích hỗn hợp với hai thể tích. Khi vật thể thứ hai là hình cầu, nó là bất đẳng thức đẳng chu, và trường hợp dấu bằng xảy ra của nó cho biết vật thể nào là tốt nhất.

## Định lý

::: theorem thm:isym-isoperimetric (Bất đẳng thức đẳng chu) {lean="none: Mathlib không có bất đẳng thức đẳng chu"}
Cho $K$ là một vật thể lồi trong $\mathbb{R}^n$, $n \ge 2$. Khi đó
$$ S(K)^n \ge n^n \kappa_n \operatorname{vol}(K)^{n-1} . $$ {#eq:isym-isoperimetric}
Nếu $K$ có điểm trong, dấu bằng xảy ra khi và chỉ khi $K$ là một hình cầu.
:::

::: proof
Đặt $L = B$ trong @thm:mixv-first. Khi đó $V(K[n-1], B)^n \ge \operatorname{vol}(K)^{n-1} \kappa_n$, và $S(K) = nV(K[n-1], B)$ theo @def:isym-surface-area. Nhân với $n^n$.

Cho $K$ có điểm trong. Theo @thm:mixv-first, dấu bằng xảy ra khi và chỉ khi $B = \lambda K + x$ với một $\lambda > 0$ và một $x \in \mathbb{R}^n$ nào đó, tức là khi $K = \lambda^{-1}(B - x)$ là một hình cầu.
:::

Với một hình cầu $rB$, $r > 0$, cả hai vế của @eq:isym-isoperimetric bằng $n^n \kappa_n^n r^{n(n-1)}$, vì $S(rB) = r^{n-1} S(B) = n \kappa_n r^{n-1}$. Nếu $K$ không có điểm trong, thì $\operatorname{vol}(K) = 0$, và dấu bằng nghĩa là $S(K) = 0$. Theo @def:isym-surface-area, điều này đúng khi và chỉ khi $\dim K \le n - 2$, chẳng hạn với một đoạn thẳng trong $\mathbb{R}^3$. Vậy không thể bỏ điều kiện về điểm trong.

Gọi $B_K$ là hình cầu có cùng thể tích với $K$. Bán kính $\rho$ của nó thỏa mãn $\kappa_n \rho^n = \operatorname{vol}(K)$, nên $S(B_K) = n \kappa_n \rho^{n-1} = n \kappa_n^{1/n} \operatorname{vol}(K)^{(n-1)/n}$. Do đó @eq:isym-isoperimetric nói rằng $S(K) \ge S(B_K)$: trong các vật thể lồi có thể tích cho trước, các hình cầu có diện tích mặt nhỏ nhất. Vì $S$ và $\operatorname{vol}$ có bậc $n - 1$ và $n$, nó cũng nói rằng trong các vật thể lồi có diện tích mặt cho trước, các hình cầu có thể tích lớn nhất.

::: definition def:isym-deficit (Độ hụt đẳng chu) {lean="none: Mathlib không có diện tích mặt của vật thể lồi"}
Cho $K$ là một vật thể lồi trong $\mathbb{R}^n$ có điểm trong, và cho $B_K$ là hình cầu có $\operatorname{vol}(B_K) = \operatorname{vol}(K)$. **Độ hụt đẳng chu** của $K$ là
$$ \delta(K) = \frac{S(K) - S(B_K)}{S(B_K)} . $$
:::

Theo @thm:isym-isoperimetric, $\delta(K) \ge 0$, và dấu bằng chỉ xảy ra với các hình cầu. Theo phần 5 của @prop:isym-surface-area, độ hụt không đổi qua các phép quay, các phép tịnh tiến và các phép vị tự. Trong không gian, $\delta(K) = q^{1/3} - 1$ với $q = S^3/(36\pi V^2)$, nên hình lập phương có $\delta = 1.9099^{1/3} - 1 = 0.2407$. Trong mặt phẳng, $\delta(K) = L/\sqrt{4\pi A} - 1$, và hình vuông đơn vị có $\delta = 2/\sqrt{\pi} - 1 = 0.1284$.

## Các tập compact

Dung lượng Minkowski của @def:brmk-content được định nghĩa cho mọi tập compact, và @prop:brmk-content cho cùng một cận đối với nó.

::: corollary cor:isym-content (Bất đẳng thức đẳng chu cho các tập compact) {lean="none: Mathlib không có dung lượng Minkowski"}
Mỗi tập compact khác rỗng $A \subseteq \mathbb{R}^n$ thỏa mãn $\mathcal{M}(A)^n \ge n^n \kappa_n \operatorname{vol}(A)^{n-1}$.
:::

::: proof
Nâng cả hai vế của bất đẳng thức trong @prop:brmk-content lên lũy thừa bậc $n$. Cả hai vế đều lớn hơn hoặc bằng $0$.
:::

Với một vật thể lồi, $\mathcal{M}(K) = S(K)$ theo phần 2 của @prop:isym-surface-area, nên hệ quả chứa bất đẳng thức của @thm:isym-isoperimetric. Nó không khẳng định gì về dấu bằng, và không có khẳng định nào như vậy đúng với mọi tập compact. Cho $A \subseteq \mathbb{R}^3$ là hợp của $B$ và đoạn thẳng $[e_1, 2e_1]$. Khi đó $\operatorname{vol}(A) = \kappa_3$, và $A + sB$ là hợp của $(1 + s)B$ và các điểm có khoảng cách tới đoạn thẳng không quá $s$. Các điểm loại thứ hai không nằm trong $(1 + s)B$ thì nằm trong hình trụ bán kính $s$ quanh đoạn thẳng hoặc trong hình cầu $2e_1 + sB$. Vậy
$$ \kappa_3 \big( (1 + s)^3 - 1 \big) \le \operatorname{vol}(A + sB) - \operatorname{vol}(A) \le \kappa_3 \big( (1 + s)^3 - 1 \big) + \pi s^2 + \tfrac{4\pi}{3} s^3 . $$
Chia cho $s$ và cho $s \downarrow 0$: $\mathcal{M}(A) = 3\kappa_3 = 4\pi = S(B)$. Vậy $A$ cho dấu bằng, và nó không phải là một hình cầu.

## Một sợi dây bên một bức tường

::: example ex:isym-wall (Một sợi dây bên một bức tường)
Một bức tường thẳng chạy dọc theo đường thẳng $\mathbb{R} \times \{0\}$, và một sợi dây có độ dài $\ell$ có cả hai đầu trên tường. Ta tìm diện tích lớn nhất giữa bức tường và sợi dây. Ta lấy các miền $K = \{(x, y) : a \le x \le b, \ 0 \le y \le f(x)\}$ với $a < b$, trong đó $f \ge 0$ là một hàm lõm liên tục trên $[a, b]$ không đồng nhất bằng $0$. Một miền $K$ như vậy là một vật thể lồi. Biên của nó gồm đoạn thẳng $[a, b] \times \{0\}$ trên tường và sợi dây. Ta đo độ dài của sợi dây bằng $\mathcal{H}^1$, nên $\ell = S(K) - (b - a)$ theo phần 3 của @prop:isym-surface-area với $c_1 = 1$.

Lấy đối xứng $K$ qua bức tường. Tập $M = \{(x, y) : a \le x \le b, \ |y| \le f(x)\}$ là tập lồi, vì $f$ lõm. Diện tích của nó là $2A$, trong đó $A$ là diện tích của $K$. Biên của $M$ gồm sợi dây và ảnh đối xứng của nó, và hai đường này gặp nhau nhiều nhất tại hai điểm $(a, 0)$ và $(b, 0)$. Vậy $S(M) = 2\ell$. @thm:isym-isoperimetric cho $(2\ell)^2 \ge 4\pi \cdot 2A$, tức là
$$ A \le \frac{\ell^2}{2\pi} , $$
và dấu bằng xảy ra khi và chỉ khi $M$ là một hình tròn. Khi đó tâm của nó nằm trên tường, vì $M$ đối xứng qua bức tường. Vậy miền tốt nhất là một nửa hình tròn bán kính $\ell/\pi$. Một hình chữ nhật $[0, a] \times [0, c]$ bên tường có $\ell = a + 2c$ và $A = ac = \frac12 a \cdot 2c \le \ell^2/8$, và dấu bằng xảy ra khi $a = 2c$. Vậy hình chữ nhật tốt nhất cho $0.125 \ell^2$, còn nửa hình tròn cho $0.1592 \ell^2$.
:::

Ở đây họ các miền là quan trọng. Với một miền lồi nghiêng ra ngoài đầu mút của đoạn thẳng của nó trên tường, tập nhận được khi lấy đối xứng không lồi, và lập luận ở trên không áp dụng được cho nó.

::: check chk:isym-theorem

1. Chứng tỏ rằng với $n = 2$, @eq:isym-isoperimetric có dạng $L^2 \ge 4\pi A$, và kiểm tra nó cho hình chữ nhật $[0, 2] \times [0, 1]$.
2. Tìm độ hụt $\delta$ của tứ diện đều từ bảng trong @sec:isym-opening.
3. Những vật thể lồi nào trong mặt phẳng không có điểm trong cho dấu bằng trong @eq:isym-isoperimetric?
:::

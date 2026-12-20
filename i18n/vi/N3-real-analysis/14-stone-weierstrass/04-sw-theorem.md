---
title: Định lý Stone-Weierstrass
source: content/N3-real-analysis/14-stone-weierstrass/04-sw-theorem.md
source_hash: "02435a31"
translator: agent
reviewed_by: ""
---

Hai điều kiện của @sec:sw-algebras là cần cho tính trù mật. Dạng dàn của @sec:sw-lattices cho thấy chúng cũng là đủ.

::: theorem thm:sw-stone-weierstrass (Định lý Stone-Weierstrass)
Cho $K$ là một không gian mêtric compact, và cho $A$ là một đại số con của $C(K)$ tách điểm và không triệt tiêu tại điểm nào của $K$. Khi đó $A$ trù mật trong $C(K)$: với mỗi $f \in C(K)$ và $\varepsilon > 0$ có một $g \in A$ với $\lVert f - g \rVert_\infty < \varepsilon$.
:::

::: proof
Nếu $K$ chỉ có một điểm $x$, thì có một $g \in A$ với $g(x) \ne 0$. Mỗi $f \in C(K)$ là một bội hằng của $g$, nên $A = C(K)$.

Cho $K$ có ít nhất hai điểm, và đặt $L = \overline A$. Theo @prop:sw-closure-algebra, $L$ là một đại số, và theo @prop:sw-square-root và @eq:sw-max-min, nó là một dàn. Theo @lem:sw-two-points, áp dụng cho $A$, tập $A \subseteq L$ nhận mọi giá trị $a$ và $b$ tại mọi cặp điểm $x \ne y$. Vậy @thm:sw-lattice áp dụng được cho $L$, và $L$ trù mật trong $C(K)$. Vì $L$ đóng, $L = C(K)$.
:::

::: lean thm:sw-stone-weierstrass
:::

Chứng minh có ba bước: phép lặp cho $\sqrt t$, đại số của @lem:sw-two-points, và lập luận compact của @thm:sw-lattice. Bước thứ nhất dùng những đa thức cụ thể của một biến, chứ không dùng định lý Weierstrass. Vậy ta có một chứng minh thứ ba của định lý đó.

::: example ex:sw-weierstrass-again (Lại các đa thức)
Trên $K = [a, b]$, các đa thức tạo thành một đại số chứa $1$ và hàm đơn ánh $x$. Theo @thm:sw-stone-weierstrass, chúng trù mật trong $C[a, b]$. Trên $[0, 1]$, các đa thức chẵn cũng trù mật, vì chúng chứa $1$ và hàm đơn ánh $x^2$. Mỗi $f \in C[0, 1]$ là giới hạn đều của các đa thức theo $x^2$.
:::

::: example ex:sw-lipschitz (Các hàm Lipschitz)
Các hàm Lipschitz trên $K$ tạo thành một đại số theo @ex:sw-algebras. Đại số này chứa các hằng số, và với $x \ne y$ hàm $d(\cdot, x)$ là Lipschitz và tách $x$ khỏi $y$. Vậy mỗi hàm liên tục trên một không gian mêtric compact là giới hạn đều của các hàm Lipschitz.
:::

Không thể làm yếu các điều kiện của định lý. Nếu $A$ không tách hai điểm $x$ và $y$, hoặc nếu mọi hàm của $A$ triệt tiêu tại $x$, thì $A$ không trù mật, như @sec:sw-algebras đã chỉ ra. Trong những trường hợp này, định lý vẫn mô tả được bao đóng của $A$, như @exr:sw-vanishing-point cho thấy với một đại số triệt tiêu tại một điểm.

::: pitfall pit:sw-compact
Định lý cần một không gian compact $K$. Trên $\mathbb{R}$, các đa thức tạo thành một đại số chứa $1$ và $x$, nhưng chúng không trù mật trong không gian $C_b(\mathbb{R})$ các hàm liên tục bị chặn. Một đa thức $p$ với $\lVert \sin - p \rVert_\infty < 1$ sẽ bị chặn trên $\mathbb{R}$, do đó là hằng, chẳng hạn $p = c$. Khi đó $|\sin x - c| < 1$ tại $x = \pi/2$ và tại $x = -\pi/2$, nên $c > 0$ và $c < 0$.
:::

Có một cách thứ hai để thấy vai trò của tính compact. Chứng minh cần các phủ hữu hạn trong @thm:sw-lattice, và trên $\mathbb{R}$ các tập mở $U_y$ có thể không có phủ con hữu hạn nào.

::: check chk:sw-theorem
1. Đại số sinh bởi $e^x$ có trù mật trong $C[0, 1]$ không? Đại số sinh bởi $\sin x$ có trù mật trong $C[0, \pi]$ không?
2. Cho $K$ là đường tròn đơn vị trong $\mathbb{R}^2$. Chứng minh rằng các thu hẹp lên $K$ của các đa thức hai biến trù mật trong $C(K)$.
3. Vì sao @thm:sw-stone-weierstrass không áp dụng được cho các đa thức không có hệ số tự do trên $[0, 1]$? Bao đóng của đại số này là gì?
:::

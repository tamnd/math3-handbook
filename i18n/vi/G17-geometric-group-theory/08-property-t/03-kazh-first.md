---
title: "Các hệ quả đầu tiên"
source: content/G17-geometric-group-theory/08-property-t/03-kazh-first.md
source_hash: "5987bf8b"
translator: agent
reviewed_by: ""
---

Để dùng tính chất (T), ta cần các biểu diễn. Mỗi tác động của $G$ lên một tập $X$ cho một biểu diễn: $G$ tác động lên $\ell^2(X)$ bởi $(\pi(g)f)(x) = f(g^{-1}x)$. Khi đó $\pi(g)\delta_x = \delta_{gx}$ với hàm $\delta_x$ bằng $1$ tại $x$ và bằng $0$ tại các điểm khác. Một hàm bất động là hằng trên mỗi quỹ đạo, và nó bằng $0$ trên mỗi quỹ đạo vô hạn.

::: theorem thm:kazh-generated (Hữu hạn sinh)
Cho $(S, \varepsilon)$ là một cặp Kazhdan của $G$. Khi đó $S$ sinh ra $G$. Vậy một nhóm có tính chất (T) là hữu hạn sinh.
:::

::: proof
Cho $H$ là nhóm con sinh bởi $S$, và cho $G$ tác động lên $\ell^2(G/H)$. Mỗi $s \in S$ giữ cố định $\delta_H$, vì $sH = H$. Vậy $\delta_H$ là $(S, \varepsilon)$-bất biến, và có một hàm bất động $\neq 0$. Vì $G/H$ là một quỹ đạo, nó hữu hạn. Giả sử nó có $m$ điểm.

Giả sử $m \geq 2$. Bây giờ cho $G$ tác động lên không gian các hàm trên $G/H$ có tổng $0$. Hàm $\delta_H - \frac1m$ thuộc không gian này, nó khác $0$, và mỗi $s \in S$ giữ cố định nó. Vậy không gian này chứa một hàm bất động $\neq 0$. Nhưng hàm này là hằng và có tổng $0$, và ta gặp mâu thuẫn. Do đó $m = 1$ và $H = G$.
:::

Chứng minh này không dùng tính đếm được. Chẳng hạn, $\mathbb{Q}$, nhóm $SL(3, \mathbb{Q})$ và nhóm mọi hoán vị của $\mathbb{N}$ không có tính chất (T).

::: proposition prop:kazh-quotient (Các thương)
Cho $q \colon G \to Q$ là một toàn cấu. Nếu $(S, \varepsilon)$ là một cặp Kazhdan của $G$, thì $(q(S), \varepsilon)$ là một cặp Kazhdan của $Q$.
:::

::: proof
Cho $\pi$ là một biểu diễn unita của $Q$. Khi đó $\pi \circ q$ là một biểu diễn của $G$ trên cùng không gian. Nó có cùng các vectơ bất động, và một vectơ $(q(S), \varepsilon)$-bất biến của $\pi$ là $(S, \varepsilon)$-bất biến đối với $\pi \circ q$.
:::

::: corollary cor:kazh-abelian (Abel hóa hữu hạn)
Nếu $G$ có tính chất (T), thì $G / [G, G]$ là hữu hạn. Nói riêng, không có toàn cấu $G \to \mathbb{Z}$ nào.
:::

::: proof
Nhóm $\mathbb{Z}$ không có tính chất (T). Theo @eq:kazh-shift, biểu diễn của nó trên $\ell^2(\mathbb{Z})$ có các vectơ hầu bất biến, và biểu diễn này không có vectơ bất động $\neq 0$ nào. Vậy $\mathbb{Z}$ không phải là một thương của $G$. Nhóm $G/[G, G]$ là abel, và nó hữu hạn sinh theo @thm:kazh-generated. Nếu nó vô hạn, thì nó có $\mathbb{Z}$ làm một nhân tử trực tiếp (@thm:fab-structure), và $\mathbb{Z}$ sẽ là một thương của $G$.
:::

Điều này loại trừ các nhóm tự do không tầm thường và các nhóm cơ bản của các mặt đóng định hướng được có giống ít nhất là $1$. Nó không loại trừ $SL(2, \mathbb{Z})$, vì abel hóa của nhóm này có $12$ phần tử (@cor:bsth-sl2-free). Ta trở lại với nhóm này trong mục sau.

Sai khác một thừa số, các hàm $f_n$ trên $\mathbb{Z}$ là các hàm chỉ thị của những tập có biên nhỏ. Các nhóm có những tập như vậy là các nhóm amenable của Chương 7.

::: theorem thm:kazh-amenable (Các nhóm amenable có tính chất (T))
Một nhóm amenable có tính chất (T) là hữu hạn.
:::

::: proof
Cho $(S, \varepsilon)$ là một cặp Kazhdan của nhóm amenable $G$. Theo @thm:kazh-generated, tập $S$ sinh ra $G$, và tập đối xứng $S' = S \cup S^{-1}$ cũng vậy. Theo @def:amen-group và @thm:amen-invariant, $h(G, S') = 0$. Vậy có một tập hữu hạn khác rỗng $F \subseteq G$ với $|\partial F| < \frac12\varepsilon^2|F|$.

Cho $G$ tác động lên $\ell^2(G)$ bởi $(\rho(g)f)(x) = f(xg)$, và đặt $f = |F|^{-1/2}\,1_F$. Hàm $\rho(s)1_F$ là hàm chỉ thị của $Fs^{-1}$. Các tập $F$ và $Fs^{-1}$ có cùng số phần tử, nên với $s \in S'$, dùng @eq:amen-count, ta được
$$ \| \rho(s)f - f \|^2 = \frac{|Fs^{-1} \setminus F| + |F \setminus Fs^{-1}|}{|F|} = \frac{2|Fs^{-1} \setminus F|}{|F|} \leq \frac{2|\partial F|}{|F|} < \varepsilon^2 . $$
Vậy $f$ là $(S, \varepsilon)$-bất biến, và trong $\ell^2(G)$ có một hàm $\neq 0$ mà mọi $\rho(g)$ giữ cố định. Hàm này là hằng, nên $G$ hữu hạn.
:::

Có một điều mạnh hơn: ảnh của một nhóm có tính chất (T) trong một nhóm amenable là hữu hạn, vì ảnh này là amenable và có tính chất (T). Có nhiều nhóm nằm giữa hai lớp này. Nhóm tự do $F_2$ không amenable và không có tính chất (T).

::: check chk:kazh-first
1. Chứng tỏ rằng $SL(3, \mathbb{Q})$ không hữu hạn sinh. Vì sao từ đó suy ra rằng nó không có tính chất (T)?
2. Nhóm $\mathbb{Z}/2 * \mathbb{Z}/3$ có abel hóa hữu hạn. Cấp của abel hóa này là bao nhiêu?
3. Cho $G$ có tính chất (T), và cho $f \colon G \to H$ là một đồng cấu đến một nhóm có tăng trưởng đa thức. Bạn có thể nói gì về $f(G)$?
:::

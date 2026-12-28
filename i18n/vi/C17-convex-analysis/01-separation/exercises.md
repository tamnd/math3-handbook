---
title: "Bài tập"
source: content/C17-convex-analysis/01-separation/exercises.md
source_hash: "1e83bffb"
translator: agent
reviewed_by: ""
---

::: exercise exr:csep-core-five {level=1}
Tìm phần trong đại số và phần trong của mỗi tập.

1. Hình vuông $[0, 1]^2$ trong $\mathbb{R}^2$.
2. Tập $\mathbb{R}^2 \setminus \{ (s, t) : s > 0 , \ 0 < t < s^2 \}$, chỉ tại điểm $0$.
3. Tập $\{ x \in \ell^2 : \lvert x_n \rvert \le 1/n \text{ với mỗi } n \}$.
4. Tập $C$ của $c_{00}$ sau @thm:csep-core.
5. Đoạn thẳng từ $0$ tới $e_1$ trong $\mathbb{R}^3$.
:::

::: exercise exr:csep-polar-triangle {level=1}
Tìm tập cực của tam giác với các góc $(1, 0)$, $(0, 1)$ và $(-1, -1)$, và kiểm tra rằng tập cực của tập cực đó lại là tam giác này.
:::

::: exercise exr:csep-recession-polyhedron {level=1}
Cho $P = \{ x \in \mathbb{R}^n : M x \le q \}$ là một tập đa diện khác rỗng (@def:cvxs-polyhedron). Chứng minh rằng $P_\infty = \{ d : M d \le 0 \}$. Tìm $P_\infty$ với $P = \{ (s, t) : s \ge 0 , \ t \ge 0 , \ s + t \ge 1 , \ t - s \le 2 \}$.
:::

::: exercise exr:csep-polar-of-cone {level=1}
Cho $K$ là một nón trong $X$ với một cặp đối ngẫu $(X, Y)$. Chứng minh rằng $K^\circ = K^-$. Tìm $K^-$ với góc phần tư $\{ x \in \mathbb{R}^2 : x_1 \ge 0 , \ x_2 \ge 0 \}$ và với nửa mặt phẳng $\{ x \in \mathbb{R}^2 : x_2 \ge 0 \}$.
:::

::: exercise exr:csep-support-ball-segment {level=1}
Với một không gian định chuẩn $X$ và cặp đối ngẫu $(X, X^*)$, tìm hàm tựa của hình cầu $\overline{B}(c, r)$ và của đoạn thẳng từ $a$ tới $b$.
:::

::: exercise exr:csep-discontinuous {level=2}
Cho $X$ là một không gian Banach vô hạn chiều. Cho $(u_n)$ là một dãy độc lập tuyến tính các vectơ đơn vị, và mở rộng nó thành một cơ sở của không gian vectơ $X$ bằng @thm:cho-zorn. Định nghĩa một $\varphi$ tuyến tính với $\varphi(u_n) = n$, và $\varphi = 0$ trên các vectơ cơ sở khác. Chứng minh rằng $A = \{ x : \lvert \varphi(x) \rvert \le 1 \}$ lồi, rằng $0 \in \operatorname{core} A$, và rằng $A$ không có điểm trong.
:::

::: exercise exr:csep-cones-sum {level=2}
Cho $L$ là nón Lorentz của $\mathbb{R}^3$ và $R = \{ t (1, 0, -1) : t \ge 0 \}$. Chứng minh rằng $(0, 1, 0)$ thuộc bao đóng của $L + R$ và không thuộc $L + R$.
:::

::: exercise exr:csep-qri-l2 {level=2}
Cho $A$ là nón gồm các $u \in L^2[0, 1]$ với $u \ge 0$ hầu khắp nơi. Chứng minh rằng $\operatorname{int} A = \emptyset$ và rằng $\operatorname{qri} A$ là tập các $u$ với $u > 0$ hầu khắp nơi.
:::

::: exercise exr:csep-last-entry-fill {level=2}
Cho $A$ là tập của @ex:csep-last-entry. Chứng minh rằng $c_{00}$ là hợp rời của $A$, $-A$ và $\{ 0 \}$. Suy ra rằng $A$ là một tập con lồi cực đại của $c_{00} \setminus \{ 0 \}$.
:::

::: exercise exr:csep-same-support {level=2}
Hãy đưa ra hai tập con khác nhau của $\mathbb{R}^2$ có cùng hàm tựa, và hai tập con lồi khác nhau có cùng hàm tựa. Giải thích vì sao điều này không mâu thuẫn với @prop:csep-support-function.
:::

::: exercise exr:csep-gap-compute {level=2 compute=true}
Dùng hàm `Gap` của @sec:csep-opening.

1. Tính $\lVert x - c - y \rVert$ với $N = 1, \dots, 10$, và so sánh với @eq:csep-opening-gap.
2. Với cùng $x$ và $y$ đó, tìm $\lVert x \rVert$ và $\lVert y \rVert$. Giải thích vì sao các cặp gần nhau không hội tụ.
:::

::: exercise exr:csep-farkas-compact-base {level=2}
Cho $X$ và $Z$ là các không gian định chuẩn, cho $S \subseteq X$ khác rỗng, compact và lồi, và cho $K = \{ t s : t \ge 0 , \ s \in S \}$. Cho $T : X \to Z$ bị chặn và tuyến tính với $0 \notin T(S)$. Chứng minh rằng $T(K)$ đóng, và phát biểu định lý luân phiên (đúng một trong hai hệ có nghiệm) rút ra từ @thm:csep-farkas cho hệ $T x = b$, $x \in K$.
:::

::: exercise exr:csep-ks-fails {level=3}
Cho $X = c_{00}$ với chuẩn của $\ell^2$, nên $X^* = \ell^2$, và cho $z = (1, \frac12, \frac13, \dots)$. Chứng minh rằng $C = \{ f \in \ell^2 : \langle f, z \rangle = 0 \}$ có $C \cap r \overline{B}_{X^*}$ đóng yếu-sao với mỗi $r$, và rằng $C$ không đóng yếu-sao.

Gợi ý: trên các tập bị chặn, tôpô yếu-sao trùng với tôpô yếu của $\ell^2$. Với phần thứ hai, dùng @thm:csep-dual-pair: phiếm hàm $f \mapsto \langle f, z \rangle$ không được cho bởi một phần tử của $c_{00}$.
:::

::: exercise exr:csep-extreme-rn {level=3}
Cho $C \subseteq \mathbb{R}^n$ khác rỗng, đóng và lồi, và giả sử $C$ không chứa đường thẳng nào. Chứng minh rằng $C$ có một điểm cực biên (@def:cvxs-extreme-point).

Gợi ý: dùng quy nạp theo số chiều của $\operatorname{aff} C$ và một siêu phẳng tựa tại một điểm biên tương đối.
:::

::: exercise exr:csep-qri-uncountable {level=3}
Cho $I$ là một tập không đếm được, và cho $A$ là nón gồm các $x \in \ell^2(I)$ với $x_i \ge 0$ với mỗi $i$. Chứng minh rằng $\operatorname{qri} A = \emptyset$. Giả thiết nào của @thm:csep-qri-nonempty không đúng?
:::

::: exercise exr:csep-weakly-compact {level=3}
Cho $X$ và $Z$ là các không gian định chuẩn và $T : X \to Z$ bị chặn và tuyến tính.

1. Cho $A \subseteq X$ lồi và compact yếu. Chứng minh rằng $T(A)$ đóng.
2. Cho $X = Z = \ell^2$ và $T x = (x_n / n)$. Chứng minh rằng $T(\ell^2)$ không đóng.
3. Cho $A$ lồi và compact yếu, và $B$ đóng và lồi. Chứng minh rằng $A - B$ đóng.
:::

::: exercise exr:csep-support-hull {level=3}
Cho $C$ là một tập con lồi đóng bị chặn khác rỗng của một không gian Banach $X \ne \{ 0 \}$. Chứng minh rằng $C$ là bao lồi đóng của các điểm tựa của nó. Chứng tỏ bằng một ví dụ rằng tính bị chặn là cần thiết.
:::

::: exercise exr:csep-lean {level=2 lean=true}
Trong Lean với Mathlib, cho `E` là một không gian tích trong thực. Định nghĩa nón cực của một tập `K` là tập các `y` với `⟪x, y⟫ ≤ 0` với mỗi `x ∈ K`. Chứng minh phần 1 của @prop:csep-cone-calculus cho các tập chứa `0`, bằng `Set.mem_add` và `inner_add_left`.
:::

## Cùng trao đổi

- Trong ví dụ mở đầu, các mảnh hữu hạn của hai tập cắt nhau, còn toàn bộ hai tập thì không. So sánh điều này với vai trò của tính compact trong chứng minh của @thm:csep-separation.
- @thm:csep-core, @thm:csep-qri-nonempty, @thm:csep-bishop-phelps và @thm:csep-krein-smulian cần tính đầy đủ. Tìm bước dùng nó trong mỗi chứng minh.
- Một chứng chỉ cho bổ đề Farkas dễ kiểm tra. Bàn xem người đọc có thể kết luận gì khi không tìm được chứng chỉ nào trong hai chứng chỉ của @sec:csep-farkas.

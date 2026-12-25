---
title: "Các nhóm CAT(0)"
source: content/G17-geometric-group-theory/09-cat-zero-spaces/08-catz-groups.md
source_hash: "b04d6c2f"
translator: agent
reviewed_by: ""
---

::: definition def:catz-group (Nhóm CAT(0))
Một nhóm $G$ là một **nhóm CAT(0)** nếu nó tác động một cách hình học lên một không gian CAT(0) nào đó.
:::

Theo @lem:catz-proper và @thm:qiso-svarc-milnor, một nhóm như vậy là hữu hạn sinh. Nó chỉ có hữu hạn lớp liên hợp các nhóm con hữu hạn (@cor:catz-finite-subgroups), và với một nhóm con $\mathbb{Z}^n$, không gian chứa một $E^n$ phẳng (@cor:catz-flat-planes). Nếu $G$ tác động một cách hình học lên $X$ và $H$ lên $Y$, thì $G \times H$ tác động một cách hình học lên $X \times Y$. Vậy $G \times H$ cũng là một nhóm CAT(0), và mỗi nhóm con chỉ số hữu hạn của $G$ cũng vậy.

Tính chất này không phải là một bất biến tựa đẳng cự. Nhóm cơ bản của phân thớ tiếp xúc đơn vị của một mặt đóng có giống $g \geq 2$ tựa đẳng cự với $\pi_1(M_g) \times \mathbb{Z}$, và nhóm sau là một nhóm CAT(0). Nhưng bản thân nhóm trước thì không phải [@bridsonhaefliger1999, Section III.$\Gamma$.4]. Có phải mỗi nhóm hyperbolic đều là một nhóm CAT(0) không? Câu hỏi này đã mở trong một thời gian dài. Một bản thảo của OpenAI tháng 9 năm 2026 khẳng định câu trả lời là không [@openai2026f]. Bản thảo này chưa được bình duyệt, và ta chưa kiểm tra chứng minh.

## Các trở ngại

::: corollary cor:catz-undistorted (Các phần tử cấp vô hạn không bị méo)
Cho $G$ là một nhóm CAT(0) với một tập phần tử sinh hữu hạn $S$, và cho $g \in G$ có cấp vô hạn. Khi đó có $\epsilon > 0$ với
$$ |g^n|_S \geq \epsilon |n| \qquad \text{với mọi } n \in \mathbb{Z} . $$
:::

::: proof
Cho $G$ tác động một cách hình học lên không gian CAT(0) $X$, cho $x \in X$, và gọi $\lambda$ là số lớn nhất trong các số $d(x, sx)$ với $s \in S$. Nếu $h = s_1 \cdots s_k$ với $s_i \in S^{\pm1}$, thì trong dãy điểm $x, s_1x, s_1s_2x, \dots, hx$, hai điểm liên tiếp cách nhau không quá $\lambda$. Vậy $d(x, hx) \leq \lambda|h|_S$. Cùng với @prop:catz-axis, ta được $\lambda|g^n|_S \geq d(x, g^nx) \geq \ell(g^n) = |n|\,\ell(g)$. Ở đây $\ell(g) > 0$ theo @prop:catz-geometric, nên cũng có $\lambda > 0$. Lấy $\epsilon = \frac{\ell(g)}{\lambda}$.
:::

::: proposition prop:catz-not-groups (Hai nhóm không phù hợp)
Cả nhóm Heisenberg $H$ lẫn $BS(1, 2)$ đều không đẳng cấu với một nhóm con của một nhóm CAT(0).
:::

::: proof
Cho $G$ là một nhóm CAT(0) với một tập phần tử sinh hữu hạn $S$.

*Nhóm Heisenberg.* Giả sử $H \subseteq G$. Gọi $C$ là độ dài từ lớn nhất trong $G$ của các phần tử sinh $x, y$ của $H$. Phần tử $z = [x, y]$ thuộc tâm và có cấp vô hạn, và $z^{n^2}$ là một tích của không quá $4n$ nhân tử $x^{\pm1}, y^{\pm1}$ (@prop:wmet-heisenberg-centre). Vậy $|z^{n^2}|_S \leq 4Cn$. Theo @cor:catz-undistorted, số này ít nhất là $\epsilon n^2$. Điều này sai với $n > \frac{4C}{\epsilon}$.

*Nhóm $BS(1, 2)$.* Giả sử $a, t \in G$ thỏa mãn $tat^{-1} = a^2$. Theo @eq:catz-conjugate và @prop:catz-axis, $\ell(a) = \ell(tat^{-1}) = \ell(a^2) = 2\ell(a)$. Vậy $\ell(a) = 0$, và $a$ có cấp hữu hạn theo @prop:catz-geometric. Nhưng trong $BS(1, 2)$, phần tử $a$ có cấp vô hạn (@prop:wmet-bs-normal).
:::

Lập luận thứ hai dùng được cho mỗi hệ thức $ta^pt^{-1} = a^q$ với $|p| \neq |q|$. Theo @cor:catz-undistorted, một nhóm CAT(0) không có nhóm con cyclic nào bị méo (@def:wmet-distortion).

Các mặt phẳng phẳng cho một trở ngại khác, không cần đến độ méo.

::: example ex:catz-gersten (Các tự đẳng cấu của nhóm tự do)
Cho $F$ là nhóm tự do trên $a, b, c$. Cho $\varphi$ là tự đẳng cấu với $\varphi(a) = a$, $\varphi(b) = ba$ và $\varphi(c) = ca^2$, và đặt $\Gamma = F \rtimes \mathbb{Z}$, trong đó phần tử sinh $t$ của $\mathbb{Z}$ tác động bởi $\varphi$. Từ $tbt^{-1} = ba$ và $tct^{-1} = ca^2$, ta được
$$ b^{-1}tb = at , \qquad c^{-1}tc = a^2t . $$
Giả sử $\Gamma$ là một nhóm con của một nhóm CAT(0). Khi đó @thm:catz-flat-torus áp dụng được cho $\langle a, t \rangle \cong \mathbb{Z}^2$. Đặt $u = \tau(t)$ và $v = \tau(a) \neq 0$; đó là các vectơ tịnh tiến trong $\mathbb{R}^2$. Các phần tử $t, at, a^2t$ liên hợp với nhau, nên ba vectơ $u$, $u + v$, $u + 2v$ có cùng độ dài. Nhưng một đường thẳng và một đường tròn có không quá hai điểm chung. Vậy $\Gamma$ không phải là một nhóm con của một nhóm CAT(0).

Các phép liên hợp bởi các phần tử của $F$ và các lũy thừa của $\varphi$ sinh ra một bản sao của $\Gamma$ trong $\operatorname{Aut}(F_3)$. Thật vậy, không lũy thừa $\varphi^k$ nào với $k \neq 0$ là một phép liên hợp, vì nó cố định $a$ và biến $b$ thành $ba^k$. Với $n \geq 3$, nhóm $\operatorname{Aut}(F_n)$ chứa $\operatorname{Aut}(F_3)$, nên nó không phải là một nhóm CAT(0). Đây là một định lý của Gersten [@gersten1994].
:::

## Một bảng

| Nhóm | Là nhóm CAT(0)? | Lý do |
|---|---|---|
| các nhóm hữu hạn | có | một điểm |
| $\mathbb{Z}^n$ | có | $E^n$ |
| các nhóm tự do $F_n$, $n \geq 1$ | có | cây là đồ thị Cayley |
| $\pi_1(M_g)$, $g \geq 2$ | có | $\mathbb{H}^2$ (@thm:qiso-octagon) |
| $F_2 \times F_2$ | có | tích của hai cây (@exr:catz-two-trees) |
| nhóm bện $B_3$ | có | tích của một cây và một đường thẳng (@exr:catz-braids) |
| các nhóm bện $B_n$, $n \leq 7$ | có | [@haettelkielakschwer2016; @jeong2023] |
| $H$, $BS(1, 2)$ | không | @prop:catz-not-groups |
| $SL(n, \mathbb{Z})$, $n \geq 3$ | không | chứa $H$ |
| $\operatorname{Aut}(F_2)$ | có | [@piggottruanewalsh2010] |
| $\operatorname{Aut}(F_n)$, $n \geq 3$ | không | @ex:catz-gersten |
| nhóm lớp ánh xạ của một mặt đóng có giống $g \geq 3$ | không | [@kapovichleeb1996; @bridsonhaefliger1999, Theorem II.7.26] |

::: check chk:catz-groups
1. Cho $G$ là một nhóm CAT(0) và $g \in G$ có cấp vô hạn. Phần tử $g$ có thể liên hợp với $g^{-1}$ không? Nó có thể liên hợp với $g^3$ không?
2. Vì sao nhóm $\Gamma$ của @ex:catz-gersten không phải là nhóm hyperbolic?
:::

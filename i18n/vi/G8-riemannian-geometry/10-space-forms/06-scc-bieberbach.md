---
title: "Định lý Bieberbach thứ nhất"
source: content/G8-riemannian-geometry/10-space-forms/06-scc-bieberbach.md
source_hash: "eb180a39"
translator: agent
reviewed_by: ""
---

Một **đa tạp Riemann phẳng** là một đa tạp Riemann với $K = 0$. Nếu nó đầy đủ và liên thông, thì nó là $\mathbb{R}^n/\Gamma$ với một nhóm $\Gamma$ gồm các ánh xạ $g(x) = Ax + a$ có $A \in O(n)$. Ta gọi $A$ là *phần quay* của $g$ và $a = g(0)$ là *phần tịnh tiến* của nó. Các xuyến phẳng có các nhóm gồm các phép tịnh tiến. Có nhóm nào không có phép tịnh tiến nào không?

Ta gọi $\Gamma$ là *rời rạc* nếu với mỗi $r$ chỉ có hữu hạn $g \in \Gamma$ có $|g(0)| \le r$. Điều này đúng với nhóm biến đổi phủ của một dạng không gian, vì tác động của nó là tự do và các điểm của một quỹ đạo không tụ lại. Nhưng một nhóm rời rạc có thể có các phần tử có điểm bất động. Thương $\mathbb{R}^n/\Gamma$ là compact khi và chỉ khi có một số $d$ sao cho mỗi điểm của $\mathbb{R}^n$ cách quỹ đạo của $0$ không quá $d$. Kết quả sau đây là **định lý Bieberbach thứ nhất**.

::: theorem thm:scc-bieberbach (Bieberbach)
Cho $\Gamma$ là một nhóm rời rạc các phép đẳng cự của $\mathbb{R}^n$ với thương compact. Khi đó các phép tịnh tiến trong $\Gamma$ tạo thành một nhóm con chuẩn tắc $L \cong \mathbb{Z}^n$ có chỉ số hữu hạn, và $L$ chứa $n$ phép tịnh tiến độc lập tuyến tính.
:::

*Kế hoạch:* nếu hai phần quay gần $1$, thì hoán tử còn gần hơn nhiều. Các hoán tử của các hoán tử đến gần ánh xạ đồng nhất đến mức chúng là ánh xạ đồng nhất, vì nhóm rời rạc. Điều này cho thấy rằng các phần quay nhỏ giao hoán với nhau, và sau đó rằng chúng là $1$ (@fig:scc-bieberbach).

Ta dùng chuẩn $|X| = \max_{|v| = 1} |Xv|$ của một ma trận. Nó không đổi nếu ta nhân với một ma trận trực giao. Viết $[g, h] = ghg^{-1}h^{-1}$. Với $g(x) = Ax + a$ và $h(x) = Bx + b$, phần quay của $[g, h]$ là $C = [A, B]$. Từ $C - 1 = \big((A - 1)(B - 1) - (B - 1)(A - 1)\big)A^{-1}B^{-1}$, ta được
$$ |C - 1| \le 2\,|A - 1|\,|B - 1| . $$ {#eq:scc-commutator}
Phần tịnh tiến $c$ thỏa mãn $C(Ba + b) + c = Ab + a$, vì $[g, h]hg = gh$. Vậy
$$ c = (A - 1)b - (B - 1)a - (C - 1)(Ba + b) . $$ {#eq:scc-commutator-shift}

::: lemma lem:scc-frobenius (Giao hoán với một hoán tử)
Cho $A, B \in O(n)$, cho $A$ giao hoán với $[A, B]$, và cho $|B - 1| < \sqrt{2}$. Khi đó $AB = BA$.
:::

::: proof
Ta có $[A, B] = A \cdot BA^{-1}B^{-1}$, nên $A$ giao hoán với $A' = BAB^{-1}$. Cho $V_\lambda \subseteq \mathbb{C}^n$ là các không gian riêng của $A$. Chúng trực giao với nhau, và $BV_\lambda$ là các không gian riêng của $A'$. Vì $A$ giao hoán với $A'$, nó biến $BV_\lambda$ thành chính nó, nên $BV_\lambda$ là tổng trực tiếp của các không gian $BV_\lambda \cap V_\mu$. Giả sử $BV_\lambda \cap V_\mu \ne 0$ với $\mu \ne \lambda$. Khi đó có một vectơ đơn vị $v \in V_\lambda$ với $Bv \in V_\mu$. Vậy $v \perp Bv$ và $|Bv - v| = \sqrt{2}$, mâu thuẫn. Do đó $BV_\lambda = V_\lambda$ với mỗi $\lambda$, và $B$ giao hoán với $A$.
:::

::: proof (Chứng minh của @thm:scc-bieberbach)
*Bước 1. Nếu $g, h \in \Gamma$ có $|A - 1| < \frac14$ và $|B - 1| < \frac14$, thì $AB = BA$.* Đặt $h_0 = h$ và $h_{i+1} = [g, h_i]$, với các phần $B_i$ và $b_i$. Theo @eq:scc-commutator, $|B_{i+1} - 1| \le \frac12|B_i - 1|$, nên $|B_i - 1| \le 2^{-i-2}$. Theo @eq:scc-commutator-shift,
$$ |b_{i+1}| \le \tfrac14|b_i| + |B_i - 1|\,|a| + |B_{i+1} - 1|\,(|a| + |b_i|) \le \tfrac12|b_i| + 2^{-i-1}|a| . $$
Vậy $b_i \to 0$. Vì $\Gamma$ rời rạc, các $h_i$ chỉ gồm hữu hạn phần tử khác nhau. Chúng hội tụ đến ánh xạ đồng nhất, nên $h_i = 1$ với một $i$ nào đó, và $B_i = 1$. Nếu $B_{i+1} = 1$ với $i \ge 1$, thì $A$ giao hoán với $B_i = [A, B_{i-1}]$. Theo @lem:scc-frobenius, nó giao hoán với $B_{i-1}$, nên $B_i = 1$. Ta đi xuống dần đến $B_1 = [A, B] = 1$.

*Bước 2. Cho $u$ là một vectơ đơn vị, $\varepsilon > 0$ và $r > 0$. Có một $h \in \Gamma$ với $|B - 1| < \varepsilon$, $|b| > r$ và $\big|\frac{b}{|b|} - u\big| < \varepsilon$.* Với mỗi số nguyên $j \ge 1$, có một $h_j \in \Gamma$ với $|h_j(0) - ju| \le d$. Nhóm $O(n)$ là compact, nên các phần quay $B_j$ hội tụ theo một dãy con. Cố định một $i$ lớn trong dãy con đó, sao cho $|B_jB_i^{-1} - 1| < \varepsilon$ với mọi $j$ về sau. Phần tử $h = h_jh_i^{-1}$ có phần tịnh tiến $b_j - B_jB_i^{-1}b_i$. Khoảng cách từ nó đến $ju$ không quá $d + |b_i|$. Vậy với $j$ lớn, nó dài và có hướng gần như là hướng $u$.

*Bước 3. Nếu $g \in \Gamma$ có $|A - 1| < \frac14$, thì $A = 1$.* Giả sử $A \ne 1$. Gọi $W$ là phần bù trực giao của hạt nhân của $A - 1$. Vì $A$ trực giao, nó biến $W$ thành chính nó, và $A - 1$ khả nghịch trên $W$. Vậy có một $\sigma > 0$ với $|(A - 1)^2w| \ge \sigma|w|$ với mỗi $w \in W$. Lấy một vectơ đơn vị $w \in W$ và một $h$ như trong Bước 2 với $u = w$, $\varepsilon < \frac14$ và $\varepsilon < \sigma$. Theo Bước 1, $C = [A, B] = 1$, nên $[g, h]$ là phép tịnh tiến theo $c = (A - 1)b - (B - 1)a$. Nếu $\Gamma$ chứa phép tịnh tiến theo $x$, thì hoán tử của $g$ với nó là phép tịnh tiến theo $(A - 1)x$. Vậy $\Gamma$ chứa các phép tịnh tiến theo $(A - 1)^kc$ với mọi $k$. Chúng tiến đến $0$, nên $(A - 1)^kc = 0$ với một $k$ nào đó. Ma trận $A - 1$ khả nghịch trên $W$ và bằng không trên $W^\perp$, nên $(A - 1)c = 0$. Tức là,
$$ (A - 1)^2b = (A - 1)(B - 1)a . $$
Vế phải có độ dài không quá $\frac{1}{16}|a|$. Ở vế trái, $b = |b|(w + e)$ với $|e| < \varepsilon$, nên độ dài ít nhất là $|b|(\sigma - \frac{\varepsilon}{16}) \ge \frac{\sigma}{2}|b|$. Đây là một mâu thuẫn, vì $|b|$ có thể lớn tùy ý.

*Bước 4. Các phép tịnh tiến sinh ra $\mathbb{R}^n$.* Dùng Bước 2 với $\varepsilon < \frac14$. Theo Bước 3, phần tử $h$ là một phép tịnh tiến, và hướng của nó gần $u$ tùy ý. Với $u$ gần $n$ vectơ của một cơ sở trực chuẩn, ta được $n$ phép tịnh tiến độc lập $t_1, \dots, t_n$. Nhóm $L$ gồm mọi phép tịnh tiến trong $\Gamma$ là hạt nhân của $g \mapsto A$, nên nó chuẩn tắc. Vì là một nhóm con rời rạc của $\mathbb{R}^n$, nó chỉ có hữu hạn phần tử trong ô sinh bởi các $t_i$. Vậy $\mathbb{Z}t_1 + \dots + \mathbb{Z}t_n$ có chỉ số hữu hạn $m$ trong $L$. Vậy $L$ nằm giữa nhóm này và bội $\frac{1}{m}$ của nó, và $L \cong \mathbb{Z}^n$.

*Bước 5. Chỉ số là hữu hạn.* Nếu các phần quay $A$, $A'$ của $g, g' \in \Gamma$ có $|A' - A| < \frac14$, thì $|A'A^{-1} - 1| < \frac14$. Theo Bước 3, $A' = A$. Vậy các phần quay khác nhau cách nhau ít nhất $\frac14$. Trong tập compact $O(n)$ chỉ có hữu hạn ma trận như vậy. Nhóm của chúng đẳng cấu với $\Gamma/L$.
:::

Nhóm $\Gamma/L$ gồm các phần quay là [[holonomy-group|nhóm holonomy]] của đa tạp phẳng $\mathbb{R}^n/\Gamma$: các phép vận chuyển song song dọc theo các vòng kín tại một điểm là các ma trận này.

::: figure fig:scc-bieberbach {fig=g8-scc-bieberbach width=1.0}
(a) Bước 1 cho hai phép quay của $\mathbb{R}^3$ một góc $14°$ quanh hai trục trực giao. Các chấm là $|B_i - 1|$ trên thang lôgarit. Đường thẳng là cận $2^{-i-2}$ của chứng minh. (b) Bước 3 trong mặt phẳng $W$, với một phép quay $A$ một góc $14°$. Các vectơ $(A - 1)^kc$ ứng với các phép tịnh tiến của $\Gamma$. Chúng tiến đến $0$, và điều này không thể xảy ra trong một nhóm rời rạc. Tỉ lệ tăng lên $4$ lần từ mũi tên này đến mũi tên tiếp theo.
:::

::: corollary cor:scc-flat-cover (Một xuyến làm phủ)
Cho $M$ là một đa tạp Riemann phẳng compact liên thông. Khi đó có một xuyến phẳng $T$ và một nhóm hữu hạn $G$ tác động tự do lên $T$ bằng các phép đẳng cự, với $M$ đẳng cự với $T/G$. Nói riêng, $T \to M$ là một phủ chuẩn tắc có hữu hạn lá.
:::

::: proof
Ta có $M = \mathbb{R}^n/\Gamma$ theo @thm:scc-killing-hopf, và $\Gamma$ rời rạc với thương compact. Với $L$ từ @thm:scc-bieberbach, đặt $T = \mathbb{R}^n/L$ và $G = \Gamma/L$. Vì $L$ chuẩn tắc, $G$ tác động lên $T$, và $T/G = \mathbb{R}^n/\Gamma$. Cho $gL$ cố định điểm của $x$. Khi đó $g(x) = x + t$ với một $t \in L$, nên $t^{-1}g$ cố định $x$. Vì $\Gamma$ tác động tự do, $g = t \in L$.
:::

Hai định lý nữa của Bieberbach được dùng mà không chứng minh [@bieberbach1912]. Định lý *thứ hai* nói rằng với mỗi số chiều chỉ có hữu hạn nhóm rời rạc với thương compact, nếu ta đếm các nhóm đẳng cấu với nhau một lần. Định lý *thứ ba* nói rằng một đẳng cấu giữa hai nhóm như vậy là $g \mapsto \psi g\psi^{-1}$ với một ánh xạ afin $\psi(x) = Px + s$ có ma trận $P$ khả nghịch. Vậy với mỗi số chiều chỉ có hữu hạn đa tạp phẳng compact, sai khác các ánh xạ afin. Mêtric thì không được xác định, như các xuyến phẳng cho thấy.

::: check chk:scc-bieberbach
1. Xét nhóm của một phép xoắn vít $x \mapsto Ax + e_3$ của $\mathbb{R}^3$, với một phép quay $A$ quanh trục của $e_3$ một góc $\theta$ không phải là bội hữu tỉ của $\pi$. Nó không chứa phép tịnh tiến nào trừ $1$. Giả thiết nào của @thm:scc-bieberbach không thỏa mãn?
2. Chứng minh dùng việc $\Gamma$ rời rạc ở đâu? Hãy chỉ ra hai chỗ.
3. Với chai Klein của @ex:chad-flat-manifolds, $L$ là gì, và chỉ số của nó là bao nhiêu?
:::

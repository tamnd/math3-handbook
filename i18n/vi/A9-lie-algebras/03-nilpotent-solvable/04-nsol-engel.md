---
title: "Định lý Engel"
source: content/A9-lie-algebras/03-nilpotent-solvable/04-nsol-engel.md
source_hash: "d213cf7d"
translator: agent
reviewed_by: ""
---

Một toán tử lũy linh $x$ đơn lẻ trên $V \ne 0$ triệt tiêu một vectơ khác không. Nếu $x^m = 0$ với $m$ nhỏ nhất, chọn $u$ với $x^{m-1} u \ne 0$, và khi đó $v = x^{m-1} u$ có $xv = 0$. Hai toán tử lũy linh không nhất thiết triệt tiêu một vectơ chung: $E_{12}$ và $E_{21}$ trong $\mathfrak{gl}_2$ lần lượt chỉ triệt tiêu các bội của $e_1$ và của $e_2$. Nhưng móc $E_{11} - E_{22}$ của chúng không lũy linh, nên chúng không nằm trong một đại số Lie gồm các toán tử lũy linh. Khi chúng nằm trong một đại số như thế, thì có một vectơ chung, trên mọi trường.

::: theorem thm:nsol-engel-common (Một vectơ chung bị các toán tử lũy linh triệt tiêu)
Cho $V \ne 0$ là một không gian vectơ hữu hạn chiều trên một trường $k$, và cho $L$ là một đại số con của $\mathfrak{gl}(V)$ mà mọi phần tử là toán tử lũy linh. Khi đó có một vectơ $v \ne 0$ trong $V$ với $xv = 0$ cho mọi $x \in L$.
:::

::: lean thm:nsol-engel-common
:::

Chứng minh đi bằng quy nạp theo $\dim L$. Bước chính của nó tìm một iđêan có đối chiều $1$ trong $L$, dưới dạng một đại số con tối đại (@fig:nsol-engel-induction).

::: proof
Nếu $\dim L \le 1$, thì $L = 0$ hoặc $L = k x$ với $x$ lũy linh, và nhận xét ở trên cho $v$. Cho $\dim L \ge 2$, và giả sử định lý đúng với mọi số chiều nhỏ hơn và mọi không gian $V$.

Bước 1. Chọn một đại số con $K \ne L$ có số chiều lớn nhất; $K = 0$ là một ứng viên, nên $K$ tồn tại. Với $a \in K$, ánh xạ $\operatorname{ad} a$ chuyển $K$ vào $K$, nên nó tác động lên không gian thương $L/K$ bởi $\overline{\operatorname{ad} a}(y + K) = [a, y] + K$. Theo @lem:nsol-ad-of-nilpotent, $\operatorname{ad} a$ lũy linh trên $L$, nên $\overline{\operatorname{ad} a}$ lũy linh trên $L/K$. Các ánh xạ $\overline{\operatorname{ad} a}$ tạo thành một đại số con của $\mathfrak{gl}(L/K)$, là ảnh của $K$ qua một đồng cấu, có số chiều nhiều nhất $\dim K < \dim L$. Vì $L/K \ne 0$, giả thiết quy nạp cho $y \in L$ với $y \notin K$ và $[a, y] \in K$ với mọi $a \in K$.

Bước 2. Không gian $K + k y$ là một đại số con, vì $[a + sy, b + ty] = [a, b] + t[a, y] - s[b, y] \in K$. Nó lớn hơn $K$, nên nó là $L$ theo cách chọn $K$. Do đó $L = K + k y$, và $K$ là một iđêan của $L$ có đối chiều $1$, vì $[y, K] \subseteq K$.

Bước 3. Theo giả thiết quy nạp cho $K$, không gian $W = \{w \in V : aw = 0 \text{ với mọi } a \in K\}$ không phải là $0$. Với $w \in W$ và $a \in K$,

$$
a(yw) = y(aw) + [a, y]w = 0 + 0 = 0,
$$

vì $[a, y] \in K$. Vậy $y$ chuyển $W$ vào $W$. Trên $W$ toán tử $y$ lũy linh, nên theo nhận xét ở trên nó triệt tiêu một $v \ne 0$ nào đó trong $W$. Khi đó $v$ bị $K$ và $y$ triệt tiêu, nên bị $K + k y = L$ triệt tiêu.
:::

::: figure fig:nsol-engel-induction {fig=a9-nsol-engel-induction width=0.9}
Ba bước của chứng minh. Bên trái: bên trong $L$, một đại số con tối đại $K$ và một phần tử $y$ ngoài $K$ với $[K, y] \subseteq K$. Bên phải: bên trong $V$, không gian $W$ bị $K$ triệt tiêu, mà $y$ chuyển vào chính nó, và vectơ $v$ của $W$ bị $y$ triệt tiêu.
:::

::: example ex:nsol-engel-n3 (Chứng minh chạy trên $\mathfrak{n}_3$)
Lấy $L = \mathfrak{n}_3$ tác động lên $V = k^3$. Không gian $K$ sinh bởi $E_{23}$ và $E_{13}$ là một đại số con có số chiều $2$, nên nó tối đại. Nó là một iđêan, vì $[E_{12}, E_{23}] = E_{13}$ và $[E_{12}, E_{13}] = 0$. Một vectơ $w = (w_1, w_2, w_3)$ có $E_{23} w = w_3 e_2$ và $E_{13} w = w_3 e_1$. Vậy $W$ là mặt phẳng $w_3 = 0$, sinh bởi $e_1$ và $e_2$. Phần tử $y = E_{12}$ chuyển $W$ vào $W$, bởi $e_1 \mapsto 0$ và $e_2 \mapsto e_1$. Hạt nhân của nó trong $W$ là $k e_1$. Vậy $v = e_1$ bị cả $\mathfrak{n}_3$ triệt tiêu.
:::

::: corollary cor:nsol-strict-triangular (Một cờ bị các toán tử lũy linh đẩy xuống) {lean="none: the flag form of Engel's theorem; Mathlib states nilpotency, not a flag of subspaces"}
Cho $V$ có số chiều $n \ge 1$ và cho $L \subseteq \mathfrak{gl}(V)$ như trong @thm:nsol-engel-common. Khi đó có một cờ $0 = V_0 \subset V_1 \subset \dots \subset V_n = V$ (A2, @def:inv-flag) với $x V_i \subseteq V_{i-1}$ cho mọi $x \in L$ và mọi $i \ge 1$. Trong một cơ sở $v_1, \dots, v_n$ với $V_i = \operatorname{span}(v_1, \dots, v_i)$, mọi phần tử của $L$ có ma trận tam giác trên ngặt. Nói riêng $L$ là một đại số Lie lũy linh.
:::

::: proof
Quy nạp theo $n$. Định lý cho $v_1 \ne 0$ bị $L$ triệt tiêu, và ta đặt $V_1 = k v_1$. Nếu $n = 1$ thì xong. Nếu không, mỗi $x \in L$ cảm sinh $\bar{x}$ trên $V/V_1$, và $\bar{x}$ lũy linh. Các ánh xạ $\bar{x}$ tạo thành một đại số con của $\mathfrak{gl}(V/V_1)$, là ảnh của $L$ qua một đồng cấu. Bằng quy nạp có một cờ $\bar{V}_1 \subset \dots \subset \bar{V}_{n-1}$ của $V/V_1$ với $\bar{x} \bar{V}_i \subseteq \bar{V}_{i-1}$. Gọi $V_{i+1}$ là nghịch ảnh của $\bar{V}_i$ trong $V$. Khi đó $\dim V_{i+1} = i + 1$ và $x V_{i+1} \subseteq V_i$. Chọn $v_i \in V_i$ ngoài $V_{i-1}$. Trong cơ sở $v_1, \dots, v_n$ mọi phần tử của $L$ nằm trong $\mathfrak{n}_n$, và khi đó $L^i \subseteq \mathfrak{n}_n^i$ với mọi $i$, bằng quy nạp. Vậy $L$ lũy linh theo @ex:nsol-nilpotent-examples.
:::

@fig:nsol-flag vẽ cờ với $n = 3$.

::: figure fig:nsol-flag {fig=a9-nsol-flag width=0.85}
Cờ $0 = V_0 \subset V_1 \subset V_2 \subset V_3 = V$ của @cor:nsol-strict-triangular với $\dim V = 3$, vẽ thành bốn hộp lồng nhau. Mỗi phần tử của $L$ chuyển mỗi bậc $V_i$ vào bậc $V_{i-1}$ ngay dưới nó, như ba mũi tên chỉ ra.
:::

Kết quả tiếp theo là **định lý Engel**.

::: theorem thm:nsol-engel (Định lý Engel)
Cho $L$ là một đại số Lie hữu hạn chiều trên một trường $k$. Khi đó $L$ lũy linh khi và chỉ khi mọi phần tử của $L$ là ad-lũy linh.
:::

::: proof
Nếu $L^n = 0$, thì $(\operatorname{ad} x)^n y \in L^n = 0$ với mọi $x$ và $y$, như trong @sec:nsol-nilpotent. Với chiều ngược lại ta dùng quy nạp theo $\dim L$. Nếu $L = 0$ thì không có gì phải chứng minh. Cho $L \ne 0$ và giả sử mọi $\operatorname{ad} x$ lũy linh. Các ánh xạ $\operatorname{ad} x$ tạo thành một đại số con $\operatorname{ad} L$ của $\mathfrak{gl}(L)$, là ảnh của đồng cấu $\operatorname{ad}$ của Chương 1, và các phần tử của nó lũy linh. Theo @thm:nsol-engel-common với $V = L$, có $z \ne 0$ trong $L$ với $[x, z] = 0$ cho mọi $x$. Vậy $Z(L) \ne 0$, và $L/Z(L)$ có số chiều nhỏ hơn. Với $x \in L$, ánh xạ $\operatorname{ad}(x + Z(L))$ trên $L/Z(L)$ được cảm sinh bởi $\operatorname{ad} x$, nên nó lũy linh. Bằng quy nạp $L/Z(L)$ lũy linh, và theo @prop:nsol-center, phần 2, $L$ cũng vậy.
:::

::: lean thm:nsol-engel
:::

::: pitfall
Một đại số Lie lũy linh các ma trận không nhất thiết gồm các ma trận lũy linh: các ma trận đường chéo tạo thành một đại số Lie abel, do đó lũy linh, và $I$ không lũy linh. Điều định lý Engel đòi hỏi là mỗi $\operatorname{ad} x$ lũy linh. Nó cũng đòi hỏi điều này ở mọi phần tử, không phải ở một cơ sở. @sec:nsol-limits chỉ ra rằng $\mathfrak{sl}_2$ có một cơ sở gồm các ma trận lũy linh, và $\mathfrak{sl}_2$ không lũy linh.
:::

::: check chk:nsol-engel
1. Trong @ex:nsol-engel-n3, không gian sinh bởi $E_{12}$ và $E_{23}$ có phải là một đại số con của $\mathfrak{n}_3$ không?
2. Cho $L \subseteq \mathfrak{gl}_2$ là một đại số Lie gồm các ma trận lũy linh. Chỉ ra rằng $\dim L \le 1$.
3. Đại số Heisenberg $\mathfrak{n}_3$ lũy linh. Có phải mọi $\operatorname{ad} x$ với $x \in \mathfrak{n}_3$ đều lũy linh với $(\operatorname{ad} x)^2 = 0$ không?
:::

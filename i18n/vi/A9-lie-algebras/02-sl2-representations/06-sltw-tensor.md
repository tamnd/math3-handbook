---
title: "Tích tensor"
source: content/A9-lie-algebras/02-sl2-representations/06-sltw-tensor.md
source_hash: "4c6789e0"
translator: agent
reviewed_by: ""
---

## Các trọng của một tích tensor

Theo @prop:lalg-new-modules [[tensor-product|tích tensor]] của hai môđun là một môđun, với $z(v \otimes w) = zv \otimes w + v \otimes zw$ cho $z \in \mathfrak{sl}_2$. Nếu $hv = \lambda v$ và $hw = \mu w$, thì
$$ h(v \otimes w) = (\lambda + \mu)\, v \otimes w . $$ {#eq:sltw-tensor-weight}
Vậy các trọng cộng lại với nhau. Trong $V(m) \otimes V(n)$ gọi $v_0, \dots, v_m$ và $w_0, \dots, w_n$ là các cơ sở chuẩn. Các vectơ $v_i \otimes w_j$ tạo thành một cơ sở gồm các vectơ trọng, và trọng của $v_i \otimes w_j$ là $m - 2i + n - 2j$. Trên một lưới với $i$ đi xuống và $j$ đi ngang, trọng không đổi trên các đường mà $i + j$ không đổi (@fig:sltw-tensor-grid).

::: figure fig:sltw-tensor-grid {fig=a9-sltw-tensor-grid width=0.85}
Các trọng của $V(3) \otimes V(2)$. Ô ở hàng $i$ và cột $j$ chứa trọng $5 - 2(i + j)$ của $v_i \otimes w_j$. Các đường nối các ô có cùng trọng. Các trọng $5, 3, 1, -1, -3, -5$ có các bội $1, 2, 3, 3, 2, 1$, như các chấm cho thấy.
:::

Theo @prop:sltw-complete-reducibility, được chứng minh trong Mục 2.7 mà không dùng mục này, môđun là một tổng trực tiếp của các môđun bất khả quy. Từ hình và @eq:sltw-multiplicity ta đọc được $a_5 = 1$, $a_3 = 2 - 1 = 1$ và $a_1 = 3 - 2 = 1$. Vậy $V(3) \otimes V(2) = V(5) \oplus V(3) \oplus V(1)$, với các số chiều $12 = 6 + 4 + 2$. Ở đây ta viết $=$ cho một đẳng cấu môđun, như thông lệ trong các công thức loại này.

::: theorem thm:sltw-clebsch-gordan (Công thức Clebsch-Gordan) {lean="none: needs tensor products of the modules V(m) and complete reducibility, which Mathlib does not have for sl2"}
Cho $m \ge n \ge 0$ là các số nguyên. Như các môđun trên $\mathfrak{sl}_2(\mathbb{C})$,
$$ V(m) \otimes V(n) \cong V(m + n) \oplus V(m + n - 2) \oplus \dots \oplus V(m - n) . $$ {#eq:sltw-clebsch-gordan}
Có $n + 1$ hạng tử, một $V(k)$ cho mỗi $k = m + n - 2s$ với $0 \le s \le n$.
:::

Đây là **công thức Clebsch-Gordan**. Vì $V(m) \otimes V(n) \cong V(n) \otimes V(m)$ qua $v \otimes w \mapsto w \otimes v$, với $m < n$ hạng tử cuối là $V(n - m)$. Vậy nói chung nó là $V(\lvert m - n \rvert)$.

::: proof
Theo @prop:sltw-complete-reducibility, mà Mục 2.7 chứng minh không dùng mục này, môđun là một tổng trực tiếp của các môđun bất khả quy. Vậy chỉ cần tìm các bội của nó. Mọi trọng có dạng $m + n - 2s$ với $0 \le s \le m + n$, và bội của trọng này là số các cặp $(i, j)$ với $i + j = s$, $0 \le i \le m$ và $0 \le j \le n$.

Cho $0 \le 2s \le m + n$. Nếu $s \le n$, thì cũng có $s \le m$, và $j$ có thể là mỗi số trong $0, \dots, s$. Điều này cho $s + 1$ cặp. Nếu $n < s$, thì $s \le (m + n)/2 \le m$, và $j$ có thể là mỗi số trong $0, \dots, n$. Điều này cho $n + 1$ cặp.

Đặt $k = m + n - 2s \ge 0$. Theo @eq:sltw-multiplicity số các hạng tử $V(k)$ là bội ứng với $s$ trừ đi bội ứng với $s - 1$. Nó là $(s + 1) - s = 1$ với $0 \le s \le n$, và $(n + 1) - (n + 1) = 0$ với $s > n$. Các giá trị $s = 0, \dots, n$ cho $k = m + n, m + n - 2, \dots, m - n$.
:::

Các hình móc trong @fig:sltw-clebsch-gordan chứng minh lại phép đếm bằng một hình vẽ: hình móc ngoài cùng đi dọc theo hàng đầu và đi xuống theo cột cuối. Nó có $m + n + 1$ ô, và phần còn lại là lưới của $V(m - 1) \otimes V(n - 1)$. Nhưng một hình móc không nhất thiết sinh ra một môđun con. Chẳng hạn $f(v_0 \otimes w_0) = v_1 \otimes w_0 + v_0 \otimes w_1$ không nằm trong không gian sinh bởi hàng đầu và cột cuối. @exr:sltw-clebsch-gordan-vectors tìm các vectơ sinh ra các hạng tử.

::: figure fig:sltw-clebsch-gordan {fig=a9-sltw-clebsch-gordan width=0.9}
Lưới của @fig:sltw-tensor-grid được cắt thành các hình móc. Hình móc ngoài cùng đi qua các trọng $5, 3, 1, -1, -3, -5$ của $V(5)$, hình tiếp theo đi qua $3, 1, -1, -3$, và hình cuối đi qua $1, -1$. Ở bên phải mỗi hình móc là một dây.
:::

::: example ex:sltw-small-tensors (Các tích tensor nhỏ)
Công thức cho $V(1) \otimes V(1) = V(2) \oplus V(0)$, với các số chiều $4 = 3 + 1$. Theo @ex:sltw-primitive-adjoint các vectơ nguyên thủy là $x \otimes x$ và $x \otimes y - y \otimes x$. Hạng tử $V(2)$ có cơ sở $x \otimes x$, $x \otimes y + y \otimes x$, $y \otimes y$, gồm các tensor đối xứng. Hạng tử $V(0)$ sinh bởi tensor phản đối xứng.

Với ba nhân tử ta áp dụng công thức hai lần. Vì $V(2) \otimes V(2) = V(4) \oplus V(2) \oplus V(0)$,
$$ \begin{aligned} V(2) \otimes V(2) \otimes V(1) &= (V(4) \otimes V(1)) \oplus (V(2) \otimes V(1)) \oplus (V(0) \otimes V(1)) \\ &= V(5) \oplus V(3) \oplus V(3) \oplus V(1) \oplus V(1) . \end{aligned} $$
Số chiều là $3 \cdot 3 \cdot 2 = 18 = 6 + 4 + 4 + 2 + 2$.
:::

## Lũy thừa đối xứng

Cho $V$ là một môđun trên $\mathfrak{sl}_2$, và cho $k \ge 0$. Trên [[symmetric-power|lũy thừa đối xứng]] $S^kV$ của @def:wedge-symmetric-power đặt
$$ z(u_1 u_2 \cdots u_k) = \sum_{i=1}^{k} u_1 \cdots (zu_i) \cdots u_k \qquad (z \in \mathfrak{sl}_2,\ u_i \in V) . $$ {#eq:sltw-symmetric-action}
Vế phải tuyến tính theo mỗi $u_i$ và không đổi khi ta hoán vị các $u_i$, nên nó xác định một toán tử tuyến tính trên $S^kV$. Trong $z(z'(u_1 \cdots u_k))$ các số hạng mà $z$ và $z'$ tác động lên các nhân tử khác nhau đối xứng theo $z$ và $z'$, nên chúng triệt tiêu trong $zz' - z'z$. Các số hạng mà cả hai tác động lên $u_i$ cho $[z, z']u_i$. Vậy $S^kV$ là một môđun. Cùng quy tắc này với $u_1 \wedge \dots \wedge u_k$ cho $0$ khi hai nhân tử bằng nhau, vì $zu \wedge u + u \wedge zu = 0$, và nó biến [[exterior-power|lũy thừa ngoài]] $\Lambda^kV$ thành một môđun.

::: proposition prop:sltw-symmetric-powers (Các lũy thừa đối xứng của $V(1)$) {lean="none: needs symmetric powers as modules of sl2 and the classification of its modules; Mathlib has neither"}
Với mọi $k \ge 0$, $S^kV(1) \cong V(k)$ như các môđun trên $\mathfrak{sl}_2(\mathbb{C})$.
:::

::: proof
$V(1)$ có cơ sở $x, y$ với tác động @eq:sltw-on-xy. Theo @thm:wedge-symmetric-basis, $S^kV(1)$ đẳng cấu với không gian các đa thức thuần nhất bậc $k$ theo $x$ và $y$, trong đó tích $u_1 \cdots u_k$ đi đến tích của các đa thức. Dưới đẳng cấu này @eq:sltw-symmetric-action là quy tắc tích. Vậy $e$, $h$ và $f$ tác động như các phép suy dẫn có các giá trị @eq:sltw-on-xy tại $x$ và $y$. Đó là các toán tử @eq:sltw-operators, và không gian với các toán tử này là $V(k)$ theo @def:sltw-irreducible-module.
:::

Một lũy thừa đối xứng của một môđun khác không nhất thiết bất khả quy: $S^2V(2) = V(4) \oplus V(0)$, theo @exr:sltw-square-of-v2.

::: check chk:sltw-tensor
1. Phân tích $V(4) \otimes V(1)$ và kiểm tra số chiều.
2. $V(7) \otimes V(3)$ có bao nhiêu hạng tử, và hạng tử nào nhỏ nhất?
3. Những $V(k)$ nào xuất hiện trong $V(1) \otimes V(1) \otimes V(1)$, và mấy lần?
:::

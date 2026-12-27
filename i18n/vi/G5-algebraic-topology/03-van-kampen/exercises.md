---
title: "Bài tập"
source: content/G5-algebraic-topology/03-van-kampen/exercises.md
source_hash: "78bbee47"
translator: agent
reviewed_by: ""
---

::: exercise exr:svk-reduce-words {level=1}
Hãy rút gọn ba từ $a b b^{-1} a^{-1} b a$, $a b a^{-1} a b^{-1} b a^{-1}$ và $b^{-1} a a^{-1} b a b a^{-1} b^{-1}$ của nhóm tự do $F_2$ trên $a$ và $b$. Những từ rút gọn nào được gửi đến $0$ bởi đồng cấu $F_2 \to \mathbb{Z}^2$ với $a \mapsto (1, 0)$ và $b \mapsto (0, 1)$? Những từ nào bằng $1$ trong $F_2$?
:::

::: exercise exr:svk-theta {level=1}
Cho $\Theta$ là đồ thị theta, với hai đỉnh $p$ và $q$ và ba cạnh $e_1$, $e_2$, $e_3$ từ $p$ đến $q$. Hãy lấy cây tối đại $T = e_1$, và viết các vòng $\gamma_{e_2}$ và $\gamma_{e_3}$ của @thm:svk-graph-free thành các đường đi dọc theo các cạnh. Hãy chứng minh rằng $\pi_1(\Theta, p) \cong F_2$. Phần tử nào của nhóm này là lớp của vòng chạy dọc theo $e_2$ và trở về dọc theo $e_3$?
:::

::: exercise exr:svk-cube-rank {level=1}
Cho $X$ là đồ thị các cạnh của một hình lập phương, với $8$ đỉnh và $12$ cạnh. Hãy tìm một cây tối đại của $X$ và liệt kê các cạnh nằm ngoài nó. Hạng của $\pi_1(X)$ là bao nhiêu? Hãy đối chiếu đáp số với $E - V + 1$.
:::

::: exercise exr:svk-lean-commutator {level=1 lean=true}
Hãy chứng minh trong Lean rằng hoán tử của hai phần tử sinh của nhóm tự do trên hai chữ cái khác $1$. Trong Mathlib, `FreeGroup (Fin 2)` là nhóm tự do trên các chữ cái $0$ và $1$, và `of i` là chữ cái $i$. Đẳng thức trong nhóm này quyết định được, nhờ các từ rút gọn của `FreeGroup.toWord`.

```lean
import Mathlib.GroupTheory.FreeGroup.Reduce

open FreeGroup

example : (of 0 * of 1 * (of 0)⁻¹ * (of 1)⁻¹ : FreeGroup (Fin 2)) ≠ 1 := by
  sorry
```
:::

::: lean exr:svk-lean-commutator
:::

::: exercise exr:svk-pseudo-projective {level=2}
Cho $n \ge 2$ và cho $X_n$ là thương của đĩa $D^2$ dán mỗi điểm $z$ của $S^1$ với $e^{2 \pi i / n} z$. Hãy chứng minh rằng $X_n$ đồng phôi với đường tròn có một đĩa được gắn vào dọc theo $z \mapsto z^n$, và rằng $\pi_1(X_n) \cong \mathbb{Z}/n$. Hãy kết luận rằng các không gian $X_n$ với các $n$ khác nhau có các kiểu đồng luân khác nhau. $X_n$ nào là mặt phẳng xạ ảnh?
:::

::: exercise exr:svk-sphere-wedge-circle {level=2}
Hãy tìm nhóm cơ bản của $S^2 \vee S^1$ và của $S^1 \vee S^2 \vee \mathbb{R}P^2$, và kiểm tra giả thiết của @prop:svk-wedge. Nhóm thứ hai có abel không?
:::

::: exercise exr:svk-two-lines {level=2}
Cho $X$ là $\mathbb{R}^3$ bỏ đi hai đường thẳng phân biệt qua gốc tọa độ. Hãy chứng minh rằng $X$ co rút biến dạng lên mặt cầu đơn vị bỏ đi bốn điểm, và rằng $\pi_1(X) \cong F_3$. Nhóm là gì khi hai đường thẳng song song?
:::

::: exercise exr:svk-dihedral-index-two {level=2}
Trong nhóm nhị diện vô hạn $\mathbb{Z}/2 \ast \mathbb{Z}/2 = \langle s, t \mid s^2, t^2 \rangle$, hãy chứng minh rằng các phần tử có từ rút gọn độ dài chẵn tạo thành một nhóm con chỉ số $2$. Hãy chứng minh rằng nhóm con này được sinh bởi $s t$ và đẳng cấu với $\mathbb{Z}$. Hãy dùng @ex:svk-infinite-dihedral.
:::

::: exercise exr:svk-rp2-wedge {level=2}
Hãy tìm nhóm cơ bản của $\mathbb{R}P^2 \vee \mathbb{R}P^2$, và kiểm tra giả thiết của @prop:svk-wedge. Hãy chứng minh rằng nhóm này vô hạn, dù nhóm của mỗi $\mathbb{R}P^2$ có cấp $2$, và tìm một phần tử có cấp vô hạn.
:::

::: exercise exr:svk-abelianize-compute {level=2 compute=true}
Hãy dùng các hàm `Reduce` và `Abelianize` của gói Go `freegroup`. Hãy rút gọn các từ của @exr:svk-reduce-words. Sau đó hãy tính abel hóa của các nhóm $\langle a, b \mid a^3 b^{-2} \rangle$, $\langle a, b \mid a^2 b^2 \rangle$, $\langle a, b, c \mid a^2 b^4 c^6 \rangle$, $\langle a, b \mid a b a^{-1} b^{-2} \rangle$ và $\langle a, b, c \mid a b a^{-1} b^{-1}, a^2 c^{-3} \rangle$. Hãy kiểm tra hai nhóm đầu bằng tay.
:::

::: exercise exr:svk-klein-mobius {level=2}
Hãy chứng minh rằng phép thế $x = a b$, $y = b^{-1}$ cho một đẳng cấu từ $\langle a, b \mid a b a b^{-1} \rangle$ đến $\langle x, y \mid x^2 y^2 \rangle$. Vậy chai Klein $K$ và mặt $N_2$ của @prop:svk-surfaces có các nhóm đẳng cấu. (Hãy tìm phép thế ngược, và dùng @thm:pres-dyck theo cả hai chiều.)
:::

::: exercise exr:svk-arcs-circle {level=2}
Hãy phủ $S^1$ bởi các cung mở $U = S^1 \setminus \{ -1 \}$ và $V = S^1 \setminus \{ 1 \}$, với điểm gốc $i$. Hãy chứng minh rằng ánh xạ $\pi_1(U) \ast \pi_1(V) \to \pi_1(S^1)$ không toàn ánh. Hãy tìm bước trong chứng minh của @thm:svk-van-kampen bị hỏng, và giải thích vì sao vòng chạy một lần quanh đường tròn không viết được thành một tích các vòng trong $U$ và trong $V$ tại $i$.
:::

::: exercise exr:svk-universal-proof {level=3}
Hãy chứng minh @thm:svk-free-product-universal. Hãy chứng minh rằng công thức của $\varphi$ trên các từ rút gọn là một đồng cấu, bằng tác động của @prop:svk-reduced-words hoặc bằng quy nạp theo độ dài của từ. Hãy chứng minh rằng đó là đồng cấu duy nhất mở rộng các ánh xạ $\varphi_\alpha$.
:::

::: exercise exr:svk-tree-contractible {level=3}
Hãy chứng minh rằng mọi cây $T$ đều co rút được, dù có hữu hạn hay vô hạn cạnh. Cố định một đỉnh $x_0$, và cho $d(v)$ là số cạnh nhỏ nhất của một hành trình từ $x_0$ đến đỉnh $v$. Hãy chứng minh rằng mỗi cạnh nối hai đỉnh $v$ và $w$ với $d(w) = d(v) + 1$, và rằng mỗi đỉnh $v \neq x_0$ nằm trên đúng một cạnh $e_v$ đến một đỉnh gần $x_0$ hơn. Hãy dùng sự kiện rằng một hành trình đóng có độ dài dương không bao giờ quay ngược lại theo cạnh vừa đi thì chứa một hành trình đóng qua các cạnh phân biệt. Trong khoảng thời gian $[2^{-n-1}, 2^{-n}]$, hãy trượt mỗi cạnh $e_v$ với $d(v) = n + 1$ vào đầu mút thấp hơn của nó. Hãy chứng minh rằng điều này cho một phép co rút $T$, nhờ @lem:htpy-quotient-product.
:::

::: exercise exr:svk-genus-onto-free {level=3}
Cho $g \ge 2$. Hãy chứng minh rằng đồng cấu với $a_1 \mapsto a$, $a_2 \mapsto b$ và mọi phần tử sinh khác $\mapsto 1$ được định nghĩa tốt từ nhóm của $M_g$ lên nhóm tự do $F_2$. Hãy kết luận rằng nhóm của $M_g$ không abel. Hãy tìm một ánh xạ $M_g \to S^1 \vee S^1$ cảm sinh đồng cấu này.
:::

::: exercise exr:svk-torus-knot {level=3}
Cho $p, q \ge 1$ nguyên tố cùng nhau, và cho $k_{p, q}$ là đường cong $\theta \mapsto (e^{i p \theta}, e^{i q \theta}) / \sqrt{2}$ trong $S^3$. Hãy điều chỉnh chứng minh của @prop:svk-trefoil để chứng minh rằng $S^3 \setminus k_{p, q}$ có nhóm $\langle x, y \mid x^p = y^q \rangle$. Hãy chứng minh rằng nhóm này là $\mathbb{Z}$ khi $p = 1$, và không abel khi $p, q \ge 2$.
:::

::: exercise exr:svk-seifert {level=4 source=seifert1931}
Seifert đã dựng các không gian chiều $3$ bằng cách dán các mảnh đơn giản dọc theo biên của chúng và đã tính nhóm của chúng. Cho $p \ge 0$ và $q$ là các số nguyên nguyên tố cùng nhau. Hãy dán hai xuyến đặc $S^1 \times D^2$ dọc theo các xuyến biên của chúng bởi một phép đồng phôi $h$. Cho $h$ gửi đường tròn $\{ 1 \} \times S^1$ của xuyến thứ hai đến một đường cong trên xuyến thứ nhất đi $p$ lần dọc theo $S^1 \times \{ 1 \}$ và $q$ lần dọc theo $\{ 1 \} \times S^1$. Hãy chứng minh rằng kết quả có nhóm $\mathbb{Z}/p$, trong đó $\mathbb{Z}/0 = \mathbb{Z}$. Giá trị nào của $p$ cho nhóm của $S^3$, xem như hai xuyến đặc như trong @prop:svk-trefoil? (Hãy gắn xuyến đặc thứ hai như một đĩa rồi một quả cầu.)
:::

::: exercise exr:svk-van-kampen {level=4 source=vankampen1933}
Van Kampen cũng đã xét các phép phủ có giao không liên thông. Cho $X = U \cup V$ với $U$ và $V$ mở và liên thông đường, và cho $U \cap V$ có đúng hai thành phần liên thông đường $A$ và $B$. Cho $a \in A$ và $b \in B$, và cho $\gamma$ là một đường đi từ $a$ đến $b$ trong $U$ nối tiếp bởi một đường đi từ $b$ đến $a$ trong $V$. Hãy chứng minh rằng $\pi_1(X, a)$ được sinh bởi $[\gamma]$ và bởi ảnh của $\pi_1(U, a)$ và $\pi_1(V, a)$. Hãy áp dụng điều này cho mặt xuyến, được phủ bởi hai hình vành khăn mở có giao là hai hình vành khăn. Nếu $U$ và $V$ đơn liên, hãy chứng minh rằng $\pi_1(X, a)$ là cyclic.
:::

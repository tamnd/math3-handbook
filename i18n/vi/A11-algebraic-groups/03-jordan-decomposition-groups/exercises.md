---
title: "Bài tập"
source: content/A11-algebraic-groups/03-jordan-decomposition-groups/exercises.md
source_hash: "48647d52"
translator: agent
reviewed_by: ""
---

Trong mọi bài tập, $k$ là một trường đóng đại số có số mũ đặc số $p$, và mọi nhóm là nhóm đại số tuyến tính trên $k$.

::: exercise exr:jdgr-triangular {level=1}
Cho $g \in \mathrm{GL}_2$ có các hàng $(1, 1)$ và $(0, -1)$. Chứng minh rằng $g_s = g$ khi $\operatorname{char} k \neq 2$, nên $g_s$ không phải là phần đường chéo của $g$. Tìm $g_s$ và $g_u$ khi $\operatorname{char} k = 2$.
:::

::: exercise exr:jdgr-trace-test {level=1}
Chứng minh rằng $g \in \mathrm{GL}_2$ lũy đơn khi và chỉ khi $\operatorname{tr} g = 2$ và $\det g = 1$. Cho $\operatorname{char} k \notin \{2, 3\}$. Tìm một ma trận trong $\mathrm{GL}_3$ có vết $3$ và định thức $1$ mà không lũy đơn.
:::

::: exercise exr:jdgr-finite-order {level=1}
Cho $g \in G$ với $g^m = e$, trong đó $m \ge 1$ và $m \neq 0$ trong $k$. Chứng minh rằng $g$ nửa đơn. Cho một ví dụ về một phần tử có cấp hữu hạn mà không nửa đơn.
:::

::: exercise exr:jdgr-unipotent-images {level=1}
Cho $U$ và $U'$ là các nhóm lũy đơn, và cho $\varphi \colon U \to H$ là một đồng cấu. Chứng minh rằng $U \times U'$ và $\varphi(U)$ là các nhóm lũy đơn.
:::

::: exercise exr:jdgr-dim-zero-unipotent {level=1}
Chứng minh rằng một nhóm lũy đơn có số chiều $0$ là tầm thường khi $\operatorname{char} k = 0$. Cho một ví dụ về một nhóm lũy đơn không tầm thường có số chiều $0$ khi $\operatorname{char} k = p > 0$.
:::

::: exercise exr:jdgr-ad-semisimple {level=2}
Cho $g \in \mathrm{GL}_n$ và cho $\operatorname{Ad}(g)$ là toán tử $X \mapsto gXg^{-1}$ trên $\mathfrak{gl}_n$. Chứng minh rằng $g$ nửa đơn khi và chỉ khi $\operatorname{Ad}(g)$ nửa đơn. Chứng minh rằng $\operatorname{Ad}(g)$ lũy đơn khi và chỉ khi $g = cu$ với $c \in k^\times$ và $u$ lũy đơn.
:::

::: exercise exr:jdgr-orthogonal {level=2}
Cho $B$ là một ma trận khả nghịch cỡ $n \times n$, và cho $g \in \mathrm{GL}_n$ thỏa mãn $g^{\mathsf T}Bg = B$. Không dùng @thm:jdgr-jordan, chứng minh rằng $g_s^{\mathsf T}Bg_s = B$ và $g_u^{\mathsf T}Bg_u = B$. Bạn có thể dùng $(g^{\mathsf T})_s = (g_s)^{\mathsf T}$, $(g^{-1})_s = (g_s)^{-1}$ và $(xgx^{-1})_s = xg_sx^{-1}$; hãy chứng minh ba quy tắc này trước.
:::

::: exercise exr:jdgr-noncommutative-semisimple {level=2}
Cho $\operatorname{char} k \notin \{2, 3\}$. Nhóm đối xứng $S_3$ tác động lên mặt phẳng $\{x_1 + x_2 + x_3 = 0\}$ của $k^3$ bằng cách hoán vị các tọa độ, và điều này cho một nhóm con hữu hạn $G \subseteq \mathrm{GL}_2$. Chứng minh rằng mọi phần tử của $G$ đều nửa đơn, nhưng $G$ không liên hợp với một nhóm con của $D_2$. Giả thiết nào của @lem:jdgr-common-basis không thỏa mãn?
:::

::: exercise exr:jdgr-order-unipotent {level=2}
Cho $\operatorname{char} k = p > 0$, và cho $u \in \mathrm{GL}_n$ lũy đơn với $u \neq 1$. Cho $m$ là cỡ của khối Jordan lớn nhất của $u$. Chứng minh rằng cấp của $u$ là $p^r$ với $r$ nhỏ nhất có $p^r \ge m$.
:::

::: exercise exr:jdgr-sl2-cone {level=2}
Chứng minh rằng $N \mapsto 1 + N$ ánh xạ tập các ma trận $N$ có các hàng $(a, b)$ và $(c, -a)$ với $a^2 + bc = 0$ song ánh lên $(\mathrm{SL}_2)_u$, và rằng ánh xạ này là một đẳng cấu đa tạp. Chứng minh rằng $a^2 + bc$ là một đa thức bất khả quy, nên $(\mathrm{SL}_2)_u$ bất khả quy, có số chiều $2$.
:::

::: exercise exr:jdgr-compute {level=2 compute=true}
Trên $\mathbb{F}_7$, cho $g$ có các hàng $(4, 2, 4, 4)$, $(5, 2, 3, 3)$, $(5, 2, 4, 2)$ và $(3, 3, 3, 4)$, và cho $h$ có các hàng $(5, 6, 6, 0)$, $(1, 0, 6, 3)$, $(6, 1, 4, 4)$ và $(4, 3, 6, 6)$. Dùng hàm `Decompose` của gói `examples/A11/jordan` để tìm các phần của $g$ và $h$.

1. Phân tích các đa thức đặc trưng thành nhân tử bằng `CharPoly` và `Radical`. Chứng minh rằng $g_s$ không chéo hóa được trên $\mathbb{F}_7$, nhưng $g_s$ chéo hóa được trên $\mathbb{F}_{49}$.
2. Kiểm tra rằng $g_u^7 = 1$, như @prop:jdgr-char-p-unipotent dự đoán.
3. Kiểm tra rằng $h \in \mathrm{Sp}_4(\mathbb{F}_7)$ với dạng $J$ có các khối $0, 1$ ở hàng thứ nhất và $-1, 0$ ở hàng thứ hai, và rằng $h_s$ và $h_u$ nằm trong $\mathrm{Sp}_4$.
:::

::: exercise exr:jdgr-lean {level=2 lean=true}
Mathlib có phân tích Jordan-Chevalley của một tự đồng cấu trên một trường hoàn thiện dưới tên `Module.End.exists_isNilpotent_isSemisimple`. Kết quả này cho $n$ và $s$ trong đại số con sinh bởi $f$. Với một tự đồng cấu của $\mathbb{Q}^3$, hãy suy ra rằng $n$ và $s$ giao hoán với nhau.

```lean
import Mathlib

example (f : Module.End ℚ (Fin 3 → ℚ)) :
    ∃ n s : Module.End ℚ (Fin 3 → ℚ),
      IsNilpotent n ∧ s.IsSemisimple ∧ Commute n s ∧ f = n + s := by
  sorry
```
:::

::: exercise exr:jdgr-burnside-real {level=3}
Cho $A \subseteq \operatorname{End}(\mathbb{R}^2)$ là đại số sinh bởi $1$ và phép quay $J$ một góc vuông.

1. Chứng minh rằng $A$ là một đại số con, rằng không đường thẳng nào của $\mathbb{R}^2$ bất biến dưới $A$, và rằng $A \neq \operatorname{End}(\mathbb{R}^2)$. Vậy @lem:jdgr-burnside sai trên $\mathbb{R}$.
2. Chứng minh rằng nhóm $\{1 + tE_{12} : t \in \mathbb{R}\}$ vẫn giữ cố định một đường thẳng. Chứng minh rằng phần 1 của @thm:jdgr-kolchin đúng trên mỗi trường $F$, cho một nhóm các ma trận lũy đơn trên $F$. Gợi ý: chuyển sang một bao đóng đại số của $F$, và để ý rằng các vectơ cố định tạo thành hạt nhân của một hệ phương trình tuyến tính trên $F$.
:::

::: exercise exr:jdgr-unipotent-variety {level=3}
Cho $n \ge 1$ và cho $u_0 = 1 + \sum_{i < n} E_{i, i+1}$.

1. Chứng minh rằng một ma trận tam giác trên ngặt $N$ với $N_{i, i+1} \neq 0$ với mọi $i$ liên hợp với $u_0 - 1$. Suy ra rằng lớp của $u_0$ trù mật trong $1 + \mathfrak{n}_n$, trong đó $\mathfrak{n}_n$ là không gian các ma trận tam giác trên ngặt.
2. Chứng minh rằng $(\mathrm{GL}_n)_u$ là bao đóng của lớp của $u_0$, nên tập này bất khả quy.
3. Từ @exr:lnag-nilpotent-orbits và @prop:jdgr-closed-sets, phần 3, suy ra rằng $\dim (\mathrm{GL}_n)_u = n^2 - n$.
:::

::: exercise exr:jdgr-gln-classes {level=3}
Cho $g \in \mathrm{GL}_n$ và cho $C(g)$ là lớp liên hợp của $g$.

1. Chứng minh rằng $g_s \in \overline{C(g)}$. Gợi ý: cho $g$ ở dạng Jordan, liên hợp $g$ bởi $\operatorname{diag}(1, s^{-1}, s^{-2}, \dots, s^{1-n})$ với $s \neq 0$, và dùng giá trị tại $s = 0$ như trong chứng minh của @prop:jdgr-sl2-classes.
2. Cho $g$ nửa đơn với các trị riêng khác nhau $\lambda_1, \dots, \lambda_r$. Chứng minh rằng $C(g)$ là tập các $x$ với $\chi_x = \chi_g$ và $(x - \lambda_1) \cdots (x - \lambda_r) = 0$, nên lớp này đóng.
3. Suy ra rằng $C(g)$ đóng khi và chỉ khi $g$ nửa đơn.
:::

::: exercise exr:jdgr-log-unipotent {level=4 source=milne2015a}
Cho $\operatorname{char} k = 0$, cho $U \subseteq \mathrm{GL}_n$ là một nhóm con lũy đơn đóng, và cho $\mathfrak{u} = \operatorname{Lie}(U) \subseteq \mathfrak{gl}_n$. Chứng minh rằng $\log$ ánh xạ $U$ lên $\mathfrak{u}$ và rằng $\exp \colon \mathfrak{u} \to U$ là một đẳng cấu đa tạp. Bạn có thể theo các bước sau.

1. Tập $\mathcal{N}$ các ma trận lũy linh và tập $(\mathrm{GL}_n)_u$ là đóng, và $\exp \colon \mathcal{N} \to (\mathrm{GL}_n)_u$ và $\log$ là các cấu xạ nghịch đảo của nhau.
2. Với $u \in U$ và $f \in J_U$, đa thức $t \mapsto f(\exp(t\log u))$ bằng $0$. Hệ số của $t$ trong đa thức này chỉ ra rằng $\log u \in \mathfrak{u}$, theo @thm:lnag-lie-algebra, phần 1.
3. Tập $\log(U)$ đóng và bất khả quy trong $\mathfrak{u}$, có số chiều $\dim U = \dim \mathfrak{u}$. Dùng @prop:jdgr-char-zero-unipotent, phần 3.
:::

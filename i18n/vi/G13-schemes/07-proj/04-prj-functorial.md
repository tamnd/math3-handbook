---
title: "Các ánh xạ và phép đổi cơ sở"
source: content/G13-schemes/07-proj/04-prj-functorial.md
source_hash: "2441eb0f"
translator: agent
reviewed_by: ""
---

## Các đồng cấu của vành phân bậc

Ba dạng $F_0, F_1, F_2$ cùng bậc theo hai biến xác định một ánh xạ $(s : t) \mapsto (F_0 : F_1 : F_2)$ từ đường thẳng đến mặt phẳng, ở những nơi mà chúng không đồng thời bằng $0$. Theo ngôn ngữ của các vành, đây là một đồng cấu $x_i \mapsto F_i$ nhân các bậc với một hằng số.

::: proposition prop:prj-maps (Các cấu xạ từ các đồng cấu) {lean="none: Mathlib chỉ có cấu xạ cho các phần tử bậc một, và không có tính duy nhất"}
Cho $\varphi : S_\bullet \to T_\bullet$ là một đồng cấu vành và $d \ge 1$ với $\varphi(S_n) \subseteq T_{dn}$ với mọi $n$. Gọi $U$ là tập các $\mathfrak{q} \in \operatorname{Proj} T_\bullet$ với $\varphi(S_+) \not\subseteq \mathfrak{q}$.

1. Tập $U$ là mở, và có đúng một cấu xạ $\psi : U \to \operatorname{Proj} S_\bullet$ có tính chất sau. Với mọi phần tử thuần nhất $f \in S_\bullet$ bậc dương, $\psi^{-1}(D_+(f)) = D_+(\varphi(f))$, và trên tập này $\psi$ được cho bởi $S_{(f)} \to T_{(\varphi(f))}$, $a/f^m \mapsto \varphi(a)/\varphi(f)^m$.
2. Nếu $d = 1$ và $\varphi$ là toàn ánh thì $U = \operatorname{Proj} T_\bullet$, và $\psi$ là một phép nhúng đóng với ảnh $V_+(\ker\varphi)$.
:::

::: proof
1. Tập $U$ là hợp của các $D_+(\varphi(f))$. Các đồng cấu đã cho giao hoán với các ánh xạ phân thức $S_{(f)} \to S_{(fg)}$. Vậy trên $D_+(\varphi(f)) \cap D_+(\varphi(g))$ các cấu xạ ứng với $f$ và $g$ trùng nhau, và chúng dán lại (@prop:lrs-glue-morphisms). Trên các điểm, $\psi$ là $\mathfrak{q} \mapsto \varphi^{-1}(\mathfrak{q})$, và điều này cho nghịch ảnh của $D_+(f)$.
2. Ở đây $\varphi(S_+) = T_+$, và $T_\bullet = S_\bullet/\ker\varphi$ như một vành phân bậc. Phần còn lại là @eq:prj-ideal-pieces.
:::

::: example ex:prj-projection (Phép chiếu tuyến tính)
Với $0 \le r < n$, phép bao hàm $A[x_0, \dots, x_r] \to A[x_0, \dots, x_n]$ cho cấu xạ
$$ \mathbb{P}^n_A \setminus V_+(x_0, \dots, x_r) \to \mathbb{P}^r_A , \qquad (a_0 : \dots : a_n) \mapsto (a_0 : \dots : a_r) . $$ {#eq:prj-projection}
Lược đồ con đóng $V_+(x_0, \dots, x_r)$ là *tâm* của phép chiếu. Nó là một không gian xạ ảnh có số chiều $n - r - 1$ trên $A$. Với $r = 0$ thì đích là $\operatorname{Spec} A$, và cấu xạ thác triển được. Với $r \ge 1$ và $A \ne 0$ thì không có thác triển nào lên toàn bộ $\mathbb{P}^n_A$. Thật vậy, hãy làm việc trên một trường thặng dư $\kappa$ của $A$, và cố định một điểm của tâm có các tọa độ trong $\kappa$. Phép chiếu là hằng trên mỗi đường thẳng qua điểm này mà không nằm trong tâm, và các đường thẳng ấy không cho tất cả cùng một giá trị. Nếu tâm là một điểm thì các đường thẳng khác nhau có các giá trị khác nhau.
:::

Tập $U$ có thể nhỏ hơn tập mà trên đó có một cấu xạ. Với $x \mapsto x^2$ và $y \mapsto xy$ trên $k[x, y]$, ta có $U = D_+(x)$. Nhưng cấu xạ $(x^2 : xy) = (x : y)$ là đồng nhất ở đó, và nó thác triển lên $\mathbb{P}^1_k$.

## Phép đổi cơ sở

Một đồng cấu vành $A \to S_0$ làm cho $S_\bullet$ thành một $A$-đại số phân bậc. Khi đó mỗi $S_n$ là một $A$-môđun. Vành $S_0$ có thể khác $A$.

::: proposition prop:prj-base-change (Proj giao hoán với phép đổi cơ sở) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $S_\bullet$ là một $A$-đại số phân bậc và cho $A \to B$ là một đồng cấu vành. Cho $S_\bullet \otimes_A B$ phân bậc với phần bậc $n$ là $S_n \otimes_A B$. Khi đó
$$ \operatorname{Proj}(S_\bullet \otimes_A B) \cong \operatorname{Proj} S_\bullet \times_{\operatorname{Spec} A} \operatorname{Spec} B , $$ {#eq:prj-base-change}
và $D_+(f \otimes 1)$ là nghịch ảnh của $D_+(f)$ với mỗi phần tử thuần nhất $f$ bậc dương.
:::

::: proof
Đặt $T_\bullet = S_\bullet \otimes_A B$. Ta có $T_{f \otimes 1} = S_f \otimes_A B$. Tích tensor bảo toàn các tổng trực tiếp, nên phần bậc $0$ là
$$ T_{(f \otimes 1)} = S_{(f)} \otimes_A B . $$ {#eq:prj-base-change-pieces}
Các ảnh của các phần tử thuần nhất của $S_+$ sinh ra iđêan $T_+$. Vậy các tập $D_+(f \otimes 1)$ phủ $\operatorname{Proj} T_\bullet$. Tích thớ được phủ bởi các tập mở $D_+(f) \times_{\operatorname{Spec} A} \operatorname{Spec} B$ (@lem:fpr-open), và chúng là các phổ của các vành $S_{(f)} \otimes_A B$ (@lem:fpr-affine). Các đẳng cấu @eq:prj-base-change-pieces tương thích với các phân thức, nên chúng dán lại.
:::

Nói riêng, thớ của $\operatorname{Proj} S_\bullet$ trên một điểm $\mathfrak{p}$ của $\operatorname{Spec} A$ là $\operatorname{Proj}(S_\bullet \otimes_A \kappa(\mathfrak{p}))$. Với các phương trình có hệ số nguyên, ta rút gọn các hệ số modulo $p$.

::: example ex:prj-conic (Một đường cônic trên các số nguyên)
Cho $C = \operatorname{Proj} \mathbb{Z}[x, y, z]/(x^2 + y^2 - z^2)$. Thớ của nó trên một số nguyên tố lẻ $p$ là đường cônic $x^2 + y^2 = z^2$ trên $\mathbb{F}_p$. Phép thế $u = z - x$, $v = y$, $w = z + x$ có định thức $\pm 2$, một phần tử khả nghịch modulo $p$, và cho $uw = v^2$. Vậy thớ này đẳng cấu với $\mathbb{P}^1_{\mathbb{F}_p}$ theo @eq:prj-weighted không có $w$, và nó có $p + 1$ điểm trên $\mathbb{F}_p$. Trên $2$ ta có
$$ x^2 + y^2 - z^2 = (x + y + z)^2 \quad \text{trong } \mathbb{F}_2[x, y, z] . $$ {#eq:prj-double-line}
Thớ này là một đường thẳng kép. Về mặt tập hợp, nó là một đường thẳng với $3$ điểm trên $\mathbb{F}_2$, và mọi mảnh đều có các hàm lũy linh khác không (@fig:prj-conic-over-z).
:::

::: figure fig:prj-conic-over-z {fig=g13-prj-conic-over-z width=0.95}
Đường cônic $x^2 + y^2 = z^2$ trên $\operatorname{Spec}\mathbb{Z}$. Trên $3$, $5$ và $7$ thớ là một đường cônic trơn. Trên $2$ nó là một đường thẳng kép, được vẽ bằng hai nét. Các số cho biết số điểm trên $\mathbb{F}_p$.
:::

Với một lược đồ $S$ không afin, ở đây ta không định nghĩa một Proj trên $S$. Đầu vào sẽ là một họ các đại số phân bậc trên các tập mở afin của $S$, và ngôn ngữ cho nó xuất hiện trong Chương 8. Không gian xạ ảnh trên $S$ thì ta đã có từ @eq:fpr-spaces.

::: check chk:prj-functorial
1. Cấu xạ nào ứng với $k[x_0, x_1, x_2] \to k[s, t]$, $x_0 \mapsto s^2$, $x_1 \mapsto st$, $x_2 \mapsto t^2$? Tập $U$ và ảnh là gì?
2. Mô tả các thớ của $\operatorname{Proj}\mathbb{Z}[x, y]/(x^2 - 5y^2)$ trên $2$, $3$, $5$ và $11$.
3. Cho $S_\bullet = \mathbb{Z}[x, y]/(2x, 2y)$. Tìm mọi thớ của $\operatorname{Proj} S_\bullet \to \operatorname{Spec}\mathbb{Z}$. Vành $S_0$ là gì?
4. Vì sao phép chiếu $\mathbb{P}^2_k$ từ điểm $(0 : 0 : 1)$ không thác triển được đến điểm này?
:::

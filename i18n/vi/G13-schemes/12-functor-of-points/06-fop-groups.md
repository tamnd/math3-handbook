---
title: "Lược đồ nhóm"
source: content/G13-schemes/12-functor-of-points/06-fop-groups.md
source_hash: "30710a84"
translator: agent
reviewed_by: ""
---

## Nhóm cho mọi lược đồ thử

Đường tròn và $\operatorname{GL}_n$ cho một nhóm với mỗi vành. Các điểm của các không gian này không tạo thành một nhóm theo cách có ích, nên ta đặt cấu trúc nhóm lên hàm tử.

::: definition def:fop-group-scheme (Lược đồ nhóm)
Một **lược đồ nhóm** trên $S$ là một $S$-lược đồ $G$ cùng với một cấu trúc nhóm trên $G(T)$ với mỗi $S$-lược đồ $T$, sao cho các ánh xạ $G(T) \to G(T')$ là các đồng cấu. Một *đồng cấu của các lược đồ nhóm* $G \to H$ là một $S$-cấu xạ sao cho mọi ánh xạ $G(T) \to H(T)$ là đồng cấu nhóm.
:::

::: lean def:fop-group-scheme
:::

Theo bổ đề Yoneda, cho một cấu trúc như vậy cũng là cho ba cấu xạ. Các phép nhân $G(T) \times G(T) \to G(T)$ tạo thành một ánh xạ tự nhiên từ hàm tử của $G \times_S G$ đến $h_G$ (@eq:fpr-functor-base). Vậy chúng đến từ một cấu xạ $m : G \times_S G \to G$. Các phần tử đơn vị đến từ một cấu xạ $e : S \to G$, và các nghịch đảo đến từ một cấu xạ $G \to G$. Các luật của nhóm trở thành các đẳng thức giữa các cấu xạ, chẳng hạn $m \circ (m \times \operatorname{id}) = m \circ (\operatorname{id} \times m)$. Nếu $S = \operatorname{Spec} k$ thì theo @thm:fop-rings chỉ cần cho các nhóm $G(A)$ với các $k$-đại số $A$. Với $G = \operatorname{Spec} B$ afin, cấu xạ $m$ là một đồng cấu $B \to B \otimes_k B$.

::: example ex:fop-groups (Bốn lược đồ nhóm)
| Lược đồ nhóm | Các điểm trong $A$ | Vành | Đồng cấu của $m$ |
| --- | --- | --- | --- |
| $\mathbb{G}_a$ | $A$ với phép cộng | $k[x]$ | $x \mapsto x \otimes 1 + 1 \otimes x$ |
| $\mathbb{G}_m$ | $A^\times$ | $k[x, x^{-1}]$ | $x \mapsto x \otimes x$ |
| $\operatorname{GL}_n$ | các ma trận khả nghịch | $k[x_{ij}, 1/\det]$ | $x_{ij} \mapsto \sum_l x_{il} \otimes x_{lj}$ |
| đường tròn $C$ | $x^2 + y^2 = 1$ | $k[x, y]/(x^2 + y^2 - 1)$ | $x \mapsto x \otimes x - y \otimes y$, $y \mapsto x \otimes y + y \otimes x$ |

Định thức là một đồng cấu $\operatorname{GL}_n \to \mathbb{G}_m$. Ánh xạ $A^\times \to A^\times$, $a \mapsto a^2$, là một đồng cấu $\mathbb{G}_m \to \mathbb{G}_m$.
:::

::: pitfall pit:fop-point-set (Tập các điểm không phải là một nhóm)
Các điểm của không gian $\mathbb{G}_a = \mathbb{A}^1_k$ không có phép cộng có ích nào. Một điểm của $\mathbb{G}_a \times_k \mathbb{G}_a$ chứa nhiều thông tin hơn một cặp điểm. Trên cặp gồm hai điểm tổng quát có điểm tổng quát của mặt phẳng và các điểm tổng quát của vô hạn đường cong. Cấu xạ $m$ gửi điểm tổng quát của mặt phẳng đến điểm tổng quát của $\mathbb{A}^1_k$, nhưng nó gửi điểm tổng quát của đường cong $x + y = 0$ đến điểm $0$. Vậy một cặp điểm không có tổng.
:::

## Hạt nhân và các căn của đơn vị

Với một đồng cấu $f : G \to H$, các nhóm $\ker(G(T) \to H(T))$ là các giá trị của tích thớ $G \times_H S$ của $f$ và $e : S \to H$. Vậy hạt nhân của $f$ lại là một lược đồ nhóm. Nếu $H$ tách thì đó là thớ đóng của $f$ trên phần tử đơn vị.

::: definition def:fop-mu (Các căn của đơn vị) {lean="none: Mathlib có nhóm các căn của đơn vị của một vành, nhưng không có lược đồ"}
Cho $n \ge 1$. **Lược đồ các căn bậc n của đơn vị** $\mu_n$ trên $S$ là hạt nhân của $\mathbb{G}_m \to \mathbb{G}_m$, $a \mapsto a^n$. Vậy
$$ \mu_n(A) = \{ a \in A : a^n = 1 \} , \qquad \mu_n = \operatorname{Spec} k[x]/(x^n - 1) \quad\text{với } S = \operatorname{Spec} k . $$ {#eq:fop-mu}
:::

Vành này tự do trên $k$ với cơ sở $1, x, \dots, x^{n - 1}$. Vậy $\mu_n$ là một họ phẳng gồm $n$ điểm, đếm theo bậc và bội. Trong @fig:fop-mu bạn thấy $\mu_3$ trên bốn số nguyên tố.

::: figure fig:fop-mu {fig=g13-fop-mu width=0.95}
Lược đồ $\mu_3$ trên các số nguyên tố $2$, $3$, $5$ và $7$. Một chương trình đã phân tích $x^3 - 1$. Trên $2$ và $5$ có một điểm bậc $1$ và một điểm bậc $2$, trên $3$ có một điểm bội ba, và trên $7$ có ba điểm.
:::

::: example ex:fop-mu-two (Các căn bậc hai của một)
Nhóm $\mu_2(A)$ có $2, 2, 4, 2$ phần tử với $A = \mathbb{Z}/5, \mathbb{Z}/7, \mathbb{Z}/8, \mathbb{Z}/9$. Trong $\mathbb{Z}/8$ cả bốn lớp lẻ có bình phương $1$. Lược đồ $\mu_2 = \operatorname{Spec}\mathbb{Z}[x]/(x^2 - 1)$ là hợp của hai lát cắt $x = 1$ và $x = -1$, và chúng gặp nhau trên số nguyên tố $2$.
:::

Cho $p$ là một số nguyên tố và $k$ là một vành trong đó $p = 0$. Khi đó $(a + b)^p = a^p + b^p$ trong mọi $k$-đại số. Vậy *ánh xạ Frobenius* $a \mapsto a^p$ là một đồng cấu $\mathbb{G}_a \to \mathbb{G}_a$. Hạt nhân của nó là
$$ \alpha_p = \operatorname{Spec} k[x]/(x^p) , \qquad \alpha_p(A) = \{ a \in A : a^p = 0 \} . $$ {#eq:fop-alpha}
Nếu $k$ là một trường thì $\alpha_p(K)$ là nhóm tầm thường với mỗi trường $K$ trên $k$. Một nhóm có một phần tử trông thật nhàm chán, nhưng lược đồ $\alpha_p$ không phải là $\operatorname{Spec} k$: chẳng hạn $\alpha_p(k[\varepsilon]) \cong k$. Lược đồ $\mu_n$ tồn tại trên mọi đáy, nhưng $\alpha_p$ chỉ tồn tại ở nơi $p = 0$.

## Trơn hay không

Trên một trường đặc số $p$, lược đồ $\mu_p = \operatorname{Spec} k[x]/((x - 1)^p)$ không thu gọn, nên nó không trơn. Điều này cũng đúng với $\alpha_p$. Trong đặc số $0$ điều này không thể xảy ra, theo một định lý mang tên Cartier.

::: theorem thm:fop-cartier (Cartier) {lean="none: stated here, not proved"}
Cho $k$ là một trường đặc số $0$ và $G$ là một lược đồ nhóm kiểu hữu hạn địa phương trên $k$. Khi đó $G$ trơn trên $k$.
:::

Bạn có thể đọc một chứng minh trong [@stacksproject2026, Tag 047N]. Ý tưởng là sau khi đổi cơ sở lên một bao đóng đại số của $k$, các phép tịnh tiến dời $e$ đến mọi điểm đóng khác, nên bó các vi phân là tự do, và trong đặc số $0$ một bó vi phân tự do cho tính trơn. Vậy một hệ phương trình đa thức trên $\mathbb{Q}$ có các nghiệm tạo thành một nhóm trong mọi $\mathbb{Q}$-đại số thì xác định một lược đồ trơn. Ta không phải tính một đạo hàm nào.

Không gian tiếp xúc $T_eG$ của một lược đồ nhóm trên $k$ là một không gian vectơ, và theo @ex:fop-tangent-groups nó gồm mọi ma trận với $\operatorname{GL}_n$. Hoán tử của các ma trận cũng đến từ nhóm, và nó làm cho $T_eG$ thành một đại số Lie (A9).

::: check chk:fop-groups
1. Viết phép nghịch đảo của $\operatorname{GL}_2$ thành một đồng cấu của vành $k[x_{ij}, 1/\det]$.
2. Ánh xạ $a \mapsto 1 + a$ có phải là một đồng cấu $\alpha_2 \to \mu_2$ trên $\mathbb{F}_2$ không? Hãy thử nó trên $A = \mathbb{F}_2[s, t]/(s^2, t^2)$.
3. Với những số nguyên tố $p$ nào thì thớ của $\mu_6$ trên $p$ là thu gọn?
4. Tìm $T_1\mu_n$ trên một trường $k$. Khi nào nó khác $0$?
:::

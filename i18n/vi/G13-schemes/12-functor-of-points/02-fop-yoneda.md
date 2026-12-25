---
title: "Lược đồ như hàm tử"
source: content/G13-schemes/12-functor-of-points/02-fop-yoneda.md
source_hash: "5cbac9bd"
translator: agent
reviewed_by: ""
---

## Hàm tử của một lược đồ

Cố định một lược đồ cơ sở $S$. Mọi lược đồ trong mục này là các $S$-lược đồ, và $X(T)$ là tập các $S$-cấu xạ $T \to X$. Với $S = \operatorname{Spec}\mathbb{Z}$ đây không phải là một điều kiện, vì mỗi lược đồ có đúng một cấu xạ đến $\operatorname{Spec}\mathbb{Z}$.

::: definition def:fop-points (Hàm tử điểm)
**Hàm tử điểm** của một $S$-lược đồ $X$ là hàm tử phản biến $h_X$ từ các $S$-lược đồ đến các tập hợp với
$$ h_X(T) = X(T) = \operatorname{Hom}_S(T, X) . $$ {#eq:fop-points}
Nó gửi một $S$-cấu xạ $g : T' \to T$ đến ánh xạ $X(T) \to X(T')$, $s \mapsto s \circ g$.
:::

::: lean def:fop-points
:::

Với $S = \operatorname{Spec} k$, trong đó $k$ là một vành, ta cũng dùng các giá trị $X(A) = X(\operatorname{Spec} A)$ cho các $k$-đại số $A$. Một đồng cấu $A \to B$ cho một cấu xạ $\operatorname{Spec} B \to \operatorname{Spec} A$, và do đó một ánh xạ $X(A) \to X(B)$. Vậy trên các vành, hàm tử là hiệp biến. Cả chương dùng một quy ước: các hàm tử trên các lược đồ là phản biến, các hàm tử trên các vành là hiệp biến. Với cùng một $X$, chúng chỉ khác nhau ở $\operatorname{Spec}$.

::: example ex:fop-vectors (Vectơ, phần tử khả nghịch và ma trận)
1. Một cấu xạ từ $T$ đến $\operatorname{Spec} B$ là một đồng cấu $B \to \Gamma(T, \mathcal{O}_T)$ (@thm:aff-adjunction). Vậy $\mathbb{A}^n(T) = \Gamma(T, \mathcal{O}_T)^n$, và $\mathbb{A}^n(A) = A^n$.
2. Lược đồ $\operatorname{Spec}\mathbb{Z}[x, x^{-1}]$ có các điểm với giá trị trong $A$ là $A^\times$. Vành $\mathbb{Z}[x_{ij}, 1/\det]$ theo $n^2$ biến cho một lược đồ $\operatorname{GL}_n$, và $\operatorname{GL}_n(A)$ là nhóm các ma trận khả nghịch trên $A$.
3. Gọi $U = \mathbb{A}^n \setminus \{ 0 \}$ là lược đồ con mở của $\mathbb{A}^n_{\mathbb{Z}}$ bằng hợp của các tập $D(x_i)$. Một vectơ $a \in A^n$ là một cấu xạ đến $\mathbb{A}^n$, và nghịch ảnh của $D(x_i)$ là $D(a_i)$. Vậy cấu xạ này có ảnh nằm trong $U$ khi và chỉ khi các tập $D(a_i)$ phủ $\operatorname{Spec} A$. Do đó $U(A)$ là tập các vectơ unimodular.
4. Với một vành địa phương $A$, tập $\mathbb{P}^n(A)$ gồm các vectơ unimodular sai khác các phần tử khả nghịch (@thm:schm-local-points). Với các vành khác có thể có nhiều điểm hơn, như @exr:schm-class-group cho thấy.
5. Tập $(X \times_S Y)(T)$ là tập các cặp trong $X(T) \times Y(T)$, theo @eq:fpr-functor-base.
:::

## Cấu xạ là ánh xạ tự nhiên

Một $S$-cấu xạ $f : X \to Y$ cho một ánh xạ $X(T) \to Y(T)$, $s \mapsto f \circ s$, với mỗi $T$. Các ánh xạ này tương thích với mọi cấu xạ $T' \to T$. Nói cách khác, chúng là một [[natural-transformation|phép biến đổi tự nhiên]] $h_X \to h_Y$ (@fig:fop-yoneda). Bổ đề Yoneda (@thm:yon-lemma, @cor:yon-hom) nói rằng không có phép biến đổi nào khác. Mọi phép biến đổi tự nhiên $\alpha : h_X \to h_Y$ đến từ đúng một cấu xạ, đó là phần tử $\alpha_X(\operatorname{id}_X)$ của $Y(X)$. Tổng quát hơn, với mỗi hàm tử phản biến $F$ từ các $S$-lược đồ đến các tập hợp, các phép biến đổi tự nhiên $h_X \to F$ là các phần tử của $F(X)$. Phạm trù các lược đồ không nhỏ, và bổ đề không đòi hỏi điều này.

::: figure fig:fop-yoneda {fig=g13-fop-yoneda width=0.95}
Một cấu xạ $f : X \to Y$ và tác dụng của nó trên các điểm. Với mỗi lược đồ thử $T$, nó là một ánh xạ giữa các tập $X(T) \to Y(T)$, và các hình vuông với các ánh xạ của một cấu xạ $T' \to T$ giao hoán. Ở đây $f$ là $x \mapsto x^2$ trên đường thẳng afin, $T = \operatorname{Spec}\mathbb{Z}/4$ và $T' = \operatorname{Spec}\mathbb{Z}/2$. Phần tử $3$ đi đến $1$ theo cả hai đường.
:::

Đặc biệt, hai lược đồ có các hàm tử đẳng cấu thì đẳng cấu, và đẳng cấu giữa các lược đồ là duy nhất khi đã cho đẳng cấu giữa các hàm tử (@cor:yon-iso).

## Chỉ cần các vành

Muốn cho một cấu xạ, ta cần một ánh xạ $X(T) \to Y(T)$ với mọi lược đồ $T$. Thường thì ta mô tả được $X(A)$ với một vành $A$, còn $X(T)$ thì ít rõ ràng hơn. Định lý tiếp theo nói rằng các vành là đủ. Điều này mạnh hơn bổ đề Yoneda, vì $X$ không nhất thiết là phổ của một vành. Vậy $\operatorname{id}_X$ không phải là một trong các điểm thử được phép dùng.

::: theorem thm:fop-rings (Các điểm với giá trị trong các vành xác định một cấu xạ) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $k$ là một vành, và cho $X$ và $Y$ là các $k$-lược đồ. Ta gửi $f$ đến họ các ánh xạ $X(A) \to Y(A)$, $s \mapsto f \circ s$. Đây là một song ánh từ các $k$-cấu xạ $X \to Y$ đến các phép biến đổi tự nhiên giữa các hàm tử $A \mapsto X(A)$ và $A \mapsto Y(A)$ trên các $k$-đại số.
:::

::: proof
Với một tập mở afin $U = \operatorname{Spec} B$ của $X$, gọi $i_U \in X(B)$ là phép bao hàm $U \to X$.

*Dựng $f$.* Cho $\alpha$ là một phép biến đổi tự nhiên, và đặt $f_U = \alpha_B(i_U) : U \to Y$. Cho $V = \operatorname{Spec} B' \subseteq U$ là một tập mở afin nhỏ hơn. Đồng cấu $B \to B'$ gửi $i_U$ đến $i_V$. Vậy $f_V = f_U|_V$, vì $\alpha$ là tự nhiên. Bây giờ cho $U$ và $U'$ là hai tập mở afin bất kỳ. Các tập mở afin $V \subseteq U \cap U'$ phủ $U \cap U'$ (@prop:schm-basis), và trên mỗi tập đó $f_U$ và $f_{U'}$ bằng $f_V$. Vậy $f_U = f_{U'}$ trên $U \cap U'$. Theo @prop:lrs-glue-morphisms có đúng một cấu xạ $f : X \to Y$ sao cho $f|_U = f_U$ với mọi $U$. Nó là một $k$-cấu xạ, vì các $f_U$ là như vậy.

*Cấu xạ $f$ cho lại $\alpha$.* Cho $s \in X(A)$. Nghịch ảnh của các tập mở afin của $X$ phủ $\operatorname{Spec} A$. Vậy có các phần tử $a_1, \dots, a_m \in A$ sinh ra iđêan đơn vị sao cho $s$ gửi $D(a_j)$ vào một tập mở afin $U_j = \operatorname{Spec} B_j$. Gọi $t_j : D(a_j) \to U_j$ là thu hẹp, nên $s|_{D(a_j)} = i_{U_j} \circ t_j$. Ta dùng tính tự nhiên của $\alpha$ cho $A \to A_{a_j}$, rồi cho đồng cấu $B_j \to A_{a_j}$ của $t_j$:
$$ \alpha(s)|_{D(a_j)} = \alpha(i_{U_j} \circ t_j) = f_{U_j} \circ t_j = (f \circ s)|_{D(a_j)} . $$ {#eq:fop-local-test}
Do đó $\alpha(s)$ và $f \circ s$ trùng nhau trên một phủ mở của $\operatorname{Spec} A$, và chúng bằng nhau.

*Tính duy nhất.* Nếu $f$ và $g$ cho cùng các ánh xạ thì $f|_U = f \circ i_U = g \circ i_U = g|_U$ với mỗi tập mở afin $U$, nên $f = g$.
:::

Các $k$-đại số tạo thành một lớp thực sự, nhưng một phép biến đổi tự nhiên được xác định bởi các giá trị của nó tại các phần tử $i_U$. Vậy các phép biến đổi này tạo thành một tập hợp.

::: example ex:fop-formulas (Công thức là cấu xạ)
1. Quy tắc $(a_0, \dots, a_n) \mapsto [a]$ của @lem:schm-vector-map gửi một vectơ unimodular đến một điểm của $\mathbb{P}^n(A)$, và nó tương thích với các đồng cấu vành. Vậy nó là một cấu xạ $\mathbb{A}^{n + 1} \setminus \{ 0 \} \to \mathbb{P}^n$. Ta không cần đến các bản đồ.
2. Một quy tắc gán cho mỗi ma trận khả nghịch trên $A$ một phần tử của $A$, tương thích với mọi đồng cấu $A \to B$, là một cấu xạ $\operatorname{GL}_n \to \mathbb{A}^1$. Vậy nó là một phần tử của $\mathbb{Z}[x_{ij}, 1/\det]$. Đó là một đa thức theo các phần tử của ma trận và theo $1/\det$, với hệ số nguyên, dùng được cho mọi vành.
:::

::: pitfall pit:fop-fields (Các trường là chưa đủ)
Các lược đồ $\operatorname{Spec} k$ và $\operatorname{Spec} k[\varepsilon]$ trên một trường $k$ có cùng các điểm trong mỗi $k$-đại số $K$ mà bản thân là một trường: chỉ một điểm, vì $\varepsilon$ phải đi đến $0$. Nhưng hai lược đồ này khác nhau. Vành $A = k[\varepsilon]$ thấy được điều đó. Ở đó lược đồ thứ hai có các điểm $\varepsilon \mapsto c\varepsilon$ với $c \in k$. Ta cần các vành thử có phần tử lũy linh.
:::

::: check chk:fop-yoneda
1. Những quy tắc $A \to A$ nào, mỗi vành $A$ một quy tắc, tương thích với mọi đồng cấu vành? Cho hai ví dụ và một quy tắc không tương thích.
2. Lược đồ $\mathbb{A}^2 \setminus \{ 0 \}$ có bao nhiêu điểm với giá trị trong $\mathbb{Z}/6$?
3. Cho $X = \operatorname{Spec}\mathbb{Z}[x, y]/(xy)$. So sánh $X(\mathbb{Z}/6)$ với hợp của hai trục tọa độ trong $(\mathbb{Z}/6)^2$.
4. Trong chứng minh của @thm:fop-rings, ta dùng ở đâu việc $Y$ là một lược đồ, hay ít nhất là một không gian mà các cấu xạ vào nó dán được?
:::

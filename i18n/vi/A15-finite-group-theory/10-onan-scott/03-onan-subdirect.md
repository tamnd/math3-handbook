---
title: "Tích trực tiếp con"
source: content/A15-finite-group-theory/10-onan-scott/03-onan-subdirect.md
source_hash: "49eaf02b"
translator: agent
reviewed_by: ""
---

Phép chiếu của nhóm con chéo $\{(a, a) : a \in A_5\}$ của $A_5 \times A_5$ lên cả hai nhân tử đều là toàn ánh, nhưng nhóm con này không phải là cả tích. Với nhóm con ổn định $N_x$ có hình dạng thứ ba, điều tương tự xảy ra với $k$ nhân tử. Trước hết ta mô tả trường hợp hai nhóm tùy ý, rồi đến trường hợp nhiều nhóm đơn.

::: definition def:onan-subdirect (Tích trực tiếp con, nhóm con chéo đầy đủ) {lean="none: Mathlib phát biểu bổ đề Goursat mà không dùng tên này"}
Một nhóm con $D$ của $A_1 \times \dots \times A_k$ là một **tích trực tiếp con của các nhóm** $A_1, \dots, A_k$ nếu mỗi phép chiếu $D \to A_i$ là toàn ánh.

Cho $T_1, \dots, T_k$ đẳng cấu với $T$. Một **nhóm con chéo đầy đủ** của $T_1 \times \dots \times T_k$ là một nhóm con
$$
\{(\alpha_1(t), \alpha_2(t), \dots, \alpha_k(t)) : t \in T\}
$$ {#eq:onan-full-diagonal}
với các đẳng cấu $\alpha_i \colon T \to T_i$.
:::

Một nhóm con chéo đầy đủ đẳng cấu với $T$, và nó là một tích trực tiếp con. Với $T^k$, nhóm con gồm mọi $(t, t, \dots, t)$ là nhóm con chéo *tiêu chuẩn*.

## Hai nhân tử

::: lemma lem:onan-goursat (Bổ đề Goursat) {lean="none: Mathlib có nó dưới dạng một định lý về ảnh trong tích của các thương, và liên kết chưa được tạo"}
Cho $D$ là một tích trực tiếp con của $A$ và $B$. Cho $A_0 = \{a \in A : (a, 1) \in D\}$ và $B_0 = \{b \in B : (1, b) \in D\}$. Khi đó $A_0 \trianglelefteq A$ và $B_0 \trianglelefteq B$, và có một đẳng cấu $\theta \colon A/A_0 \to B/B_0$ với
$$
D = \{(a, b) \in A \times B : \theta(aA_0) = bB_0\} .
$$ {#eq:onan-goursat}
Ngược lại, với các nhóm con chuẩn tắc $A_0 \trianglelefteq A$, $B_0 \trianglelefteq B$ và một đẳng cấu $\theta \colon A/A_0 \to B/B_0$, tập @eq:onan-goursat là một tích trực tiếp con của $A$ và $B$.
:::

Đây là **bổ đề Goursat**, và @fig:onan-goursat cho thấy một ví dụ. Chứng minh đọc quan hệ "$(a, b)$ nằm trong $D$" như một ánh xạ từ $A$ tới các lớp kề của $B_0$.

::: proof
Cho $a \in A$ và $a_0 \in A_0$. Có một $b \in B$ với $(a, b) \in D$, và $(a, b)(a_0, 1)(a, b)^{-1} = (aa_0a^{-1}, 1)$ nằm trong $D$. Vậy $aa_0a^{-1} \in A_0$, và $A_0$ chuẩn tắc trong $A$. Tương tự, $B_0$ chuẩn tắc trong $B$.

Cho $(a, b)$ và $(a, b')$ nằm trong $D$. Khi đó $(1, b^{-1}b') \in D$, nên $bB_0 = b'B_0$. Do đó $f(a) = bB_0$, với $b$ bất kỳ thỏa mãn $(a, b) \in D$, là một ánh xạ xác định tốt $f \colon A \to B/B_0$. Nó là một đồng cấu, vì $D$ đóng dưới phép nhân, và nó là toàn ánh, vì phép chiếu $D \to B$ là toàn ánh. Ta có $f(a) = B_0$ khi và chỉ khi $(a, b) \in D$ với một $b \in B_0$ nào đó. Vì $(1, b) \in D$ với $b$ này, điều đó nói rằng $(a, 1) \in D$, nên $a \in A_0$. Theo định lý đẳng cấu thứ nhất (@thm:hom-first-isomorphism), $f$ cho một đẳng cấu $\theta \colon A/A_0 \to B/B_0$. Nếu $(a, b) \in D$, thì $\theta(aA_0) = bB_0$. Nếu $\theta(aA_0) = bB_0$, chọn $b'$ với $(a, b') \in D$. Khi đó $b = b'b_0$ với $b_0 \in B_0$, và $(a, b) = (a, b')(1, b_0) \in D$.

Với chiều ngược lại, tập @eq:onan-goursat là một nhóm con vì $\theta$ là một đồng cấu. Phép chiếu của nó lên $A$ là toàn ánh, vì mỗi lớp kề $\theta(aA_0)$ chứa một $b$ nào đó, và phép chiếu của nó lên $B$ là toàn ánh vì $\theta$ là toàn ánh.
:::

::: figure fig:onan-goursat {fig=a15-onan-goursat width=0.6}
Một tích trực tiếp con $D$ của $A$ và $B$ dưới dạng một tập các điểm trong hình vuông $A \times B$. Các lớp kề của $A_0$ chia cạnh nằm ngang, và các lớp kề của $B_0$ chia cạnh thẳng đứng. Các ô được tô màu là $D$. Mỗi cột có đúng một ô như thế, và mỗi hàng cũng có đúng một, vì $\theta$ là một song ánh giữa các lớp kề.
:::

Vậy $|D| = |A| \cdot |B_0|$. Bổ đề mạnh nhất khi $A$ và $B$ có ít nhóm con chuẩn tắc. Cho $A$ và $B$ là nhóm đơn. Khi đó $A_0$ là $1$ hoặc $A$. Nếu $A_0 = A$, thì $B_0 = B$ và $D = A \times B$. Nếu $A_0 = 1$, thì $B_0 = 1$, và $D$ là đồ thị của một đẳng cấu từ $A$ đến $B$. Trong @exr:onan-lean-goursat, một máy tính kiểm tra một chứng minh của trường hợp này.

## Nhiều nhân tử đơn không abel

Trong $(\mathbb{Z}/2)^3$, nhóm con $\{(a, b, a + b)\}$ là một tích trực tiếp con của ba nhóm đơn. Hai tọa độ bất kỳ độc lập với nhau, vậy mà chúng xác định tọa độ thứ ba. Với các nhóm đơn không abel, điều này không thể xảy ra: các tọa độ chia thành các khối. Trong một khối, một tọa độ xác định mọi tọa độ khác, và giữa các khối khác nhau không có quan hệ nào.

::: lemma lem:onan-scott (Bổ đề Scott) {lean="none: không có trong Mathlib"}
Cho $T_1, \dots, T_k$ là các nhóm đơn hữu hạn không abel, và cho $D$ là một tích trực tiếp con của chúng. Khi đó có đúng một phân hoạch của $\{1, \dots, k\}$ thành các khối $\Delta_1, \dots, \Delta_r$ sao cho
$$
D = D_1 \times \dots \times D_r ,
$$ {#eq:onan-scott}
trong đó $D_j$ là một nhóm con chéo đầy đủ của $\prod_{i \in \Delta_j} T_i$.
:::

Kế hoạch như sau. Hai tọa độ xác định lẫn nhau nếu hai phép chiếu của $D$ có cùng hạt nhân. Điều này cho các khối. Sau đó ta lấy một tọa độ từ mỗi khối và chứng minh rằng các tọa độ này độc lập. Đây là chỗ mà các hoán tử, và do đó điều kiện "không abel", xuất hiện.

::: proof
Cho $K_i$ là hạt nhân của phép chiếu $p_i \colon D \to T_i$. Khi đó $D/K_i \cong T_i$ là đơn, nên $K_i$ là một nhóm con chuẩn tắc tối đại của $D$. Đặt $i$ và $j$ vào cùng một khối nếu $K_i = K_j$. Trong trường hợp này, $p_j = \beta p_i$ với một đẳng cấu $\beta \colon T_i \to T_j$.

*Các hạt nhân khác nhau thì độc lập.* Cho $K_1, \dots, K_r$ khác nhau, sau khi đánh số lại. Ta chứng minh bằng quy nạp theo $r$ rằng $D \to T_1 \times \dots \times T_r$ là toàn ánh. Với $r = 1$, đây là giả thiết. Cho $r \ge 2$ và $M = K_1 \cap \dots \cap K_{r-1}$. Ta khẳng định rằng $p_r(M) = T_r$. Vì $p_r$ là toàn ánh và $M$ chuẩn tắc trong $D$, nhóm $p_r(M)$ chuẩn tắc trong $T_r$. Vậy nó là $T_r$ hoặc $1$, và ta phải loại trừ $1$.

Với $j < r$, tích $K_jK_r$ là một nhóm con chuẩn tắc của $D$ lớn hơn nhóm con chuẩn tắc tối đại $K_r$, vì $K_j \ne K_r$ và cả hai đều tối đại. Vậy $K_jK_r = D$ và $p_r(K_j) = T_r$. Cho $y_1, \dots, y_{r-1} \in T_r$, và chọn $x_j \in K_j$ với $p_r(x_j) = y_j$. Hoán tử lặp
$$
[\dots[[x_1, x_2], x_3], \dots, x_{r-1}]
$$ {#eq:onan-iterated}
(đây là $x_1$ nếu $r = 2$) nằm trong mỗi $K_j$ với $j < r$, vì $K_j$ chuẩn tắc và một trong các phần tử của hoán tử nằm trong nó. Vậy nó nằm trong $M$, và $p_r(M)$ chứa hoán tử lặp của $y_1, \dots, y_{r-1}$. Nếu $p_r(M) = 1$, thì mọi hoán tử này đều tầm thường. Nhưng $T_r$ là đơn và không abel, nên tâm của nó là $1$. Nếu $[u, y] = 1$ với mọi $y \in T_r$, thì $u = 1$. Đi từ phần tử cuối cùng ngược về phần tử đầu tiên, ta thấy $y_1 = 1$ với mỗi $y_1 \in T_r$. Điều này sai. Vậy $p_r(M) = T_r$.

Bây giờ cho trước $(t_1, \dots, t_r)$. Theo quy nạp, có $d \in D$ với $p_j(d) = t_j$ khi $j < r$. Chọn $m \in M$ với $p_r(m) = p_r(d)^{-1}t_r$. Khi đó $dm$ có các tọa độ $t_1, \dots, t_r$.

*Tích.* Cho $\Delta_1, \dots, \Delta_r$ là các khối và $i_j$ là phần tử nhỏ nhất của $\Delta_j$. Với $i \in \Delta_j$, cho $\alpha_i \colon T_{i_j} \to T_i$ là đẳng cấu với $p_i = \alpha_ip_{i_j}$. Vậy các tọa độ của $d \in D$ trong khối $\Delta_j$ là các phần tử $\alpha_i(t_j)$, trong đó $t_j = p_{i_j}(d)$. Theo phần thứ nhất, $t_1, \dots, t_r$ có thể được chọn tự do. Do đó $D$ là tích của các nhóm $D_j = \{(\alpha_i(t))_{i \in \Delta_j} : t \in T_{i_j}\}$.

*Tính duy nhất.* Nếu $D$ có dạng @eq:onan-scott với một phân hoạch nào đó, thì hai tọa độ trong cùng một khối có cùng hạt nhân. Hai tọa độ trong hai khối khác nhau có hạt nhân khác nhau, vì một tọa độ có thể là $1$ trong khi tọa độ kia khác $1$. Vậy phân hoạch là phân hoạch ở trên.
:::

Ta có thể nói điều này theo một cách nữa: nếu $D$ có $r$ khối, thì $|D| = |T|^r$ khi mọi $T_i$ đẳng cấu với $T$. Với $r = 1$, ta có một nhóm con chéo đầy đủ, và với $r = k$, ta có cả tích.

::: lemma lem:onan-self-normalizing (Tích trực tiếp con là chuẩn hóa tử của chính nó) {lean="none: không có trong Mathlib"}
Cho $D$ là một tích trực tiếp con của các nhóm đơn không abel $T_1, \dots, T_k$, và cho $N = T_1 \times \dots \times T_k$. Khi đó $N_N(D) = D$.
:::

::: proof
Theo @lem:onan-scott, chỉ cần xét một khối, nên cho $D$ là một nhóm con chéo đầy đủ. Nhờ các đẳng cấu $\alpha_i$, ta có thể thay mỗi $T_i$ bằng $T$, sao cho $D$ là nhóm con chéo tiêu chuẩn của $T^k$. Cho $(n_1, \dots, n_k)$ chuẩn hóa $D$. Khi đó với mỗi $t \in T$, mọi phần tử $n_itn_i^{-1}$ bằng nhau. Vậy $n_1^{-1}n_i$ giao hoán với mọi $t$. Vì $Z(T) = 1$, ta được $n_i = n_1$ với mọi $i$, và phần tử đang xét nằm trong $D$.
:::

::: example ex:onan-twisted-diagonal (Một nhóm con chéo của $A_5^3$ với các tự đẳng cấu)
Cho $T = A_5$, $\tau = (1\ 2)$ và $g = (1\ 2\ 3)$. Tập
$$
D = \{(t, \ \tau t \tau^{-1}, \ gtg^{-1}) : t \in A_5\}
$$ {#eq:onan-example-diagonal}
là một nhóm con chéo đầy đủ của $A_5^3$. Với $t = (1\ 2\ 3\ 4\ 5)$, phần tử của nó là
$$
\big((1\ 2\ 3\ 4\ 5), \ (2\ 1\ 3\ 4\ 5), \ (2\ 3\ 1\ 4\ 5)\big) .
$$
Tự đẳng cấu thứ ba là tự đẳng cấu trong, nên phép liên hợp bởi phần tử $(1, 1, g^{-1})$ của $A_5^3$ biến $D$ thành $\{(t, \tau t \tau^{-1}, t)\}$. Tự đẳng cấu thứ hai không phải là tự đẳng cấu trong: hai tọa độ đầu tiên ở trên không liên hợp trong $A_5$ (@prop:alt-class-split). Vậy không phần tử nào của $A_5^3$ liên hợp $D$ thành nhóm con chéo tiêu chuẩn. Nhưng tự đẳng cấu $(1, c_\tau^{-1}, c_g^{-1})$ của $A_5^3$ làm được điều đó.

$A_5^3$ có bao nhiêu nhóm con chéo đầy đủ? Ta có thể lấy $\alpha_1 = 1$, và khi đó $\alpha_2, \alpha_3 \in \operatorname{Aut}(A_5)$ là tùy ý. Điều này cho $120^2 = 14400$ nhóm con. Theo @lem:onan-self-normalizing, mỗi nhóm có $|A_5^3 : D| = 3600$ liên hợp trong $A_5^3$. Vậy có bốn lớp, một lớp cho mỗi cặp phần tử của $\operatorname{Out}(A_5)$.

Với phân hoạch $\{1, 3\}$, $\{2\}$, ta được các tích trực tiếp con khác, chẳng hạn $\{(t, u, t) : t, u \in A_5\}$ cấp 3600.
:::

::: check chk:onan-subdirect
1. Tìm mọi tích trực tiếp con của $\mathbb{Z}/4$ và $\mathbb{Z}/6$. Có bao nhiêu nhóm như thế?
2. Cho $T$ là một nhóm đơn không abel. Nhóm con $\{(t, u, t, u, u) : t, u \in T\}$ của $T^5$ có bao nhiêu khối?
3. Có tích trực tiếp con nào của $A_5$ và $A_6$ ngoài $A_5 \times A_6$ không?
:::

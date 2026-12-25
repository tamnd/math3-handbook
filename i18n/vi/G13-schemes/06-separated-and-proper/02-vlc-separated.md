---
title: "Cấu xạ tách"
source: content/G13-schemes/06-separated-and-proper/02-vlc-separated.md
source_hash: "af213d35"
translator: agent
reviewed_by: ""
---

## Đường chéo của một đường thẳng

Tích của đường thẳng afin với chính nó là mặt phẳng $\operatorname{Spec} k[x, y]$. Đường chéo $\{x = y\}$ là đóng trong đó, với iđêan $(x - y)$. Bây giờ cho $X$ là đường thẳng có hai gốc, với các mảnh $U_1 = \operatorname{Spec} k[t]$ và $U_2 = \operatorname{Spec} k[u]$. Tích $X \times_k X$ được phủ bởi bốn mặt phẳng $U_i \times_k U_j$. Trong $U_1 \times_k U_2$, một điểm của đường chéo là một điểm của $X$ nằm trong cả $U_1$ và $U_2$. Vậy ở đó đường chéo là đường thẳng $t = u$ bỏ đi điểm $(0, 0)$ (@fig:vlc-diagonal). Nó không đóng. Điểm bị thiếu là cặp $(o_1, o_2)$ gồm hai gốc.

::: figure fig:vlc-diagonal {fig=g13-vlc-diagonal width=0.95}
Đường chéo của đường thẳng có hai gốc trong bốn mặt phẳng phủ tích. Trong các mặt phẳng $U_1 \times U_1$ và $U_2 \times U_2$, nó là một đường thẳng đóng. Trong các mặt phẳng $U_1 \times U_2$ và $U_2 \times U_1$, các cặp $(o_1, o_2)$ và $(o_2, o_1)$ bị thiếu. Chúng là hai vòng tròn rỗng.
:::

Với một không gian tôpô $X$, đường chéo là đóng trong tích $X \times X$ khi và chỉ khi $X$ là Hausdorff. Tích của các lược đồ có nhiều tập đóng hơn tôpô tích. Vì vậy ta có thể giữ lại điều kiện này, với tích của các lược đồ, và quên đi các tập mở tách hai điểm.

## Đường chéo là một phép nhúng

Cho $f : X \to S$ là một cấu xạ, và cho $p$ và $q$ là các phép chiếu của $X \times_S X$. **Cấu xạ đường chéo** của $f$ là cấu xạ $\Delta_X = (\mathrm{id}_X, \mathrm{id}_X)$ của @eq:fpr-diagonal. Với các tập mở $U$ và $V$ của $X$, ta viết $U \times_S V$ cho lược đồ con mở $p^{-1}(U) \cap q^{-1}(V)$ của $X \times_S X$.

::: proposition prop:vlc-diagonal (Đường chéo là một phép nhúng)
Cho $f : X \to S$ là một cấu xạ giữa các lược đồ.

1. Với các tập mở $U$ và $V$ của $X$, ta có $\Delta_X^{-1}(U \times_S V) = U \cap V$.
2. Có một lược đồ con mở $O$ của $X \times_S X$ sao cho $\Delta_X$ là một phép nhúng đóng $X \to O$ rồi đến phép bao hàm của $O$. Vậy $\Delta_X$ là một phép nhúng.
3. Cấu xạ $\Delta_X$ là một phép nhúng đóng khi và chỉ khi tập $\Delta_X(X)$ là đóng trong $X \times_S X$.
:::

::: proof
1. Một điểm $x$ nằm trong vế trái khi và chỉ khi $p(\Delta_X(x)) = x$ nằm trong $U$ và $q(\Delta_X(x)) = x$ nằm trong $V$.
2. Lấy một tập mở afin $W = \operatorname{Spec} R$ của $S$ và một tập mở afin $U = \operatorname{Spec} A$ của $X$ với $f(U) \subseteq W$. Theo @thm:fpr-existence, $U \times_S U = \operatorname{Spec}(A \otimes_R A)$. Theo phần 1, nghịch ảnh của nó qua $\Delta_X$ là $U$. Cấu xạ $U \to U \times_S U$ đến từ phép nhân $A \otimes_R A \to A$, $a \otimes b \mapsto ab$. Phép nhân này là toàn ánh, nên $U \to U \times_S U$ là một phép nhúng đóng. Cho $O$ là hợp của mọi tập $U \times_S U$ như vậy. Các tập $U$ phủ $X$, nên $\Delta_X(X) \subseteq O$. Để biết một cấu xạ có phải là phép nhúng đóng hay không, ta chỉ cần kiểm tra trên một phủ mở của đích. Vậy $X \to O$ là một phép nhúng đóng.
3. Một phép nhúng đóng có ảnh đóng. Ngược lại, giả sử $\Delta_X(X)$ là đóng. Khi đó $O$ và phần bù của $\Delta_X(X)$ tạo thành một phủ mở của $X \times_S X$. Trên $O$, cấu xạ là một phép nhúng đóng theo phần 2. Trên phần bù, nó là cấu xạ từ lược đồ rỗng, và đây cũng là một phép nhúng đóng.
:::

::: lean prop:vlc-diagonal
:::

::: definition def:vlc-separated (Cấu xạ tách)
Một cấu xạ $f : X \to S$ là một **cấu xạ tách** nếu đường chéo $\Delta_X : X \to X \times_S X$ của nó là một phép nhúng đóng. Khi đó ta cũng nói rằng $X$ *tách trên* $S$. Một lược đồ là *tách* nếu nó tách trên $\operatorname{Spec}\mathbb{Z}$.
:::

::: lean def:vlc-separated
:::

Theo phần 3, đây là một điều kiện về một tập con. Hạt nhân của $A \otimes_R A \to A$ được sinh bởi các phần tử $a \otimes 1 - 1 \otimes a$. Thật vậy, nếu $\sum_i a_ib_i = 0$ thì $\sum_i a_i \otimes b_i = \sum_i (a_i \otimes 1)(1 \otimes b_i - b_i \otimes 1)$. Các phần tử này là các phương trình của đường chéo, giống như $x - y$ đối với đường thẳng.

## Một phép thử trên các mảnh afin

::: proposition prop:vlc-cover (Tính tách trên một phủ) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $S = \operatorname{Spec} R$ và cho $X = \bigcup_i U_i$ là một phủ gồm các tập mở afin. Khi đó $X$ tách trên $S$ khi và chỉ khi với mọi $i$ và $j$, giao $U_i \cap U_j$ là afin và đồng cấu
$$ \mathcal{O}_X(U_i) \otimes_R \mathcal{O}_X(U_j) \to \mathcal{O}_X(U_i \cap U_j) , \qquad a \otimes b \mapsto a|_{U_i \cap U_j} \, b|_{U_i \cap U_j} $$ {#eq:vlc-cover}
là toàn ánh.
:::

::: proof
Các tập mở afin $U_i \times_S U_j = \operatorname{Spec}(\mathcal{O}_X(U_i) \otimes_R \mathcal{O}_X(U_j))$ phủ $X \times_S X$, và nghịch ảnh của $U_i \times_S U_j$ qua $\Delta_X$ là $U_i \cap U_j$. Vậy $\Delta_X$ là một phép nhúng đóng khi và chỉ khi mọi cấu xạ $U_i \cap U_j \to U_i \times_S U_j$ là phép nhúng đóng. Theo @thm:fpr-closed-affine, một cấu xạ đến một lược đồ afin là một phép nhúng đóng khi và chỉ khi nguồn của nó là afin và đồng cấu giữa các vành là toàn ánh.
:::

::: example ex:vlc-two-gluings (Cùng các mảnh, hai kết quả)
Dán $U_1 = \operatorname{Spec} k[t]$ và $U_2 = \operatorname{Spec} k[u]$ dọc theo $D(t)$ và $D(u)$.

1. Với $u = t$ ta được đường thẳng có hai gốc. Đồng cấu @eq:vlc-cover cho $U_1$ và $U_2$ là $k[t] \otimes_k k[u] \to k[t, t^{-1}]$ với $t \mapsto t$ và $u \mapsto t$. Ảnh của nó là $k[t]$, nên $X$ không tách trên $k$. Ta tính bao đóng của đường chéo trong $U_1 \times_k U_2$. Một đa thức $g(t, u)$ triệt tiêu trên đường chéo thỏa mãn $g(t, t) = 0$, nên nó là một bội của $t - u$. Vậy bao đóng là cả đường thẳng $t = u$, và nó chứa cặp $(o_1, o_2)$.
2. Với $u = t^{-1}$ ta được $\mathbb{P}^1_k$. Bây giờ $u \mapsto t^{-1}$, và đồng cấu là toàn ánh. Vậy $\mathbb{P}^1_k$ tách trên $k$.
3. Mặt phẳng có hai gốc không tách vì một lý do khác. Hai mặt phẳng của nó cắt nhau theo mặt phẳng bỏ đi gốc tọa độ, và giao này không phải là afin (@ex:schm-two-origins).
:::

::: proposition prop:vlc-examples (Các cấu xạ tách đầu tiên)
1. Các cấu xạ afin là tách. Vậy các phép nhúng đóng và các cấu xạ hữu hạn là tách.
2. Các phép nhúng là tách.
3. Với mỗi lược đồ $S$ và mỗi $n \ge 0$, cấu xạ $\mathbb{P}^n_S \to S$ là tách.
:::

::: proof
Cho $S = \bigcup_i S_i$ là một phủ mở, và cho $X_i$ là nghịch ảnh của $S_i$ trong $X$. Các tập mở $X_i \times_{S_i} X_i$ phủ $X \times_S X$, và $\Delta_X$ thu hẹp thành $\Delta_{X_i}$. Vậy một cấu xạ là tách nếu các thu hẹp $X_i \to S_i$ của nó là tách. Ta có thể giả sử $S = \operatorname{Spec} R$.

1. Khi đó $X = \operatorname{Spec} A$ là afin, và @prop:vlc-cover áp dụng cho phủ với một phần tử.
2. Hai cấu xạ $T \to X$ có cùng hợp thành đến $S$ thì bằng nhau nếu $X \to S$ là một phép nhúng. Vậy chính $X$ có tính chất của $X \times_S X$, và $\Delta_X$ là một đẳng cấu.
3. Lấy phủ của $\mathbb{P}^n_R$ gồm các tập mở afin $U_i$ với các vành $A_i = R[x_0/x_i, \dots, x_n/x_i]$ của @eq:schm-pieces. Giao của các tập ứng với $i$ và $j$ là afin, và vành của nó thu được từ $A_i$ bằng cách thêm nghịch đảo của $x_j/x_i$ (@eq:schm-overlap). Nghịch đảo này là $x_i/x_j \in A_j$. Vậy vành này được sinh bởi các ảnh của $A_i$ và $A_j$.
:::

::: lean prop:vlc-examples
:::

::: proposition prop:vlc-separated-rules (Các quy tắc cho cấu xạ tách)
1. Tính tách mang tính địa phương trên đích. Nó được bảo toàn khi đổi cơ sở và khi lấy hợp thành.
2. Cho $f : X \to Y$ và $g : Y \to S$ là các cấu xạ. Nếu $g \circ f$ là tách thì $f$ là tách.
:::

::: proof
1. Chứng minh của @prop:vlc-examples cho thấy tính chất này mang tính địa phương trên đích. Với một cấu xạ $S' \to S$ và $X' = X \times_S S'$, lược đồ $X' \times_{S'} X'$ là $(X \times_S X) \times_S S'$, như bạn thấy từ các điểm với giá trị trong $T$. Vậy $\Delta_{X'}$ là phép đổi cơ sở của $\Delta_X$, và các phép nhúng đóng được bảo toàn khi đổi cơ sở (@prop:fpr-immersions). Phần về hợp thành là @exr:vlc-composition.
2. Các điểm của $X \times_Y X$ với giá trị trong $T$ là các cặp $(a, b)$ gồm các điểm của $X \times_S X$ với giá trị trong $T$ mà $f \circ a = f \circ b$. Vậy cấu xạ $m : X \times_Y X \to X \times_S X$ là phép đổi cơ sở của phép nhúng $\Delta_Y : Y \to Y \times_S Y$. Do đó nó là một phép nhúng, và nó là đơn ánh. Đường chéo của $g \circ f$ là $m \circ \Delta$, trong đó $\Delta$ là đường chéo của $f$. Vậy $\Delta(X)$ là nghịch ảnh qua $m$ của một tập đóng, nên nó đóng.
:::

::: lean prop:vlc-separated-rules
:::

Theo các quy tắc này, một lược đồ trên một lược đồ afin $S$ là tách trên $S$ khi và chỉ khi nó tách trên $\operatorname{Spec}\mathbb{Z}$. Vậy với một cơ sở afin, từ “tách” không cần nhắc đến cơ sở.

## Tựa tách là điều kiện yếu hơn

Chương 5 gọi $f$ là tựa tách nếu nghịch ảnh của các tập mở afin là các lược đồ tựa tách (@def:mph-quasi-compact). Đường chéo giải thích tên gọi này.

::: proposition prop:vlc-quasi-separated (Tính tựa tách và đường chéo)
Một cấu xạ $f : X \to S$ là tựa tách khi và chỉ khi $\Delta_X : X \to X \times_S X$ là tựa compact. Vậy các cấu xạ tách là tựa tách.
:::

::: proof
Các tập $U \times_S V$ với các tập mở afin $W \subseteq S$ và $U, V \subseteq f^{-1}(W)$ là afin và phủ $X \times_S X$. Nghịch ảnh của $U \times_S V$ qua $\Delta_X$ là $U \cap V$. Nếu $f$ là tựa tách thì mọi $U \cap V$ như vậy là tựa compact, và $\Delta_X$ là tựa compact theo @thm:mph-affine-local. Ngược lại, giả sử $\Delta_X$ là tựa compact, cho $W \subseteq S$ là afin và mở, và cho $P$ và $Q$ là các tập con mở tựa compact của $f^{-1}(W)$. Chúng là các hợp hữu hạn của các tập mở afin $U_i$ và $V_j$. Mỗi $U_i \cap V_j$ là nghịch ảnh của một tập mở afin, nên nó là tựa compact. Vậy $P \cap Q$ là tựa compact.

Một phép nhúng đóng là afin theo @cor:fpr-closed-pieces, nên nó là tựa compact. Điều này cho khẳng định cuối cùng.
:::

::: lean prop:vlc-quasi-separated
:::

## Các đa tạp của G7

Cho $k$ là đóng đại số. Theo @thm:schm-varieties, một lược đồ rút gọn $Y$ kiểu hữu hạn trên $k$ cũng chính là một tiền đa tạp $Y_0$, tức là tập các điểm đóng của nó. Các [[separated-prevariety|tiền đa tạp tách]] của G7 là các tiền đa tạp có đường chéo đóng trong $Y_0 \times Y_0$ (@def:vspc-variety).

::: proposition prop:vlc-g7 (Hai định nghĩa trùng nhau) {lean="none: phát biểu so sánh với định nghĩa của G7, một liên hệ được để lại cho một lượt sau"}
Cho $k$ là một trường đóng đại số và $Y$ là một lược đồ rút gọn kiểu hữu hạn trên $k$. Khi đó $Y$ tách trên $k$ khi và chỉ khi $Y_0$ là một tiền đa tạp tách.
:::

Vậy hàm tử $Y \mapsto Y_0$ cho một tương đương giữa các lược đồ rút gọn tách kiểu hữu hạn trên $k$ và các đa tạp của G7. Chứng minh là @exr:vlc-g7. Bài này so sánh tích của các tiền đa tạp trong @prop:vspc-products với $Y \times_k Y$. Các điểm đóng của $Y \times_k Y$ là các cặp điểm đóng. Một tập đóng của $Y \times_k Y$ được xác định bởi các điểm đóng của nó (@lem:schm-closed-points).

::: check chk:vlc-separated
1. Vì sao mỗi cấu xạ giữa các lược đồ afin là tách?
2. Dán ba bản sao của $\mathbb{A}^1_k$ dọc theo phần bù của các gốc tọa độ bằng ánh xạ đồng nhất. Có bao nhiêu điểm nằm trong bao đóng của đường chéo mà không nằm trên đường chéo?
3. Cho $X \to S$ là một cấu xạ sao cho $X \to X \times_S X$ là một phép nhúng mở với ảnh đóng. Cấu xạ $X \to S$ có tách không?
4. Cho $S$ là đường thẳng có hai gốc. Cấu xạ đồng nhất $S \to S$ có tách không? Cấu xạ $S \to \operatorname{Spec} k$ có tách không?
:::

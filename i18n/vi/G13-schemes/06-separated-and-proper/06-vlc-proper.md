---
title: "Cấu xạ riêng"
source: content/G13-schemes/06-separated-and-proper/06-vlc-proper.md
source_hash: "7f2f5245"
translator: agent
reviewed_by: ""
---

## Đóng với mọi cơ sở

Hyperbol $xy = 1$ là một tập con đóng của mặt phẳng. Bóng của nó trên trục $y$ là đường thẳng bỏ đi gốc tọa độ, và bóng này không đóng (@fig:vlc-not-closed). Khi $y$ tiến đến $0$, điểm $(1/y, y)$ của hyperbol đi ra vô cực theo hướng của $x$. Đường thẳng của biến $x$ không có điểm ở vô cực nào để đón nó.

::: figure fig:vlc-not-closed {fig=g13-vlc-not-closed width=0.95}
Hyperbol $xy = 1$ và phép chiếu của nó xuống trục $y$. Trái: trong $\mathbb{A}^1 \times \mathbb{A}^1$, bóng thiếu điểm $0$. Phải: khi đường thẳng xạ ảnh thay cho đường thẳng nằm ngang, bao đóng của hyperbol có thêm một điểm $\infty$ trên $y = 0$. Bóng là cả trục. Hình vẽ cho thấy điểm $\infty$ ở cả hai phía, và đó là cùng một điểm.
:::

Bản thân cấu xạ $\mathbb{A}^1_k \to \operatorname{Spec} k$ là một ánh xạ đóng, vì đích của nó là một điểm. Khiếm khuyết chỉ lộ ra sau phép đổi cơ sở từ $\operatorname{Spec} k$ sang đường thẳng của biến $y$. Vậy định nghĩa phải nói đến mọi phép đổi cơ sở.

::: definition def:vlc-proper (Cấu xạ riêng)
Cho $f : X \to S$ là một cấu xạ giữa các lược đồ.

1. Ta gọi $f$ là *đóng* nếu $f(Z)$ là đóng trong $S$ với mỗi tập con đóng $Z$ của $X$. Nó là một **cấu xạ đóng phổ dụng** nếu với mỗi cấu xạ $S' \to S$, phép đổi cơ sở $X \times_S S' \to S'$ là đóng.
2. Ta gọi $f$ là một **cấu xạ riêng** nếu nó là tách, có kiểu hữu hạn và đóng phổ dụng. Khi đó ta nói $X$ là *riêng trên* $S$.
:::

::: lean def:vlc-proper
:::

Trong tôpô, một ánh xạ liên tục là [[proper-map|riêng]] nếu nghịch ảnh của các tập compact là compact (@def:tcpt-proper). Một ánh xạ riêng đến một không gian Hausdorff compact địa phương là đóng (@prop:tcpt-proper-closed), và điều này vẫn đúng sau một phép đổi cơ sở. Định nghĩa cho các lược đồ giữ lại hệ quả này và lấy nó làm điều kiện. Định nghĩa của một [[complete-variety|đa tạp đầy đủ]] trong G7 đòi hỏi các phép chiếu $X \times Y \to Y$ là đóng. Ở đó @def:mrat-complete xét các đa tạp tựa xạ ảnh, và @sec:vspc-complete xét mọi đa tạp. Đây là trường hợp $S = \operatorname{Spec} k$, với các đa tạp đóng vai các phép đổi cơ sở. Trong @exr:vlc-g7, bạn chứng tỏ rằng một đa tạp là đầy đủ nếu lược đồ của nó là riêng trên $k$.

::: proposition prop:vlc-finite-proper (Cấu xạ hữu hạn và đường thẳng afin)
1. Các cấu xạ hữu hạn là riêng. Nói riêng, các phép nhúng đóng là riêng.
2. Với $n \ge 1$ và một lược đồ khác rỗng $S$, cấu xạ $\mathbb{A}^n_S \to S$ không phải là riêng.
:::

::: proof
1. Một cấu xạ hữu hạn là afin, nên nó là tách và có kiểu hữu hạn. Mỗi phép đổi cơ sở của nó là hữu hạn theo @prop:mph-finite-local, và các cấu xạ hữu hạn là đóng theo @prop:mph-finite-closed.
2. Cho $s \in S$ và $k = \kappa(s)$. Nếu $\mathbb{A}^n_S \to S$ là riêng thì phép đổi cơ sở của nó dọc theo $\operatorname{Spec} k[y] \to \operatorname{Spec} k \to S$ là đóng. Đó là phép chiếu $\operatorname{Spec} k[x_1, \dots, x_n, y] \to \operatorname{Spec} k[y]$. Ảnh của $V(x_1y - 1)$ là $D(y)$, và ảnh này không đóng.
:::

::: lean prop:vlc-finite-proper
:::

Một cấu xạ hữu hạn có các thớ hữu hạn, còn $\mathbb{P}^1_k \to \operatorname{Spec} k$ có một thớ vô hạn. Ta sẽ thấy trong @sec:vlc-valuative-proper rằng nó là riêng. Mặt khác, một cấu xạ riêng với nguồn và đích afin là hữu hạn [@stacksproject2026, Tag 01WN]. Trong @exr:vlc-proper-affine, bạn chứng minh điều này trên một trường. Vậy trên một trường, một lược đồ afin kiểu hữu hạn có số chiều dương luôn thiếu các điểm ở vô cực.

::: proposition prop:vlc-proper-rules (Các quy tắc cho cấu xạ riêng)
1. Tính riêng mang tính địa phương trên đích. Các phép đổi cơ sở và các hợp thành của các cấu xạ riêng là riêng.
2. Cho $X$ riêng trên $S$ và $Y$ tách trên $S$. Khi đó mỗi $S$-cấu xạ $u : X \to Y$ là riêng.
:::

::: proof
1. Phần 1 đúng cho các cấu xạ tách và cho các cấu xạ kiểu hữu hạn (@prop:vlc-separated-rules, @prop:mph-finite-type-permanence). Với một phủ mở của $S$, một tập con của $S$ là đóng nếu phần của nó trong mỗi tập của phủ là đóng trong tập ấy. Vậy tính chất “đóng phổ dụng” mang tính địa phương trên đích. Một phép đổi cơ sở của một phép đổi cơ sở là một phép đổi cơ sở của cấu xạ đầu tiên. Một hợp thành của các cấu xạ đóng là đóng. Phép đổi cơ sở của $g \circ f$ là hợp thành của các phép đổi cơ sở của $f$ và của $g$.
2. Theo @prop:vlc-graph, cấu xạ $u$ là một phép nhúng đóng rồi đến một phép đổi cơ sở của $X \to S$. Cả hai đều là riêng.
:::

::: lean prop:vlc-proper-rules
:::

::: proposition prop:vlc-image (Ảnh của các lược đồ riêng) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $X$ riêng trên $S$, cho $Y$ tách trên $S$, và cho $u : X \to Y$ là một $S$-cấu xạ. Khi đó $u(X)$ là đóng trong $Y$. Nếu $Y$ có kiểu hữu hạn trên $S$ thì $u(X)$ với cấu trúc rút gọn của nó là riêng trên $S$.
:::

::: proof
Theo @prop:vlc-proper-rules, $u$ là riêng, nên $u(X)$ là đóng. Cho $Z = u(X)$ với cấu trúc rút gọn của nó, và cho $Y$ có kiểu hữu hạn trên $S$. Khi đó $Z \to Y \to S$ là tách và có kiểu hữu hạn. Cho $S' \to S$ là một cấu xạ, và cho $C$ là một tập con đóng của $Z' = Z \times_S S'$. Nghịch ảnh của $Z$ qua $u$ là $X$, nên $X' = X \times_S S' \to Y \times_S S'$ có ảnh nằm trong tập đóng $Z'$. Ảnh này là toàn bộ $Z'$: một điểm $z'$ của $Z'$ nằm trên một $z \in Z$ và một $s' \in S'$ nào đó, và $z = u(x)$. Áp dụng @prop:fpr-points cho $X' = X \times_Y (Y \times_S S')$, ta có một điểm của $X'$ nằm trên $x$ và $z'$. Vậy $C$ và nghịch ảnh của nó trong $X'$ có cùng ảnh trong $S'$. Vì $X$ là riêng trên $S$, ảnh này là một tập đóng.
:::

Vậy một lược đồ riêng trên $k$ là đóng trong mỗi lược đồ tách chứa nó. Một lược đồ con mở của một lược đồ tách liên thông trên $k$ là riêng trên $k$ chỉ khi nó là rỗng hoặc là toàn bộ. Hãy so sánh điều này với một tập con compact của một không gian Hausdorff liên thông.

## Các hàm trên một lược đồ riêng

Trên một mặt Riemann compact liên thông, mỗi hàm chỉnh hình là hằng. Lý do là $|f|$ đạt giá trị lớn nhất. Với các lược đồ, điểm $\infty$ của đường thẳng xạ ảnh thay cho giá trị lớn nhất.

::: proposition prop:vlc-constants (Các hàm chính quy là hằng) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $k$ là một trường, và cho $X$ là một lược đồ khác rỗng, riêng trên $k$, liên thông hình học và rút gọn hình học. Khi đó $k \to \Gamma(X, \mathcal{O}_X)$ là một đẳng cấu.
:::

::: proof
*Trường hợp $k$ là một trường đóng đại số.* Ở đây $X$ là liên thông và rút gọn. Cho $f \in \Gamma(X, \mathcal{O}_X)$. Nó cho một $k$-cấu xạ $X \to \mathbb{A}^1_k \subset \mathbb{P}^1_k$. Theo @prop:vlc-image, ảnh $C$ của nó là đóng, vì $\mathbb{P}^1_k$ tách trên $k$. Ảnh này không chứa $\infty$. Vậy nó không phải là cả đường thẳng, và nó là một tập hữu hạn các điểm đóng. Vì $X$ liên thông và khác rỗng, $C$ là một điểm đóng $c$ của $\mathbb{A}^1_k$. Trường thặng dư của nó là $k$, nên $c \in k$. Hàm $f - c$ có giá trị $0$ tại mỗi điểm của $X$. Trên mỗi tập mở afin nó là lũy linh, và $X$ là rút gọn, nên $f = c$.

*Các hàm và mở rộng trường.* Cho $k$ là một trường bất kỳ, $K$ là một bao đóng đại số của $k$, và $X_K = X \times_k \operatorname{Spec} K$. Lược đồ $X$ là tách và tựa compact. Vậy nó có một phủ hữu hạn gồm các tập mở afin $U_i$ với các giao afin, và dãy @eq:vlc-sections là khớp. Đó là một dãy các không gian vectơ trên $k$, và $K \otimes_k {-}$ bảo toàn tính khớp của nó. Tích tensor giao hoán với các tích hữu hạn. Vậy kết quả là dãy @eq:vlc-sections cho phủ của $X_K$ gồm các $(U_i)_K$, và
$$ K \otimes_k \Gamma(X, \mathcal{O}_X) = \Gamma(X_K, \mathcal{O}_{X_K}) . $$ {#eq:vlc-functions-base-change}

*Trường hợp tổng quát.* Lược đồ $X_K$ là riêng trên $K$, liên thông và rút gọn. Theo phần đầu, vế phải của @eq:vlc-functions-base-change là $K$. Vậy $\Gamma(X, \mathcal{O}_X)$ có số chiều $1$ trên $k$. Nó chứa ảnh của $k$, và ảnh này khác $0$. Vậy nó bằng $k$.
:::

::: example ex:vlc-constants-fail (Mỗi giả thiết đều cần)
1. Lược đồ $\operatorname{Spec}\mathbb{C}$ là riêng trên $\mathbb{R}$, liên thông và rút gọn. Nó không liên thông hình học, và các hàm của nó là $\mathbb{C}$.
2. Lược đồ $\operatorname{Spec} k[\varepsilon]/(\varepsilon^2)$ là riêng và liên thông hình học. Nó không rút gọn, và $\varepsilon$ không nằm trong $k$.
3. Đường thẳng $\mathbb{A}^1_k$ là liên thông hình học và rút gọn hình học. Nó không riêng, và các hàm của nó là $k[x]$.
:::

::: check chk:vlc-proper
1. Cấu xạ $\operatorname{Spec}\mathbb{Z}[i] \to \operatorname{Spec}\mathbb{Z}$ có riêng không? Cấu xạ $\operatorname{Spec}\mathbb{Z}[1/2] \to \operatorname{Spec}\mathbb{Z}$ có riêng không?
2. Đường thẳng có hai gốc có một cấu xạ đến $\mathbb{A}^1_k$ cho bởi $t$. Chứng tỏ rằng cấu xạ này là đóng phổ dụng và có kiểu hữu hạn. Điều kiện nào của @def:vlc-proper không đúng?
3. Cho $X$ là riêng trên $k$ và liên thông, với nhiều hơn một điểm. Chứng tỏ rằng $X$ không phải là afin.
4. Trong chứng minh của @prop:vlc-constants, ta dùng giả thiết $X$ có kiểu hữu hạn trên $k$ ở đâu?
:::

---
title: Các tính chất của phức CW
source: content/G5-algebraic-topology/05-cw-complexes-surfaces/03-cw-properties.md
source_hash: "666ef8b6"
translator: agent
reviewed_by: ""
---

Mục này chứng minh các sự kiện về phức CW mà phần còn lại của tập này dùng đến. Các tập compact chỉ gặp hữu hạn ô. Các phức hữu hạn là compact và Hausdorff. Các cặp CW có tính chất mở rộng đồng luân, như Chương 1 đã hứa, và vì thế một phức con co rút được có thể được co lại thành một điểm. Mục này kết thúc với không gian co rút được $S^\infty$.

## Tập compact và phức hữu hạn

::: theorem thm:cw-compact-finite (Tập compact gặp hữu hạn ô) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $X$ là một phức CW.

1. Mỗi tập con compact $C$ của $X$ chỉ gặp hữu hạn ô mở. Đặc biệt, $C$ nằm trong một khung $X^n$ nào đó.
2. Mỗi ô đóng chỉ gặp hữu hạn ô mở.
3. $X$ compact khi và chỉ khi nó hữu hạn.
:::

::: proof
Với phần 1, chọn một điểm $x_\alpha \in C \cap e_\alpha$ cho mỗi ô mở $e_\alpha$ gặp $C$, và cho $P$ là tập các điểm này. Ta chứng minh rằng mỗi tập con $T \subseteq P$ đều đóng trong $X$. Theo điều kiện 3 của @def:cw-complex, chỉ cần chứng minh rằng $T \cap X^n$ đóng trong $X^n$, bằng quy nạp theo $n$. Với $n = 0$ điều này đúng, vì $X^0$ rời rạc. Cho $n \ge 1$, và cho $\alpha \in J_n$. Tập $T$ có nhiều nhất một điểm trong $e_\alpha$. Vậy nghịch ảnh của $T \cap X^n$ trong $D^n_\alpha$ là $\varphi_\alpha^{-1}(T \cap X^{n-1})$, cùng với nhiều nhất một điểm của $\operatorname{int} D^n_\alpha$. Tập thứ nhất đóng theo giả thiết quy nạp, vì $\varphi_\alpha$ liên tục. Theo phần 3 của @lem:cw-attach, $T \cap X^n$ đóng.

Do đó $P$ đóng trong $X$, và mỗi tập con của $P$ đóng trong $P$, nên $P$ là một không gian rời rạc. Là một tập con đóng của không gian compact $C$, nó compact (@thm:tcpt-closed-subset). Một không gian rời rạc compact thì hữu hạn. Vậy $C$ gặp hữu hạn ô mở, và $C$ nằm trong $X^n$ với $n$ là số chiều lớn nhất của các ô này.

Với phần 2, một ô đóng là compact, vì là ảnh của $D^n$. Với phần 3, một phức hữu hạn là hợp của hữu hạn ô đóng của nó, theo phần 2 của @lem:cw-topology. Mỗi ô đóng compact, nên hợp của chúng compact. Ngược lại, nếu $X$ compact, phần 1 với $C = X$ cho thấy $X$ có hữu hạn ô.
:::

Phần 2 là tính chất “hữu hạn bao đóng”. Một số phân hoạch của một không gian thành các ô mở không có tính chất này. Đĩa đóng $D^2$ là hợp của đĩa mở và các điểm của $S^1$. Đây không phải là một cấu trúc CW, vì ô $2$ chiều đóng gặp vô hạn ô $0$ chiều. Trong một phức CW, ánh xạ dán của mỗi ô chỉ chạy qua hữu hạn ô có số chiều thấp hơn.

Cấu trúc ô của một không gian compact có thể lớn. Mặt xuyến có cấu trúc với $1$, $2$ và $1$ ô, và cấu trúc mịn hơn của @fig:cw-skeleta với $4$, $8$ và $4$ ô. Nhưng theo phần 3, mỗi cấu trúc trên mặt xuyến đều hữu hạn.

::: proposition prop:cw-finite-hausdorff (Phức hữu hạn là Hausdorff) {lean="none: phát biểu dùng một phức CW xem như một không gian riêng, mà Mathlib không có"}
Một phức CW hữu hạn là một không gian Hausdorff compact.
:::

::: proof
Tính compact là phần 3 của @thm:cw-compact-finite. Ta chứng minh bằng quy nạp theo $n$ rằng $X^n$ là Hausdorff. Không gian rời rạc $X^0$ là Hausdorff. Cho $n \ge 1$, và giả sử $X^{n-1}$ là Hausdorff. Cho $Y$ là hợp rời của $X^{n-1}$ và hữu hạn quả cầu $D^n_\alpha$, và cho $q \colon Y \to X^n$ là ánh xạ thương. Không gian $Y$ là Hausdorff compact, vì $X^{n-1}$ là một phức hữu hạn, compact theo phần 3 của @thm:cw-compact-finite và Hausdorff theo giả thiết quy nạp.

Trước hết, $q$ là một ánh xạ đóng. Cho $C \subseteq Y$ đóng, và đặt $C_0 = C \cap X^{n-1}$ và $C_\alpha = C \cap D^n_\alpha$. Mỗi tập $\varphi_\alpha(C_\alpha \cap S^{n-1})$ compact, nên nó đóng trong không gian Hausdorff $X^{n-1}$ (@thm:tcpt-compact-closed). Cho $B$ là hợp của $C_0$ và hữu hạn tập này, một tập con đóng của $X^{n-1}$. Tập $q^{-1}(q(C))$ gặp $X^{n-1}$ theo $B$, và gặp $D^n_\alpha$ theo $C_\alpha \cup \varphi_\alpha^{-1}(B)$. Cả hai tập đều đóng, nên $q(C)$ đóng. Đặc biệt, mỗi điểm của $X^n$ là đóng, vì là ảnh của một điểm.

Bây giờ cho $u \neq w$ là hai điểm của $X^n$. Các thớ $q^{-1}(u)$ và $q^{-1}(w)$ của chúng là hai tập con đóng rời nhau của $Y$. Một không gian Hausdorff compact là chuẩn tắc (@thm:sax-compact-normal), nên có các tập mở rời nhau $U \supseteq q^{-1}(u)$ và $W \supseteq q^{-1}(w)$. Các tập $U' = X^n \setminus q(Y \setminus U)$ và $W' = X^n \setminus q(Y \setminus W)$ mở, vì $q$ đóng. Chúng chứa $u$ và $w$. Một điểm $z$ nằm trong cả hai sẽ có thớ nằm trong $U \cap W = \emptyset$, điều không thể xảy ra với một điểm của ảnh. Vậy $U'$ và $W'$ tách $u$ và $w$.
:::

Mọi phức CW đều Hausdorff, và thậm chí chuẩn tắc. Ta không cần điều này, và ta dẫn đến Hatcher cho chứng minh [@hatcher2002, Proposition A.3]. Mọi mặt của chương này đều là phức hữu hạn, nên với chúng @prop:cw-finite-hausdorff là đủ.

## Tính chất mở rộng đồng luân

Mục 1.6 đã chứng minh tính chất mở rộng đồng luân cho một đĩa và biên của nó (@thm:htpy-disc-hep), và cho một đồ thị cùng một đồ thị con chứa mọi đỉnh (@lem:htpy-graph-hep). Nó đã hứa điều tương tự cho mọi cặp CW. Chứng minh dưới đây dựng phép co rút của @lem:htpy-hep-retraction lần lượt từng chiều một, với công thức của @thm:htpy-disc-hep trên mỗi ô.

::: theorem thm:cw-hep (Các cặp CW có tính chất mở rộng đồng luân) {lean="none: chứng minh cần tính chất mở rộng đồng luân của một đĩa và mặt cầu biên của nó, mà thư viện này chưa phát biểu"}
Cho $A$ là một phức con của một phức CW $X$. Khi đó $X \times \{ 0 \} \cup A \times I$ là một co rút của $X \times I$, nên cặp $(X, A)$ có tính chất mở rộng đồng luân.
:::

::: proof
Viết $A^n = A \cap X^n$, và đặt $R_n = X^n \times \{ 0 \} \cup A^n \times I$. Ta dựng các phép co rút $\rho_n \colon X^n \times I \to R_n$ sao cho $\rho_n$ trùng với $\rho_{n-1}$ trên $X^{n-1} \times I$.

Với $n = 0$, đặt $\rho_0(x, t) = (x, t)$ với $x \in A^0$, và $\rho_0(x, t) = (x, 0)$ với $x \notin A^0$. Nó liên tục, vì $X^0$ rời rạc.

Cho $n \ge 1$, và giả sử đã có $\rho_{n-1}$. Trên $X^{n-1} \times I$ đặt $\rho_n = \rho_{n-1}$. Trên ô đóng của một ô $n$ chiều $\alpha$ của $A$, cho $\rho_n$ là ánh xạ đồng nhất. Với một ô $n$ chiều $\alpha$ không thuộc $A$, cho $r$ là phép co rút của $D^n \times I$ lên $D^n \times \{ 0 \} \cup S^{n-1} \times I$ từ @thm:htpy-disc-hep. Định nghĩa $\sigma_\alpha$ trên $D^n \times \{ 0 \} \cup S^{n-1} \times I$ bởi
$$ \sigma_\alpha(y, 0) = (\Phi_\alpha(y), 0) , \qquad \sigma_\alpha(y, s) = \rho_{n-1}(\varphi_\alpha(y), s) \quad (y \in S^{n-1}) . $$
Hai công thức trùng nhau trên $S^{n-1} \times \{ 0 \}$, vì $\rho_{n-1}$ giữ cố định $X^{n-1} \times \{ 0 \}$. Vậy $\sigma_\alpha$ liên tục, theo bổ đề dán cho hai tập đóng (@thm:tmap-pasting). Đặt $\rho_n(\Phi_\alpha(x), t) = \sigma_\alpha(r(x, t))$ với $x \in \operatorname{int} D^n$.

Mỗi điểm của $X^n \times I$ nằm trong đúng một trong các tập $X^{n-1} \times I$ và $e_\alpha \times I$, nên $\rho_n$ được định nghĩa tốt. Với $x \in S^{n-1}$ ta có $r(x, t) = (x, t)$, nên $\sigma_\alpha r$ trùng với $\rho_{n-1} (\Phi_\alpha \times \mathrm{id})$ trên $S^{n-1} \times I$. Do đó $\rho_n (\Phi_\alpha \times \mathrm{id}) = \sigma_\alpha r$ trên toàn bộ $D^n \times I$, là một ánh xạ liên tục. Ánh xạ thương $X^{n-1} \sqcup \bigsqcup_\alpha D^n_\alpha \to X^n$ vẫn là ánh xạ thương sau khi lấy tích với $I$ (@lem:htpy-quotient-product). Vậy $\rho_n$ liên tục (@thm:spq-quotient-universal).

Các giá trị của $\rho_n$ nằm trong $R_n$. Trên một ô của $A$ điều này là rõ. Trên một ô không thuộc $A$, ánh xạ $\sigma_\alpha$ nhận giá trị trong $X^n \times \{ 0 \}$ và trong ảnh của $\rho_{n-1}$, tức là $R_{n-1} \subseteq R_n$. Ánh xạ $\rho_n$ giữ cố định $R_n$. Một điểm $(\Phi_\alpha(x), 0)$ được giữ cố định, vì $r(x, 0) = (x, 0)$. Một điểm của $A^n \times I$ nằm trong ô đóng của một ô của $A$, nơi $\rho_n$ là ánh xạ đồng nhất, hoặc nằm trong $A^{n-1} \times I$, tập mà $\rho_{n-1}$ giữ cố định.

Bây giờ định nghĩa $\rho \colon X \times I \to X \times I$ bởi $\rho = \rho_n$ trên $X^n \times I$. Định nghĩa này tốt, vì các ánh xạ trùng nhau. Với mỗi ô $\alpha$ có số chiều $n$, ánh xạ $\rho (\Phi_\alpha \times \mathrm{id}) = \rho_n (\Phi_\alpha \times \mathrm{id})$ liên tục. Vậy $\rho$ liên tục, theo phần 3 của @lem:cw-topology và @lem:htpy-quotient-product. Ảnh của nó là $X \times \{ 0 \} \cup A \times I$, và nó giữ cố định tập này. Vì $A$ đóng, @lem:htpy-hep-retraction cho tính chất mở rộng đồng luân.
:::

Chứng minh không bao giờ hợp thành vô hạn ánh xạ. Mỗi điểm của $X \times I$ nằm trong một $X^n \times I$ nào đó, và ở đó $\rho$ là cách dựng hữu hạn $\rho_n$. Với một đồ thị và một đồ thị con chứa mọi đỉnh, $\rho_0$ là ánh xạ đồng nhất và $\rho_1$ là phép co rút của @lem:htpy-graph-hep. @exr:cw-hep-deformation yêu cầu bạn biến $\rho$ thành một phép co rút biến dạng.

## Co một phức con co rút được

::: proposition prop:cw-quotient-contractible (Co một phức con co rút được) {lean="none: chứng minh cần tính chất mở rộng đồng luân của một cặp CW, mà thư viện này chưa phát biểu"}
Cho $A$ là một phức con co rút được của một phức CW $X$. Khi đó ánh xạ thương $q \colon X \to X/A$ là một tương đương đồng luân.
:::

::: proof
Cặp $(X, A)$ có tính chất mở rộng đồng luân theo @thm:cw-hep. Khi đó @thm:htpy-collapse áp dụng được.
:::

Thương $X/A$ lại là một phức CW. Các ô của nó là các ô của $X$ nằm ngoài $A$, cùng với một ô $0$ chiều, là ảnh của $A$. Các ánh xạ dán là các ánh xạ dán của $X$, tiếp theo là $q$ [@hatcher2002, Chapter 0]. Với một đồ thị liên thông và một cây tối đại, kết quả là bó đường tròn của @prop:htpy-graph-wedge.

Một ví dụ thứ hai dùng cấu trúc của @fig:cw-skeleta trên mặt xuyến. Khung $1$ chiều của nó có $4$ đỉnh và $8$ cạnh. Ba cạnh tạo thành một đường đi qua $4$ đỉnh tạo thành một cây $A$, co rút được theo @lem:htpy-tree. Thương $T^2/A$ có $1$ đỉnh, $5$ cạnh và $4$ hình vuông, và nó có kiểu đồng luân của mặt xuyến. Số đếm đan dấu vẫn là $1 - 5 + 4 = 0$. Việc co một cây có $k$ cạnh bỏ đi $k$ đỉnh và $k$ cạnh, nên nó không bao giờ thay đổi phép đếm này.

## Mặt cầu vô hạn chiều

Đường tròn không co rút được, vì nhóm của nó là $\mathbb{Z}$ (@thm:fgrp-circle). Không mặt cầu $S^n$ nào co rút được, một sự kiện cần đến đồng điều khi $n \ge 2$. Hợp $S^\infty$ của mọi mặt cầu thì khác.

::: proposition prop:cw-s-infinity (Mặt cầu vô hạn chiều co rút được) {lean="none: Mathlib không có mặt cầu vô hạn chiều"}
Không gian $S^\infty$ co rút được.
:::

::: proof
Nhắc lại từ @sec:cw-complexes rằng $S^\infty$ là tập các vectơ đơn vị $x = (x_1, x_2, \ldots)$ có hữu hạn số hạng khác không. Cho $s(x) = (0, x_1, x_2, \ldots)$ là phép dịch, và đặt $e_1 = (1, 0, 0, \ldots)$. Với $t \in I$, đặt
$$ F(x, t) = \frac{(1 - t) x + t s(x)}{|(1 - t) x + t s(x)|} , \qquad G(x, t) = \frac{(1 - t) s(x) + t e_1}{|(1 - t) s(x) + t e_1|} . $$
Các mẫu số không bao giờ bằng $0$. Cho $x_k$ là số hạng khác không đầu tiên của $x$. Số hạng thứ $k$ của $s(x)$ là $x_{k-1} = 0$, hoặc $0$ nếu $k = 1$. Vậy số hạng thứ $k$ của $(1 - t) x + t s(x)$ là $(1 - t) x_k$, khác không với $t < 1$, còn với $t = 1$ vectơ đó là $s(x) \neq 0$. Trong công thức thứ hai, số hạng đầu là $t$ và phần còn lại là $(1 - t) s(x)$, nên vectơ khác không.

Cả hai ánh xạ đều liên tục. Theo điều kiện 3 của @def:cw-complex, ánh xạ từ hợp rời của các mặt cầu $S^n$ lên $S^\infty$ là một ánh xạ thương, và tích của nó với $I$ cũng vậy, theo @lem:htpy-quotient-product. Trên $S^n \times I$ cả hai công thức là các ánh xạ liên tục vào $S^{n+1}$, tiếp theo là phép bao hàm của $S^{n+1}$, liên tục theo phần 1 của @lem:cw-topology. Vậy $F$ là một phép đồng luân từ ánh xạ đồng nhất đến $s$, và $G$ là một phép đồng luân từ $s$ đến ánh xạ hằng tại $e_1$. Nối lại, chúng co rút $S^\infty$.
:::

Chứng minh dùng một khoảng trống mà không mặt cầu hữu hạn chiều nào có: phép dịch đưa $S^n$ vào mặt cầu lớn hơn $S^{n+1}$, tránh xa điểm $e_1$. Không gian $\mathbb{R}P^\infty$ là thương của $S^\infty$ theo $x \mapsto -x$, và @sec:cw-fundamental-group cho thấy nhóm của nó là $\mathbb{Z}/2$. Vậy $\mathbb{R}P^\infty$ không co rút được.

::: check chk:cw-properties
1. Đường thẳng thực với các đỉnh $\mathbb{Z}$ và các cạnh $[k, k+1]$ là một phức CW. Những ô mở nào gặp tập compact $[-\frac12, \frac52]$?
2. Cho $X$ là đường tròn với hai đỉnh và hai cạnh, và cho $A$ là một cạnh đóng. $A$ có co rút được không? $X/A$ là không gian nào, và @prop:cw-quotient-contractible biến ánh xạ nào thành một tương đương đồng luân?
3. Hãy tính $F(x, \frac12)$ trong chứng minh của @prop:cw-s-infinity với $x = e_1$.
:::

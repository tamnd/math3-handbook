---
title: Không gian hữu hạn
source: content/G5-algebraic-topology/01-homotopy/07-htpy-finite.md
source_hash: "3778221d"
translator: agent
reviewed_by: ""
---

Một không gian có hữu hạn điểm có vẻ quá nhỏ cho lý thuyết đồng luân. Một tập hữu hạn với tôpô rời rạc là một tập hữu hạn các điểm, và mỗi ánh xạ từ $I$ vào nó là hằng. Nhưng các tôpô khác trên một tập hữu hạn cho những không gian có cùng các nhóm đồng luân và cùng đồng điều với đường tròn và với mỗi khối đa diện hữu hạn. Ở đây kiểu đồng luân có thể được quyết định bằng một phép tính hữu hạn.

## Không gian hữu hạn như các thứ tự

::: definition def:htpy-finite-space (Không gian hữu hạn)
Một **không gian tôpô hữu hạn** là một không gian tôpô có một tập điểm hữu hạn. Với một điểm $x$ của một không gian hữu hạn $X$, cho $U_x$ là giao của mọi tập mở chứa $x$. Viết $x \le y$ khi $x \in U_y$.
:::

::: lean def:htpy-finite-space
:::

Có hữu hạn tập mở, nên $U_x$ mở, và nó là tập mở nhỏ nhất chứa $x$. Quan hệ $\le$ phản xạ, vì $x \in U_x$. Nó bắc cầu: nếu $x \in U_y$ và $y \in U_z$, thì $U_y \subseteq U_z$, vì $U_z$ là một tập mở chứa $y$, nên $x \in U_z$. Một quan hệ phản xạ và bắc cầu là một *tiền thứ tự*. Vậy $x \le y$ khi và chỉ khi $U_x \subseteq U_y$.

Một tập $U \subseteq X$ là một *tập đóng xuống* khi $y \in U$ và $x \le y$ kéo theo $x \in U$. Các tập mở của $X$ đúng là các tập đóng xuống. Một tập mở $U$ chứa $y$ thì chứa $U_y$, nên nó là một tập đóng xuống. Một tập đóng xuống $U$ là hợp của các tập mở $U_y$ với $y \in U$, nên nó mở. Như vậy tôpô cho tiền thứ tự, và tiền thứ tự cho lại tôpô. Ngược lại, với mỗi tiền thứ tự trên một tập hữu hạn, các tập đóng xuống tạo thành một tôpô, có tiền thứ tự này làm thứ tự của nó. Vậy không gian hữu hạn và tiền thứ tự hữu hạn là cùng một thứ. Một không gian con $A$ của $X$ có các tập mở nhỏ nhất $U_z \cap A$ với $z \in A$, nên $A$ mang thứ tự thu hẹp.

Không gian $X$ là $T_0$ (@def:sax-t0) khi và chỉ khi tiền thứ tự là phản đối xứng, tức là một [[partial-order|thứ tự bộ phận]]. Hai điểm $x$ và $y$ với $x \le y$ và $y \le x$ có $U_x = U_y$, nên mỗi tập mở chứa cả hai hoặc không chứa điểm nào. Vậy một không gian $T_0$ hữu hạn là một thứ tự bộ phận hữu hạn, và ta vẽ nó bằng [[hasse-diagram|biểu đồ Hasse]] của nó, với các điểm nhỏ hơn ở thấp hơn. Các điểm mở là các điểm cực tiểu, và các điểm đóng là các điểm cực đại. Ví dụ, một tập hai điểm $a$ và $b$ với $a < b$ là không gian có các tập mở $\varnothing$, $\{ a \}$ và $\{ a, b \}$.

::: proposition prop:htpy-finite-continuous (Ánh xạ liên tục giữ thứ tự)
Một ánh xạ $f \colon X \to Y$ giữa các không gian hữu hạn là liên tục khi và chỉ khi $x \le y$ kéo theo $f(x) \le f(y)$.
:::

::: proof
Cho $f$ liên tục, và cho $x \le y$. Tập $f^{-1}(U_{f(y)})$ mở và chứa $y$, nên nó chứa $U_y$ và $x$. Như vậy $f(x) \in U_{f(y)}$, tức là $f(x) \le f(y)$. Ngược lại, cho $f$ giữ thứ tự, và cho $V$ là một tập mở của $Y$. Nếu $y \in f^{-1}(V)$ và $x \le y$, thì $f(x) \le f(y)$ và $f(x) \in V$, vì $V$ là một tập đóng xuống. Vậy $f^{-1}(V)$ là một tập đóng xuống, và nó mở.
:::

::: lean prop:htpy-finite-continuous
:::

Với các ánh xạ $f, g \colon X \to Y$ vào một không gian hữu hạn, viết $f \le g$ khi $f(x) \le g(x)$ với mỗi $x$.

::: lemma lem:htpy-finite-order-homotopy (Các ánh xạ so sánh được thì đồng luân) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $X$ là một không gian, $Y$ là một không gian hữu hạn và $f, g \colon X \to Y$ là các ánh xạ với $f \le g$. Khi đó $f \simeq g$ tương đối với tập các điểm mà tại đó $f$ và $g$ trùng nhau.
:::

::: proof
Cho $H(x, t) = f(x)$ với $t < 1$ và $H(x, 1) = g(x)$. Cho $V$ mở trong $Y$. Nếu $g(x) \in V$, thì $f(x) \in V$, vì $f(x) \le g(x)$ và $V$ là một tập đóng xuống. Vậy $g^{-1}(V) \subseteq f^{-1}(V)$, và
$$ H^{-1}(V) = \bigl( f^{-1}(V) \times [0, 1) \bigr) \cup \bigl( g^{-1}(V) \times I \bigr) , $$
là một tập mở. Vậy $H$ là một đồng luân từ $f$ đến $g$. Một điểm $x$ với $f(x) = g(x)$ có $H(x, t) = f(x)$ với mỗi $t$.
:::

::: lemma lem:htpy-finite-fence (Đồng luân của các không gian hữu hạn là các hàng rào) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $X$ và $Y$ là các không gian hữu hạn. Các ánh xạ $f, g \colon X \to Y$ là đồng luân khi và chỉ khi có các ánh xạ $f = f_0, f_1, \dots, f_n = g$ sao cho $f_{i-1} \le f_i$ hoặc $f_{i-1} \ge f_i$ với mỗi $i$.
:::

::: proof
Một dãy như vậy cho $f \simeq g$ theo @lem:htpy-finite-order-homotopy và @thm:htpy-equivalence-relation. Ngược lại, cho $H$ là một đồng luân từ $f$ đến $g$, và cho $t \in I$. Với mỗi $x$, tập $H^{-1}(U_{H(x, t)})$ mở trong $X \times I$ và chứa $(x, t)$. Vậy nó chứa một tập $U_x \times J$ với $J$ là một khoảng mở quanh $t$, vì $U_x$ là tập mở nhỏ nhất quanh $x$. Có hữu hạn điểm $x$, nên một khoảng mở $J_t$ quanh $t$ dùng được cho tất cả chúng. Với $s \in J_t$ ta có $H(x, s) \in U_{H(x, t)}$, tức là $H_s \le H_t$. Các tập $J_t$ phủ $I$, nên theo @thm:cpt-lebesgue-number có các điểm $0 = s_0 < s_1 < \dots < s_m = 1$ sao cho mỗi $[s_{i-1}, s_i]$ nằm trong một khoảng $J_{t_i}$. Khi đó $H_{s_{i-1}} \le H_{t_i} \ge H_{s_i}$ với mỗi $i$, và dãy $H_{s_0}, H_{t_1}, H_{s_1}, \dots, H_{s_m}$ đi từ $f$ đến $g$.
:::

## Điểm đập

Từ đây trở đi mọi không gian hữu hạn đều là $T_0$, nên chúng là các thứ tự bộ phận. Cho $\hat{U}_x = \{ y : y < x \}$ và $\hat{F}_x = \{ y : y > x \}$.

::: definition def:htpy-beat-point (Điểm đập)
Một điểm $x$ của một không gian $T_0$ hữu hạn là một **điểm đập dưới** khi $\hat{U}_x$ có một [[greatest-element|phần tử lớn nhất]], và là một **điểm đập trên** khi $\hat{F}_x$ có một phần tử nhỏ nhất. Một **điểm đập** là một điểm đập dưới hoặc một điểm đập trên.
:::

::: lean def:htpy-beat-point
:::

Trong biểu đồ Hasse, $x$ là một điểm đập dưới khi đúng một cạnh đi xuống từ $x$, và là một điểm đập trên khi đúng một cạnh đi lên từ $x$.

::: proposition prop:htpy-beat-point-removal (Bỏ một điểm đập) {lean="none: chứng minh cần sự kiện các ánh xạ so sánh được vào một không gian hữu hạn thì đồng luân, mà thư viện này chưa phát biểu"}
Cho $x$ là một điểm đập của một không gian $T_0$ hữu hạn $X$. Khi đó $X \setminus \{ x \}$ là một co rút biến dạng của $X$.
:::

::: proof
Cho $x$ là một điểm đập dưới, và cho $y$ là phần tử lớn nhất của $\hat{U}_x$. Định nghĩa $r \colon X \to X \setminus \{ x \}$ bởi $r(x) = y$ và $r(z) = z$ với $z \ne x$. Ánh xạ $r$ giữ thứ tự. Nếu $z < x$, thì $z \le y = r(x)$. Nếu $x < z$, thì $r(x) = y < x < z$. Các cặp khác không liên quan đến $x$. Vậy $r$ là một phép co rút theo @prop:htpy-finite-continuous. Cho $i$ là phép nhúng. Khi đó $i r \le \mathrm{id}_X$, và hai ánh xạ trùng nhau trên $X \setminus \{ x \}$. Vậy @lem:htpy-finite-order-homotopy cho một đồng luân từ $i r$ đến $\mathrm{id}_X$ tương đối với $X \setminus \{ x \}$, và đồng luân ngược của nó là một phép co rút biến dạng. Với một điểm đập trên, $r(x)$ là phần tử nhỏ nhất của $\hat{F}_x$, và $i r \ge \mathrm{id}_X$.
:::

::: definition def:htpy-minimal-space (Không gian hữu hạn cực tiểu)
Một **không gian hữu hạn cực tiểu** là một không gian $T_0$ hữu hạn không có điểm đập nào. Một *lõi* của một không gian $T_0$ hữu hạn $X$ là một không gian hữu hạn cực tiểu mà ta thu được từ $X$ bằng cách bỏ các điểm đập, mỗi lần một điểm.
:::

::: lean def:htpy-minimal-space
:::

Mỗi không gian $T_0$ hữu hạn có một lõi: bỏ các điểm đập chừng nào còn một điểm như vậy. Quá trình dừng lại, vì mỗi bước bỏ đi một điểm. Theo @prop:htpy-beat-point-removal và @lem:htpy-deformation-equivalence, $X$ có kiểu đồng luân của mỗi lõi của nó.

## Định lý của Stong

::: lemma lem:htpy-minimal-identity (Các ánh xạ gần ánh xạ đồng nhất) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $X$ là một không gian hữu hạn cực tiểu, và cho $f \colon X \to X$ là một ánh xạ với $f \le \mathrm{id}_X$ hoặc $f \ge \mathrm{id}_X$. Khi đó $f = \mathrm{id}_X$.
:::

::: proof
Cho $f \le \mathrm{id}_X$. Ta chứng tỏ $f(x) = x$ bằng quy nạp theo số điểm của $U_x$. Giả sử $f(z) = z$ với mỗi $z < x$. Nếu $f(x) \ne x$, thì $f(x) < x$, nên $f(x) \in \hat{U}_x$. Với mỗi $z \in \hat{U}_x$ ta có $z = f(z) \le f(x)$. Vậy $f(x)$ là phần tử lớn nhất của $\hat{U}_x$, và $x$ là một điểm đập dưới. Điều này không thể xảy ra, nên $f(x) = x$. Trường hợp $f \ge \mathrm{id}_X$ cũng vậy, với thứ tự đảo ngược.
:::

::: theorem thm:htpy-stong (Stong) {lean="none: phát biểu dùng lõi của một không gian hữu hạn, mà thư viện này chưa định nghĩa"}
Hai không gian hữu hạn cực tiểu có cùng kiểu đồng luân khi và chỉ khi chúng đồng phôi. Vậy hai không gian $T_0$ hữu hạn có cùng kiểu đồng luân khi và chỉ khi các lõi của chúng đồng phôi.
:::

Chứng minh có ba bước.

1. Viết hai đồng luân của một tương đương đồng luân thành các hàng rào, theo @lem:htpy-finite-fence.
2. Đi dọc mỗi hàng rào từ đầu có ánh xạ đồng nhất, dùng @lem:htpy-minimal-identity ở mỗi bước.
3. Chuyển từ các không gian cực tiểu sang các lõi nhờ @prop:htpy-beat-point-removal.

::: proof
Bước 1. Cho $X$ và $Y$ cực tiểu, và cho $f \colon X \to Y$ và $g \colon Y \to X$ là các ánh xạ với $g f \simeq \mathrm{id}_X$ và $f g \simeq \mathrm{id}_Y$. Theo @lem:htpy-finite-fence có các ánh xạ $g f = h_0, h_1, \dots, h_n = \mathrm{id}_X$ với $h_{i-1}$ và $h_i$ so sánh được với mỗi $i$.

Bước 2. Ánh xạ $h_{n-1}$ so sánh được với $\mathrm{id}_X$, nên $h_{n-1} = \mathrm{id}_X$ theo @lem:htpy-minimal-identity. Khi đó $h_{n-2}$ so sánh được với $\mathrm{id}_X$, nên $h_{n-2} = \mathrm{id}_X$. Đi xuống dọc hàng rào, $g f = h_0 = \mathrm{id}_X$. Tương tự $f g = \mathrm{id}_Y$. Vậy $f$ là một song ánh liên tục có nghịch đảo liên tục $g$, một phép đồng phôi.

Bước 3. Cho $X_c$ và $Y_c$ là các lõi của các không gian $T_0$ hữu hạn $X$ và $Y$. Khi đó $X \simeq X_c$ và $Y \simeq Y_c$. Nếu $X \simeq Y$, thì $X_c \simeq Y_c$, và các lõi đồng phôi theo bước 2. Ngược lại, nếu $X_c \cong Y_c$, thì $X \simeq X_c \simeq Y_c \simeq Y$.
:::

::: corollary cor:htpy-core-unique (Lõi là duy nhất) {lean="none: phát biểu dùng lõi của một không gian hữu hạn, mà thư viện này chưa định nghĩa"}
Mọi lõi của một không gian $T_0$ hữu hạn đều đồng phôi với nhau. Một không gian $T_0$ hữu hạn là co rút được khi và chỉ khi lõi của nó là một điểm.
:::

::: proof
Hai lõi của $X$ có cùng kiểu đồng luân với $X$, nên chúng đồng phôi theo @thm:htpy-stong. Một điểm là một không gian hữu hạn cực tiểu. Nếu $X$ co rút được, thì lõi của nó có kiểu đồng luân của một điểm, nên nó là một điểm theo @thm:htpy-stong. Ngược lại, nếu lõi là một điểm, thì $X$ có kiểu đồng luân của một điểm, nên $X$ co rút được.
:::

## Đường tròn bốn điểm

Cho $S$ là không gian gồm bốn điểm $a$, $b$, $c$ và $d$, với $a < c$, $a < d$, $b < c$ và $b < d$. Các tập mở của nó là các tập đóng xuống, nên $a$ và $b$ là các điểm mở, còn $c$ và $d$ là các điểm đóng (@fig:htpy-finite). Tập $\hat{U}_c = \{ a, b \}$ không có phần tử lớn nhất, và $\hat{F}_a = \{ c, d \}$ không có phần tử nhỏ nhất. Điều tương tự đúng với $d$ và $b$. Vậy $S$ không có điểm đập nào, và nó là một không gian hữu hạn cực tiểu có bốn điểm. Theo @cor:htpy-core-unique, $S$ không co rút được.

Không gian $S$ trông như một đường tròn làm từ hai cung mở $a$ và $b$ và hai điểm đóng $c$ và $d$, mỗi điểm đóng ở đầu của cả hai cung. Mục 7.5 tính đồng điều của nó, và đó là đồng điều của $S^1$. Định lý của McCord (@exr:htpy-mccord) cho lý do: có một ánh xạ $S^1 \to S$ cảm sinh các đẳng cấu trên nhóm cơ bản và trên đồng điều. Nhưng $S^1$ và $S$ không có cùng kiểu đồng luân. Không gian $S$ liên thông, nên ảnh của một ánh xạ $S \to S^1$ là một tập con liên thông hữu hạn của một không gian Hausdorff, tức là một điểm. Vậy mỗi ánh xạ $S \to S^1$ là hằng, và một tương đương đồng luân sẽ làm cho $\mathrm{id}_{S^1}$ đồng luân không. Chương 2 chỉ ra rằng nó không phải vậy.

::: figure fig:htpy-finite {fig=g5-htpy-finite width=0.9}
Các không gian hữu hạn dưới dạng biểu đồ Hasse. (a) Một không gian năm điểm: điểm $e$ ở trên $c$ được thêm vào đường tròn bốn điểm. Đúng một cạnh đi xuống từ $e$, nên $e$ là một điểm đập dưới, và đúng một cạnh đi lên từ $c$, nên $c$ là một điểm đập trên. (b) Việc bỏ $e$, một phép co rút biến dạng lên bốn điểm. (c) Đường tròn bốn điểm $S$, không có điểm đập nào, được vẽ như một đường tròn: các điểm mở $a$ và $b$ là hai cung mở, và các điểm đóng $c$ và $d$ nối các đầu của chúng.
:::

Trong @fig:htpy-finite (a), cả $e$ và $c$ đều là điểm đập. Bỏ $e$ cho $S$. Bỏ $c$ cho các điểm $a$, $b$, $d$ và $e$, với $a, b < d$ và $a, b < e$, vì $a < c < e$ trong $X$. Đây lại là một bản sao của $S$, như @cor:htpy-core-unique nói.

## Tính lõi

::: algorithm alg:htpy-core (Lõi của một không gian hữu hạn)
1. đầu vào: một không gian $T_0$ hữu hạn $X$, dưới dạng một thứ tự bộ phận trên $\{ 0, 1, \dots, n - 1 \}$
2. tìm một điểm $x$ sao cho $\hat{U}_x$ có phần tử lớn nhất hoặc $\hat{F}_x$ có phần tử nhỏ nhất
3. nếu không có điểm như vậy, trả về $X$
4. bỏ $x$ khỏi $X$ và quay lại bước 2
:::

Hàm `Core` trong `examples/G5/finitespace/finitespace.go` đi theo thuật toán. Nó lấy điểm đập có chỉ số nhỏ nhất, hoặc có chỉ số lớn nhất nếu được yêu cầu, để ta có thể kiểm tra rằng kết quả không phụ thuộc vào cách chọn.

Mỗi vòng kiểm tra nhiều nhất $n$ điểm và bỏ đi một điểm, và mỗi lần kiểm tra chỉ xem các điểm ở dưới và ở trên một điểm. Vậy thời gian bị chặn bởi một đa thức theo $n$.

Các không gian hữu hạn đến từ các phức đơn hình, mà Chương 6 xét. Một phức đơn hình trên các đỉnh $0, 1, \dots, m$ là một tập $K$ các tập con khác rỗng, các mặt của nó, sao cho mỗi tập con khác rỗng của một mặt là một mặt. *Không gian mặt* $\mathcal{X}(K)$ của nó là tập các mặt, được sắp thứ tự theo quan hệ bao hàm.

::: algorithm alg:htpy-face-poset (Không gian mặt của một phức đơn hình)
1. đầu vào: các mặt cực đại $\sigma_1, \dots, \sigma_k$ của một phức đơn hình $K$
2. với mỗi $\sigma_j$, liệt kê các tập con khác rỗng của $\sigma_j$, và giữ mỗi tập con một lần
3. sắp xếp các mặt theo kích thước rồi theo tên
4. trả về các mặt, với $\tau \le \sigma$ khi $\tau \subseteq \sigma$
:::

Hàm `FacePoset` trong cùng tệp đi theo thuật toán cho các đỉnh $0$ đến $9$, với các tập con của $\sigma_j$ được liệt kê bằng mặt nạ bit.

::: example ex:htpy-triangle-core (Tam giác)
Tam giác với các đỉnh $0$, $1$ và $2$ có $7$ mặt: ba đỉnh, ba cạnh và mặt $012$. Không gian mặt của nó có phần tử lớn nhất $012$, nên mỗi cạnh là một điểm đập trên. Chương trình bỏ các mặt theo thứ tự $01$, $0$, $1$, $02$, $2$, $12$ và để lại lõi $\{ 012 \}$. Sau khi bỏ $01$, đỉnh $0$ chỉ nằm dưới $02$ và $012$, và $02 < 012$, nên $0$ là một điểm đập trên. Vậy không gian mặt của tam giác là co rút được.
:::

Biên của tam giác có $6$ mặt khác $012$. Không gian mặt của nó không có điểm đập nào, nên nó là lõi của chính nó (@exr:htpy-triangle-boundary-core). Nó có $6$ điểm còn $S$ có $4$, nên theo @thm:htpy-stong hai không gian này không có cùng kiểu đồng luân, dù cả hai đều là mô hình của đường tròn.

::: check chk:htpy-finite
1. Hãy liệt kê các tập mở của đường tròn bốn điểm $S$.
2. Một không gian hữu hạn có phần tử lớn nhất có co rút được không? Hãy nêu lý do.
3. Trong không gian mặt của tam giác, những điểm nào là điểm đập trước khi bỏ điểm nào?
:::

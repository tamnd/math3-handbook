---
title: "Định lý"
source: content/G5-algebraic-topology/03-van-kampen/03-svk-theorem.md
source_hash: "fd66965e"
translator: agent
reviewed_by: ""
---

Mục này chứng minh định lý tính nhóm của một hợp từ nhóm của các mảnh, và áp dụng nó cho các tổng nêm. Hình số tám là phép thử đầu tiên, và @fig:svk-cover cho thấy hai tập mở mà ta dùng cho nó.

::: figure fig:svk-cover {fig=g5-svk-cover width=0.9}
Hình số tám là hợp của hai tập mở. (a) Tập $U$ là đường tròn bên trái cùng với một cung mở của đường tròn bên phải; nó co rút về đường tròn bên trái. (b) Tập $V$ là đường tròn bên phải cùng với một cung mở của đường tròn bên trái. (c) Giao $U \cap V$ là một hình chữ thập gồm bốn cung mở tại $x_0$, và nó co rút được.
:::

## Phát biểu

Cho $X$ là hợp của các tập mở $U_\alpha$, $\alpha \in A$, mỗi tập đều chứa điểm gốc $x_0$. Viết $\pi_1(U)$ thay cho $\pi_1(U, x_0)$. Phép nhúng $U_\alpha \to X$ cảm sinh một đồng cấu $j_\alpha \colon \pi_1(U_\alpha) \to \pi_1(X)$ (@def:fgrp-induced), và phép nhúng $U_\alpha \cap U_\beta \to U_\alpha$ cảm sinh $i_{\alpha\beta} \colon \pi_1(U_\alpha \cap U_\beta) \to \pi_1(U_\alpha)$. Theo @thm:svk-free-product-universal, các $j_\alpha$ cho một đồng cấu duy nhất
$$ \Phi \colon \mathop{\ast}_{\alpha} \pi_1(U_\alpha) \to \pi_1(X) . $$
Với $\omega \in \pi_1(U_\alpha \cap U_\beta)$, vòng đại diện cho $\omega$ cho cùng một lớp trong $X$ dù ta xem nó trong $U_\alpha$ hay trong $U_\beta$. Vậy $j_\alpha i_{\alpha\beta} = j_\beta i_{\beta\alpha}$, và $\Phi$ triệt tiêu mỗi phần tử $i_{\alpha\beta}(\omega)\, i_{\beta\alpha}(\omega)^{-1}$.

::: theorem thm:svk-van-kampen (Seifert và van Kampen) {lean="none: Mathlib không có định lý Seifert và van Kampen"}
Cho $X$ là hợp của các tập mở $U_\alpha$ liên thông đường và chứa $x_0$.

1. Nếu mỗi $U_\alpha \cap U_\beta$ liên thông đường thì $\Phi$ là toàn ánh.
2. Nếu thêm nữa mỗi $U_\alpha \cap U_\beta \cap U_\gamma$ liên thông đường thì hạt nhân của $\Phi$ là bao đóng chuẩn tắc $N$ của các phần tử $i_{\alpha\beta}(\omega)\, i_{\beta\alpha}(\omega)^{-1}$ với mọi $\alpha$, $\beta$ và $\omega \in \pi_1(U_\alpha \cap U_\beta)$. Vậy $\Phi$ cảm sinh một đẳng cấu $\bigl( \mathop{\ast}_{\alpha} \pi_1(U_\alpha) \bigr) / N \cong \pi_1(X)$.

Nói riêng, cho $X = U \cup V$ với $U$, $V$ mở, và với $U$, $V$ và $U \cap V$ liên thông đường và chứa $x_0$. Khi đó các phép nhúng cảm sinh một đẳng cấu
$$ \pi_1(U) \ast_{\pi_1(U \cap V)} \pi_1(V) \cong \pi_1(X) . $$
:::

Câu cuối là trường hợp hai tập: các giao ba là $U$, $V$ hoặc $U \cap V$, và bao đóng chuẩn tắc là $N$ của @def:svk-amalgam, ứng với các ánh xạ $i_{UV}$ và $i_{VU}$. Vậy **định lý Seifert-van Kampen** nói hai điều. Mỗi phần tử của $\pi_1(X)$ là một tích các lớp vòng trong các mảnh. Các quan hệ duy nhất giữa những tích như thế là các quan hệ hiển nhiên, đến từ các vòng trong các giao.

## Toàn ánh, nhờ số Lebesgue

Phần 1 nói rằng mỗi vòng trong $X$ là một tích các vòng trong các mảnh. Chứng minh cắt vòng thành các mảnh ngắn, như trong @fig:svk-factorization.

::: figure fig:svk-factorization {fig=g5-svk-factorization width=0.9}
Một vòng $f$ tại $x_0$ trong $U \cup V$, được cắt tại các điểm $f(s_1)$, $f(s_2)$ và $f(s_3)$ thành bốn mảnh, mỗi mảnh nằm trong $U$ hoặc trong $V$. Các đường nét đứt $g_i$ chạy trong $U \cap V$ từ $x_0$ đến $f(s_i)$. Mỗi mảnh, cùng với một đường nét đứt ở mỗi đầu, là một vòng tại $x_0$ trong một tập.
:::

::: proof
Ta chứng minh phần 1. Cho $f$ là một vòng tại $x_0$ trong $X$. Các tập $f^{-1}(U_\alpha)$ tạo thành một phủ mở của đoạn compact $I$. Theo bổ đề số Lebesgue (@thm:cpt-lebesgue-number), có một phân hoạch $0 = s_0 < s_1 < \dots < s_m = 1$ sao cho mỗi $f([s_{i-1}, s_i])$ nằm trong một tập, mà ta gọi là $U_i$. Cho $f_i$ là đường $f$ trên $[s_{i-1}, s_i]$, được co giãn về miền $I$. Khi đó $f$ là một phép tham số hóa lại của $f_1 \cdot f_2 \cdots f_m$, nên hai vòng này đồng luân, như trong Mục 2.2.

Điểm $f(s_i)$ nằm trong $U_i \cap U_{i+1}$, tập này liên thông đường và chứa $x_0$. Vậy với $0 < i < m$ có một đường $g_i$ trong $U_i \cap U_{i+1}$ từ $x_0$ đến $f(s_i)$, như trong @fig:svk-factorization. Cho $g_0$ và $g_m$ là đường hằng tại $x_0$. Hãy chèn $\bar{g}_i \cdot g_i$, vốn đồng luân với đường hằng, tại mỗi điểm $f(s_i)$:
$$ f \simeq (g_0 \cdot f_1 \cdot \bar{g}_1) \cdot (g_1 \cdot f_2 \cdot \bar{g}_2) \cdots (g_{m-1} \cdot f_m \cdot \bar{g}_m) . $$
Thừa số thứ $i$, $h_i = g_{i-1} \cdot f_i \cdot \bar{g}_i$, là một vòng tại $x_0$ trong $U_i$. Vậy $[f] = j_{U_1}[h_1] \cdots j_{U_m}[h_m]$ nằm trong ảnh của $\Phi$.
:::

## Hạt nhân, nhờ một lưới

Phần 2 nói rằng mỗi quan hệ giữa các vòng trong các mảnh đều đến từ các giao. Một quan hệ là một đồng luân, nên chứng minh cắt một đồng luân thành các mảnh nhỏ, như phần 1 đã cắt một vòng. Một *phân tích* của một lớp $[f] \in \pi_1(X)$ là một tích hình thức $[h_1] \cdots [h_k]$, trong đó mỗi $h_i$ là một vòng tại $x_0$ trong một tập $U_{\alpha_i}$ nào đó, $[h_i] \in \pi_1(U_{\alpha_i})$ là lớp của nó ở đó, và $h_1 \cdots h_k \simeq f$ trong $X$. Vậy một phân tích là một từ trong tích tự do mà ảnh qua $\Phi$ là $[f]$. Ta gọi hai phân tích là *tương đương* khi có thể chuyển từ phân tích này sang phân tích kia bằng một dãy hữu hạn hai phép biến đổi sau và các phép ngược của chúng:

(a) thay hai số hạng kề nhau $[h_i][h_{i+1}]$ bằng $[h_i \cdot h_{i+1}]$, khi cả hai nằm trong cùng một $\pi_1(U_\alpha)$;

(b) xem một số hạng $[h_i] \in \pi_1(U_\alpha)$ như một phần tử của $\pi_1(U_\beta)$, khi vòng $h_i$ nằm trong $U_\alpha \cap U_\beta$.

Phép biến đổi (a) không làm thay đổi phần tử của tích tự do. Phép biến đổi (b) không làm thay đổi ảnh của nó trong thương $Q = \bigl( \mathop{\ast}_{\alpha} \pi_1(U_\alpha) \bigr) / N$, vì nó thay $i_{\alpha\beta}(\omega)$ bằng $i_{\beta\alpha}(\omega)$, trong đó $\omega$ là lớp của $h_i$ trong $\pi_1(U_\alpha \cap U_\beta)$. Vậy các phân tích tương đương có cùng ảnh trong $Q$. Mấu chốt của chứng minh là khẳng định rằng hai phân tích bất kỳ của cùng một lớp đều tương đương. Phần 2 suy ra từ khẳng định này. Nếu $\Phi(w) = 1$ với một từ $w$ thì $w$ và từ rỗng là hai phân tích của lớp tầm thường, nên chúng có cùng ảnh trong $Q$. Tức là $w \in N$. Chứng minh khẳng định gồm bốn bước.

1. Cắt đồng luân thành các hình chữ nhật nhỏ nhờ số Lebesgue, mỗi hình được ánh xạ vào một tập $U_\alpha$. Dịch các hàng sao cho mỗi góc nằm trong nhiều nhất ba hình chữ nhật (@fig:svk-homotopy-grid).
2. Nối $x_0$ với ảnh của mỗi góc bằng một đường nằm trong giao của các tập ứng với các hình chữ nhật tại góc ấy.
3. Đi từ cạnh dưới của hình vuông lên cạnh trên, mỗi lần qua một hình chữ nhật, và gắn một phân tích với mỗi bước đi.
4. Kiểm tra rằng một bước qua một hình chữ nhật chỉ làm thay đổi phân tích bằng các phép biến đổi, và rằng phân tích đầu tiên và phân tích cuối cùng tương đương với hai phân tích đã cho.

::: figure fig:svk-homotopy-grid {fig=g5-svk-homotopy-grid width=0.85}
Hình vuông $I \times I$ của một đồng luân $F$, được cắt thành các hình chữ nhật với các hàng so le như gạch xây, sao cho mỗi góc nằm trong nhiều nhất ba hình chữ nhật. Chín hình chữ nhật đầu tiên được tô bóng. Đường đậm $\gamma_9$ chạy từ cạnh trái đến cạnh phải và tách chúng khỏi phần còn lại. Đẩy $\gamma_9$ qua hình chữ nhật $R_{10}$ ta được $\gamma_{10}$.
:::

::: proof
Ta chứng minh khẳng định. Cho $[h_1] \cdots [h_k]$ và $[h'_1] \cdots [h'_l]$ là hai phân tích của $[f]$. Khi đó có một đồng luân đường $F \colon I \times I \to X$ từ $h_1 \cdots h_k$ đến $h'_1 \cdots h'_l$, với $F(0, t) = F(1, t) = x_0$ với mọi $t$.

Bước 1. Các tập $F^{-1}(U_\alpha)$ tạo thành một phủ mở của hình vuông compact. Cho $\delta > 0$ là một số Lebesgue của phủ này (@thm:cpt-lebesgue-number), để mỗi tập con có đường kính nhỏ hơn $\delta$ được ánh xạ vào một tập. Lấy các phân hoạch $0 = s_0 < \dots < s_m = 1$ và $0 = t_0 < \dots < t_n = 1$ với các bước nhỏ hơn $\delta / 4$, với $n$ lẻ, và với các điểm chia của hai tích nằm trong số các $s_i$. Ở các hàng $2, 4, \dots, n - 1$, dịch mỗi cạnh đứng bên trong sang phải một khoảng nhỏ hơn một phần tư bước nhỏ nhất, như trong @fig:svk-homotopy-grid. Hàng dưới cùng và hàng trên cùng không dịch chuyển. Giờ mỗi hình chữ nhật có đường kính nhỏ hơn $\delta$, nên nó được ánh xạ vào một tập, và mỗi góc nằm trong nhiều nhất ba hình chữ nhật. Đánh số các hình chữ nhật $R_1, \dots, R_{mn}$ theo từng hàng, từ trái sang phải trong mỗi hàng, bắt đầu từ dưới. Cho $U_r$ là một tập chứa $F(R_r)$.

Bước 2. Gọi các góc của các hình chữ nhật là các đỉnh. Với mỗi đỉnh $v$ có $F(v) = x_0$, cho $g_v$ là đường hằng. Với mỗi đỉnh $v$ khác, chọn một đường $g_v$ từ $x_0$ đến $F(v)$ nằm trong giao của các tập $U_r$ ứng với các hình chữ nhật chứa $v$. Giao đó có nhiều nhất ba tập, nên nó liên thông đường. Với một đỉnh $v$ trên cạnh dưới, ta đòi hỏi nhiều hơn. Đỉnh ấy nằm trong một hoặc hai hình chữ nhật và trong miền của một thừa số $h_i$, và ta lấy $g_v$ trong giao của các tập của chúng với $U_{\alpha_i}$. Đây là một giao của nhiều nhất ba tập, nên đường ấy tồn tại. Ta làm tương tự cho cạnh trên và các thừa số $h'_i$.

Bước 3. Với $0 \le r \le mn$, cho $\gamma_r$ là đường đi dọc các cạnh của các hình chữ nhật từ cạnh trái đến cạnh phải của hình vuông, tách $R_1, \dots, R_r$ khỏi các hình chữ nhật còn lại. Vậy $\gamma_0$ là cạnh dưới và $\gamma_{mn}$ là cạnh trên. Ánh xạ $F$ biến cạnh trái và cạnh phải thành $x_0$, nên $F \gamma_r$ là một vòng tại $x_0$. Nó chạy dọc một dãy các cạnh của các hình chữ nhật. Tại mỗi đỉnh $v$ trên đường đi, hãy chèn $\bar{g}_v \cdot g_v$. Điều này viết $F \gamma_r$, sai khác đồng luân, thành một tích các vòng $g_v \cdot F e \cdot \bar{g}_w$, mỗi vòng ứng với một cạnh $e$ từ $v$ đến $w$. Theo cách chọn các đường $g$, mỗi vòng như thế nằm trong tập của mỗi hình chữ nhật nhận $e$ làm cạnh. Hãy chọn một trong các tập này cho mỗi cạnh. Ta được một phân tích của $[F \gamma_r]$. Hơn nữa $[F \gamma_r] = [f]$. Trong hình vuông lồi, $\gamma_r$ đồng luân giữ cố định đầu mút với đường chạy xuống dọc cạnh trái, dọc theo $\gamma_0$, rồi đi lên dọc cạnh phải. Ánh xạ $F$ biến hai đoạn thẳng đứng thành $x_0$, nên $F \gamma_r \simeq F \gamma_0 = h_1 \cdots h_k \simeq f$. Một cách chọn tập khác cho một phân tích tương đương, theo phép biến đổi (b).

Bước 4. Các đường $\gamma_r$ và $\gamma_{r+1}$ trùng nhau trừ dọc các cạnh của $R_{r+1}$. Hãy dùng $U_{r+1}$ làm tập cho mỗi cạnh của $\gamma_r$ và của $\gamma_{r+1}$ nằm trong $R_{r+1}$. Theo phép biến đổi (a), các số hạng của những cạnh này gộp lại thành một số hạng cho mỗi đường. Hai vòng sau khi gộp đồng luân trong $U_{r+1}$, nhờ thu hẹp của $F$ lên $R_{r+1}$, nên hai số hạng bằng nhau trong $\pi_1(U_{r+1})$. Do đó các phân tích của $\gamma_r$ và $\gamma_{r+1}$ tương đương.

Trên cạnh dưới, các đỉnh trong miền của $h_i$ có đường của chúng nằm trong $U_{\alpha_i}$. Vậy các số hạng của các cạnh trong miền đó nằm trong $U_{\alpha_i}$, và phép biến đổi (b) xem chúng ở đó. Theo phép biến đổi (a), chúng gộp lại thành lớp của $g_v \cdot h_i \cdot \bar{g}_w$, trong đó $v$ và $w$ là hai đầu mút của miền của $h_i$. Đây là các điểm chia, nên $F(v) = F(w) = x_0$ và $g_v$, $g_w$ là đường hằng. Vậy phân tích của $\gamma_0$ tương đương với $[h_1] \cdots [h_k]$. Tương tự, phân tích của $\gamma_{mn}$ tương đương với $[h'_1] \cdots [h'_l]$. Theo bước 4, mọi phân tích ở giữa đều tương đương, và khẳng định được chứng minh.
:::

## Tổng nêm

Ứng dụng đầu tiên là tổng nêm của các không gian (@def:spq-wedge). Cho $X_\alpha$ là các không gian với các điểm $x_\alpha$, và giả sử mỗi $x_\alpha$ có một lân cận mở $W_\alpha$ trong $X_\alpha$ với một phép co rút biến dạng về $x_\alpha$. Chẳng hạn, một cung mở của một đường tròn quanh một điểm, hay một quả cầu mở trong một mặt cầu, có tính chất này.

::: proposition prop:svk-wedge (Nhóm của một tổng nêm) {lean="none: chứng minh cần định lý Seifert và van Kampen, mà Mathlib không có"}
Cho mỗi $X_\alpha$ liên thông đường, với một lân cận $W_\alpha$ của $x_\alpha$ như trên. Khi đó các phép nhúng $X_\alpha \to \bigvee_\beta X_\beta$ cảm sinh một đẳng cấu
$$ \mathop{\ast}_{\alpha} \pi_1(X_\alpha, x_\alpha) \cong \pi_1 \Bigl( \bigvee_\beta X_\beta, x_0 \Bigr) , $$
trong đó $x_0$ là điểm của tổng nêm đến từ các $x_\alpha$.
:::

::: proof
Cho $U_\alpha$ là ảnh trong tổng nêm của $X_\alpha$ và của các $W_\beta$ với $\beta \neq \alpha$. Nghịch ảnh của nó trong hợp rời là $X_\alpha \sqcup \bigsqcup_{\beta \neq \alpha} W_\beta$, một tập mở, nên $U_\alpha$ mở. Các phép co rút biến dạng của các $W_\beta$, cùng với ánh xạ đồng nhất trên $X_\alpha$, tạo thành một đồng luân trên hợp rời tương thích với phép dán. Thu hẹp của một ánh xạ thương lên một tập mở bão hòa là một ánh xạ thương lên ảnh của nó, như trong @ex:htpy-punctured-torus. Vậy theo @cor:htpy-quotient-homotopy, đồng luân ấy chuyển xuống tổng nêm, thành một phép co rút biến dạng của $U_\alpha$ về $X_\alpha$. Vậy $U_\alpha$ liên thông đường, và phép nhúng cảm sinh một đẳng cấu $\pi_1(X_\alpha) \cong \pi_1(U_\alpha)$ (@lem:htpy-deformation-equivalence, @thm:fgrp-homotopy-invariance). Với $\alpha \neq \beta$, giao $U_\alpha \cap U_\beta$, và mỗi giao ba của các tập phân biệt, là tổng nêm của các $W_\gamma$. Nó co rút về $x_0$ theo cùng cách, nên nó liên thông đường với nhóm tầm thường. Giờ @thm:svk-van-kampen áp dụng được, và $N$ tầm thường.
:::

Tổng nêm các đường tròn đánh chỉ số bởi một tập $J$ có các cung mở quanh điểm gốc làm các lân cận $W_j$. Mỗi đường tròn có nhóm $\mathbb{Z}$, sinh bởi vòng chạy một lần quanh nó (@thm:fgrp-circle). Theo @ex:svk-free-group, tích tự do của các bản sao của $\mathbb{Z}$ là một nhóm tự do.

::: example ex:svk-figure-eight (Hình số tám)
Nhóm $\pi_1(S^1 \vee S^1, x_0)$ là nhóm tự do trên $[a]$ và $[b]$. Các từ rút gọn $a b$ và $b a$ khác nhau, nên $[a][b] \neq [b][a]$, và các vòng $a \cdot b$ và $b \cdot a$ của @fig:svk-opening không đồng luân. Điều này trả lời câu hỏi của @sec:svk-examples. Chứng minh của @prop:svk-wedge dùng các tập $U$ và $V$ của @fig:svk-cover. Đồ thị theta $\Theta$ và xuyến bỏ đi một điểm có kiểu đồng luân của hình số tám (@prop:htpy-theta, @ex:htpy-punctured-torus), nên chúng có cùng nhóm $F_2$ (@thm:fgrp-homotopy-invariance). Mặt phẳng bỏ đi các điểm $p = (-1, 0)$ và $q = (1, 0)$ là hợp của $U = \{ x < \tfrac12 \} \setminus \{ p \}$ và $V = \{ x > -\tfrac12 \} \setminus \{ q \}$. Mỗi tập là một tập lồi bỏ đi một điểm, và nó co rút dọc các tia từ điểm đó về một đường tròn nhỏ quanh điểm ấy, nên nhóm của nó là $\mathbb{Z}$. Giao là một dải, và dải này lồi. Vậy trường hợp hai tập lại cho nhóm $\mathbb{Z} \ast \mathbb{Z} = F_2$. F6 Mục 5.3 đã phát biểu kết quả này cho hình số tám.
:::

Tổng quát hơn, tổng nêm của $n$ đường tròn có nhóm $F_n$. Vì $F_n$ có abel hóa $\mathbb{Z}^n$, các tổng nêm của $n$ đường tròn với các $n$ khác nhau có kiểu đồng luân khác nhau.

Các giả thiết của định lý là cần thiết. Đường tròn là hợp của hai cung mở $U$ và $V$, mỗi cung co rút được, và giao của chúng có hai thành phần liên thông đường. Nếu định lý áp dụng được thì $\pi_1(S^1)$ sẽ tầm thường, nhưng nó là $\mathbb{Z}$. @exr:svk-arcs-circle xem xét trường hợp này, và mục liên kết ở cuối chương giải thích cách sửa nó bằng nhiều điểm gốc hơn.

::: check chk:svk-theorem
1. Cho $X = S^2$ là hợp của $U = S^2 \setminus \{ N \}$ và $V = S^2 \setminus \{ S \}$, trong đó $N$ và $S$ là hai cực. @thm:svk-van-kampen cho gì về $\pi_1(S^2)$?
2. Cho $X = S^1 \vee S^1 \vee S^1$ với các vòng $a$, $b$, $c$. Vòng $a \cdot b \cdot \bar{a} \cdot \bar{b} \cdot c$ có phải là một vòng đồng luân không?
3. Trong chứng minh của phần 1, vì sao không thể lấy đường $g_i$ chỉ trong $U_i$?
:::

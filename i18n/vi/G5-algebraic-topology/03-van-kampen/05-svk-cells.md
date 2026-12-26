---
title: "Dán các ô"
source: content/G5-algebraic-topology/03-van-kampen/05-svk-cells.md
source_hash: "2b93e7ba"
translator: agent
reviewed_by: ""
---

Xuyến là hình số tám được dán thêm một đĩa, và nhóm của nó là nhóm tự do trên $a$ và $b$ với một quan hệ duy nhất $a b a^{-1} b^{-1}$. Mục này chứng minh rằng việc dán một đĩa luôn thêm quan hệ là từ biên của nó, và các ô có số chiều cao hơn không thay đổi gì. Khi đó mọi nhóm đều là nhóm của một không gian.

## Một đĩa

Cho $X$ là một không gian liên thông đường và $\varphi \colon S^1 \to X$ là một ánh xạ. Dán một đĩa dọc theo $\varphi$ cho không gian dán (@def:spq-adjunction)
$$ Y = X \cup_\varphi D^2 , $$
thương của $X \sqcup D^2$ trong đó mỗi $z \in S^1$ được dán vào $\varphi(z)$. G1 ghi nhận rằng $X$ là một không gian con của $Y$. Ta gọi $Y$ là kết quả của việc **dán một ô** dọc theo $\varphi$, và gọi ảnh của đĩa mở là ô mở $e$. Đặt $x_0 = \varphi(1)$, và cho $[\varphi] \in \pi_1(X, x_0)$ là lớp của vòng $s \mapsto \varphi(e^{2 \pi i s})$. @fig:svk-attach-disc dán một đĩa vào hình số tám.

::: figure fig:svk-attach-disc {fig=g5-svk-attach-disc width=0.9}
Dán một đĩa vào hình số tám. (a) Đường tròn biên của đĩa được cắt thành bốn cung, mang nhãn $a$, $b$, $a^{-1}$ và $b^{-1}$. (b) Ánh xạ dán đưa bốn cung chạy một lần quanh các vòng $a$, $b$, $a$ theo chiều ngược và $b$ theo chiều ngược. (c) Kết quả là xuyến. Đĩa triệt tiêu lớp $[a][b][a]^{-1}[b]^{-1}$.
:::

::: theorem thm:svk-attach-cell (Dán một đĩa) {lean="none: chứng minh cần định lý Seifert và van Kampen, mà Mathlib không có"}
Phép nhúng $X \to Y$ cảm sinh một toàn cấu $\pi_1(X, x_0) \to \pi_1(Y, x_0)$, có hạt nhân là bao đóng chuẩn tắc của $[\varphi]$. Vậy $\pi_1(Y, x_0) \cong \pi_1(X, x_0) / \langle\langle [\varphi] \rangle\rangle$.
:::

::: proof
Cho $c$ là ảnh của tâm đĩa, và đặt $U = Y \setminus \{ c \}$ và $V = e$. Nghịch ảnh của chúng trong $X \sqcup D^2$ là $X \sqcup (D^2 \setminus \{ 0 \})$ và đĩa mở, nên cả hai đều mở. Tập $V$ là một đĩa mở, nên nó co rút được. Đồng luân xuyên tâm $(z, t) \mapsto (1 - t) z + t z / |z|$ của $D^2 \setminus \{ 0 \}$ giữ cố định $S^1$, nên cùng với ánh xạ đồng nhất trên $X$ nó tương thích với phép dán. Nghịch ảnh của $U$ là mở và bão hòa, nên ánh xạ thương thu hẹp thành một ánh xạ thương lên $U$, như trong @ex:htpy-punctured-torus. Theo @cor:htpy-quotient-homotopy, đồng luân này cho một phép co rút biến dạng của $U$ lên $X$. Vậy $\pi_1(U, x_0) \cong \pi_1(X, x_0)$ qua phép nhúng. Giao $U \cap V$ là một đĩa mở bỏ đi tâm, liên thông đường và có nhóm $\mathbb{Z}$, sinh bởi một đường tròn quanh tâm (@prop:htpy-punctured-space, @thm:fgrp-circle).

Điểm gốc của @thm:svk-van-kampen phải nằm trong $U \cap V$, nên ta lấy $y_0$, ảnh của $\frac12 \in D^2$. Cho $\lambda$ là vòng tại $y_0$ là ảnh của đường tròn bán kính $\frac12$. Cho $\delta$ là ảnh của đoạn thẳng từ $\frac12$ đến $1$, một đường trong $U$ từ $y_0$ đến $x_0$. Đẩy đường tròn bán kính $\frac12$ ra bán kính $1$ là một đồng luân trong $U$ từ $\lambda$ đến vòng $\varphi$, có điểm gốc di chuyển dọc $\delta$. Theo phần 1 của @thm:fgrp-homotopy-invariance, áp dụng cho đồng luân này giữa các ánh xạ $S^1 \to U$, ta có $[\lambda] = [\delta \cdot \varphi \cdot \bar{\delta}]$ trong $\pi_1(U, y_0)$.

Giờ hãy áp dụng @thm:svk-van-kampen cho $U$ và $V$ tại $y_0$. Vì $\pi_1(V)$ tầm thường, tích hỗn hợp là thương của $\pi_1(U, y_0)$ theo bao đóng chuẩn tắc của ảnh của $\pi_1(U \cap V)$, vốn sinh bởi $[\lambda]$. Vậy $\pi_1(Y, y_0) \cong \pi_1(U, y_0) / \langle\langle [\lambda] \rangle\rangle$. Phép đổi điểm gốc dọc $\delta$ (@thm:fgrp-basepoint) là một đẳng cấu, cho $U$ và cho $Y$, và nó biến $[\lambda]$ thành $[\varphi]$. Vậy $\pi_1(Y, x_0) \cong \pi_1(U, x_0) / \langle\langle [\varphi] \rangle\rangle$, và $\pi_1(U, x_0) \cong \pi_1(X, x_0)$.
:::

Định lý cũng đúng khi dán nhiều đĩa cùng một lúc. Cho $\varphi_\beta \colon S^1 \to X$ với $\beta \in B$, và cho $Y$ là $X$ được dán một đĩa dọc theo mỗi $\varphi_\beta$. Chọn một đường $h_\beta$ trong $X$ từ $x_0$ đến $\varphi_\beta(1)$. Khi đó $\pi_1(Y, x_0)$ là thương của $\pi_1(X, x_0)$ theo bao đóng chuẩn tắc của các lớp $[h_\beta \cdot \varphi_\beta \cdot \bar{h}_\beta]$. Một lựa chọn khác của $h_\beta$ thay đổi lớp bởi một phép liên hợp, nên bao đóng chuẩn tắc không đổi. Để chứng minh, cho $V_\beta$ là $Y$ bỏ đi tâm của mọi đĩa khác đĩa $\beta$. Các tập $V_\beta$ mở và liên thông đường, và chúng chứa $X$. Mỗi tập co rút về $X$ cùng với đĩa $\beta$, như trên, nên theo định lý, nhóm của nó là $\pi_1(X) / \langle\langle [h_\beta \cdot \varphi_\beta \cdot \bar{h}_\beta] \rangle\rangle$. Hai hay ba tập bất kỳ trong số chúng giao nhau tại $Y$ bỏ đi mọi tâm, tập này co rút về $X$. Giờ @thm:svk-van-kampen đồng nhất, trong tích tự do của các thương này, các ảnh của mỗi phần tử của $\pi_1(X)$. Kết quả là thương của $\pi_1(X)$ theo mọi lớp cùng một lúc.

## Từ trên một đa giác

Đĩa trong @fig:svk-attach-disc được dán dọc theo một từ. Cho $w = x_1^{\varepsilon_1} \cdots x_k^{\varepsilon_k}$ là một từ trên một tập chữ cái $S$, với $\varepsilon_i = \pm 1$, và cho $\bigvee_S S^1$ là bó đường tròn có một đường tròn cho mỗi chữ cái. Cắt $S^1$ thành $k$ cung bằng nhau. *Vòng của từ* là ánh xạ $\varphi_w \colon S^1 \to \bigvee_S S^1$ đưa cung thứ $i$ chạy một lần quanh đường tròn $x_i$, theo chiều thuận nếu $\varepsilon_i = 1$ và theo chiều ngược nếu $\varepsilon_i = -1$. Lớp của nó trong $\pi_1 = F(S)$ là dạng rút gọn của $w$ (@prop:svk-wedge).

Gán nhãn $k$ cạnh của một đa giác bằng các chữ cái của $w$ theo thứ tự đọc. Phép dán cho một không gian: các cạnh có cùng chữ cái được dán sao cho các mũi tên của chúng khớp nhau, trong đó chữ cái $x^{-1}$ đánh dấu một mũi tên ngược chiều đọc. Đây là phép dán của G1 cho hình vuông (@fig:spq-gluing-words).

::: lemma lem:svk-polygon (Một đa giác là một bó đường tròn có dán một đĩa) {lean="none: chứng minh cần định lý Seifert và van Kampen, mà Mathlib không có"}
Giả sử mỗi chữ cái của $S$ xuất hiện trong $w$, và phép dán đưa mọi đỉnh của đa giác $P$ vào một lớp. Khi đó đa giác đã dán $P/{\sim}$ đồng phôi với $\bigvee_S S^1 \cup_{\varphi_w} D^2$.
:::

::: proof
Đồng nhất $P$ với $D^2$, với các đỉnh tại các đầu mút của $k$ cung. Ánh xạ $\varphi_w$ biến hai điểm biên thành cùng một điểm khi và chỉ khi $\sim$ dán chúng lại. Điều này dùng giả thiết về các đỉnh, vốn đều đi tới điểm của tổng nêm. Ánh xạ $\varphi_w$ là một ánh xạ liên tục lên bó đường tròn, từ một không gian compact vào một không gian Hausdorff, nên nó đóng và do đó là một ánh xạ thương (@prop:spq-closed-surjection). Giờ ánh xạ $P \sqcup \bigvee_S S^1$ vào $P/{\sim}$ bằng ánh xạ thương trên $P$, và trên bó đường tròn bằng ánh xạ mà $\varphi_w$ và @thm:spq-quotient-universal cho từ biên. Ánh xạ này hằng trên các lớp của không gian dán, nên nó cho một ánh xạ liên tục từ $\bigvee_S S^1 \cup_{\varphi_w} D^2$ vào $P/{\sim}$. Theo chiều ngược lại, ánh xạ từ $P$ vào không gian dán hằng trên các lớp của $\sim$, nên nó cho một ánh xạ liên tục theo chiều về. Hai ánh xạ này là nghịch đảo của nhau.
:::

::: example ex:svk-torus-cell (Lại là xuyến)
Hình vuông với từ $a b a^{-1} b^{-1}$ dán cả bốn góc vào một điểm, như Chương 1 đã kiểm tra. Theo @lem:svk-polygon, xuyến là hình số tám được dán một đĩa dọc theo vòng của $a b a^{-1} b^{-1}$, như trong @fig:svk-attach-disc. Theo @thm:svk-attach-cell và @ex:svk-figure-eight,
$$ \pi_1(T^2) \cong \langle a, b \mid a b a^{-1} b^{-1} \rangle \cong \mathbb{Z}^2 , $$
khớp với công thức tích của Chương 2 (@prop:fgrp-product, @prop:pres-z2).
:::

## Các ô có số chiều cao hơn

::: proposition prop:svk-higher-cells (Các ô có số chiều từ 3 trở lên) {lean="none: chứng minh cần định lý Seifert và van Kampen, mà Mathlib không có"}
Cho $n \ge 3$, cho $\varphi \colon S^{n-1} \to X$ là một ánh xạ vào một không gian liên thông đường, và đặt $Y = X \cup_\varphi D^n$ và $x_0 = \varphi(1, 0, \dots, 0)$. Khi đó phép nhúng cảm sinh một đẳng cấu $\pi_1(X, x_0) \cong \pi_1(Y, x_0)$. Điều tương tự đúng cho mọi họ ô có số chiều ít nhất là $3$.
:::

::: proof
Lấy $U$, $V$, $y_0$ và $\delta$ như trong chứng minh của @thm:svk-attach-cell. Giờ $V$ là một quả cầu mở, và $U \cap V$ là một quả cầu mở bỏ đi tâm, có kiểu đồng luân của $S^{n-1}$. Với $n \ge 3$, mặt cầu $S^{n-1}$ đơn liên (@prop:fgrp-sphere). Vậy cả $\pi_1(V)$ lẫn $\pi_1(U \cap V)$ đều tầm thường, và @thm:svk-van-kampen cho $\pi_1(Y, y_0) \cong \pi_1(U, y_0)$. Hãy đổi điểm gốc dọc $\delta$, và dùng phép co rút của $U$ lên $X$. Với một họ ô, hãy dùng các tập $V_\beta$ như trên.
:::

Với $n = 2$, giao có nhóm $\mathbb{Z}$, và đó là nơi quan hệ xuất hiện. Vậy nhóm của một không gian được dựng từ các ô chỉ phụ thuộc vào các ô số chiều $0$, $1$ và $2$ của nó. Chương 5 dựng những không gian như thế, các phức CW, và dùng sự kiện này.

## Mọi nhóm đều là một nhóm cơ bản

::: theorem thm:svk-every-group (Mọi nhóm đều là một nhóm cơ bản) {lean="none: chứng minh cần định lý Seifert và van Kampen, mà Mathlib không có"}
Với mỗi nhóm $G$ có một không gian $X_G$, được tạo từ một bó đường tròn bằng cách dán các đĩa, với $\pi_1(X_G) \cong G$. Nếu $G$ có một phép trình bày hữu hạn, thì $X_G$ có hữu hạn đường tròn và đĩa.
:::

::: proof
Theo @prop:pres-every-group, $G$ có một phép trình bày $\langle S \mid R \rangle$. Lấy $R$ hữu hạn khi $G$ có một phép trình bày hữu hạn, và bỏ từ rỗng khỏi $R$, để $r \neq 1$ như một từ với mỗi $r \in R$. Cho $X_G$ là bó đường tròn $\bigvee_S S^1$ được dán một đĩa dọc theo vòng $\varphi_r$ của mỗi từ $r \in R$. Nhóm của bó đường tròn là $F(S)$ (@prop:svk-wedge), và $[\varphi_r]$ là dạng rút gọn của $r$. Theo @thm:svk-attach-cell cho nhiều đĩa, với các đường hằng $h_r$, ta có $\pi_1(X_G) \cong F(S) / \langle\langle R \rangle\rangle = G$.
:::

::: example ex:svk-cyclic (Một nhóm cyclic)
Dán một đĩa vào đường tròn dọc theo vòng $z \mapsto z^n$, vòng của từ $a^n$. Kết quả có nhóm $\langle a \mid a^n \rangle \cong \mathbb{Z}/n$. Với $n = 1$, nó là đĩa, và với $n = 2$, nó là mặt phẳng xạ ảnh, như trong G1. @exr:svk-pseudo-projective xét $n \ge 3$.
:::

Chứng minh của @thm:svk-every-group tạo không gian từ một phép trình bày. Các phép trình bày khác nhau của một nhóm cho các không gian khác nhau. Chẳng hạn, $\langle a \mid \varnothing \rangle$ và $\langle a, b \mid b \rangle$ đều trình bày $\mathbb{Z}$, và chúng cho đường tròn và đường tròn có một đĩa dán trên một đường tròn thứ hai, hai không gian có cùng kiểu đồng luân. Việc hai phép trình bày hữu hạn có cho cùng một nhóm hay không có thể không quyết định được, điều mà A3 gặp trong @sec:pres-word-problem.

::: check chk:svk-cells
1. Hãy tìm nhóm của không gian tạo từ bó hai đường tròn bằng cách dán một đĩa dọc theo vòng của $a^2 b^3$, và abel hóa của nó.
2. Mặt cầu $S^2$, xem như một điểm được dán một đĩa dọc theo vòng hằng, nhận nhóm nào từ @thm:svk-attach-cell?
3. Cho $Y = S^1 \cup_\varphi D^3$ với một ánh xạ $\varphi \colon S^2 \to S^1$ nào đó. $\pi_1(Y)$ là gì?
:::

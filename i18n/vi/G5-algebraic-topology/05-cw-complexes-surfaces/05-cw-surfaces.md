---
title: "Các mặt từ đa giác"
source: content/G5-algebraic-topology/05-cw-complexes-surfaces/05-cw-surfaces.md
source_hash: "971d97f4"
translator: agent
reviewed_by: ""
---

Mặt xuyến, mặt phẳng xạ ảnh và chai Klein là các đa giác có các cạnh được dán với nhau. Chương 3 đã tìm ra các nhóm của chúng từ các từ của chúng. Mục này cho thấy mỗi từ cho một mặt đóng có một cấu trúc ô hữu hạn. Nó giới thiệu tổng liên thông, phép toán trở thành phép ghép nối các từ, và chứng minh hai quan hệ giữa các mặt.

## Các mặt đóng

Một đa tạp tôpô (@def:ury-manifold) là Hausdorff và đếm được thứ hai, và mỗi điểm có một lân cận đồng phôi với một tập mở của $\mathbb{R}^n$. Một **đa tạp đóng** là một đa tạp tôpô compact. Một *mặt đóng* là một đa tạp đóng liên thông có số chiều $2$. Các mặt cầu $S^n$ và mặt xuyến là các đa tạp đóng. Mặt phẳng $\mathbb{R}^2$ là một mặt, nhưng nó không compact. Đĩa đóng $D^2$ compact, nhưng nó không phải là một đa tạp. Một điểm $x$ của $S^1$ không có lân cận nào trong $D^2$ đồng phôi với một tập mở của $\mathbb{R}^2$. Lý do là một lân cận nhỏ của $x$ trong $D^2$ vẫn co rút được khi ta bỏ đi $x$, trong khi một đĩa trong $\mathbb{R}^2$ bỏ đi tâm có nhóm $\mathbb{Z}$.

Không gian xạ ảnh thực $\mathbb{R}P^n$ là một đa tạp đóng. Nó compact và Hausdorff theo @sec:cw-complexes. Một bản đồ gần $[x]$ là ảnh của một chỏm mở nhỏ quanh $x$ trong $S^n$, mà ánh xạ thương gửi đồng phôi lên một tập mở. Mỗi chỏm đồng phôi với một quả cầu mở, và hữu hạn chỏm phủ $S^n$, nên $\mathbb{R}P^n$ đếm được thứ hai.

## Các từ của đa giác

Một *đa giác* có $k \ge 2$ cạnh là đĩa đóng $D^2$ với $k$ điểm được đánh dấu trên đường tròn biên của nó. Chúng là các đỉnh của nó, và chúng cắt đường tròn thành $k$ cung, là các cạnh của nó. Với $k \ge 3$, phép chiếu xuyên tâm biến nó thành một đa giác lồi của mặt phẳng, và với $k = 2$ nó là một đĩa có hai cạnh. Một từ gán nhãn cho các cạnh theo thứ tự đọc, ngược chiều kim đồng hồ từ một đỉnh được đánh dấu, như trong @sec:svk-surfaces.

::: definition def:cw-polygon-word (Từ của một đa giác)
Một **từ của một đa giác** là một từ $w = x_1^{\varepsilon_1} \cdots x_k^{\varepsilon_k}$ với $k \ge 2$ và $\varepsilon_i = \pm 1$, trong đó mỗi chữ cái xuất hiện đúng hai lần. Tổng quát hơn, một *họ các từ* là một danh sách hữu hạn các từ như vậy, mỗi từ có độ dài ít nhất $2$, trong đó mỗi chữ cái xuất hiện đúng hai lần tính trên tất cả các từ. *Mặt* $X_w$ của $w$ là đa giác có $k$ cạnh được gán nhãn bởi $w$, với các cạnh của mỗi chữ cái được dán sao cho các mũi tên của chúng khớp nhau. Với một họ, lấy một đa giác cho mỗi từ và dán theo cùng cách đó.
:::

::: lean def:cw-polygon-word
:::

Ta dán hai cạnh bằng ánh xạ tuyến tính theo góc. Một cặp cạnh có cùng chữ cái có hai kiểu có thể xảy ra. Cặp đó *bị xoắn* nếu chữ cái xuất hiện hai lần với cùng số mũ, như $x \ldots x$, và *không bị xoắn* nếu nó xuất hiện dưới dạng $x \ldots x^{-1}$. Một từ là *định hướng được* nếu mọi cặp của nó đều không bị xoắn. Trong hình vuông $a b a^{-1} b^{-1}$ của mặt xuyến, cả hai cặp đều không bị xoắn. Trong hình vuông $a b a b^{-1}$, cặp $a$ bị xoắn, và trong $a b a b$ cả hai cặp đều bị xoắn.

Hai từ cho cùng một mặt trong ba trường hợp tầm thường. Một phép dịch vòng của $w$ chỉ thay đổi đỉnh được đánh dấu. Từ nghịch đảo $w^{-1}$ là cùng đa giác đó đọc theo chiều kim đồng hồ, nên nó là đa giác bị lật ngược. Việc đổi tên các chữ cái, hoặc đổi chỗ $x$ và $x^{-1}$ cho một chữ cái, chỉ thay đổi các nhãn.

Phép dán chia các đỉnh của các đa giác thành các lớp. Mỗi chữ cái dán hai điểm đầu của các cạnh của nó với nhau và hai điểm cuối với nhau. Cho $V$ là số lớp, $E$ là số chữ cái và $F$ là số từ. Số $\chi(w) = V - E + F$ là *đặc trưng Euler* của họ. Hình vuông của mặt xuyến $a b a^{-1} b^{-1}$ có một lớp đỉnh, nên $\chi = 1 - 2 + 1 = 0$. Đĩa $a a$ của $\mathbb{R}P^2$ có $\chi = 1 - 1 + 1 = 1$. Hình vuông $a b a b$ của $\mathbb{R}P^2$ có hai lớp (@sec:svk-surfaces), nên lại có $\chi = 2 - 2 + 1 = 1$.

::: proposition prop:cw-word-surface (Mặt của một từ) {lean="none: phát biểu dùng mặt của một từ, mà thư viện này chưa định nghĩa"}
Cho $W$ là một họ các từ. Khi đó $X_W$ là một không gian Hausdorff compact, và nó là một phức CW hữu hạn với $V$ ô $0$ chiều, $E$ ô $1$ chiều và $F$ ô $2$ chiều. Mỗi điểm của $X_W$ có một lân cận mở đồng phôi với một đĩa mở. Vậy $X_W$ là một đa tạp đóng có số chiều $2$, và là một mặt đóng nếu $W$ có một từ.
:::

::: proof
Dựng một phức CW $Y$. Các ô $0$ chiều của nó là các lớp đỉnh, và các ô $1$ chiều của nó là các chữ cái. Ô $1$ chiều $x$ chạy từ lớp của các điểm đầu của các cạnh $x$ tới lớp của các điểm cuối của chúng. Dán một ô $2$ chiều cho mỗi từ, dọc theo vòng chạy qua các cạnh của từ đó theo thứ tự. Các ánh xạ đặc trưng của các ô $2$ chiều, mỗi ánh xạ cho một đa giác, tạo thành một ánh xạ từ hợp rời của các đa giác lên $Y$. Ánh xạ này liên tục, và nó dán đúng những điểm mà phép dán các cạnh dán. Hợp rời compact, và $Y$ là Hausdorff theo @prop:cw-finite-hausdorff. Vậy $X_W \cong Y$, như trong chứng minh của @lem:cw-recognize.

Bây giờ ta tìm các bản đồ. Một điểm bên trong một đa giác nằm trong một ô mở $2$ chiều, là một đĩa mở và mở trong $X_W$ theo @lem:cw-attach. Một điểm bên trong một cạnh nằm trên đúng hai cạnh của các đa giác. Hai nửa đĩa đóng nhỏ quanh nó, mỗi nửa nằm trong một đa giác, được dán dọc theo các đường kính của chúng thành một đĩa đóng. Hợp của hai nửa đĩa mở và đường kính mở là một đĩa mở, và nghịch ảnh của nó trong các đa giác là mở.

Tại một lớp đỉnh, xét các góc của các đa giác thuộc lớp đó. Mỗi góc nằm trên hai đầu cạnh, và mỗi đầu cạnh được dán với đúng một đầu cạnh khác, tại một góc của cùng lớp. Vậy các góc tạo thành một đồ thị trong đó mỗi góc có hai góc kề, và lớp đó liên thông trong đồ thị này. Do đó các góc $c_1, \ldots, c_m$ tạo thành một chu trình, và cạnh rời $c_j$ ở một phía được dán với cạnh đi tới $c_{j+1}$, với $c_{m+1} = c_1$. Lấy một hình quạt nhỏ $S_j$ của đa giác tại $c_j$, giới hạn bởi hai đoạn cạnh có độ dài $\varepsilon$ và một cung. Gửi $S_j$ lên hình quạt có góc $2 \pi / m$ nằm giữa các góc $2 \pi (j-1)/m$ và $2 \pi j/m$ của đĩa phẳng bán kính $\varepsilon$, tuyến tính theo góc và theo bán kính. Các ánh xạ này khớp nhau trên các đoạn được dán, nên chúng cho một song ánh liên tục từ các hình quạt đã dán lên đĩa đóng. Đây là một phép đồng phôi (@thm:tcpt-homeomorphism), và phần trong của các hình quạt đã dán là một lân cận mở của đỉnh.

$X_W$ compact, nên hữu hạn lân cận như vậy phủ nó. Mỗi lân cận đếm được thứ hai, nên hợp hữu hạn của chúng đếm được thứ hai, và $X_W$ là một đa tạp. Nếu $W$ là một từ, $X_W$ là ảnh của một đĩa, nên nó liên thông.
:::

Chứng minh cho thấy các góc gặp nhau tại một đỉnh như thế nào. Trong hình vuông của mặt xuyến, cả bốn góc gặp nhau tại đỉnh duy nhất, và chúng lấp đầy góc $2 \pi$ quanh đỉnh đó, với bốn góc vuông. Trong đĩa $a a^{-1}$ có hai lớp, mỗi lớp có một góc. Tại mỗi lớp, hai cạnh tại góc được dán với nhau, và góc khép lại thành một hình nón, là một đĩa. Vậy $X_{a a^{-1}}$ là một mặt đóng với $\chi = 2 - 1 + 1 = 2$. Nó là mặt cầu: gập đĩa dọc theo đường kính nối hai đỉnh của nó, rồi khép nó lại như một cái túi rút. @exr:cw-sphere-word yêu cầu một công thức.

Các mặt chuẩn của Chương 3 giờ đã có các từ, được vẽ trong @fig:cw-surface-list ở mục tiếp theo.

1. Mặt cầu $S^2$ là $X_{a a^{-1}}$, với $\chi = 2$.
2. Mặt xuyến $T^2$ là $X_{a b a^{-1} b^{-1}}$, với $\chi = 0$.
3. Mặt $M_g$ có giống $g \ge 1$ là $X_w$ với $w = a_1 b_1 a_1^{-1} b_1^{-1} \cdots a_g b_g a_g^{-1} b_g^{-1}$, với $V = 1$, $E = 2g$ và $\chi = 2 - 2g$. Nó định hướng được.
4. Mặt $N_h$ với $h \ge 1$ là $X_w$ với $w = a_1 a_1 \cdots a_h a_h$, với $V = 1$, $E = h$ và $\chi = 2 - h$. Nó không định hướng được. Mặt $N_1$ là $\mathbb{R}P^2$.
5. **Chai Klein** $K$ là mặt của hình vuông $a b a b^{-1}$, với $V = 1$, $E = 2$ và $\chi = 0$. Nó không định hướng được.

## Cắt và dán

Mặt của một từ không thay đổi khi ta cắt đa giác của nó dọc theo một đường chéo và dán các mảnh dọc theo một cặp cạnh khác. Hai phép toán này là các công cụ của sự phân loại.

::: lemma lem:cw-cut-paste (Cắt và dán) {lean="none: phát biểu dùng mặt của một từ, mà thư viện này chưa định nghĩa"}
Cho $W$ là một họ các từ, và cho $A$, $B$, $X$, $Y$ là các từ con.

1. Dán: nếu $W$ chứa hai từ $u X$ và $u^{-1} Y$ với một chữ cái $u$, thì việc thay chúng bởi một từ $X Y$ cho một họ $W'$ với $X_{W'} \cong X_W$.
2. Cắt: nếu $W$ chứa một từ $A B$ với $A$ và $B$ khác rỗng, thì việc thay nó bởi hai từ $A c^{-1}$ và $c B$, với một chữ cái mới $c$, cho một họ $W'$ với $X_{W'} \cong X_W$.
3. Mỗi từ của $W$ có thể được thay bởi một phép dịch vòng của nó hoặc bởi nghịch đảo của nó, và các chữ cái có thể được đổi tên hoặc lấy nghịch đảo.
:::

::: proof
Phần 3 đã được chứng tỏ ở trên. Với phần 1, đọc đa giác $u X$ với $u$ từ một đỉnh $p$ tới một đỉnh $q$, sao cho $X$ chạy từ $q$ trở về $p$. Trong đa giác $u^{-1} Y$, mũi tên của $u$ cũng chạy từ $p$ tới $q$. Vậy cạnh đó được đọc từ $q$ tới $p$, và $Y$ chạy từ $p$ trở về $q$. Dán hai đa giác dọc theo các cạnh $u$ của chúng. Hai đĩa gặp nhau theo một cung, nên hợp của chúng là một đĩa, một đa giác có biên đọc là $X$ từ $q$ tới $p$ rồi $Y$ từ $p$ tới $q$. Cả $X_W$ và $X_{W'}$ giờ đều là thương của cùng một hợp rời các đa giác, theo cùng một phép dán. Hai ánh xạ thương liên tiếp cho một ánh xạ thương, nên hai không gian đồng phôi.

Phần 2 là phần 1 đọc ngược lại. Cho $A$ chạy từ đỉnh $u$ tới đỉnh $v$ của đa giác. Cắt nó dọc theo một cung $c$ bên trong đĩa từ $u$ tới $v$. Mảnh ở phía $A$ có biên là $A$ tiếp theo là $c$ đọc ngược, tức là $A c^{-1}$. Mảnh kia có biên $c B$. Dán chúng dọc theo $c$ cho lại $A B$ theo phần 1, sai khác một phép dịch vòng.
:::

Trong phần 1, chữ cái $u$ phải xuất hiện một lần với mỗi số mũ. Nếu cả hai từ đều chứa $u$ với cùng số mũ, trước hết hãy thay một trong hai từ bởi nghịch đảo của nó, theo phần 3. Mỗi bước giữ nguyên $\chi$: phép dán bỏ đi một chữ cái và một từ và giữ nguyên các lớp đỉnh, còn phép cắt thêm vào mỗi thứ một.

Ứng dụng đầu tiên của bổ đề đưa một cặp bị xoắn lại gần nhau.

::: lemma lem:cw-twisted (Đưa một cặp bị xoắn lại gần nhau) {lean="none: phát biểu dùng mặt của một từ, mà thư viện này chưa định nghĩa"}
Với một chữ cái $x$ và các từ con $A$ và $B$, cùng một chữ cái mới $y$,
$$ X_{x A x B} \cong X_{y y A B^{-1}} . $$
:::

::: proof
Đọc đa giác $x A x B$ với các đỉnh $p_0, p_1, p_2, p_3$ ở các đầu của bốn phần của nó, sao cho $x$ thứ nhất chạy từ $p_0$ tới $p_1$ và cạnh thứ hai từ $p_2$ tới $p_3$. Cắt dọc theo một cung $y$ từ $p_1$ tới $p_3$. Theo phần 2 của @lem:cw-cut-paste, sau một phép dịch vòng, các mảnh là $A x y^{-1}$ và $y B x$. Cả hai đều chứa $x$ với số mũ $+1$. Thay mảnh thứ hai bởi nghịch đảo của nó, $x^{-1} B^{-1} y^{-1}$. Bây giờ dán dọc theo $x$: các từ $x \, y^{-1} A$ và $x^{-1} \, B^{-1} y^{-1}$ cho $y^{-1} A B^{-1} y^{-1}$. Một phép dịch vòng cho $y^{-1} y^{-1} A B^{-1}$, và đổi tên $y^{-1}$ thành $y$ cho khẳng định.
:::

@fig:cw-normal-form cho thấy bước này trên một lục giác. Chẳng hạn, chai Klein $a b a b^{-1}$ có cặp bị xoắn $a$ với $A = b$ và $B = b^{-1}$. Bổ đề cho $K \cong X_{y y b b}$, nên $K \cong N_2$, như Chương 3 đã báo trước.

::: figure fig:cw-normal-form {fig=g5-cw-normal-form width=0.95}
Bước của @lem:cw-twisted trên lục giác $x a b x b a$, với $A = a b$ và $B = b a$. (a) Vết cắt dọc theo cung $y$. (b) Hai mảnh $a b x y^{-1}$ và $y b a x$, với mảnh thứ hai bị lật ngược, sao cho một đa giác đọc $x$ theo chiều xuôi và đa giác kia đọc nó theo chiều ngược. (c) Các mảnh được dán dọc theo $x$: lục giác $y y a b a^{-1} b^{-1}$.
:::

## Tổng liên thông

::: definition def:cw-connected-sum (Tổng liên thông) {lean="none: Mathlib không có tổng liên thông của các mặt"}
Cho $S_1$ và $S_2$ là các mặt đóng. Chọn một đĩa đóng $D_i \subseteq S_i$ nằm trong miền của một bản đồ và là một đĩa đóng trong đó. **Tổng liên thông** $S_1 \# S_2$ là hợp của $S_1 \setminus \operatorname{int} D_1$ và $S_2 \setminus \operatorname{int} D_2$, với các đường tròn biên của $D_1$ và $D_2$ được dán bởi một phép đồng phôi.
:::

Ta phát biểu mà không chứng minh rằng, sai khác một phép đồng phôi, $S_1 \# S_2$ không phụ thuộc vào cách chọn các đĩa hay phép đồng phôi [@massey1991, Chapter 1]. Chứng minh cần sự kiện rằng hai đĩa trong một mặt liên thông có thể được đưa cái này lên cái kia bởi một phép đồng phôi. Phép toán này giao hoán và kết hợp, và $S \# S^2 \cong S$. Thật vậy, $S^2$ bỏ đi một đĩa mở là một đĩa đóng $D$, và phép đồng phôi dán $h \colon \partial D \to \partial D_1$ mở rộng thành phép đồng phôi $t x \mapsto t h(x)$ từ $D$ lên $D_1$, theo tọa độ cực.

::: proposition prop:cw-sum-words (Tổng liên thông của hai từ) {lean="none: phát biểu dùng mặt của một từ, mà thư viện này chưa định nghĩa"}
Cho $w_1$ và $w_2$ là các từ của đa giác không có chữ cái chung. Khi đó $X_{w_1} \# X_{w_2} \cong X_{w_1 w_2}$.
:::

::: proof
Cho $u$ là đỉnh đầu tiên của đa giác $P_1$ của $w_1$. Bên trong hình quạt nhỏ tại góc $u$, vẽ một vòng $x$ bắt đầu và kết thúc tại $u$, một hình giọt nước. Nó bao một đĩa đóng $D_1$ chỉ gặp biên của $P_1$ tại $u$. Trong $X_{w_1}$, đĩa $D_1$ nằm trong bản đồ của lớp đỉnh của $u$ từ @prop:cw-word-surface, nên ta có thể dùng nó trong @def:cw-connected-sum. Cắt bỏ $D_1$ khỏi $P_1$ để lại một đa giác có thêm một cạnh, là vòng $x$, được đọc ở cuối. Vậy $X_{w_1} \setminus \operatorname{int} D_1$ là đa giác $w_1 x$ với mọi cạnh được dán trừ $x$. Tương tự, $X_{w_2} \setminus \operatorname{int} D_2$ là đa giác $x^{-1} w_2$ với cạnh $x^{-1}$ để tự do, trong đó hình giọt nước được đọc theo chiều kia. Tổng liên thông dán hai cạnh tự do, chính là phép dán của phần 1 của @lem:cw-cut-paste, áp dụng cho $w_1 x$ và $x^{-1} w_2$. Nó cho $w_1 w_2$.
:::

@fig:cw-connected-sum áp dụng mệnh đề cho hai mặt xuyến. Bát giác là từ của $M_2$, nên $T^2 \# T^2 \cong M_2$. Bằng quy nạp, $M_g$ là tổng liên thông của $g$ mặt xuyến, và $N_h$ là tổng liên thông của $h$ bản sao của $\mathbb{R}P^2$. Mặt phẳng xạ ảnh bỏ đi một đĩa được gọi là một *mũ chéo*, nên $N_h$ là mặt cầu với $h$ mũ chéo.

::: figure fig:cw-connected-sum {fig=g5-cw-connected-sum width=0.95}
Tổng liên thông của hai mặt xuyến. (a) Hai hình vuông $a b a^{-1} b^{-1}$ và $c d c^{-1} d^{-1}$, mỗi hình có một vòng hình giọt nước $x$ tại một góc. (b) Sau khi các đĩa bên trong các vòng được cắt bỏ và các vòng được dán với nhau, ta được bát giác $a b a^{-1} b^{-1} c d c^{-1} d^{-1}$. (c) Mặt $M_2$ với hai quai.
:::

## Hai quan hệ

::: proposition prop:cw-klein-rp2 (Chai Klein từ hai mặt phẳng xạ ảnh) {lean="none: phát biểu dùng tổng liên thông, mà Mathlib không có"}
Chai Klein là tổng liên thông của hai mặt phẳng xạ ảnh: $K \cong \mathbb{R}P^2 \# \mathbb{R}P^2$.
:::

::: proof
Trước hết ta chứng tỏ rằng $\mathbb{R}P^2$ bỏ đi một đĩa mở là một dải Möbius, trong mô hình $[0, 1] \times [-1, 1]$ với $(0, s)$ được dán với $(1, -s)$ của @ex:htpy-mobius. Dùng $\mathbb{R}P^2 = S^2 / \{ \pm 1 \}$. Hai chỏm của $S^2$ nơi $|z| > \frac12$ với tọa độ thứ ba $z$ được đổi chỗ cho nhau bởi $x \mapsto -x$, nên chúng cho một đĩa mở trong $\mathbb{R}P^2$. Bao đóng của nó, ảnh của một chỏm đóng, là một đĩa đóng trong một bản đồ. Phần còn lại là ảnh của dải $|z| \le \frac12$. Trong các tọa độ $(\theta, z)$, với $\theta$ là góc quanh trục $z$, ánh xạ $-1$ gửi $(\theta, z)$ tới $(\theta + \pi, -z)$. Vậy mỗi quỹ đạo trong dải có một điểm với $0 \le \theta \le \pi$, và chỉ các điểm với $\theta = 0$ và $\theta = \pi$ được dán, theo $(0, z) \sim (\pi, -z)$. Ánh xạ $(\theta, z) \mapsto (\theta / \pi, 2 z)$ từ nửa dải $0 \le \theta \le \pi$ lên mô hình dán cùng các cặp đó. Vậy ảnh của dải trong $\mathbb{R}P^2$ và dải Möbius đều đồng phôi với cùng một thương của nửa dải compact, theo @thm:tcpt-homeomorphism, như trong chứng minh của @lem:cw-recognize.

Bây giờ cắt hình vuông $a b a b^{-1}$ của $K$ dọc theo các đường thẳng đứng $x = \frac14$ và $x = \frac34$, như trong @fig:cw-klein-cut. Các cạnh $b$ dán $(0, y)$ với $(1, y)$, và các cạnh $a$ dán $(x, 0)$ với $(1 - x, 1)$. Dải giữa $\frac14 \le x \le \frac34$ chỉ có phép dán $(x, 0) \sim (1 - x, 1)$, phép dán đảo ngược khoảng $[\frac14, \frac34]$. Vậy nó là một dải Möbius. Hai dải ngoài được dán dọc theo $b$ thành một dải, với tọa độ $t = x$ khi $x \le \frac14$ và $t = x - 1$ khi $x \ge \frac34$. Khi đó $t$ chạy trên $[-\frac14, \frac14]$, và phép dán dọc theo $a$ trở thành $(t, 0) \sim (-t, 1)$. Vậy nó cũng là một dải Möbius. Do đó $K$ là hai dải Möbius được dán dọc theo các đường tròn biên của chúng bởi một phép đồng phôi. Theo phần đầu, đây là một tổng liên thông của hai bản sao của $\mathbb{R}P^2$.
:::

::: figure fig:cw-klein-cut {fig=g5-cw-klein-cut width=0.9}
Chai Klein dưới dạng hai dải Möbius. (a) Hình vuông $a b a b^{-1}$ với các đường thẳng $x = \frac14$ và $x = \frac34$. (b) Dải giữa, với hai đầu được dán sau nửa vòng xoay. (c) Hai dải ngoài, nối dọc theo $b$ thành một dải có hai đầu được dán sau nửa vòng xoay.
:::

@fig:cw-klein-cut cho thấy vết cắt. Mệnh đề cũng suy ra từ các từ: $\mathbb{R}P^2 \# \mathbb{R}P^2 \cong X_{a a b b}$ theo @prop:cw-sum-words, và $X_{a a b b} \cong K$ theo @lem:cw-twisted. @exr:cw-klein-diagonal cho một chứng minh thứ ba, với một vết cắt theo đường chéo.

::: proposition prop:cw-three-crosscaps (Một quai và một mũ chéo) {lean="none: phát biểu dùng tổng liên thông, mà Mathlib không có"}
$T^2 \# \mathbb{R}P^2 \cong \mathbb{R}P^2 \# \mathbb{R}P^2 \# \mathbb{R}P^2$.
:::

::: proof
Theo @prop:cw-sum-words, hai vế là mặt của $a b a^{-1} b^{-1} c c$ và của $x x y y z z$. Đọc @lem:cw-twisted theo chiều ngược, với $y = c$, $A = a b$ và $B = b a$: lục giác $c c a b a^{-1} b^{-1}$ trở thành $c a b c b a$. Trong từ này cả ba cặp đều bị xoắn. Áp dụng @lem:cw-twisted ba lần, mỗi lần sau một phép dịch vòng:
$$ a b c b a c \ \to \ z z \, b c b \, c^{-1} , \qquad b c^{-1} z z \, b c \ \to \ y y \, c^{-1} z z \, c^{-1} , \qquad c^{-1} z z \, c^{-1} y y \ \to \ x x \, z z \, y^{-1} y^{-1} . $$
Bước thứ nhất dùng cặp $a$ với $A = b c b$ và $B = c$. Bước thứ hai dùng cặp $b$ với $A = c^{-1} z z$ và $B = c$. Bước thứ ba dùng cặp $c^{-1}$ với $A = z z$ và $B = y y$. Đổi tên $y^{-1}$ thành $y$ cho $x x z z y y$, là $N_3$ sau một lần đổi tên nữa.
:::

@fig:cw-crosscaps cho thấy năm lục giác. Vậy một quai cùng với một mũ chéo là ba mũ chéo. Đây là lý do danh sách các mặt không có kiểu hỗn hợp. Mỗi bước giữ nguyên $\chi$: mọi lục giác đều có một lớp đỉnh và ba chữ cái, nên $\chi = 1 - 3 + 1 = -1$.

::: figure fig:cw-crosscaps {fig=g5-cw-crosscaps width=1}
Từ một quai và một mũ chéo tới ba mũ chéo. Mỗi lục giác là mặt của từ ở bên dưới nó, và mỗi mũi tên là một bước của @lem:cw-twisted. (a) Từ $c c a b a^{-1} b^{-1}$ của $T^2 \# \mathbb{R}P^2$. (b) Từ $c a b c b a$. (c) $z z b c b c^{-1}$. (d) $y y c^{-1} z z c^{-1}$. (e) $x x z z y^{-1} y^{-1}$, ba mũ chéo.
:::

::: check chk:cw-surfaces
1. Hãy tìm $V$ và $\chi$ cho các từ $a b c a^{-1} b^{-1} c^{-1}$ và $a b c a b c$. Từ nào trong số đó định hướng được?
2. Hãy áp dụng @lem:cw-twisted cho $a b a b$, với $x = a$. Bạn được từ nào, và vì sao nó là mặt $\mathbb{R}P^2$?
3. Từ của $T^2 \# T^2 \# \mathbb{R}P^2$ là gì, và đặc trưng Euler của nó bằng bao nhiêu?
:::

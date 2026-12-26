---
title: "Phân loại các mặt"
source: content/G5-algebraic-topology/05-cw-complexes-surfaces/06-cw-classification.md
source_hash: "d374b321"
translator: agent
reviewed_by: ""
---

Mục này chứng minh rằng mỗi mặt đóng là một mặt cầu, một tổng liên thông của các mặt xuyến hoặc một tổng liên thông của các mặt phẳng xạ ảnh, và không có hai mặt nào trong số này đồng phôi với nhau. Chứng minh có ba phần. Định lý Radó, mà ta phát biểu không chứng minh, cắt mặt thành các tam giác. Các tam giác được dán thành một đa giác. Sau đó phép cắt và dán đưa từ của đa giác về một dạng chuẩn tắc.

## Các phép tam giác phân

::: theorem thm:cw-rado (Định lý Radó) {lean="none: chứng minh cần định lý Schoenflies, mà Mathlib không có"}
Mỗi mặt đóng $S$ đồng phôi với mặt $X_W$ của một họ $W$ các từ có độ dài $3$.
:::

Họ $W$ là một *phép tam giác phân* của $S$: mặt được cắt thành hữu hạn tam giác, và mỗi cạnh của một tam giác được dán với đúng một cạnh khác. Radó chứng minh định lý này năm 1925 [@rado1925]. Chứng minh dài, và nó dựa trên định lý Schoenflies: một đường cong đóng đơn trong mặt phẳng bao một đĩa đóng. Moise cho một chứng minh đầy đủ [@moise1977], và Thomassen cho một chứng minh ngắn hơn bằng lý thuyết đồ thị [@thomassen1992]. Mọi mặt trong tập này đều đi kèm các từ tường minh, nên với chúng ta không bao giờ cần đến định lý này.

Hình vuông $a b a^{-1} b^{-1}$ cắt dọc theo một đường chéo đã là một họ gồm hai tam giác, với một đỉnh. Các phép tam giác phân của Radó chặt hơn: hai cạnh khác nhau có các cặp đầu mút khác nhau, và hai tam giác khác nhau có các tập đỉnh khác nhau. @fig:cw-triangulation cho thấy một phép tam giác phân như vậy của mặt xuyến chỉ với $7$ đỉnh. Nó có $V - E + F = 7 - 21 + 14 = 0$, giá trị của hình vuông mặt xuyến. Mỗi cặp trong $\binom{7}{2} = 21$ cặp đỉnh là một cạnh. Thực ra không có phép tam giác phân ngặt nào của mặt xuyến có ít đỉnh hơn. Với $\chi = 0$, mà @cor:cw-distinct-surfaces biến thành một bất biến, và $3F = 2E$, ta được $E = 3V$, và $E \le \binom{V}{2}$ buộc $V \ge 7$.

::: figure fig:cw-triangulation {fig=g5-cw-triangulation width=0.6}
Một phép tam giác phân của mặt xuyến với $7$ đỉnh, $21$ cạnh và $14$ tam giác, vẽ trên hình vuông $a b a^{-1} b^{-1}$. Các đỉnh là $0, 1, \ldots, 6$, và các tam giác là $\{ i, i + 1, i + 3 \}$ và $\{ i, i + 2, i + 3 \}$ với $i$ theo modulo $7$. Mỗi cặp đỉnh được nối bởi một cạnh.
:::

::: lemma lem:cw-one-polygon (Một đa giác) {lean="none: phát biểu dùng mặt của một từ, mà thư viện này chưa định nghĩa"}
Cho $W$ là một họ các từ có mặt $X_W$ liên thông. Khi đó phép dán cho một từ $w$ với $X_w \cong X_W$ và $\chi(w) = \chi(W)$.
:::

::: proof
Giả sử $W$ có $F \ge 2$ từ. Giả sử không có chữ cái nào xuất hiện trong hai từ khác nhau. Khi đó các đa giác của một từ tạo thành một tập mà phép dán không bao giờ nối với các đa giác khác. Vậy $X_W$ là hợp rời của hai tập đóng khác rỗng, là ảnh của hai phần, mâu thuẫn với tính liên thông. Do đó có một chữ cái $u$ xuất hiện trong hai từ. Nếu cần, thay một trong hai từ bởi nghịch đảo của nó, sao cho các từ là $u X$ và $u^{-1} Y$ sai khác một phép dịch vòng. Dán chúng theo phần 1 của @lem:cw-cut-paste. Việc này giữ nguyên $\chi$ và giảm $F$ đi một. Sau $F - 1$ bước chỉ còn một từ.
:::

## Đọc một từ

Hai số của một từ quyết định mặt của nó: đặc trưng Euler và kiểu. Bước đầu tiên là tính chúng.

::: algorithm alg:cw-word (Đọc một từ)
1. đầu vào: một từ $w$ có độ dài $k$ trong đó mỗi chữ cái xuất hiện hai lần
2. đánh số các đỉnh $v_0, \ldots, v_{k-1}$, sao cho cạnh $i$ chạy từ $v_i$ tới $v_{i+1}$, với chỉ số theo modulo $k$
3. mũi tên của cạnh $i$ bắt đầu tại $v_i$ nếu số mũ của nó là $+1$, và tại $v_{i+1}$ nếu số mũ là $-1$
4. với mỗi chữ cái có các cạnh $i$ và $j$, nối hai điểm đầu của các mũi tên với nhau và hai điểm cuối với nhau, trong một cấu trúc union-find
5. đặt $V$ là số lớp, $E = k/2$ và $\chi = V - E + 1$
6. từ là định hướng được nếu không có chữ cái nào xuất hiện hai lần với cùng số mũ
7. trả về $V$, $\chi$, kiểu, và tên: $S^2$ khi $\chi = 2$, $M_g$ với $g = (2 - \chi)/2$, hoặc $N_h$ với $h = 2 - \chi$
:::

Các hàm `Classes`, `Euler`, `Orientable` và `Classify` trong `examples/G5/surfaces/surfaces.go` làm theo thuật toán này. Các phép kiểm thử của chúng kiểm tra các từ của @sec:cw-surfaces: $a b a^{-1} b^{-1}$ là mặt xuyến với $\chi = 0$, $a b a b$ là $\mathbb{R}P^2$ với $\chi = 1$, còn $a b a b^{-1}$ và $a a b b$ là chai Klein với $\chi = 0$. Bước cuối của thuật toán, tức tên, được biện minh bởi định lý dưới đây.

## Các bước biến đổi

Chứng minh rút gọn một từ bằng bốn bước biến đổi. @lem:cw-twisted đã cho bước thứ nhất. Ba bước còn lại như sau.

::: lemma lem:cw-moves (Các bước biến đổi trên một từ) {lean="none: phát biểu dùng mặt của một từ, mà thư viện này chưa định nghĩa"}
Cho $A$, $P$, $Q$, $R$, $S$, $U$, $U_1$, $U_2$ là các từ con, và cho $c$ và $d$ là các chữ cái mới.

1. Triệt tiêu: nếu $A$ khác rỗng, thì $X_{x x^{-1} A} \cong X_A$.
2. Quai: $X_{a P b Q a^{-1} R b^{-1} S} \cong X_{c d c^{-1} d^{-1} R Q P S}$.
3. Bước biến đổi đỉnh: cho từ là $a b U$, với $a$ và $b$ là hai chữ cái khác nhau, sao cho cạnh kia của $a$ nằm trong $U$. Nếu $U = U_1 a^{-1} U_2$, thì $X_{a b U} \cong X_{b c^{-1} U_2 c U_1}$. Nếu $U = U_1 a U_2$, thì $X_{a b U} \cong X_{U_2 c U_1 c b^{-1}}$.
:::

::: proof
Với phần 1, lấy đa giác là nửa đĩa đóng phía trên $H = \{ z \in \mathbb{C} : |z| \le 1, \ \operatorname{Im} z \ge 0 \}$. Đặt $x$ trên đoạn từ $-1$ tới $0$ và $x^{-1}$ trên đoạn từ $0$ tới $1$, sao cho cả hai mũi tên đều chỉ về $0$. Việc dán cặp này đồng nhất $-s$ với $s$. Đặt các cạnh của $A$ trên nửa đường tròn. Ánh xạ $z \mapsto z^2$ gửi $H$ lên đĩa đơn vị đóng $D^2$, và nó dán đúng $-s$ với $s$. Vậy, như trong @lem:cw-recognize, $H$ với cặp đã dán là đĩa $D^2$, có đường tròn biên là nửa đường tròn với hai đầu được nối lại. Hai đầu $-1$ và $1$ cũng được dán trong $X_{x x^{-1} A}$, vì là điểm đầu của hai mũi tên. Vậy cả hai mặt đều là $D^2$ với từ biên $A$ được dán.

Với phần 2, cắt dọc theo một cung $c$ từ điểm đầu của $a$ tới điểm cuối của $a^{-1}$. Các mảnh là $a P b Q a^{-1} c^{-1}$ và $c R b^{-1} S$. Dán chúng dọc theo $b$, ta được $Q a^{-1} c^{-1} a P S c R$. Bây giờ cắt dọc theo một cung $d$ từ điểm đầu của $c^{-1}$ tới điểm cuối của $S$. Các mảnh là $c^{-1} a P S d^{-1}$ và $d c R Q a^{-1}$. Dán chúng dọc theo $a$, ta được $P S d^{-1} c^{-1} d c R Q$. Một phép dịch vòng cùng việc đổi tên $d^{-1}$ thành $c$ và $c^{-1}$ thành $d$ cho khẳng định.

Với phần 3, cắt dọc theo một cung $c$ từ điểm đầu của $a$ tới điểm cuối của $b$. Các mảnh là tam giác $a b c^{-1}$ và $c U$. Trong trường hợp thứ nhất, dán chúng dọc theo $a$: các từ $a \, b c^{-1}$ và $a^{-1} U_2 c U_1$ cho $b c^{-1} U_2 c U_1$. Trong trường hợp thứ hai, thay tam giác bởi nghịch đảo của nó $c b^{-1} a^{-1}$ và dán dọc theo $a$: các từ $a \, U_2 c U_1$ và $a^{-1} c b^{-1}$ cho $U_2 c U_1 c b^{-1}$.
:::

Các bước biến đổi giữ nguyên $\chi$, vì phép cắt và phép dán giữ nguyên nó. Một phép triệt tiêu bỏ đi một chữ cái và một lớp đỉnh, là lớp của góc giữa $x$ và $x^{-1}$. Các bước biến đổi cũng giữ nguyên kiểu. Một phép triệt tiêu bỏ đi một cặp không bị xoắn. Một bước quai thay các cặp không bị xoắn $a$ và $b$ bởi các cặp không bị xoắn $c$ và $d$, và giữ nguyên số mũ của mọi chữ cái khác. Bước biến đổi đỉnh thứ nhất thay cặp không bị xoắn $a$ bởi cặp không bị xoắn $c$. Bước thứ hai bắt đầu từ cặp bị xoắn $a$ và kết thúc với cặp bị xoắn $c$, nên từ không định hướng được cả trước lẫn sau. Bước xoắn của @lem:cw-twisted có một cặp bị xoắn ở cả hai vế.

Bước biến đổi đỉnh thay đổi các góc. Cho $v$ là đỉnh nằm giữa $a$ và $b$, thuộc lớp $C$, và cho $v'$ là đỉnh sau $b$, thuộc một lớp $C' \neq C$. Góc tại $v$ đi theo tam giác, và phép dán gộp nó với góc ở đầu kia của cạnh kia của $a$, góc này cũng thuộc $C$. Tam giác mang một góc mới tại $v'$ vào đa giác. Vậy lớp $C$ mất một góc, lớp $C'$ được thêm một góc, và các lớp khác giữ nguyên các góc của chúng.

## Dạng chuẩn tắc

::: theorem thm:cw-classification (Phân loại các mặt) {lean="none: phát biểu dùng mặt của một từ, mà thư viện này chưa định nghĩa"}
Cho $w$ là một từ của một đa giác. Khi đó $X_w$ đồng phôi với đúng một trong các mặt $S^2$, $M_g$ với $g \ge 1$, và $N_h$ với $h \ge 1$. Nếu $w$ định hướng được, nó là $S^2$ khi $\chi(w) = 2$ và là $M_g$ khi $\chi(w) = 2 - 2g$. Nếu $w$ không định hướng được, nó là $N_h$ khi $\chi(w) = 2 - h$.
:::

::: proof
Ta thay đổi $w$ bằng các bước biến đổi của @lem:cw-moves và @lem:cw-twisted. Chúng giữ nguyên mặt, kiểu và $\chi$. Vậy chỉ cần đi tới một từ trong danh sách.

Bước 1. Triệt tiêu các cặp $x x^{-1}$ kề nhau, theo vòng, chừng nào từ còn có độ dài ít nhất $4$. Nếu từ trở thành $x x^{-1}$, thì $X_w \cong S^2$, và ta dừng.

Bước 2. Cho $V \ge 2$. Một lớp đỉnh có một góc $v$ nghĩa là hai cạnh tại $v$ là $x$ và $x^{-1}$. Thật vậy, theo chứng minh của @prop:cw-word-surface, cạnh đi tới $v$ được dán với cạnh rời $v$, với $v$ ứng với $v$. Vậy theo bước 1, mỗi lớp có ít nhất hai góc. Chọn một lớp $C$ không chứa mọi đỉnh. Có một đỉnh $v$ của $C$ được theo sau bởi một đỉnh $v'$ nằm ngoài $C$. Cho $a$ và $b$ là các cạnh trước và sau $v$. Chúng là các chữ cái khác nhau: $a = b^{-1}$ sẽ cho phép một phép triệt tiêu, và $a = b$ sẽ đặt $v$ và $v'$ vào cùng một lớp. Áp dụng một bước biến đổi đỉnh. Lớp $C$ mất một góc, nên sau hữu hạn bước nó chỉ còn một góc, và một phép triệt tiêu bỏ nó đi. Nếu từ là hoặc trở thành $x x^{-1}$, thì $X_w \cong S^2$, và ta dừng, như ở bước 1. Nếu không thì $V$ giảm đi một. Lặp lại cho tới khi $V = 1$. Khi đó không thể triệt tiêu được nữa, vì phép triệt tiêu cần một lớp có một góc.

Bước 3. Cho $x$ là một cặp bị xoắn có hai cạnh không kề nhau. Áp dụng @lem:cw-twisted. Nó tạo ra khối $y y$, và mỗi khối $z z$ có từ trước nằm bên trong $A$ hoặc bên trong $B$, nên nó vẫn là một khối, có thể dưới dạng $z^{-1} z^{-1}$. Bước biến đổi giữ nguyên $\chi$ và $E$, nên $V$ vẫn bằng $1$. Lặp lại cho tới khi mọi cặp bị xoắn đều là các khối.

Bước 4. Cho $a$ là một cặp không bị xoắn không thuộc một khối $c d c^{-1} d^{-1}$ nào. Viết từ dưới dạng $a P a^{-1} Q$. Có một cặp không bị xoắn $b$ nằm ngoài các khối có một cạnh trong $P$ và một cạnh trong $Q$. Nếu không, mỗi chữ cái của $P$ có cả hai cạnh trong $P$, vì các khối không bao giờ chứa $a$. Khi đó các đỉnh từ điểm cuối của $a$ tới điểm đầu của $a^{-1}$ chỉ được dán với nhau, bởi các cạnh của $P$ và bởi cặp $a$. Vậy chúng tạo thành một lớp không chứa điểm đầu của $a$, trái với $V = 1$. Áp dụng bước quai cho $a$ và $b$. Nó tạo ra một khối $c d c^{-1} d^{-1}$, và các khối có từ trước nằm bên trong $P$, $Q$, $R$ hoặc $S$, nên chúng vẫn là các khối. Lặp lại cho tới khi mọi cặp đều nằm trong các khối.

Bước 5. Bây giờ từ là một danh sách vòng gồm các khối $x x$ và $c d c^{-1} d^{-1}$. Nếu cả hai loại đều xuất hiện, thì có một khối xoắn đứng cạnh một khối thuộc loại thứ hai. Nếu cần, thay từ bởi nghịch đảo của nó, sao cho từ là $x x a b a^{-1} b^{-1} R$ sai khác một phép dịch vòng. Bốn bước biến đổi của chứng minh của @prop:cw-three-crosscaps cho một từ có ba khối xoắn và $R$ hoặc $R^{-1}$, lại là một danh sách các khối. Vậy số khối thuộc loại thứ hai giảm đi một. Lặp lại cho tới khi chỉ còn một loại.

Bây giờ từ là một danh sách gồm $g$ khối $c d c^{-1} d^{-1}$, tức là $M_g$ sau khi đổi tên, hoặc một danh sách gồm $h$ khối $x x$, tức là $N_h$. Giá trị $\chi = 2 - 2g$ hoặc $\chi = 2 - h$ xác định $g$ hoặc $h$. Cuối cùng, không có hai mặt nào trong danh sách đồng phôi với nhau, theo @cor:svk-abelianization-distinguishes.
:::

@fig:cw-surface-list vẽ các mặt đầu tiên của danh sách.

::: figure fig:cw-surface-list {fig=g5-cw-surface-list width=1}
Các mặt của danh sách. (a) Mặt cầu $S^2$, từ $a a^{-1}$. (b) Mặt xuyến $M_1$, từ $a b a^{-1} b^{-1}$. (c) Mặt $M_2$ có giống $2$. (d) Mặt phẳng xạ ảnh $N_1$, từ $a a$, vẽ như một đĩa có các điểm biên xuyên tâm đối được dán với nhau. (e) Chai Klein $N_2$, từ $a b a b^{-1}$, vẽ như một ống đi xuyên qua chính nó, điều mà không phép nhúng nào vào $\mathbb{R}^3$ tránh được.
:::

Chứng minh là một thuật toán, được `NormalForm` trong `examples/G5/surfaces/surfaces.go` thực hiện.

::: algorithm alg:cw-normal-form (Dạng chuẩn tắc của một từ)
1. đầu vào: một từ $w$ của một đa giác
2. chừng nào còn một cặp $x x^{-1}$ kề nhau và độ dài ít nhất $4$, triệt tiêu nó
3. nếu độ dài là $2$ và từ là $x x^{-1}$, trả về $S^2$
4. chừng nào $V \ge 2$, áp dụng một bước biến đổi đỉnh cho một góc của một lớp có ít góc nhất, rồi lại triệt tiêu
5. chừng nào còn một cặp bị xoắn không phải là một khối, áp dụng bước xoắn
6. chừng nào còn một cặp không bị xoắn không nằm trong một khối, áp dụng bước quai với một cặp tách nó
7. chừng nào còn một khối xoắn đứng cạnh một khối quai, thay chúng bởi ba khối xoắn
8. trả về từ, sau khi đổi tên thành $a_1 b_1 a_1^{-1} b_1^{-1} \cdots$ hoặc thành $a_1 a_1 a_2 a_2 \cdots$
:::

Các phép kiểm thử chạy thuật toán trên cả $1680$ từ có $4$ cặp mà các chữ cái xuất hiện lần đầu theo thứ tự bảng chữ cái với số mũ $+1$. Chúng kiểm tra rằng mỗi kết quả có dạng chuẩn tắc, và mỗi bước giữ nguyên tên của @alg:cw-word. Chẳng hạn, lục giác $a b c b a c$ là $N_3$. Trong đó cả ba cặp đều bị xoắn, và bước 5 biến nó thành $x x y y z z$.

Mỗi bước làm giảm một độ đo. Các bước biến đổi đỉnh làm giảm số góc trong lớp được chọn, các bước xoắn và bước quai làm tăng số khối, và bước 7 làm giảm số khối quai. Vậy thuật toán dừng.

## Các mặt khác nhau

Cùng với định lý Radó, @thm:cw-classification cho **định lý phân loại mặt**, tức @cor:cw-distinct-surfaces dưới đây. Nó biến kiểu và đặc trưng Euler thành các tính chất của mặt, chứ không phải của từ.

::: proposition prop:cw-surface-groups (Các nhóm của các mặt) {lean="none: phát biểu dùng mặt của một từ, mà thư viện này chưa định nghĩa"}
Cho $w$ là một từ của một đa giác. Nhóm $\pi_1(X_w)$ có một phép trình bày với $2 - \chi(w)$ phần tử sinh và một quan hệ. Abel hóa của nó là $\mathbb{Z}^{2 - \chi(w)}$ nếu $w$ định hướng được, và là $\mathbb{Z}^{1 - \chi(w)} \oplus \mathbb{Z}/2$ nếu không.
:::

::: proof
Theo @prop:cw-word-surface, $X_w$ là một phức CW với $V$ đỉnh, $E$ cạnh và một ô $2$ chiều. Một cây tối đại của khung $1$ chiều có $V - 1$ cạnh. Vậy @prop:cw-presentation cho $E - V + 1 = 2 - \chi(w)$ phần tử sinh và một quan hệ. Với abel hóa, @thm:cw-classification đồng nhất $X_w$ với $S^2$, $M_g$ hoặc $N_h$. Theo @cor:svk-abelianization-distinguishes, các abel hóa là $0$, $\mathbb{Z}^{2g}$ và $\mathbb{Z}^{h-1} \oplus \mathbb{Z}/2$. Với $\chi = 2$, $2 - 2g$ và $2 - h$, đây chính là các nhóm đã phát biểu.
:::

::: corollary cor:cw-distinct-surfaces (Các mặt đóng được xác định bởi hai bất biến) {lean="none: chứng minh cần phân loại các mặt, mà thư viện này chưa phát biểu"}
Mỗi mặt đóng $S$ đồng phôi với đúng một trong các mặt $S^2$, $M_g$ và $N_h$. Với hai mặt đóng $S$ và $S'$, các điều sau là tương đương.

1. $S$ và $S'$ đồng phôi.
2. $S$ và $S'$ có cùng kiểu đồng luân.
3. $\pi_1(S)$ và $\pi_1(S')$ có các abel hóa đẳng cấu.
4. Các từ của $S$ và $S'$ có cùng kiểu và cùng đặc trưng Euler.
:::

::: proof
Theo @thm:cw-rado và @lem:cw-one-polygon, $S$ đồng phôi với $X_w$ với một từ $w$ nào đó, và @thm:cw-classification đặt nó vào danh sách. Các không gian đồng phôi có cùng kiểu đồng luân, nên 1 suy ra 2, và 2 suy ra 3 theo @thm:fgrp-homotopy-invariance. Theo @prop:cw-surface-groups, abel hóa cho biết kiểu, từ phần xoắn, và cho biết $\chi$, từ hạng. Vậy 3 suy ra 4. Theo @thm:cw-classification, kiểu và $\chi$ cho tên trong danh sách, nên 4 suy ra 1.
:::

Vậy đặc trưng Euler $\chi(S)$ của một mặt đóng được định nghĩa tốt: mọi từ, và mọi phép tam giác phân, của $S$ đều cho cùng một số. Một mặt đóng được gọi là *định hướng được* nếu nó đồng phôi với $S^2$ hoặc với một $M_g$ nào đó. Với $S \cong M_g$, số $g$ là *giống* của $S$, với giống $0$ cho $S^2$, và $\chi(S) = 2 - 2g$. Với $S \cong N_h$, số $h$ là số mũ chéo, và $\chi(S) = 2 - h$. Chẳng hạn, $T^2 \# \mathbb{R}P^2$ không định hướng được và có $\chi = -1$, nên nó là $N_3$, như @prop:cw-three-crosscaps đã tìm ra bằng các bước biến đổi. Theo @prop:cw-sum-words, $M_g \# M_{g'} \cong M_{g + g'}$ và $N_h \# N_{h'} \cong N_{h + h'}$, và @exr:cw-handle-crosscap chứng tỏ $M_g \# N_h \cong N_{2g + h}$. Trong mỗi trường hợp, $\chi(S \# S') = \chi(S) + \chi(S') - 2$.

::: check chk:cw-classification
1. Hãy tìm mặt của từ $a b c a^{-1} b^{-1} c^{-1}$ bằng @alg:cw-word, rồi bằng các bước biến đổi.
2. $M_2 \# \mathbb{R}P^2$ là mặt nào? $N_3 \# T^2$ là mặt nào?
3. Một mặt đóng có nhóm với abel hóa $\mathbb{Z}^3 \oplus \mathbb{Z}/2$. Đó là mặt nào, và đặc trưng Euler của nó bằng bao nhiêu?
:::

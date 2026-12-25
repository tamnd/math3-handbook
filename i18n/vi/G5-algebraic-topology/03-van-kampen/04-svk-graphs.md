---
title: "Đồ thị và bó đường tròn"
source: content/G5-algebraic-topology/03-van-kampen/04-svk-graphs.md
source_hash: "9c875178"
translator: agent
reviewed_by: ""
---

Chương 1 đã chứng minh rằng một đồ thị hữu hạn liên thông có kiểu đồng luân của một tổng nêm các đường tròn (@prop:htpy-graph-wedge). Với @prop:svk-wedge, giờ ta biết nhóm của tổng nêm ấy. Mục này xây dựng các đồ thị với số cạnh tùy ý, và tính nhóm của một đồ thị trực tiếp từ một cây tối đại, với một cơ sở tự do mà ta có thể đọc ngay trên hình vẽ.

## Đồ thị và cây

::: definition def:svk-graph (Đồ thị) {lean="none: thư viện này chưa có đồ thị xem như các không gian"}
Một **đồ thị tôpô** $X$ được cho bởi một tập đỉnh $X^0$, một tập cạnh $E$, và với mỗi cạnh $e$ một điểm đầu và một điểm cuối trong $X^0$, có thể trùng nhau. Như một không gian, $X$ là một thương của hợp rời của $X^0$ và của một bản sao $I_e$ của $I$ cho mỗi cạnh. Trong đó, $0 \in I_e$ được dán vào điểm đầu của $e$ và $1 \in I_e$ vào điểm cuối của nó. Ảnh của $I_e$ là cạnh đóng $e$.
:::

Theo định nghĩa của tôpô thương, một tập $W \subseteq X$ là mở khi và chỉ khi nghịch ảnh của nó trong mỗi $I_e$ là mở, và $W \cap X^0$ mở trong không gian rời rạc $X^0$, điều này không phải là một điều kiện. Điều tương tự đúng cho các tập đóng. Một *đồ thị con* là một hợp của các đỉnh và các cạnh đóng chứa các đầu mút của các cạnh của nó. Theo phép thử trên, mỗi đồ thị con là đóng. Một đồ thị hữu hạn là đồ thị hữu hạn của Chương 1. Một đồ thị liên thông khi và chỉ khi nó liên thông đường. Lý do là mỗi điểm nằm trên một đường đến một đỉnh, và các đỉnh mà một đường có thể đi tới từ một đỉnh căng nên một đồ thị con vừa mở vừa đóng.

Một *cây* là một đồ thị liên thông trong đó không có hành trình đóng nào có độ dài dương chạy qua các cạnh phân biệt, như trong Chương 1. Một cây hữu hạn là co rút được (@lem:htpy-tree). Một cây có vô hạn cạnh cũng co rút được. Phép quy nạp của @lem:htpy-tree không còn kết thúc, và @exr:svk-tree-contractible cho một chứng minh khác, cho mọi cây [@hatcher2002, Section 1.A].

::: definition def:svk-maximal-tree (Cây tối đại) {lean="none: Mathlib chỉ có cây bao trùm cho đồ thị đơn"}
Một **cây tối đại** của một đồ thị $X$ là một đồ thị con là một cây và chứa mọi đỉnh của $X$.
:::

Một cây $T$ trong $X$ chứa mọi đỉnh thì cực đại trong số các đồ thị con của $X$ là cây. Một cạnh của $X$ nằm ngoài $T$ có cả hai đầu mút trong $T$, nên thêm nó vào $T$ sẽ tạo ra một hành trình đóng qua các cạnh phân biệt. Chiều ngược lại là bổ đề tiếp theo, bổ đề này cũng chứng minh rằng cây tối đại tồn tại.

::: lemma lem:svk-maximal-tree (Cây tối đại tồn tại) {lean="none: Mathlib chỉ có cây bao trùm cho đồ thị đơn"}
Mỗi đồ thị liên thông $X$ có một cây tối đại.
:::

::: proof
Sắp thứ tự các đồ thị con của $X$ là cây theo quan hệ bao hàm. Một đỉnh đơn lẻ là một trong số chúng. Hợp của một xích các cây là một cây. Nó liên thông, vì hai điểm bất kỳ của nó nằm trong một cây của xích. Nó không có chu trình, vì một hành trình đóng qua các cạnh phân biệt dùng hữu hạn cạnh, và các cạnh này đều nằm trong một cây của xích. Theo bổ đề Zorn (@thm:cho-zorn), có một cây $T$ cực đại theo quan hệ bao hàm. Giả sử một đỉnh của $X$ không nằm trong $T$. Vì $X$ liên thông, có một cạnh $e$ có một đầu mút trong $T$ và đầu mút kia $v$ nằm ngoài $T$. Nếu không, các đỉnh của $T$ cùng các cạnh giữa chúng, và các đỉnh còn lại cùng các cạnh giữa chúng, sẽ là hai đồ thị con khác rỗng rời nhau, cả hai đều đóng, có hợp là $X$. Khi đó $T \cup e$ là một cây lớn hơn $T$, điều này không thể xảy ra.
:::

Với một đồ thị hữu hạn, Chương 1 dựng một cây tối đại bằng cách thêm từng cạnh một, không cần đến bổ đề Zorn. Một cây hữu hạn có $V$ đỉnh thì có $V - 1$ cạnh. @fig:svk-maximal-tree cho thấy một cây tối đại trong một đồ thị có $5$ đỉnh.

::: figure fig:svk-maximal-tree {fig=g5-svk-maximal-tree width=0.75}
Một đồ thị có $5$ đỉnh và $7$ cạnh. Bốn cạnh đậm tạo thành một cây tối đại $T$. Ba cạnh mảnh $e_1$, $e_2$ và $e_3$ nằm ngoài $T$. Mỗi cạnh cho một vòng $\gamma_{e_i}$ chạy trong $T$ từ $x_0$ đến điểm đầu của $e_i$, dọc theo $e_i$, rồi quay về trong $T$. Nhóm của đồ thị là nhóm tự do trên ba vòng này.
:::

## Nhóm của một đồ thị

Cho $X$ là một đồ thị liên thông, $T$ là một cây tối đại và $x_0$ là một đỉnh. Với mỗi cạnh $e$ nằm ngoài $T$, cho $\gamma_e$ là vòng sau đây tại $x_0$. Nó chạy trong $T$ đến điểm đầu của $e$, rồi dọc theo $e$, rồi trong $T$ quay về từ điểm cuối của $e$ đến $x_0$. Các đường trong $T$ là duy nhất sai khác đồng luân giữ cố định các đầu mút. Thật vậy, $T$ co rút được (@exr:svk-tree-contractible), nên nhóm của nó tầm thường (@thm:fgrp-homotopy-invariance). Với hai đường $p$ và $p'$ trong $T$ có cùng các đầu mút, vòng $p \cdot \bar{p}'$ đồng luân không, nên $p \simeq p'$. Do đó lớp $[\gamma_e]$ chỉ phụ thuộc vào $e$.

::: theorem thm:svk-graph-free (Nhóm của một đồ thị là tự do) {lean="none: chứng minh cần định lý Seifert và van Kampen, mà Mathlib không có"}
Cho $X$ là một đồ thị liên thông với một cây tối đại $T$. Khi đó $\pi_1(X, x_0)$ là nhóm tự do với cơ sở $[\gamma_e]$, với các cạnh $e$ của $X$ không nằm trong $T$.
:::

::: proof
Ta dùng việc $T$ co rút được, điều mà @exr:svk-tree-contractible chứng minh cho một cây vô hạn. Nếu mọi cạnh đều nằm trong $T$, thì $X = T$ co rút được và nhóm của nó là nhóm tự do trên không chữ cái nào. Ngược lại, cho $Y$ là một đồ thị con chứa mọi đỉnh. Cho $N(Y)$ là hợp của $Y$ và của các điểm thuộc các cạnh khác có khoảng cách nhỏ hơn $\frac13$ đến một đầu mút, đo trong $I_e$. Nghịch ảnh của nó trong mỗi $I_e$ là mở, nên $N(Y)$ là mở. Co các mẩu đầu ngắn của các cạnh này về các đầu mút của chúng là một phép co rút biến dạng của $N(Y)$ lên $Y$. Nó đến từ một đồng luân của hợp rời tương thích với phép dán. Nghịch ảnh của $N(Y)$ là mở và bão hòa, nên ánh xạ thương thu hẹp thành một ánh xạ thương lên $N(Y)$, như trong @ex:htpy-punctured-torus, và @cor:htpy-quotient-homotopy áp dụng được.

Với mỗi cạnh $e$ nằm ngoài $T$, đặt $A_e = N(T \cup e) = N(T) \cup e$. Các tập này mở và phủ $X$, mỗi tập chứa $x_0$, và với $e \neq f$, mỗi giao của hai tập và mỗi giao của ba tập đều là $N(T)$. Tập $N(T)$ co rút về $T$, nên nó liên thông đường và đơn liên. Tập $A_e$ co rút về $T \cup e$. Chứng minh của @lem:htpy-graph-hep, cho một cạnh $e$ duy nhất, chỉ ra rằng $(T \cup e, T)$ có tính chất mở rộng đồng luân. Theo @thm:htpy-collapse, ánh xạ thương $T \cup e \to (T \cup e)/T$ là một tương đương đồng luân. Thương là cạnh $e$ với hai đầu mút được dán lại, một đường tròn (@prop:spq-circle), và nó biến $\gamma_e$ thành vòng chạy một lần quanh đường tròn. Vậy $\pi_1(A_e) \cong \mathbb{Z}$, sinh bởi $[\gamma_e]$ (@thm:fgrp-circle, @thm:fgrp-homotopy-invariance). Theo @thm:svk-van-kampen, với $N$ tầm thường, $\pi_1(X)$ là tích tự do của các bản sao này của $\mathbb{Z}$, tức là nhóm tự do trên các $[\gamma_e]$ (@ex:svk-free-group).
:::

Đây là chứng minh mà A3 đã hứa trong phần ghi chú của nó: nhóm cơ bản của một đồ thị là tự do.

::: corollary cor:svk-graph-rank (Hạng của một đồ thị) {lean="none: chứng minh cần nhóm của một đồ thị, mà thư viện này chưa phát biểu"}
Một đồ thị hữu hạn liên thông có $V$ đỉnh và $E$ cạnh có nhóm $F_{E - V + 1}$. Hai đồ thị hữu hạn liên thông có cùng kiểu đồng luân khi và chỉ khi chúng có cùng số $E - V$.
:::

::: proof
Một cây tối đại có $V - 1$ cạnh, nên có $E - V + 1$ cạnh nằm ngoài nó, và @thm:svk-graph-free áp dụng được. Nếu hai đồ thị có cùng $E - V$, cả hai đều có kiểu đồng luân của một tổng nêm $E - V + 1$ đường tròn (@prop:htpy-graph-wedge). Nếu chúng có cùng kiểu đồng luân, các nhóm của chúng đẳng cấu (@thm:fgrp-homotopy-invariance), và hạng của một nhóm tự do được xác định bởi nhóm (@prop:pres-rank).
:::

Đồ thị của @fig:svk-maximal-tree có $7 - 5 + 1 = 3$ phần tử sinh tự do. Đồ thị đầy đủ trên $4$ đỉnh có $E = 6$ và $V = 4$, nên nhóm của nó là $F_3$. Đồ thị theta có $E = 3$ và $V = 2$, và nhóm của nó là $F_2$, khớp với @ex:svk-figure-eight.

::: definition def:svk-bouquet (Bó đường tròn) {lean="none: Mathlib không có bó đường tròn"}
**Bó đường tròn** chỉ số hóa bởi một tập $J$ là tổng nêm $\bigvee_{j \in J} S^1$. Như một đồ thị, nó có một đỉnh và một cạnh cho mỗi $j \in J$, với cả hai đầu mút tại đỉnh ấy.
:::

Bó đường tròn có nhóm $F(J)$, theo @thm:svk-graph-free với cây chỉ có một đỉnh, hoặc theo @prop:svk-wedge. Chứng minh của @prop:htpy-graph-wedge cũng đúng cho một đồ thị liên thông vô hạn $X$, với @lem:htpy-graph-hep áp dụng cho mọi cạnh cùng một lúc và @exr:svk-tree-contractible: $X$ có kiểu đồng luân của bó đường tròn $X / T$ trên các cạnh nằm ngoài $T$.

## Đồ thị Cayley của nhóm tự do

Đồ thị Cayley $\Gamma$ của $F_2$ với các phần tử sinh $a$ và $b$ (@def:cos-cayley-graph) là một đồ thị theo nghĩa của @def:svk-graph. Các đỉnh của nó là các phần tử của $F_2$, và với mỗi $w$ nó có một cạnh mang nhãn $a$ từ $w$ đến $w a$ và một cạnh mang nhãn $b$ từ $w$ đến $w b$. A3 đã chỉ ra rằng $\Gamma$ là một cây: một hành trình từ $1$ không quay ngược lại đọc ra một từ rút gọn, và hai từ rút gọn khác nhau gọi tên hai phần tử khác nhau. @fig:svk-cayley-tree vẽ các đỉnh có khoảng cách không quá $4$ đến $1$. Số từ rút gọn độ dài $n \ge 1$ là $4 \cdot 3^{n - 1}$, vì chữ cái đầu tiên có $4$ lựa chọn và mỗi chữ cái sau có $3$. Vậy quả cầu bán kính $4$ có $1 + 4 + 12 + 36 + 108 = 161$ đỉnh.

::: figure fig:svk-cayley-tree {fig=g5-svk-cayley-tree width=0.75}
Đồ thị Cayley của $F_2$ đến độ sâu $4$. Đỉnh $1$ nằm ở tâm. Các cạnh nằm ngang mang chữ cái $a$, các cạnh thẳng đứng mang chữ cái $b$, và các cạnh co lại một nửa sau mỗi bước, để cây không tự cắt. Mỗi đỉnh của $\Gamma$ có bốn đỉnh kề.
:::

Ánh xạ mỗi đỉnh của $\Gamma$ vào điểm $x_0$ của $S^1 \vee S^1$, mỗi cạnh mang nhãn $a$ chạy một lần quanh vòng $a$, và mỗi cạnh mang nhãn $b$ chạy một lần quanh vòng $b$. Ánh xạ $p \colon \Gamma \to S^1 \vee S^1$ này liên tục, theo phép thử tập mở ở trên. Một đường trong $S^1 \vee S^1$ chạy qua các vòng theo thứ tự của một từ được nâng lên thành hành trình trong $\Gamma$ từ $1$ đọc ra cùng từ ấy. Phép nâng là một vòng khi và chỉ khi từ ấy rút gọn về $1$, tức là khi đường ấy đồng luân không. Chương 4 làm chính xác điều này: $p$ là phủ phổ dụng của hình số tám, và các đồ thị phủ của nó cho một chứng minh của định lý Nielsen-Schreier (@thm:pres-nielsen-schreier).

::: check chk:svk-graphs
1. Hãy tìm $E - V + 1$ cho đồ thị các cạnh của một lăng trụ tam giác, có $6$ đỉnh và $9$ cạnh.
2. Trong @fig:svk-maximal-tree, hãy thay cây bằng một cây tối đại khác. Số phần tử sinh tự do có thay đổi không?
3. Trong đồ thị Cayley của $F_2$, có bao nhiêu đỉnh có khoảng cách đúng bằng $3$ đến $1$, và từ rút gọn nào gọi tên đỉnh đạt được bởi hành trình $a$, $b$, $b^{-1}$, $a$?
:::

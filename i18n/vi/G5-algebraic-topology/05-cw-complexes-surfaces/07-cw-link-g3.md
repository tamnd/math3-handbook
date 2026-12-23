---
title: "Liên kết: giống và các mặt trơn"
source: content/G5-algebraic-topology/05-cw-complexes-surfaces/07-cw-link-g3.md
source_hash: "a2d255c3"
translator: agent
reviewed_by: ""
---

G3 phân loại các mặt compact trong $\mathbb{R}^3$ theo giống của chúng, bằng các công cụ trơn. Mục này so sánh định lý đó với @thm:cw-classification. Phần còn lại của tập không phụ thuộc vào nó.

## Giống, quai và từ {#sec:cw-link-genus link=G3}

Một mặt liên thông compact $S$ trong $\mathbb{R}^3$ theo nghĩa của G3 là một mặt đóng theo nghĩa của @sec:cw-surfaces. Nó Hausdorff và thỏa tiên đề đếm được thứ hai như một không gian con của $\mathbb{R}^3$, và các bản đồ của nó làm cho nó Euclid địa phương. G3 tam giác phân nó bằng các tam giác cong trơn (@def:ggb-triangulation), và @thm:ggb-triangulations-exist nói rằng một phép tam giác phân như vậy tồn tại. Đây là dạng trơn của @thm:cw-rado.

Một phép tam giác phân theo nghĩa của G3 là một họ các từ theo nghĩa của @def:cw-polygon-word. Hãy gán cho mỗi cạnh một chữ cái và một hướng, và đọc ba cạnh của mỗi tam giác vòng quanh biên của nó. Mỗi cạnh nằm trong đúng hai tam giác, nên mỗi chữ cái xuất hiện hai lần. Cho $W$ là họ các từ. Các tam giác là các đĩa đóng có ba cạnh, và chúng dán lại thành một song ánh liên tục $X_W \to S$. Một song ánh liên tục từ một không gian compact lên một không gian Hausdorff là một phép đồng phôi, nên $X_W \cong S$. Điều kiện 2 của @def:ggb-triangulation làm cho phép tam giác phân là ngặt, như trong đoạn trước @fig:cw-triangulation.

G3 làm việc trên một mặt có định hướng, với ánh xạ Gauss $\mathbf{N}$. Cho mỗi tam giác mang biên được định hướng dương của nó. G3 chỉ ra rằng hai tam giác có chung một cạnh chạy qua cạnh đó theo hai hướng ngược nhau. Vậy mỗi chữ cái của $W$ xuất hiện một lần với số mũ $+1$ và một lần với $-1$, và $W$ định hướng được. Một mặt compact trong $\mathbb{R}^3$ luôn định hướng được [@samelson1969]. Theo @cor:cw-distinct-surfaces, $S$ đồng phôi với $S^2$ hoặc với một $M_g$ nào đó. Các mặt $N_h$ không xuất hiện trong $\mathbb{R}^3$. Vì lý do này, ô (e) của @fig:cw-surface-list vẽ chai Klein như một ống tự đi xuyên qua chính nó.

Hai tập đo mặt bằng cùng một số. G3 định nghĩa $\chi(S) = V - E + F$ cho một phép tam giác phân trơn (@def:ggb-euler-characteristic), và @thm:ggb-chi-invariant chỉ ra rằng nó không phụ thuộc vào phép tam giác phân hay vào một vi phôi. Vì $X_W \cong S$, số của G3 là $\chi(W)$, số mà @cor:cw-distinct-surfaces gọi là $\chi(S)$. G3 ghi chú rằng $\chi(S)$ không đổi dưới các phép đồng phôi chỉ liên tục, và để phần chứng minh lại cho tập này. @cor:cw-distinct-surfaces đưa ra chứng minh đó. Nó không cần đồng điều: hạng của abel hóa của $\pi_1(S)$ là $2 - \chi(S)$ với $S$ định hướng được.

G3 định nghĩa giống bằng các quai (@def:ggb-genus). Mặt $S$ có giống $g$ nếu nó chứa $g$ quai rời nhau mà việc bỏ chúng đi để lại mặt cầu với $2g$ lỗ. @prop:ggb-genus-chi chỉ ra rằng một mặt $S$ như vậy có $\chi(S) = 2 - 2g$. Vậy giống của G3 là giống $g$ của $M_g$ trong @sec:cw-classification, và một mặt giống $g$ trong $\mathbb{R}^3$ đồng phôi với $M_g$. G3 cũng đếm được rằng một quai làm mất $2$ đơn vị của $\chi$, với một ống gồm sáu tam giác. Theo ngôn ngữ từ, đây là @prop:cw-sum-words: khối $c d c^{-1} d^{-1}$ thêm hai chữ cái và không thêm lớp đỉnh nào, nên $\chi$ giảm $2$.

@thm:ggb-classification nói nhiều hơn những gì tập này chứng minh. Nó cho một vi phôi, điều mạnh hơn một phép đồng phôi. Từ @cor:cw-distinct-surfaces, hai mặt trong $\mathbb{R}^3$ có cùng giống thì đồng phôi. Để làm cho phép đồng phôi trơn cần đến lý thuyết các cấu trúc trơn trên các mặt, điều mà không tập nào trong hai tập đưa ra. Theo chiều ngược lại, @thm:cw-classification bao quát mọi mặt đóng, kể cả những mặt không trơn và những mặt không nằm trong $\mathbb{R}^3$.

Mặt xuyến bảy đỉnh của @fig:ggb-seven-vertex là phép tam giác phân của @fig:cw-triangulation. Cả hai dùng các tam giác $\{ i, i + 1, i + 3 \}$ và $\{ i, i + 2, i + 3 \}$ modulo $7$. G3 vẽ chúng trên một dải của lưới tam giác, còn @fig:cw-triangulation vẽ chúng trên hình vuông $a b a^{-1} b^{-1}$. Số đỉnh $7$ của nó là nhỏ nhất cho một phép tam giác phân ngặt của mặt xuyến, theo @exr:ggb-rado1925.

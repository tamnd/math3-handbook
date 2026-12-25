---
title: "Một biểu diễn trung thành"
source: content/G12-lie-groups/07-peter-weyl-theorem/05-pewe-faithful.md
source_hash: "87428af4"
translator: agent
reviewed_by: ""
---

Mỗi nhóm Lie compact có phải là một nhóm ma trận không? Với các nhóm Lie không compact, câu trả lời là không: phủ phổ dụng của $SL(2, \mathbb{R})$ là một phản ví dụ (@thm:lcor-not-matrix). Với các nhóm compact, câu trả lời suy ra từ phần 3 của @thm:pewe-peter-weyl.

::: definition def:pewe-faithful (Biểu diễn trung thành)
Một **biểu diễn trung thành của một nhóm compact** $G$ là một biểu diễn mà trong đó chỉ $e$ tác động như ánh xạ đồng nhất.
:::

::: lean def:pewe-faithful
:::

Hạt nhân của một biểu diễn là một nhóm con chuẩn tắc đóng. Nếu $K_1$ và $K_2$ là các hạt nhân của $V_1$ và $V_2$ thì $K_1 \cap K_2$ là hạt nhân của $V_1 \oplus V_2$. Vậy ta cộng thêm các biểu diễn cho đến khi hạt nhân nhỏ như ta muốn.

::: lemma lem:pewe-small-kernel (Các hạt nhân nhỏ) {lean="none: chứng minh cần định lý Peter-Weyl, mà thư viện này chưa phát biểu"}
Cho $U$ là một lân cận của $e$ trong một nhóm compact $G$. Khi đó có một biểu diễn của $G$ có hạt nhân nằm trong $U$.
:::

::: proof
Ta có thể lấy $U$ mở. Với mỗi $x \in G \setminus U$, có một biểu diễn $V_x$ mà trên đó $x$ không tác động như ánh xạ đồng nhất, và điều này cũng đúng với mọi điểm gần $x$. Tập $G \setminus U$ compact, nên hữu hạn biểu diễn $V_{x_1}, \dots, V_{x_r}$ là đủ cho mọi điểm của nó. Cộng thêm biểu diễn tầm thường $\mathbb{C}$. Hạt nhân của $\mathbb{C} \oplus V_{x_1} \oplus \dots \oplus V_{x_r}$ không chứa điểm nào của $G \setminus U$.
:::

Với một nhóm Lie, ta có thể đạt đến hạt nhân $\{e\}$, vì một chuỗi giảm các nhóm con dừng lại.

::: lemma lem:pewe-chain (Các chuỗi giảm) {lean="none: chứng minh cần định lý nhóm con đóng, mà thư viện này chưa phát biểu"}
Cho $H_1 \supseteq H_2 \supseteq H_3 \supseteq \cdots$ là các nhóm con đóng của một nhóm Lie compact. Khi đó $H_j = H_{j+1}$ với mọi $j$ đủ lớn.
:::

::: proof
Mỗi $H_j$ là một nhóm Lie compact (@thm:gsub-closed-subgroup). Nó có một số chiều và hữu hạn thành phần liên thông. Các số chiều không tăng, nên chúng không đổi với $j \ge j_0$. Khi đó các đại số Lie của các $H_j$ này bằng nhau theo @eq:gsub-algebra. Các thành phần liên thông của $e$ cũng vậy, vì chúng được sinh bởi các giá trị của ánh xạ mũ (@lem:lgp-generated). Cho $H^\circ$ là thành phần liên thông chung này. Với $j \ge j_0$, các thành phần liên thông của $H_j$ là các lớp kề của $H^\circ$ trong $H_j$, và số các thành phần không tăng. Khi số này không đổi nữa, các nhóm bằng nhau.
:::

::: corollary cor:pewe-faithful (Các nhóm Lie compact là các nhóm ma trận) {lean="none: chứng minh cần định lý Peter-Weyl, mà thư viện này chưa phát biểu"}
Mỗi nhóm Lie compact $G$ có một biểu diễn trung thành. Vậy $G$ đẳng cấu với một nhóm con đóng của một $U(n)$ nào đó.
:::

::: proof
Cho $H_1 = G$, và bắt đầu với biểu diễn tầm thường $V_0 = \mathbb{C}$. Nếu $H_j \ne \{e\}$, chọn $g \ne e$ trong $H_j$ và một biểu diễn $V_j$ mà trên đó $g$ không tác động như ánh xạ đồng nhất. Cho $H_{j+1}$ là hạt nhân của $V_j$ trên $H_j$. Đây là một nhóm con đóng, và nó nhỏ hơn $H_j$. Theo @lem:pewe-chain, quá trình này dừng, và nó chỉ có thể dừng tại một $H_{r+1} = \{e\}$. Khi đó $V = V_0 \oplus \dots \oplus V_r$ là trung thành.

Một cơ sở trực chuẩn của $V$ đối với một tích vô hướng bất biến cho một đồng cấu liên tục đơn ánh $\rho \colon G \to U(n)$. Ảnh của nó compact, nên nó là một nhóm con đóng và là một nhóm Lie. Ánh xạ $\rho \colon G \to \rho(G)$ là một song ánh liên tục từ một không gian compact đến một không gian metric, nên nghịch đảo của nó liên tục. Cả hai đồng cấu là trơn theo @thm:gexp-continuous-smooth.
:::

::: example ex:pewe-chain (Một chuỗi trong $U(1) \times U(1)$)
Nhóm $U(1) \times U(1)$ có các đặc trưng $z^aw^b$ với $a, b \in \mathbb{Z}$. Cộng thêm lần lượt các đặc trưng $z^2w^{-2}$, $zw^{-1}$, $w^4$ và $z$. Các hạt nhân là
$$ \{z = \pm w\} \supset \{z = w\} \supset \{z = w, \; w^4 = 1\} \supset \{(1, 1)\} . $$ {#eq:pewe-chain}
Các cặp gồm số chiều và số thành phần liên thông là $(2, 1)$ cho cả nhóm, rồi $(1, 2)$, $(1, 1)$, $(0, 4)$ và $(0, 1)$ (@fig:pewe-chain). Nếu số chiều giảm thì số thành phần liên thông có thể tăng.
:::

::: figure fig:pewe-chain {fig=g12-pewe-chain width=1.0}
Chuỗi của @eq:pewe-chain trên xuyến $U(1) \times U(1)$, được vẽ thành một hình vuông có các cạnh đối diện dán với nhau: hai đường cong kín, một đường cong kín, bốn điểm, một điểm. Chấm đen là phần tử đơn vị.
:::

Nếu bỏ từ “Lie” thì hệ quả sai. Trong $\mathbb{Z}_p$, mỗi biểu diễn có một hạt nhân $\ne \{0\}$ (@ex:pewe-p-adic). Trở ngại là $\mathbb{Z}_p$ có các nhóm con không tầm thường trong mỗi lân cận của $0$. Như trong Chương 2, $G$ không có nhóm con nhỏ nếu một lân cận nào đó của $e$ không chứa nhóm con nào ngoài $\{e\}$.

::: corollary cor:pewe-compact-lie (Các nhóm compact không có nhóm con nhỏ) {lean="none: chứng minh cần định lý Peter-Weyl, mà thư viện này chưa phát biểu"}
Cho $G$ là một nhóm compact không có nhóm con nhỏ. Khi đó, như một nhóm tôpô, $G$ đẳng cấu với một nhóm con đóng của một $U(n)$ nào đó. Vậy $G$ là một nhóm Lie.
:::

::: proof
Cho $U$ là một lân cận của $e$ không chứa nhóm con nào ngoài $\{e\}$. Theo @lem:pewe-small-kernel, một biểu diễn nào đó có hạt nhân nằm trong $U$. Một hạt nhân là một nhóm con, nên nó là $\{e\}$. Như trong chứng minh trước, điều này cho một phép đồng phôi từ $G$ lên một nhóm con đóng của $U(n)$, và nhóm con này là một nhóm Lie theo @thm:gsub-closed-subgroup.
:::

Đảo lại, một nhóm Lie không có nhóm con nhỏ (@prop:gexp-no-small-subgroups). Hệ quả này là trường hợp compact của phần 2 của @thm:gexp-gleason-yamabe, mà Chương 2 phát biểu không kèm chứng minh.

::: check chk:pewe-faithful
1. Các biểu diễn $V_m$ nào của $SU(2)$ là trung thành?
2. Hãy nêu một biểu diễn trung thành của $U(1) \times U(1)$ có số chiều nhỏ nhất.
3. Một nhóm Lie compact $G$ có một biểu diễn bất khả quy trung thành. Bạn biết gì về tâm của $G$?
:::

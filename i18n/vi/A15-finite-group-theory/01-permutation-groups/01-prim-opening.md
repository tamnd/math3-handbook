---
title: "Hai cách tráo mười hai lá bài"
source: content/A15-finite-group-theory/01-permutation-groups/01-prim-opening.md
source_hash: "c6b84bb8"
translator: agent
reviewed_by: ""
---

Đánh số các vị trí của một cỗ bài mười hai lá từ 0 ở trên cùng đến 11 ở dưới cùng. Một cách tráo là một hoán vị của các vị trí: nó chuyển lá bài ở vị trí $t$ đến một vị trí mới. Hai cách tráo của @fig:prim-opening là

$$
r(t) = 11 - t, \qquad s(t) = \min(2t, \, 23 - 2t) .
$$ {#eq:prim-shuffles}

Với $t \le 5$, số nhỏ hơn là $2t$, nên nửa trên đi vào các vị trí $0, 2, 4, 6, 8, 10$. Với $t \ge 6$, số nhỏ hơn là $23 - 2t$, nên nửa dưới đi vào các vị trí $11, 9, 7, 5, 3, 1$. Viết dưới dạng tích các chu trình, hai cách tráo là

$$
r = (0\ 11)(1\ 10)(2\ 9)(3\ 8)(4\ 7)(5\ 6), \qquad s = (1\ 2\ 4\ 8\ 7\ 9\ 5\ 10\ 3\ 6\ 11) .
$$ {#eq:prim-shuffle-cycles}

Dùng $r$ hai lần thì cỗ bài trở về như cũ, còn $s$ có cấp 11. Một dãy các lần tráo là một tích của các chữ $r$ và $s$. Vì $r^{-1} = r$ và $s^{-1} = s^{10}$, các tích này đã tạo thành một nhóm. Gọi nhóm đó là $G$. Câu hỏi ở phần mở đầu chương chính là câu hỏi về cấp của $G$.

## Những gì thấy được bằng tay

Cách tráo $s$ giữ cố định vị trí 0 và chuyển mười một vị trí còn lại theo một chu trình. Cách tráo $r$ gửi 0 tới 11. Vậy các lũy thừa của $s$ cùng với $r$ đưa một lá bài từ vị trí bất kỳ đến vị trí bất kỳ khác. Ta còn làm được nhiều hơn: có thể đưa hai lá bất kỳ đến hai vị trí bất kỳ. Giả sử hai lá bài nằm ở các vị trí $x$ và $y$. Dùng một tích nào đó để đưa lá thứ nhất về vị trí 0. Lúc này lá thứ hai ở một vị trí khác 0, và một lũy thừa của $s$ đưa nó đến vị trí 1 mà không động đến lá thứ nhất. Vậy mọi cặp vị trí đều đi được đến $(0, 1)$, và khi đi ngược lại thì $(0, 1)$ đi được đến mọi cặp.

Các con số được suy ra từ định lý quỹ đạo-nhóm con ổn định (@thm:act-orbit-stabilizer). Quỹ đạo của 0 có 12 vị trí. Quỹ đạo của 1 dưới nhóm con ổn định của 0 có 11 vị trí. Vậy $12 \cdot 11 = 132$ chia hết cấp của $G$. Các bước tiếp theo khó làm bằng tay hơn, và ta để máy tính làm tiếp.

## Một chuỗi ổn định hóa

A3 đã đưa ra công cụ cần dùng, đó là chuỗi ổn định hóa (@def:alt-stabilizer-chain). Lần lượt giữ cố định các vị trí $0, 1, 2, \dots$. Ở mỗi bước, tìm quỹ đạo của vị trí tiếp theo dưới nhóm con giữ cố định mọi vị trí đứng trước. Thuật toán Schreier-Sims (@alg:alt-schreier-sims) tính các phần tử sinh của từng nhóm con này. Chương trình của chương, được kiểm thử trong `TestTwoShuffles`, tìm được các quỹ đạo trong bảng sau.

| Các vị trí được giữ cố định | Vị trí tiếp theo | Độ dài quỹ đạo của nó | Tích tính đến đây |
| --- | --- | --- | --- |
| không có | 0 | 12 | 12 |
| 0 | 1 | 11 | 132 |
| 0, 1 | 2 | 10 | 1320 |
| 0, 1, 2 | 3 | 9 | 11880 |
| 0, 1, 2, 3 | 4 | 8 | 95040 |
| 0, 1, 2, 3, 4 | không có, nhóm con là tầm thường | | 95040 |

Theo @prop:alt-chain-order, cấp của $G$ là tích của các độ dài, $12 \cdot 11 \cdot 10 \cdot 9 \cdot 8 = 95040$. Đó cũng là số cách chọn năm vị trí khác nhau có thứ tự. Phần tử đơn vị là phần tử duy nhất giữ cố định các vị trí $0, 1, 2, 3, 4$. Do đó hai phần tử của $G$ trùng nhau trên năm vị trí này thì bằng nhau. Vậy 95040 phần tử gửi $(0, 1, 2, 3, 4)$ tới 95040 dãy khác nhau gồm năm vị trí, và đó là tất cả các dãy như thế. Điều này chứng minh khẳng định ở phần mở đầu: năm lá bất kỳ đi được đến năm vị trí bất kỳ, và có đúng một phần tử của $G$ làm việc đó.

Như vậy $G$ là một phần nhỏ của $S_{12}$. Sau khi đặt xong năm lá bài, có $7! = 5040$ cách đặt bảy lá còn lại, và $G$ đạt được một trong số đó. Sự kiện này do máy tính tìm ra, và nó không phải là một lời giải thích. Chương 11 dựng lại nhóm này bằng tay, và ở đó nó sẽ có tên.

::: example ex:prim-other-shuffles (Hai cách tráo hoàn hảo)
Hãy thay đổi hai cách tráo một chút. Ta lại cắt cỗ bài ở giữa, nhưng xen kẽ hai nửa mà không đảo ngược nửa nào. Có hai cách làm: lá trên cùng cũ vẫn ở trên cùng, hoặc nó xuống vị trí thứ hai. Cách tráo ngoài (out-shuffle) $o$ và cách tráo trong (in-shuffle) $i$ là
$$
o(t) = \begin{cases} 2t & t \le 5 \\ 2t - 11 & t \ge 6 , \end{cases} \qquad i(t) = \begin{cases} 2t + 1 & t \le 5 \\ 2t - 12 & t \ge 6 . \end{cases}
$$ {#eq:prim-perfect-shuffles}
Chương trình tìm được các quỹ đạo $12, 10, 8, 2, 2, 2$ và cấp $7680$. Lần này không phải hai lá bài nào cũng đi được đến hai vị trí bất kỳ. Số thứ hai là 10 chứ không phải 11, nên có một vị trí mà không phần tử nào giữ cố định $0$ gửi $1$ tới đó. Hãy tính $o(11 - t) = 11 - o(t)$ và $i(11 - t) = 11 - i(t)$. Hai lá bài nằm ở hai vị trí đối xứng $t$ và $11 - t$ thì sau mỗi lần tráo vẫn nằm ở hai vị trí đối xứng. Vậy sáu cặp $\{t, 11 - t\}$ mãi mãi không bị tách ra. Mục 1.4 cho thấy cách tìm các cặp như thế mà không cần may mắn đoán trúng.
:::

## Các từ dùng trong cả chương

*Mọi nhóm trong cuốn sách này đều hữu hạn, trừ khi có nói khác.* Mọi tập mà một nhóm tác động lên cũng hữu hạn, và ta luôn giả sử chúng khác rỗng. Nhóm tác động từ bên trái. Ta ký hiệu ảnh của điểm $x$ dưới $g$ là $gx$, và ký hiệu nhóm con ổn định của $x$ là $G_x$. Số điểm là *bậc* của tác động. Một *nhóm hoán vị* trên $X$ là một nhóm con của $\operatorname{Sym}(X)$, nhóm gồm mọi hoán vị của $X$. Một nhóm $G$ tác động lên $X$ cho ta một nhóm hoán vị, là ảnh của $G \to \operatorname{Sym}(X)$, và tác động là trung thành khi không phần tử nào khác 1 giữ cố định mọi điểm (@def:act-faithful). Một tác động là bắc cầu nếu nó chỉ có một quỹ đạo (@def:act-fixed-points).

Với một tập con $Y$ của $X$, có hai nhóm con ổn định. *Nhóm con ổn định từng điểm* $G_{(Y)}$ gồm các phần tử giữ cố định mỗi điểm của $Y$. *Nhóm con ổn định của tập* $G_{\{Y\}}$ gồm các phần tử $g$ với $gY = Y$. Nhóm thứ nhất chuẩn tắc trong nhóm thứ hai, vì nó là hạt nhân của tác động của $G_{\{Y\}}$ lên $Y$.

Hai sự kiện sau trở lại trong hầu hết các chứng minh.

::: lemma lem:prim-transitive (Các nhóm con ổn định trong một nhóm bắc cầu) {lean="none: hai sự kiện ngắn, Mathlib có sự kiện thứ nhất dưới dạng một bổ đề về các nhóm con ổn định liên hợp"}
Cho $G$ tác động bắc cầu lên $X$, và cho $x \in X$.

1. Với $g \in G$, nhóm con ổn định của $gx$ là $g G_x g^{-1}$. Vậy các nhóm con ổn định của các điểm là tất cả các liên hợp của một nhóm con.
2. Một nhóm con $H$ của $G$ bắc cầu trên $X$ khi và chỉ khi $G = H G_x$.
:::

::: proof
Với phần 1, một phần tử $a$ giữ cố định $gx$ khi và chỉ khi $g^{-1}ag$ giữ cố định $x$. Điều này có nghĩa là $g^{-1} a g \in G_x$, hay $a \in g G_x g^{-1}$. Mỗi điểm của $X$ có dạng $gx$, nên mỗi nhóm con ổn định là một trong các liên hợp này.

Với phần 2, giả sử $H$ bắc cầu và lấy $g \in G$. Có $h \in H$ với $hx = gx$. Khi đó $h^{-1}g \in G_x$ và $g = h (h^{-1} g) \in H G_x$. Ngược lại, giả sử $G = HG_x$ và lấy $y \in X$. Khi đó $y = gx$ với một phần tử $g = hk$ nào đó, $h \in H$ và $k \in G_x$, nên $y = hkx = hx$ nằm trong quỹ đạo của $x$ dưới $H$.
:::

Phép lấy nghịch đảo biến $G = HG_x$ thành $G = G_xH$, nên thứ tự của hai nhân tử không quan trọng.

::: check chk:prim-opening
1. Lá bài ở vị trí 3 đi đến đâu dưới $rs$, tức là $s$ trước rồi $r$ sau? Nó đi đến đâu dưới $sr$?
2. Chứng minh rằng $r$ và $s$ đều là hoán vị chẵn. Điều này nói gì về số thứ tự mà bạn có thể đạt được?
3. Có bao nhiêu phần tử của $G$ giữ cố định cả hai vị trí 0 và 1? Có bao nhiêu phần tử của $G$ đổi chỗ chúng?
:::

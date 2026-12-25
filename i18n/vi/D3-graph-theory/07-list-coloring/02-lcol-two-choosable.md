---
title: "Các đồ thị 2-chọn được"
source: content/D3-graph-theory/07-list-coloring/02-lcol-two-choosable.md
source_hash: "e60f1a0e"
translator: agent
reviewed_by: ""
---


Những đồ thị nào là 2-chọn được? Một đồ thị 2-chọn được là đồ thị hai phía, theo @prop:lcol-choice-bounds, nhưng $K_{3,3}$ cho thấy điều đó là chưa đủ. Erdős, Rubin và Taylor đã tìm ra câu trả lời đầy đủ [@erdos1979]. Câu trả lời nói rằng các đồ thị 2-chọn được rất ít và rất mảnh.

## Lõi

Một đỉnh bậc 1 có một láng giềng. Dù láng giềng nhận màu nào, một danh sách kích thước 2 vẫn còn một màu cho đỉnh đó. Vì vậy các đỉnh bậc 1 không quan trọng, và ta loại bỏ chúng.

::: definition def:lcol-core (Lõi)
Cho $G$ là một đồ thị liên thông. Loại bỏ một đỉnh bậc 1, và lặp lại chừng nào đồ thị còn một đỉnh bậc 1 và còn nhiều hơn một đỉnh. Đồ thị còn lại là [lõi]{.idx} của $G$.
:::

::: lean def:lcol-core
:::

Một cây co lại thành một đỉnh duy nhất, nên lõi của một cây là $K_1$. Nếu $G$ có một chu trình, lõi là đồ thị con lớn nhất của $G$ trong đó mọi đỉnh đều có bậc ít nhất 2. Hợp của mọi đồ thị con như vậy là một trong số chúng, và việc loại bỏ một đỉnh bậc 1 không bao giờ chạm tới một đỉnh của hợp này. Vì vậy lõi không phụ thuộc vào thứ tự loại bỏ.

::: lemma lem:lcol-core (Lõi quyết định) {lean="none: Mathlib has no list coloring; the reduction to the core is long"}
Một đồ thị liên thông là 2-chọn được khi và chỉ khi lõi của nó là 2-chọn được.
:::

::: proof
Lõi là một đồ thị con, và một cách tô màu $G$ từ các danh sách cũng tô màu lõi. Ngược lại, hãy tô màu lõi từ các danh sách của nó. Rồi đặt lại các đỉnh đã bị loại bỏ theo thứ tự ngược với thứ tự loại bỏ. Mỗi đỉnh quay lại với đúng một láng giềng đã có mặt, nên một trong hai màu của nó còn trống.
:::

## Định lý Erdős, Rubin và Taylor

Cho $a, b, c \ge 1$, với nhiều nhất một trong số chúng bằng 1. Đồ thị $\theta_{a,b,c}$ gồm hai đỉnh $x$ và $y$ nối với nhau bởi ba đường đi có độ dài $a$, $b$ và $c$, chỉ chung nhau hai đầu mút. Vậy $\theta_{2,2,2}$ là $K_{2,3}$, và $\theta_{1,2,2}$ là $K_4$ bỏ đi một cạnh.

::: theorem thm:lcol-ert (Các đồ thị 2-chọn được) {lean="none: rests on lem:lcol-core and the list coloring of theta graphs; the proof is long"}
Một đồ thị liên thông là 2-chọn được khi và chỉ khi lõi của nó là $K_1$, một chu trình chẵn $C_{2m+2}$ hoặc $\theta_{2,2,2m}$, với một $m \ge 1$ nào đó.
:::

Ta chứng minh rằng $K_1$, các chu trình chẵn và $\theta_{2,2,2}$ là 2-chọn được. Với $K_1$ điều này là hiển nhiên. Chứng minh cho $\theta_{2,2,2m}$ với $m \ge 2$ và chứng minh rằng không có lõi nào khác là 2-chọn được nằm trong [@erdos1979]. Phần thứ hai dựng các danh sách xấu trên mỗi lõi khác. Một chu trình lẻ thậm chí không 2-tô màu được. Hai chu trình nối với nhau tại một đỉnh hoặc bởi một đường đi có các danh sách xấu, và các đồ thị theta khác $\theta_{2,2,2m}$ cũng vậy.

::: proposition prop:lcol-even-cycle (Các chu trình chẵn là 2-chọn được) {lean="none: Mathlib has no list coloring; the proof for even cycles is long"}
Mọi chu trình có độ dài chẵn đều 2-chọn được.
:::

::: proof
Cho chu trình là $v_1 v_2 \dots v_{2n}$, và cho $L$ gán cho mỗi đỉnh một danh sách kích thước 2. Nếu mọi danh sách đều bằng nhau, chẳng hạn $\{\alpha, \beta\}$, hãy cho $\alpha$ cho các đỉnh có chỉ số lẻ và $\beta$ cho các đỉnh còn lại. Vì độ dài là chẵn, cách tô này là đúng.

Trái lại, có hai đỉnh liên tiếp có danh sách khác nhau. Đánh số chu trình sao cho $L(v_1) \ne L(v_{2n})$. Cả hai danh sách đều có kích thước 2, nên $L(v_1)$ có một màu $\alpha$ không nằm trong $L(v_{2n})$. Cho $v_1$ màu $\alpha$. Rồi tô màu $v_2, v_3, \dots, v_{2n}$ theo thứ tự này. Mỗi $v_i$ với $i \le 2n - 1$ có một láng giềng đã tô màu, là $v_{i-1}$, nên một trong hai màu của nó còn trống. Đỉnh cuối cùng $v_{2n}$ có hai láng giềng đã tô màu, $v_{2n-1}$ và $v_1$. Nhưng $c(v_1) = \alpha$ không nằm trong $L(v_{2n})$, nên chỉ có $v_{2n-1}$ chặn một màu, và $v_{2n}$ nhận màu còn lại.
:::

Tính chẵn lẻ của độ dài chỉ có vai trò khi mọi danh sách đều bằng nhau. Điều này giải thích các chu trình lẻ: chúng thất bại với các danh sách bằng nhau, và chỉ với những danh sách đó.

::: proposition prop:lcol-k23 ($K_{2,3}$ là 2-chọn được) {lean="none: Mathlib has no list coloring; the case analysis is long"}
Đồ thị $\theta_{2,2,2} = K_{2,3}$ là 2-chọn được.
:::

::: proof
Cho $x$ và $y$ là hai đỉnh bậc 3, và cho $w_1, w_2, w_3$ là các đỉnh ở giữa, mỗi đỉnh kề với $x$ và $y$. Cho mọi danh sách có kích thước 2.

Trước hết giả sử $L(x)$ và $L(y)$ có chung một màu $\alpha$. Cho $\alpha$ cho cả $x$ và $y$, là hai đỉnh không kề nhau. Khi đó mỗi $w_i$ có một màu bị chặn, và danh sách của nó có một màu khác.

Tiếp theo giả sử $L(x)$ và $L(y)$ rời nhau. Có bốn cặp $(\sigma, \tau)$ với $\sigma \in L(x)$ và $\tau \in L(y)$, và trong mỗi cặp $\sigma \ne \tau$. Nếu $x$ nhận $\sigma$ và $y$ nhận $\tau$, một đỉnh ở giữa $w_i$ bị kẹt đúng khi $L(w_i) = \{\sigma, \tau\}$. Vì $L(x)$ và $L(y)$ rời nhau, tập $L(w_i)$ xác định cặp $(\sigma, \tau)$, nên mỗi đỉnh ở giữa bị kẹt với nhiều nhất một cặp. Ba đỉnh ở giữa chặn nhiều nhất ba trong bốn cặp. Hãy chọn một cặp mà không đỉnh ở giữa nào chặn, rồi cho mỗi $w_i$ một màu còn trống.
:::

Với bốn đỉnh ở giữa, phép đếm thất bại. Các danh sách $L(x) = \{1, 2\}$ và $L(y) = \{3, 4\}$ cùng các danh sách ở giữa $\{1, 3\}$, $\{1, 4\}$, $\{2, 3\}$, $\{2, 4\}$ chặn cả bốn cặp, nên $K_{2,4}$ không 2-chọn được. @fig:lcol-theta cho thấy các danh sách này, và bên cạnh là một đồ thị $\theta_{2,2,4}$ mà định lý nói là 2-chọn được.

::: figure fig:lcol-theta {fig=d3-lcol-theta width=0.8}
Trái: $K_{2,4}$ với các danh sách kích thước 2 không cho phép cách tô màu nào. Đỉnh bên trái $x$ và đỉnh bên phải $y$ có các danh sách rời nhau, và mỗi cặp trong bốn cặp màu cho $x$ và $y$ là danh sách của một đỉnh ở giữa. Phải: $\theta_{2,2,4}$, với các danh sách và một cách tô màu từ chúng được in đậm.
:::

Chương trình trong `examples/D3/listcolor` kiểm tra các sự kiện này bằng tìm kiếm. `BadLists` tìm ra các danh sách xấu cho $K_{3,3}$ và $K_{2,4}$, và `Choosable` không tìm ra danh sách xấu nào cho $C_4$, $C_6$, $K_{2,3}$ và $\theta_{2,2,4}$ với các bảng màu nhỏ.

::: check chk:lcol-two-choosable
1. Tìm lõi của đồ thị gồm một chu trình độ dài 4 $abcd$, một đường đi $d e f$ và một tam giác $f g h$. Đồ thị đó có 2-chọn được không?
2. Hãy cho các danh sách kích thước 2 trên $C_5$ không cho phép cách tô màu nào, và các danh sách kích thước 2 trên $C_5$ đôi một khác nhau và cho phép một cách tô màu.
3. Trong chứng minh của @prop:lcol-even-cycle, vì sao $v_1$ phải nhận một màu không nằm trong $L(v_{2n})$?
:::

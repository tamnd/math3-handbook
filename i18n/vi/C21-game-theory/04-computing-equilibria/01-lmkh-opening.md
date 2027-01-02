---
title: "Tìm các cân bằng bằng tay"
source: content/C21-game-theory/04-computing-equilibria/01-lmkh-opening.md
source_hash: "e16ee9a6"
translator: agent
reviewed_by: ""
---

Lấy trò chơi hai ma trận (@def:sgam-bimatrix-game) với các ma trận lợi ích
$$ A = \begin{pmatrix} 3 & 2 & 3 \\ 2 & 2 & 4 \\ 0 & 4 & 2 \end{pmatrix}, \qquad B = \begin{pmatrix} 3 & 4 & 1 \\ 3 & 3 & 4 \\ 3 & 2 & 4 \end{pmatrix}. $$ {#eq:lmkh-opening-game}
Người chơi hàng chọn một hàng và nhận phần tử của $A$; người chơi cột chọn một cột và nhận phần tử của $B$. Ta muốn tìm mọi cân bằng Nash (@def:sgam-nash-equilibrium). Theo điều kiện về giá (@prop:sgam-support), một cặp $(x, y)$ các chiến lược hỗn hợp là một cân bằng khi và chỉ khi hai điều kiện đúng. Mọi hàng trong giá của chiến lược $x$ là một phản ứng tốt nhất với $y$, và mọi cột trong giá của $y$ là một phản ứng tốt nhất với $x$.

Vậy ta đoán các giá, như trong @sec:sgam-nash. Giả sử người chơi hàng dùng các hàng $1$ và $3$, và người chơi cột dùng các cột $1$ và $2$. Khi đó người chơi cột phải bàng quan giữa hai cột của cô đối với $x$:
$$ 3 x_1 + 3 x_3 = 4 x_1 + 2 x_3 , $$
nên $x_3 = x_1$ và $x = (\frac12, 0, \frac12)$. Người chơi hàng phải bàng quan giữa hai hàng của anh đối với $y$:
$$ 3 y_1 + 2 y_2 = 0 y_1 + 4 y_2 , $$
nên $3 y_1 = 2 y_2$ và $y = (\frac25, \frac35, 0)$. Bây giờ kiểm tra các chiến lược nằm ngoài các giá. Đối với $y$, các hàng cho $\frac{12}5$, $2$ và $\frac{12}5$, nên hàng $2$ kém hơn. Đối với $x$, các cột cho $3$, $3$ và $\frac52$, nên cột $3$ kém hơn. Vậy $(x, y)$ là một cân bằng, với các lợi ích $\frac{12}5$ và $3$.

Cùng các bước đó với cả ba hàng và cả ba cột cho $x = (\frac13, \frac13, \frac13)$ và $y = (\frac14, \frac12, \frac14)$. Ở đây $A y = \frac52 \mathbf 1$, và mỗi cột của $B$ có tổng bằng $9$, nên $B^{\mathsf T} x = 3 \cdot \mathbf 1$. Mọi chiến lược đều là một phản ứng tốt nhất, và đây là một cân bằng thứ hai. Cân bằng thứ ba là thuần: hàng $2$ và cột $3$, với các lợi ích $4$ và $4$. Hàng $2$ là hàng tốt nhất đối với cột $3$, và cột $3$ là cột tốt nhất đối với hàng $2$.

Với các giá $\{ 1, 2 \}$ và $\{ 1, 2 \}$, các phương trình cho $x_1 = 0$, nên không chiến lược nào có giá này, và cặp đó không qua được. Các cặp khác không qua được ở bước kiểm tra các chiến lược nằm ngoài các giá. @fig:lmkh-opening đánh dấu $19$ cặp giá có cùng cỡ và ba cặp mang một cân bằng. @sec:lmkh-supports chứng minh rằng trong một trò chơi như trò chơi này, không cặp nào khác cần được kiểm tra: các giá của một cân bằng có cùng cỡ, và mỗi cặp mang nhiều nhất một cân bằng. Vậy trò chơi có đúng ba cân bằng.

Phương pháp này đúng, nhưng chi phí của nó cao. Một trò chơi $n \times n$ có
$$ \sum_{k = 1}^{n} \binom{n}{k}^2 = \binom{2n}{n} - 1 $$
cặp giá khác rỗng có cùng cỡ, và $\binom{2n}{n} \ge 4^n / (2n + 1)$, vì nó là số hạng lớn nhất trong $2n + 1$ số hạng của tổng nhị thức của $(1 + 1)^{2n}$. Với $n = 20$, số này lớn hơn $10^{11}$ cặp. Từ đó có hai câu hỏi, và chúng sắp xếp chương này. Có một phương pháp nào không thử mọi giá không? Và trong trường hợp xấu nhất, phép tìm kiếm khó đến đâu, khi đo theo cỡ của trò chơi?

Câu trả lời thứ nhất là có, với một cân bằng: thuật toán Lemke-Howson của @sec:lmkh-algorithm đi từ một điểm xuất phát đến một cân bằng và không bao giờ xét phần lớn các giá. Với trò chơi @eq:lmkh-opening-game, nó có sáu cách chọn điểm xuất phát, và từ mỗi cách nó đến một cân bằng sau nhiều nhất năm bước. Nó không bao giờ đến cân bằng có các giá đầy đủ. Câu trả lời thứ hai là lớp PPAD của @sec:lmkh-ppad. Lớp này không nói rằng phép tìm kiếm là khó. Nó nói rằng phép tìm kiếm khó ngang với cả một lớp bài toán mà chưa biết phương pháp nhanh nào cho chúng.

::: check chk:lmkh-opening
1. Trong trò chơi @eq:lmkh-opening-game, hàng $1$ và cột $1$ có phải là một cân bằng không?
2. Một trò chơi $2 \times 2$ có bao nhiêu cặp giá có cùng cỡ?
3. Trong cân bằng có các giá đầy đủ, mỗi người chơi nhận lợi ích nào?
:::

---
title: "Các đối tượng cực hạn trong đồ thị"
source: content/D11-olympiad-combinatorics/04-extremal/02-xtr-graphs.md
source_hash: "68236b18"
translator: agent
reviewed_by: ""
---

Một đồ thị hữu hạn có hữu hạn đường đi, hữu hạn chu trình và hữu hạn đỉnh. Vậy một đường đi dài nhất tồn tại, một đỉnh có bậc lớn nhất tồn tại, và một đỉnh có bậc nhỏ nhất cũng vậy. Bước 2 của nguyên lý cực hạn là miễn phí trong một đồ thị hữu hạn, và công việc nằm ở các bước 1 và 3. Trong mục này mọi đồ thị đều là đồ thị đơn hữu hạn, như trong D1 Chương 9, và $\delta(G)$ là bậc nhỏ nhất của một đỉnh của $G$.

## Một đường đi dài nhất

Cho $P = v_0 v_1 \dots v_m$ là một [[graph-path|đường đi]] dài nhất trong một đồ thị $G$. Đỉnh đầu tiên $v_0$ của nó có một tính chất đến từ lựa chọn này.

::: lemma lem:xtr-end (Đầu mút của một đường đi dài nhất)
Mọi láng giềng của $v_0$ đều nằm trên đường đi $P$.
:::

::: proof
Cho $w$ là một láng giềng của $v_0$ không nằm trên $P$. Khi đó $w v_0 v_1 \dots v_m$ là một đường đi có $m + 1$ cạnh, dài hơn $P$. Điều này mâu thuẫn với cách chọn $P$.
:::

::: lean lem:xtr-end
:::

Bổ đề biến một điều kiện về bậc thành một đường đi dài hoặc một chu trình dài. Nếu mọi đỉnh có bậc ít nhất $d$, thì $v_0$ có ít nhất $d$ láng giềng, tất cả nằm trong số $v_1, \dots, v_m$. Vậy $m \ge d$, và $G$ có một đường đi với ít nhất $d$ cạnh. Các láng giềng cũng khép kín các [[graph-cycle|chu trình]], như @fig:xtr-longest-path cho thấy.

::: figure fig:xtr-longest-path {fig=d11-xtr-longest-path}
Một đồ thị bảy đỉnh trong đó mọi đỉnh có bậc ít nhất 3, vẽ dọc theo đường đi dài nhất $v_0 v_1 \dots v_6$ của nó. Các láng giềng của $v_0$ là $v_1$, $v_2$ và $v_4$, tất cả đều nằm trên đường đi. Láng giềng xa nhất, $v_4$, khép kín chu trình tô bóng $v_0 v_1 v_2 v_3 v_4$, có độ dài 5.
:::

::: proposition prop:xtr-long-cycle (Một chu trình dài)
Cho $G$ là một đồ thị với $\delta(G) = d \ge 2$. Khi đó $G$ có một chu trình độ dài ít nhất $d + 1$.
:::

::: proof
Lấy một đường đi dài nhất $v_0 v_1 \dots v_m$. Theo @lem:xtr-end, ít nhất $d$ láng giềng của $v_0$ nằm trong số $v_1, \dots, v_m$. Gọi $v_j$ là láng giềng có chỉ số lớn nhất. Chỉ số của $d$ láng giềng là $d$ số khác nhau từ 1 tới $j$, nên $j \ge d$. Các đỉnh $v_0, v_1, \dots, v_j$ cùng cạnh $v_j v_0$ tạo thành một chu trình độ dài $j + 1 \ge d + 1$. Đó là một chu trình vì $j \ge d \ge 2$, nên nó có ít nhất ba đỉnh.
:::

::: lean prop:xtr-long-cycle
:::

Cận này là tốt nhất có thể. Trong đồ thị đầy đủ $K_{d+1}$ mọi đỉnh có bậc $d$, và không chu trình nào có quá $d + 1$ đỉnh. Trường hợp $d = 2$ đáng được phát biểu: một đồ thị trong đó mọi đỉnh có bậc ít nhất 2 thì có một chu trình. Mệnh đề phản đảo của nó cho sự thật từ D1 Chương 11 rằng một cây có ít nhất hai đỉnh thì có một đỉnh bậc 1. Đầu mút của một đường đi dài nhất trong một cây là một đỉnh như vậy.

Lựa chọn “dài nhất” là bước 1, và nó làm toàn bộ công việc. Các lựa chọn khác thất bại. Một chu trình dài nhất là phỏng đoán đầu tiên tự nhiên, nhưng ta không biết gì về một chu trình dài nhất cho tới khi ta biết rằng một chu trình tồn tại. Một đường đi là đối tượng an toàn hơn, vì mọi đồ thị có một cạnh đều có một đường đi.

## Một đỉnh có bậc lớn nhất

::: example ex:xtr-degree-one (Bậc bằng nhau, không có láng giềng chung)
Một đồ thị hữu hạn có ít nhất một cạnh, và không có hai đỉnh cùng bậc nào có một láng giềng chung. Chứng minh rằng có một đỉnh có bậc 1.
:::

Cho $v$ là một đỉnh có bậc lớn nhất, và gọi $\Delta$ là bậc của nó. Vì đồ thị có một cạnh, $\Delta \ge 1$. $\Delta$ láng giềng của $v$ có $v$ là láng giềng chung, nên theo giả thiết bậc của chúng đều khác nhau. Mỗi bậc này ít nhất là 1, vì đỉnh đó kề với $v$, và nhiều nhất là $\Delta$, vì $\Delta$ là bậc lớn nhất. Vậy $\Delta$ số khác nhau nằm trong tập $\{1, 2, \dots, \Delta\}$, là tập có đúng $\Delta$ phần tử. Chúng lấp đầy tập đó, và một trong các láng giềng có bậc 1.

Việc chọn một đỉnh có bậc lớn nhất cho hai thứ cùng lúc: nhiều láng giềng, và một cận trên cho bậc của chúng. Một đỉnh có bậc nhỏ nhất sẽ không cho thứ nào.

## Chọn thế nào

Ba chứng minh của mục này theo cùng một khuôn mẫu. Ta cần một cấu trúc, chẳng hạn một chu trình hoặc một đỉnh bậc 1. Ta lấy một đối tượng lớn nhất hoặc nhỏ nhất theo một nghĩa nào đó, chẳng hạn một đường đi dài nhất hoặc một đỉnh có bậc lớn nhất. Nếu cấu trúc đó không có, ta có thể dựng một đối tượng tốt hơn, điều này là không thể. Phần khó là đoán ra đối tượng. Đây là một số phỏng đoán thường hiệu quả trong đồ thị:

- một đường đi dài nhất, hoặc một chu trình dài nhất khi đã biết có một chu trình tồn tại;
- một đỉnh có bậc lớn nhất hoặc nhỏ nhất;
- một cách chia các đỉnh thành hai phần với nhiều cạnh nhất giữa hai phần;
- một tập đỉnh lớn nhất không có cạnh nào bên trong.

Phỏng đoán thứ ba giải bài toán quốc hội của Chương 3, @exr:mono-parliament, trong một dòng. Cách chia có nhiều cạnh nhất giữa hai viện có tính chất đó, vì chuyển một thành viên có hai kẻ thù trở lên trong cùng viện sẽ làm tăng số đếm. Đó là chứng minh bằng đơn biến đọc ngược.

::: check chk:xtr-graphs
1. Trong @fig:xtr-longest-path, láng giềng $v_2$ của $v_0$ khép kín chu trình nào? Có chu trình nào dài hơn 5 trong đồ thị không?
2. Một đồ thị có $\delta(G) = 1$. Chứng minh rằng nó có một đường đi với ít nhất một cạnh, và đưa ra một ví dụ không có chu trình.
3. Vẽ một đồ thị có ít nhất một cạnh trong đó không có hai đỉnh cùng bậc nào có một láng giềng chung.
:::

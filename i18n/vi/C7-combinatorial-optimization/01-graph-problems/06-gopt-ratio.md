---
title: "Khi câu trả lời tốt nhất nằm ngoài tầm với"
source: content/C7-combinatorial-optimization/01-graph-problems/06-gopt-ratio.md
source_hash: "9dd95fa5"
translator: agent
reviewed_by: ""
---

## Người gác trong các thị trấn

Một người gác ở một thị trấn trông mọi con đường có một đầu ở đó. Bao nhiêu thị trấn cần có người gác để con đường nào cũng được trông? Đây là câu hỏi về một [[vertex-cover|phủ đỉnh]] có kích thước nhỏ nhất trên bản đồ của @fig:gopt-opening. Hãy thử trước khi đọc tiếp.

Bài toán phủ đỉnh nhỏ nhất là NP-khó (@cor:ckl-clique-cover). Vì vậy với một đồ thị lớn, ta không trông đợi một thuật toán nhanh cho câu trả lời tốt nhất. Ta đòi hỏi ít hơn: một câu trả lời gần với câu trả lời tốt nhất, kèm theo chứng minh.

Đây là một phương pháp đơn giản. Lấy một con đường, đặt người gác ở *cả hai* đầu, và xóa mọi con đường lúc này đã được trông. Lặp lại cho đến khi không còn con đường nào. Trên bản đồ, hãy bắt đầu với BE. Khi đó AB, BC, BH, DE và EH cũng được trông. Tiếp theo lấy AC, và nó loại AH, CD và CF. Còn lại các con đường DG và FG. Lấy FG. Những người gác đứng ở A, B, C, E, F và G. Đó là sáu người gác, và câu trả lời tốt nhất là năm.

Phương pháp này tốn hai thị trấn cho một con đường, nhưng sự lãng phí có giới hạn. Các con đường BE, AC và FG không có đầu chung, nên nghiệm nào cũng cần ba người gác khác nhau cho chúng. Ta đã dùng đúng gấp đôi số này.

## Tỉ số

::: definition def:gopt-ratio (Tỉ số của một thuật toán) {lean="none: Mathlib không có thuật toán xấp xỉ"}
Xét một bài toán mà các thể hiện có chi phí không âm. Cho một thuật toán trả về một tập chấp nhận được $F$ với mỗi thể hiện có tập như vậy.

Với một bài toán cực tiểu hóa, thuật toán có *tỉ số* $\rho \ge 1$ nếu $c(F) \le \rho \cdot \operatorname{opt}$ với mỗi thể hiện như vậy. Với một bài toán cực đại hóa, nó có tỉ số $\rho$ với $0 < \rho \le 1$ nếu $c(F) \ge \rho \cdot \operatorname{opt}$ với mỗi thể hiện như vậy.
:::

Một thuật toán đa thức có tỉ số được chứng minh gọi là một *thuật toán xấp xỉ*. Một tỉ số nói điều gì, và không nói điều gì?

- Nó là một khẳng định về *mọi* thể hiện. Trên phần lớn các thể hiện, câu trả lời có thể tốt hơn nhiều so với tỉ số.
- Nó nói về chi phí, không nói về tập. Một phủ có tỉ số 2 có thể có rất ít thị trấn chung với một phủ nhỏ nhất.
- Nó chỉ đúng cho một bài toán. Các thị trấn nằm ngoài một phủ đỉnh tạo thành một tập độc lập (@prop:npc-cover-independent). Trên bản đồ, cặp ghép AH, BE, CF và DG cho một phủ gồm cả tám thị trấn. Tỉ số là $\frac85$, chấp nhận được với một phủ. Tập độc lập còn lại thì rỗng, trong khi tập lớn nhất có ba thị trấn. Vậy một tỉ số cho phủ đỉnh không cho tỉ số nào cho tập độc lập.

Đòi hỏi chi phí không âm là có lý do. Nếu giá trị tối ưu âm, thì $2 \operatorname{opt}$ nhỏ hơn $\operatorname{opt}$, và không câu trả lời nào có tỉ số 2.

::: theorem thm:gopt-vertex-cover-two (Một phủ từ một cặp ghép tối đại) {lean="none: Math3/C7/Ch01GraphProblems.lean sẽ phát biểu nó với SimpleGraph.vertexCoverNum"}
Cho $G$ là một đồ thị hữu hạn có $n$ đỉnh và $m$ cạnh, và $M$ là một cặp ghép của $G$ mà không thể thêm cạnh nào vào. Tập $X$ gồm các đầu mút của các cạnh của $M$ là một phủ đỉnh, và
$$
\lvert X \rvert = 2 \lvert M \rvert \le 2 \beta(G) .
$$
Một thuật toán xây dựng $M$ trong một lượt đi qua các cạnh cần $O(n + m)$ bước và có tỉ số 2 cho bài toán phủ đỉnh nhỏ nhất.
:::

::: proof
Cho $e$ là một cạnh không có đầu mút nào trong $X$. Khi đó $e$ không có đầu mút chung với cạnh nào của $M$, nên $M \cup \{e\}$ là một cặp ghép. Điều này trái với cách chọn $M$. Vậy mỗi cạnh có một đầu mút trong $X$. Các cạnh của $M$ không có đầu mút chung, nên $\lvert X \rvert = 2 \lvert M \rvert$. Mọi phủ đỉnh chứa một đầu mút của mỗi cạnh của $M$, và các đầu mút này khác nhau. Vậy $\lvert M \rvert \le \beta(G)$, đó chính là @prop:match-weak-duality.

Thuật toán đi qua danh sách các cạnh một lần. Nó lấy một cạnh nếu cả hai đầu mút chưa được đánh dấu, và đánh dấu hai đầu mút đó. Các dấu tốn $n$ bước lúc đầu, và mỗi cạnh tốn một số bước không đổi. Cuối cùng không thể thêm cạnh nào: khi thuật toán xét một cạnh, cạnh đó đã có hoặc vừa có một đầu mút được đánh dấu, và các dấu thì ở lại.
:::

Không chứng minh nào cho được một tỉ số nhỏ hơn với thuật toán này. Trong đồ thị có một cạnh, nó lấy hai đỉnh, mà một đỉnh là đủ. Trong @exr:gopt-cover-tight, bạn tìm các đồ thị với mọi số đỉnh chẵn mà ở đó tỉ số bằng 2 dù chọn cặp ghép nào. @fig:gopt-cover cho thấy bản đồ, ở đó cặp ghép BE, AC, FG cho sáu thị trấn so với năm.

::: figure fig:gopt-cover {fig=c7-gopt-cover width=0.95}
Hai phủ đỉnh của bản đồ, vẽ bằng các hình vuông tô đặc. Bên trái: các con đường đậm BE, AC và FG là một cặp ghép tối đại, và sáu đầu mút của chúng là một phủ. Bên phải: năm thị trấn A, B, C, E và G là một phủ nhỏ nhất.
:::

Một ý tưởng khác là luôn lấy trước thị trấn có nhiều con đường chưa được trông nhất. Trong @exr:gopt-greedy-cover, bạn chứng minh rằng phương pháp này không có tỉ số hằng nào cả. Khi mỗi thị trấn có một chi phí, các cặp người gác không còn dùng được, vì một đầu của một cạnh có thể đắt còn đầu kia rẻ. Chương 10 xét trường hợp này.

## Cận cho một số chưa biết

Chứng minh trên có một dạng sẽ trở lại trong cả tập sách. Ta không tính nhanh được $\beta(G)$, nên ta so sánh nó và $\lvert X \rvert$ với một số thứ ba, ở đây là kích thước của một cặp ghép. Số này nhiều nhất bằng $\beta(G)$, và thuật toán có liên hệ với nó. Một nguồn thường gặp của những số như vậy là một bài toán thứ hai, dễ hơn vì nó cho phép nhiều hơn.

::: definition def:gopt-relaxation (Bài toán nới lỏng của một bài toán) {lean="none: Mathlib không có bài toán tối ưu cùng với bài toán nới lỏng"}
Cho $P$ là bài toán cực tiểu hóa $f(x)$ trên mọi $x \in X$. Một **bài toán nới lỏng** của $P$ là một bài toán cực tiểu hóa $g(x)$ trên mọi $x \in Y$, trong đó $X \subseteq Y$ và $g(x) \le f(x)$ với mỗi $x \in X$. Với một bài toán cực đại hóa $P$, bài toán nới lỏng cực đại hóa $g$ trên $Y$, với $X \subseteq Y$ và $g(x) \ge f(x)$ với mỗi $x \in X$.
:::

Nếu $x \in X$ tối ưu với $P$, thì $x \in Y$, và giá trị nhỏ nhất của bài toán nới lỏng nhiều nhất là $g(x) \le f(x)$. Vậy bài toán nới lỏng của một bài toán cực tiểu hóa cho một cận dưới của giá trị tối ưu, và bài toán nới lỏng của một bài toán cực đại hóa cho một cận trên. Nếu $X$ rỗng thì không có gì để chặn. Nếu một nghiệm tối ưu $x$ của bài toán nới lỏng nằm trong $X$ và $g(x) = f(x)$, thì $x$ tối ưu với $P$.

Từ “nới lỏng” có một nghĩa khác trong các thuật toán đường đi ngắn nhất. Ở đó người ta nới lỏng một cạnh ([[edge-relaxation|phép nới lỏng]] trong D12), và việc này cải thiện một khoảng cách. Đó là một chuyện khác.

::: example ex:gopt-relaxations (Hai bài toán nới lỏng trên bản đồ)
*Lộ trình và mạng đường.* Cho $X$ là họ các lộ trình của tám thị trấn, và $Y$ là họ mọi tập cặp thị trấn nối tất cả các thị trấn với nhau. Mỗi lộ trình nối các thị trấn, nên $X \subseteq Y$, và các chi phí là như nhau. Chi phí nhỏ nhất trong $Y$ là 31: một cặp không có con đường nối thẳng có thể thay bằng các con đường của một đường đi ngắn nhất, nên dùng các cặp không tốt hơn dùng các con đường. Do đó mỗi lộ trình dài ít nhất 31 km. Lộ trình ngắn nhất dài 38 km. Một thay đổi nhỏ cho nhiều hơn. Một lộ trình bỏ đi một cặp của nó vẫn nối các thị trấn, và mỗi cặp có chi phí ít nhất 4, nên mỗi lộ trình dài ít nhất $31 + 4 = 35$ km.

*Phủ đỉnh và một bài toán quy hoạch tuyến tính.* Cho mỗi thị trấn $v$ một số $x_v$, với $x_v = 1$ nếu có người gác và $x_v = 0$ nếu không. Một phủ là một vectơ gồm các số không và số một với $x_u + x_v \ge 1$ cho mỗi con đường $uv$. Bây giờ hãy cho phép mọi số thực $x_v \ge 0$. Đây là một [[linear-program|bài toán quy hoạch tuyến tính]],
$$
\min \sum_{v} x_v \quad \text{với ràng buộc} \quad x_u + x_v \ge 1 \ \text{cho mỗi con đường } uv, \quad x \ge 0 .
$$
Vectơ với $x_v = \frac12$ cho mỗi thị trấn có giá trị 4. Không vectơ nào có giá trị nhỏ hơn: hãy cộng các bất đẳng thức của bốn con đường AH, BE, CF và DG, trong đó mỗi thị trấn có mặt đúng một lần. Vậy bài toán nới lỏng có giá trị 4, và nó chứng minh rằng một phủ có ít nhất bốn thị trấn.

Phủ nhỏ nhất có năm thị trấn, nên bài toán nới lỏng lệch 1 so với giá trị đúng. Giả sử bốn người gác là đủ. Tam giác BEH cần hai người trong số đó, và chu trình C, D, G, F cần hai người còn lại. Vậy A không có người gác, và các đỉnh kề B, C và H của nó thì có. Chu trình có một người gác ở C, nên người kia ở G. Khi đó không ai trông con đường DE.
:::

Một thuật toán có liên hệ với bài toán nới lỏng thì cũng có liên hệ với giá trị tối ưu. Giả sử một bài toán cực tiểu hóa có một bài toán nới lỏng với giá trị $r$, và thuật toán luôn trả về một tập với $c(F) \le \rho r$. Khi đó $c(F) \le \rho r \le \rho \operatorname{opt}$. Khi đọc về một tỉ số, hãy hỏi bất đẳng thức nào trong hai bất đẳng thức đã được chứng minh. Bất đẳng thức thứ nhất mạnh hơn. Nó còn nói rằng $\operatorname{opt} \le \rho r$, nên chính bài toán nới lỏng không bao giờ xa sự thật. Trong Chương 10, đây là con đường thông thường để đi đến một tỉ số.

Với một số bài toán, có một giới hạn mà không thuật toán đa thức nào có tỉ số tốt hơn được, trừ khi P bằng NP. Các chứng minh loại này thuộc về D14, và Chương 10 phát biểu một số kết quả.

::: check chk:gopt-ratio
1. Thuật toán của @thm:gopt-vertex-cover-two trả về một phủ gồm 100 đỉnh. Bạn biết gì về phủ nhỏ nhất?
2. Hãy cho một bài toán nới lỏng của câu hỏi ghép cặp, trong đó một thị trấn có thể không nằm trong cặp nào hoặc nằm trong nhiều cặp, nhưng số cặp là $n / 2$. Trên bản đồ, giá trị của nó là bao nhiêu?
3. Vì sao tỉ số so với $\operatorname{opt}$ không có ích cho một bài toán có chi phí âm?
:::

---
title: "Một chứng chỉ cho câu trả lời “không”"
source: content/C7-combinatorial-optimization/01-graph-problems/04-gopt-characterization.md
source_hash: "38c526f3"
translator: agent
reviewed_by: ""
---

## Hai câu trả lời, hai chứng chỉ

Bốn người xin bốn việc, và mỗi người làm được một số việc trong đó. Có thể cho tất cả đều có việc, mỗi người một việc khác nhau, không? Đây là câu hỏi về một [[perfect-matching|cặp ghép hoàn hảo]] trong một [[bipartite-graph|đồ thị hai phía]]. @fig:gopt-certificates có hai đồ thị như vậy. Hãy thử tìm một cặp ghép hoàn hảo trong mỗi đồ thị.

::: figure fig:gopt-certificates {fig=c7-gopt-certificates width=0.85}
Hai đồ thị hai phía với những người 1 đến 4 và các việc a đến d. Bên trái: các cạnh đậm là một cặp ghép hoàn hảo. Bên phải: những người 1, 2 và 3, vẽ bằng hình vuông, chỉ biết làm các việc a và b, cũng vẽ bằng hình vuông. Ba người không thể chia nhau hai việc, nên không có cặp ghép hoàn hảo nào.
:::

Nếu câu trả lời là “có”, một người bạn thuyết phục được bạn bằng bốn cạnh của một cặp ghép. Bạn kiểm tra rằng chúng nằm trong đồ thị và không có hai cạnh nào chung một đầu. Nếu câu trả lời là “không”, người bạn đó có thể đưa cho bạn xem 24 cách giao bốn việc cho bốn người, và một chỗ sai trong mỗi cách. Với ba mươi người thì không thể làm thế. Đồ thị bên phải có một lập luận hay hơn. Ba người mà cả thảy chỉ có hai việc làm được. Đó là một chứng chỉ cho câu trả lời “không”, và bạn kiểm tra nó trong vài bước.

Có phải câu trả lời “không” nào cũng có một lập luận ngắn như vậy? Với đồ thị hai phía thì đúng là thế. Định lý Hall (@thm:hall) nói: nếu không cặp ghép nào phủ hết phía $X$, thì có một tập $S \subseteq X$ với ít hơn $\lvert S \rvert$ đỉnh kề. Vì vậy một thuật toán luôn có thể đưa cho bạn một thứ mà bạn tự kiểm tra được, không cần tin vào thuật toán.

::: definition def:gopt-good-characterization (Đặc trưng tốt) {lean="none: Mathlib không có lớp độ phức tạp NP"}
Một câu hỏi với hai câu trả lời “có” và “không” có một **đặc trưng tốt** nếu có hai thuật toán đa thức, một bộ kiểm tra cho “có” và một bộ kiểm tra cho “không”, sao cho

1. với mỗi thể hiện có câu trả lời “có”, và chỉ với các thể hiện đó, có một chứng chỉ kích thước đa thức mà bộ kiểm tra thứ nhất chấp nhận;
2. với mỗi thể hiện có câu trả lời “không”, và chỉ với các thể hiện đó, có một chứng chỉ kích thước đa thức mà bộ kiểm tra thứ hai chấp nhận.
:::

Nói theo D12, câu hỏi này thuộc NP và cũng thuộc coNP (@def:npc-class-np, @def:npc-class-conp). Định nghĩa nói rằng có các chứng chỉ ngắn. Nó không nói cách tìm ra chúng.

Mỗi câu hỏi thuộc P đều có đặc trưng tốt: bộ kiểm tra bỏ qua chứng chỉ và tự giải thể hiện. Chiều ngược lại là một câu hỏi còn mở. Chưa ai chứng minh được rằng mỗi câu hỏi có đặc trưng tốt đều có một thuật toán đa thức, và cũng chưa ai chứng minh được điều trái lại. Với nhiều bài toán của tập sách này, một đặc trưng tốt có trước thuật toán đa thức, hoặc xuất hiện cùng lúc với nó. Nhưng đó chỉ là một gợi ý. Câu hỏi một số nguyên có ước số nào nằm giữa 2 và $t$ hay không có một đặc trưng tốt, mà chưa có thuật toán đa thức nào được biết cho nó.

## Giá trị

Một giá trị tối ưu cho ta các câu hỏi thuộc loại này. Có tập chấp nhận được nào với chi phí nhiều nhất $t$ không? Một tập chấp nhận được là chứng chỉ cho “có”, nếu một thuật toán đa thức kiểm tra được quy tắc của họ. Với “không”, ta cần một lập luận cho thấy mỗi tập chấp nhận được có chi phí lớn hơn $t$. Trong @sec:gopt-opening, bạn đã thấy những lập luận như vậy cho đường đi, mạng đường và cách ghép cặp.

Một định lý nói rằng một giá trị lớn nhất bằng một giá trị nhỏ nhất cho ta chứng chỉ của mọi thể hiện cùng một lúc. Chẳng hạn, trong một đồ thị hai phía, kích thước lớn nhất $\nu(G)$ của một cặp ghép bằng kích thước nhỏ nhất $\beta(G)$ của một phủ đỉnh (@thm:konig). Nếu ai đó khẳng định rằng không có cặp ghép nào có $t + 1$ cạnh, thì một phủ đỉnh gồm $t$ đỉnh chứng minh điều đó. Bộ kiểm tra xét mỗi cạnh một lần.

Với lộ trình, chưa có định lý nào như vậy được biết. Một lộ trình 38 km là chứng chỉ cho “có một lộ trình dài nhiều nhất 38 km”. Với “không có lộ trình nào dài nhiều nhất 37 km”, chưa ai biết một loại chứng chỉ ngắn dùng được cho mọi bản đồ. Nếu có một loại như vậy, thì NP và coNP sẽ bằng nhau. Lý do là bài toán này [[np-complete|NP-đầy đủ]]. Qua phép quy dẫn, một chứng chỉ cho câu trả lời “không” của lộ trình sẽ cho một chứng chỉ cho câu trả lời “không” của mỗi bài toán trong NP. Phần lớn các chuyên gia không trông đợi điều này.

## Hệ bất đẳng thức

Bất đẳng thức tuyến tính có đặc trưng tốt, và Chương 2 xây dựng trên điều đó. Hãy xét hệ
$$
3x + y \le 4, \qquad -x - 2y \le -5, \qquad -x + y \le 1 .
$$
Nó có nghiệm không? Nhân bất đẳng thức thứ nhất với 3, thứ hai với 4, thứ ba với 5, rồi cộng lại. Vế trái là $(9 - 4 - 5) x + (3 - 8 + 5) y = 0$, và vế phải là $12 - 20 + 5 = -3$. Vậy một nghiệm sẽ cho $0 \le -3$. Hệ không có nghiệm, và ba hệ số nhân $(3, 4, 5)$ là chứng chỉ.

Theo bổ đề Farkas, mọi hệ vô nghiệm đều có các hệ số nhân như vậy (@cor:cvxs-farkas-inequalities). Còn lại một câu hỏi. Có các hệ số nhân là những số ngắn không? Và nếu hệ có nghiệm, thì có một nghiệm gồm những số ngắn không? Bổ đề tiếp theo trả lời cả hai câu.

::: lemma lem:gopt-short-solution (Một nghiệm không âm ngắn) {lean="none: Mathlib không có cận cho kích thước nghiệm của một hệ tuyến tính"}
Cho $M$ là một ma trận hữu tỉ cỡ $p \times q$ và $d \in \mathbb{Q}^p$. Nếu hệ $Mw = d$, $w \ge 0$ có một nghiệm thực, thì nó có một nghiệm hữu tỉ với nhiều nhất $p$ tọa độ khác không, và mỗi tọa độ đó là thương của hai định thức con của $[M \mid d]$. Nói riêng, kích thước của nghiệm này không vượt quá một đa thức theo kích thước của $M$ và $d$.
:::

::: proof
Nếu $d = 0$, hãy lấy $w = 0$. Cho $d \ne 0$. Hệ nói rằng $d$ là một tổ hợp của các cột của $M$ với các hệ số không âm. Theo định lý Carathéodory cho nón (@lem:cvxs-caratheodory-cone), $d$ là một tổ hợp như vậy của các cột độc lập tuyến tính. Giả sử có $k$ cột như thế. Khi đó $k \le p$, và $k$ hàng nào đó của các cột này tạo thành một ma trận khả nghịch $M'$. Các hệ số, $k$ số cả thảy, là nghiệm của hệ vuông với ma trận $M'$ và các hàng tương ứng của $d$. Theo quy tắc Cramer (@cor:cramer), chúng là thương của các định thức con của $[M \mid d]$, nên chúng hữu tỉ. Mọi tọa độ khác bằng 0.

Để có kích thước, hãy nhân $M$ và $d$ với tích của tất cả các mẫu số của chúng. Các nghiệm không đổi, các phần tử bây giờ là số nguyên với số bit đa thức, và @eq:gopt-det-size chặn các định thức con.
:::

::: proposition prop:gopt-lp-certificate (Chứng chỉ cho một hệ bất đẳng thức) {lean="none: Mathlib không có cận cho kích thước nghiệm của một hệ tuyến tính"}
Cho $A$ là một ma trận hữu tỉ cỡ $m \times n$, $b \in \mathbb{Q}^m$, và $L$ là kích thước của $A$ và $b$. Có một đa thức $q$, như nhau với mọi $A$ và $b$, sao cho đúng một trong hai trường hợp sau xảy ra.

1. Có một vectơ $x \in \mathbb{Q}^n$ kích thước nhiều nhất $q(L)$ với $Ax \le b$.
2. Có một vectơ $u \in \mathbb{Q}^m$ kích thước nhiều nhất $q(L)$ với $u \ge 0$, $A^{\mathsf T} u = 0$ và $b^{\mathsf T} u = -1$, và nhiều nhất $n + 1$ tọa độ của $u$ khác 0.

Vậy câu hỏi “$Ax \le b$ có nghiệm không?” có một đặc trưng tốt với dữ liệu hữu tỉ.
:::

::: proof
Hai trường hợp không thể cùng xảy ra, vì $u \ge 0$ và $Ax \le b$ sẽ cho $0 = u^{\mathsf T} A x \le u^{\mathsf T} b = -1$.

*Trường hợp 1.* Cho $Ax \le b$ có một nghiệm thực $x$. Viết $x = y - z$ với $y, z \ge 0$, và đặt $s = b - Ax \ge 0$. Khi đó $w = (y, z, s)$ là nghiệm của
$$
[\,A \mid -A \mid I\,]\, w = b, \qquad w \ge 0 .
$$
Theo @lem:gopt-short-solution, hệ này có một nghiệm ngắn $(y', z', s')$. Đặt $x' = y' - z'$. Khi đó $A x' = b - s' \le b$, và $x'$ ngắn.

*Trường hợp 2.* Cho $Ax \le b$ vô nghiệm. Theo @cor:cvxs-farkas-inequalities, có một vectơ $u \ge 0$ với $A^{\mathsf T} u = 0$ và $b^{\mathsf T} u < 0$. Chia $u$ cho $-b^{\mathsf T} u$ để có $b^{\mathsf T} u = -1$. Bây giờ $u$ là một nghiệm không âm của một hệ $n + 1$ phương trình, với ma trận $\begin{bmatrix} A^{\mathsf T} \\ b^{\mathsf T} \end{bmatrix}$ và vế phải $(0, \dots, 0, -1)$. Lại áp dụng @lem:gopt-short-solution.

Với mỗi trường hợp, một bộ kiểm tra nhân các ma trận có phần tử ngắn rồi so sánh, và việc này cần thời gian đa thức.
:::

Chứng minh không đặt điều kiện nào lên hình dạng của tập nghiệm. Chẳng hạn, một mình bất đẳng thức $x_1 + x_2 \le 1$ mô tả một nửa mặt phẳng, và nửa mặt phẳng thì không có góc. Mẹo viết $x = y - z$ vẫn tìm được một nghiệm ngắn ở đó.

Trong ví dụ, $b^{\mathsf T} u = -3$ với $u = (3, 4, 5)$, nên vectơ của mệnh đề là $(1, \frac43, \frac53)$. Cả ba hệ số nhân đều cần, và $n + 1 = 3$.

Khi các ẩn phải nguyên, tình hình thay đổi. Một hệ $Ax \le b$ với $x \in \mathbb{Z}^n$ có thể có nghiệm hữu tỉ mà không có nghiệm nguyên, và khi đó không có vectơ $u$ nào như trong trường hợp 2. Với hệ nguyên, chưa ai biết một chứng chỉ ngắn cho “không”. Trong @exr:gopt-integer-np, bạn chứng minh nửa dễ: khi các ẩn có một cận, câu trả lời “có” có một chứng chỉ ngắn.

::: check chk:gopt-characterization
1. Trong đồ thị bên phải của @fig:gopt-certificates, phủ đỉnh nào gồm ba đỉnh cho thấy không cặp ghép nào có bốn cạnh?
2. Hãy tìm một chứng chỉ cho “không” của hệ $x + y \le 1$, $-x \le -1$, $-y \le -1$.
3. Một chương trình nói “không có cặp ghép hoàn hảo” mà không nêu lý do. Nếu đồ thị là hai phía, bạn đòi hỏi nó đưa ra điều gì?
:::

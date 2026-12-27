---
title: "Cột mốc"
source: content/C7-combinatorial-optimization/12-travelling-salesman/05-trsp-milestone.md
source_hash: "878a7618"
translator: agent
reviewed_by: ""
---

Thuật toán của Mục 12.3 không bao giờ giải một bài toán quy hoạch tuyến tính. Nó tìm một cây và một cặp ghép. Bây giờ ta chứng minh rằng lộ trình của nó gần với giá trị $\operatorname{sub}$ của bài toán nới lỏng theo lộ trình con. Điều này mạnh hơn một so sánh với $\operatorname{opt}$, vì $\operatorname{sub} \le \operatorname{opt}$. Và nó nói một điều về chính bài toán quy hoạch: giá trị của nó không bao giờ xa sự thật.

Trong Mục 12.3 ta đã tách một lộ trình tốt nhất ra. Nó cho ta một cây, và nó cho ta hai cặp ghép. Một nghiệm $x$ của bài toán nới lỏng không phải là một lộ trình, và nó có thể có các phân số. Ta cần hai cách khác để tách $x$ ra. Cả hai đến từ các định lý về đa diện mà ta đã chứng minh.

## Một điểm có các giá trị một nửa

::: example ex:trsp-prism (Hình lăng trụ)
Lấy hai tam giác 0, 1, 2 và 3, 4, 5 và ba cạnh 03, 14 và 25 giữa chúng. Mỗi cạnh trong chín cạnh này có chi phí 1, và các cặp khác có chi phí bằng độ dài của một đường đi ngắn nhất. Đặt $x_e = 1$ trên ba cạnh giữa hai tam giác và $x_e = \frac12$ trên sáu cạnh của hai tam giác. Mỗi đỉnh có tổng $1 + \frac12 + \frac12 = 2$. Một lát cắt quanh một đỉnh có giá trị 2, một lát cắt quanh hai đỉnh có giá trị ít nhất 2, và một lát cắt quanh ba đỉnh có giá trị ít nhất 3. Vậy $x$ là một nghiệm của bài toán nới lỏng với $cx = 3 + 6 \cdot \frac12 = 6$.

*Cây.* Một cây khung có năm cạnh, nhưng $x$ có tổng 6. Vậy ta lấy $\frac56 x$, có tổng 5. Trong @fig:trsp-milestone, nó được viết thành một tổ hợp lồi của sáu cây khung. Mỗi cây có chi phí 5, và $\frac56 cx = 5$.

*Cặp ghép.* Cây với các cạnh 02, 14, 25, 34, 45 có bậc lẻ tại các đỉnh 0, 1, 3 và 4. Để sửa các đỉnh này, ta cần có cạnh trong mỗi lát cắt mà mỗi phía có một số lẻ đỉnh trong bốn đỉnh này. Lấy $\frac12 x$, với $\frac12$ và $\frac14$ trên các cạnh. Mỗi lát cắt của $x$ có giá trị ít nhất 2, nên mỗi lát cắt của $\frac12 x$ có giá trị ít nhất 1. Theo @thm:mpol-t-join, điều này là đủ cho một tổ hợp lồi của các tập nối. Chi phí của $\frac12 x$ là 3, và thực ra hai cạnh, 03 và 14, là đủ.
:::

::: figure fig:trsp-milestone {fig=c7-trsp-milestone width=0.98}
Hai cách dùng điểm $x$ của hình lăng trụ. (a) Điểm $x$, với 1 trên các cạnh đậm và $\frac12$ trên các cạnh mảnh. (b) Điểm $\frac56 x$ là một tổ hợp lồi của sáu cây khung. Số ở dưới mỗi cây là trọng số của nó. (c) Điểm $\frac12 x$ có giá trị ít nhất 1 trên mỗi lát cắt. Các hình vuông là các đỉnh lẻ của cây thứ hai, và đường cong nét đứt là một lát cắt có một trong các đỉnh này ở phía trong.
:::

Bạn có thể kiểm tra tổ hợp lồi này bằng tay. Mỗi cạnh trong ba cạnh giữa hai tam giác phải có tổng trọng số $\frac56 = \frac{10}{12}$. Cạnh 03 nằm trong mọi cây trừ cây thứ hai, cây này có trọng số $\frac{2}{12}$. Như vậy là đúng.

## Định lý

::: theorem thm:trsp-milestone (Wolsey 1980, Shmoys và Williamson 1990) {lean="none: Mathlib không có đa diện cây khung và không có T-nối; các phép thử Go kiểm tra cận cho các điểm ngẫu nhiên"}
Cho $c$ là các chi phí của một thể hiện của bài toán người du lịch mêtric với $n \ge 3$ đỉnh, và cho $\operatorname{sub}$ là giá trị của bài toán nới lỏng theo lộ trình con của nó. Lộ trình của @alg:trsp-christofides có chi phí nhiều nhất là
$$ \Bigl( \frac32 - \frac1n \Bigr) \operatorname{sub} . $$ {#eq:trsp-milestone}
Vậy $\operatorname{sub} \le \operatorname{opt} \le ( \frac32 - \frac1n ) \operatorname{sub}$.
:::

::: proof
Cho $x$ là một nghiệm tốt nhất của bài toán nới lỏng, tức là $cx = \operatorname{sub}$. Gọi $G$ là đồ thị đầy đủ trên $V$. Với một tập $U$, gọi $E[U]$ là tập các cạnh có cả hai đầu mút trong $U$. Cộng các phương trình $x(\delta(v)) = 2$ trên mọi $v \in U$. Mỗi cạnh trong $E[U]$ được đếm hai lần, và mỗi cạnh trong $\delta(U)$ một lần. Vậy
$$ 2 x(E[U]) + x(\delta(U)) = 2 \lvert U \rvert \qquad \text{với mỗi } U \subseteq V . $$ {#eq:trsp-inside}

*Bước 1: cây có chi phí nhiều nhất là $\frac{n-1}{n} cx$.* Đặt $z = \frac{n-1}{n} x$. Ta chứng minh rằng $z$ nằm trong đa diện cây khung của $G$. Theo @thm:spst-tree-polytope, ta phải kiểm tra ba điều.

- Ta có $z \ge 0$.
- Với $U = V$, lát cắt rỗng, nên @eq:trsp-inside cho $x(E) = n$ và $z(E) = n - 1$.
- Với $\emptyset \neq U \subsetneq V$, ta có $x(\delta(U)) \ge 2$. Vậy @eq:trsp-inside cho $x(E[U]) \le \lvert U \rvert - 1$. Thừa số $\frac{n-1}{n}$ nhỏ hơn 1, nên cũng có $z(E[U]) \le \lvert U \rvert - 1$.

Vậy $z$ là một tổ hợp lồi của các vectơ liên thuộc của các cây khung. Theo @prop:pldy-linear-over-hull, có một cây khung với chi phí nhiều nhất là $cz$. Cây $T$ của thuật toán là một cây rẻ nhất, nên $c(T) \le cz = \frac{n-1}{n} \, cx$.

*Bước 2: cặp ghép có chi phí nhiều nhất là $\frac12 cx$.* Gọi $S$ là tập các đỉnh có bậc lẻ trong $T$. Ta không biết đó là tập nào, và ta không cần biết. Điểm $\frac12 x$ không âm, và $\frac12 x(\delta(U)) \ge 1$ với mỗi $U$ thỏa mãn $\emptyset \neq U \subsetneq V$. Nếu $\lvert U \cap S \rvert$ lẻ, thì $U$ không rỗng, và $U \neq V$ vì $\lvert S \rvert$ chẵn. Vậy $\frac12 x$ thỏa mãn hệ @eq:mpol-join-system với tập $S$ ở vị trí của $T$. Vì $c \ge 0$, @thm:mpol-t-join cho một $S$-nối $J$ với $c(J) \le \frac12 cx$.

Còn phải so sánh tập nối này với cặp ghép $M$. Theo @thm:wmat-t-join, một $S$-nối rẻ nhất có chi phí bằng một cặp ghép hoàn hảo rẻ nhất trên $S$ khi lấy các khoảng cách $d(s, t)$ của $G$ làm chi phí. Bất đẳng thức tam giác nói rằng không đường đi nào trong $G$ từ $s$ đến $t$ rẻ hơn cạnh $st$, nên $d(s, t) = c(st)$. Vậy $M$ là một cặp ghép như vậy, và $c(M) \le c(J) \le \frac12 cx$.

*Bước 3: cộng lại.* Chu trình Euler có chi phí $c(T) + c(M)$, và các lối tắt không làm nó đắt hơn (@lem:trsp-shortcut). Vậy lộ trình có chi phí nhiều nhất là
$$ \frac{n-1}{n} \, cx + \frac12 \, cx = \Bigl( \frac32 - \frac1n \Bigr) \operatorname{sub} . $$
Lộ trình cũng có chi phí ít nhất là $\operatorname{opt}$. Điều này chứng minh dòng cuối cùng.
:::

Đây là cột mốc của tập này. Hãy xem chứng minh dùng những gì. Đa diện cây khung đến từ thuật toán tham lam trong Chương 3. Tập đa diện $T$-nối có cùng chứng minh với đa diện của các cặp ghép hoàn hảo trong Chương 6, bằng cách co một phía của lát cắt. Bản thân cặp ghép đến từ thuật toán Edmonds trong Chương 5, và chu trình Euler đến từ D1. Mỗi mảnh nói về một bài toán dễ, và cùng nhau chúng đo được một bài toán khó.

## Chứng minh không làm những gì

*Không ai viết ra các tổ hợp lồi.* Ta đã dùng việc $z$ là một tổ hợp lồi của các cây và việc có một tập nối với chi phí nhiều nhất là $\frac12 cx$. Ta chưa bao giờ tính một tổ hợp nào trong số đó. Các định lý về đa diện nói rằng chúng tồn tại, và sau đó thuật toán tìm một cây và một cặp ghép ít nhất cũng tốt như thế.

*Hai bước không biết gì về nhau.* Bước 2 dùng được cho mỗi cây $T$, vì $\frac12 x$ lớn trên mọi lát cắt. Như thế là hào phóng. Một lát cắt có số chẵn đỉnh lẻ ở mỗi phía không cần cạnh nào của tập nối. Nếu ta có thể chọn một cây có nhiều lát cắt như vậy trong số các lát cắt với $x(\delta(U)) = 2$, thì một điểm nhỏ hơn $\frac12 x$ là đủ. Ý tưởng này dẫn xuống dưới $\frac32$, và Mục 12.9 nói xuống được bao xa.

*Bất đẳng thức tam giác được dùng ở hai chỗ.* Nó được dùng cho các lối tắt và cho đẳng thức $d(s, t) = c(st)$. Bước 1 không cần nó, và bước này đúng với mọi chi phí, kể cả các chi phí âm.

*Các phương trình bậc được dùng trong bước 1.* Mục 3.6 có một bài toán nới lỏng yếu hơn cho các cây khung, chỉ với các lát cắt. Chứng minh cần các bất đẳng thức $x(E[U]) \le \lvert U \rvert - 1$, và chúng suy ra từ các lát cắt cùng với các bậc.

## Một con số cho mỗi lần chạy

Định lý cho $\operatorname{opt} / \operatorname{sub} \le \frac32 - \frac1n$ với mỗi thể hiện. Cận trên nhỏ nhất của các thương này là *khe nguyên* (integrality gap) của bài toán nới lỏng, nên khe này nhiều nhất là $\frac32$. Có một cách dùng thứ hai thực tế hơn. Sau một lần chạy, bạn có một lộ trình $C$ và số $\operatorname{sub}$, và $c(C) / \operatorname{sub}$ là một tỉ số cho riêng thể hiện này. Trên bản đồ, nó là $\frac{42}{38} \approx 1.105$, và định lý bảo đảm $\frac{11}{8} = 1.375$. Với 40 thị trấn ngẫu nhiên của Mục 12.9, chương trình tìm được $5469 : 5075.5 \approx 1.078$.

::: check chk:trsp-milestone
1. Với một lộ trình $x$ qua năm đỉnh, hãy viết $\frac45 x$ thành một tổ hợp lồi của các cây khung.
2. Bước 2 dùng việc $\lvert S \rvert$ chẵn ở đâu?
3. Cho $n = 4$ và $x_e = \frac23$ với cả sáu cặp. Kiểm tra bất đẳng thức cho $z = \frac34 x$ và một tập $U$ có ba đỉnh.
4. Một lần chạy trả về một lộ trình dài 1300 km cho 100 thị trấn, và $\operatorname{sub} = 1250$. Bạn có những cận nào cho $\operatorname{opt}$? @eq:trsp-milestone thêm được gì?
:::

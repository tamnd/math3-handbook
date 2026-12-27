---
title: "Lời giải"
source: content/C7-combinatorial-optimization/03-paths-trees/solutions.md
source_hash: "f1350c58"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:spst-opening
1. G treo ở độ sâu 17. Nút D bây giờ ở $\min(6 + 7, 9 + 4) = 13$, và G ở $\min(13 + 4, 11 + 6) = 17$. Có bốn đường đi ngắn nhất: A, C, D, G và A, B, E, D, G và A, H, E, D, G và A, C, F, G.
2. Có, mỗi con đường dài ít nhất bằng hiệu của hai số ở hai đầu nó. Danh sách này chứng minh rằng không đường đi nào từ A đến G ngắn hơn 13. Điều đó đúng, nhưng không phải là cận tốt nhất.
3. Mọi độ sâu giảm một nửa, và vẫn những dây ấy căng.
:::

::: answer chk:spst-potentials
1. Với A, H, E, D, G, các chi phí rút gọn là 2, 0, 0, 0, có tổng 2, và đường đi dài 17 km. Với cung từ D đến C, chi phí rút gọn là $5 + 11 - 6 = 10$.
2. Các cung đòi hỏi $\pi(w) - \pi(v) \le 3$ và $\pi(v) - \pi(w) \le -2$. Vậy hiệu là một số bất kỳ từ 2 đến 3. Với chi phí $-4$, hiệu phải nhiều nhất bằng 3 và ít nhất bằng 4, điều này không thể được. Hai cung tạo thành một chu trình có chi phí $-1$.
3. Chỉ A, C, D và G. Mỗi thị trấn $v$ đã hoàn tất có $\delta(A, v) + \delta(v, G) \le 15$, nên nó nằm trên một đường đi ngắn nhất, và chỉ có một đường như vậy. Ở mỗi thời điểm, chỉ một thị trấn đang mở có tổng 15, nên quy tắc khi bằng nhau không có ảnh hưởng gì.
:::

::: answer chk:spst-cut-packing
1. Lấy các tầng theo khoảng cách từ A, cho đến 9: năm lần $\{A\}$, một lần $\{A, B, H\}$ và ba lần $\{A, B, C, H\}$.
2. Nhiều nhất hai lát cắt có thể chứa một cung có độ dài $2.5$. Vậy phép xếp nguyên có cùng cận như với các độ dài được làm tròn xuống, tức là 2 cho các con đường 4 và 5 km và 3 cho các con đường 6 km. Với các độ dài ấy, khoảng cách là $3 + 2 + 2 = 7$, nên xếp vừa 7 lát cắt. Với các trọng số thực, tổng lớn nhất là khoảng cách $7.5$.
3. Ba lần $\{A\}$, ba lần $\{A, B, H\}$, một lần $\{A, B, C, H\}$, hai lần $\{A, B, C, E, H\}$, hai lần $\{A, B, C, E, F, H\}$ và bốn lần tập mọi thị trấn trừ G. Tất cả là 15 lát cắt.
:::

::: answer chk:spst-mean-cycle
1. Chu trình $c, d$ bây giờ có trung bình $4/2 = 2$. Vậy $\mu^* = 5/3$, từ chu trình $a, b, c$.
2. Đó là chi phí của một cạnh rẻ nhất. Hai cung của cạnh này tạo thành một chu trình có trung bình ấy, và trung bình của một chu trình bất kỳ ít nhất bằng chi phí nhỏ nhất của các cung của nó.
3. Tìm một chu trình có trung bình nhỏ nhất cho các chi phí $-c$.
:::

::: answer chk:spst-tree-polytope
1. Bất đẳng thức cho $U = \{B, E, H\}$: tổng của ba con đường trong đó là 3, còn $\lvert U \rvert - 1 = 2$.
2. Các con đường BE, BH, DE, DG và FG dài 4 km và không tạo thành chu trình. Cùng với AB và BC, chúng tạo thành một cây dài 30 km. Lấy $z_V = 5$ và $z_U = -1$ cho $U = \{B, D, E, F, G, H\}$. Giá trị là $5 \cdot 7 - 1 \cdot 5 = 30$. Ở ngoài $U$, mỗi con đường dài ít nhất 5 km, còn ở trong thì ít nhất 4 km.
3. Nó suy ra được từ các bất đẳng thức khác. Một khuyên tại $v$ có $x_e = 0$, từ $U = \{v\}$. Với một cạnh khác và $n \ge 3$, lấy $U$ là tập hai đầu của $e$. Khi đó $x_e \le x(E[U]) \le 1$. Với $n = 2$, ta có $x(E) = 1$.
:::

::: answer chk:spst-cut-relaxation
1. Giá trị đó là $\frac n2$. Vectơ có $x_e = \frac{1}{n-1}$ chấp nhận được, vì một tập có $k$ đỉnh có $k(n-k) \ge n - 1$ cạnh đi qua ranh giới của nó. Giá trị của vectơ là $\frac{n(n-1)}{2} \cdot \frac{1}{n-1} = \frac n2$. Nghiệm đối ngẫu $y_{\{v\}} = \frac12$ có cùng giá trị.
2. Khi bỏ cạnh $e$, cây tách thành hai phần. Lát cắt giữa hai phần chỉ chứa $e$, nên $x_e \ge 1$ với mỗi cạnh. Do đó giá trị là $c(E)$. Với tam giác, bài toán nới lỏng có giá trị $\frac32$, còn một cây khung tốn 2.
3. $19 \le 31 \le 2 \cdot \frac78 \cdot 19 = 33.25$.
:::

::: answer chk:spst-arborescences
1. Cây có hướng từ gốc với $r \to 2$, $2 \to 3$, $3 \to 1$ và $3 \to 4$ vẫn là một cây rẻ nhất. Sau phép co thứ nhất, cung rẻ nhất đi vào $w$ là $4 \to w$ với chi phí $5 - 2 = 3$, và nó tạo thành một chu trình với $w \to 4$. Phép co thứ hai cho $r \to 2$ chi phí $4 - 3 = 1$. Vậy $y_{\{1\}} = 3$, $y_{\{2\}} = 2$, $y_{\{3\}} = 1$, $y_{\{4\}} = 4$, $y_{\{1,2,3\}} = 3$ và $y_{\{1,2,3,4\}} = 1$, có tổng 14.
2. Mỗi cây có hướng từ gốc có đúng một cung đi vào $v$. Vậy mỗi cây tốn thêm 1, và các cây rẻ nhất vẫn như cũ.
3. Ở bước cuối của @eq:spst-arborescence-bound. Một cây có hướng từ gốc có thể đi vào một tập có từ hai đỉnh trở lên nhiều lần. Khi đó bất đẳng thức cần $y_U \ge 0$.
:::

::: answer chk:spst-disjoint
1. Một. Bây giờ chỉ cung $2 \to 1$ đi vào $\{1\}$, nên không thể có hai cây. Các cung $r \to 2$, $2 \to 1$, $1 \to 3$ tạo thành một cây.
2. Ba. Ba bản sao của đường đi $r$, 1, 2, 3 là các cây có hướng từ gốc không có cung chung. Không thể có nhiều hơn, vì chỉ có ba cung đi vào $\{1\}$.
3. Lấy các đỉnh $r$, 1, 2, các cung $r \to 1$ và $2 \to 1$, và hai cung $1 \to 2$. Hai cung đi vào 1 và hai cung đi vào 2, nhưng chỉ một cung đi vào $\{1, 2\}$.
:::

::: answer chk:spst-computing
1. Có. Danh sách này chấp nhận được, vì nó là trung bình của hai danh sách chấp nhận được. Đường đi có chi phí 15, và $15 - 0 = 15$.
2. Chứng minh tính tối ưu chỉ dùng các bất đẳng thức và hai tổng, và bộ kiểm tra thử tất cả những điều đó. $\pi$ đến từ đâu không quan trọng.
3. $7 \cdot 9 = 63 > 12 \cdot 5 = 60$, nên $12/9$ là trung bình nhỏ hơn.
:::

## Bài tập

::: solution exr:spst-one-negative
Đường đi $s, a, b, t$ tốn $2 + 3 + 2 = 7$. Các khoảng cách từ $s$ là $\pi(s) = 0$, $\pi(a) = 2$, $\pi(b) = 5$ và $\pi(t) = 7$. Chúng tạo thành một thế chấp nhận được: cung $s \to b$ có $5 \le 6$, cung $b \to a$ có $2 - 5 = -3 \le -2$, và $a \to t$ có $5 \le 7$. Các cung $s \to a$, $a \to b$ và $b \to t$ chặt. Vậy không đường đi nào tốn ít hơn 7.
:::

::: solution exr:spst-mean-shift
Trung bình của mỗi chu trình tăng 1, nên $\mu^*$ tăng 1, và các chu trình có trung bình nhỏ nhất vẫn như cũ. Các đường đi ngắn nhất có thể thay đổi, vì một đường đi có nhiều cung hơn thì tăng nhiều hơn. Nếu $s \to a$ và $a \to t$ tốn 1 và $s \to t$ tốn $2.5$, thì đường đi qua $a$ ngắn nhất. Sau khi thay đổi, nó tốn 4, còn cung đơn lẻ tốn $3.5$.
:::

::: solution exr:spst-two-guesses
Cả hai đều được phép. Cả hai bằng 0 tại $t$. Một bước làm ước đoán thứ nhất thay đổi đúng 1, lên hoặc xuống. Nó làm khoảng cách theo đường thẳng thay đổi nhiều nhất 1, theo bất đẳng thức tam giác. Khoảng cách từ $s$ đến $t$ là 20, và $(-1, 0)$ có khoảng cách 1 từ $s$. Ở đó ước đoán thứ nhất là $11 + 10 = 21$, và $1 + 21 > 20$, nên theo @thm:spst-astar điểm này không bao giờ được hoàn tất. Ước đoán thứ hai là $\sqrt{11^2 + 10^2} = \sqrt{221} < 15$, và $1 + 15 < 20$, nên điểm này được hoàn tất.

Lưới có vô hạn điểm, nhưng chỉ những điểm có $\delta(s, v) \le 20$ mới có ảnh hưởng.
:::

::: solution exr:spst-k4
Các góc là các cây khung, và có $4^2 = 16$ cây (@thm:cayley-formula). Bốn cây trong số đó là hình sao. Mỗi tam giác trong ba tam giác đi qua tâm chứa hai cạnh của hình sao, nên ba bất đẳng thức chặt. Mười hai cây còn lại là các đường đi có ba cạnh. Một đường đi $a, b, c, d$ có hai cạnh trong mỗi tam giác $abc$ và $bcd$ và một cạnh trong các tam giác khác. Vậy hai bất đẳng thức chặt.
:::

::: solution exr:spst-max-potential
1. Cho $\pi_1$ và $\pi_2$ chấp nhận được, và cho $a = (v, w)$ là một cung. Khi đó $\pi_i(w) \le \pi_i(v) + c(a) \le \max(\pi_1(v), \pi_2(v)) + c(a)$ với $i = 1, 2$, nên giá trị lớn nhất chấp nhận được. Với giá trị nhỏ nhất, cho $i$ là chỉ số có giá trị nhỏ hơn tại $v$. Khi đó $\min(\pi_1(w), \pi_2(w)) \le \pi_i(w) \le \pi_i(v) + c(a)$.
2. Cộng các bất đẳng thức dọc theo một đường đi ngắn nhất từ $s$ đến $v$ cho $\pi(v) \le \delta(s, v)$. Dọc theo một đường đi ngắn nhất từ $v$ đến $t$, ta được $\pi(t) - \pi(v) \le \delta(v, t)$, nên $\pi(v) \ge \delta(s, t) - \delta(v, t)$. Bản thân hai cận này là các thế chấp nhận được có đúng các giá trị cần thiết tại $s$ và $t$. Đó là hai hình của @fig:spst-opening.
:::

::: solution exr:spst-ratio
Cho $\lambda^*$ là thương nhỏ nhất. Với một số $\lambda$, các chi phí $c - \lambda \tau$ có một chu trình âm khi và chỉ khi $\lambda^* < \lambda$. Mỗi thương nằm giữa $-C$ và $C$, vì $\lvert c(C') \rvert \le C \lvert C' \rvert \le C \tau(C')$ với mỗi chu trình $C'$. Hai thương khác nhau có mẫu số nhiều nhất bằng $nT$, nên chúng cách nhau ít nhất $1/(nT)^2$.

Bắt đầu với khoảng từ $-C$ đến $C + 1$. Với $\lambda = C + 1$, phép thử cho một chu trình nào đó. Sau đó cứ thử điểm giữa hết lần này đến lần khác, và giữ lại nửa có chứa $\lambda^*$. Vậy đầu dưới luôn nhiều nhất bằng $\lambda^*$, và chu trình tìm được gần đây nhất có thương nhỏ hơn đầu trên. Dừng lại khi khoảng ngắn hơn $1/(nT)^2$. Thương của chu trình cuối cùng và $\lambda^*$ đều nằm trong khoảng, nên chúng bằng nhau. Số phép thử vào khoảng $\log_2 \bigl( (2C + 1)(nT)^2 \bigr)$, và số này là $O(1 + \log(nCT))$. Các số $\lambda$ là những phân số có mẫu số là một lũy thừa của 2, và phép thử có thể dùng số nguyên sau khi nhân lên.
:::

::: solution exr:spst-uniform
Một tập $U$ có $k$ đỉnh có $k(k-1)/2$ cạnh, nên $x(E[U]) = \frac{k(k-1)}{2} \cdot \frac 2n = \frac kn (k-1) \le k - 1$. Với $k \ge 2$, đẳng thức chỉ xảy ra khi $k = n$, và đó là phương trình $x(E) = n - 1$. Vậy không bất đẳng thức nào cho một tập $U \ne V$ có ít nhất hai đỉnh là chặt. Do tính đối xứng, trung bình của mọi vectơ $\chi^T$ có cùng một số trên mỗi cạnh, và tổng của nó là $n - 1$. Vậy mỗi tọa độ là $(n - 1) / \frac{n(n-1)}{2} = \frac 2n$, và $x$ chính là trung bình này.
:::

::: solution exr:spst-ring-corners
Một lát cắt của chu trình có ít nhất hai cạnh. Với hai cạnh $e \ne f$, bỏ cả hai thì còn lại hai phần, và lát cắt giữa hai phần đúng là $\{e, f\}$. Vậy các ràng buộc cho hai cạnh nằm trong số các ràng buộc cho lát cắt, và chúng suy ra mọi ràng buộc khác vì $x \ge 0$.

Cho $x$ là một góc. Nhiều nhất một tọa độ nhỏ hơn $\frac12$, vì hai tọa độ như vậy có tổng nhỏ hơn 1. Trước hết, cho mọi tọa độ đều ít nhất bằng $\frac12$. Nếu một số tọa độ lớn hơn, thì mọi ràng buộc có chứa chúng đều không chặt, và ta có thể dịch một tọa độ như vậy lên và xuống. Vậy mọi tọa độ bằng $\frac12$. Bây giờ cho $x_e < \frac12$. Khi đó $x_f \ge 1 - x_e > \frac12$ với mỗi $f \ne e$. Các ràng buộc giữa hai cạnh $f$ như vậy không chặt, nên tại một góc $x_f = 1 - x_e$. Nếu $x_e > 0$, ta có thể thay $x_e$ bằng $x_e \pm \varepsilon$ và mỗi $x_f$ bằng $x_f \mp \varepsilon$. Vậy $x_e = 0$ và mọi tọa độ khác bằng 1.

Ngược lại, $n + 1$ vectơ này là các góc. Vectơ có mọi tọa độ $\frac12$ là nghiệm duy nhất của $x_e + x_f = 1$ cho mọi cặp, vì $n \ge 3$. Vectơ có một số 0 là nghiệm duy nhất của $x_e = 0$ và $x_e + x_f = 1$ với mọi $f \ne e$. $n$ vectơ có một số 0 là các cây khung.
:::

::: solution exr:spst-dimension
Trước hết cho $b = 1$. Cho $ax = \beta$ đúng với mọi vectơ $\chi^T$. Nếu $m = 1$, thì có một cây, và số chiều là $0 = m - b$. Nếu không, cho $e \ne f$ là hai cạnh, và cho $C$ là một chu trình đi qua cả hai. Đường đi $C \setminus \{e\}$ nằm trong một cây khung $T$. Khi đó $T' = (T \setminus \{f\}) \cup \{e\}$ cũng là một cây khung, vì $f$ nằm trên chu trình mà $e$ khép lại. Vậy $a_e - a_f = a(\chi^{T'} - \chi^T) = 0$. Do đó mọi $a_e$ bằng nhau, và mỗi phương trình là một bội của $x(E) = n - 1$. Theo @lem:pldy-dimension, số chiều là $m - 1$.

Trong trường hợp tổng quát, mỗi chu trình nằm trong một khối. Vậy một tập cạnh là một cây khung của $G$ khi và chỉ khi phần của nó trong mỗi khối là một cây khung của khối đó. Đa diện này là tích của các đa diện của các khối, và các số chiều cộng lại thành $\sum_i (m_i - 1) = m - b$.
:::

::: solution exr:spst-free-root
Cho $S = \sum_a \lvert c(a) \rvert$ và $M = 2S + 1$. Thêm một đỉnh $q$ và một cung có chi phí $M$ từ $q$ đến mỗi đỉnh, rồi tìm một cây có hướng từ gốc $q$ rẻ nhất. Nếu $D$ có một cây có hướng từ gốc $F$ với gốc $v$ nào đó, thì $F$ và cung $q \to v$ tốn nhiều nhất $M + S$. Một cây có hướng từ gốc có $j \ge 2$ cung từ $q$ tốn ít nhất $2M - S > M + S$. Vậy cây rẻ nhất có một cung $q \to v$, và phần còn lại là một cây rẻ nhất trong các cây có hướng từ gốc của $D$, với mọi gốc. Nếu kết quả có từ hai cung trở lên đi từ $q$, thì không gốc nào dùng được.
:::

::: solution exr:spst-acyclic
Với mỗi $v \ne r$, chọn một cung đi vào. Các cung này không chứa chu trình, vì $D$ không có chu trình. Vậy mỗi cách chọn là một cây có hướng từ gốc, theo nhận xét trước @alg:spst-edmonds-arborescence. (Không có khuyên, và một cung đi vào $r$ sẽ khép kín một chu trình, vì mỗi đỉnh tới được từ $r$.) Ngược lại, mỗi cây có hướng từ gốc là một cách chọn như vậy. Chi phí là một tổng theo các đỉnh, và nó nhỏ nhất khi mỗi đỉnh có một cung rẻ nhất. Số các cây có hướng từ gốc rẻ nhất là tích, trên mọi $v \ne r$, của số các cung rẻ nhất đi vào $v$.
:::

::: solution exr:spst-menger
Nếu các đường đi tồn tại, thì mỗi đường có một cung đi vào $U$, và các cung này khác nhau. Ngược lại, giả sử điều kiện đúng. Thêm $k$ cung từ $t$ đến mỗi đỉnh khác $r$ và $t$. Cho $U$ là một tập khác rỗng không chứa $r$. Nếu $t \in U$, thì theo giả thiết có ít nhất $k$ cung đi vào $U$. Nếu $t \notin U$, thì $k$ cung mới từ $t$ đến một đỉnh của $U$ đi vào $U$. Theo @thm:spst-disjoint-arborescences, đồ thị có hướng mới có $k$ cây có hướng từ gốc $r$ không có cung chung. Mỗi cây chứa một đường đi từ $r$ đến $t$. Đường đi này không dùng cung nào xuất phát từ $t$, vì nó kết thúc ở đó. Vậy mọi cung của nó đều là cung cũ, và $k$ đường đi này không có cung chung.
:::

::: solution exr:spst-path-polyhedron
Cho $R$ là tập nghiệm, và cho $D$ là tập tất cả các vectơ $p + q$. Ta làm theo chứng minh của @thm:spst-partition. Một đường đi từ $s$ đến $t$ có một cung trong mỗi lát cắt, nên $D \subseteq R$. Tập $D$ được mô tả bởi hữu hạn bất đẳng thức $ax \ge \beta$ với $a \ge 0$. Theo dạng số thực của @thm:spst-cut-packing trong @sec:spst-cut-packing, với mỗi $a \ge 0$, giá trị nhỏ nhất của $ax$ trên $R$ đạt được tại một đường đi không lặp lại đỉnh. Vectơ của nó thuộc $D$, nên giá trị nhỏ nhất ít nhất bằng $\beta$. Do đó $R \subseteq D$.

Một góc của $D$ có $q = 0$ và là một góc của bao lồi, nên nó là một vectơ $\chi^P$. Ngược lại, cho $\chi^P = \frac12(y + z)$ với $y, z \in R$. Ở ngoài $P$, cả $y$ lẫn $z$ đều bằng 0. Với mỗi cung $a$ của $P$, cho $U$ là tập các đỉnh trên $P$ đứng trước cung này. Chỉ một cung của $P$ đi ra khỏi $U$, nên $y_a \ge 1$ và $z_a \ge 1$. Do đó $y = z = \chi^P$, và $\chi^P$ là một góc.
:::

::: solution exr:spst-few-cuts
Các tập được cho một số là $n - 1$ tập $\{v\}$ với $v \ne r$ và các tập được co thành một đỉnh. Mỗi phép co bỏ đi ít nhất một đỉnh. Lúc đầu có $n$ đỉnh, và lúc cuối còn lại ít nhất hai đỉnh, là $r$ và một đỉnh nữa. Vậy có nhiều nhất $n - 2$ phép co, và nhiều nhất $(n - 1) + (n - 2) = 2n - 3$ tập.

Để có ví dụ, cho các đỉnh là $r, 1, \dots, m$ với $m = n - 1$. Lấy các cung $i \to i + 1$ với chi phí 1 và $i + 1 \to 1$ với chi phí $i$ cho $1 \le i < m$, và cung $r \to 1$ với chi phí $n$. Với $m = 1$ có một tập. Cho $m \ge 2$. Ở vòng 1, mỗi đỉnh có một cung rẻ nhất đi vào với chi phí 1, nên mỗi $\{v\}$ nhận số 1. Các cung $1 \to 2$ và $2 \to 1$ tạo thành chu trình duy nhất. Sau phép trừ, các cung $i \to i + 1$ tốn 0, các cung $i + 1 \to 1$ tốn $i - 1$, và $r \to 1$ tốn $n - 1$. Ở vòng 2, tập $\{1, 2\}$ là một đỉnh. Cung rẻ nhất đi vào nó xuất phát từ 3 và tốn 1, và cung này tạo thành một chu trình với cung $2 \to 3$. Cứ như vậy, vòng $i < m$ cho $\{1, \dots, i\}$ số 1, giảm đi 1 chi phí của mỗi cung còn lại đi vào đỉnh 1, và co $\{1, \dots, i + 1\}$. Ở vòng $m$, chỉ còn $r \to 1$ đi vào $\{1, \dots, m\}$, và nó tốn $n - (m - 1) = 2$. Vậy $m$ đỉnh đơn lẻ và $m - 1$ tập lớn hơn có số dương, và $2m - 1 = 2n - 3$.
:::

::: solution exr:spst-forest-system
Cho các chi phí $c$ là số nguyên, và cực đại hóa $cx$. Bài toán đối ngẫu có các số $z_U \ge 0$, với $\sum_{U : \, e \in E[U]} z_U \ge c_e$ cho mỗi cạnh, và nó cực tiểu hóa $\sum_U (\lvert U \rvert - 1) z_U$. Chạy thuật toán Kruskal trên các cạnh có $c_e > 0$ theo thứ tự chi phí giảm dần. Cho $f_1, \dots, f_k$ là các cạnh của rừng $F$, và cho $U_i$ và $p(i)$ như trong chứng minh của @thm:spst-tree-polytope. Đặt $z_{U_i} = c(f_i) - c(f_{p(i)})$, hoặc $z_{U_i} = c(f_i)$ nếu $U_i$ không nằm trong tập nào về sau. Đó là các số nguyên không âm.

Nếu $e$ có chi phí $c_e > 0$ và không phải là khuyên, thì lúc cuối cả hai đầu của nó ở trong cùng một thành phần. Cho $U_i$ là tập đầu tiên chứa cả hai đầu. Tổng cho $e$ thu gọn lại thành $c(f_i)$, và $c(f_i) \ge c_e$, với đẳng thức khi $e = f_i$. Một cạnh có $c_e \le 0$ không cần gì, vì $z \ge 0$. Với một khuyên tại $v$ có chi phí dương, hãy cho $z_{\{v\}}$ đủ lớn. Nó có hệ số 0 trong hàm mục tiêu. Như trước đây, $c(F) = \sum_U (\lvert U \rvert - 1) z_U$. Vậy $F$ và $z$ tối ưu, và $z$ là một nghiệm nguyên. Do đó hệ là nguyên đối ngẫu hoàn toàn.

Cũng lập luận ấy, không có phần về số nguyên, cho thấy với mỗi $c$ thực, giá trị lớn nhất của $cx$ trên hệ đạt được tại một rừng. Như trong chứng minh của @thm:spst-tree-polytope, hệ này mô tả bao lồi của các rừng.
:::

::: solution exr:spst-tree-facets
Cho $Q$ là đa diện này. Theo @exr:spst-dimension với $b = 1$, nó có số chiều $m - 1$, trong đó $m = \lvert E \rvert$. Cho $H = (U, E[U])$, và cho $K$ là đồ thị có được từ $G$ khi ta co $U$ thành một đỉnh $u$ và xóa các cạnh của $H$. Cho $S$ là mặt $x(E[U]) = \lvert U \rvert - 1$ của $Q$.

Nếu $H$ không liên thông, thì không cây khung nào có $\lvert U \rvert - 1$ cạnh trong $E[U]$, nên $S$ rỗng và không phải là mặt tối đa. Bây giờ cho $H$ liên thông. Một cây khung $T$ thuộc $S$ khi và chỉ khi $T \cap E[U]$ là một cây khung của $H$, và khi đó các cạnh khác của $T$ tạo thành một cây khung của $K$. Ngược lại, một cây khung của $H$ cùng với một cây khung của $K$ tạo thành một cây khung của $G$. Vậy $S$ là tích của các đa diện của $H$ và $K$. Theo @exr:spst-dimension, số chiều của nó là $\lvert E[U] \rvert - b(H) + (m - \lvert E[U] \rvert) - b(K) = m - b(H) - b(K)$, trong đó $b$ đếm số khối. Vậy $S$ là một mặt tối đa khi và chỉ khi $b(H) = b(K) = 1$. Với $H$, điều này có nghĩa là $H$ không có đỉnh cắt.

Với $K$, trước hết hãy xét một đỉnh $v \ne u$. Đồ thị $G - v$ liên thông, và $K - v$ có được từ nó bằng một phép co. Vậy $K - v$ liên thông, và $v$ không phải là đỉnh cắt. Đồ thị $K - u$ là $G - U$. Vậy $K$ không có đỉnh cắt khi và chỉ khi $G - U$ liên thông.
:::

::: solution exr:spst-frank
*Các điều kiện là cần.* Một rừng có hướng từ gốc có nhiều nhất một cung đi vào mỗi đỉnh. Nó có nhiều nhất $\lvert U \rvert - 1$ cung có cả hai đầu trong $U$, vì các cung này không chứa chu trình: có một đỉnh của $U$ mà không cung nào trong số đó đi vào. Hãy cộng lại cho $k$ rừng.

*Các điều kiện là đủ.* Điều kiện thứ hai cho $U = \{v\}$ nói rằng không có khuyên. Thêm một đỉnh $r$, và với mỗi $v \in V$ thêm $k - \lvert \delta^-(v) \rvert \ge 0$ cung từ $r$ đến $v$. Bây giờ có đúng $k$ cung đi vào mỗi $v \in V$. Cho $U \subseteq V$ khác rỗng. Có $k \lvert U \rvert$ cung đi vào các đỉnh của $U$. Nhiều nhất $k(\lvert U \rvert - 1)$ cung có cả hai đầu trong $U$, nên có ít nhất $k$ cung đi vào $U$. Theo @thm:spst-disjoint-arborescences, có $k$ cây có hướng từ gốc $r$ không có cung chung. Mỗi cây có $\lvert V \rvert$ cung, nên tất cả có $k \lvert V \rvert$ cung, và đó là số của mọi cung. Vậy chúng phủ mọi cung. Xóa $r$ và các cung của nó. Phần còn lại của mỗi cây là một rừng có hướng từ gốc, và $k$ rừng này phủ $A$.
:::

::: solution exr:spst-random-potentials
Với một cung $(v, w)$ và mỗi $u$, ta có $\delta(u, w) \le \delta(u, v) + c(v, w)$. Lấy giá trị nhỏ nhất theo $u$ cho $\pi(w) \le \pi(v) + c(v, w)$. Ước đoán là $h(v) = \pi(t) - \pi(v)$. Nó bằng 0 tại $t$, và $-h$ khác $\pi$ một hằng số.

Sau đây là bốn ước đoán từ chương trình của gói, với các thị trấn đã hoàn tất theo thứ tự của chúng.

| $\pi$ từ A đến H | các thị trấn đã hoàn tất | số thị trấn |
| --- | --- | --- |
| 16, 15, 11, 16, 15, 16, 20, 11 | A, B, E, H, C, D, G | 7 |
| 7, 6, 1, 6, 7, 6, 7, 3 | A, B, E, H, C, D, F, G | 8 |
| 18, 15, 12, 7, 11, 9, 3, 14 | A, B, H, C, E, F, D, G | 8 |
| 1, 6, 5, 7, 10, 9, 3, 6 | A, B, E, H, C, F, D, G | 8 |

Trong 1000 ước đoán, 24 ước đoán hoàn tất bốn thị trấn, 33 hoàn tất năm, 135 hoàn tất sáu, 364 hoàn tất bảy và 444 hoàn tất cả tám. Không bao giờ có ít hơn bốn. Phép tìm kiếm trả về một đường đi ngắn nhất, mọi đỉnh của đường đi đều được hoàn tất, và đường đi ngắn nhất duy nhất A, C, D, G có bốn thị trấn.
:::

::: solution exr:spst-lean-potential
Chứng minh là một phép quy nạp theo hành trình. Một hành trình không có cạnh có chi phí 0 và $s = t$. Một hành trình dài hơn có một cạnh đầu tiên, và ta cộng các bất đẳng thức cho cạnh này và cho phần còn lại.

```lean
import Mathlib

variable {V : Type*} {G : SimpleGraph V}

/-- The cost of a walk is the sum of the costs of its steps. -/
def walkCost (c : V → V → ℝ) : {s t : V} → G.Walk s t → ℝ
  | _, _, .nil => 0
  | s, _, .cons (v := v) _ p => c s v + walkCost c p

theorem potential_le_walkCost (c : V → V → ℝ) (π : V → ℝ)
    (h : ∀ v w, G.Adj v w → π w - π v ≤ c v w) {s t : V} (p : G.Walk s t) :
    π t - π s ≤ walkCost c p := by
  induction p with
  | nil => simp [walkCost]
  | @cons u v w huv p ih =>
    have := h u v huv
    simp only [walkCost]
    linarith
```

Một hành trình trong một đồ thị có hướng cũng được xử lý như vậy.
:::

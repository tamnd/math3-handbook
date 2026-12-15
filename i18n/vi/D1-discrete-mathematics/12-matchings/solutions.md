---
title: Lời giải
source: content/D1-discrete-mathematics/12-matchings/solutions.md
source_hash: "a2e0c3e6"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:match-basics
1. Với $P_5 = (v_1, \dots, v_5)$: $\{v_1 v_2, v_3 v_4\}$ là một cặp ghép và $\{v_2, v_4\}$ là một phủ đỉnh, nên $\nu = \beta = 2$. Với $C_6$, ba cạnh xen kẽ tạo thành một cặp ghép hoàn hảo, và ba đỉnh xen kẽ tạo thành một phủ, nên $\nu = \beta = 3$.
2. $K_{3,3}$ có $3! = 6$ cặp ghép hoàn hảo, và $K_6$ có $5 \cdot 3 \cdot 1 = 15$.
3. Mọi cạnh của hình sao gặp nhau tại tâm, nên một cặp ghép có nhiều nhất một cạnh, và tập chỉ chứa tâm là một phủ. Vậy $\nu = \beta = 1$. Trong $K_3$ hai cạnh bất kỳ gặp nhau, nên $\nu(K_3) = 1$. Một đỉnh không chạm tới cạnh đối diện, và hai đỉnh phủ cả ba cạnh, nên $\beta(K_3) = 2$.
:::

::: answer chk:match-hall
1. $S = \{x_1, x_2, x_4, x_5\}$ có $N(S) = \{y_1, y_2, y_3\}$.
2. Mỗi đỉnh $a$, $b$, $c$ có hai đỉnh kề, và mỗi đỉnh $1$, $2$, $3$ có hai đỉnh kề, nên đồ thị là 2-chính quy và hai phía. Hai cặp ghép hoàn hảo là $\{a1, b2, c3\}$ và $\{a2, b3, c1\}$.
3. Cho $N(a) = N(b) = \{1\}$ và $N(c) = \{1, 2, 3\}$. Tập $\{a, b\}$ có một đỉnh kề.
:::

::: answer chk:match-konig
1. $\nu(K_{m,n}) = \min(m, n)$. Phía nhỏ hơn là một phủ đỉnh có cỡ này, và một cặp ghép có cỡ này ghép phía nhỏ hơn với một phần của phía lớn hơn.
2. Trong $P_6 = (v_1, \dots, v_6)$ cặp ghép $\{v_1 v_2, v_3 v_4, v_5 v_6\}$ và phủ $\{v_2, v_4, v_6\}$ đều có cỡ 3.
3. Các từ có số chữ số 1 chẵn tạo thành một phía, gồm 4 đỉnh. Theo @cor:match-regular, $Q_3$ có một cặp ghép hoàn hảo, và một phía là một phủ. Vậy $\nu(Q_3) = \beta(Q_3) = 4$.
:::

::: answer chk:match-augmenting
1. Đường đi $(x_5, y_1, x_1, y_2, x_3, y_4)$ là một đường tăng. Phép đổi cho $\{x_2 y_3, x_5 y_1, x_1 y_2, x_3 y_4\}$.
2. Cả đường đi $(v_1, \dots, v_6)$ là một đường tăng, vì $v_1$ và $v_6$ tự do. Mỗi cạnh ngoài $M$ có một đầu mút được $M$ phủ, nên $M$ là tối đại. Phép đổi cho cặp ghép $\{v_1 v_2, v_3 v_4, v_5 v_6\}$ gồm ba cạnh.
3. $x_1$ lấy $y_1$. Với $x_2$, $y_1$ đã bị lấy, và phép tìm kiếm chuyển $x_1$ sang $y_2$, nên $x_2$ lấy $y_1$. Với $x_3$, $y_1$ đã bị $x_2$ lấy, $x_2$ thử $y_2$, $y_2$ đã bị $x_1$ lấy, và $x_1$ chuyển sang $y_3$. Kết quả là $\{x_1 y_3, x_2 y_2, x_3 y_1\}$.
:::

::: answer chk:match-stable
1. $(B, 1)$, vì $B$ thích $1$ hơn $2$ và $1$ thích $B$ hơn $A$, và $(C, 2)$, vì $C$ thích $2$ hơn $3$ và $2$ thích $C$ hơn $B$. $A$ có lựa chọn đầu tiên của mình, và $3$ có lựa chọn đầu tiên của mình là $C$, nên không có cặp nào khác.
2. Trong $n$ đề nghị đầu tiên mỗi người nhận nhận được đúng một đề nghị và giữ nó. Khi đó không người đề nghị nào tự do.
3. Trong $\{pr, qs\}$ cả hai người đề nghị có lựa chọn đầu tiên của mình, và trong $\{ps, qr\}$ cả hai người nhận có lựa chọn đầu tiên của mình, nên cả hai đều ổn định. Thuật toán dừng sau các đề nghị $p \to r$ và $q \to s$, với $\{pr, qs\}$.
:::

::: answer chk:match-tutte
1. Với $K_{1,5}$ cho $S$ là tâm: $\operatorname{odd}(G - S) = 5 > 1$. Với $P_5$ cho $S = \emptyset$: $P_5$ là một thành phần liên thông có 5 đỉnh, nên $\operatorname{odd}(P_5) = 1 > 0$.
2. Năm đỉnh bên trong tạo thành một chu trình có độ dài 5, nên $\operatorname{odd}(G - S) = 1$.
3. $G - v$ có số đỉnh lẻ. Cỡ của các thành phần liên thông của nó có tổng bằng số lẻ này, nên có một số lẻ các thành phần lẻ.
:::

## Bài tập

::: solution exr:match-find
1. $\{b1, d2, c3\}$ là một cặp ghép, và $\{1, 2, c\}$ là một phủ. Vậy $\nu = \beta = 3$. Tập $\{a, b, d\}$ chỉ có các đỉnh kề $1$ và $2$.
2. Bốn cạnh đổi vị trí đầu tiên của một từ tạo thành một cặp ghép hoàn hảo, và bốn từ có số chữ số 1 chẵn tạo thành một phủ. Vậy $\nu(Q_3) = \beta(Q_3) = 4$.
3. Một cặp ghép của $C_7$ có nhiều nhất 3 cạnh, vì 4 cạnh cần 8 đầu mút, và $\{v_1 v_2, v_3 v_4, v_5 v_6\}$ có 3 cạnh. Ba đỉnh phủ nhiều nhất 6 trong 7 cạnh, và $\{v_1, v_3, v_5, v_7\}$ phủ tất cả. Vậy $\nu(C_7) = 3$ và $\beta(C_7) = 4$.
:::

::: solution exr:match-hall-check
1. Có: $1 \in A_1$, $2 \in A_2$, $4 \in A_3$, $3 \in A_4$.
2. Không: bốn tập $A_1$, $A_2$, $A_3$, $A_5$ nằm trong $\{1, 2, 3\}$, nên hợp của chúng chỉ có 3 phần tử.
:::

::: solution exr:match-gs-run
1. Các người nhận $1$, $2$, $3$ đề nghị với lựa chọn đầu tiên của mình là $B$, $A$, $C$. Các lựa chọn này khác nhau, nên mỗi người đề nghị giữ đề nghị duy nhất của mình, và kết quả là $\{A2, B1, C3\}$ sau 3 đề nghị.
2. Các đề nghị là $a \to 1$, $b \to 1$ ($1$ giữ $b$ và từ chối $a$), $c \to 2$, $d \to 4$, $a \to 2$ ($2$ từ chối $c$), $c \to 1$ ($1$ từ chối $b$), $b \to 4$ ($4$ từ chối $d$), $d \to 2$ (bị từ chối) và $d \to 3$. Vậy có 9 đề nghị, và kết quả là $\{a2, b4, c1, d3\}$. Với những người nhận là người đề nghị, các lựa chọn đầu tiên $d$, $a$, $b$, $c$ đều khác nhau, và kết quả là $\{a2, b3, c4, d1\}$ sau 4 đề nghị. Hai kết quả khác nhau, nên các danh sách này có ít nhất hai cặp ghép ổn định.
:::

::: solution exr:match-tutte-small
1. Cho $S = \{s\}$. Khi đó $G - S$ gồm ba tam giác, nên $\operatorname{odd}(G - S) = 3 > 1$.
2. Cho $S$ là phía có hai đỉnh. Khi đó $G - S$ có bốn đỉnh cô lập, nên $\operatorname{odd}(G - S) = 4 > 2$.
3. Cho $S = \{2\}$. Các thành phần liên thông của $T - 2$ là $\{1\}$, $\{3\}$ và $\{4, 5, 6\}$, nên $\operatorname{odd}(T - 2) = 3 > 1$.
:::

::: solution exr:match-regular
1. Cho $S \subseteq X$. Có ít nhất $k \lvert S \rvert$ cạnh bắt đầu trong $S$, và tất cả chúng kết thúc trong $N(S)$. Các đỉnh của $N(S)$ là đầu mút của nhiều nhất $k \lvert N(S) \rvert$ cạnh. Vậy $k \lvert S \rvert \le k \lvert N(S) \rvert$, và @thm:hall cho cặp ghép cần tìm.
2. Nối mỗi câu lạc bộ với các thành viên của nó. Mỗi câu lạc bộ có bậc ít nhất 3, và mỗi học sinh có bậc nhiều nhất 3, nên phần 1 cho một cặp ghép phủ các câu lạc bộ. Bạn ghép của một câu lạc bộ là chủ nhiệm của nó.
3. Năm nan hoa tạo thành một cặp ghép hoàn hảo. Giả sử các cạnh chia được thành các cặp ghép hoàn hảo $M_1$, $M_2$, $M_3$. Mỗi đỉnh là đầu mút của đúng một cạnh của $M_1$ và một cạnh của $M_2$. Vậy $M_1 \cup M_2$ là một hợp các chu trình rời nhau đi qua cả mười đỉnh, và các cạnh của mỗi chu trình lần lượt thuộc $M_1$ và $M_2$. Vậy mỗi chu trình có độ dài chẵn, và độ dài ít nhất 5, nên ít nhất 6. Các độ dài ít nhất 6 có tổng bằng 10 chỉ để lại một chu trình có độ dài 10. Đây là một chu trình Hamilton, mà đồ thị Petersen không có.
:::

::: solution exr:match-latin-square
1. Cho hình chữ nhật có $r < n$ hàng. Như trong @sec:hall-theorem, đồ thị nối mỗi cột với các ký hiệu còn thiếu của nó là đồ thị hai phía $(n - r)$-chính quy. Theo @cor:match-regular nó có một cặp ghép hoàn hảo, và cặp ghép này cho một hàng mới. Lặp lại cho tới khi $r = n$.
2. Các cột thiếu $\{4, 5\}$, $\{4, 5\}$, $\{1, 2\}$, $\{2, 3\}$, $\{1, 3\}$. Các hàng $4\,5\,1\,2\,3$ và $5\,4\,2\,3\,1$ hoàn thành hình vuông.
3. Dựng hình vuông từng hàng một, bắt đầu từ $r = 0$. Với $r = 0$ đồ thị là $K_{n,n}$, và nói chung nó là $(n - r)$-chính quy, nên có ít nhất $(n - r)!$ cách chọn hàng $r + 1$. Các cách chọn khác nhau cho các hình vuông khác nhau. Vậy có ít nhất $n! \, (n-1)! \cdots 1!$ hình vuông.
:::

::: solution exr:match-greedy-half
1. Nếu một cạnh không có đầu mút nào trong số các đầu mút của $M$, thì có thể thêm nó vào $M$, và $M$ sẽ không tối đại.
2. Theo @prop:match-weak-duality và phần 1, $\lvert M^* \rvert \le 2 \lvert M \rvert$. Một cặp ghép lớn nhất là tối đại, nên phần 1 áp dụng cho nó cho $\beta(G) \le 2 \nu(G)$.
3. Trong đường đi $(a, b, c, d)$, $\{bc\}$ là tối đại và $\{ab, cd\}$ là lớn nhất.
:::

::: solution exr:match-chessboard
1. Tô các ô màu đen và trắng như trên bàn cờ. Hai ô có chung một cạnh có màu khác nhau, nên hai màu là hai phía.
2. Hai góc đối nhau có cùng màu, chẳng hạn màu đen. Khi đó còn lại 30 ô đen và 32 ô trắng. Một cách lát sẽ là một cặp ghép hoàn hảo, với số ô đen bằng số ô trắng. Lấy $S$ là cả 32 ô trắng: $N(S)$ có nhiều nhất 30 phần tử.
3. Cho $t_n$ là số cách lát bàn cờ $2 \times n$. Trong một cách lát, cột đầu tiên hoặc là một quân domino dọc, với $t_{n-1}$ cách lát phần còn lại, hoặc ô trên bên trái nằm trong một quân domino ngang. Khi đó ô dưới bên trái cũng nằm trong một quân domino ngang, và phần còn lại có $t_{n-2}$ cách lát. Vậy $t_n = t_{n-1} + t_{n-2}$, với $t_1 = 1 = F_2$ và $t_2 = 2 = F_3$. Bằng quy nạp $t_n = F_{n+1}$.
:::

::: solution exr:match-sdr
1. Nối một chồng với một giá trị khi chồng đó có một lá bài có giá trị này. Cho $S$ là một tập các chồng. Chúng có $4 \lvert S \rvert$ lá bài, tất cả có giá trị trong $N(S)$, và chỉ có $4 \lvert N(S) \rvert$ lá bài có các giá trị này. Vậy $\lvert S \rvert \le \lvert N(S) \rvert$, và @thm:hall cho mỗi chồng một lá bài, với các giá trị khác nhau.
2. Nối $A_i$ với các phần tử của nó. Một họ $S$ các tập có $k \lvert S \rvert$ cặp (tập, phần tử), và mỗi phần tử của hợp nằm trong nhiều nhất $k$ cặp này. Vậy hợp có ít nhất $\lvert S \rvert$ phần tử, và @thm:hall áp dụng được.
:::

::: solution exr:match-tutte-hall
1. Mọi đỉnh kề của một đỉnh của $S$ đều nằm trong $N(S)$, nên đỉnh đó không có cạnh nào trong $G - N(S)$. Vậy $\operatorname{odd}(G - N(S)) \ge \lvert S \rvert$, và @eq:match-tutte-condition cho $\lvert S \rvert \le \lvert N(S) \rvert$.
2. Theo phần 1 và @thm:hall, $G$ có một cặp ghép phủ $X$, nên $\lvert X \rvert \le \lvert Y \rvert$. Tương tự $\lvert Y \rvert \le \lvert X \rvert$. Vậy hai phía có cùng cỡ, và cặp ghép phủ $X$ là hoàn hảo.
:::

::: solution exr:match-bipartite-compute
1. và 2. Một lần chạy 2000 đồ thị cho mỗi $c$ cho các tần suất $0.336$, $0.523$, $0.688$ và $0.805$. Các giới hạn $e^{-2 e^{-c}}$ là $0.297$, $0.479$, $0.640$ và $0.763$. Các tần suất lớn hơn một chút, vì $n = 100$ còn xa giới hạn.
3. Tần suất của các đồ thị không có đỉnh bậc 0 là $0.376$, $0.546$, $0.701$ và $0.809$. Một đỉnh bậc 0 làm cho không thể có cặp ghép hoàn hảo, và phần lớn các đồ thị không có cặp ghép hoàn hảo đều có một đỉnh như vậy. Điều này gợi ý rằng các đỉnh cô lập là trở ngại chính trong một đồ thị ngẫu nhiên, và Erdős và Rényi đã chứng minh rằng điều đó đúng khi $n$ lớn.
:::

::: solution exr:match-gs-compute
1. Trong một thí nghiệm, các giá trị trung bình là khoảng 475 đề nghị với $n = 100$ và 7594 với $n = 1000$. Các giá trị của $n \ln n$ là 461 và 6908. Đã biết rằng khi $n$ lớn giá trị trung bình gần $n \ln n$, nhưng nó tiến tới giá trị này chậm.
2. Tổng số đề nghị bằng tổng các vị trí của bạn ghép trong danh sách của những người đề nghị, nên vị trí trung bình là khoảng $4.75$ và $7.59$, gần $\ln n = 4.61$ và $6.91$. Vị trí trung bình với những người nhận là khoảng $20.3$ và $133.4$, gần $n / \ln n = 21.7$ và $144.8$. Những người đề nghị được lợi hơn nhiều.
:::

::: solution exr:match-konig-hall
1. Một cạnh $xy$ với $x \in S$ phải được $C$ phủ, và $x \notin C$. Vậy $y \in C$.
2. $\lvert C \rvert = \lvert C \cap X \rvert + \lvert C \cap Y \rvert \ge (\lvert X \rvert - \lvert S \rvert) + \lvert N(S) \rvert \ge \lvert X \rvert$, theo điều kiện Hall. Theo @thm:konig, $\nu(G) = \lvert C \rvert \ge \lvert X \rvert$. Một cặp ghép có nhiều nhất $\lvert X \rvert$ cạnh, nên một cặp ghép lớn nhất phủ $X$.
:::

::: solution exr:match-gs-optimal
1. Giả sử có người đề nghị bị một người nhận khả dĩ từ chối, và xét lần đầu tiên điều đó xảy ra. Cho $r$ từ chối $p$ để giữ $q$, và cho $M$ là một cặp ghép ổn định trong đó $p$ và $r$ là bạn ghép của nhau. Trong $M$ người đề nghị $q$ có một bạn ghép $r' \ne r$. Cho tới lúc này $q$ đã bị từ chối bởi mọi người nhận đứng trước $r$ trong danh sách của mình. Không ai trong số họ khả dĩ đối với $q$, vì đây là lần từ chối đầu tiên như vậy, và $r'$ là khả dĩ. Vậy $q$ thích $r$ hơn $r'$. Ngoài ra $r$ thích $q$ hơn $p$. Vậy $(q, r)$ chặn $M$, mâu thuẫn.
2. Mỗi người đề nghị kết thúc với một người nhận sau khi bị mọi người nhận tốt hơn từ chối, và không ai trong số họ khả dĩ. Bạn ghép cuối cùng của nó là khả dĩ, vì kết quả là ổn định. Vậy đó là người nhận khả dĩ tốt nhất, và điều này không phụ thuộc vào thứ tự.
3. Cho $r$ giữ $p$ ở cuối, và cho $M$ là một cặp ghép ổn định cho $r$ bạn ghép $p'$. Giả sử $r$ thích $p$ hơn $p'$. Trong $M$ người đề nghị $p$ có một bạn ghép khác $r$, người này khả dĩ đối với $p$, nên theo phần 2 $p$ thích $r$ hơn người đó. Khi đó $(p, r)$ chặn $M$, mâu thuẫn.
4. Theo phần 2 và @fig:gale-shapley-rounds, mỗi người đề nghị nhận được người nhận khả dĩ tốt nhất của mình trong $\{A2, B1, C3\}$. Theo phần 1 của @exr:match-gs-run, khi những người nhận là người đề nghị họ cũng nhận được cặp ghép này, và theo phần 3 với hai vai trò đổi cho nhau, nó cho mỗi người đề nghị người nhận khả dĩ tệ nhất của mình. Vậy mỗi người đề nghị chỉ có một người nhận khả dĩ, và chỉ có một cặp ghép ổn định.
:::

::: solution exr:match-tree-perfect
1. Cho $M$ và $M'$ là các cặp ghép hoàn hảo. Mỗi đỉnh là đầu mút của một cạnh của $M$ và một cạnh của $M'$, nên trong $M \mathbin{\triangle} M'$ mỗi đỉnh có bậc 0 hoặc 2. Nếu tập này khác rỗng, nó chứa một chu trình, mà một cây không có. Vậy $M = M'$.
2. Cho $M$ là một cặp ghép hoàn hảo và $u$ là bạn ghép của $v$. Một cạnh của $M$ khác $uv$ nằm trong một thành phần liên thông của $T - v$. Vậy mỗi thành phần liên thông của $T - v$ không chứa $u$ được ghép bên trong chính nó và là chẵn, còn thành phần chứa $u$ là lẻ. Ngược lại, giả sử $\operatorname{odd}(T - v) = 1$ với mọi $v$. Mỗi thành phần liên thông của $T - v$ chứa đúng một đỉnh kề của $v$, vì $T$ là một cây. Cho $u(v)$ là đỉnh kề nằm trong thành phần lẻ $C$. Khi đó $T$ có số đỉnh chẵn, vì $T - v$ có số đỉnh lẻ. Thành phần liên thông của $T - u(v)$ chứa $v$ là $T$ bỏ đi $C$, với số đỉnh bằng một số chẵn trừ một số lẻ. Vậy nó là thành phần lẻ của $T - u(v)$, và $u(u(v)) = v$. Vậy các cạnh $v \, u(v)$ ghép các đỉnh thành từng cặp, và chúng tạo thành một cặp ghép hoàn hảo.
:::

::: solution exr:match-receiver-lies
1. $A \to 3$, $B \to 3$ ($3$ giữ $A$), $C \to 2$, $B \to 2$ (bị từ chối), $B \to 1$. Kết quả là $\{A3, B1, C2\}$, và người nhận $2$ nhận được $C$.
2. $A \to 3$, $B \to 3$ ($3$ giữ $A$), $C \to 2$, $B \to 2$ ($2$ bây giờ giữ $B$ và từ chối $C$), $C \to 3$ ($3$ giữ $C$ và từ chối $A$), $A \to 2$ ($2$ giữ $A$ và từ chối $B$), $B \to 1$. Kết quả là $\{A2, B1, C3\}$, và $2$ nhận được $A$, lựa chọn đầu tiên thật của mình.
3. Kiểm tra sáu cặp ghép hoàn hảo thì còn lại hai cặp ghép ổn định: $\{A3, B1, C2\}$, tốt nhất cho những người đề nghị, và $\{A2, B1, C3\}$, tốt nhất cho những người nhận. Danh sách sai làm cho thuật toán trả về cặp ghép thứ hai.
:::

::: solution exr:match-birkhoff
1. Các phần tử trong các hàng của $S$ có tổng bằng $\lvert S \rvert$. Các phần tử khác 0 của chúng nằm trong các cột của $N(S)$, và các phần tử của các cột này có tổng bằng $\lvert N(S) \rvert$. Mọi phần tử đều không âm, nên $\lvert S \rvert \le \lvert N(S) \rvert$. Theo @thm:hall đồ thị có một cặp ghép hoàn hảo, nên có một ma trận hoán vị $P$ có các số 1 nằm tại các phần tử khác 0 của $A$.
2. Khi đó $t > 0$. Nếu $t = 1$, mỗi hàng của $A$ có phần tử 1 tại vị trí số 1 của $P$, và $A = P$. Nếu $t < 1$, ma trận $A - tP$ có các phần tử không âm, và tổng mỗi hàng và mỗi cột của nó bằng $1 - t$. Vậy $(A - tP)/(1 - t)$ là ngẫu nhiên kép, và nó có một số 0 tại chỗ $A$ có phần tử $t$. Theo giả thiết quy nạp nó là một tổng $s_1 Q_1 + \dots + s_l Q_l$ như trong định lý, và $A = tP + (1 - t) s_1 Q_1 + \dots + (1 - t) s_l Q_l$, với các hệ số có tổng bằng $t + (1 - t) = 1$.
3. Ma trận này là $\tfrac12 I + \tfrac12 Q$, trong đó $I$ là ma trận đơn vị và $Q$ có các số 1 tại các vị trí $(1, 2)$, $(2, 3)$ và $(3, 1)$.
:::

---
title: Lời giải
source: content/D11-olympiad-combinatorics/09-olympiad-graphs/solutions.md
source_hash: "4bd42c3e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ogr-models
1. Bảy người: không, vì $7 \cdot 3 = 21$ là số lẻ và @eq:ogr-handshake đòi hỏi một tổng chẵn. Tám người: có. Xếp họ ngồi quanh một bàn tròn, và cho mỗi người quen hai người ngồi cạnh và người ngồi đối diện.
2. Đồ thị là $K_6$, nên câu lạc bộ có $\binom{6}{2} = 15$ thành viên, và mỗi ủy ban có $5$ thành viên.
3. Các ô $(1, 2)$ và $(2, 1)$. Mọi nước đi của quân mã từ ô trung tâm đều ra khỏi bàn cờ, nên ô trung tâm không có cạnh nào, và không quân mã nào vào được ô đó.
4. Trong $C_6$ với các đỉnh $1, \dots, 6$ theo thứ tự, các đỉnh 1 và 4 có khoảng cách 3. Bậc nhỏ nhất là 2, nhỏ hơn $(6 - 1)/2 = 2.5$, nên @prop:ogr-close không áp dụng được.
:::

::: answer chk:ogr-tournaments
1. Người chơi có điểm số 4 thắng cả bốn người còn lại. Người chơi có điểm số 3 thua người thứ nhất, nên thắng ba người còn lại. Tương tự, mỗi người chơi thắng đúng những người chơi có điểm số nhỏ hơn. Khi đó mỗi người chơi thắng mọi người đứng sau trong danh sách, và không có chu trình, vì một chu trình cần một người chơi thắng một người đứng trước.
2. $v$ không thắng $a$, và $c$ không thắng $v$, nên bước 4 bắt đầu với $lo$ tại $a$ và $hi$ tại $c$. Người chơi ở giữa $b$ thắng $v$, nên $lo$ chuyển sang $b$. Lúc này $hi - lo = 1$, và $v$ được đặt trước $c$: đường đi là $a \to b \to v \to c$.
3. Cả ba. Người chơi $u$ thắng $v$, và tới được $w$ qua $u \to v \to w$; hai người còn lại tương tự khi đổi tên.
4. Một người chơi như vậy không có mũi tên nào đi ra, nên không tới được ai, kể cả trong hai bước.
:::

::: answer chk:ogr-many-edges
1. Đồ thị hai phía đầy đủ $K_{2,3}$ có 6 cạnh và không có tam giác. Theo @prop:ogr-triangle, một đồ thị trên 5 đỉnh không có tam giác có nhiều nhất $25/4 = 6.25$ cạnh, nên không thể có 7.
2. Nhiều nhất $n - 1 = 5$ cạnh.
3. Với $n = 4$ và $m = 6$, cận là $6 \cdot (24 - 16)/12 = 4$, và $K_4$ có $\binom{4}{3} = 4$ tam giác. Cận đạt được.
4. $20 \cdot (80 - 64)/24 = 40/3$, nên có ít nhất 14 tam giác.
:::

::: answer chk:ogr-parity
1. Gọi đường đi là $a - b - c - d$. Từ $a$, hành trình cho $ab = 1$, $bc = 2$, $cd = 3$; đỉnh $b$ có $1, 2$ và đỉnh $c$ có $2, 3$. Từ $b$, chẳng hạn đi về phía $c$, hành trình thứ nhất cho $bc = 1$ và $cd = 2$ và dừng tại $d$. Hành trình thứ hai bắt đầu tại $b$ và cho $ba = 3$. Khi đó $b$ có các nhãn $1, 3$ và $c$ có $1, 2$. Cả hai cách gán nhãn đều thỏa mãn điều kiện.
2. Trong $K_3$ mọi bậc đều bằng 2, nên $A = \{1, 2, 3\}$ và $B = \varnothing$. Với đường đi $a - b - c$, lấy $A = \{a, c\}$ và $B = \{b\}$; không tập nào có cạnh bên trong, nên mọi bậc bên trong đều bằng 0.
3. $a = 1$ lẻ và $b = 2$ chẵn, nên $v$ được đưa vào $B$.
4. Nếu $\deg(v)$ chẵn, thì $a$ và $b$ cùng tính chẵn lẻ, và có thể cả hai đều lẻ. Khi đó $v$ có một số lẻ đỉnh kề trong mỗi tập.
:::

::: answer chk:ogr-matchings
1. Có: với $d = 2$, mỗi đỉnh của $X$ có bậc ít nhất 2 và mỗi đỉnh của $Y$ có bậc nhiều nhất 2, nên có một cặp ghép phủ $X$. Không có cặp ghép nào phủ $Y$, vì $Y$ có 6 đỉnh còn $X$ chỉ có 3.
2. Một tay bài có bậc $4! = 24$ và một danh sách ba lá bài có bậc $N - 3$. Bộ bài lớn nhất có $24 + 3 = 27$ lá.
3. Đi theo chiều kim đồng hồ từ 3, hạng 9 đứng trước 6 bước, nên trợ lý giấu 9♥ và cho xem 3♥ đầu tiên. Ba lá còn lại phải biểu thị số 6, tức thứ tự cao-giữa-thấp.
4. Bốn tiết: $t_1$ cần bốn tiết, và @prop:ogr-timetable cho một thời khóa biểu với $\Delta(G) = 4$ tiết.
:::

::: answer chk:ogr-ramsey
1. Cách tô màu $K_{16}$ của Greenwood và Gleason dùng ba màu và không có tam giác đơn sắc. Vì vậy 16 người có thể viết thư về ba chủ đề mà không có ba người nào cùng một chủ đề.
2. $35 - \frac{7}{2} \cdot 9 = 3.5$, nên có ít nhất 4.
3. Khi đó có nhiều nhất 2 đoạn thẳng không được tô màu. Bỏ một đầu mút của mỗi đoạn còn lại ít nhất 7 điểm, được nối với nhau bằng các đoạn thẳng đã tô màu, và @thm:r33 áp dụng được.
4. Các nhóm 1, 3 và 5 nằm ở ba đỉnh liên tiếp. Các đoạn 1, 3 và 3, 5 có màu của hai cạnh của ngũ giác, còn đoạn 1, 5 có màu của một đường chéo. Vì vậy tam giác có hai cạnh cùng một màu và một cạnh màu kia.
:::

## Bài tập

::: solution exr:ogr-regular-count
(a) Tổng các bậc là $3n$, và nó phải chẵn, nên $n$ chẵn; ngoài ra $n \ge 4$, vì mỗi đỉnh cần ba đỉnh kề. Với mỗi $n \ge 4$ chẵn, lấy chu trình $C_n$ và nối mỗi đỉnh với đỉnh đối diện trên chu trình. Khi đó mỗi đỉnh có bậc 3. (b) Mỗi người 5 lần: không, vì $7 \cdot 5 = 35$ là số lẻ. Mỗi người 4 lần: có. Xếp bảy người ngồi quanh một bàn tròn, và cho mỗi người bắt tay với tất cả trừ hai người ngồi cạnh.
:::

::: solution exr:ogr-insert-run
Người chơi 0 bắt đầu đường đi. Người chơi 1 thua 0, nên được đặt ở cuối: $0, 1$. Người chơi 4 thắng 0, nên được đặt ở đầu: $4, 0, 1$. Người chơi 2 thắng 4, nên $2, 4, 0, 1$. Người chơi 5 thua người đầu tiên 2 và thắng người cuối cùng 1. Vì vậy phép tìm kiếm bắt đầu với $lo = 0$ và $hi = 3$. Nó xem ván giữa 4 và 5: 4 thắng, nên $lo = 1$. Sau đó nó xem ván giữa 0 và 5: 5 thắng, nên $hi = 2$. Người chơi 5 được đặt trước 0: $2, 4, 5, 0, 1$. Người chơi 3 thua người cuối cùng 1, nên đường đi là $2 \to 4 \to 5 \to 0 \to 1 \to 3$.
:::

::: solution exr:ogr-transitive
(a) Lấy một đường đi qua mọi người chơi (@thm:ogr-redei), $v_1 \to v_2 \to \dots \to v_n$. Ta chứng minh bằng quy nạp theo $j \ge 2$ rằng $v_1 \to v_j$. Điều này đúng với $j = 2$. Nếu $v_1 \to v_j$ và $v_j \to v_{j+1}$, thì $v_{j+1} \to v_1$ sẽ cho chu trình $v_1 \to v_j \to v_{j+1} \to v_1$, nên $v_1 \to v_{j+1}$. (b) Cùng lập luận đó bắt đầu từ $v_i$ chứng tỏ $v_i$ thắng mọi người đứng sau. Khi đó điểm số của $v_i$ là $n - i$, và các điểm số là $0, 1, \dots, n - 1$. (c) Đây là lập luận của @chk:ogr-tournaments: người chơi có điểm số $n - 1$ thắng tất cả, người chơi có điểm số $n - 2$ thắng tất cả trừ người thứ nhất, và cứ thế. Mỗi người chơi thắng đúng những người đứng sau, và không có chu trình ba người chơi.
:::

::: solution exr:ogr-label-small
Với $K_4$ trên $1, 2, 3, 4$, một hành trình từ 1 là $1 \to 2 \to 3 \to 1 \to 4 \to 2$ với các nhãn từ 1 đến 5. Nó dừng tại 2. Cạnh cuối cùng $3 4$ nhận nhãn 6, qua một hành trình từ 3. Đỉnh 1 có các nhãn $1, 3, 4$; đỉnh 2 có $1, 2, 5$; đỉnh 3 có $2, 3, 6$; đỉnh 4 có $4, 5, 6$. Mỗi tập chứa hai số liên tiếp. Với $C_5$, một hành trình đi hết một vòng chu trình với các nhãn từ 1 đến 5; mỗi đỉnh có hai nhãn liên tiếp, và đỉnh xuất phát có $1$ và $5$.
:::

::: solution exr:ogr-goodman-values
Với $n = 10$: $120 - 5 \cdot 20 = 20$. Với $n = 11$: $165 - \frac{11}{2} \cdot 25 = 27.5$, nên là 28. Với $n = 12$: $220 - 6 \cdot 30 = 40$. Con số này bằng $40/220 = 2/11$ tổng số tam giác, ít hơn một phần tư một chút.
:::

::: solution exr:ogr-cards-three
(a) Một tay bài có 3 cách chọn lá bị giấu và 2 thứ tự cho hai lá còn lại, nên có bậc $3! = 6$. Một danh sách hai lá nằm trong mỗi tay bài có thêm một trong $N - 2$ lá còn lại, nên có bậc $N - 2$. (b) Với $N = 8$ mọi bậc đều bằng 6, và @lem:ogr-degree-hall cho một cặp ghép phủ các tay bài. Có $\binom{8}{3} = 56$ tay bài và $8 \cdot 7 = 56$ danh sách, nên cặp ghép là hoàn hảo, và mỗi danh sách được dùng một lần. (c) Với $N = 9$ có $\binom{9}{3} = 84$ tay bài nhưng chỉ có $9 \cdot 8 = 72$ danh sách.
:::

::: solution exr:ogr-complement-connected
Giả sử $G$ không liên thông, và cho $u$ và $v$ là hai đỉnh. Nếu chúng nằm trong hai thành phần khác nhau của $G$, chúng không được nối trong $G$, nên được nối trong đồ thị bù. Nếu chúng nằm trong cùng một thành phần, lấy một đỉnh $w$ trong một thành phần khác. Khi đó cả $u$ và $v$ đều không được nối với $w$ trong $G$, nên $u - w - v$ là một đường đi trong đồ thị bù. Vậy đồ thị bù liên thông.
:::

::: solution exr:ogr-three-cycle
Lấy một chu trình có số người chơi $k$ nhỏ nhất, $v_1 \to v_2 \to \dots \to v_k \to v_1$. Giả sử $k \ge 4$. Nếu $v_3 \to v_1$, thì $v_1 \to v_2 \to v_3 \to v_1$ là một chu trình ba người chơi. Ngược lại $v_1 \to v_3$, và $v_1 \to v_3 \to \dots \to v_k \to v_1$ là một chu trình $k - 1$ người chơi. Cả hai trường hợp đều mâu thuẫn với cách chọn $k$, nên $k = 3$. Khi đó một giải đấu không có chu trình ba người chơi thì không có chu trình nào, và định nghĩa bắc cầu được thỏa mãn.
:::

::: solution exr:ogr-king-source
(a) $W$ khác rỗng, vì $x$ không thắng mọi người chơi. Cho $y$ là một vua của giải đấu trên $W$, tồn tại theo @prop:ogr-king. Khi đó $y$ tới được mỗi người chơi của $W$ trong nhiều nhất hai bước. Nó thắng $x$. Và với mỗi người chơi $z$ mà $x$ thắng, $y \to x \to z$. Vậy $y$ là một vua của toàn bộ giải đấu, và $y \ne x$. (b) Bắt đầu với vua $x$ có điểm số lớn nhất, và cho $y$ là vua của phần (a). Áp dụng phần (a) cho $y$: các người chơi thắng $y$ chứa một vua $z$ của toàn bộ giải đấu. Khi đó $z$ thắng $y$, nên $z \ne y$. Ngoài ra $y$ thắng $x$, nên $x$ không thắng $y$, và $z \ne x$. Vậy $x$, $y$ và $z$ là ba vua khác nhau.
:::

::: solution exr:ogr-rademacher
(a) Với $m = n^2/4 + 1$, ta có $4m - n^2 = 4$, và cận là $t \ge 4m/(3n) = (n^2 + 4)/(3n) > n/3$. (b) Với $n = 4$ cận là $20/12 = 5/3$, nên có ít nhất 2 tam giác. Đồ thị $K_4$ bỏ đi một cạnh có 5 cạnh và đúng 2 tam giác.
:::

::: solution exr:ogr-landau-necessary
$k$ người chơi có điểm số nhỏ nhất đấu với nhau $\binom{k}{2}$ ván, và mỗi ván cho một trận thắng cho một người trong số họ. Vì vậy tổng điểm số của họ ít nhất là $\binom{k}{2}$. Với $k = n$, tổng này đếm mỗi ván đúng một lần, nên nó bằng $\binom{n}{2}$.
:::

::: solution exr:ogr-gallai-odd
Cho $G^+$ là $G$ cùng với đỉnh mới $w$. Theo @thm:ogr-gallai-even, các đỉnh của nó chia được thành $A^+$ và $B$, với mọi bậc bên trong mỗi tập đều chẵn. Đặt tên các tập sao cho $w \in A^+$, và cho $A = A^+ \setminus \{w\}$. Tập $B$ không chứa $w$, nên các bậc bên trong $B$ trong $G$ cũng như trong $G^+$, và chúng chẵn. Một đỉnh $u \in A$ được nối với $w$, nên bậc của nó bên trong $A$ trong $G$ bằng bậc của nó bên trong $A^+$ trong $G^+$ trừ 1. Số này lẻ.
:::

::: solution exr:ogr-even-half
(a) Theo @thm:ogr-gallai-even, các đỉnh chia được thành $A$ và $B$ với mọi bậc bên trong mỗi tập đều chẵn. Một trong hai tập có ít nhất $n/2$ đỉnh. (b) Trong đường đi $1 - 2 - 3 - 4 - 5$, tập $\{1, 3, 5\}$ không có cạnh bên trong, nên mọi bậc của nó bằng 0. Trong tam giác, hai đỉnh cảm sinh một cạnh với các bậc bằng 1. Vì vậy các đồ thị con cảm sinh có mọi bậc đều chẵn là đồ thị rỗng, ba đồ thị một đỉnh, và toàn bộ tam giác.
:::

::: solution exr:ogr-timetable-run
Các bậc là 3, 3, 3 với các giáo viên và 2, 2, 2, 3 với các lớp, nên bậc lớn nhất là 3. Một thời khóa biểu với ba tiết như sau. Tiết 1: $t_1$ với $c_1$, $t_2$ với $c_2$, $t_3$ với $c_4$. Tiết 2: $t_1$ với $c_2$, $t_2$ với $c_4$, $t_3$ với $c_3$. Tiết 3: $t_1$ với $c_3$, $t_2$ với $c_1$, $t_3$ với $c_4$. Trong mỗi tiết, ba lớp đều khác nhau.
:::

::: solution exr:ogr-cheney-run
(a) Các lá bích là 2 và K. Đi theo chiều kim đồng hồ từ K, hạng 2 đứng trước 2 bước (A, 2). Vì vậy trợ lý giấu 2♠ và cho xem K♠ đầu tiên. Các lá còn lại là 5♥ (thấp), 9♦ (giữa) và 10♣ (cao), và số 2 là thấp-cao-giữa. Trợ lý cho xem K♠, 5♥, 10♣, 9♦. (b) Lá đầu tiên là 6♦. Các lá còn lại là 3♥ (thấp), 8♣ (giữa) và Q♠ (cao), được cho xem theo thứ tự giữa-thấp-cao, tức là 3. Lá bị giấu đứng sau 6 ba bước trong chất rô, tức là 9 rô.
:::

::: solution exr:ogr-piles
(a) Lấy 13 chồng làm một phía và 13 hạng làm phía kia, với một cạnh cho mỗi lá bài, nối chồng của nó với hạng của nó. Mỗi chồng có 4 lá và mỗi hạng có 4 lá, nên đa đồ thị là 4-chính quy. @lem:ogr-degree-hall cho một cặp ghép hoàn hảo, chọn một lá từ mỗi chồng với các hạng đều khác nhau. (b) Theo @prop:ogr-timetable, các cạnh chia được thành 4 cặp ghép. Mỗi cặp ghép có 13 cạnh, vì đa đồ thị có 52 cạnh và một cặp ghép có nhiều nhất 13 cạnh. Vậy mỗi cặp ghép là hoàn hảo, và mỗi cặp ghép là một lựa chọn như ở phần (a).
:::

::: solution exr:ogr-random
Một phép đếm vét cạn thử $5! = 120$ thứ tự của các người chơi với mỗi giải đấu. Các số đếm xuất hiện là $1, 3, 5, 9, 11, 13$ và $15$, đều lẻ, và số lớn nhất là 15. Đúng 120 giải đấu có một đường đi: đó là các giải đấu bắc cầu, mỗi giải ứng với một thứ tự của năm người chơi.
:::

::: hint exr:ogr-camion
Trước hết tìm một chu trình. Nếu $u \to v$, thì $v$ tới được $u$ dọc theo một đường đi, và cùng với ván $u \to v$ đường đi này khép thành một chu trình. Lấy một chu trình dài nhất $C$, và giả sử có một người chơi không nằm trên nó. Nếu một người chơi $v$ ngoài $C$ thắng một người chơi của $C$ và thua một người khác, thì đi quanh $C$ có hai người chơi liên tiếp $c_i \to c_{i+1}$ với $c_i \to v \to c_{i+1}$, và $v$ chen được vào giữa. Ngược lại mỗi người chơi ngoài $C$ thắng tất cả $C$ hoặc thua tất cả $C$. Cả hai loại đều tồn tại, vì các người chơi của $C$ tới được các người chơi ngoài $C$, và các người chơi ngoài $C$ tới được $C$. Một đường đi từ một người chơi thua tất cả $C$ quay về $C$ cho một ván $\ell \to b$, trong đó $\ell$ thua tất cả $C$ và $b$ thắng tất cả $C$. Khi đó $c_1 \to \ell \to b \to c_3 \to \dots$ thay $c_2$ bằng hai người chơi, một chu trình dài hơn.
:::

::: solution exr:ogr-k4-free
Dùng quy nạp theo $n$ với mỗi bước tăng ba. Với $n \le 3$, một đồ thị có nhiều nhất $\binom{n}{2} \le n^2/3$ cạnh. Cho $n \ge 4$. Nếu đồ thị không có tam giác, @prop:ogr-triangle cho nhiều nhất $n^2/4$ cạnh. Ngược lại lấy một tam giác $T$. Không đỉnh nào khác được nối với cả ba đỉnh của $T$, vì như vậy sẽ tạo ra một $K_4$. Vì vậy có nhiều nhất $2(n - 3)$ cạnh nối $T$ với phần còn lại, và $T$ có 3 cạnh bên trong. Phần còn lại không chứa $K_4$ và có nhiều nhất $(n - 3)^2/3$ cạnh. Tổng cộng
$$ e \le \frac{(n - 3)^2}{3} + 2(n - 3) + 3 = \frac{n^2 - 6n + 9 + 6n - 18 + 9}{3} = \frac{n^2}{3} . $$
Với $n = 3k$, chia các đỉnh thành ba tập gồm $k$ đỉnh và nối hai đỉnh bất kỳ nằm ở hai tập khác nhau. Một $K_4$ sẽ cần hai đỉnh trong cùng một tập. Đồ thị có $3k^2 = n^2/3$ cạnh.
:::

::: solution exr:ogr-cards-general
Cho $X$ là các tay bài gồm $k$ lá và $Y$ là các danh sách $k - 1$ lá khác nhau theo thứ tự, được nối như trong @prop:ogr-card-trick. Một tay bài có $k$ cách chọn lá bị giấu và $(k - 1)!$ thứ tự, nên có bậc $k!$. Một danh sách có bậc $N - k + 1$. Nếu $N \le k! + k - 1$, thì $N - k + 1 \le k!$, và @lem:ogr-degree-hall cho chiến lược. Nếu $N > k! + k - 1$, thì
$$ \frac{\lvert X \rvert}{\lvert Y \rvert} = \binom{N}{k} \frac{(N - k + 1)!}{N!} = \frac{N - k + 1}{k!} > 1 , $$
nên không có cặp ghép nào phủ $X$.
:::

::: solution exr:ogr-goodman-sharp
Một tam giác xanh cần ba đỉnh đôi một nằm ở các tập khác nhau, điều không thể xảy ra với hai tập. Một tam giác đỏ nằm trong một tập, nên có $2 \binom{k}{3}$ tam giác đơn sắc. Mặt khác, $(2k - 1)^2/4 = k^2 - k + 1/4$, nên phần nguyên là $k^2 - k$, và
$$ \binom{2k}{3} - k (k^2 - k) = \frac{2k (2k - 1)(k - 1)}{3} - k^2 (k - 1) = \frac{k (k - 1)(k - 2)}{3} = 2 \binom{k}{3} . $$
Vậy cách tô màu đạt cận.
:::

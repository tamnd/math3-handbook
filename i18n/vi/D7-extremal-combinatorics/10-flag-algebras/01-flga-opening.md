---
title: "Đếm trên các tập nhỏ"
source: content/D7-extremal-combinatorics/10-flag-algebras/01-flga-opening.md
source_hash: "7235e059"
translator: agent
reviewed_by: ""
---

## Một chứng minh từ ba đỉnh

Cho $G$ là một đồ thị có $n \ge 3$ đỉnh. Với $i = 0, 1, 2, 3$, gọi $d_i$ là xác suất để ba đỉnh ngẫu nhiên của $G$ có đúng $i$ cạnh giữa chúng. Ta chọn một tập gồm ba đỉnh khác nhau, và mọi tập như vậy đều đồng khả năng. Do đó $d_0 + d_1 + d_2 + d_3 = 1$.

Gọi $\rho$ là *mật độ cạnh* của $G$, tức là số cạnh chia cho $\binom n2$. Mật độ cạnh là xác suất để một cặp đỉnh ngẫu nhiên là một cạnh. Ta có thể chọn một cặp ngẫu nhiên theo hai bước: trước hết chọn ba đỉnh ngẫu nhiên, rồi chọn hai trong ba đỉnh đó. Do đó $\rho$ là giá trị trung bình của mật độ cạnh trong mẫu,

$$ \rho = \frac{d_1 + 2 d_2 + 3 d_3}{3} . $$ {#eq:flga-edge-density}

Các hệ thức này là tuyến tính. Chỉ dùng các hệ thức này thì không thể chứng minh định lý Mantel, vì bộ số $d_2 = 1$ và $d_0 = d_1 = d_3 = 0$ thỏa mãn cả hai hệ thức, với $\rho = \frac23$. Ta cần một lý do giải thích vì sao không phải mẫu nào cũng có thể là một đường đi có hai cạnh.

Lý do nằm ở các đỉnh. Chọn một đỉnh ngẫu nhiên $v$, rồi chọn một cặp ngẫu nhiên gồm hai đỉnh khác. Xác suất để cả hai đỉnh này đều là đỉnh kề của $v$ là

$$ \frac1n \sum_v \frac{\binom{d(v)}{2}}{\binom{n-1}{2}} = \frac{d_2}{3} + d_3 . $$ {#eq:flga-two-neighbors}

Lý do như sau. Đỉnh $v$ và cặp đỉnh kia tạo thành ba đỉnh ngẫu nhiên, trong đó một đỉnh được đánh dấu. Nếu ba đỉnh này có hai cạnh giữa chúng, thì đỉnh được đánh dấu phải là đỉnh ở giữa, và biến cố đó có xác suất $\frac13$. Nếu ba đỉnh tạo thành một tam giác, thì mọi cách đánh dấu đều tốt. Với 0 hoặc 1 cạnh, không có cách đánh dấu nào tốt.

Bây giờ đặt $x_v = \frac{d(v)}{n-1}$. Giá trị trung bình của các $x_v$ là $\rho$, vì tổng các bậc bằng hai lần số cạnh. Phân số $\binom{d(v)}{2} / \binom{n-1}{2}$ gần bằng $x_v^2$. Hai đỉnh kề được chọn phải khác nhau, và điều đó làm cho phân số này nhỏ hơn một chút:

$$ x_v^2 - \frac{\binom{d(v)}{2}}{\binom{n-1}{2}} = \frac{x_v (1 - x_v)}{n - 2} \le \frac{1}{4(n-2)} . $$ {#eq:flga-small-error}

Giá trị trung bình của các bình phương ít nhất là bằng bình phương của giá trị trung bình, vì giá trị trung bình của $(x_v - \rho)^2$ không âm. Do đó @eq:flga-two-neighbors cho ta

$$ \frac{d_2}{3} + d_3 \ge \rho^2 - \frac{1}{4(n-2)} . $$ {#eq:flga-first-square}

Đây là hệ thức mà ta còn thiếu. Nếu $G$ không chứa tam giác thì $d_3 = 0$, và @eq:flga-edge-density cho $\rho \ge \frac23 d_2 \ge 2 \rho^2 - \frac{1}{2(n-2)}$. Với $n$ lớn, số hạng cuối cùng nhỏ tùy ý, và trong giới hạn ta được $\rho \le \frac12$. Đây là cận của @thm:tur-mantel, nhưng không ở dạng chính xác.

::: example ex:flga-cube (Đồ thị của hình lập phương)
Cho $G$ là đồ thị của hình lập phương, có 8 đỉnh và 12 cạnh. Mỗi đỉnh có 3 đỉnh kề, và đồ thị không có tam giác nào. Có $\binom83 = 56$ tập gồm ba đỉnh. Một tập có hai cạnh gồm một đỉnh ở giữa và hai đỉnh kề của đỉnh đó, nên có $8 \cdot 3 = 24$ tập như vậy. Có $12 \cdot 6 = 72$ cặp gồm một cạnh và một đỉnh khác. Các cặp này đếm mỗi tập có hai cạnh hai lần, nên có $72 - 2 \cdot 24 = 24$ tập có đúng một cạnh. Còn lại 8 tập không có cạnh nào. Do đó $d_0 = \frac17$, $d_1 = d_2 = \frac37$ và $d_3 = 0$.

Công thức @eq:flga-edge-density cho $\frac13 (\frac37 + \frac67) = \frac37$, và số này bằng $12/28$. Trong @eq:flga-first-square, vế trái là $\frac17 \approx 0.143$, còn vế phải là $\frac{9}{49} - \frac{1}{24} \approx 0.142$. Ở đây số hạng sai số là cần thiết, vì $\frac{9}{49} > \frac17$.
:::

## Cùng các bước cho một câu hỏi khác

Tô các cạnh của $G$ màu đỏ, và tô các cạnh thiếu màu xanh. Số tam giác đơn sắc có thể nhỏ đến mức nào? Ba đỉnh tạo thành một tam giác đơn sắc khi giữa chúng có 0 hoặc 3 cạnh của $G$, nên ta muốn tìm một cận dưới cho $d_0 + d_3$.

Ta lại đánh dấu một đỉnh. Với ba đỉnh có 1 hoặc 2 cạnh, có đúng hai cách đánh dấu mà tại đỉnh được đánh dấu có một cạnh và một cạnh thiếu gặp nhau. Do đó $\frac23 (d_1 + d_2)$ là xác suất để một cặp đỉnh ngẫu nhiên tại một đỉnh ngẫu nhiên $v$ gồm một đỉnh kề và một đỉnh không kề với $v$. Trong giới hạn, xác suất này là giá trị trung bình của $2 x_v (1 - x_v)$, và $2 x (1 - x) \le \frac12$ với mọi số thực $x$. Ta được $d_1 + d_2 \le \frac34$, sai khác một sai số cấp $\frac1n$. Do đó trong giới hạn, ta có $d_0 + d_3 \ge \frac14$. Đây là định lý Goodman, và dạng chính xác với mọi $n$ được trình bày trong @sec:flga-averaging.

Hai chứng minh này có cùng các bước.

1. Các số chưa biết là mật độ của mọi đồ thị trên $m$ đỉnh, ở đây với $m = 3$. Đại lượng mà ta muốn đánh giá là một hàm tuyến tính của các mật độ đó.
2. Một đỉnh được đánh dấu và một bình phương cho một bất đẳng thức tuyến tính theo các mật độ, sai khác một sai số cấp $\frac1n$. Với định lý Goodman, bình phương đó là $(1 - 2x)^2 \ge 0$, nói cùng một điều với $2x(1-x) \le \frac12$.
3. Một tổ hợp của các bất đẳng thức cho ta cận cần tìm.

Bước cần đến ý tưởng là việc chọn cách đánh dấu và chọn các bình phương. Với $m = 3$, ta có thể đoán được lựa chọn đó. Với $m = 5$, có 34 đồ thị và rất nhiều bình phương, và khó thấy được tổ hợp đúng. Nhưng mọi hệ thức đều tuyến tính, và các bình phương được cho bởi các hệ số. Do đó máy tính có thể tìm kiếm các bình phương này.

::: pitfall pit:flga-limit-only (Phương pháp cho ta điều gì)
Phương pháp này cho các cận của mật độ khi $n$ tiến tới vô cùng. Sai số cấp $\frac1n$ của phương pháp che khuất các con số chính xác. Xét @eq:flga-first-square. Bất đẳng thức này không cho cận $\lfloor n^2/4 \rfloor$ của @thm:tur-mantel. Một bước bổ sung có thể loại bỏ sai số, và trong @sec:flga-pentagons, một đồ thị thổi phồng làm việc đó. Không phải lúc nào cũng có một bước như vậy.
:::

::: check chk:flga-opening
1. Tính $d_0, \dots, d_3$ cho $K_{3,3}$, và kiểm tra @eq:flga-edge-density.
2. Tại sao vectơ $d_2 = 1$, $d_0 = d_1 = d_3 = 0$ vi phạm @eq:flga-first-square khi $n$ lớn?
3. Với những đồ thị nào thì giá trị trung bình của các $(x_v - \rho)^2$ bằng 0?
:::

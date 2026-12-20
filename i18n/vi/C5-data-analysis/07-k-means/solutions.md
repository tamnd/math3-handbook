---
title: "Lời giải"
source: content/C5-data-analysis/07-k-means/solutions.md
source_hash: "df4bf53f"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:kmc-opening
1. $S(4, 2) = 7$. Các phân hoạch là $\{a\}, \{b, c, d\}$; $\{b\}, \{a, c, d\}$; $\{c\}, \{a, b, d\}$; $\{d\}, \{a, b, c\}$; $\{a, b\}, \{c, d\}$; $\{a, c\}, \{b, d\}$; và $\{a, d\}, \{b, c\}$.
2. Có. Cả hai đều đặt hai điểm đầu cùng nhau, hai điểm tiếp theo cùng nhau và điểm cuối cùng vào một cụm riêng. Chỉ có tên của các cụm là khác nhau.
3. Cách ghép tốt nhất gán cụm lớn cho các con chim Adelie và cụm còn lại cho các con chim Gentoo. 68 con chim Chinstrap không có cụm riêng, nên 68 con chim bị xếp sai.
:::

::: answer chk:kmc-problem
1. Trung bình của $\{0, 1\}$ là $\frac12$, nên $W = \frac14 + \frac14 = \frac12$, và $\{5\}$ cộng thêm 0. Theo @eq:kmc-pairs, các cặp có thứ tự của $\{0, 1\}$ có bình phương khoảng cách là 1 và 1, nên $W = \frac{1}{2 \cdot 2} \cdot 2 = \frac12$.
2. Một phép tịnh tiến theo $v$ tịnh tiến mỗi trung bình theo $v$, nên mỗi hiệu $x_i - \bar x_C$ giữ nguyên. Một thừa số $a$ nhân mỗi trung bình với $a$, nên mỗi hiệu được nhân với $a$ và mỗi bình phương chuẩn được nhân với $a^2$.
3. Đường trung trực của $m_1$ và $m_2$ là đường thẳng $x = 1$. Vậy $V_1$ là nửa mặt phẳng $x \le 1$ và $V_2$ là nửa mặt phẳng $x \ge 1$. Điểm $(1, 5)$ nằm trong cả hai ô, và phân hoạch Voronoi đặt nó vào $C_1$, cụm có chỉ số nhỏ nhất.
:::

::: answer chk:kmc-lloyd
1. Bước gán cho $\{0\}$ và $\{1, 4, 6\}$, vì 4 và 6 gần 1 hơn gần 0. Bước cập nhật dời các tâm đến 0 và $\frac{11}{3}$. Khi đó $W = 0 + \frac{64 + 1 + 49}{9} = \frac{114}{9}$.
2. Nếu không có quy tắc đó, một điểm cách đều hai tâm có thể đổi nhãn mà không có lợi gì. Khi đó các nhãn sẽ thay đổi trong khi $W$ giữ nguyên, và một cách gán nhãn có thể quay lại, nên chứng minh rằng không có cách gán nhãn nào xuất hiện hai lần sẽ không còn đúng.
3. Không. Tâm của một cụm rỗng không đóng góp gì vào $\varphi$ gần $M$, nên nó có thể dịch đi một chút theo mỗi hướng mà $\varphi$ không đổi. Vậy $\varphi(M') = \varphi(M)$ với một $M' \ne M$ nào đó gần $M$.
:::

::: answer chk:kmc-plusplus
1. Bình phương khoảng cách đến tâm gần nhất là 1 với điểm 1, 16 với điểm 4 và 1 với điểm 9, có tổng là 18. Vậy các xác suất là $\frac{1}{18}$, $\frac{16}{18}$ và $\frac{1}{18}$. Các tâm 0 và 10 có xác suất 0.
2. Các điểm khởi tạo cho phân hoạch đầu tiên của thuật toán Lloyd, với chi phí $\varphi$ của các điểm khởi tạo. Theo phần 1 của @thm:kmc-lloyd-terminates, chi phí không bao giờ tăng sau đó, nên chi phí cuối cùng cũng không vượt quá $8 (\ln k + 2) W_k$ theo kỳ vọng.
3. Phân hoạch $\{0, \dots, 0, 1, \dots, 1\}, \{L\}$ có $W = 2m \cdot \frac14 = \frac{m}{2}$. Mọi phân hoạch đặt điểm $L$ chung với các điểm khác đều có chi phí lớn hơn $\frac{m}{2}$ khi $L$ lớn. Vậy $W_2 = \frac{m}{2}$. Hai điểm khởi tạo đều lấy từ $2m + 1$ điểm cùng bỏ lỡ $L$ với xác suất $\frac{2m}{2m + 1} \cdot \frac{2m - 1}{2m} = \frac{2m - 1}{2m + 1}$. Khi đó cả hai điểm khởi tạo nằm trong $[0, 1]$, và riêng điểm $L$ đã có chi phí ít nhất $(L - 1)^2$. Vậy tỉ số so với $W_2$ ít nhất là $2 (L - 1)^2 / m$, và tỉ số này tăng không bị chặn.
:::

::: answer chk:kmc-hierarchical
1. Liên kết đơn nối 0 và 1 ở chiều cao 1, rồi nối $\{0, 1\}$ và 3 ở chiều cao 2, và sau đó nối điểm 7 ở chiều cao 4. Liên kết đầy đủ nối 0 và 1 ở chiều cao 1. Khi đó $d(\{0, 1\}, 3) = 3$ và $d(3, 7) = 4$, nên nó nối $\{0, 1\}$ và 3 ở chiều cao 3, và sau đó nối điểm 7 ở chiều cao $\max(7, 6, 4) = 7$.
2. Theo @prop:kmc-ward, độ bất tương đồng là $\frac{2 \cdot 3}{5} \cdot 25 = 30$.
3. Lần gộp cuối cùng có chiều cao lớn nhất, và theo @thm:kmc-single-mst nó là độ dài của cạnh dài nhất của cây khung nhỏ nhất.
:::

::: answer chk:kmc-validity
1. $s = \frac{3 - 2}{3} = \frac13$.
2. Mỗi cụm của phân hoạch này gặp mỗi cụm của phân hoạch kia tại một điểm, nên $I = 0$. Cả hai phân hoạch có hai cụm gồm hai điểm, nên $R = K = 2$. Với $\binom{4}{2} = 6$, giá trị kỳ vọng là $E = \frac{4}{6} = \frac23$. Vậy $\operatorname{ARI} = \frac{0 - 2/3}{2 - 2/3} = -\frac12$.
3. $W_k$ phụ thuộc vào số điểm $n$, miền giá trị của dữ liệu và số chiều, và không có công thức đơn giản nào cho giá trị của nó với dữ liệu không có cụm. Một tập tham chiếu gồm các điểm đều với cùng $n$ và cùng hộp có tất cả các tính chất này, nên $\log W_k$ của nó là giá trị đúng để so sánh.
:::

::: answer chk:kmc-limits
1. Nhân mọi khoảng cách với $\alpha > 0$ giữ nguyên thứ tự của chúng. Liên kết đơn chỉ xét thứ tự của các cạnh, nên nó thực hiện cùng các lần gộp theo cùng thứ tự, và việc dừng ở $k$ cụm cho cùng một phân hoạch.
2. Không. Với một phân hoạch tối ưu, phần 2 của @prop:kmc-voronoi nói rằng mỗi cụm nằm trong ô Voronoi của trung bình của chính nó, sai khác các trường hợp hòa. Các ô là lồi, nên bao lồi của một cụm nằm trong ô của nó. Hai ô chỉ gặp nhau trên đường trung trực của chúng, nên hai bao lồi chỉ có thể chạm nhau ở đó, và các bao lồi không chồng lên nhau. Điều tương tự đúng với mỗi điểm dừng của thuật toán Lloyd.
3. Với $n \ge 2$, có các phân hoạch gồm $j$ cụm với mỗi $j$ từ 1 đến $n$. Một hàm với $k$ cố định chỉ cho các phân hoạch thành nhiều nhất $k$ cụm, hoặc đúng $k$ cụm. Vậy nó bỏ sót phân hoạch thành $n$ điểm đơn lẻ khi $k < n$, và phân hoạch chỉ có một cụm khi $k > 1$.
:::

## Lời giải

::: solution exr:kmc-lloyd-hand
Bước gán đầu tiên đặt $C$ cùng với $A$, vì $\lVert C - A \rVert = 2 < \sqrt 8$, và đặt $D$, $E$ và $F$ cùng với $B$. Bước cập nhật cho các cụm $\{A, C\}$ và $\{B, D, E, F\}$ với các trung bình $(0, 1)$ và $(5.5, 1)$, và $W = 2 + 23 = 25$.

Bước gán tiếp theo chuyển $B$, điểm có bình phương khoảng cách 5 đến $(0, 1)$ và 13.25 đến $(5.5, 1)$. Bước cập nhật cho $\{A, B, C\}$ và $\{D, E, F\}$ với các trung bình $(\frac23, \frac23)$ và $(\frac{20}{3}, \frac43)$, và $W = \frac{16}{3} + \frac{16}{3} = \frac{32}{3}$. Bước gán thứ ba không đổi nhãn nào, nên thuật toán dừng sau hai bước cập nhật.
:::

::: solution exr:kmc-wcss-hand
Cụm $\{1, 2, 3\}$ có trung bình 2 và $W = 2$. Cụm $\{7, 8\}$ có $W = \frac12$, và $\{12\}$ có $W = 0$. Vậy phân hoạch thứ nhất có $W = 2.5$. Cụm $\{7, 8, 12\}$ có trung bình 9 và $W = 4 + 1 + 9 = 14$, nên phân hoạch thứ hai có $W = 16$. Theo @eq:kmc-pairs, các bình phương khoảng cách 1, 25 và 16 của các cặp trong $\{7, 8, 12\}$ cho $W = \frac{2 \cdot 42}{2 \cdot 3} = 14$.
:::

::: solution exr:kmc-silhouette-hand
Với điểm 3, $a = \frac{2 + 1}{2} = 1.5$ và $b = \frac{4 + 5}{2} = 4.5$, nên $s = \frac{3}{4.5} = \frac23$. Với điểm 7, $a = 1$ và $b = \frac{6 + 5 + 4}{3} = 5$, nên $s = \frac45$.
:::

::: solution exr:kmc-mean-gradient
Mỗi số hạng $\lVert y_i - c \rVert^2 = (y_i - c)^{\mathsf T} (y_i - c)$ có gradient theo $c$ là $2 (c - y_i)$. Vậy $\nabla f(c) = 2 \sum_i (c - y_i) = 2 m (c - \bar y)$, và ma trận Hessian là $2 m I$. Ma trận Hessian xác định dương, nên $f$ lồi chặt, và điểm tới hạn duy nhất $c = \bar y$ của nó là điểm cực tiểu duy nhất. Vì $f$ là một đa thức bậc 2, khai triển Taylor tại $\bar y$ là chính xác: $f(c) = f(\bar y) + 0 + \frac12 (c - \bar y)^{\mathsf T} (2 m I) (c - \bar y) = f(\bar y) + m \lVert c - \bar y \rVert^2$. Đây là @eq:kmc-mean.
:::

::: solution exr:kmc-move-point
1. Cho $A' = A \setminus \{x\}$ với trung bình $\bar a'$. Khi đó $\bar a' - x = \frac{a \bar a - x}{a - 1} - x = \frac{a}{a - 1} (\bar a - x)$. Theo @prop:kmc-ward cho $A'$ và $\{x\}$,
$$ W(A) - W(A') = \frac{a - 1}{a} \lVert \bar a' - x \rVert^2 = \frac{a}{a - 1} \lVert x - \bar a \rVert^2 . $$
Theo @prop:kmc-ward cho $B$ và $\{x\}$, $W(B \cup \{x\}) - W(B) = \frac{b}{b + 1} \lVert x - \bar b \rVert^2$. Lượng thay đổi của $W$ là giá trị thứ hai trừ giá trị thứ nhất.
2. Việc chuyển giữ $A'$ khác rỗng, nên phân hoạch mới có cùng số cụm. Trong một phân hoạch tối ưu, lượng thay đổi ít nhất là 0, nên
$$ \lVert x - \bar b \rVert^2 \ge \frac{b}{b + 1} \lVert x - \bar b \rVert^2 \ge \frac{a}{a - 1} \lVert x - \bar a \rVert^2 > \lVert x - \bar a \rVert^2 $$
khi $x \ne \bar a$. Vậy điểm đó gần trung bình của chính nó hơn hẳn so với mọi trung bình khác.
:::

::: solution exr:kmc-ward-pairs
Theo @eq:kmc-pairs, $2 (a + b) W(A \cup B)$ là tổng các bình phương khoảng cách trên các cặp có thứ tự của $A \cup B$. Các cặp bên trong $A$ cho $2 a W(A)$, các cặp bên trong $B$ cho $2 b W(B)$, và các cặp nằm giữa hai cụm cho hai lần $P = \sum_{i \in A} \sum_{l \in B} \lVert x_i - x_l \rVert^2$. Với một $l \in B$ cố định, @eq:kmc-mean với $c = x_l$ cho $\sum_{i \in A} \lVert x_i - x_l \rVert^2 = W(A) + a \lVert \bar a - x_l \rVert^2$. Lấy tổng theo $l$ và áp dụng @eq:kmc-mean một lần nữa cho các điểm của $B$ với $c = \bar a$:
$$ P = b W(A) + a \bigl( W(B) + b \lVert \bar b - \bar a \rVert^2 \bigr) . $$
Vậy $(a + b) W(A \cup B) = a W(A) + b W(B) + P = (a + b) \bigl( W(A) + W(B) \bigr) + a b \lVert \bar a - \bar b \rVert^2$. Chia cho $a + b$.
:::

::: solution exr:kmc-ari-self
Với $\mathcal{V} = \mathcal{U}$, bảng là đường chéo, nên $I = R = K$. Khi đó tử số $R - E$ bằng mẫu số $\frac12 (R + R) - E$, và $\operatorname{ARI} = 1$, kể cả khi mẫu số bằng 0 theo quy ước.

Với chiều ngược lại, viết $N = \binom{n}{2}$. Vì $R, K \le N$, ta có $\frac12 (R + K) \ge \sqrt{R K} \ge R K / N = E$. Dấu bằng cần $R = K$ và $R \in \{0, N\}$, nên mẫu số bằng 0 chỉ khi cả hai phân hoạch đều là các điểm đơn lẻ hoặc cả hai đều là một cụm. Trong các trường hợp này $\mathcal{U} = \mathcal{V}$. Ngoài các trường hợp đó, $\operatorname{ARI} = 1$ nghĩa là $I = \frac12 (R + K)$. Cùng với $I \le R$ và $I \le K$, điều này cho $I = R = K$. Mà $\binom{x + y}{2} = \binom{x}{2} + \binom{y}{2} + x y$, nên $\sum_b \binom{n_{ab}}{2} \le \binom{u_a}{2}$, với dấu bằng chỉ khi có một $n_{ab}$ bằng $u_a$. Vậy $I = R$ nghĩa là mỗi $U_a$ nằm trong một $V_b$, và $I = K$ nghĩa là mỗi $V_b$ nằm trong một $U_a$. Do đó $\mathcal{U} = \mathcal{V}$.
:::

::: solution exr:kmc-lloyd-ties
1. Chi phí $W(\mathcal{C}^t)$ chỉ phụ thuộc vào phân hoạch, và nó giảm thật sự khi các nhãn còn thay đổi. Vậy không có phân hoạch nào xuất hiện hai lần, và số bước nhiều nhất bằng số phân hoạch thành nhiều nhất $k$ cụm khác rỗng, $\sum_{j=1}^{k} S(n, j)$.
2. Điểm 0 gần 1 hơn, điểm 3 chính là tâm 3, và điểm 2 có khoảng cách 1 đến cả hai tâm. Vậy nó giữ nhãn của mình, và phân hoạch $\{0, 2\}, \{3\}$ lại có các trung bình 1 và 3. Ta có $\varphi(1, 3) = 1 + 1 + 0 = 2$, và với $0 < \varepsilon < 1$
$$ \varphi(1, 3 - \varepsilon) = 1 + (1 - \varepsilon)^2 + \varepsilon^2 = 2 - 2 \varepsilon + 2 \varepsilon^2 < 2 . $$
Điểm 2 có hai tâm gần nhất, nên giả thiết của phần 3 không thỏa.
3. Từ 1 và $3 - \varepsilon$, điểm 2 nhập vào tâm thứ hai. Các trung bình trở thành 0 và 2.5, và bước gán tiếp theo không đổi nhãn nào. Thuật toán dừng tại $\{0\}, \{2, 3\}$ với $W = \frac12$, giá trị tối ưu $W_2$.
:::

::: solution exr:kmc-first-centre-median
1. Theo bất đẳng thức tam giác, $\lVert x_i - x_a \rVert \le \lVert x_i - c^* \rVert + \lVert c^* - x_a \rVert$. Lấy trung bình theo $a \in A$ và lấy tổng theo $i \in A$:
$$ \frac{1}{|A|} \sum_{a \in A} \sum_{i \in A} \lVert x_i - x_a \rVert \le \sum_{i \in A} \lVert x_i - c^* \rVert + \sum_{a \in A} \lVert c^* - x_a \rVert = 2 \sum_{i \in A} \lVert x_i - c^* \rVert . $$
2. Với $k = 1$, phép khởi tạo chọn đều một điểm. Theo @lem:kmc-first-centre cho tập mọi điểm, $E \, \varphi(M) = 2 W(\{1, \dots, n\}) = 2 W_1$. Bước gán đầu tiên đặt mọi điểm vào một cụm, và bước cập nhật dời tâm đến trung bình, với chi phí $W_1$.
:::

::: solution exr:kmc-single-spacing
Cho $e_1, \dots, e_{n-1}$ là các cạnh của cây khung nhỏ nhất $F_{n-1}$ theo thứ tự tăng dần, như trong chứng minh của @thm:kmc-single-mst. Cho $\Gamma$ là các thành phần của $F_{n-k} = \{e_1, \dots, e_{n-k}\}$, tức là $k$ cụm của liên kết đơn. Chứng minh đó chỉ ra rằng $e_{n-k+1}$ là cạnh ngắn nhất giữa hai thành phần của $F_{n-k}$. Vậy độ giãn cách của $\Gamma$ là độ dài của $e_{n-k+1}$, cạnh dài thứ $(k - 1)$ của $F_{n-1}$.

Cho $\Gamma' \ne \Gamma$ là một phân hoạch khác thành $k$ cụm khác rỗng. Nếu mỗi cụm của $\Gamma$ nằm trong một cụm của $\Gamma'$, thì $\Gamma$ sẽ mịn hơn $\Gamma'$, và với cùng số cụm thì $\Gamma = \Gamma'$. Vậy có một cụm của $\Gamma$ gặp hai cụm của $\Gamma'$. Cụm này là một cây với các cạnh lấy từ $F_{n-k}$, và một trong các cạnh của nó nối hai cụm của $\Gamma'$. Cạnh đó ngắn hơn $e_{n-k+1}$, nên độ giãn cách của $\Gamma'$ nhỏ hơn của $\Gamma$. Kleinberg và Tardos dùng lập luận này [@kleinberg2006].
:::

::: solution exr:kmc-lance-williams
1. Viết $s = d(A, C)$ và $t = d(B, C)$. Liên kết đầy đủ: các cặp giữa $A \cup B$ và $C$ là các cặp giữa $A$ và $C$ cùng các cặp giữa $B$ và $C$, nên $d(A \cup B, C) = \max(s, t) = \frac12 s + \frac12 t + \frac12 \lvert s - t \rvert$. Liên kết trung bình: tổng trên các cặp giữa $A \cup B$ và $C$ là $a c \, s + b c \, t$, và có $(a + b) c$ cặp. Vậy $d(A \cup B, C) = \frac{a s + b t}{a + b}$.
2. Cho $m$ là trung bình của $A \cup B$. Chứng minh của @thm:kmc-lance-williams cho
$$ \lVert m - \bar c \rVert^2 = \frac{a}{a + b} \lVert \bar a - \bar c \rVert^2 + \frac{b}{a + b} \lVert \bar b - \bar c \rVert^2 - \frac{ab}{(a + b)^2} \lVert \bar a - \bar b \rVert^2 , $$
đây chính là @eq:kmc-lance-williams với các hệ số đã cho.
3. Cả ba cặp có $d = 1$, nên lần gộp đầu tiên ở chiều cao 1, chẳng hạn của $A$ và $B$. Theo phần 2, độ bất tương đồng của $A \cup B$ và $C$ là $\frac12 + \frac12 - \frac14 = \frac34$, bình phương đường cao của tam giác. Vậy lần gộp thứ hai thấp hơn lần thứ nhất, và các chiều cao không thể vẽ thành một cây có chiều cao tăng dần.
:::

::: solution exr:kmc-plusplus
Viết $W(U) = \sum_{A \subseteq U} W(A)$ trên các cụm chưa được phủ, $\varphi = \varphi_C(M) + \varphi_U(M)$, và $\varphi_A = \varphi_A(M)$. Vì việc thêm tâm không bao giờ làm tăng chi phí, mọi chi phí dưới đây không vượt quá giá trị của chúng với $M$.

Với $t = 0$, khẳng định trở thành $\varphi \le \varphi_C + 8 W(U) + \varphi_U$, và điều này đúng. Với $t = u = 1$, tâm mới nằm trong cụm chưa được phủ với xác suất $\varphi_U / \varphi$, và khi đó @lem:kmc-uncovered-cluster chặn chi phí kỳ vọng bởi $\varphi_C + 8 W(U)$. Trong trường hợp còn lại, chi phí không vượt quá $\varphi$. Vậy chi phí kỳ vọng không vượt quá $\varphi_C + 8 W(U) + \frac{\varphi_C}{\varphi} \varphi \le 2 \bigl( \varphi_C + 8 W(U) \bigr)$, và $1 + H_1 = 2$.

Với bước quy nạp, giả sử khẳng định đúng với $(t - 1, u)$ và $(t - 1, u - 1)$. Tâm mới đầu tiên nằm trong $C$ với xác suất $\varphi_C / \varphi$. Khi đó $u$ giữ nguyên, và khẳng định với $(t - 1, u)$ cho chặn trên $\bigl( \varphi_C + 8 W(U) \bigr) (1 + H_{t-1}) + \frac{u - t + 1}{u} \varphi_U$. Tâm mới đầu tiên nằm trong cụm chưa được phủ $A$ với xác suất $\varphi_A / \varphi$. Khi đó $A$ trở thành được phủ, chi phí mới kỳ vọng của nó không vượt quá $8 W(A)$ theo @lem:kmc-uncovered-cluster, và các điểm chưa được phủ có chi phí không vượt quá $\varphi_U - \varphi_A$. Khẳng định với $(t - 1, u - 1)$ cho chặn trên $\bigl( \varphi_C + 8 W(U) \bigr) (1 + H_{t-1}) + \frac{u - t}{u - 1} (\varphi_U - \varphi_A)$. Theo bất đẳng thức trung bình lũy thừa, $\sum_A \varphi_A^2 \ge \varphi_U^2 / u$, nên
$$ \sum_{A} \frac{\varphi_A}{\varphi} (\varphi_U - \varphi_A) \le \frac{\varphi_U^2}{\varphi} \cdot \frac{u - 1}{u} . $$
Cộng hai trường hợp lại. Với $\varphi_C + \varphi_U = \varphi$, kết quả không vượt quá
$$ \bigl( \varphi_C + 8 W(U) \bigr) (1 + H_{t-1}) + \frac{u - t}{u} \varphi_U + \frac{\varphi_C \, \varphi_U}{u \, \varphi} . $$
Số hạng cuối không vượt quá $\varphi_C / u \le \varphi_C / t$, và $H_{t-1} + \frac1t = H_t$. Điều này chứng minh khẳng định.

Với định lý, giả sử tâm đầu tiên nằm trong cụm tối ưu $A$. Theo @lem:kmc-first-centre, chi phí kỳ vọng của nó là $2 W(A)$. Áp dụng khẳng định với $t = u = k - 1$ và $C = A$:
$$ E \, \varphi(M) \le \bigl( 2 W(A) + 8 W_k - 8 W(A) \bigr) (1 + H_{k-1}) \le 8 W_k (1 + H_{k-1}) . $$
Cuối cùng $H_{k-1} \le 1 + \ln k$ cho $8 (\ln k + 2) W_k$.
:::

::: solution exr:kmc-kleinberg
Cho $f$ bất biến theo thang đo và nhất quán. Giả sử $\Gamma_0 = f(d_0)$ là một phân hoạch mịn thật sự của $\Gamma_1 = f(d_1)$. Chọn $\varepsilon$ với $0 < \varepsilon \le \min d_0 / \max d_0$ và $L \ge \max d_1 / \min d_1$, trên các cặp $i \ne j$. Đặt $d(i, j) = \varepsilon$ khi $i$ và $j$ thuộc cùng một cụm của $\Gamma_0$. Đặt $d(i, j) = 1$ khi $i$ và $j$ thuộc cùng một cụm của $\Gamma_1$ nhưng thuộc các cụm khác nhau của $\Gamma_0$. Đặt $d(i, j) = L$ khi $i$ và $j$ thuộc các cụm khác nhau của $\Gamma_1$.

Theo tính bất biến theo thang đo, $f(\beta d_0) = \Gamma_0$ với $\beta = 1 / \max d_0$, và mọi giá trị của $\beta d_0$ nằm trong $[\varepsilon, 1]$. Bên trong các cụm của $\Gamma_0$ ta có $d = \varepsilon \le \beta d_0$, và giữa các cụm đó ta có $d \ge 1 \ge \beta d_0$. Vậy tính nhất quán cho $f(d) = \Gamma_0$.

Cũng vậy, $f(\alpha d_1) = \Gamma_1$ với $\alpha = 1 / \min d_1$, và mọi giá trị của $\alpha d_1$ nằm trong $[1, L]$. Bên trong các cụm của $\Gamma_1$ ta có $d \le 1 \le \alpha d_1$, và giữa các cụm đó ta có $d = L \ge \alpha d_1$. Vậy tính nhất quán cho $f(d) = \Gamma_1 \ne \Gamma_0$, một mâu thuẫn.

Với $n \ge 2$, phân hoạch thành các điểm đơn lẻ là một phân hoạch mịn thật sự của phân hoạch chỉ có một cụm. Một hàm phong phú sẽ có cả hai phân hoạch này trong miền giá trị của nó, điều mà phần đầu đã loại trừ.
:::

::: solution exr:kmc-seeding-compute
Chương trình tìm được $W^* = 130.36$ và $\Delta = 18.13$, nên $\Delta^2 = 328.82 > 2 W^* = 260.72$. Các điểm khởi tạo đều cho tỉ số trung bình 63.56 và tỉ số xấu nhất 176.34, với 4 lần chạy đạt $W^*$. Các điểm khởi tạo k-means++ cho tỉ số trung bình 2.160 và tỉ số xấu nhất 22.57, với 94 lần chạy đạt $W^*$. Trước khi chạy thuật toán Lloyd, các điểm khởi tạo có tỉ số trung bình 243.65 với cách khởi tạo đều và 4.286 với k-means++. Phép kiểm thử `TestKnownOptimum` kiểm tra các con số này.
:::

::: solution exr:kmc-iris-kmeans
Bảng có các hàng $(50, 0, 0)$, $(0, 48, 14)$ và $(0, 2, 36)$ theo setosa, versicolor và virginica, nên 16 bông hoa bị xếp sai. Chỉ số Rand hiệu chỉnh là 0.7302 và $W = 78.85$, thấp hơn phép cắt Ward với $W = 79.30$. Phép kiểm thử `TestIris` kiểm tra các con số này.
:::

::: solution exr:kmc-raw-penguins
Bảng có các hàng $(112, 52, 1)$, $(39, 16, 52)$ và $(0, 0, 70)$ theo Adelie, Chinstrap và Gentoo, với các kích thước 165, 107 và 70. Vậy 144 con chim bị xếp sai, và chỉ số Rand hiệu chỉnh là 0.3191. Khối lượng cơ thể trung bình là 3518, 4449 và 5435 g. Khối lượng cơ thể có phương sai $6.43 \cdot 10^5$, so với 198 trở xuống của các cột khác, nên nó chiếm gần hết các bình phương khoảng cách. Các cụm là ba dải khối lượng cơ thể, và chúng cắt ngang các loài. Phép kiểm thử `TestPenguinExercises` kiểm tra các con số này.
:::

::: solution exr:kmc-penguins-two
Bảng có các hàng $(151, 68, 0)$ và $(0, 0, 123)$ theo Adelie, Chinstrap và Gentoo. Các con chim Adelie và Chinstrap chung một cụm, nên 68 con chim bị xếp sai. Chỉ số Rand hiệu chỉnh là 0.6551, $W = 564.05$ và hệ số silhouette là 0.5315, lớn nhất trên $k = 2, \dots, 8$. Phép kiểm thử `TestPenguinExercises` kiểm tra ba con số đầu.
:::

::: solution exr:kmc-lean-midpoint
```lean
import Mathlib.Tactic.Ring
import Mathlib.Basic.Real.Basic

theorem kmc_midpoint (a b c : ℝ) :
    (a - c) ^ 2 + (b - c) ^ 2 = (a - (a + b) / 2) ^ 2 + (b - (a + b) / 2) ^ 2 + 2 * ((a + b) / 2 - c) ^ 2 := by
  ring
```
Cả hai vế là các đa thức theo $a$, $b$ và $c$ với hệ số hữu tỉ, và chúng khai triển ra cùng một dạng chuẩn tắc. Tactic `ring` tính các dạng chuẩn tắc này trong trường $\mathbb{R}$, nơi phép chia cho 2 là phép nhân với nghịch đảo của 2. Vì $2 (m - c)^2 \ge 0$, với dấu bằng chỉ tại $c = m$, đẳng thức cho thấy $m$ cho tổng nhỏ nhất, trường hợp hai điểm của @prop:kmc-mean.
:::

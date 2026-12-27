---
title: "Những cây đi qua mỗi lát cắt"
source: content/C7-combinatorial-optimization/03-paths-trees/06-spst-cut-relaxation.md
source_hash: "be05b000"
translator: agent
reviewed_by: ""
---

Sáu thị trấn nằm trên một đường vành đai, và mỗi đoạn trong sáu đoạn đường có chi phí 1. Một mạng đường nối chúng phải có một con đường đi ra khỏi mỗi nhóm thị trấn. Ta hãy chỉ đòi hỏi điều này: mỗi nhóm $U$ có ít nhất một đơn vị đường đi qua ranh giới của nó, và được phép dùng những phần của con đường. Khi đó một nửa của mỗi đoạn là đủ. Một đường cong khép kín bao quanh một số thị trấn, nhưng không phải tất cả, cắt đường vành đai ít nhất hai lần, nên nó gặp $\tfrac12 + \tfrac12 = 1$ đơn vị. Giá là 3. Một mạng đường thật cần năm đoạn và tốn 5. @fig:spst-cut-gap vẽ cả hai.

::: figure fig:spst-cut-gap {fig=c7-spst-cut-gap width=0.85}
Một vòng gồm sáu thị trấn với các chi phí đơn vị. Bên trái: mỗi cạnh có giá trị $\tfrac12$, và tổng là 3. Đường nét đứt tách một nhóm thị trấn khỏi phần còn lại. Nó cắt hai cạnh, nên nhóm này có một đơn vị đi qua ranh giới của mình. Bên phải: một cây khung có năm cạnh.
:::

## Bài toán nới lỏng theo lát cắt

Với một tập đỉnh $U$ của một đồ thị, cho $\delta(U)$ là tập các cạnh có đúng một đầu trong $U$. Trong mục này, $G = (V, E)$ là một đồ thị liên thông có $n \ge 2$ đỉnh và các chi phí $c \ge 0$. Bài toán
$$ \min cx \quad \text{với ràng buộc} \quad x \ge 0, \quad x(\delta(U)) \ge 1 \ \ (\emptyset \ne U \subsetneq V) $$ {#eq:spst-cut-relaxation}
là **bài toán nới lỏng theo lát cắt** của bài toán tìm một cây khung rẻ nhất. Một cây khung có một cạnh trong mỗi lát cắt, nên đây là một bài toán nới lỏng (@def:gopt-relaxation), và giá trị $r$ của nó nhiều nhất bằng chi phí của một cây rẻ nhất. Vòng đường ở trên cho thấy $r$ có thể nhỏ hơn. Nhỏ hơn bao nhiêu?

Ta trả lời bằng một hình ảnh về thời gian. Bấm đồng hồ ở $\tau = 0$. Ở thời điểm $\tau$, mọi cạnh có $c_e \le \tau$ đều mở. Cho $\kappa(\tau)$ là số thành phần của đồ thị gồm các cạnh đang mở. Một cây rẻ nhất $T$ của thuật toán Kruskal nối các thành phần này bằng $\kappa(\tau) - 1$ cạnh có chi phí lớn hơn $\tau$. Mỗi cạnh $e \in T$ được đếm trong các thời điểm $\tau$ từ 0 đến $c_e$, nên
$$ c(T) = \int_0^\infty (\kappa(\tau) - 1) \, d\tau . $$ {#eq:spst-clock}
Trên bản đồ có 8 thành phần trong khoảng thời gian 4, rồi các thành phần BDEGH, A, C và F trong khoảng thời gian 1, rồi một thành phần. Quả đúng là $7 \cdot 4 + 3 \cdot 1 = 31$.

::: proposition prop:spst-cut-gap (Khe của bài toán nới lỏng theo lát cắt) {lean="none: Mathlib không có bài toán quy hoạch tuyến tính trên đồ thị; được các phép thử Go kiểm tra"}
Cho $G$ là một đồ thị liên thông có $n \ge 2$ đỉnh và các chi phí $c \ge 0$. Cho $T$ là một cây khung rẻ nhất và $r$ là giá trị của @eq:spst-cut-relaxation. Khi đó
$$ r \le c(T) \le 2 \Bigl( 1 - \frac1n \Bigr) r . $$
Với chu trình có $n$ cạnh và các chi phí đơn vị, bất đẳng thức thứ hai là một đẳng thức.
:::

::: proof
Bất đẳng thức thứ nhất rõ ràng từ bài toán nới lỏng. Bài toán đối ngẫu có một số $y_U \ge 0$ cho mỗi $U$ có $\emptyset \ne U \subsetneq V$. Các số của những lát cắt chứa một cạnh $e$ có tổng nhiều nhất bằng $c_e$, và $\sum_U y_U$ cần lớn nhất. Cho $y_U$ là *một nửa khoảng thời gian* mà $U$ là một thành phần. Ở một thời điểm $\tau \ge c_e$, hai đầu của $e$ ở trong cùng một thành phần, và $e$ không nằm trong lát cắt nào. Ở một thời điểm $\tau < c_e$, cạnh $e$ nằm trong các lát cắt $\delta(U)$ của nhiều nhất hai thành phần $U$. Vậy tổng cho $e$ nhiều nhất bằng $2 \cdot \tfrac12 c_e = c_e$, và $y$ chấp nhận được. Chừng nào $\kappa(\tau) \ge 2$, ta có $\kappa(\tau) \le n$ và vì thế $\kappa(\tau) - 1 \le (1 - \tfrac1n) \kappa(\tau)$. Do đó
$$ c(T) = \int_0^\infty (\kappa(\tau) - 1) \, d\tau \le \Bigl( 1 - \frac1n \Bigr) \int_{\kappa(\tau) \ge 2} \kappa(\tau) \, d\tau = 2 \Bigl( 1 - \frac1n \Bigr) \sum_U y_U \le 2 \Bigl( 1 - \frac1n \Bigr) r . $$
Bước cuối cùng là tính đối ngẫu yếu (@prop:pldy-duality). Với chu trình, $x = \tfrac12$ trên mỗi cạnh chấp nhận được, và $y_{\{v\}} = \tfrac12$ cho mỗi đỉnh chấp nhận được trong bài toán đối ngẫu. Cả hai có giá trị $\tfrac n2$, nên $r = \tfrac n2$. Và $2 (1 - \tfrac1n) \tfrac n2 = n - 1 = c(T)$.
:::

Các thành phần lớn dần trong khi đồng hồ chạy, và trả tiền cho các cạnh: đây là một phương pháp cũng dùng được cho những bài toán khác. Chương 10 dùng nó cho các mạng chỉ nối một số cặp đỉnh.

::: example ex:spst-map-relaxation (Bản đồ, và một món nợ từ Chương 1)
Trên bản đồ, đồng hồ cho $y$ có tổng $\tfrac12 (8 \cdot 4 + 4 \cdot 1) = 18$. Vậy $r \ge 18$. Thật ra $r = 19$. Để có cận trên, hãy lấy một nửa của mỗi con đường trong lộ trình A, B, C, F, G, D, E, H. Mỗi lát cắt có ít nhất hai con đường của lộ trình, và lộ trình dài 38 km. Để có cận dưới, hãy lấy $y_{\{A\}} = y_{\{F\}} = 3$, $y_{\{v\}} = 2$ cho sáu thị trấn còn lại, và $y_{\{C, F\}} = 1$. Tổng là $6 + 12 + 1 = 19$. Con đường AC trả $3 + 2 + 1 = 6$, con đường FG trả $3 + 2 + 1 = 6$, con đường CF trả $2 + 3 = 5$, và bạn có thể kiểm tra chín con đường còn lại.

@sec:gopt-opening không có chứng minh ngắn cho việc không lộ trình nào ngắn hơn 38 km. Đây là chứng minh ấy. Một lộ trình đi qua mỗi lát cắt ít nhất hai lần, kể cả khi nó đi từ thị trấn này đến thị trấn khác theo các đường đi ngắn nhất. Vậy một nửa của nó chấp nhận được trong @eq:spst-cut-relaxation, và một nửa độ dài của nó ít nhất bằng 19.
:::

## Phân hoạch

Một nửa trong chứng minh bị mất vì mỗi cạnh có hai đầu. Ta lấy lại được nó nếu đếm mỗi cạnh một lần. Với một phân hoạch $\mathcal{P}$ của $V$ thành $\lvert \mathcal{P} \rvert \ge 2$ lớp khác rỗng, cho $\delta(\mathcal{P})$ là tập các cạnh giữa những lớp khác nhau. Một cây khung nối các lớp, nên nó có ít nhất $\lvert \mathcal{P} \rvert - 1$ cạnh trong $\delta(\mathcal{P})$. Với vòng đường và sáu đỉnh đơn lẻ của nó, điều này nói rằng $x(E) \ge 5$, và vectơ với các số một nửa bị loại.

::: theorem thm:spst-partition (Các phân hoạch là đủ) {lean="none: Mathlib không có tập đa diện của các cây khung; được các phép thử Go kiểm tra"}
Cho $G$ là một đồ thị liên thông có $n \ge 2$ đỉnh, và cho $R$ là tập các nghiệm của
$$ x \ge 0, \qquad x(\delta(\mathcal{P})) \ge \lvert \mathcal{P} \rvert - 1 \ \text{ với mỗi phân hoạch } \mathcal{P} \text{ có } \lvert \mathcal{P} \rvert \ge 2 . $$ {#eq:spst-partition-system}
Khi đó $\min \{cx : x \in R\}$ là chi phí của một cây khung rẻ nhất với mỗi $c \ge 0$. Hơn nữa, $R$ là tập tất cả các vectơ $p + q$, trong đó $p$ thuộc đa diện cây khung và $q \in \mathbb{R}^E$, $q \ge 0$. Các góc của $R$ là các vectơ liên thuộc của các cây khung.
:::

::: proof
Cho $c \ge 0$ và cho $T$ là một cây khung rẻ nhất. Khi đó $\chi^T \in R$. Bài toán đối ngẫu có một số $y_{\mathcal{P}} \ge 0$ cho mỗi phân hoạch. Cho số này là khoảng thời gian mà $\mathcal{P}$ là phân hoạch thành các thành phần. Một cạnh $e$ chỉ nằm giữa hai thành phần ở các thời điểm $\tau < c_e$, nên tổng cho $e$ nhiều nhất bằng $c_e$. Giá trị là $\sum_{\mathcal{P}} (\lvert \mathcal{P} \rvert - 1) y_{\mathcal{P}} = \int_0^\infty (\kappa(\tau) - 1) \, d\tau = c(T)$ theo @eq:spst-clock. Vậy $\chi^T$ tối ưu theo tính đối ngẫu yếu.

Cho $P$ là đa diện cây khung và $D$ là tập các vectơ $p + q$. Mỗi $\chi^T$ thuộc $R$, và tăng các tọa độ thì không hại gì, nên $D \subseteq R$. Theo @thm:lpsx-minkowski-weyl, $D$ là tập nghiệm của hữu hạn bất đẳng thức $ax \ge \beta$. Nếu $x \in D$, ta có thể tăng mỗi tọa độ bao nhiêu tùy ý mà vẫn ở trong $D$, nên $a \ge 0$. Theo phần đầu, giá trị nhỏ nhất của $ax$ trên $R$ đạt được tại một cây khung. Vectơ của cây này thuộc $D$, nên giá trị nhỏ nhất ít nhất bằng $\beta$. Do đó $R \subseteq D$.

Nếu $x = p + q$ với $q \ne 0$, thì $x$ là điểm giữa của $p$ và $p + 2q$, nên nó không phải là góc. Vì thế một góc của $D$ nằm trong $P$, và nó là một góc của $P$, tức là một vectơ $\chi^T$. Ngược lại, mọi $x \in D$ thỏa $x(E) \ge n - 1$, và đẳng thức xảy ra tại đúng các điểm của $P$. Vậy $P$ là một mặt của $D$, và các góc của $P$ là góc của $D$.
:::

::: pitfall pit:spst-negative-edge (Chi phí âm)
Cả hai bài toán của mục này có nghiệm $x + \lambda \chi^{\{e\}}$ với mỗi nghiệm $x$ và $\lambda \ge 0$. Nếu một cạnh có chi phí âm, chúng không bị chặn, dù có một cây khung rẻ nhất. Hệ @eq:spst-tree-system có phương trình $x(E) = n - 1$ và dùng được cho mọi chi phí. Để dùng các phân hoạch với chi phí âm, trước hết hãy cộng cùng một số vào mọi chi phí. Việc này thay đổi chi phí của mọi cây khung một lượng như nhau.
:::

::: check chk:spst-cut-relaxation
1. Giá trị của bài toán nới lỏng theo lát cắt cho đồ thị đầy đủ trên $n$ đỉnh với các chi phí đơn vị là bao nhiêu?
2. Cho $G$ là một cây, với các chi phí $c \ge 0$ bất kỳ. Chứng minh rằng bài toán nới lỏng theo lát cắt không làm mất gì. Nó làm mất bao nhiêu với một tam giác có các chi phí đơn vị?
3. Kiểm tra cận của @prop:spst-cut-gap cho bản đồ với $r = 19$.
:::

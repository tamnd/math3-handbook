---
title: "Hình tròn và hào"
source: content/C7-combinatorial-optimization/05-weighted-matchings/04-wmat-dual.md
source_hash: "45c9c72c"
translator: agent
reviewed_by: ""
---

Sáu ngôi làng nằm trong hai thung lũng, mỗi thung lũng có ba làng. Trong một thung lũng, hai làng bất kỳ cách nhau 1 km, còn đường từ thung lũng này sang thung lũng kia dài 10 km. Ba cặp phải đi tổng cộng ít nhất bao nhiêu? Mỗi thung lũng có một số lẻ làng, nên phải có một cặp đi sang thung lũng kia. Cách ghép cặp tốt nhất có một cặp nối hai thung lũng và một cặp trong mỗi thung lũng. Nó có chi phí $10 + 1 + 1 = 12$.

Bây giờ hãy thử chứng minh điều này bằng các hình tròn. Trong một thung lũng có các làng $a, b, c$, ta cần
$$ y_a + y_b \le 1, \qquad y_b + y_c \le 1, \qquad y_a + y_c \le 1 . $$
Cộng ba quy tắc lại, ta thấy tổng ba bán kính nhiều nhất là $3/2$. Vậy cả sáu hình tròn có tổng nhiều nhất là 3. Các hình tròn chỉ chứng minh được rằng ba cặp đi ít nhất 3 km. Con số này cách rất xa 12.

## Khe từ đâu mà có

Bài toán quy hoạch tuyến tính cũng thấy đúng khe này. Hãy cho mỗi cạnh trong một thung lũng giá trị $1/2$ và mỗi cạnh nối hai thung lũng giá trị 0, như ở phần bên trái của @fig:wmat-triangles. Tại mỗi làng, các giá trị có tổng 1. Vậy $x$ này thỏa mọi phương trình của một cặp ghép hoàn hảo, và nó có chi phí $6 \cdot \frac12 = 3$.

::: figure fig:wmat-triangles {fig=c7-wmat-triangles width=0.95}
Bên trái: mỗi cạnh nét liền có giá trị 1/2, và chi phí là 3. Các cạnh nét chấm giữa hai tam giác có chi phí 10 mỗi cạnh. Bên phải: mỗi làng có một hình tròn bán kính 1/2, và một con hào rộng 9 bao quanh một tam giác. Các cạnh đậm tạo thành một cặp ghép có chi phí 12. Hình không vẽ theo tỉ lệ.
:::

Nghiệm gồm các số một nửa sai ở đâu? Không có cặp nào ra khỏi thung lũng $S = \{a, b, c\}$. Một cặp ghép hoàn hảo không thể như thế. Nó phủ ba làng của $S$, và mỗi cặp nằm trong $S$ phủ hai làng. Vậy số cạnh của nó giữa $S$ và phần còn lại là số lẻ, do đó ít nhất bằng 1. Tổng quát, với một tập đỉnh $S$, ta viết $\delta(S)$ cho tập các cạnh có đúng một đầu mút trong $S$. Tập này là *lát cắt* của $S$. Nếu $\lvert S \rvert$ lẻ thì $\delta(S)$ là một **lát cắt lẻ**. Mỗi cặp ghép hoàn hảo $M$ thỏa
$$ \lvert M \cap \delta(S) \rvert \ge 1 \qquad \text{với mỗi tập } S \text{ có số đỉnh lẻ} . $$ {#eq:wmat-odd-cut}

Một ràng buộc mới của bài toán gốc là một ẩn mới của bài toán đối ngẫu. Ẩn của tập $S$ là một số $y_S \ge 0$. Bạn có thể xem nó là bề rộng của một con *hào*: một vành nước bao quanh mọi làng của $S$ và các hình tròn của chúng. Một con đường nằm trong $S$ không vượt qua hào. Một con đường ra khỏi $S$ phải vượt qua hào, nên nó dài thêm $y_S$ so với tổng hai bán kính.

Trong ví dụ, lấy $y_v = 1/2$ cho mỗi làng và một con hào rộng 9 quanh $S$. Một con đường trong thung lũng dài $\frac12 + \frac12 = 1$ km. Một con đường nối hai thung lũng dài $\frac12 + 9 + \frac12 = 10$ km. Mỗi cách ghép cặp đi ra khỏi cả sáu hình tròn và vượt qua hào ít nhất một lần. Vậy nó dài ít nhất $6 \cdot \frac12 + 9 = 12$ km. Điều này chứng minh rằng 12 là giá trị tốt nhất.

## Bài toán đối ngẫu

::: definition def:wmat-dual (Đối ngẫu với các tập lẻ) {lean="none: Mathlib không có bài toán quy hoạch tuyến tính cho cặp ghép"}
Cho $G = (V, E)$ là một đồ thị với các chi phí $c \in \mathbb{R}^E$. Gọi $\mathcal{O}$ là họ mọi tập $S \subseteq V$ có $\lvert S \rvert$ lẻ và $\lvert S \rvert \ge 3$. *Bài toán quy hoạch cặp ghép* có một ẩn $x_e$ cho mỗi cạnh và là
$$ \min \sum_{e \in E} c_e x_e \quad \text{với điều kiện} \quad x(\delta(v)) = 1 \ (v \in V), \quad x(\delta(S)) \ge 1 \ (S \in \mathcal{O}), \quad x \ge 0 . $$ {#eq:wmat-primal}
Đối ngẫu của nó có một ẩn tự do $y_v$ cho mỗi đỉnh và một ẩn $y_S \ge 0$ cho mỗi $S \in \mathcal{O}$:
$$ \max \sum_{v \in V} y_v + \sum_{S \in \mathcal{O}} y_S \quad \text{với điều kiện} \quad \sum_{v \in e} y_v + \sum_{S \in \mathcal{O} : e \in \delta(S)} y_S \le c_e \quad (e \in E) . $$ {#eq:wmat-dual}
:::

Ở đây $x(\delta(v))$ là tổng của $x_e$ trên các cạnh ở $v$, và $v \in e$ nghĩa là $v$ là một đầu mút của $e$. Bài toán đối ngẫu này suy ra từ @prop:pldy-duality. Như trước, một cạnh là *chặt* nếu ràng buộc của nó trong @eq:wmat-dual là một đẳng thức. Hiệu của hai vế là *độ hở* của cạnh.

Bốn nhận xét về các trường hợp đặc biệt:

- Mỗi cạnh trong các cạnh song song có ẩn riêng và ràng buộc riêng. Đối với bài toán đối ngẫu, chỉ cạnh rẻ nhất trong số đó là quan trọng.
- Nếu $n$ chẵn thì $S$ và $V \setminus S$ có cùng một lát cắt. Vậy bài toán đối ngẫu có thể có hai biến cho một lát cắt, và một con hào quanh thung lũng này cũng là một con hào quanh thung lũng kia.
- Nếu $n$ lẻ thì chính $V$ nằm trong $\mathcal{O}$ khi $n \ge 3$. Lát cắt của nó rỗng, và ràng buộc $0 \ge 1$ sai. Như thế là đúng, vì đồ thị không có cặp ghép hoàn hảo. Trong bài toán đối ngẫu, không có cạnh nào giới hạn $y_V$, nên các giá trị không có cận trên.
- Bài toán đối ngẫu luôn có nghiệm: lấy $y_S = 0$ và lấy mọi $y_v$ bằng cùng một số đủ nhỏ.

Có nhiều tập lẻ. Với tám thị trấn, $\mathcal{O}$ có $2^7 - 8 = 120$ tập. Nhưng hầu hết các biến có thể bằng 0, và một chứng minh chỉ cần nêu tên các biến còn lại. Trong Mục 5.6, ta thấy rằng ít hơn $n/2$ con hào là đủ.

::: proposition prop:wmat-weak-duality (Đối ngẫu yếu cho cặp ghép) {lean="none: một dạng cho đồ thị đơn là một bài tập của chương này"}
Cho $x$ thỏa các ràng buộc của @eq:wmat-primal, và cho $y$ thỏa các ràng buộc của @eq:wmat-dual. Khi đó
$$ \sum_{e \in E} c_e x_e \ge \sum_{v \in V} y_v + \sum_{S \in \mathcal{O}} y_S . $$ {#eq:wmat-weak}
Nói riêng, chi phí của mỗi cặp ghép hoàn hảo $M$ ít nhất bằng giá trị của mỗi nghiệm đối ngẫu. Hai số này bằng nhau khi và chỉ khi mỗi cạnh của $M$ là chặt và $M$ có đúng một cạnh trong $\delta(S)$ với mỗi $S$ mà $y_S > 0$. Trong trường hợp này, $M$ là một cặp ghép hoàn hảo rẻ nhất và $y$ là một nghiệm đối ngẫu tối ưu.
:::

::: proof
Nhân ràng buộc của cạnh $e$ với $x_e \ge 0$ và cộng trên mọi cạnh. Rồi đổi thứ tự lấy tổng:
$$ \sum_e c_e x_e \ge \sum_e x_e \Bigl( \sum_{v \in e} y_v + \sum_{S : e \in \delta(S)} y_S \Bigr) = \sum_v y_v\, x(\delta(v)) + \sum_S y_S\, x(\delta(S)) . $$
Ở đây $x(\delta(v)) = 1$. Ngoài ra $x(\delta(S)) \ge 1$ và $y_S \ge 0$. Vậy vế phải ít nhất bằng $\sum_v y_v + \sum_S y_S$.

Cho $M$ là một cặp ghép hoàn hảo. Vectơ liên thuộc của nó (@def:pldy-incidence-vector) thỏa $x(\delta(v)) = 1$, và theo @eq:wmat-odd-cut nó thỏa các ràng buộc của các lát cắt lẻ. Vậy bất đẳng thức đúng cho $M$. Bước đầu là một đẳng thức khi và chỉ khi mỗi cạnh có $x_e = 1$ là chặt. Bước cuối là một đẳng thức khi và chỉ khi $x(\delta(S)) = 1$ với mỗi $S$ mà $y_S > 0$. Nếu hai giá trị bằng nhau thì không có cặp ghép hoàn hảo nào rẻ hơn $M$, và không có nghiệm đối ngẫu nào có giá trị lớn hơn $y$.
:::

Vậy một cặp ghép hoàn hảo cùng với một nghiệm đối ngẫu có cùng giá trị là một chứng minh đầy đủ, và nó dễ kiểm tra. Bộ kiểm tra ở Mục 5.9 chỉ cần có thế. Mệnh đề không nói rằng luôn có hai nghiệm như vậy. Đó là định lý Edmonds, và thuật toán của mục sau là chứng minh của nó.

## Trong mặt phẳng

Cho các đỉnh là các điểm trong mặt phẳng, và cho chi phí của một cặp là khoảng cách theo đường thẳng của nó. Giả sử không có $y_v$ nào âm, và trong hai tập bất kỳ có hào, hoặc tập này chứa tập kia, hoặc chúng không có điểm chung. Khi đó nghiệm đối ngẫu là một hình vẽ thật sự. Các hình tròn không chồng lên nhau, và một con hào bao quanh các hình tròn của các điểm trong $S$ với bề rộng không đổi. Nếu một con hào nằm bên trong một con hào khác thì hào ngoài bao quanh hào trong. @fig:wmat-moats có một con hào.

::: figure fig:wmat-moats {fig=c7-wmat-moats width=0.9}
Tám điểm trong mặt phẳng, với một hình tròn quanh mỗi điểm và một con hào, là miền màu nhạt có đường viền nét đứt, quanh ba hình tròn. Các đoạn đậm là cặp ghép rẻ nhất. Mỗi đoạn đậm chỉ đi qua các hình tròn và qua hào, và hào bị vượt qua một lần.
:::

Không có hai miền nào chồng lên nhau. Vậy mỗi đoạn nối hai điểm phải dài ít nhất bằng tổng các phần mà nó cắt trong các miền quanh hai đầu của nó. Các đoạn của cặp ghép không có phần nào trống giữa các miền, vì chúng chặt. Vậy cặp ghép này là tốt nhất.

::: example ex:wmat-unbounded (Không có cặp ghép hoàn hảo)
Cho một đỉnh $z$ có ba đỉnh kề $a, b, c$, và không có cạnh nào khác. Mọi chi phí đều bằng 1. Chỉ một trong ba đỉnh kề có thể là bạn cặp của $z$. Trong bài toán đối ngẫu, đặt $y_z = 1 - t$ và $y_a = y_b = y_c = t$ với một số $t \ge 0$. Mỗi cạnh đều chặt với mọi $t$. Giá trị là $1 - t + 3t = 1 + 2t$, và nó không có cận trên. Một bài toán đối ngẫu có tính chất này cho biết rằng bài toán gốc không có nghiệm.
:::

::: pitfall pit:wmat-inside (Những cạnh nào trả cho một con hào)
Một cạnh có cả hai đầu mút trong $S$ không trả cho $y_S$, và một cạnh không có đầu mút nào trong $S$ cũng không trả. Chỉ các cạnh của lát cắt $\delta(S)$ mới trả. Trong Mục 5.7, ta tìm trọng số lớn nhất. Ở đó các tập có vai trò ngược lại: một tập được tính cho các cạnh nằm *bên trong* nó.
:::

::: check chk:wmat-dual
1. Cả hai tam giác đều có một con hào, với bề rộng $s$ và $t$, và mọi bán kính đều bằng $1/2$. Với những $s$ và $t$ nào thì đây là một nghiệm đối ngẫu tối ưu?
2. Đặt $x_e = 1/2$ trên các cạnh của cả hai tam giác. $x$ này vi phạm những lát cắt lẻ nào?
3. Cho $n = 4$. Vì sao các tập có ba đỉnh không giúp được gì trong bài toán đối ngẫu?
4. Trong một đồ thị hai phía, phương pháp của Mục 5.2 tìm ra một nghiệm đối ngẫu tối ưu. Trong nghiệm đó, những tập $S$ nào có $y_S > 0$?
:::

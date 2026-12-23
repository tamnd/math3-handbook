---
title: "Năng lượng"
source: content/D7-extremal-combinatorics/04-regularity-lemma/03-szrl-energy.md
source_hash: "a6d8d28c"
translator: agent
reviewed_by: ""
---

Ta muốn chia tất cả các đỉnh thành các phần sao cho hầu hết các cặp phần đều chính quy. Một con số, gọi là năng lượng, sẽ đo sự tiến bộ.

## Các phân hoạch chính quy

Cho $\mathcal{P} = \{V_1, \dots, V_k\}$ là một phân hoạch của tập đỉnh $V$. Ta xét tất cả $k^2$ cặp có thứ tự $(V_i, V_j)$, kể cả khi $i = j$. Trong ma trận, chúng là $k^2$ khối. Khối của $(V_i, V_j)$ chiếm tỉ lệ $\lvert V_i \rvert \, \lvert V_j \rvert / n^2$ của ma trận. Ta gọi số này là *trọng số* của cặp đó. Tổng các trọng số của tất cả các cặp bằng 1.

::: definition def:szrl-regular-partition (Phân hoạch chính quy)
Cho $\varepsilon > 0$. Một phân hoạch $\mathcal{P} = \{V_1, \dots, V_k\}$ của tập đỉnh của một đồ thị có $n$ đỉnh là một **phân hoạch chính quy** với tham số $\varepsilon$, hay *$\varepsilon$-chính quy*, nếu
$$ \sum_{(i, j) \in I} \lvert V_i \rvert \, \lvert V_j \rvert \le \varepsilon n^2 , $$
trong đó $I$ là tập các cặp có thứ tự $(i, j)$ mà $(V_i, V_j)$ không $\varepsilon$-chính quy.
:::

Vậy các khối xấu chỉ được chiếm tỉ lệ không quá $\varepsilon$ của ma trận. Các cặp $(V_i, V_i)$ cũng được tính. Phân hoạch thành các đỉnh đơn lẻ là $\varepsilon$-chính quy với mỗi $\varepsilon > 0$, vì mỗi khối của nó chỉ là một ô.

Phân hoạch $\mathcal{Q}$ *mịn hơn* $\mathcal{P}$ nếu mỗi phần của $\mathcal{Q}$ là một tập con của một phần của $\mathcal{P}$. *Phân hoạch mịn chung* của vài phân hoạch gồm tất cả các giao khác rỗng thu được khi lấy một phần từ mỗi phân hoạch đó.

## Năng lượng

::: definition def:szrl-energy (Năng lượng của một phân hoạch)
**Năng lượng của phân hoạch** $\mathcal{P} = \{V_1, \dots, V_k\}$ của tập đỉnh của một đồ thị có $n \ge 1$ đỉnh là
$$ q(\mathcal{P}) = \sum_{i=1}^k \sum_{j=1}^k \frac{\lvert V_i \rvert \, \lvert V_j \rvert}{n^2} \, d(V_i, V_j)^2 . $$
:::

Năng lượng là trung bình của bình phương các độ xám, lấy trên cả ma trận. Vậy
$$ 0 \le q(\mathcal{P}) \le 1 . $$ {#eq:szrl-energy-range}

Vì sao lại lấy bình phương? Theo @eq:szrl-density-mean, trung bình có trọng số của chính các mật độ bằng $d(V, V)$ với mỗi phân hoạch. Nó không thể cho thấy sự tiến bộ. Trung bình của các bình phương thì lớn khi các khối tách được các vùng dày khỏi các vùng thưa.

::: example ex:szrl-checkerboard (Từ 1/4 đến 1/2)
Cho $(A, B)$ là cặp thứ hai của @fig:szrl-regular-pair, với $A = A_1 \cup A_2$ và $B = B_1 \cup B_2$ được chia thành hai nửa. Các cặp $(A_1, B_1)$ và $(A_2, B_2)$ có mật độ 1, hai cặp kia có mật độ 0. Ta chỉ nhìn vào khối này và coi diện tích của nó là 1. Trước khi chia, năng lượng là $\left( \frac{1}{2} \right)^2 = \frac{1}{4}$. Sau khi chia có bốn khối diện tích $\frac{1}{4}$, và năng lượng là $\frac{1}{4} \left( 1^2 + 0^2 + 0^2 + 1^2 \right) = \frac{1}{2}$. Năng lượng đã tăng gấp đôi, còn mật độ trung bình vẫn là $\frac{1}{2}$. Đây là giá trị lớn nhất có thể khi trung bình là $\frac{1}{2}$, vì $d^2 \le d$ với mỗi mật độ $d$.
:::

@fig:szrl-energy biểu diễn năng lượng bằng một diện tích. Một khối có trọng số $w$ và mật độ $d$ cho một hình chữ nhật có các cạnh $w$ và $d^2$.

::: figure fig:szrl-energy {fig=d7-szrl-energy width=1}
Năng lượng là một diện tích. Chiều rộng của một cột là trọng số của một khối, và chiều cao của nó là $d^2$. (a) Một khối có mật độ $\frac{1}{2}$: diện tích là $0.25$. (b) Bốn góc phần tư của nó với các mật độ $0.8$, $0.6$, $0.4$ và $0.2$: diện tích là $0.30$. (c) Bốn góc phần tư với các mật độ $1$, $1$, $0$, $0$: diện tích là $0.50$. Đường nét đứt có độ cao $0.25$. Mật độ trung bình luôn là $\frac{1}{2}$.
:::

## Làm mịn một cặp

Bổ đề tiếp theo cho một công thức chính xác về sự thay đổi của năng lượng bên trong một khối.

::: lemma lem:szrl-energy-pair (Năng lượng khi làm mịn)
Cho $A$ và $B$ là các tập đỉnh khác rỗng với $d = d(A, B)$. Cho $A$ được chia thành các phần khác rỗng $A_1, \dots, A_r$ và $B$ được chia thành các phần khác rỗng $B_1, \dots, B_s$. Khi đó
$$ \sum_{i, j} \lvert A_i \rvert \, \lvert B_j \rvert \, d(A_i, B_j)^2 = \lvert A \rvert \, \lvert B \rvert \, d^2 + \sum_{i, j} \lvert A_i \rvert \, \lvert B_j \rvert \, \big( d(A_i, B_j) - d \big)^2 . $$ {#eq:szrl-energy-pair}
Nói riêng, nếu phân hoạch $\mathcal{Q}$ mịn hơn $\mathcal{P}$ thì $q(\mathcal{Q}) \ge q(\mathcal{P})$.
:::

::: proof
Đặt $w_{ij} = \lvert A_i \rvert \, \lvert B_j \rvert$ và $d_{ij} = d(A_i, B_j)$. Tổng của tất cả các $w_{ij}$ là $\lvert A \rvert \, \lvert B \rvert$, và $\sum w_{ij} d_{ij} = e(A, B) = \lvert A \rvert \, \lvert B \rvert \, d$. Vậy
$$ \sum_{i,j} w_{ij} (d_{ij} - d)^2 = \sum_{i,j} w_{ij} d_{ij}^2 - 2d \cdot \lvert A \rvert \, \lvert B \rvert \, d + d^2 \lvert A \rvert \, \lvert B \rvert = \sum_{i,j} w_{ij} d_{ij}^2 - \lvert A \rvert \, \lvert B \rvert \, d^2 . $$
Với khẳng định cuối cùng, ta áp dụng điều này cho mỗi cặp phần của $\mathcal{P}$, cùng với các phần của $\mathcal{Q}$ nằm bên trong chúng. Tổng cuối cùng trong @eq:szrl-energy-pair không âm. Cộng theo tất cả các cặp rồi chia cho $n^2$.
:::

Trong ví dụ trên, tổng cuối cùng là $4 \cdot \frac{1}{4} \cdot \left( \frac{1}{2} \right)^2 = \frac{1}{4}$, đúng bằng phần năng lượng tăng thêm. Nếu một cặp không chính quy, nhân chứng của nó cho biết phải cắt ở đâu, như trong @fig:szrl-boost.

::: figure fig:szrl-boost {fig=d7-szrl-boost width=0.95}
Một cặp không chính quy và nhân chứng của nó. (a) Một cặp $(A, B)$ với 32 và 32 đỉnh và mật độ $d = 0.408$, theo một thứ tự ngẫu nhiên. (b) Các hàng của $X$ và các cột của $Y$ được xếp lên trước, mỗi loại 12. Khung cho thấy cặp này. (c) Các mật độ của bốn khối. Nếu diện tích của cả khối là 1 thì năng lượng của nó là 0.167 trước khi cắt và 0.195 sau khi cắt.
:::

Giả sử $(A, B)$ không $\varepsilon$-chính quy, với nhân chứng $(X, Y)$. Ta chia $A$ thành $X$ và $A \setminus X$, chia $B$ thành $Y$ và $B \setminus Y$, và bỏ đi các tập rỗng. Số hạng của $(X, Y)$ trong tổng cuối cùng của @eq:szrl-energy-pair là
$$ \lvert X \rvert \, \lvert Y \rvert \, \big( d(X, Y) - d \big)^2 > \varepsilon \lvert A \rvert \cdot \varepsilon \lvert B \rvert \cdot \varepsilon^2 = \varepsilon^4 \lvert A \rvert \, \lvert B \rvert . $$ {#eq:szrl-gain}
Vậy một cặp không chính quy có trọng số $w$ cho phép ta làm năng lượng tăng hơn $\varepsilon^4 w$. Bổ đề tiếp theo thực hiện các nhát cắt cho tất cả các cặp không chính quy cùng một lúc.

::: lemma lem:szrl-energy-boost (Sự tăng năng lượng)
Cho $0 < \varepsilon \le 1$, cho $\mathcal{P} = \{V_1, \dots, V_k\}$ là một phân hoạch của tập đỉnh $V$, và gọi $I$ là tập các cặp có thứ tự $(i, j)$ mà $(V_i, V_j)$ không $\varepsilon$-chính quy. Khi đó có một phân hoạch $\mathcal{Q}$ mịn hơn $\mathcal{P}$, có không quá $k \, 2^{k+1}$ phần, và
$$ q(\mathcal{Q}) \ge q(\mathcal{P}) + \varepsilon^4 \sum_{(i, j) \in I} \frac{\lvert V_i \rvert \, \lvert V_j \rvert}{n^2} . $$ {#eq:szrl-boost}
Nói riêng, nếu $\mathcal{P}$ không $\varepsilon$-chính quy thì $q(\mathcal{Q}) > q(\mathcal{P}) + \varepsilon^5$.
:::

::: proof
Kế hoạch: ta chọn một nhân chứng cho mỗi cặp không chính quy, và cắt mỗi phần theo tất cả các nhân chứng có liên quan đến nó. Không nhát cắt nào làm mất phần tăng do một nhát cắt khác tạo ra, vì năng lượng không giảm khi làm mịn.

Với mỗi cặp trong $I$ có $i \le j$, chọn một nhân chứng $X_{ij} \subseteq V_i$, $Y_{ij} \subseteq V_j$. Cặp $(j, i)$ cũng thuộc $I$, và $(Y_{ij}, X_{ij})$ là một nhân chứng cho nó, vì $d(X, Y) = d(Y, X)$. Một phần $V_i$ chứa không quá một trong các tập đã chọn với mỗi $j \ne i$, và không quá hai tập với $j = i$. Vậy có tất cả không quá $k + 1$ tập như thế. Chia $V_i$ thành các lớp: hai đỉnh thuộc cùng một lớp nếu mỗi tập trong số các tập này hoặc chứa cả hai đỉnh, hoặc không chứa đỉnh nào trong hai đỉnh đó. Có không quá $2^{k+1}$ lớp, và mỗi tập đã chọn là một hợp của các lớp. Cho $\mathcal{Q}$ gồm các lớp khác rỗng của tất cả các phần. Nó có không quá $k \, 2^{k+1}$ phần.

Cố định một cặp $(i, j) \in I$ với nhân chứng $(X, Y)$. Các phần của $\mathcal{Q}$ trong $V_i$ tạo thành một phân hoạch mịn hơn phân hoạch thành $X$ và $V_i \setminus X$, và các phần của $\mathcal{Q}$ trong $V_j$ tạo thành một phân hoạch mịn hơn phân hoạch thành $Y$ và $V_j \setminus Y$. Ta đi từ $(V_i, V_j)$ đến các khối này, có không quá bốn khối, rồi đến các khối của $\mathcal{Q}$. Xét tổng của $\lvert A \rvert \, \lvert B \rvert \, d(A, B)^2$ trên các khối nằm bên trong $(V_i, V_j)$. Theo @lem:szrl-energy-pair và @eq:szrl-gain, tổng này tăng ít nhất $\varepsilon^4 \lvert V_i \rvert \, \lvert V_j \rvert$ trong bước thứ nhất và không giảm trong bước thứ hai. Với một cặp ngoài $I$, nó không giảm. Cộng theo tất cả các cặp rồi chia cho $n^2$. Đó là @eq:szrl-boost. Nếu $\mathcal{P}$ không $\varepsilon$-chính quy thì tổng theo $I$ lớn hơn $\varepsilon$.
:::

Chỉ trong một bước, $k$ phần có thể trở thành $k \, 2^{k+1}$ phần. Đó là lý do có những con số khổng lồ trong @sec:szrl-bounds.

::: check chk:szrl-energy
1. Một đồ thị có tập đỉnh được chia thành $V_1$ và $V_2$ có kích thước bằng nhau, với $d(V_1, V_1) = d(V_2, V_2) = 0.2$ và $d(V_1, V_2) = 0.6$. Tìm năng lượng của phân hoạch này và năng lượng của phân hoạch có một phần.
2. Vì sao chứng minh của @lem:szrl-energy-boost nói “không quá bốn khối” mà không nói “đúng bốn khối”?
3. Với những phân hoạch nào của $V$ thì năng lượng bằng $d(V, V)^2$?
:::

---
title: "Đồ thị hữu hạn không có bậc thang dài"
source: content/F8-model-theory/12-stability-forking/09-stbl-graphs.md
source_hash: "6fe213f5"
translator: agent
reviewed_by: ""
---

Các chứng minh của chương này đã dùng các mô hình vô hạn. Cây của Mục 12.3 cũng dùng được trong một đồ thị hữu hạn riêng lẻ, và ở đó nó cho ta các con số. Mục này chỉ ra rằng một đồ thị không có bậc thang dài thì gần với một bảng gồm các khối, mỗi khối đầy hoặc rỗng.

Cho $G = (V, E)$ là một đồ thị hữu hạn. Ta viết $N(v)$ cho tập các đỉnh kề của $v$. Một *bậc thang* và một *cây* của $G$ là một bậc thang và một cây của công thức $E(x, y)$, như trong Mục 12.1 và 12.3.

::: definition def:stbl-good-set (Tập tốt)
Cho $0 < \varepsilon < \frac{1}{2}$. Một tập khác rỗng $A \subseteq V$ là *$\varepsilon$-tốt* nếu với mỗi đỉnh $v \in V$
$$ \lvert A \cap N(v) \rvert < \varepsilon \lvert A \rvert \quad \text{hoặc} \quad \lvert A \setminus N(v) \rvert < \varepsilon \lvert A \rvert . $$
:::

Vậy mỗi đỉnh của đồ thị xử sự như nhau với hầu hết các phần tử của $A$. Một tập có một đỉnh là $\varepsilon$-tốt, vì một trong hai số bằng $0$.

::: example ex:stbl-four-classes (Bốn lớp và một bậc thang)
Lấy bốn lớp rời nhau, mỗi lớp $10$ đỉnh, và nối hai đỉnh khác nhau nếu chúng thuộc cùng một lớp. Cho $C$ là một lớp. Một đỉnh ở ngoài $C$ không có đỉnh kề nào trong $C$. Một đỉnh $v \in C$ được nối với mọi đỉnh của $C$ trừ $v$. Vậy $C$ là $\varepsilon$-tốt khi và chỉ khi $\varepsilon > \frac{1}{10}$. Đối với tập $V$ gồm tất cả $40$ đỉnh, mỗi $v$ có $9$ đỉnh kề, nên $V$ là $\varepsilon$-tốt khi và chỉ khi $\varepsilon > \frac{9}{40}$.

Bây giờ lấy nửa đồ thị: các đỉnh $a_1, \dots, a_n$ và $b_1, \dots, b_n$, với một cạnh từ $a_i$ tới $b_j$ nếu $i < j$. Cho $A$ là một tập gồm $s \geq 2$ đỉnh trong số các $a_i$, và cho $k$ là phần nguyên của $\frac{s}{2}$. Có một $b_j$ được nối với $k$ phần tử đầu tiên của $A$ và không được nối với phần tử nào khác của $A$. Vì $k \geq \frac{s}{3}$, tập $A$ không là $\varepsilon$-tốt với bất kỳ $\varepsilon \leq \frac{1}{3}$ nào. Vậy một phân hoạch của các $a_i$ thành các tập $\varepsilon$-tốt có $n$ phần. @fig:stbl-good cho thấy cả hai bảng.
:::

::: figure fig:stbl-good {fig=f8-stbl-good width=0.85}
Bên trái là bảng của đồ thị có bốn lớp, mỗi lớp $10$ đỉnh. Một ô tối là một cạnh. Mỗi khối hoặc đầy, trừ đường chéo của nó, hoặc rỗng. Bên phải là phần bảng của một nửa đồ thị với các hàng $a_i$ và các cột $b_j$, với $n = 40$. Các phần của bảng này ứng với $a_i$ và $a_j$, hoặc với $b_i$ và $b_j$, đều rỗng và không được vẽ.
:::

::: lemma lem:stbl-good-subset (Các tập con tốt)
Cho $h \geq 1$, và giả sử $G$ không có cây nào có chiều cao $h$. Khi đó mỗi tập khác rỗng $A \subseteq V$ có một tập con $\varepsilon$-tốt với ít nhất $\varepsilon^{h - 1} \lvert A \rvert$ phần tử.
:::

::: proof
Giả sử không có tập con nào như vậy. Ta dựng một cây. Đặt $A_\emptyset = A$. Cho $s$ là một xâu nhị phân có độ dài $i < h$, và giả sử $A_s \subseteq A$ có ít nhất $\varepsilon^i \lvert A \rvert$ phần tử. Vì $\varepsilon^i \geq \varepsilon^{h-1}$, tập $A_s$ không là $\varepsilon$-tốt. Vậy có một đỉnh $b_s$ sao cho cả hai tập
$$ A_{s0} = A_s \cap N(b_s) \quad \text{và} \quad A_{s1} = A_s \setminus N(b_s) $$
có ít nhất $\varepsilon \lvert A_s \rvert \geq \varepsilon^{i+1} \lvert A \rvert$ phần tử. Cuối cùng, mỗi $A_t$ với $t$ có độ dài $h$ đều khác rỗng. Một đỉnh trong $A_t$ trả lời các câu hỏi $b_s$ dọc theo đường đi $t$ đúng như cây đòi hỏi. Vậy $G$ có một cây có chiều cao $h$, vô lý.
:::

::: proposition prop:stbl-good-partition (Phân hoạch thành các tập tốt)
Cho $h \geq 1$, giả sử $G$ không có cây nào có chiều cao $h$, và cho $0 < \varepsilon < \frac{1}{2}$ và $0 < \delta < 1$.

1. Có các tập $\varepsilon$-tốt rời nhau $A_1, \dots, A_m$ với $m \leq \delta^{-1} \varepsilon^{1 - h}$ sao cho có ít hơn $\delta \lvert V \rvert$ đỉnh không thuộc tập nào trong số đó, nếu $V$ khác rỗng.
2. Cho $A$ và $B$ là hai tập $\varepsilon$-tốt rời nhau, và cho $d$ là số cạnh giữa $A$ và $B$ chia cho $\lvert A \rvert \cdot \lvert B \rvert$. Khi đó $d \leq 3 \varepsilon$ hoặc $d \geq 1 - 3 \varepsilon$.
:::

::: proof
1. Cho $R$ là tập các đỉnh chưa được dùng. Trong khi $\lvert R \rvert \geq \delta \lvert V \rvert$, hãy chọn một tập con $\varepsilon$-tốt của $R$ có ít nhất $\varepsilon^{h-1} \lvert R \rvert \geq \varepsilon^{h-1} \delta \lvert V \rvert$ phần tử và bỏ nó khỏi $R$. Các tập này rời nhau, nên việc này xảy ra nhiều nhất $\delta^{-1} \varepsilon^{1-h}$ lần.

2. Cho $A_1$ là tập các $a \in A$ thỏa mãn $\lvert B \setminus N(a) \rvert < \varepsilon \lvert B \rvert$, và đặt $A_0 = A \setminus A_1$. Vì $B$ là $\varepsilon$-tốt, mỗi $a \in A_0$ có ít hơn $\varepsilon \lvert B \rvert$ đỉnh kề trong $B$. Ta định nghĩa $B_1$ và $B_0$ theo cùng cách. Đặt $\alpha = \lvert A_1 \rvert / \lvert A \rvert$ và $\beta = \lvert B_1 \rvert / \lvert B \rvert$.

Xét các cặp trong $A_1 \times B_0$. Nhiều nhất $\varepsilon \lvert A_1 \rvert \lvert B \rvert$ cặp trong số đó không là cạnh, theo cách chọn $A_1$. Nhiều nhất $\varepsilon \lvert A \rvert \lvert B_0 \rvert$ cặp trong số đó là cạnh, theo cách chọn $B_0$. Vậy
$$ \alpha (1 - \beta) \leq \varepsilon \alpha + \varepsilon (1 - \beta), \qquad (1 - \alpha) \beta \leq \varepsilon (1 - \alpha) + \varepsilon \beta , $$
trong đó bất đẳng thức thứ hai có được từ $A_0 \times B_1$. Tổng của các vế phải là $2 \varepsilon$. Tổng của các vế trái là một trung bình của $\alpha$ và $1 - \alpha$ với các trọng số $1 - \beta$ và $\beta$. Vậy $\alpha \leq 2 \varepsilon$ hoặc $1 - \alpha \leq 2 \varepsilon$.

Trong trường hợp thứ nhất, $d \leq \alpha + (1 - \alpha) \varepsilon \leq 3 \varepsilon$. Trong trường hợp thứ hai, $d \geq \alpha (1 - \varepsilon) \geq (1 - 2 \varepsilon)(1 - \varepsilon) \geq 1 - 3 \varepsilon$.
:::

Như trong @thm:stbl-equivalents, một cận của các bậc thang cho ta một cận của các cây. @exr:stbl-tree-height tìm ra một con số: nếu $G$ không có bậc thang nào độ dài $n$, thì nó không có cây nào có chiều cao $2^n - 1$. Vậy số các tập $A_i$ có một cận phụ thuộc vào $n$, $\varepsilon$ và $\delta$, và không phụ thuộc vào cỡ của $G$.

Hãy so sánh điều này với bổ đề Szemerédi cho mọi đồ thị, được chứng minh trong tập D7. Bổ đề ấy cũng cho ta một phân hoạch mà số phần có một cận. Nhưng nó cho phép một số cặp phần xấu, và mật độ có thể là bất kỳ số nào giữa $0$ và $1$. Nửa đồ thị cho thấy rằng nói chung không thể tránh được các cặp xấu. Khi không có bậc thang dài thì không có cặp xấu nào.

::: theorem thm:stbl-regularity (Malliaris và Shelah)
Với mọi $n \geq 1$ và $0 < \varepsilon < \frac{1}{2}$, có các số $m$ và $n_0$ với tính chất sau. Cho $G$ là một đồ thị hữu hạn có ít nhất $n_0$ đỉnh và không có bậc thang nào độ dài $n$. Khi đó $V$ có một phân hoạch thành nhiều nhất $m$ phần sao cho

1. cỡ của hai phần bất kỳ hơn kém nhau nhiều nhất $1$,
2. mỗi phần là $\varepsilon$-tốt, và
3. hai phần $A$ và $B$ bất kỳ hầu như được nối hoàn toàn, hoặc hầu như không được nối.

Ở đây $A$ và $B$ *hầu như được nối hoàn toàn* nếu mọi đỉnh của $A$, trừ ít hơn $\varepsilon \lvert A \rvert$ đỉnh, được nối với mọi đỉnh của $B$, trừ ít hơn $\varepsilon \lvert B \rvert$ đỉnh. Trong trường hợp thứ hai, hãy đọc “không được nối” thay cho “được nối”.
:::

Ta không chứng minh định lý này; nó nằm trong [@malliarisshelah2014, Định lý 5.18]. Cuốn sách dự kiến F19 chứng minh nó. Với $\varepsilon$ nhỏ, bài báo cho một cận $m \leq (3 + \varepsilon) (8 / \varepsilon)^k$, trong đó $k$ chỉ phụ thuộc vào $n$. Mệnh đề ở trên có ý tưởng chính. Định lý thêm vào đó các phần có cỡ gần bằng nhau và không có phần dư.

::: check chk:stbl-graphs

1. Trong đồ thị có bốn lớp, mỗi lớp $10$ đỉnh, cho $U$ là hợp của hai lớp. Với những $\varepsilon$ nào thì $U$ là một tập $\varepsilon$-tốt?
2. Cho $A$ là $\varepsilon$-tốt với $\lvert A \rvert \leq \frac{1}{\varepsilon}$. Định nghĩa nói gì về $A$?
3. Chứng minh của @lem:stbl-good-subset dùng ở đâu việc không có cây nào có chiều cao $h$, chứ không chỉ việc không có cây vô hạn?
:::

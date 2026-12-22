---
title: Đồ thị phụ thuộc của các biến cố
source: content/D4-probabilistic-method/05-local-lemma/01-lll-opening.md
source_hash: "a2985e3a"
translator: agent
reviewed_by: ""
---

Ta muốn tránh các biến cố xấu $A_1, \dots, A_n$ của một không gian xác suất. Có hai trường hợp cực đoan dễ xử lý. Nếu $\sum_i \mathbb{P}(A_i) < 1$ thì cận hợp (@thm:union-bound) cho $\mathbb{P}(A_1 \cup \dots \cup A_n) < 1$. Nếu các biến cố độc lập toàn phần và mỗi biến cố có xác suất nhỏ hơn 1 thì theo @prop:cp-independent-complements
$$ \mathbb{P}\Big( \bigcap_{i=1}^{n} A_i^c \Big) = \prod_{i=1}^{n} \big( 1 - \mathbb{P}(A_i) \big) > 0 , $$
với số biến cố bất kỳ. Bổ đề địa phương nằm giữa hai trường hợp này: mỗi biến cố có thể phụ thuộc vào một vài biến cố khác. Một đồ thị ghi lại đó là những biến cố nào.

## Đồ thị phụ thuộc

Một biến cố $A$ là *độc lập toàn phần* với một họ $(B_j)_{j \in J}$ các biến cố khi $A$ độc lập với mọi biến cố $\bigcap_{j \in K} C_j$, trong đó $K \subseteq J$ hữu hạn và mỗi $C_j$ là $B_j$ hoặc $B_j^c$. Với $K = \emptyset$, phần giao là toàn bộ không gian.

::: definition def:lll-dependency-graph (Đồ thị phụ thuộc của các biến cố)
Cho $A_1, \dots, A_n$ là các biến cố của một không gian xác suất. Một đồ thị $D$ trên tập đỉnh $[n]$ là một **đồ thị phụ thuộc của các biến cố** $A_1, \dots, A_n$ khi mỗi $A_i$ độc lập toàn phần với họ $(A_j)_{j \in J_i}$. Ở đây $J_i$ là tập các $j \ne i$ không kề với $i$ trong $D$. Ta viết $\Gamma(i)$ cho tập các đỉnh kề với $i$ trong $D$.
:::

::: lean def:lll-dependency-graph
:::

Đồ thị đầy đủ trên $[n]$ là một đồ thị phụ thuộc của các biến cố bất kỳ, vì khi đó mỗi $J_i$ đều rỗng. Thêm cạnh vào một đồ thị phụ thuộc cho ta một đồ thị phụ thuộc khác. Đồ thị không có cạnh nào là một đồ thị phụ thuộc khi và chỉ khi các biến cố độc lập toàn phần (@chk:lll-opening). Bổ đề cần một đồ thị phụ thuộc có bậc nhỏ.

Trong các ứng dụng của chương này, mỗi biến cố phụ thuộc vào một số biến trong một họ các biến độc lập, và đồ thị nối hai biến cố khi chúng có chung một biến.

::: lemma lem:lll-variables (Biến cố của các tập biến rời nhau) {lean="none: independence of events from disjoint sets of variables; the proof is long with the API of Mathlib"}
Cho $X_1, \dots, X_m$ là [[independent-random-variables|các biến ngẫu nhiên độc lập]], mỗi biến có hữu hạn giá trị. Với mỗi $i \in [n]$, cho $S_i \subseteq [m]$ và cho $A_i$ là một biến cố được xác định bởi các biến $X_v$ với $v \in S_i$. Khi đó đồ thị trên $[n]$ nối $i \ne j$ khi $S_i \cap S_j \ne \emptyset$ là một đồ thị phụ thuộc của các biến cố $A_1, \dots, A_n$.
:::

::: proof
Cố định $i$, cho $J_i$ là tập các $j \ne i$ với $S_j \cap S_i = \emptyset$, và cho $T$ là hợp của các $S_j$ với $j \in J_i$. Khi đó $T \cap S_i = \emptyset$. Cho $C = \bigcap_{j \in K} C_j$ với $K \subseteq J_i$ và mỗi $C_j$ bằng $A_j$ hoặc $A_j^c$. Biến cố $C$ được xác định bởi vectơ $Y = (X_v)_{v \in T}$, còn $A_i$ được xác định bởi vectơ $Z = (X_v)_{v \in S_i}$. Vậy $A_i$ là hợp của các biến cố $\{Z = a\}$ trên một tập $P$ các giá trị $a$, và $C$ là hợp của các biến cố $\{Y = b\}$ trên một tập $Q$ các giá trị $b$. Các biến độc lập và $T$, $S_i$ rời nhau, nên $\mathbb{P}(Z = a, Y = b) = \mathbb{P}(Z = a) \, \mathbb{P}(Y = b)$. Lấy tổng theo $a \in P$ và $b \in Q$, ta được $\mathbb{P}(A_i \cap C) = \mathbb{P}(A_i) \, \mathbb{P}(C)$.
:::

::: example ex:lll-grid (Một lưới chín điểm)
Tô 9 điểm của một lưới 3 nhân 3 bằng hai màu, mỗi điểm một cách độc lập và đều. Lấy 6 cạnh của @fig:lll-dependency: hàng trên $E_1$, hàng dưới $E_2$, cột trái $E_3$, cột phải $E_4$, đường chéo $E_5$ và hàng giữa $E_6$. Cho $A_i$ là biến cố $E_i$ đơn sắc, nên $\mathbb{P}(A_i) = 2 \cdot 2^{-3} = 1/4$. Theo @lem:lll-variables, hai biến cố được nối khi các cạnh của chúng có chung một điểm. Mỗi hàng gặp mỗi cột và đường chéo, còn đường chéo gặp cả hai cột. Vậy các bậc là 3, 3, 4, 4, 5 và 3, và $A_5$ có bậc lớn nhất $d = 5$.
:::

::: figure fig:lll-dependency {fig=d4-lll-dependency width=1}
(a) 9 điểm của một lưới 3 nhân 3 với 6 cạnh $E_1, \dots, E_6$: hàng trên, hàng dưới, hai cột ở hai bên, đường chéo và hàng giữa. (b) Đồ thị phụ thuộc của các biến cố “$E_i$ đơn sắc” cho bởi @lem:lll-variables. Nó nối mỗi hàng với hai cột và với đường chéo, và nối đường chéo với hai cột. Biến cố $A_5$ của đường chéo (màu nhấn) có bậc lớn nhất, bằng 5.
:::

Đồ thị của @lem:lll-variables có thể có nhiều cạnh hơn mức cần. Hai cạnh $E_1$ và $E_3$ có chung một điểm, và $\mathbb{P}(A_1 \cap A_3) = 2 \cdot 2^{-5} = 1/16 = \mathbb{P}(A_1) \, \mathbb{P}(A_3)$. Vậy $A_1$ và $A_3$ độc lập, nhưng bổ đề vẫn nối chúng. Bổ đề địa phương chấp nhận mọi đồ thị phụ thuộc, và đồ thị lấy từ các biến là đồ thị dễ kiểm tra nhất.

## Vòng các khối

::: example ex:lll-ring (Tám khối trên một đường tròn)
Trong siêu đồ thị của @fig:lll-opening, cho $A_i$ là biến cố $E_i$ đơn sắc trong một cách tô 2 màu ngẫu nhiên đều. Khi đó $\mathbb{P}(A_i) = 1/8$. Cạnh $E_i$ chỉ có đỉnh chung với $E_{i-1}$ và $E_{i+1}$, với chỉ số lấy modulo 8. Vậy theo @lem:lll-variables, chu trình độ dài 8 $A_1 A_2 \cdots A_8$ là một đồ thị phụ thuộc của các biến cố, và mỗi biến cố có 2 đỉnh kề. Cận hợp cần $\sum_i \mathbb{P}(A_i) < 1$, mà ở đây tổng đúng bằng 1.
:::

Một cách tô tốt cho vòng này dễ tìm bằng tay. Điều đáng nói là cận hợp không thấy được nó, vì cận hợp bỏ qua việc biến cố nào chồng lên biến cố nào. Mục tiếp theo chứng minh một bổ đề có dùng đồ thị phụ thuộc. Bổ đề đó cho thấy $\mathbb{P}(A_1^c \cap \dots \cap A_8^c) \ge (2/3)^8 \approx 0.039$ (@ex:lll-ring-weights).

::: check chk:lll-opening
1. Chứng minh rằng đồ thị trên $[n]$ không có cạnh nào là một đồ thị phụ thuộc của các biến cố $A_1, \dots, A_n$ khi và chỉ khi các biến cố độc lập toàn phần.
2. Trong @ex:lll-grid, những biến cố nào độc lập với $A_1$ theo @lem:lll-variables?
3. Các cạnh $E_1, E_4, E_2, E_3$ của @ex:lll-grid tạo thành một chu trình quanh lưới. Hãy tính $\mathbb{P}(A_1 \cap A_2 \cap A_3 \cap A_4)$ và so sánh nó với $\mathbb{P}(A_1) \, \mathbb{P}(A_2) \, \mathbb{P}(A_3) \, \mathbb{P}(A_4)$.
:::

---
title: Bổ đề địa phương
source: content/D4-probabilistic-method/05-local-lemma/02-lll-statement.md
source_hash: "2a0af65b"
translator: agent
reviewed_by: ""
---

Bổ đề gán cho mỗi biến cố $A_i$ một trọng số $x_i$ trong $[0, 1)$, một cận cho xác suất của nó khi đã tính đến các biến cố kề với nó. Erdős và Lovász chứng minh một dạng đối xứng [@erdoslovasz1975]. Dạng tổng quát dưới đây và hằng số $e$ của @cor:lll-symmetric xuất hiện trong [@spencer1977].

## Bổ đề tổng quát

Định lý sau là **bổ đề địa phương Lovász**.

::: theorem thm:lll-general (Bổ đề địa phương Lovász) {lean="none: the local lemma is not in Mathlib; the induction on conditional probabilities is long"}
Cho $A_1, \dots, A_n$ là các biến cố có một đồ thị phụ thuộc của các biến cố $D$, và cho $\Gamma(i)$ là tập các đỉnh kề với $i$ trong $D$. Giả sử có các số thực $x_1, \dots, x_n$ trong $[0, 1)$ với
$$ \mathbb{P}(A_i) \le x_i \prod_{j \in \Gamma(i)} (1 - x_j) \qquad \text{với mỗi } i \in [n] . $$ {#eq:lll-general}
Khi đó
$$ \mathbb{P}\Big( \bigcap_{i=1}^{n} A_i^c \Big) \ge \prod_{i=1}^{n} (1 - x_i) > 0 . $$ {#eq:lll-product}
:::

::: proof
Với $S \subseteq [n]$, viết $C_S = \bigcap_{j \in S} A_j^c$, trong đó $C_\emptyset$ là toàn bộ không gian. Ta chứng minh hai khẳng định bằng quy nạp theo $s \ge 0$.

(a) $\mathbb{P}(C_S) \ge \prod_{j \in S} (1 - x_j)$ với mọi $S$ có $|S| = s$.

(b) $\mathbb{P}(A_i \mid C_S) \le x_i$ với mọi $S$ có $|S| = s$ và mọi $i \notin S$.

Với $s = 0$, (a) nói rằng $1 \ge 1$, còn (b) nói rằng $\mathbb{P}(A_i) \le x_i$, điều này suy ra từ @eq:lll-general vì mỗi thừa số $1 - x_j$ không vượt quá 1. Cho $s \ge 1$, và giả sử (a) và (b) đúng với mọi cỡ nhỏ hơn.

Chứng minh (a). Viết $S = \{j_1, \dots, j_s\}$ và $S_t = \{j_1, \dots, j_{t-1}\}$. Theo (a) cho các tập $S_t$, mỗi $C_{S_t}$ có xác suất dương. Theo quy tắc nhân (@prop:cp-multiplication-rule) và theo (b) cho các tập $S_t$,
$$ \mathbb{P}(C_S) = \prod_{t=1}^{s} \mathbb{P}\big( A_{j_t}^c \mid C_{S_t} \big) \ge \prod_{t=1}^{s} (1 - x_{j_t}) . $$

Chứng minh (b). Cho $|S| = s$ và $i \notin S$. Chia $S$ thành $S_1 = S \cap \Gamma(i)$ và $S_2 = S \setminus S_1$. Các biến cố $A_j$ với $j \in S_2$ không kề với $i$, nên theo @def:lll-dependency-graph, $\mathbb{P}(A_i \cap C_{S_2}) = \mathbb{P}(A_i) \, \mathbb{P}(C_{S_2})$. Nếu $S_1 = \emptyset$, điều này cho $\mathbb{P}(A_i \mid C_S) = \mathbb{P}(A_i) \le x_i$. Cho $S_1 = \{j_1, \dots, j_r\}$ với $r \ge 1$. Theo (a) cho $S$ và $S_2$, cả $C_S$ lẫn $C_{S_2}$ đều có xác suất dương, và $C_S \subseteq C_{S_2}$, nên
$$ \mathbb{P}(A_i \mid C_S) = \frac{\mathbb{P}(A_i \cap C_S)}{\mathbb{P}(C_S)} \le \frac{\mathbb{P}(A_i \cap C_{S_2})}{\mathbb{P}(C_S)} = \frac{\mathbb{P}(A_i)}{\mathbb{P}(C_S \mid C_{S_2})} . $$
Theo quy tắc nhân,
$$ \mathbb{P}(C_S \mid C_{S_2}) = \prod_{t=1}^{r} \mathbb{P}\big( A_{j_t}^c \mid C_{S_2 \cup \{j_1, \dots, j_{t-1}\}} \big) \ge \prod_{t=1}^{r} (1 - x_{j_t}) , $$
theo (b) cho các tập $S_2 \cup \{j_1, \dots, j_{t-1}\}$, là những tập có ít hơn $s$ phần tử và không chứa $j_t$. Cùng với @eq:lll-general,
$$ \mathbb{P}(A_i \mid C_S) \le \frac{x_i \prod_{j \in \Gamma(i)} (1 - x_j)}{\prod_{j \in S_1} (1 - x_j)} \le x_i , $$
vì $S_1 \subseteq \Gamma(i)$ và các thừa số còn lại không vượt quá 1.

Khẳng định (a) cho $S = [n]$ chính là @eq:lll-product, và tích này dương vì mỗi $x_i < 1$.
:::

Cận @eq:lll-product thường nhỏ theo hàm mũ theo $n$. Vậy bổ đề chứng minh rằng có một điểm tốt, nhưng các phép thử ngẫu nhiên có thể cần rất nhiều lần thử để tìm ra một điểm như vậy. @sec:lll-moser-tardos đưa ra một phép tìm kiếm nhanh.

::: example ex:lll-ring-weights (Trọng số cho vòng các khối)
Trong @ex:lll-ring, mỗi biến cố có xác suất $1/8$ và có hai đỉnh kề. Lấy $x_i = 1/3$ với mọi $i$. Khi đó
$$ x_i \prod_{j \in \Gamma(i)} (1 - x_j) = \frac{1}{3} \Big( \frac{2}{3} \Big)^2 = \frac{4}{27} \approx 0.148 \ge \frac{1}{8} , $$
và @thm:lll-general cho $\mathbb{P}(\text{không cạnh nào đơn sắc}) \ge (2/3)^8 \approx 0.039$. Đếm chính xác $2^{24}$ cách tô cho $(7^8 + 1)/2^{24} \approx 0.344$.
:::

## Bổ đề đối xứng

Khi mọi biến cố có cùng một cận $p$ và các bậc không vượt quá $d$, các trọng số bằng nhau cho một điều kiện ngắn gọn.

::: corollary cor:lll-symmetric (Bổ đề địa phương đối xứng) {lean="none: rests on thm:lll-general"}
Cho $A_1, \dots, A_n$ là các biến cố có một đồ thị phụ thuộc của các biến cố trong đó mỗi đỉnh có bậc không vượt quá $d$, và cho $\mathbb{P}(A_i) \le p$ với mỗi $i$. Nếu
$$ e \, p \, (d + 1) \le 1 , $$ {#eq:lll-symmetric}
thì $\mathbb{P}\big( \bigcap_{i} A_i^c \big) > 0$.
:::

::: proof
Nếu $d = 0$, lấy $x_i = p$, là số không vượt quá $1/e < 1$. Các tích trong @eq:lll-general là tích rỗng, và điều kiện được thỏa mãn. Cho $d \ge 1$ và lấy $x_i = 1/(d + 1)$ với mọi $i$. Vì $1 + t \le e^t$ với mọi $t$ thực, ta có $(1 + 1/d)^d \le e$. Vậy
$$ x_i \prod_{j \in \Gamma(i)} (1 - x_j) \ge \frac{1}{d + 1} \Big( \frac{d}{d + 1} \Big)^d = \frac{1}{(d + 1) (1 + 1/d)^d} \ge \frac{1}{e (d + 1)} \ge p . $$
Trong cả hai trường hợp, @thm:lll-general áp dụng được.
:::

Hàm $x (1 - x)^d$ đạt giá trị lớn nhất trên $[0, 1]$ tại $x = 1/(d + 1)$, với giá trị $d^d / (d + 1)^{d + 1}$. Vậy với các trọng số bằng nhau, bổ đề tổng quát cho nhiều hơn @eq:lll-symmetric một chút: nó cần $p \le d^d / (d + 1)^{d + 1}$. Với vòng các khối của @ex:lll-ring, $d = 2$ và $p = 1/8$, nên @eq:lll-symmetric không thỏa mãn, vì $3e/8 \approx 1.02$. Điều kiện với $d^d/(d+1)^{d+1} = 4/27$ thì thỏa mãn, và đó chính là phép tính của @ex:lll-ring-weights.

::: remark rem:lll-shearer (Cận của Shearer)
J. B. Shearer tìm ra điều kiện đối xứng tốt nhất có thể [@shearer1985]. Cho $d \ge 2$. Nếu mỗi đỉnh của một đồ thị phụ thuộc của các biến cố có bậc không vượt quá $d$ và mỗi biến cố có xác suất không vượt quá $p$ với
$$ p < \frac{(d - 1)^{d - 1}}{d^d} , $$
thì với xác suất dương không biến cố nào xảy ra. Với $p$ lớn hơn, có những họ biến cố với một đồ thị phụ thuộc như vậy mà luôn có ít nhất một biến cố xảy ra. Với $d = 1$, ngưỡng là $1/2$: một biến cố $A$ và phần bù của nó mỗi cái có xác suất $1/2$, và một trong hai xảy ra.
:::

Vì $(1 + 1/(d - 1))^{d - 1} < e$, cận của Shearer lớn hơn $1/(ed)$, nên với $d \ge 2$, điều kiện $e p d \le 1$ là đủ. Khi $d \to \infty$, cận của ông bằng $(1 + o(1))/(ed)$. Vậy không thể thay hằng số $e$ trong @eq:lll-symmetric bằng một hằng số nhỏ hơn. @fig:lll-region so sánh các điều kiện này với cận hợp.

::: figure fig:lll-region {fig=d4-lll-region width=1}
Bổ đề địa phương đối xứng trên các thang lôgarit, với $1 \le d \le 1000$. Miền tô bóng là $p \le 1/(e(d + 1))$ (@cor:lll-symmetric). Đường liền là $d^d/(d + 1)^{d + 1}$, cận tốt nhất của @thm:lll-general với các trọng số bằng nhau. Đường gạch là cận của Shearer $(d - 1)^{d - 1}/d^d$ với $d \ge 2$ (@rem:lll-shearer). Đường chấm $p = 1/1000$ là cận hợp cho 1000 biến cố; miền tô bóng vượt lên trên nó khi $d \le 366$.
:::

## Phụ thuộc âm

Trong một số ứng dụng, các biến cố không độc lập với các biến cố không kề với chúng, nhưng chúng trở nên ít khả năng xảy ra hơn khi các biến cố không kề ấy được tránh. Chứng minh của @thm:lll-general chỉ dùng tính độc lập ở một chỗ, đẳng thức $\mathbb{P}(A_i \cap C_{S_2}) = \mathbb{P}(A_i) \, \mathbb{P}(C_{S_2})$. Ở đó bất đẳng thức $\le$ là đủ, và điều này cho dạng sau [@erdosspencer1991].

::: proposition prop:lll-lopsided (Bổ đề địa phương lệch) {lean="none: rests on the proof of thm:lll-general"}
Cho $A_1, \dots, A_n$ là các biến cố và $D$ là một đồ thị trên $[n]$ với các tập đỉnh kề $\Gamma(i)$. Giả sử
$$ \mathbb{P}\Big( A_i \;\Big|\; \bigcap_{j \in S} A_j^c \Big) \le \mathbb{P}(A_i) $$
với mỗi $i$ và mỗi $S \subseteq [n] \setminus (\Gamma(i) \cup \{i\})$ có $\mathbb{P}\big( \bigcap_{j \in S} A_j^c \big) > 0$. Nếu $x_1, \dots, x_n$ trong $[0, 1)$ thỏa mãn @eq:lll-general thì @eq:lll-product đúng.
:::

::: proof
Lặp lại chứng minh của @thm:lll-general. Trong chứng minh (b), giả thiết với $S = S_2$ cho $\mathbb{P}(A_i \cap C_{S_2}) \le \mathbb{P}(A_i) \, \mathbb{P}(C_{S_2})$, và phần còn lại như cũ.
:::

@sec:lll-beyond dùng dạng này cho các hoán vị ngẫu nhiên.

::: check chk:lll-statement
1. Một trăm biến cố, mỗi biến cố có xác suất $1/40$, và mỗi biến cố phụ thuộc vào không quá 8 biến cố khác. Cận hợp có cho thấy rằng với xác suất dương không biến cố nào xảy ra không? @cor:lll-symmetric thì sao?
2. Chứng minh của @thm:lll-general dùng việc mỗi $x_i$ nhỏ hơn 1 ở đâu?
3. Tìm hai biến cố $A$ và $B$ có một đồ thị phụ thuộc với một cạnh, $\mathbb{P}(A) = \mathbb{P}(B) = 0.3$ và $\mathbb{P}(A^c \cap B^c) = 0.4$. So sánh với cận của @thm:lll-general cho các trọng số bằng nhau tốt nhất.
:::

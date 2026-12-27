---
title: "Tổng theo các đường đi"
source: content/D14-computational-complexity/08-quantum/05-bqpc-simulation.md
source_hash: "84d3c80d"
translator: agent
reviewed_by: ""
---

Một máy cổ điển nói được bao nhiêu về một mạch lượng tử? Vectơ các biên độ quá dài để viết ra. Nhưng mỗi biên độ là một tổng theo các đường đi, và một đường đi thì ngắn.

## Các đường đi của một mạch

Lấy một mạch $Q$ gồm các cổng Hadamard và các cổng Toffoli, bắt đầu với từ $z_0$. Gọi $h$ là số cổng Hadamard của nó. Một từ $y \in \{0, 1\}^h$ cho một *đường đi*, tức là một dãy các từ. Đường đi bắt đầu với $z_0$ và dấu $+1$, và nó đi theo các cổng.

- Một cổng Toffoli hoán vị các từ, và đường đi đi từ $z$ đến ảnh của $z$.
- Tại cổng Hadamard thứ $i$, gọi $a$ là chữ cái của từ hiện tại tại qubit của cổng. Đường đi thay $a$ bằng $y_i$, và nhân dấu với $(-1)^{a y_i}$.

Gọi $e(y)$ là từ cuối cùng của đường đi, và gọi $\sigma(y) \in \{1, -1\}$ là dấu của nó. Một máy tìm ra cả hai từ $y$ và $Q$ trong thời gian đa thức.

::: lemma lem:bqpc-paths (Biên độ là tổng theo các đường đi) {lean="none: Mathlib chưa có mạch lượng tử"}
Ở cuối $Q$, từ $z$ có biên độ
$$ 2^{-h/2} \sum_{y : \, e(y) = z} \sigma(y) . $$
Cho $q$ là một qubit. Lấy các cặp từ $(y, y')$ có cùng điểm cuối $e(y) = e(y')$ mà chữ cái của điểm cuối này tại $q$ là $1$. Gọi $E$ là số các cặp như vậy có $\sigma(y) = \sigma(y')$, và $O$ là số các cặp có $\sigma(y) \neq \sigma(y')$. Một phép đo $q$ ở cuối cho $1$ với xác suất
$$ 2^{-h} (E - O) . $$ {#eq:bqpc-pairs}
:::

::: proof
Ta quy nạp theo số cổng. Khi không có cổng nào, có một đường đi, là từ rỗng $y$, với điểm cuối $z_0$ và dấu $1$. Một cổng Toffoli di chuyển các biên độ và các điểm cuối theo cùng một cách. Một cổng Hadamard gửi một từ có chữ cái $a$ đến hai từ có các chữ cái $b = 0$ và $b = 1$, với thừa số $\frac{1}{\sqrt2} (-1)^{ab}$. Đây là quy tắc cho các đường đi có thêm một chữ cái $b$ trong $y$. Ánh xạ là tuyến tính, nên công thức thứ nhất được suy ra.

Bình phương của tổng trong công thức thứ nhất là $\sum \sigma(y) \sigma(y')$ theo mọi cặp có $e(y) = e(y') = z$. Một cặp góp $1$ nếu hai dấu bằng nhau, và góp $-1$ nếu không. Ta lấy tổng theo mọi $z$ có chữ cái $1$ tại $q$.
:::

::: example ex:bqpc-eight-paths (Tám đường đi)
Bắt đầu với $\lvert 000 \rangle$. Áp dụng $H$ cho qubit thứ nhất, $H$ cho qubit thứ hai, một cổng Toffoli lật qubit thứ ba nếu hai qubit đầu là $1$, và lại $H$ cho qubit thứ nhất. Một đường đi có các chữ cái $y_1, y_2, y_3$. Điểm cuối của nó là từ có các chữ cái $y_3$, $y_2$ và $y_1 y_2$, và dấu của nó là $(-1)^{y_1 y_3}$. @fig:bqpc-sum cho thấy tám đường đi. Các biên độ là $\frac{1}{\sqrt8}$ nhân với
$$ 000 : 2 , \qquad 100 : 1 - 1 = 0 , \qquad 010 : 1 , \qquad 011 : 1 , \qquad 110 : 1 , \qquad 111 : -1 . $$
Bây giờ đo qubit thứ nhất. Hai đường đi đến $100$ cho hai cặp có dấu bằng nhau và hai cặp có dấu khác nhau. Các đường đi đến $110$ và đến $111$ mỗi nơi cho một cặp. Vậy $E = 4$, $O = 2$, và kết quả là $1$ với xác suất $\frac18 (4 - 2) = \frac14$.
:::

::: figure fig:bqpc-sum {fig=d14-bqpc-sum width=1}
Các đường đi của @ex:bqpc-eight-paths. Mỗi cổng Hadamard tách một đường đi làm hai. Tại cổng cuối cùng, một đường nét đứt có thừa số $-1$. Hai đường đi đến $100$ triệt tiêu nhau.
:::

## BQP nằm trong PP

Số $E - O$ là hiệu của hai số đếm. Một máy chấp nhận theo đa số các đồng xu của nó có thể so sánh một hiệu như vậy với một ngưỡng: nó cho các cặp của $E$ nhiều đồng xu chấp nhận hơn bình thường, và cho các cặp của $O$ ít hơn.

::: theorem thm:bqpc-pp (Adleman, DeMarrais và Huang) {lean="none: Mathlib chưa có các lớp định nghĩa bằng thời gian và chưa có mạch lượng tử"}
$\mathrm{BQP} \subseteq \mathrm{PP}$. Do đó $\mathrm{BQP} \subseteq \mathrm{PSPACE}$.
:::

::: proof
Cho $A \in \mathrm{BQP}$ với các mạch $Q_n$. Trên một đầu vào $x$ có độ dài $n$, máy $M$ viết ra $Q_n$. Nếu $Q_n$ không có cổng Hadamard nào, $M$ thêm một cổng, trên một qubit mới. Việc này không thay đổi qubit đầu ra. Vậy $h \geq 1$. Bây giờ $M$ tung $2h + 2$ đồng xu và đọc chúng như hai từ $y, y' \in \{0, 1\}^h$ và hai chữ cái $c$ và $d$.

*Trường hợp $d = 0$.* Máy đi theo các đường đi $y$ và $y'$ từ từ bắt đầu $x \, 0^w \, 11$. Nếu $e(y) = e(y')$ và chữ cái đầu ra của từ này là $1$, thì $M$ chấp nhận khi hai dấu bằng nhau và từ chối khi hai dấu khác nhau. Với mọi cặp khác, $M$ chấp nhận khi và chỉ khi $c = 1$. Vậy một cặp của $E$ có hai giá trị chấp nhận của $c$, một cặp của $O$ không có giá trị nào, và mỗi cặp khác có một giá trị. Vậy $M$ chấp nhận $2 E + (4^h - E - O) = 4^h + (E - O)$ trong các từ $(y, y', c)$.

*Trường hợp $d = 1$.* Trong $2 \cdot 4^h$ từ $(y, y', c)$, máy chấp nhận đúng $4^h - 2^{h-1}$ từ. Để làm việc này, nó đọc $y y'$ như một số nhị phân, và chấp nhận nếu $c = 0$ và số này ít nhất là $2^{h-1}$. Ở đây ta cần $h \geq 1$.

*Gộp lại.* Trong $4 \cdot 4^h$ từ, $M$ chấp nhận $2 \cdot 4^h + (E - O) - 2^{h-1}$ từ. Số này lớn hơn một nửa khi và chỉ khi $E - O > 2^{h-1}$. Theo @eq:bqpc-pairs, điều này có nghĩa là $\Pr[Q_n(x) = 1] > \frac12$. Nếu $x \in A$, xác suất ít nhất là $\frac23$, và nếu $x \notin A$, nó không quá $\frac13$. Vậy $x \in A$ khi và chỉ khi $M$ chấp nhận với xác suất lớn hơn $\frac12$, và $A \in \mathrm{PP}$. Câu thứ hai suy ra từ $\mathrm{PP} \subseteq \mathrm{PSPACE}$ (@prop:bppr-pp).
:::

L. Adleman, J. DeMarrais và M.-D. Huang công bố cận này năm 1997 [@adlemandemarrais1997]. Chứng minh chỉ cần xác suất lớn hơn $\frac12$ đúng khi $x \in A$. Với những mạch như vậy không có khoảng cách, định lý là một đẳng thức (@exr:bqpc-threshold).

Cận này cũng đúng với mọi lời sấm. Nếu một cổng hoán vị các từ, một đường đi qua nó như qua một cổng Toffoli, và $M$ có thể hỏi lời sấm về ảnh. Ta trở lại điều này ở cuối mục sau.

Lớp $\mathrm{PP}$ chứa $\mathrm{NP}$, và theo định lý Toda (@thm:shrp-toda, @exr:shrp-pp-oracle), $\mathrm{PH} \subseteq \mathrm{P}^{\mathrm{PP}}$.

::: check chk:bqpc-simulation
1. Trong @ex:bqpc-eight-paths, đo qubit thứ ba. $E$ và $O$ bằng bao nhiêu, và xác suất của kết quả $1$ là bao nhiêu?
2. Một mạch không có cổng Hadamard nào, và chữ cái đầu ra ở cuối là $1$. $h$, $E$ và $O$ bằng bao nhiêu trước và sau khi chứng minh của @thm:bqpc-pp thêm một cổng?
3. Chứng minh của @thm:bqpc-pp dùng các số $\frac23$ và $\frac13$ ở đâu?
:::

---
title: "Giá cho các điều kiện khó"
source: content/C7-combinatorial-optimization/07-total-unimodularity/08-tuni-lagrangian.md
source_hash: "a063637b"
translator: agent
reviewed_by: ""
---

Giả sử năm đồ vật của Mục 7.7 còn cần thời gian: $2, 3, 2, 3, 6$ giờ, và có 7 giờ. Bây giờ có hai điều kiện, và bảng cho một cái túi không còn dùng được nữa. Nếu ta *bán* các giờ thì sao? Ta nhận $\lambda$ cho mỗi giờ không dùng trong 7 giờ ấy, và mỗi giờ vượt quá 7 giờ tốn $\lambda$. Khi đó ta lại có một bài toán cái túi với một điều kiện, nhưng với các giá trị khác. Với $\lambda = 1$, lựa chọn tốt nhất là các đồ vật 1 và 5: giá trị của chúng là 77, chúng dùng 8 giờ, và $77 + 1 \cdot (7 - 8) = 76$. Trong trò chơi này, một tập giữ đúng giới hạn thời gian nhận được ít nhất giá trị của chính nó. Vậy 76 là một cận trên cho bài toán có cả hai điều kiện.

## Bài toán nới lỏng

::: definition def:tuni-lagrangian (Nới lỏng Lagrange) {lean="none: Mathlib không có bài toán quy hoạch nguyên"}
Cho $X \subseteq \mathbb{Z}^n$ khác rỗng, và xét bài toán $\operatorname{opt} = \max \{cx : Ax \le b, \ x \in X\}$. Với một hàng $\lambda \ge 0$, **nới lỏng Lagrange** (Lagrangian relaxation) với các giá $\lambda$ là bài toán
$$ L(\lambda) = \max \{cx + \lambda (b - Ax) : x \in X\} . $$ {#eq:tuni-lagrange}
Nếu $X$ vô hạn, hãy đọc $\max$ là $\sup$, và giá trị có thể là $\infty$. Cận tốt nhất trong các cận này là $\inf_{\lambda \ge 0} L(\lambda)$.
:::

Các điều kiện $Ax \le b$ là các điều kiện *khó*, còn các điều kiện trong $X$ là các điều kiện *dễ*. Cách chia này do ta chọn. Nếu $x \in X$ thỏa $Ax \le b$, thì $\lambda (b - Ax) \ge 0$, nên $\operatorname{opt} \le L(\lambda)$ với mỗi $\lambda \ge 0$. Đây là đối ngẫu yếu, như trong @thm:ldual-weak. Với các phương trình $Ax = b$, số hạng này bằng 0, và các giá có thể có dấu bất kỳ.

::: example ex:tuni-lagrange (Một giá)
Trong ví dụ, $X$ có 19 điểm, mỗi điểm ứng với một tập đồ vật nặng nhiều nhất 15. Mỗi điểm cho một đường thẳng $\lambda \mapsto cx + \lambda (b - Ax)$. Hàm $L$ là giá trị lớn nhất trong các đường thẳng này, tức là đường biên trên của @fig:tuni-lagrange:
$$ L(\lambda) = \begin{cases} 78 - 5\lambda & 0 \le \lambda \le \frac14 \quad \text{(đồ vật 2, 4, 5)}, \\ 77 - \lambda & \frac14 \le \lambda \le 3 \quad \text{(đồ vật 1, 5)}, \\ 65 + 3\lambda & 3 \le \lambda \le \frac{29}{2} \quad \text{(đồ vật 1, 3)} . \end{cases} $$
Với các giá cao hơn, tập $\{1\}$ rồi đến tập rỗng cho đường thẳng lớn nhất, và $L$ tiếp tục tăng. Giá tốt nhất là $\lambda = 3$ với cận 74. Bài toán nới lỏng tuyến tính có giá trị $78.8$. Tập tốt nhất với cả hai điều kiện là $\{1, 3\}$ với giá trị 65. Vậy cận này tốt hơn cận tuyến tính, nhưng vẫn còn một khe.
:::

::: figure fig:tuni-lagrange {fig=c7-tuni-lagrange width=0.95}
Các đường thẳng của ví dụ với các giá từ 0 đến 5. Tám trong 19 đường thẳng không vượt lên trên 55 và không được vẽ. Đường biên trên là $L(\lambda)$, với các góc tại $\frac14$ và 3. Chấm tròn là cận tốt nhất 74. Đường nét đứt là giá trị của bài toán nới lỏng tuyến tính, và đường chấm là giá trị tốt nhất của một nghiệm nguyên.
:::

## Cận tốt nhất là gì?

Tại $\lambda = 3$, các đường thẳng của các tập $\{1, 5\}$ và $\{1, 3\}$ gặp nhau. Tập thứ nhất dùng 8 giờ, vượt giới hạn một giờ, và tập thứ hai dùng 4 giờ, còn dư ba giờ. Tổ hợp lồi $\frac34 \{1, 5\} + \frac14 \{1, 3\}$ dùng đúng 7 giờ, và giá trị của nó là $\frac34 \cdot 77 + \frac14 \cdot 65 = 74$. Đây không phải là sự tình cờ.

::: theorem thm:tuni-geoffrion (Geoffrion) {lean="none: cần định lý đối ngẫu cho bao nguyên"}
Cho $Q = \{x : Cx \le d\}$ là một tập đa diện hữu tỉ, cho $X = Q \cap \mathbb{Z}^n$, và giả sử có một điểm $x \in Q_I$ với $Ax \le b$. Khi đó
$$ \inf_{\lambda \ge 0} L(\lambda) = \sup \{cx : Ax \le b, \ x \in Q_I\} . $$ {#eq:tuni-geoffrion}
Nếu số này hữu hạn, thì có $\lambda$ và có $x$ đạt được nó. Số này nhiều nhất là $\operatorname{lp} = \sup \{cx : Ax \le b, \ Cx \le d\}$, và nó bằng $\operatorname{lp}$ nếu $Q$ là nguyên. Với các phương trình $Ax = b$, điều này vẫn đúng với các giá $\lambda$ tự do.
:::

::: proof
Bao nguyên là một tập đa diện $Q_I = \{x : C'x \le d'\}$, theo @prop:tuni-integer-hull nếu $Q$ bị chặn, và theo định lý đã phát biểu trong Mục 7.2 trong trường hợp tổng quát. Một hàm tuyến tính có cùng cận trên đúng trên $X$ và trên bao lồi của $X$. Vậy với mọi $\lambda \ge 0$
$$ L(\lambda) = \lambda b + \sup \{(c - \lambda A)x : C'x \le d'\} . $$
Gọi $v$ là vế phải của @eq:tuni-geoffrion. Với mỗi $x \in Q_I$ có $Ax \le b$, ta có $L(\lambda) \ge cx + \lambda(b - Ax) \ge cx$. Vậy $L(\lambda) \ge v$. Nếu $v = \infty$, thì chứng minh xong.

Giả sử $v$ hữu hạn. Theo @prop:pldy-duality, bài toán $\max \{cx : Ax \le b, \ C'x \le d'\}$ đạt giá trị $v$, và bài toán đối ngẫu của nó có một nghiệm tối ưu $\lambda, \mu \ge 0$ với $\lambda A + \mu C' = c$ và $\lambda b + \mu d' = v$. Với $\lambda$ này và mỗi $x \in Q_I$, ta có $(c - \lambda A)x = \mu C'x \le \mu d'$. Vậy $L(\lambda) \le \lambda b + \mu d' = v$, và cận dưới đúng đạt được.

Vì $Q_I \subseteq Q$, số này nhiều nhất là $\operatorname{lp}$. Nếu $Q$ là nguyên, thì $Q_I = Q$. Với $Q$ bị chặn, điều này có trong @sec:pldy-integral, còn với trường hợp tổng quát, hãy xem [@schrijver1986, Chương 16]. Với các phương trình, các ẩn đối ngẫu $\lambda$ là tự do, và chứng minh vẫn như vậy.
:::

Vậy cận Lagrange không bao giờ tệ hơn bài toán nới lỏng tuyến tính (Geoffrion [@geoffrion1974]). Nó chỉ có cơ hội tốt hơn nếu tập đa diện dễ *không* nguyên. Trong ví dụ, tập dễ là một cái túi, và bao lồi của 19 điểm của nó nhỏ hơn tập đa diện của bài toán nới lỏng tuyến tính. Nếu phần dễ là một luồng, một cặp ghép trong đồ thị hai phía hoặc một cây khung, được cho bởi một hệ nguyên, thì cận tốt nhất là $\operatorname{lp}$. Ngay cả khi đó, đây vẫn có thể là một cách tốt để *tính* $\operatorname{lp}$, vì một thuật toán tổ hợp thay thế phương pháp đơn hình.

Nếu không điểm nào của $Q_I$ thỏa $Ax \le b$ thì sao? Nếu $X$ hữu hạn, thì bổ đề Farkas cho các giá mà với chúng $L(t\lambda)$ tiến tới $-\infty$ khi $t \to \infty$. Các giá chứng minh rằng không có nghiệm nào.

## Tìm các giá tốt

Hàm $L$ là giá trị lớn nhất của các hàm tuyến tính, nên nó lồi. Giả sử $\hat x$ đạt giá trị $L(\lambda)$. Với mỗi $\mu \ge 0$, ta có
$$ L(\mu) \ge c\hat x + \mu (b - A\hat x) = L(\lambda) + (\mu - \lambda)(b - A\hat x) . $$
Vậy $b - A\hat x$ là một dưới gradient của $L$ tại $\lambda$. Nó cho biết phải làm gì: nếu một điều kiện bị vi phạm, hãy tăng giá của nó, còn nếu vẫn còn chỗ, hãy giảm giá. *Phương pháp dưới gradient* thực hiện các bước $\lambda \leftarrow \max(0, \lambda - \tau (b - A\hat x))$ với các độ dài bước $\tau$ nhỏ dần. Với các phương trình, ta bỏ $\max$. Phương pháp này chỉ cần một thuật toán cho bài toán dễ.

::: pitfall pit:tuni-lagrange (Giá tốt nhất không cho nghiệm tốt nhất)
Tại giá tốt nhất, một tập tối ưu của bài toán dễ có thể vi phạm điều kiện khó, như $\{1, 5\}$. Và nếu nó thỏa điều kiện khó, nó cũng chưa chắc tối ưu. Ta chắc chắn được rằng nó tối ưu nếu còn có $\lambda (b - A\hat x) = 0$. Khi đó $L(\lambda) = c\hat x$, và cận này đạt được.
:::

::: check chk:tuni-lagrangian
1. Tính $L(2)$ trong ví dụ bằng công thức. Tập nào đạt giá trị này?
2. Vì sao với các phương trình, $L$ cũng được xác định với các giá âm?
3. Các điều kiện dễ chỉ là $0 \le x_j \le 1$, và $x$ nguyên. Cận có thể tốt hơn bài toán nới lỏng tuyến tính không?
4. Tìm hệ số góc của $L$ tại $\lambda = 1$. Nó mô tả điều kiện nào?
:::

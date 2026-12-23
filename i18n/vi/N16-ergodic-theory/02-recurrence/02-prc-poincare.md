---
title: "Hầu mọi điểm quay lại"
source: content/N16-ergodic-theory/02-recurrence/02-prc-poincare.md
source_hash: "83626e46"
translator: agent
reviewed_by: ""
---

Cho $(X, \mathcal{B}, \mu, T)$ là một hệ (@def:mps-system), nên $\mu(X) = 1$ và $\mu(T^{-1}A) = \mu(A)$ với $A \in \mathcal{B}$. Một điểm $x \in A$ quay lại $A$ tại thời điểm $n \ge 1$ nếu $T^n x \in A$.

## Định lý Poincaré

Cho $B$ là tập các điểm của $A$ không bao giờ quay lại $A$. Một quỹ đạo không thể ở trong $B$ tại hai thời điểm khác nhau. Vậy các tập $B, T^{-1}B, T^{-2}B, \dots$ rời nhau, như trong @fig:prc-poincare, và tất cả đều có độ đo của $B$.

::: figure fig:prc-poincare {fig=n16-prc-poincare width=0.9}
Điều mà chứng minh loại trừ: các điểm $B \subseteq A$ không bao giờ quay lại $A$. Các nghịch ảnh của $B$ là các tập rời nhau có cùng độ đo. Chúng có thể gặp $A$, nhưng không gặp $B$.
:::

::: theorem thm:prc-poincare (Định lý hồi quy Poincaré)
Cho $(X, \mathcal{B}, \mu, T)$ là một hệ và cho $A \in \mathcal{B}$. Hầu mọi điểm của $A$ quay lại $A$ vô hạn lần: có một tập không $Z$ sao cho với mỗi $x \in A \setminus Z$ ta có $T^n x \in A$ với vô hạn $n \ge 1$.
:::

::: proof
Tập $B = A \setminus \bigcup_{n \ge 1} T^{-n}A$ đo được, và nó gồm các điểm của $A$ không bao giờ quay lại. Cho $0 \le m < n$, và giả sử $x \in T^{-m}B \cap T^{-n}B$. Khi đó $y = T^m x$ thuộc $B$, và $T^{n-m} y = T^n x$ thuộc $B \subseteq A$. Vậy $y$ quay lại $A$, điều không thể xảy ra. Do đó các tập $T^{-n}B$ với $n \ge 0$ đôi một rời nhau. Mỗi tập có độ đo $\mu(B)$, nên $N \mu(B) \le 1$ với mỗi $N$, và $\mu(B) = 0$.

Bây giờ cho $x \in A$ chỉ quay lại hữu hạn lần. Cho $n \ge 0$ là thời điểm cuối cùng có $T^n x \in A$. Khi đó $T^n x \in B$. Vậy $x$ nằm trong $Z = \bigcup_{n \ge 0} T^{-n}B$, một tập không.
:::

Ánh xạ $T$ không cần khả nghịch, hệ không cần ergodic, và không gian không cần chuẩn. N10 có một dạng đầu tiên cho các ánh xạ của một miền phẳng bảo toàn diện tích (@thm:apm-recurrence).

Không thể bỏ tập không đi. Dưới ánh xạ nhân đôi $x \mapsto 2x \bmod 1$, điểm $\frac12$ của $A = [\frac14, \frac34]$ đi tới $0$ và ở lại đó, nên nó không bao giờ quay lại.

## Các điểm hồi quy

Mỗi tập $A$ có tập không $Z$ riêng của nó. Ta muốn có một tập không dùng chung cho mọi hình cầu nhỏ, nên ta dùng một cơ sở đếm được.

::: corollary cor:prc-recurrent-points (Hầu mọi điểm là hồi quy)
Cho $X$ là một không gian mêtric compact, cho $\mu$ là một độ đo xác suất trên các tập Borel của nó, và cho $T \colon X \to X$ là một ánh xạ Borel bảo toàn $\mu$. Với hầu mọi $x$ có các thời điểm $n_1 < n_2 < \cdots$ sao cho $T^{n_i} x \to x$.
:::

::: proof
Không gian này khả li (@prop:cpt-separable), nên nó có một cơ sở đếm được $U_1, U_2, \dots$ gồm các tập mở (@thm:sax-second-countable). Theo @thm:prc-poincare có một tập không $Z_j$ sao cho mỗi điểm của $U_j \setminus Z_j$ quay lại $U_j$ vô hạn lần. Cho $x$ nằm ngoài tập không $\bigcup_j Z_j$. Với $i \ge 1$ hãy chọn một $U_j$ chứa $x$ và nằm trong hình cầu tâm $x$ bán kính $\frac1i$. Có vô hạn $n$ với $T^n x \in U_j$, nên ta lấy được $n_i > n_{i-1}$ với $d(T^{n_i} x, x) < \frac1i$.
:::

Chứng minh này đúng trong mỗi không gian mêtric khả li, và $T$ không cần liên tục. N10 chứng minh rằng một ánh xạ liên tục của một không gian compact có một điểm hồi quy (@thm:erg-birkhoff-recurrence). @thm:prc-poincare trả lời câu hỏi của @sec:prc-opening.

::: pitfall pit:prc-poincare (Điều định lý không nói)
Các điểm của $A$ quay lại tại những thời điểm khác nhau. Vì vậy có thể không có một $n$ nào mà tại đó nhiều hơn một phần nhỏ của $A$ đã trở lại $A$. Định lý cũng cần một độ đo hữu hạn: với $x \mapsto x + 1$ trên đường thẳng, không điểm nào quay lại $[0, 1)$. @sec:prc-infinite xét trường hợp này.
:::

## Một chất khí trong hộp

Cho $x$ mô tả vị trí và vận tốc của mọi phân tử của một chất khí trong một hộp kín. Các định luật chuyển động bảo toàn một độ đo hữu hạn trên các trạng thái có năng lượng cho trước. Vậy hầu mọi chất khí bắt đầu với tất cả các phân tử ở nửa trái của hộp sẽ có lúc lại như thế. Năm 1896 Zermelo dùng điều này để phản bác lý thuyết nhiệt của Boltzmann, trong đó một chất khí đi tới trạng thái cân bằng [@zermelo1896]. Câu trả lời của Boltzmann là độ dài của thời gian ấy [@boltzmann1896]. Mục sau làm cho câu trả lời này trở nên chính xác.

::: check chk:prc-poincare
1. Trong chứng minh, chỗ nào dùng đến việc $\mu(X)$ hữu hạn?
2. Cho $T$ là ánh xạ đồng nhất. Định lý nói gì, và tập $B$ là gì?
3. Hãy cho một điểm của $[0, \frac12)$ có quỹ đạo dưới ánh xạ nhân đôi không bao giờ quay lại $[0, \frac12)$, hoặc chứng minh rằng không có điểm nào như vậy.
:::

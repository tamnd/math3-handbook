---
title: Vô số lần tung đồng xu
source: content/P4-stochastic-processes/01-kolmogorov-extension/01-kext-opening.md
source_hash: "ed2020cf"
translator: agent
reviewed_by: ""
---

Với đồng xu thì đã có một mô hình. P3 đặt phân phối đều lên tập các dãy $\{0, 1\}^{\mathbb{N}}$ với σ-đại số tích. P3 cũng chứng tỏ rằng các chữ số nhị phân của một điểm phân phối đều trên $[0, 1)$ có phân phối này (@prop:pspace-three-models). N6 dựng các biến độc lập $X_1, X_2, \ldots$ với các phân phối cho trước bất kỳ trên $[0, 1)$ (@prop:fub-independent-sequences). Vậy các lần tung và các bước nhảy của bước ngẫu nhiên đều tồn tại, với $S_n = X_1 + \cdots + X_n$.

Các cách dựng này dùng tính độc lập. Nhiều dãy không được cho dưới dạng đó. Một xích Markov được cho bởi hạch của nó, và bình Pólya được cho bởi quy tắc rút bi. Trong mỗi trường hợp, với mỗi $n$, ta biết phân phối của $n$ số hạng đầu tiên. P3 đã chứng minh rằng các phân phối như vậy đến từ một phân phối duy nhất trên $\mathbb{R}^{\mathbb{N}}$ khi chúng tương thích với nhau (@thm:indep-kolmogorov-extension). P3 cũng đã dùng điều này cho các xích trên một tập đếm được.

## Những thời điểm không thể liệt kê

Bước ngẫu nhiên Gauss cũng là một họ các vectơ Gauss. Với $m \le n$, tổng các bước $S_n - S_m$ độc lập với $S_m$, nên
$$ \operatorname{Cov}(S_m, S_n) = \operatorname{Var}(S_m) = m = \min(m, n) . $$ {#eq:kext-min-cov}
Vậy với các thời điểm $t_1, \ldots, t_k$, vectơ $(S_{t_1}, \ldots, S_{t_k})$ có phân phối $\mathcal{N}(0, K)$ với $K_{ij} = \min(t_i, t_j)$. Công thức này có nghĩa với các thời điểm thực $s, t \ge 0$. Một hàm ngẫu nhiên $(B_t)_{t \ge 0}$ mà các giá trị của nó tại hữu hạn thời điểm có các phân phối này là chuyển động Brown, khi bỏ đi điều kiện về quỹ đạo.

P3 dựng chuyển động Brown bằng cách dựng của Lévy, với một chuỗi đặc thù cho riêng nó (@thm:brown-levy-construction). P3 không cho cách dựng như vậy với một hiệp phương sai tổng quát. Các thời điểm $[0, \infty)$ không thể liệt kê thành $t_1, t_2, \ldots$, nên @thm:indep-kolmogorov-extension không áp dụng được.

## Chương này làm gì

Ta bắt đầu từ một tập thời điểm $T$, một không gian trạng thái $E$, và với mỗi tập hữu hạn $J \subseteq T$ một phân phối $\mu_J$ trên $E^J$. Gọi $E^T$ là tập mọi hàm từ $T$ vào $E$. Nếu các phân phối này tương thích với nhau, liệu có một phân phối duy nhất trên tập đó mà các ảnh của nó trên các $E^J$ là các $\mu_J$ không? Năm 1933, Kolmogorov chứng minh rằng câu trả lời là có khi $E$ là đường thẳng thực [@kolmogorov1933]. Ta chứng minh điều đó cho mọi không gian Ba Lan $E$ và mọi tập $T$. Như vậy lời hứa của P3, Mục 3.2 được thực hiện.

Phân phối trên $E^T$ được định nghĩa trên một σ-đại số chỉ nhìn thấy cùng lúc đếm được thời điểm, không hơn. Vì thế “quỹ đạo là liên tục” không phải là một biến cố đối với phân phối này. @fig:kext-map trình bày kế hoạch của chương.

::: figure fig:kext-map {fig=p4-kext-map width=1.0}
Kế hoạch của chương, với mục ứng với mỗi bước. Các phân phối hữu hạn chiều tương thích cho một phân phối duy nhất trên các quỹ đạo và quá trình chính tắc. Các ô bên dưới cho thấy những gì phân phối này không thấy được và các dãy mà nó dựng nên.
:::

::: check chk:kext-opening
1. Hãy tìm ma trận hiệp phương sai của $(S_1, S_2, S_3)$ với bước ngẫu nhiên Gauss, và phân phối của $S_3 - S_1$.
2. Cho phân phối $\mathcal{N}(0, K)$ của $(S_1, S_2, S_3)$, làm thế nào để có phân phối của $(S_1, S_3)$? Hãy viết nó bằng một ma trận $2 \times 3$.
3. Vì sao các phân phối của từng biến $S_1, S_2, \ldots$ riêng lẻ không xác định phân phối của cả dãy? Hãy cho hai dãy có cùng phân phối của từng số hạng.
:::

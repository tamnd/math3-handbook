---
title: Một xích Markov trộn nhanh đến đâu
source: content/A2-advanced-linear-algebra/13-matrix-analysis/07-man-markov.md
source_hash: "0e6868ef"
translator: agent
reviewed_by: ""
---

A1 đã chứng minh rằng $P^k x \to q$ với một xích chính quy khi $P$ chéo hóa được. Giờ bán kính phổ cho tốc độ với mọi xích chính quy, không cần điều kiện nào trên $P$. Như trong A1, $P$ là ma trận ngẫu nhiên, các cột của nó là các vectơ xác suất, và $q$ là trạng thái dừng. Ta viết $\mathbf{1} = (1, \dots, 1)$, sao cho $\mathbf{1}^{\mathsf T} P = \mathbf{1}^{\mathsf T}$ và $\mathbf{1}^{\mathsf T} q = 1$.

::: theorem thm:man-markov-rate (Tốc độ của một xích Markov) {lean="none: chứng minh cần định lý Perron-Frobenius cho ma trận nguyên thủy và công thức Gelfand cho ma trận Q, và nó dài"}
Cho $P$ là một ma trận ngẫu nhiên nguyên thủy với trạng thái dừng $q$, và cho $\gamma$ là độ lớn lớn nhất của một trị riêng của $P$ khác trị riêng $1$, với $\gamma = 0$ khi $n = 1$. Khi đó $\gamma < 1$, và với $Q = P - q \mathbf{1}^{\mathsf T}$,
$$ P^k x - q = Q^k x, \qquad \lim_{k \to \infty} \lVert Q^k \rVert^{1/k} = \gamma , $$
với mọi vectơ xác suất $x$, mọi $k \ge 1$ và mọi chuẩn toán tử. Vậy $\lVert P^k x - q \rVert \le C_\varepsilon (\gamma + \varepsilon)^k$ với mỗi $\varepsilon > 0$, với một hằng số $C_\varepsilon$.
:::

::: proof
Ta có $P q \mathbf{1}^{\mathsf T} = q \mathbf{1}^{\mathsf T}$ và $q \mathbf{1}^{\mathsf T} P = q \mathbf{1}^{\mathsf T}$, và $(q \mathbf{1}^{\mathsf T})^2 = q \mathbf{1}^{\mathsf T}$. Vậy $Q q \mathbf{1}^{\mathsf T} = 0$ và $q \mathbf{1}^{\mathsf T} Q = 0$. Trong khai triển của $P^k = (Q + q \mathbf{1}^{\mathsf T})^k$, mọi tích hỗn hợp đều bằng $0$, nên $P^k = Q^k + q \mathbf{1}^{\mathsf T}$, và $P^k x = Q^k x + q$. Tiếp theo, cho $W$ là không gian con gồm các $v$ với $\mathbf{1}^{\mathsf T} v = 0$. Khi đó $\mathbb{C}^n$ là tổng trực tiếp của $W$ và đường thẳng của $q$. Cả $P$ và $Q$ đều biến $W$ vào $W$, và chúng trùng nhau trên $W$, trong khi $Pq = q$ và $Qq = 0$. Vậy các trị riêng của $Q$ là $0$ và các trị riêng của $P$ trên $W$, tức là các trị riêng của $P$ sau khi bỏ đi một bản sao của $1$. Theo @thm:man-perron-frobenius, $\rho(P) = 1$ là một trị riêng đơn và mọi trị riêng khác có độ lớn nhỏ hơn 1. Vậy $\rho(Q) = \gamma < 1$, và @thm:man-gelfand cho giới hạn.
:::

Số $1 - \gamma$ là khe phổ của xích. Vì $\gamma^k = e^{k \ln \gamma}$ và $-\ln \gamma \ge 1 - \gamma$, khoảng cách tới $q$ giảm đi một thừa số $e$ sau khoảng $1 / (1 - \gamma)$ bước, khi số bước đã nhiều. Khe nhỏ có nghĩa là trộn chậm.

Để lấy ví dụ, xét bước ngẫu nhiên lười trên một chu trình gồm $n$ trạng thái. Ở mỗi bước, nó đứng yên với xác suất $1/2$ và chuyển sang mỗi trạng thái kề với xác suất $1/4$. Vậy $P = \frac12 I + \frac14 (C + C^{\mathsf T})$, trong đó $C$ là phép dịch vòng cấp $n$. Các trị riêng của $C$ là các căn bậc $n$ của đơn vị $\omega^j$, nên các trị riêng của $P$ là
$$ \frac{1 + \cos(2\pi j / n)}{2}, \qquad j = 0, 1, \dots, n - 1 . $$
Ở đây $\gamma = (1 + \cos(2\pi/n))/2$, và khe là $\sin^2(\pi / n) \approx \pi^2 / n^2$. Một chu trình dài gấp đôi cần khoảng gấp bốn lần số bước, như @fig:man-mixing cho thấy.

::: figure fig:man-mixing {fig=a2-man-mixing width=0.95}
Khoảng cách $\lVert P^k e_1 - q \rVert_1$ của bước ngẫu nhiên lười trên các chu trình 8 và 16 trạng thái, bắt đầu tại trạng thái 1 và được vẽ sau mỗi năm bước trên thang lôgarit. Các đường nét đứt là $1.2 \gamma^k$, với $\gamma = 0.854$ cho 8 trạng thái và $0.962$ cho 16. Bước ngẫu nhiên trên 16 trạng thái cần khoảng gấp bốn lần số bước để đạt cùng khoảng cách.
:::

Không có tính lười, bước ngẫu nhiên trên một chu trình chẵn không bao giờ trộn. Bước ngẫu nhiên thường có trị riêng $\cos \pi = -1$ khi $n$ chẵn, ma trận của nó bất khả quy nhưng không nguyên thủy, và $P^k e_1$ luân phiên giữa các trạng thái chẵn và lẻ. Frobenius đã tìm ra dạng của mọi ma trận như vậy: các trị riêng có độ lớn $r$ là $r$ nhân với các căn của đơn vị của cùng một cấp $h$, chu kỳ của đồ thị [@frobenius1912; @seneta2006, Chapter 1]. @exr:man-periodic chứng minh một phần của điều này. Một xích bất khả quy vẫn có một trạng thái dừng duy nhất, theo @exr:man-steady-exists, nhưng $P^k x$ không nhất thiết hội tụ tới nó. P1 bàn về xích Markov từ phía xác suất, và cuốn sách của D. Levin và Y. Peres [@levin2017] nghiên cứu sâu về thời gian trộn.

::: check chk:man-markov
1. Xích $P = \begin{bmatrix} 0.9 & 0.2 \\ 0.1 & 0.8 \end{bmatrix}$ bắt đầu tại $x$. Sau bao nhiêu bước thì $\lVert P^k x - q \rVert$ không quá $10^{-6}$ lần $\lVert x - q \rVert$?
2. Tìm $\gamma$ cho bước ngẫu nhiên lười trên một chu trình 4 trạng thái.
3. Vì sao bước ngẫu nhiên thường trên một chu trình 4 trạng thái không hội tụ?
:::

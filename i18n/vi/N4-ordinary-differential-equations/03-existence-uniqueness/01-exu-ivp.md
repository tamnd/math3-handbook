---
title: Bài toán giá trị ban đầu cho các hệ
source: content/N4-ordinary-differential-equations/03-existence-uniqueness/01-exu-ivp.md
source_hash: "8d4bca7e"
translator: agent
reviewed_by: ""
---

N1 và N3 đã chứng minh định lý Picard và Lindelöf dưới hai dạng. N1 chứng minh nó cho một phương trình trên một khoảng ngắn (@thm:picard-lindelof), và N3 cho một hệ trên một hộp mà trên đó vế phải bị chặn và Lipschitz (@thm:cmap-picard-local). Cả hai dạng đều đòi dữ liệu trên một hộp quanh điểm ban đầu. Các phương trình của cuốn sách này được cho trên những tập khác: con lắc trên toàn bộ $\mathbb{R}^2$, một mô hình quần thể trên một góc phần tư, một phương trình có căn bậc hai trên một nửa mặt phẳng. Mục này cố định khung làm việc cho cả chương.

## Hệ trên một tập mở

Cho $U$ là một tập mở của $\mathbb{R} \times \mathbb{R}^n$, và cho $\mathbf{f} \colon U \to \mathbb{R}^n$ liên tục. Ta nghiên cứu hệ
$$ \mathbf{x}' = \mathbf{f}(t, \mathbf{x}) . $$ {#eq:exu-system}
Một nghiệm là một ánh xạ khả vi $\mathbf{x} \colon J \to \mathbb{R}^n$ trên một khoảng $J$ có nhiều hơn một điểm, sao cho $(t, \mathbf{x}(t)) \in U$ và $\mathbf{x}'(t) = \mathbf{f}(t, \mathbf{x}(t))$ với mọi $t \in J$. Tại một đầu mút của $J$ thuộc $J$, đạo hàm là đạo hàm một phía. Tập các điểm $(t, \mathbf{x}(t))$ là đồ thị của nghiệm, và nó nằm trong $U$. Với một điểm $(t_0, \mathbf{x}_0) \in U$, bài toán giá trị ban đầu đòi một nghiệm với $t_0 \in J$ và
$$ \mathbf{x}(t_0) = \mathbf{x}_0 . $$ {#eq:exu-initial}
Một nghiệm thì liên tục, nên $t \mapsto \mathbf{f}(t, \mathbf{x}(t))$ liên tục, và $\mathbf{x}'$ cũng vậy. Mọi nghiệm đều thuộc lớp $C^1$.

Ta trang bị cho $\mathbb{R}^n$ một chuẩn $\lVert \cdot \rVert$. Mọi chuẩn trên $\mathbb{R}^n$ đều tương đương (@prop:nsp-norms-equivalent), nên mỗi khẳng định của chương có dùng một chuẩn đều đúng với mọi chuẩn, với những hằng số khác. N3 dùng chuẩn max, còn trong mặt phẳng thì chuẩn Euclid thường tự nhiên hơn. Tích phân của một ánh xạ liên tục $\mathbf{v} \colon [a, b] \to \mathbb{R}^n$ là vectơ các tích phân của các tọa độ của nó, và $\lVert \int_a^b \mathbf{v} \rVert \le \int_a^b \lVert \mathbf{v} \rVert$ với mỗi chuẩn, vì bất đẳng thức đúng cho các tổng Riemann và chuyển qua giới hạn.

Như trong N1 và N3, hệ tương đương với một phương trình tích phân. Cho $\mathbf{x} \colon J \to \mathbb{R}^n$ liên tục với đồ thị nằm trong $U$, và cho $t_0 \in J$. Khi đó $\mathbf{x}$ giải @eq:exu-system và @eq:exu-initial khi và chỉ khi
$$ \mathbf{x}(t) = \mathbf{x}_0 + \int_{t_0}^{t} \mathbf{f}(s, \mathbf{x}(s)) \, ds \qquad (t \in J) . $$ {#eq:exu-integral}
Đây là @lem:ode-integral-equation cho từng tọa độ. Dạng tích phân là dạng ta dùng trong các chứng minh: nó chỉ cần tính liên tục, và nó biến các ước lượng của $\mathbf{f}$ thành các ước lượng của $\mathbf{x}$.

Một phương trình cấp $n$ là một hệ có dạng @eq:exu-system, như trong Chương 2. Với con lắc $\theta'' = -\sin \theta$, các tọa độ $x_1 = \theta$ và $x_2 = \theta'$ cho
$$ x_1' = x_2 , \qquad x_2' = -\sin x_1 , $$ {#eq:exu-pendulum}
với $U = \mathbb{R} \times \mathbb{R}^2$. Vế phải không phụ thuộc vào $t$. Những hệ như vậy là ôtônôm, như trong Chương 1, và @sec:exu-flow nghiên cứu chúng.

## Các điều kiện Lipschitz

N3 đòi một điều kiện Lipschitz theo $\mathbf{x}$ trên toàn bộ dải $[a, b] \times \mathbb{R}^n$ (@eq:cmap-lipschitz), hoặc trên một hộp. Ít hệ phi tuyến thỏa điều kiện thứ nhất, và điều kiện thứ hai phụ thuộc vào hộp. Điều kiện tự nhiên là điều kiện địa phương.

::: definition def:exu-locally-lipschitz (Lipschitz địa phương)
Ánh xạ $\mathbf{f} \colon U \to \mathbb{R}^n$ là **Lipschitz địa phương** theo $\mathbf{x}$ nếu mỗi điểm của $U$ có một lân cận $V \subseteq U$ và một số $L \ge 0$ với
$$ \lVert \mathbf{f}(t, \mathbf{x}) - \mathbf{f}(t, \mathbf{y}) \rVert \le L \, \lVert \mathbf{x} - \mathbf{y} \rVert \qquad \text{với mọi } (t, \mathbf{x}), (t, \mathbf{y}) \in V . $$
:::

::: lean def:exu-locally-lipschitz
:::

Hằng số $L$ có thể thay đổi từ điểm này sang điểm khác. Hàm $f(t, x) = x^2$ trên $\mathbb{R}^2$ là Lipschitz địa phương, vì $|x^2 - y^2| = |x + y| \, |x - y| \le 2R |x - y|$ với $|x|, |y| \le R$. Nó không thỏa một điều kiện Lipschitz trên bất kỳ dải $[a, b] \times \mathbb{R}$ nào. Hàm $f(t, x) = |x|^{2/3}$ không Lipschitz địa phương: gần một điểm $(t, 0)$, thương $|x|^{2/3}/|x| = |x|^{-1/3}$ không bị chặn. @sec:exu-peano chỉ ra điều gì sai với hàm này.

Điều kiện này đúng với mọi vế phải trơn. Với một ánh xạ $\mathbf{f}$ trên $U$, ta viết $D_{\mathbf{x}}\mathbf{f}(t, \mathbf{x})$ cho ma trận $n \times n$ các đạo hàm riêng $\partial f_i/\partial x_j$ tại $(t, \mathbf{x})$.

::: proposition prop:exu-c1-lipschitz (Các trường trơn là Lipschitz địa phương)
Giả sử các đạo hàm riêng $\partial f_i / \partial x_j$ tồn tại và liên tục trên $U$. Khi đó $\mathbf{f}$ là Lipschitz địa phương theo $\mathbf{x}$.
:::

::: proof
Cho $(t_0, \mathbf{x}_0) \in U$. Vì $U$ mở nên có $a, r > 0$ sao cho tập $V = [t_0 - a, t_0 + a] \times \bar B$ nằm trong $U$, với $\bar B$ là hình cầu đóng bán kính $r$ quanh $\mathbf{x}_0$. Tập $V$ đóng và bị chặn, nên nó compact (@thm:cpt-heine-borel). Hàm $(t, \mathbf{x}) \mapsto \lVert D_{\mathbf{x}}\mathbf{f}(t, \mathbf{x}) \rVert$ liên tục, nên nó có một giá trị lớn nhất $L$ trên $V$ (@thm:mcont-extreme-value). Cố định $t$ với $|t - t_0| \le a$. Ánh xạ $\mathbf{x} \mapsto \mathbf{f}(t, \mathbf{x})$ khả vi trên một lân cận của hình cầu $\bar B$, vì các đạo hàm riêng của nó liên tục, và hình cầu là lồi. Theo @cor:chain-convex-lipschitz, áp dụng cho hình cầu mở bán kính $r$ rồi mở rộng lên bao đóng của nó nhờ tính liên tục, $\lVert \mathbf{f}(t, \mathbf{x}) - \mathbf{f}(t, \mathbf{y}) \rVert \le L \lVert \mathbf{x} - \mathbf{y} \rVert$ với $\mathbf{x}, \mathbf{y} \in \bar B$. Phần trong của $V$ là một lân cận của $(t_0, \mathbf{x}_0)$ với hằng số này.
:::

::: lean prop:exu-c1-lipschitz
:::

Con lắc @eq:exu-pendulum có $D_{\mathbf{x}}\mathbf{f} = \begin{bmatrix} 0 & 1 \\ -\cos x_1 & 0 \end{bmatrix}$, với chuẩn toán tử không vượt quá $1$ đối với chuẩn Euclid. Cận này đúng trên toàn bộ $\mathbb{R}^2$, một tập lồi, nên con lắc thỏa một điều kiện Lipschitz với $L = 1$ trên toàn mặt phẳng. Một hệ tuyến tính $\mathbf{x}' = A(t)\mathbf{x} + \mathbf{b}(t)$ với các hệ số liên tục có $D_{\mathbf{x}}\mathbf{f} = A(t)$, nên nó thỏa một điều kiện Lipschitz trên mỗi dải $[a, b] \times \mathbb{R}^n$.

Một lân cận là một đối tượng địa phương. Các chứng minh của các mục sau cần một hằng số trên những tập lớn hơn: trên hộp của định lý địa phương, và trên một tập compact mà một nghiệm có thể rời khỏi.

::: lemma lem:exu-compact-lipschitz (Một hằng số trên mỗi tập compact)
Cho $\mathbf{f}$ liên tục và Lipschitz địa phương theo $\mathbf{x}$ trên $U$, và cho $K \subseteq U$ compact. Khi đó có một số $L$ với $\lVert \mathbf{f}(t, \mathbf{x}) - \mathbf{f}(t, \mathbf{y}) \rVert \le L \lVert \mathbf{x} - \mathbf{y} \rVert$ với mọi $(t, \mathbf{x}), (t, \mathbf{y}) \in K$.
:::

::: proof
Giả sử không có số $L$ như vậy. Khi đó với mỗi $k$ có các điểm $(t_k, \mathbf{x}_k)$ và $(t_k, \mathbf{y}_k)$ của $K$ với
$$ \lVert \mathbf{f}(t_k, \mathbf{x}_k) - \mathbf{f}(t_k, \mathbf{y}_k) \rVert > k \lVert \mathbf{x}_k - \mathbf{y}_k \rVert . $$
Ánh xạ liên tục $\lVert \mathbf{f} \rVert$ có một giá trị lớn nhất $M$ trên $K$, nên vế trái không vượt quá $2M$, và $\lVert \mathbf{x}_k - \mathbf{y}_k \rVert < 2M/k$. Vì $K$ compact nên một dãy con của $(t_k, \mathbf{x}_k)$ hội tụ tới một điểm $(t^*, \mathbf{x}^*) \in K$ (@thm:cpt-sequential-equivalence). Dọc theo dãy con này, $(t_k, \mathbf{y}_k)$ hội tụ tới cùng điểm đó. Cho $V$ và $L_V$ là một lân cận và một hằng số cho $(t^*, \mathbf{x}^*)$ như trong @def:exu-locally-lipschitz. Với $k$ lớn trong dãy con, cả hai điểm nằm trong $V$, và khi đó vế trái không vượt quá $L_V \lVert \mathbf{x}_k - \mathbf{y}_k \rVert$. Điều này mâu thuẫn với bất đẳng thức khi $k > L_V$.
:::

Hai điều kiện chỉ khác nhau ở chỗ hằng số được lấy trên tập nào. Mỗi ánh xạ Lipschitz địa phương thỏa một điều kiện Lipschitz trên mỗi tập compact của $U$, và ngược lại, một điều kiện Lipschitz trên một lân cận của mỗi điểm chính là định nghĩa. Một ánh xạ như $|x|$ là Lipschitz địa phương nhưng không khả vi tại $0$, nên @prop:exu-c1-lipschitz cho một điều kiện đủ, không phải một điều kiện cần.

::: check chk:exu-ivp
1. Viết phương trình $y'' = t y - (y')^3$ thành một hệ có dạng @eq:exu-system, và tính $D_{\mathbf{x}}\mathbf{f}$.
2. Hàm $f(t, x) = t\sqrt{|x|}$ có Lipschitz địa phương theo $x$ trên $\mathbb{R}^2$ không? Trên tập $x > 0$ thì sao?
3. Tìm một hằng số Lipschitz cho $f(t, x) = \sin(tx)$ trên dải $[-2, 2] \times \mathbb{R}$.
:::

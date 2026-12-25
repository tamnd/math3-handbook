---
title: "Định lý hồi quy Poincaré"
source: content/C8-classical-mechanics/07-hamiltonian-mechanics/06-hmec-recurrence.md
source_hash: "da1ba0ae"
translator: agent
reviewed_by: ""
---

Một miền bị chặn chỉ có chỗ cho hữu hạn tập rời nhau có cùng một thể tích dương. Một ánh xạ giữ nguyên thể tích chuyển một khối lập phương tới những tập như vậy. Vậy hai trong các ảnh phải gặp nhau, và từ đó suy ra rằng có một trạng thái quay lại. Lập luận này không giải phương trình chuyển động nào.

## Định lý

Thể tích trong mục này là thể tích của các tập đo được Jordan trong $\mathbb{R}^d$ (@def:jordan-measurable). Ta viết $\Phi^k$ cho lần lặp thứ $k$ của $\Phi$. Định lý tiếp theo là **định lý hồi quy Poincaré**.

::: theorem thm:hmec-poincare-recurrence (Định lý hồi quy Poincaré)
Cho $D \subseteq \mathbb{R}^d$ mở và bị chặn. Cho $\Phi \colon D \to D$ đơn ánh và thuộc lớp $C^1$ với $\lvert \det D\Phi\rvert = 1$ trên $D$. Cho $U \subseteq D$ mở và khác rỗng.

1. Cho $V$ là thể tích của một hình hộp chứa $D$, và cho $K \subseteq U$ là một khối lập phương đóng có cạnh $a > 0$. Khi đó có $x \in K$ và $k$ với $1 \le k \le V/a^d$ và $\Phi^k(x) \in K$.
2. Có $y \in U$ và các số $k_1 < k_2 < \cdots$ với $\Phi^{k_i}(y) \to y$. Nói riêng, $\Phi^k(y) \in U$ với vô hạn $k$.
:::

::: proof
1. Theo @thm:inverse-function, $\Phi$ là một vi phôi lên một tập mở. Vậy theo @thm:change-of-variables mỗi tập $K, \Phi(K), \Phi^2(K), \dots$ là compact và đo được Jordan với thể tích $a^d$. Cho $N$ là phần nguyên của $V/a^d$. Nếu $K, \Phi(K), \dots, \Phi^N(K)$ đôi một rời nhau, thì hợp của chúng có thể tích $(N + 1)a^d > V$ theo @prop:volume-additive. Điều này không thể xảy ra, vì chúng nằm trong một hình hộp có thể tích $V$. Vậy $\Phi^i(x') = \Phi^j(x)$ với $x, x' \in K$ và $0 \le i < j \le N$ nào đó. Vì $\Phi^i$ là đơn ánh, $\Phi^{j-i}(x) = x' \in K$. Lấy $k = j - i$.
2. Cho $K_0 \subseteq U$ là một hình cầu đóng có bán kính dương và $k_0 = 0$. Giả sử ta có một hình cầu đóng $K_{i-1}$ có bán kính dương và một số $k_{i-1}$. Ánh xạ $\Phi^m$ với $m = k_{i-1} + 1$ thỏa mãn các giả thiết của định lý. Vậy phần 1, áp dụng cho một khối lập phương trong phần trong của $K_{i-1}$, cho một điểm $x$ và một bội $k_i \ge m > k_{i-1}$ của $m$, sao cho $x$ và $\Phi^{k_i}(x)$ thuộc phần trong của $K_{i-1}$. Theo tính liên tục có một hình cầu đóng $K_i$ quanh $x$, có bán kính dương không quá $1/i$, với $K_i \subseteq K_{i-1}$ và $\Phi^{k_i}(K_i) \subseteq K_{i-1}$.

    Các hình cầu $K_i$ lồng nhau và compact, nên chúng có một điểm chung $y$. Với $i \ge 2$ cả $y$ và $\Phi^{k_i}(y)$ đều nằm trong $K_{i-1}$, nên khoảng cách của chúng không quá $2/(i - 1)$. Do đó $\Phi^{k_i}(y) \to y$. Vì $y \in U$ và $U$ mở, $\Phi^{k_i}(y) \in U$ với mọi $i$ đủ lớn.
:::

::: lean thm:hmec-poincare-recurrence
:::

Vì $U$ là một tập mở bất kỳ, các điểm $y$ của phần 2 trù mật trong $D$. Định lý không nói rằng mọi điểm đều quay lại. Poincaré đã nói nhiều hơn: các điểm chỉ quay lại $U$ hữu hạn lần là ngoại lệ [@poincare1890, §8]. Phát biểu đó cần một độ đo của những tập không nhất thiết đo được Jordan, và N6 có nó.

Chứng minh chỉ dùng thể tích, cận $V$, và việc $\Phi$ liên tục và đơn ánh. Vậy nó cũng dùng được trên một xuyến hay một hình trụ, với thể tích của một miền chứa $D$ thay cho hình hộp.

::: example ex:hmec-torus (Một phép tịnh tiến của xuyến)
Trên xuyến vuông $\mathbb{R}^2/\mathbb{Z}^2$ có diện tích $1$ cho $\Phi(x, y) = (x + \sqrt2 - 1,\ y + \sqrt3 - 1)$. Một đĩa có bán kính $0.07$ có diện tích $0.0154$, và $1/0.0154$ nằm giữa $64$ và $65$. Vậy theo lập luận của phần 1, đĩa gặp một trong $64$ ảnh đầu tiên của nó. Thực ra nó gặp ảnh thứ $34$ của nó lần đầu tiên, như khung (a) của @fig:hmec-recurrence cho thấy. Với ánh xạ $\Phi(x, y) = (2x + y, x + y)$ của xuyến, một đĩa bị kéo dài ra, nhưng diện tích của nó giữ nguyên. Vậy nó cũng gặp một trong $64$ ảnh đầu tiên của nó.
:::

::: figure fig:hmec-recurrence {fig=c8-hmec-recurrence panels=2 width=1.0}
Một đĩa có bán kính $0.07$ trong xuyến vuông, trong đó các cạnh đối diện là một. (a) Các ảnh $1$ đến $34$ của nó dưới phép tịnh tiến của @ex:hmec-torus. Các ảnh $1$ đến $33$ không gặp đĩa, còn ảnh $34$ (đậm) thì gặp. (b) Các ảnh $1$ và $2$ của nó dưới $(x, y) \mapsto (2x + y, x + y)$. Mỗi ảnh có diện tích của đĩa.
:::

## Các miền năng lượng

::: corollary cor:hmec-recurrence-energy (Hồi quy ở năng lượng bị chặn)
Cho $H$ là một hàm trơn trên một tập mở $P \subseteq \mathbb{R}^{2n}$, không chứa $t$. Giả sử tập $D = \{ z \in P : H(z) < E \}$ khác rỗng và nằm trong một tập con compact của $P$. Khi đó mỗi chuyển động xuất phát trong $D$ xác định với mọi thời gian. Với mỗi $\tau > 0$ và mỗi tập mở $U \subseteq D$ khác rỗng, có một trạng thái $y \in U$ với $\Phi_{k\tau}(y) \in U$ với vô hạn $k$.
:::

::: proof
Hàm $H$ không đổi dọc theo mỗi chuyển động, nên một chuyển động xuất phát trong $D$ ở lại trong $D$. Theo @thm:exu-blowup một chuyển động kết thúc tại một thời điểm hữu hạn rời khỏi mọi tập con compact của $P$. Vậy dòng xác định trên $D$ với mọi thời gian, và $\Phi_\tau$ ánh xạ $D$ vào $D$. Nó là đơn ánh, và định thức của nó là $1$ theo @thm:hmec-liouville, vì @eq:hmec-symplectic-matrix cho $(\det X)^2 = 1$, và $\det X$ liên tục theo thời gian và bằng $1$ lúc xuất phát. Bây giờ áp dụng @thm:hmec-poincare-recurrence.
:::

::: lean cor:hmec-recurrence-energy
:::

Cả hai giả thiết đều quan trọng. Với điểm tự do $H = \frac12p^2$ trên đường thẳng, các tập $\{H < E\}$ không bị chặn, và một trạng thái có $p > 0$ không bao giờ quay lại. Với con lắc tắt dần, thể tích co lại, và một tập mở nhỏ ở xa các trạng thái nghỉ có thể ra đi vĩnh viễn.

## Một chất khí trong hộp

Đặt $100$ phân tử vào nửa trái của một chiếc hộp, rồi bỏ vách ngăn ở giữa đi. Chất khí lấp đầy hộp. Ta không thấy nó quay về. Nhưng các phân tử lập thành một hệ Hamilton. Giả sử các thành hộp được mô tả bằng một thế năng trơn tăng không bị chặn ở gần thành, và các lực giữa các phân tử có một thế năng trơn và bị chặn dưới. Khi đó các vị trí ứng với một năng lượng cho trước cách các thành một khoảng bị chặn dưới, và các động lượng bị chặn. Vậy hệ quả áp dụng được: gần mỗi trạng thái có mọi phân tử ở bên trái, có một trạng thái quay lại gần chính nó vô hạn lần.

Không có mâu thuẫn nào, vì định lý không cho một thời gian hữu ích nào. Cận $V/a^d$ của nó là số khối lập phương nhỏ trong một không gian có $600$ chiều. Một mô hình cho thấy cỡ của những số như vậy. Giả sử cứ mỗi giây một lần, mỗi phân tử ở bên trái với xác suất $\frac12$, độc lập với các phân tử khác. Khi đó trung bình cứ $2^{100} \approx 1.27 \times 10^{30}$ giây, hay khoảng $4 \times 10^{22}$ năm, mới có một lần tất cả ở bên trái. Con số này thuộc về mô hình tung đồng xu. Định lý không cho nó.

::: check chk:hmec-recurrence
1. Định lý hồi quy có áp dụng được cho phép tịnh tiến $x \mapsto x + 1$ của đường thẳng không? Giả thiết nào không thỏa mãn?
2. Ánh xạ $\Phi(x) = x/2$ đưa khoảng $(-1, 1)$ vào chính nó và là đơn ánh. Chứng tỏ rằng không điểm nào của $U = (\frac12, 1)$ quay lại $U$. Giả thiết nào không thỏa mãn?
3. Trong phần 1, cho $D$ nằm trong một hình vuông đơn vị của mặt phẳng và cho $K$ có cạnh $0.1$. Số $k$ đầu tiên có thể lớn đến đâu?
:::

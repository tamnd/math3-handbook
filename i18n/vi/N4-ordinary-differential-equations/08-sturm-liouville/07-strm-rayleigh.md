---
title: "Thương Rayleigh"
source: content/N4-ordinary-differential-equations/08-sturm-liouville/07-strm-rayleigh.md
source_hash: "05805493"
translator: agent
reviewed_by: ""
---

Với một ma trận đối xứng, trị riêng nhỏ nhất là giá trị nhỏ nhất của thương Rayleigh, theo @thm:rayleigh. Rayleigh đã dùng cùng ý tưởng đó cho các sợi dây và các tấm trong cuốn sách về âm thanh của ông. Một phỏng đoán về hình dạng của mode thấp nhất cho một chặn trên của tần số của nó, và một phỏng đoán tốt cho một chặn tốt. Mục này chứng minh nguyên lý đó cho các bài toán Sturm-Liouville và dùng nó để so sánh các bài toán với các hệ số khác nhau.

## Thương

Với các điều kiện Dirichlet $y(a) = y(b) = 0$, ta gọi một hàm là chấp nhận được khi nó liên tục trên $[a, b]$, thuộc lớp $C^1$ từng khúc, khác $0$, và triệt tiêu tại $a$ và $b$. Thương Rayleigh của nó là
$$ R[y] = \frac{\displaystyle \int_a^b \big( p \, y'^2 + q \, y^2 \big) \, dt}{\displaystyle \int_a^b w \, y^2 \, dt} . $$ {#eq:strm-rayleigh}
Với một hàm riêng $\varphi$ ứng với trị riêng $\lambda$, tích phân từng phần cho $\int (p \varphi'^2 + q \varphi^2) \, dt = \int \varphi \, L \varphi \, dt = \lambda \int w \varphi^2 \, dt$, vì số hạng biên $p \varphi' \varphi$ triệt tiêu tại cả hai đầu mút. Vậy $R[\varphi] = \lambda$. Tử số là năng lượng của sợi dây có hình dạng $y$, và mẫu số là động năng của nó trong mode đó, sai khác thừa số $\omega^2$. Một hàm $y$ chấp nhận được không nhất thiết có đạo hàm cấp hai: hàm lều của @fig:strm-expansion là chấp nhận được.

::: theorem thm:strm-rayleigh (Nguyên lý Rayleigh)
Xét một bài toán Sturm-Liouville chính quy.

1. Với các điều kiện Dirichlet, $R[y] \ge \lambda_1$ với mọi $y$ chấp nhận được, và dấu bằng xảy ra đúng với các bội của hàm riêng thứ nhất $\varphi_1$.
2. Với các điều kiện @eq:strm-conditions bất kỳ, cho $y \ne 0$ thuộc lớp $C^2$, thỏa các điều kiện, và thỏa $\langle y, \varphi_j \rangle_w = 0$ với $j < k$. Khi đó $\int_a^b y \, L y \, dt \ge \lambda_k \| y \|_w^2$, và dấu bằng xảy ra đúng với các bội của $\varphi_k$.
:::

::: proof
Phần 1. Theo @thm:strm-oscillation, $\varphi_1$ không có không điểm nào trong $(a, b)$, và ta có thể lấy $\varphi_1 > 0$ ở đó. Các không điểm của nó tại $a$ và $b$ là đơn, nên với một $y$ chấp nhận được, thương $v = y / \varphi_1$ bị chặn gần các đầu mút, và nó liên tục và thuộc lớp $C^1$ từng khúc trên $(a, b)$. Với $y = \varphi_1 v$ ta có $p y'^2 = p \varphi_1'^2 v^2 + 2 p \varphi_1 \varphi_1' v v' + p \varphi_1^2 v'^2$, và phương trình $(p \varphi_1')' = (q - \lambda_1 w) \varphi_1$ cho
$$ \big( p \varphi_1 \varphi_1' v^2 \big)' = (q - \lambda_1 w) \, y^2 + p \varphi_1'^2 v^2 + 2 p \varphi_1 \varphi_1' v v' . $$
Gộp lại,
$$ p y'^2 + q y^2 = \lambda_1 w y^2 + p \varphi_1^2 v'^2 + \big( p \varphi_1 \varphi_1' v^2 \big)' . $$
Lấy tích phân trên $[a + \delta, b - \delta]$. Số hạng cuối cho các giá trị tại hai đầu mút, và chúng dần tới $0$ khi $\delta \to 0$, vì $\varphi_1 \to 0$ ở đó trong khi $v$ và $\varphi_1'$ vẫn bị chặn. Tại các điểm gãy của $y$, hàm $v$ liên tục, nên các đóng góp của các khúc triệt tiêu lẫn nhau. Do đó
$$ \int_a^b \big( p y'^2 + q y^2 \big) \, dt = \lambda_1 \int_a^b w y^2 \, dt + \int_a^b p \, \varphi_1^2 \, v'^2 \, dt \ge \lambda_1 \int_a^b w y^2 \, dt , $$
và dấu bằng xảy ra đúng khi $v' = 0$ trên mỗi khúc, tức là khi $y$ là một bội của $\varphi_1$.

Phần 2. Đặt $c_j = \langle y, \varphi_j \rangle_w$, và đặt $d_j = \langle L y / w, \varphi_j \rangle_w = \int \varphi_j \, L y \, dt$. Theo @prop:strm-lagrange, $d_j = \int y \, L \varphi_j \, dt = \lambda_j c_j$. Đẳng thức Parseval của @thm:strm-expansion, áp dụng cho $y + L y / w$ và $y - L y / w$ rồi trừ cho nhau, cho
$$ \int_a^b y \, L y \, dt = \langle y, L y / w \rangle_w = \sum_j c_j d_j = \sum_{j \ge k} \lambda_j c_j^2 \ge \lambda_k \sum_{j \ge k} c_j^2 = \lambda_k \| y \|_w^2 . $$
Dấu bằng xảy ra đúng khi $c_j = 0$ với mọi $j$ có $\lambda_j > \lambda_k$, tức là khi $y = c_k \varphi_k$.
:::

Với các điều kiện khác điều kiện Dirichlet, số hạng biên của tích phân từng phần không triệt tiêu. Với $p(a) y'(a) = \cot\alpha \, y(a)$ và $p(b) y'(b) = \cot\beta \, y(b)$, nó cho
$$ \int_a^b y \, L y \, dt = \int_a^b \big( p y'^2 + q y^2 \big) \, dt + \cot\alpha \, y(a)^2 - \cot\beta \, y(b)^2 , $$
trong đó một số hạng được bỏ đi khi $\alpha = 0$ hoặc $\beta = \pi$. Các điều kiện Neumann hoàn toàn không cho số hạng biên nào. Phần 2 của định lý được phát biểu với vế trái này, nên với các điều kiện như vậy, tử số của thương chứa hai số hạng biên.

## Chặn trên từ các hàm thử

Phần 1 biến mỗi hàm chấp nhận được thành một chặn trên của $\lambda_1$. Với sợi dây của @ex:strm-euler, với $\lambda_1 = 20.7923$, hình dạng $\sin \pi t$ của sợi dây đồng chất cho $R[\sin \pi t] = 21.2242$, và parabol $t (1 - t)$ cho
$$ R[t (1 - t)] = \frac{\int_0^1 (1 - 2t)^2 \, dt}{\int_0^1 t^2 (1 - t)^2 (1 + t)^{-2} \, dt} = \frac{1/3}{0.015567} = 21.4126 . $$
Mật độ lớn hơn ở đầu bên trái, nên mode thấp nhất đạt cực đại ở bên trái điểm giữa, tại $t = 0.45$. @fig:strm-rayleigh cho thấy thương của họ hàm $y_c = t (1 - t)(1 + c t)$, một họ có thể dịch chuyển điểm cực đại của nó. Giá trị nhỏ nhất của thương là $20.976$ tại $c = -0.35$, sai khác $\lambda_1$ không quá $0.9$ phần trăm. Sai số của trị riêng nhỏ hơn nhiều so với sai số của hình dạng. Gần $\varphi_1$, thương chỉ thay đổi theo bình phương của sự thay đổi của hàm, như với một ma trận đối xứng.

::: figure fig:strm-rayleigh {fig=n4-strm-rayleigh width=1.0}
Thương Rayleigh $R[y_c]$ của $y_c = t(1 - t)(1 + ct)$ cho sợi dây $-y'' = \lambda y / (1 + t)^2$ với $y(0) = y(1) = 0$, với $-0.84 \le c \le 0.66$ (nét liền), và trị riêng thứ nhất $\lambda_1 = 20.792$ (nét đứt). Mọi giá trị đều nằm trên $\lambda_1$. Giá trị nhỏ nhất $20.976$ tại $c = -0.35$ cao hơn nó chưa tới $1$ phần trăm, và $R[y_0] = 21.413$.
:::

Một chặn dưới cần một lập luận khác. Ở đây $w \le 1$, nên $R[y] \ge \int y'^2 / \int y^2 \ge \pi^2$ với mọi $y$ chấp nhận được, theo phần 1 áp dụng cho sợi dây đồng chất $-y'' = \lambda y$ trên $[0, 1]$. Vậy $9.87 \le \lambda_1 \le 20.98$. Cũng vậy, $w \ge \frac14$ cho $\lambda_1 \le 4 \pi^2$.

## So sánh các trị riêng

Các chặn của đoạn vừa rồi là một trường hợp của một quy tắc tổng quát. Nếu các hệ số của hai bài toán với các điều kiện Dirichlet trên $[a, b]$ thỏa $p \le \tilde p$, $q \le \tilde q$ và $w \ge \tilde w$, thì $R[y] \le \tilde R[y]$ với mỗi $y$ chấp nhận được, và phần 1 cho $\lambda_1 \le \tilde\lambda_1$. Vậy một sợi dây cứng hơn, một lực hồi phục mạnh hơn hay một sợi dây nhẹ hơn có âm cơ bản cao hơn. Quy tắc đúng với mọi trị riêng, theo nguyên lý min-max của Courant [@courant1920]:
$$ \lambda_k = \min_{E} \ \max \big\{ R[y] : y \in E , \ y \ne 0 \big\} , $$ {#eq:strm-minmax}
trong đó $E$ chạy trên các không gian con có số chiều $k$ của không gian các hàm liên tục, thuộc lớp $C^1$ từng khúc, triệt tiêu tại $a$ và $b$. Đây là dạng cho toán tử của @exr:sym-courant-fischer, và nó không cần biết gì về các hàm riêng. Với nó, $\lambda_k \le \tilde\lambda_k$ với mọi $k$, và các chặn $k^2 \pi^2 \le \lambda_k \le 4 k^2 \pi^2$ cho sợi dây của @ex:strm-euler suy ra từ $\frac14 \le w \le 1$. N7 chứng minh @eq:strm-minmax cho các toán tử tự liên hợp có nghịch đảo compact, và N9 dùng nó cho các trị riêng của toán tử Laplace.

::: check chk:strm-rayleigh
1. Tính $R[\sin \pi t]$ cho $-y'' = \lambda y$ trên $[0, 1]$ với các điều kiện Dirichlet.
2. Tại sao hàm lều $\min(t, 1 - t)$ là chấp nhận được, và thương Rayleigh của nó cho $-y'' = \lambda y$ bằng bao nhiêu?
3. Một sợi dây có mật độ $1 \le w \le 2$ trên $[0, 1]$. Hãy đưa ra các chặn cho $\lambda_1$.
:::

---
title: "Định lý Gauss-Bonnet cho mọi mêtric"
source: content/G8-riemannian-geometry/04-curvature/09-rcur-gauss-bonnet.md
source_hash: "60cfa710"
translator: agent
reviewed_by: ""
---

Cho $M$ là một mặt compact với một mêtric Riemann, liên thông hay không. Gọi $dA$ là độ đo diện tích của nó và $\chi(M) = V - E + F$, tính từ một phép tam giác phân trơn (@thm:pou-triangulation). G4 phát biểu sự tồn tại của các phép tam giác phân mà không chứng minh. G3 đã chứng minh $\int K \, dA = 2\pi \chi$ với các mặt trong $\mathbb{R}^3$. Chứng minh ở đây dùng một trường vectơ, và trường này chỉ liên tục. Chỉ số của một không điểm cô lập là số vòng quấn của @def:ggb-index.

## Các chỉ số của một trường

::: lemma lem:rcur-index-sum (Tích phân của $K$ và các chỉ số)
Cho $M$ có định hướng, và cho $X$ là một trường vectơ liên tục trên $M$ có các không điểm $p_1, \dots, p_k$ đều cô lập. Khi đó
$$ \int_M K \, dA = 2\pi \sum_{j} \operatorname{ind}_{p_j}(X) . $$ {#eq:rcur-index-sum}
:::

::: proof
Cho $D_1, \dots, D_k$ là các đĩa đóng rời nhau quanh các không điểm trong các bản đồ dương, và gọi $M'$ là $M$ bỏ đi phần trong của chúng. Trên tập compact $M'$, ta có $|X| \ge c > 0$. Nhờ một phân hoạch đơn vị, có một trường trơn $Y$ với $|Y - X| < c$ trên $M'$. Vậy $Y \ne 0$ trên $M'$, và đoạn thẳng từ $X$ đến $Y$ không bao giờ gặp $0$. Do đó $X$ và $Y$ có cùng số vòng quấn dọc theo $\partial D_j$, và số đó là $\operatorname{ind}_{p_j}(X)$.

Trên $M'$, đặt $e_1 = Y/|Y|$, và chọn $e_2$ sao cho $(e_1, e_2)$ là một khung trực chuẩn dương. Đặt $\alpha = \omega^2_1$, nên $\nabla e_1 = \alpha \, e_2$. Theo @thm:rcur-cartan-second, $d\alpha = \Omega^2_1 = -K \, dA$. Định lý Stokes cho
$$ \int_{M'} K \, dA = -\int_{\partial M'} \alpha = \sum_j \int_{\partial D_j} \alpha , $$ {#eq:rcur-outside}
trong đó $\partial D_j$ được định hướng như biên của $D_j$.

Trên một lân cận của $D_j$, cho $(f_1, f_2)$ là khung trực chuẩn dương mà quá trình Gram-Schmidt tạo ra từ khung của bản đồ. Đặt $\beta = \langle \nabla f_1, f_2 \rangle$. Dọc theo $\partial D_j$, viết $e_1 = \cos\psi \, f_1 + \sin\psi \, f_2$. Khi đó $\nabla e_1 = (d\psi + \beta) e_2$, nên $\alpha = \beta + d\psi$. Sau một vòng, $\psi$ tăng thêm $2\pi \operatorname{ind}_{p_j}(X)$. Chỉ số được định nghĩa bằng khung của bản đồ, nhưng quá trình này biến dạng khung đó thành $(f_1, f_2)$ qua các khung. Hơn nữa, $\int_{\partial D_j} \beta = \int_{D_j} d\beta = -\int_{D_j} K \, dA$. Vậy vế phải của @eq:rcur-outside là $\sum_j \big( 2\pi \operatorname{ind}_{p_j}(X) - \int_{D_j} K \, dA \big)$. Chuyển các tích phân trên $D_j$ sang vế trái.
:::

Vế trái không chứa $X$, và vế phải không chứa mêtric. Vậy một trường tốt cho giá trị với mọi mêtric.

## Một trường trên một phép tam giác phân

::: lemma lem:rcur-triangulation-field (Một trường với $V + E + F$ không điểm)
Cho $M$ là một mặt compact có định hướng với một phép tam giác phân trơn. Trên $M$ có một trường vectơ liên tục với các không điểm đúng là các đỉnh, các trung điểm của cạnh và các tâm của tam giác. Các chỉ số tương ứng là $1$, $-1$ và $1$.
:::

::: proof
Cho $\lambda_0, \lambda_1, \lambda_2$ là các tọa độ trọng tâm trên một tam giác $T$, và lấy trường
$$ \lambda_i' = \lambda_i \, (s - \lambda_i) , \qquad s = \lambda_0^2 + \lambda_1^2 + \lambda_2^2 . $$ {#eq:rcur-replicator}
Vì $\lambda_0 + \lambda_1 + \lambda_2 = 1$ nên ba vế phải có tổng bằng $0$. Trên cạnh $\lambda_0 = 0$, ta có $\lambda_0' = 0$. Vậy ở đó trường tiếp xúc với cạnh, và nó chỉ phụ thuộc vào $\lambda_1$ và $\lambda_2$. Phép tam giác phân là một phép nhúng trơn $h_T$ trên mỗi tam giác đóng, và hai tam giác cho cùng một ánh xạ trên một cạnh chung. Vậy các trường $dh_T(\lambda')$ trùng nhau trên các cạnh chung và tạo thành một trường liên tục $X$ trên $M$. Tại một không điểm, mỗi $\lambda_i$ là $0$ hoặc $s$. Vậy mọi $\lambda_i \ne 0$ bằng nhau, và các không điểm là các điểm trong bổ đề.

Bây giờ lấy một bản đồ dương quanh một không điểm, với không điểm ở $0$, và viết $o$ cho một số hạng $r(x)$ với $r(x)/|x| \to 0$.

*Một đỉnh.* Cho đỉnh đó là $\lambda_0 = 1$. Gần nó, $\lambda_i' = \lambda_i + o$ với $i = 1, 2$. Với $x = h_T(\lambda)$, ta được $X = x + o$ trên mỗi tam giác tại đỉnh này. Vậy $X$ quay như trường $x$, và chỉ số là $1$.

*Một tâm.* Với $\lambda_i = \frac{1}{3} + \epsilon_i$, ta có $\sum_i \epsilon_i = 0$, $s = \frac{1}{3} + o$ và $\epsilon_i' = -\frac{1}{3} \epsilon_i + o$. Vậy $X = -\frac{1}{3} x + o$, và chỉ số cũng là $1$.

*Một trung điểm.* Đặt $t = \lambda_0$ và $q = \frac{1}{2} (\lambda_1 - \lambda_2)$. Khi đó $s = \frac{1}{2} - t + o$, và
$$ t' = \tfrac{1}{2} t + o , \qquad q' = -\tfrac{1}{2} q + o . $$ {#eq:rcur-saddle}
Chọn bản đồ sao cho cạnh có hướng $(1, 0)$ tại $0$, với $x = q \, (1, 0) + t \, (a_\pm, b_\pm) + o$ trên hai tam giác. Chúng nằm ở hai phía của cạnh, nên ta có thể lấy $b_+ > 0 > b_-$. Khi đó
$$ X = \big( {-\tfrac{1}{2}} x_1 + a_\pm t , \; \tfrac{1}{2} x_2 \big) + o , \qquad t = x_2 / b_\pm + o . $$
Thay $a_\pm$ bằng $\tau a_\pm$ và cho $\tau$ đi từ $1$ đến $0$. Phần chính chỉ triệt tiêu tại $x = 0$ với mỗi $\tau$. Vậy $X$ có chỉ số của $(-x_1, x_2)$, tức là $-1$.
:::

::: theorem thm:rcur-gauss-bonnet (Định lý Gauss-Bonnet cho một mêtric Riemann)
Với mỗi mêtric Riemann trên một mặt compact $M$,
$$ \int_M K \, dA = 2\pi \chi(M) . $$ {#eq:rcur-gauss-bonnet}
:::

::: proof
Nếu $M$ có một định hướng, hãy dùng cả hai bổ đề: tổng của các chỉ số là $V - E + F$. Nếu không, cho $\pi \colon \tilde{M} \to M$ là phủ kép định hướng (@prop:stk-double-cover) với mêtric $\pi^* g$. Nó compact và có định hướng, và $\pi$ là một phép đẳng cự địa phương hai-đối-một. Vậy $\int_{\tilde{M}} K \, dA = 2 \int_M K \, dA$. Mỗi tam giác, mỗi cạnh và mỗi đỉnh của $M$ có đúng hai nâng, nên $\chi(\tilde{M}) = 2 \chi(M)$.
:::

Vậy $V - E + F$ là như nhau với mọi phép tam giác phân, và $\int K \, dA$ là như nhau với mọi mêtric. Một mặt với $K > 0$ khắp nơi có $\chi > 0$. Một mêtric trên một mặt xuyến có $K = 0$ khắp nơi, hoặc $K$ nhận cả hai dấu.

## Một mặt xuyến không đặt vừa trong không gian

::: example ex:rcur-torus (Một mặt xuyến không phải là một mặt trong $\mathbb{R}^3$)
Trên mặt xuyến $\mathbb{R}^2 / (2\pi \mathbb{Z})^2$, cho $g = e^{2u} (dx^2 + dy^2)$ với $u = \frac{1}{4} \cos x \cos y$. Theo @prop:rcur-conformal, $K \, dA = -\Delta u \, dx \, dy = \frac{1}{2} \cos x \cos y \, dx \, dy$, với toán tử Laplace của mêtric phẳng. Tích phân của $|\cos|$ trên một chu kỳ là $4$, nên tích phân của $|K|$ là $8$. Các phần với $K > 0$ và $K < 0$ cho $+4$ và $-4$ (@fig:rcur-gauss-bonnet).

Một mặt compact liên thông trong $\mathbb{R}^3$ có một vectơ pháp tuyến đơn vị hướng ra ngoài (@thm:stk-jordan-brouwer), và $\int K \, dA \ge 4\pi = 12.566$ trên phần có $K > 0$ của nó. Thật vậy, với một vectơ đơn vị $v$, cho $\langle x, v \rangle$ lớn nhất tại $x$. Các điểm $x + sv$ với $s > 0$ nằm ở ngoài, nên $v$ là vectơ pháp tuyến hướng ra ngoài tại $x$, và ở đó $K \ge 0$. Vậy các vectơ pháp tuyến tại các điểm có $K \ge 0$ lấp đầy $S^2$. Tích phân của $K$ ít nhất bằng diện tích của ảnh qua ánh xạ pháp tuyến, và các điểm có $K = 0$ cho diện tích $0$ theo @thm:pou-sard. Vậy mặt xuyến của ta không đẳng cự với bất kỳ mặt trơn nào trong $\mathbb{R}^3$.
:::

::: figure fig:rcur-gauss-bonnet {fig=g8-rcur-gauss-bonnet width=1.0}
Mặt xuyến của @ex:rcur-torus. (a) Độ cong $K$ trên hình vuông cạnh $2\pi$, dương ở các phần đậm và âm ở các phần nhạt. (b) Tích phân của $K$ trên phần có $K > 0$, trên phần có $K < 0$, và tổng $0$. Đường nét đứt là $4\pi$, giá trị nhỏ nhất của tích phân thứ nhất với một mặt compact trơn trong $\mathbb{R}^3$.
:::

::: algorithm alg:rcur-gauss-bonnet (Tích phân của $K$)
Đầu vào: một mêtric $g$ trên một hình chữ nhật của một bản đồ, và một số $n$.

1. Lấy tâm của $n^2$ ô của một lưới trên hình chữ nhật.
2. Tại mỗi điểm, tính $K \sqrt{\det g} = R_{1221} / \sqrt{\det g}$ bằng @alg:rcur-riemann.
3. Trả về tổng của các số này nhân với diện tích của một ô.
:::

Đây là hàm `Total` của gói chương trình. Một mặt cầu cần hai đĩa, mỗi đĩa từ một bản đồ chiếu nổi, với tọa độ cực trong mỗi đĩa (`TotalDisc`). Với mười mêtric trên mặt xuyến, tổng bằng $0$ với sai số đến $4 \cdot 10^{-16}$. Với mười mêtric trên mặt cầu, tổng là $12.566371$, tức là $4\pi$.

::: check chk:rcur-gauss-bonnet
1. Tìm $\int K \, dA$ với mỗi mêtric trên $\mathbb{R}P^2$.
2. Theo định lý này, những mặt compact liên thông nào có thể có một mêtric với $K < 0$ khắp nơi?
3. Kiểm tra @lem:rcur-triangulation-field trên mặt của một tứ diện: có bao nhiêu không điểm với mỗi chỉ số?
:::

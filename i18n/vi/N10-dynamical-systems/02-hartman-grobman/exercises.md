---
title: Bài tập
source: content/N10-dynamical-systems/02-hartman-grobman/exercises.md
source_hash: "3ff5002e"
translator: agent
reviewed_by: ""
---

::: exercise exr:hgr-which-hyperbolic {level=1}
Ma trận nào trong các ma trận sau là hyperbolic? Với mỗi ma trận hyperbolic, hãy cho $E^s$ và $E^u$.
$$ \begin{pmatrix} 2 & 0 \\ 0 & \frac13 \end{pmatrix}, \quad \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}, \quad \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}, \quad \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}, \quad \begin{pmatrix} 0.6 & -0.8 \\ 0.8 & 0.6 \end{pmatrix} . $$
:::

::: exercise exr:hgr-three-by-three {level=1}
Tìm không gian con ổn định và không gian con không ổn định của
$$ A = \begin{pmatrix} 3 & 1 & 0 \\ 0 & 3 & 0 \\ 0 & 0 & \frac12 \end{pmatrix} , $$
và mô tả quỹ đạo $A^k x$ của $x = (1, 1, 1)$ khi $k \to \infty$ và khi $k \to -\infty$.
:::

::: exercise exr:hgr-time-one-eigenvalues {level=1}
Cho $B$ là một ma trận thực $2 \times 2$. Hãy biểu diễn các trị riêng của $e^B$ qua các trị riêng của $B$. Chứng minh rằng $e^B$ là hyperbolic khi và chỉ khi $B$ không có trị riêng nào trên trục ảo. Tìm một ma trận $B$ có các trị riêng nằm ngoài trục ảo sao cho $e^B$ có một cặp trị riêng phức.
:::

::: exercise exr:hgr-henon-fixed {level=1}
Cho $H(x, y) = (1 - a x^2 + y, \, 0.3 x)$ với $a = 0.3$. Tìm chính xác hai điểm bất động của $H$, tính các trị riêng của $DH$ tại mỗi điểm, và quyết định mỗi điểm là điểm hút, điểm đẩy hay điểm yên ngựa. Với những $a$ nào thì $H$ có ít nhất một điểm bất động?
:::

::: exercise exr:hgr-classify {level=2}
Cho $\lambda, \mu$ là các số thực với $|\lambda|, |\mu| \notin \{ 0, 1 \}$. Chứng minh rằng các ánh xạ $x \mapsto \lambda x$ và $x \mapsto \mu x$ của $\mathbb{R}$ liên hợp tô pô khi và chỉ khi $\lambda$ và $\mu$ cùng dấu và hoặc cả hai $|\lambda|, |\mu| < 1$ hoặc cả hai $|\lambda|, |\mu| > 1$. (Gợi ý: thử $h(x) = \operatorname{sign}(x) |x|^\alpha$, và lưu ý rằng một phép đồng phôi của $\mathbb{R}$ là đơn điệu.)
:::

::: exercise exr:hgr-adapted-two {level=2}
Cho $A$ là ma trận có các hàng $(0, 1)$ và $(-\frac12, 1)$.

1. Chứng minh rằng $A$ là co, và chuẩn toán tử Euclid của nó lớn hơn $1$.
2. Chứng minh rằng $\lVert (x, y) \rVert = \sqrt{x^2 + (2y - x)^2}$ thỏa $\lVert A z \rVert = \lVert z \rVert / \sqrt 2$ với mọi $z$.
3. Giải thích chuẩn này đến từ đâu, dùng phần thực và phần ảo của một vectơ riêng.
:::

::: exercise exr:hgr-planar-conjugacy {level=2}
Chứng minh rằng các ánh xạ tuyến tính $\operatorname{diag}(\frac12, 2)$ và $\operatorname{diag}(\frac13, 5)$ của mặt phẳng liên hợp tô pô, với một phép liên hợp có dạng $h(x, y) = (h_1(x), h_2(y))$. $h$ hoặc $h^{-1}$ có khả vi tại $0$ không?
:::

::: exercise exr:hgr-power-conjugacy {level=2}
Tìm một phép đồng phôi $h$ của $\mathbb{R}$ với $h(x/2) = h(x)/3$. Chứng minh rằng $h$ khả vi tại $0$ còn $h^{-1}$ thì không. Một phép đồng phôi $k$ với $k(x/2) = k(x)/3$ có thể khả vi tại $0$ với $k'(0) \ne 0$ không?
:::

::: exercise exr:hgr-koenigs-second {level=2}
Cho $f(x) = \lambda x + x^2$ với $0 < |\lambda| < 1$. Tìm các hệ số $a$ và $b$ của hàm Koenigs $\varphi(x) = x + a x^2 + b x^3 + O(x^4)$. Kiểm tra rằng $\lambda = \frac12$ cho các giá trị $4$ và $\frac{32}{3}$ của @sec:hgr-koenigs.
:::

::: exercise exr:hgr-cycle-multipliers {level=2}
Trong tọa độ cực, cho $r' = r(1 - r^2)$, $\theta' = 1$.

1. Chứng minh rằng đường tròn đơn vị là một quỹ đạo tuần hoàn, và tìm các nhân tử Floquet của nó từ ánh xạ Poincaré trên mặt cắt $\theta = 0$.
2. Kiểm tra câu trả lời với @eq:pbt-multiplier, bằng cách tính độ phân kỳ của trường vectơ trên đường tròn.
3. Thêm phương trình $z' = c z$ trong tọa độ trụ. Với những $c$ nào thì chu trình trong $\mathbb{R}^3$ là hyperbolic, và khi nào nó là một chu trình yên ngựa?
:::

::: exercise exr:hgr-saddle-unstable {level=2}
Cho $p$ là một điểm bất động hyperbolic của một ánh xạ $C^1$ của $\mathbb{R}^n$ với $E^u \ne \{ 0 \}$. Dùng @thm:hgr-hartman-grobman, chứng minh rằng $p$ không ổn định: có một lân cận $N$ của $p$ sao cho mọi lân cận của $p$ đều chứa một điểm có quỹ đạo thuận rời khỏi $N$.
:::

::: exercise exr:hgr-adapted-necessary {level=3}
1. Chứng minh rằng nếu một chuẩn thỏa $\lVert A x \rVert \le \lambda \lVert x \rVert$ với mọi $x$, thì mọi trị riêng của $A$ có môđun không quá $\lambda$.
2. Suy ra rằng điều kiện $\max(\rho_s, \rho_u) < \lambda$ trong @thm:hgr-adapted-norm nói chung không thể làm yếu thành $\max(\rho_s, \rho_u) \le \lambda$, bằng một ví dụ với một khối Jordan.
3. Chứng minh rằng điều kiện có thể làm yếu khi $A$ chéo hóa được trên $\mathbb{C}$.
:::

::: exercise exr:hgr-continuous-dependence {level=3}
Trong bối cảnh của @lem:hgr-unique với $F = 0$, cho $u_G$ là nghiệm ứng với nhiễu $G$, sao cho $k = I + u_G$ thỏa $k \circ A = (A + G) \circ k$. Chứng minh rằng $\lVert u_G - u_{G'} \rVert_\infty \le C \lVert G - G' \rVert_\infty$ với hai nhiễu $G$ và $G'$ có hằng số Lipschitz $\delta$, với $C = 1/(1 - \lambda - \delta)$. (Gợi ý: $u_G$ là điểm bất động của một ánh xạ co phụ thuộc vào $G$.)
:::

::: exercise exr:hgr-resonant-family {level=3}
Cho $\lambda > 1$ và $f(x, y) = (\lambda x, \, \lambda^2 y + x^2)$.

1. Chứng minh rằng không có vi phôi $C^2$ nào gần $0$ liên hợp $f$ với $\operatorname{diag}(\lambda, \lambda^2)$.
2. Tìm một phép liên hợp $C^1$ có dạng $h(x, y) = (x, y + c x^2 \log|x|)$.
3. Chứng minh rằng $f(x, y) = (\lambda x, \, \mu y + x^2)$ với $\mu \ne \lambda^2$ liên hợp với phần tuyến tính của nó bởi một ánh xạ đa thức.
:::

::: exercise exr:hgr-koenigs-repelling {level=3}
Cho $f$ là một ánh xạ $C^2$ gần $0$ trong $\mathbb{R}$ với $f(0) = 0$ và $f'(0) = \lambda$, $|\lambda| > 1$. Chứng minh rằng $f$ có một nghịch đảo $C^2$ là $g$ gần $0$, và $\varphi(x) = \lim_{n \to \infty} \lambda^n g^n(x)$ là một vi phôi $C^1$ gần $0$ với $\varphi \circ f = \lambda \varphi$. Tính $\varphi$ tới bậc hai cho $f(x) = 2x + x^2$.
:::

::: exercise exr:hgr-compute-grid {level=2 compute=true}
Lấy điểm yên ngựa $f(x, y) = (x/2, 3y) + 0.2 \, \chi(\lVert z \rVert_2) (y^2, x^2)$ của @fig:hgr-conjugacy-grid, với hàm cắt $\chi$ của @prop:hgr-cutoff.

1. Tính $h(z)$ bằng @alg:hgr-conjugacy, với gói `linearize` hoặc chương trình của riêng bạn, trên lưới các điểm $(0.15 i, 0.15 j)$ với $-10 \le i, j \le 10$, và in ra sai số lớn nhất của $h(f(z)) = A h(z)$ với $n = 5$, $10$ và $15$ số hạng.
2. Các tốc độ $|\lambda_u|^{-n} = 3^{-n}$ và $|\lambda_s|^n = 2^{-n}$ chặn phần đuôi của hai chuỗi. Vì sao sai số trên lưới này giảm nhanh hơn, và chạm mức sai số làm tròn tại một $n$ hữu hạn?
3. Thay $0.2$ bằng $2$. Phương pháp có còn hoạt động không? Hãy ước lượng hằng số Lipschitz của $F$ trong cả hai trường hợp, và so sánh nó với chặn $1 - \lambda = \frac12$ mà chứng minh của @lem:hgr-unique cần.
:::

::: exercise exr:hgr-lean {level=2 lean=true}
Cho $A$ là ma trận đường chéo với các phần tử $2$ và $\frac12$, dưới dạng một `Matrix (Fin 2) (Fin 2) ℝ`. Hãy chứng minh trong Lean rằng $\det A = 1$ và $\operatorname{tr} A = \frac52$, dùng `Matrix.det_fin_two_of` và `norm_num`. Suy ra bằng tay rằng các trị riêng của $A$ là $2$ và $\frac12$, các nghiệm của $\mu^2 - \frac52 \mu + 1$.
:::

::: exercise exr:hgr-hartman {level=4 source=hartman1960}
Bài báo của Hartman [@hartman1960] chứng minh định lý cho ánh xạ trước và suy ra phiên bản cho dòng.

1. Đọc phát biểu bổ đề của ông. Ông giả thiết gì về nhiễu của ánh xạ tuyến tính, và giả thiết đó so với @lem:hgr-unique thế nào?
2. So sánh cách ông dựng phép liên hợp với ánh xạ co của @eq:hgr-operator. Mỗi lập luận dùng việc nhiễu có hằng số Lipschitz nhỏ ở đâu?
3. Giải thích cách ông chuyển từ ánh xạ sang dòng, và so sánh với chứng minh của @thm:hgr-flows.
:::

::: exercise exr:hgr-grobman {level=4 source=grobman1959}
Ghi chú của Grobman [@grobman1959] công bố định lý cho dòng độc lập với Hartman.

1. Dùng ghi chú đó, hoặc bài điểm của nó trên zbMATH, hãy phát biểu định lý của Grobman: lớp các hệ, điều kiện trên các trị riêng, và kết luận.
2. Chứng minh rằng các giả thiết của ông kéo theo các giả thiết của @thm:hgr-flows, và suy ra kết luận của ông từ định lý đó.
3. Định lý cho dòng trong chương này là địa phương. Hãy tìm một ví dụ về một hệ có một điểm cân bằng hyperbolic không liên hợp với phần tuyến tính của nó trên toàn không gian.
:::

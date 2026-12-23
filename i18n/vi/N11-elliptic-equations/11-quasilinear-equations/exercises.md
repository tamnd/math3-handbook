---
title: "Bài tập"
source: content/N11-elliptic-equations/11-quasilinear-equations/exercises.md
source_hash: "00c9afe7"
translator: agent
reviewed_by: ""
---

Trong các bài tập này, $U$ là một tập mở bị chặn, $Q$ là một toán tử như trong @def:eql-quasilinear, và "màng" có nghĩa là một nghiệm của phương trình mặt cực tiểu.

::: exercise exr:eql-constants {level=1}
Giả sử $|\nabla u| \le M$. Hãy tìm các hằng số $a_0$ và $a_1$ tốt nhất cho ma trận $D^2 G(\nabla u)$ của mật độ diện tích và cho ma trận trong @eq:eql-minimal-surface-open. Hãy tính tỉ số $\frac{a_1}{a_0}$ của cả hai với $M = 1$ và $M = 3$. Vì sao hai dạng của cùng một phương trình có các tỉ số khác nhau?
:::

::: exercise exr:eql-linear {level=1}
1. Hãy chứng tỏ rằng mỗi hàm afin thỏa mãn $Qu = 0$ với mọi $Q$.
2. Giả sử $u \in C^2(U)$ thỏa mãn $Qu = 0$ với mọi $Q$ có hệ số hằng. Hãy chứng tỏ rằng $u$ là một hàm afin, nếu $U$ liên thông.
3. Hãy tìm mọi nghiệm của $Qu = 0$ với $n = 1$.
:::

::: exercise exr:eql-height {level=1}
1. Hai vòng có bán kính $10$ cm và $15$ cm. Trong các màng giữa hai vòng là đồ thị của một hàm, độ cao lớn nhất bằng bao nhiêu?
2. Vòng nhỏ có bán kính $10$ cm. Vòng kia phải lớn đến đâu để có độ cao $20$ cm?
3. Hãy tìm độ cao của màng với $c = \frac12$ giữa hai vòng có bán kính $1$ và $2$.
:::

::: exercise exr:eql-shift {level=1}
Với những ánh xạ $T \colon \mathbb{R} \to \mathbb{R}$ nào sau đây ta có một cận @eq:eql-a-priori? Những ánh xạ nào có một điểm bất động?

1. $T(x) = x + 1$.
2. $T(x) = 1 - x^3$.
3. $T(x) = x^2 + 1$.
4. $T(x) = 2x$.
:::

::: exercise exr:eql-annulus {level=2}
Đặt $U = \{ x \in \mathbb{R}^2 : 1 < |x| < R \}$ và lấy $h \in \mathbb{R}$. Hãy chứng tỏ rằng có một màng $u \in C^2(U) \cap C(\bar U)$ với $u = 0$ khi $|x| = R$ và $u = h$ khi $|x| = 1$ khi và chỉ khi $|h| \le \operatorname{arcosh} R$. Màng này có đối xứng tròn không? Điều gì thay đổi nếu sợi dây trong có độ cao $0$ và sợi dây ngoài có độ cao $h$?
:::

::: exercise exr:eql-no-comparison {level=2}
Xét $-\Delta u = u + |\nabla u|^2$ trong hình cầu $|x| < \sqrt{2n}$ với $u = 0$ trên biên.

1. Hãy chứng tỏ rằng $u = \frac n2 - \frac{|x|^2}{4}$ là một nghiệm. Hãy tìm một nghiệm khác.
2. Chứng minh của @thm:eql-comparison không còn đúng ở chỗ nào?
3. Hãy chứng tỏ rằng nguyên lý so sánh đúng với $-\Delta u = -u + |\nabla u|^2$.
:::

::: exercise exr:eql-slope-circle {level=2}
Giả sử $g$ thỏa mãn điều kiện độ dốc bị chặn với hằng số $K$ trên $\partial U$.

1. Hãy chứng tỏ rằng $|g(x) - g(y)| \le K |x - y|$ trên $\partial U$.
2. Hãy chứng tỏ rằng $g = |x_1|$ trên đường tròn đơn vị liên tục Lipschitz, nhưng không thỏa mãn điều kiện này với bất kỳ $K$ nào.
3. Giả sử $\partial U$ chứa một đoạn thẳng. Hãy chứng tỏ rằng $g$ là một hàm afin trên đoạn thẳng đó. Điều này cho biết gì về các dữ liệu trơn trên một hình vuông?
:::

::: exercise exr:eql-scherk {level=2}
Hãy tìm mọi nghiệm của @eq:eql-lagrange có dạng $u(x, y) = f(x) + g(y)$. Chúng tồn tại trên những hình vuông nào? Với mỗi đĩa và mỗi $s > 0$, hãy tìm một nghiệm dạng này trên đĩa có độ dốc lớn nhất bằng $s$.
:::

::: exercise exr:eql-first-variation {level=2}
Lấy $u \in C^1(\bar U)$ và $\varphi \in C_c^\infty(U)$, và đặt $a(s) = \mathcal{A}(u + s\varphi)$.

1. Hãy tính $a'(0)$ và suy ra @eq:eql-minimal-surface với $u \in C^2(U)$.
2. Hãy tính $a''(s)$ và chứng tỏ $a''(s) \ge \int_U \frac{|\nabla \varphi|^2}{W^3} \, dx$ với $W = \sqrt{1 + |\nabla (u + s\varphi)|^2}$.
3. Giả sử $u$ là một màng với $|\nabla u| \le M$ và $|\nabla \varphi| \le 1$. Hãy chứng tỏ $\mathcal{A}(u + \varphi) - \mathcal{A}(u) \ge \frac12 (1 + (M + 1)^2)^{-3/2} \int_U |\nabla \varphi|^2 \, dx$.
:::

::: exercise exr:eql-bounded-right {level=3}
Giả sử $U$ trơn. Xét
$$ -\Delta u = f(\nabla u) \ \text{ trong } U , \qquad u = 0 \ \text{ trên } \partial U , $$
với $f \in C^\infty(\mathbb{R}^n)$.

1. Lấy $f(p) = \frac{1}{1 + |p|^2}$. Hãy dùng @thm:eql-leray-schauder và @thm:ecz-solvability để chứng tỏ rằng có một nghiệm $u \in C^{2,\gamma}(\bar U)$.
2. Hãy chứng tỏ rằng đó là nghiệm duy nhất.
3. Giả sử $|f(p)| \le C_0 (1 + |p|)^\beta$ với $\beta < 1$. Hãy chứng tỏ rằng có một nghiệm.
:::

::: exercise exr:eql-one-plus {level=3}
Giả sử $U$ trơn và liên thông, và gọi $\lambda_1$ là trị riêng chính của $-\Delta$ trong $U$ với giá trị biên $0$. Xét $-\Delta u = 1 + |\nabla u|^2$ trong $U$ với $u = 0$ trên $\partial U$.

1. Hàm $w = e^u$ là nghiệm của bài toán tuyến tính nào?
2. Hãy chứng tỏ rằng có một nghiệm $u \in C^2(\bar U)$ khi và chỉ khi $\lambda_1 > 1$.
3. Giả sử $U$ là một hình cầu bán kính $R$ trong $\mathbb{R}^3$. Với $R$ nào thì có nghiệm? Hãy viết nghiệm đó ra.
4. Kích thước tới hạn của một đĩa và của một khoảng bằng bao nhiêu? Hãy so sánh với @ex:eql-one-dimension.
:::

::: exercise exr:eql-curvature {level=3}
Giả sử $U \subset \mathbb{R}^2$ bị chặn với biên là một đường cong trơn có độ cong ít nhất là $\frac1R > 0$ tại mỗi điểm. Khi đó biên có một tham số hóa $x(\theta)$ theo góc $\theta$ của vectơ pháp tuyến hướng ra ngoài $e(\theta) = (\cos \theta, \sin \theta)$, và $x'(\theta) = \varrho(\theta) \, (-\sin \theta, \cos \theta)$, trong đó $\varrho \le R$ là bán kính cong.

1. Hãy viết $(x(\theta) - x(0)) \cdot e(\theta)$ dưới dạng một tích phân của $\varrho$.
2. Hãy chứng tỏ rằng $U$ lồi đều với bán kính $R$.
3. Hãy viết hằng số @eq:eql-slope-constant theo độ cong nhỏ nhất của $\partial U$.
4. Hãy tìm $R$ nhỏ nhất cho hình elip với các bán trục $a > b$. Hãy so sánh cận $K$ với $a = 2$, $b = 1$ và $g = x_1^2$ với cận ứng với đĩa đơn vị.
:::

::: exercise exr:eql-interior-bound {level=3}
Giả sử $u > 0$ là một màng thuộc lớp $C^3$ trong $B_R \subset \mathbb{R}^n$. Gọi $a_{ij}$ là ma trận của @eq:eql-minimal-surface-open, và đặt $W = \sqrt{1 + |\nabla u|^2}$ và $u_0 = u(0)$.

1. Hãy lấy đạo hàm của phương trình và chứng tỏ $\sum a_{ij} \, \partial_{ij} W \ge \frac2W \sum a_{ij} \, \partial_i W \, \partial_j W$.
2. Đặt $\varphi = \big( 1 - \frac{|x|^2}{R^2} - \frac{u}{2u_0} \big)_+$ và $\eta = e^{\kappa \varphi} - 1$ với $\kappa > 0$. Hãy chứng tỏ rằng $\sum a_{ij} \, \partial_{ij} \eta \le 0$ tại một điểm mà $\eta W$ có giá trị lớn nhất dương.
3. Đặt $W^* = \max \big( \sqrt2, \frac{32 u_0}{R} \big)$ và $\kappa = \frac{32 n u_0^2}{R^2} + 1$. Hãy chứng tỏ rằng $W \le W^*$ tại một điểm như thế.
4. Hãy suy ra $W(0) \le (e^{\kappa / 2} + 1) \, W^*$, và từ đó suy ra @eq:eql-interior-bound.
:::

::: exercise exr:eql-far-change {level=3}
Đây là một chứng minh thứ hai của sự tồn tại, không dùng điểm bất động, và cho các miền không nhất thiết trơn. Giả sử $G$ như trong @eq:eql-divergence. Giả sử $g$ liên tục Lipschitz trên $\bar U$ và thỏa mãn điều kiện độ dốc bị chặn với hằng số $K$ trên $\partial U$.

1. Hãy tìm một hàm $\tilde G \in C^\infty(\mathbb{R}^n)$ sao cho $\tilde G = G$ khi $|p| \le K$ và $\tilde G$ thỏa mãn @eq:edg-convex.
2. Hãy chứng tỏ rằng $\int_U \tilde G(\nabla v) \, dx$ đạt giá trị nhỏ nhất tại một hàm $u$ trong các hàm $v \in H^1(U)$ với $v - g \in H_0^1(U)$.
3. Hãy chứng tỏ $|u(x) - g(x_0)| \le K |x - x_0|$ với $x \in U$ và $x_0 \in \partial U$.
4. Hãy chứng tỏ rằng $u$ liên tục Lipschitz với hằng số $K$ và thỏa mãn $\operatorname{div} \nabla G(\nabla u) = 0$ trong $U$.
:::

::: exercise exr:eql-leray-schauder {level=4 source=lerayschauder1934}
Kết quả của Leray và Schauder mạnh hơn sự tồn tại của một điểm bất động với $t = 1$. Giả sử $X$ và $T$ như trong @thm:eql-leray-schauder, và gọi $\Sigma$ là tập mọi $(t, x) \in [0, 1] \times X$ với $x = tT(x)$.

1. Hãy chứng tỏ rằng $\Sigma$ là compact.
2. Giả sử không có thành phần liên thông nào của $\Sigma$ gặp cả $t = 0$ và $t = 1$. Khi đó $\Sigma = \Sigma_0 \cup \Sigma_1$ với các tập compact rời nhau sao cho $(0, 0) \in \Sigma_0$ và mọi điểm của $\Sigma$ với $t = 1$ nằm trong $\Sigma_1$. Vì sao?
3. Giả sử $\chi$ là một hàm liên tục với $\chi = 1$ trên $\Sigma_0$, $\chi = 0$ trên $\Sigma_1$ và $0 \le \chi \le 1$. Hãy tìm một mâu thuẫn nhờ một điểm bất động của $(t, x) \mapsto \big( \chi(t, x), \, \rho(tT(x)) \big)$, trong đó $\rho$ là ánh xạ trong chứng minh của @thm:eql-leray-schauder.
4. Hãy phát biểu kết quả, và kiểm tra nó trên @fig:eql-homotopy (a).
:::

::: exercise exr:eql-serrin {level=4 source=serrin1969}
Giả sử $U$ trơn, độ cong trung bình của $\partial U$ không âm tại mọi điểm, và $g \in C^\infty(\bar U)$. Gọi $d(x)$ là khoảng cách đến $\partial U$. Bạn có thể dùng việc $d$ trơn trên $\{ x \in \bar U : d(x) \le \delta_0 \}$ với một $\delta_0 > 0$ nào đó, và ở đó $\Delta d = - \sum_i \frac{\kappa_i}{1 - \kappa_i d}$, với các độ cong chính $\kappa_i$ của $\partial U$ tại điểm gần nhất.

1. Hãy chứng tỏ $\Delta d \le 0$ khi $d \le \delta_0$.
2. Với $v = g + \psi(d)$, trong đó $\psi' \ge 1$ và $\psi'' \le 0$, hãy chứng tỏ
$$ (1 + |\nabla v|^2) \, \Delta v - \sum_{i,j} \partial_i v \, \partial_j v \, \partial_{ij} v \le \psi'' + C_1 \, (\psi')^2 , $$
trong đó $C_1$ chỉ phụ thuộc vào $U$ và $\lVert g \rVert_{C^2(\bar U)}$.
3. Hãy tìm $\psi$ với $\psi(0) = 0$, $\psi' \ge 1$ và $\psi'' + C_1 (\psi')^2 \le 0$ trên $[0, \delta]$ và $\psi(\delta) \ge 2 \max |g|$, với một $\delta \le \delta_0$ nào đó.
4. Hãy suy ra rằng bài toán Dirichlet cho phương trình mặt cực tiểu có một nghiệm trơn.
:::

::: exercise exr:eql-critical {level=2 compute=true}
Vòng ngoài có bán kính $3$ và độ cao $0$. Hãy dùng @alg:eql-newton trên các lưới có $16$, $32$ và $64$ bước dọc theo bán kính.

1. Lấy một vòng trong nằm ngang có bán kính $1$ và độ cao $h$. Hãy tìm độ cao tới hạn từ các độ dốc trong các tam giác trong cùng, và so sánh với $\operatorname{arcosh} 3$.
2. Hãy nghiêng vòng trong, sao cho độ cao của nó tại góc $\theta$ là $h \, (1 + \frac12 \cos \theta)$. Với những $h$ nào thì theo @prop:eql-annulus không có màng? Các độ dốc tại điểm cao nhất cho biết gì?
:::

::: exercise exr:eql-lean-catenary {level=2 lean=true}
Giả sử $c > 0$. Hãy chứng minh trong Lean rằng đường dây xích $r(s) = c \cosh \frac sc$ thỏa mãn $\frac{r}{\sqrt{1 + (r')^2}} = c$. Đây là tích phân đầu @eq:eql-first-integral, với độ cao $s$ là biến.
:::

## Thảo luận

1. Bước 2 của kế hoạch dùng các mặt phẳng, và các mặt phẳng là nghiệm của mọi phương trình $Qu = 0$. Phương pháp này cho ta ngay những gì mà không cần tính toán thêm, và nó bỏ sót điều gì?
2. Một chương trình tính một màng trên một hình vành khăn, và hình vẽ trông đẹp. Bạn sẽ hỏi những con số nào trước khi tin nó?
3. Định lý của Leray và Schauder cho một nghiệm nhưng không cho cách tính nghiệm đó, còn phép lặp đóng băng hệ số thì tính được. Khi nào bạn chọn định lý?

Dự án: hãy cho chương trình của @sec:eql-computing làm mịn lưới ở gần vòng trong. Hãy tìm độ cao tới hạn với một vòng trong là một hình elip, và vẽ độ cao này theo tỉ số của các bán trục.

---
title: "Bài tập"
source: content/N11-elliptic-equations/09-de-giorgi-nash-moser/exercises.md
source_hash: "5640becb"
translator: agent
reviewed_by: ""
---

Ma trận $A$ đo được và thỏa mãn @eq:ewk-elliptic với $a_0$ và $a_1$, và $n \ge 2$, nếu không nói gì khác. "Nghiệm" có nghĩa là nghiệm yếu của $\operatorname{div}(A \nabla u) = 0$.

::: exercise exr:edg-hundred {level=1}
Cho $a_0 = 1$ và $a_1 = 100$.

1. Nghiệm của @prop:edg-sharp-exponent có số mũ nào? Trong hình cầu nào quanh $0$ thì $|u| \le \frac12$?
2. @eq:edg-quadrant-exponent cho số mũ nào với bốn góc phần tư có các độ dẫn nhiệt $100$ và $1$?
:::

::: exercise exr:edg-threshold {level=1}
Cho $C > 0$, $b > 1$ và $y_{k+1} = C b^k y_k^2$ với $k \ge 0$. Hãy tìm ngưỡng của @lem:edg-fast-convergence. Dãy có dáng điệu thế nào nếu $y_0$ bằng ngưỡng, và thế nào nếu $y_0$ lớn gấp đôi?
:::

::: exercise exr:edg-means {level=1}
Một tấm gồm hai vật liệu với các độ dẫn nhiệt $1$ và $9$, mỗi thứ một nửa. Hãy tìm độ dẫn nhiệt của hỗn hợp khi hai vật liệu xếp thành lớp (theo cả hai hướng) và khi chúng xếp như một bàn cờ. Bây giờ vật liệu được trộn theo một cấu trúc tuần hoàn bất kỳ. Khi $|e| = 1$, số $\bar A e \cdot e$ nằm giữa những số nào?
:::

::: exercise exr:edg-liouville-bounded {level=1}
Cho $u$ là một nghiệm trong $\mathbb{R}^n$.

1. Dùng @eq:edg-holder, hãy chứng tỏ rằng $u$ là hằng số nếu nó bị chặn.
2. Cho $\gamma$ là số mũ của @thm:edg-holder. Hãy chứng tỏ rằng chỉ cần $|u(x)| \le K (1 + |x|)^\beta$ với $\beta < \gamma$.
3. Hãy chứng tỏ rằng $\beta < 1$ là không đủ.
:::

::: exercise exr:edg-sequence-proof {level=2}
Hãy chứng minh @lem:edg-fast-convergence. Sau đó hãy chứng tỏ rằng $y_j \le b^{-j/\beta} y_0$ là một đẳng thức với mọi $j$ nếu $y_{j+1} = K b^j y_j^{1 + \beta}$ và $y_0$ bằng ngưỡng.
:::

::: exercise exr:edg-positive-subsolution {level=2}
Cho $u \in H^1(B_R)$ thỏa mãn $u \ge 0$ và $-\operatorname{div}(A \nabla u) \le 0$ trong $B_R$, và cho $\eta \in C_c^\infty(B_R)$.

1. Hãy chứng tỏ $\int \eta^2 |\nabla u|^2 \, dx \le \frac{4 a_1^2}{a_0^2} \int u^2 |\nabla \eta|^2 \, dx$.
2. Hãy chứng tỏ rằng điều kiện $u \ge 0$ là cần thiết: lấy $n \ge 3$, $A = I$ và $u_k = -\min(|x|^{2-n}, k)$, và cho $k \to \infty$.
:::

::: exercise exr:edg-positive-part {level=2}
Cho $u \in H^1(U)$ với $-\operatorname{div}(A \nabla u) \le 0$ trong $U$.

1. Hãy chứng tỏ rằng $u_+$ thỏa mãn cùng bất đẳng thức đó. Dùng hàm thử $\varphi \, h_\varepsilon(u)$, trong đó $h_\varepsilon(s) = \min(\frac{s_+}{\varepsilon}, 1)$ và $\varphi \in C_c^\infty(U)$, $\varphi \ge 0$.
2. Hãy chứng tỏ rằng $|u|$ thỏa mãn bất đẳng thức đó nếu $u$ là một nghiệm.
3. Giả sử $u$ và $v$ là hai nghiệm. Hàm $\min(u, v)$ là một nghiệm dưới hay một nghiệm trên?
:::

::: exercise exr:edg-harnack-line {level=2}
Cho $a$ đo được trên $(-1, 1)$ với $a_0 \le a \le a_1$, và cho $u \ge 0$ là một nghiệm yếu của $(a u')' = 0$ trong $(-1, 1)$. Hãy chứng tỏ
$$ \max_{[-1/2, 1/2]} u \le \Big( 1 + \frac{2 a_1}{a_0} \Big) \min_{[-1/2, 1/2]} u . $$
Hãy tìm $a$ và $u \ne 0$ để có đẳng thức.
:::

::: exercise exr:edg-layers {level=2}
Cho $A(y) = k(y_1) I$, trong đó $k$ có chu kỳ $1$ và $a_0 \le k \le a_1$. Hãy giải @eq:edg-cell với $e = e_1$ và với $e = e_2, \dots, e_n$. Hãy chứng tỏ rằng $\bar A$ là một ma trận đường chéo, và các phần tử của nó là trung bình điều hòa và trung bình cộng của $k$.
:::

::: exercise exr:edg-loglog {level=3}
Cho $u = \log L$ với $L = 1 - \log |x|$ trên $B_1$.

1. Hãy tính $f = -\Delta u$ với $x \ne 0$. Hãy chứng tỏ rằng $f \in L^{n/2}(B_1)$, và $f \notin L^s(B_1)$ với $s > \frac n2$.
2. Hãy chứng tỏ rằng $u \in H_0^1(B_1)$ là một nghiệm yếu của $-\Delta u = f$ trong $B_1$ nếu $n \ge 3$.
3. Vậy điều kiện nào trong @thm:edg-bounded là chặt? Khi $q = n$, chứng minh hỏng ở bước nào?
:::

::: exercise exr:edg-turn {level=3}
Hãy chứng minh @prop:edg-checkerboard. Gọi $J$ là phép quay mặt phẳng một góc $90$ độ, gọi $k$ là độ dẫn nhiệt vô hướng của bàn cờ, và đặt $\sigma = k (e + \nabla \chi_e)$.

1. Hãy chứng tỏ rằng $J \sigma = J \bar A e + \nabla \psi$ với $\psi \in H_{\mathrm{per}}^1$. Muốn vậy, hãy giải $\Delta \psi = \operatorname{div} J\sigma$ trong $H_{\mathrm{per}}^1$, và chứng tỏ rằng phần còn lại là hằng.
2. Gọi $\bar B$ là hệ số thuần nhất hóa của $\frac1k$. Hãy chứng tỏ $\bar B = J \bar A^{-1} J^{-1}$.
3. Hãy chứng tỏ $\bar B = \frac{1}{ab} \bar A$.
4. Hãy chứng tỏ rằng $\bar A = cI$ với $c > 0$, vì cấu trúc có một phép đối xứng. Hãy tìm $c$.
:::

::: exercise exr:edg-hole-filling {level=3}
Cho $n = 2$, và cho $u$ là một nghiệm trong $B_R$. Chỉ dùng @exr:edq-hole và @thm:esc-campanato, hãy chứng tỏ rằng $u$ liên tục Hölder trong $B_{R/2}$ với một số mũ chỉ phụ thuộc vào $a_0$ và $a_1$. Vì sao chứng minh này hỏng khi $n \ge 3$?
:::

::: exercise exr:edg-removable {level=3}
Cho $u$ bị chặn trong $B_1 \setminus \{0\}$, cho $u \in H^1(B_1 \setminus \bar B_\varepsilon)$ với mỗi $\varepsilon \in (0, 1)$, và cho $u$ là một nghiệm trong $B_1 \setminus \{0\}$.

1. Hãy chứng tỏ rằng $u \in H^1(B_{1/2})$. Hãy dùng một hàm bằng $0$ gần điểm $0$ và có năng lượng nhỏ (@exr:esb-point-capacity).
2. Hãy chứng tỏ rằng $u$ là một nghiệm trong $B_1$.
3. Trong mặt phẳng, hãy tìm một ma trận $A$ và một nghiệm không bị chặn $u$ trong $B_1 \setminus \{0\}$ với $|u| \le |x|^{-1/10}$.
:::

::: exercise exr:edg-half-space {level=3}
Cho $H = \{ x_n > 0 \}$. Cho $u \ge 0$ liên tục trên $\bar H$ với $u = 0$ trên $\partial H$ và $u \in H^1(H \cap B_R)$ với mỗi $R$, và cho $u$ là một nghiệm trong $H$. Đặt $M(r) = \max_{\bar H \cap \bar B_r} u$.

1. Hãy chứng tỏ rằng có $\eta \in (0, 1)$ chỉ phụ thuộc vào $n$, $a_0$ và $a_1$ với $M(\frac r4) \le (1 - \eta) M(r)$ với mọi $r > 0$.
2. Hãy suy ra rằng $u = 0$, hoặc $M(r) \ge c \, r^\gamma$ khi $r \ge 1$ với $c, \gamma > 0$.
3. Với mỗi $\alpha \in (0, 1)$, hãy tìm một ví dụ trong mặt phẳng với $M(r) = r^\alpha$.
:::

::: exercise exr:edg-degiorgi {level=4 source=degiorgi1957}
Cho $g \colon U \times \mathbb{R}^n \to \mathbb{R}$ đo được theo $x$ và liên tục theo $p$ với $a_0 |p|^2 \le g(x, p) \le a_1 |p|^2$. Hàm này không nhất thiết lồi. Cho $u \in H^1(U)$ thỏa mãn $\int_U g(x, \nabla u) \, dx \le \int_U g(x, \nabla v) \, dx$ với mọi $v \in u + H_0^1(U)$.

1. Cho $B_r \Subset U$, $\rho < r$, và cho $\eta \in C_c^\infty(B_r)$ bằng $1$ trên $B_\rho$, với $0 \le \eta \le 1$ và $|\nabla \eta| \le \frac{C}{r - \rho}$. Hãy so sánh $u$ với $u - \eta (u - k)_+$. Với $w = (u - k)_+$, hãy chứng tỏ
$$ \int_{B_\rho} |\nabla w|^2 \, dx \le C \int_{B_r \setminus B_\rho} |\nabla w|^2 \, dx + \frac{C}{(r - \rho)^2} \int_{B_r} w^2 \, dx . $$
2. Hãy loại bỏ tích phân thứ nhất ở vế phải, với các bán kính $\rho < r$.
3. Hãy suy ra rằng $u$ liên tục Hölder trong $U$.
4. Hãy đọc bài báo của De Giorgi. Ông chứng minh tính liên tục Hölder cho lớp hàm nào? Ông dùng bất đẳng thức của @lem:edg-isoperimetric ở đâu?
:::

::: exercise exr:edg-nash {level=4 source=nash1958}
Cho $A$ đối xứng và trơn trên $\mathbb{R}^n$, và là hằng ngoài một hình cầu. Cho $u(x, t) \ge 0$ là một nghiệm của $\partial_t u = \operatorname{div}(A \nabla u)$ với $t > 0$, giảm nhanh ở vô cực cùng với các đạo hàm của nó.

1. Hãy chứng minh bất đẳng thức Nash $\lVert v \rVert^{2 + 4/n} \le C \lVert \nabla v \rVert^2 \, \lVert v \rVert_{L^1}^{4/n}$ với $v \in C_c^\infty(\mathbb{R}^n)$. Hãy tách $\int |\hat v|^2 \, d\xi$ tại $|\xi| = \rho$.
2. Hãy chứng tỏ $\lVert u(\cdot, t) \rVert \le C t^{-n/4} \lVert u(\cdot, 0) \rVert_{L^1}$, trong đó $C$ chỉ phụ thuộc vào $n$ và $a_0$.
3. Hãy chứng tỏ $\sup u(\cdot, t) \le C t^{-n/2} \lVert u(\cdot, 0) \rVert_{L^1}$. Hãy dùng việc ánh xạ $S_t \colon u(\cdot, 0) \mapsto u(\cdot, t)$ là đối xứng trong $L^2(\mathbb{R}^n)$.
4. Hãy đọc bài báo của Nash. Ông dùng những đại lượng nào để cho thấy nhiệt đi được bao xa trong thời gian $t$, và đại lượng nào cho cận dưới?
:::

::: exercise exr:edg-random {level=2 compute=true}
Lấp đầy một hình vuông gồm $m \times m$ hạt bằng các độ dẫn nhiệt $1$ và $4$, mỗi hạt bằng một lần tung đồng xu, và dùng hình vuông này làm ô của một cấu trúc tuần hoàn. Hãy tính $\bar A_{11}$ bằng @alg:edg-cell cho nhiều cấu trúc và với $m = 16$, $32$ và $64$. Trung bình và độ phân tán (độ lệch chuẩn) phụ thuộc vào $m$ thế nào? Hãy giải thích lũy thừa của $m$ trong độ phân tán. Bạn dự đoán giá trị nào khi $m \to \infty$?
:::

::: exercise exr:edg-lean-sequence {level=2 lean=true}
Hãy chứng minh trong Lean trường hợp $K = b = 2$ và $\beta = 1$ của @lem:edg-fast-convergence: nếu $y_k \ge 0$, $y_{k+1} \le 2 \cdot 2^k y_k^2$ và $y_0 \le \frac14$, thì $y_k \le 2^{-k} y_0$ với mọi $k$.
:::

## Thảo luận

1. Chứng minh của Moser lấy lũy thừa, còn chứng minh của De Giorgi cắt tại các độ cao. Bạn thấy chứng minh nào dễ nhớ hơn, và bạn sẽ dùng chứng minh nào cho một hàm không là nghiệm của phương trình nào?
2. Mọi chứng minh của chương này chỉ dùng hai con số của vật liệu. Chúng trả lời được những câu hỏi nào của một kỹ sư, và không trả lời được những câu hỏi nào?
3. Không thể tính số mũ của @thm:edg-holder từ chứng minh theo một cách hữu ích. Vì lý do này, định lý có kém giá trị hơn không?

Dự án: thêm vào chương trình của @sec:edg-computing một chương trình giải thứ hai, dùng các ô có hai kích thước, với các ô nhỏ ở gần các góc của các hạt. Hãy so sánh sai số của số mũ đo được khi số ẩn là như nhau.

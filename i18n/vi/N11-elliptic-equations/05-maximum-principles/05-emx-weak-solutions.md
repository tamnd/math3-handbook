---
title: "Nghiệm yếu"
source: content/N11-elliptic-equations/05-maximum-principles/05-emx-weak-solutions.md
source_hash: "5317fd7c"
translator: agent
reviewed_by: ""
---

## Một hàm thử thay cho một điểm cực đại

Một hàm trong $H^1(U)$ không có giá trị tại một điểm, và không có đạo hàm cấp hai. Vai trò của giá trị lớn nhất bây giờ thuộc về *cận trên đúng cốt yếu*: $\operatorname{ess\,sup}_U u$ là số $M \le \infty$ nhỏ nhất với $u \le M$ hầu khắp nơi. Thay cho một điểm mà $u$ lớn, ta dùng tập mà $u > k$, và hàm thử $(u - k)_+$ khác không trên tập đó (@fig:emx-truncation).

Cho $L$ ở dạng divergence như trong @def:ewk-elliptic, với dạng song tuyến tính $a(u, v)$ của @eq:ewk-form. Ta nói rằng $u \in H^1(U)$ thỏa mãn $Lu \le \ell$ *theo nghĩa yếu* nếu $a(u, v) \le \ell(v)$ với mọi $v \in H_0^1(U)$ mà $v \ge 0$. Một hàm $u$ như vậy là một *nghiệm dưới yếu*. Với $\ge$, nó là một *nghiệm trên yếu*.

Với các giá trị biên, ta dùng định nghĩa của @sec:esb-energy-space: $u \le k$ trên $\partial U$ nghĩa là $(u - k)_+ \in H_0^1(U)$.

::: figure fig:emx-truncation {fig=n11-emx-truncation width=0.95}
(a) Một hàm $u$ và một mức $k$. Diện tích tô đậm là tích phân của $v = (u - k)_+$. (b) Bình phương của $\nabla v$. Nó bằng $0$ bên ngoài tập $\{ u > k \}$, và cả trên phần đỉnh phẳng của $u$. Khi $k$ tiến gần tới $\sup u$, tập $\{ \nabla v \ne 0 \}$ trở nên nhỏ.
:::

Với $c \ge 0$ và $b = 0$, việc lấy $v = (u - k)_+$ làm hàm thử là một chứng minh trong một dòng: $a_0 \lVert \nabla v \rVert^2 \le a(u, v) \le 0$. Một số hạng trôi thêm vào một tích phân không có dấu xác định. Tập $\{ \nabla v \ne 0 \}$ là điều quyết định: nó không thể nhỏ, nhưng nó co lại thành rỗng khi $k$ tiến tới cận trên đúng.

::: theorem thm:emx-weak-solutions (Nguyên lý cực đại yếu trong không gian năng lượng)
Cho $U$ bị chặn, và cho $L$ là eliptic đều ở dạng divergence với các hệ số đo được bị chặn và $c \ge 0$. Cho $u \in H^1(U)$ thỏa mãn $Lu \le 0$ theo nghĩa yếu, và cho $k_0 \ge 0$ với $u \le k_0$ trên $\partial U$. Khi đó $u \le k_0$ hầu khắp nơi trong $U$.
:::

::: proof
*Bước 1: hàm thử.* Đặt $M = \operatorname{ess\,sup}_U u$, và giả sử $k_0 < M \le \infty$. Với $k_0 \le k < M$, hàm $v_k = \big( (u - k_0)_+ - (k - k_0) \big)_+$ thuộc $H_0^1(U)$ theo @prop:esb-zero-rules, và $v_k \ne 0$. Theo @lem:esb-truncation, $\nabla v_k = \nabla u$ hầu khắp nơi trên $\{ u > k \}$, và $\nabla v_k = 0$ hầu khắp nơi trên phần còn lại. Vì $k \ge 0$, ta có $c u v_k \ge 0$. Vậy $a(u, v_k) \le 0$ cho
$$ a_0 \lVert \nabla v_k \rVert^2 \le \int_U A \nabla v_k \cdot \nabla v_k \, dx \le -\int_U (b \cdot \nabla v_k) \, v_k \, dx \le \lVert b \rVert_\infty \, \lVert \nabla v_k \rVert \, \lVert v_k \rVert . $$ {#eq:emx-energy-step}
Ta có $\nabla v_k \ne 0$, vì $v_k \ne 0$ thuộc $H_0^1(U)$. Do đó $\lVert \nabla v_k \rVert \le \beta \lVert v_k \rVert$ với $\beta = \lVert b \rVert_\infty / a_0$.

*Bước 2: một tập không nhỏ.* Đặt $E_k = \{ \nabla v_k \ne 0 \}$. Với $n \ge 2$, các bất đẳng thức @eq:emx-volume-step đúng cho $v_k$ với tập $E_k$ thay cho $E$, vì chúng chỉ dùng việc gradient bằng $0$ bên ngoài tập đó. Với $n = 1$ ta có $|v_k| \le \int_{E_k} |v_k'| \, dx \le |E_k|^{1/2} \lVert v_k' \rVert$. Vậy
$$ \lVert v_k \rVert \le C_n |E_k|^{1/n} \lVert \nabla v_k \rVert \ \ (n \ge 2) , \qquad \lVert v_k \rVert \le |U|^{1/2} |E_k|^{1/2} \lVert v_k' \rVert \ \ (n = 1) . $$ {#eq:emx-gradient-set}
Cùng với bước 1, điều này cho $1 \le \beta C_n |E_k|^{1/n}$, hoặc $1 \le \beta |U|^{1/2} |E_k|^{1/2}$ khi $n = 1$. Trong mỗi trường hợp $|E_k| \ge \delta$ với một số $\delta > 0$ không phụ thuộc vào $k$. Với $b = 0$, đây đã là một mâu thuẫn.

*Bước 3: mức tiến tới cận trên đúng.* Cho $k_j$ tăng tới $M$. Sai khác các tập có độ đo không, $E_{k_j} \subset \{ k_j < u < M \}$: nếu $M < \infty$, thì $\nabla u = 0$ hầu khắp nơi trên $\{ u = M \}$ theo @lem:esb-truncation, và nếu $M = \infty$, thì $u < M$ hầu khắp nơi. Các tập $\{ k_j < u < M \}$ giảm dần và có giao rỗng, và $|U| < \infty$. Vậy độ đo của chúng tiến tới $0$. Điều này mâu thuẫn với $|E_{k_j}| \ge \delta$. Do đó $M \le k_0$.
:::

Nếu $c = 0$, số $k_0$ có thể âm: dùng định lý cho $u - k_0$, hàm này thỏa mãn cùng bất đẳng thức đó. Điều kiện về $b$ có thể làm yếu đi, nhưng không thể yếu tới $b \in L^2$ (xem phần ghi chú).

## Tính duy nhất và sự tồn tại

::: corollary cor:emx-solvability (Bài toán Dirichlet với c ≥ 0)
Cho $U$ và $L$ như trong @thm:emx-weak-solutions.

1. Nếu $u, v \in H^1(U)$ thỏa mãn $Lu \le Lv$ theo nghĩa yếu, tức là $a(u - v, w) \le 0$ với mọi $w \ge 0$ trong $H_0^1(U)$, và nếu $u \le v$ trên $\partial U$, thì $u \le v$ hầu khắp nơi trong $U$.
2. Với mỗi $\ell \in H^{-1}(U)$ có đúng một nghiệm yếu $u \in H_0^1(U)$ của $Lu = \ell$, và $\lVert u \rVert_{H^1(U)} \le C \lVert \ell \rVert_{H^{-1}(U)}$. Ở đây $C$ chỉ phụ thuộc vào $U$ và vào các hệ số của $L$.
:::

::: proof
*Phần 1.* Dùng định lý cho $u - v$ và $k_0 = 0$.

*Phần 2.* Cho $u \in H_0^1(U)$ là một nghiệm yếu của $Lu = 0$. Áp dụng phần 1 cho $u$ và $0$ theo cả hai thứ tự, ta được $u = 0$. Vậy không gian $N$ của @thm:ewk-fredholm là $\{ 0 \}$. Các phần 1 và 4 của định lý đó cho khẳng định.
:::

Chương 3 cần $b = 0$, hoặc một số hạng thêm $\mu u$ lớn. Bây giờ mọi hệ số trôi bị chặn đều được phép, và điều kiện về tính duy nhất trong @cor:edq-classical đúng với mọi $c \ge 0$. Tính duy nhất đến từ nguyên lý cực đại, và *tính duy nhất kéo theo sự tồn tại*.

::: example ex:emx-outward (Một dòng trôi ngăn cái lạnh)
Trên $U = (-1, 1)$ cho $b(x) = \beta$ khi $x > 0$ và $b(x) = -\beta$ khi $x < 0$, với $\beta > 0$. Hệ số trôi này có bước nhảy tại $0$. Phương trình $-u'' + b u' = 1$ có đúng một nghiệm yếu trong $H_0^1(U)$ theo @cor:emx-solvability. Hàm $u(-x)$ cũng là một nghiệm, nên $u$ chẵn và $u'(0) = 0$. Với $x > 0$ ta có $u'' = \beta u' - 1$, nên
$$ u'(x) = -\frac{e^{\beta x} - 1}{\beta} , \qquad u(0) = \int_0^1 \frac{e^{\beta x} - 1}{\beta} \, dx = \frac{e^\beta - 1 - \beta}{\beta^2} . $$
Khi $\beta \to 0$ giá trị này tiến tới $\frac12$. Với $\beta = 10$ nó là $220.2$. Ở đây $u'' = -e^{\beta |x|}$ liên tục, nên $u$ thuộc lớp $C^2$ và @prop:emx-bound áp dụng được. Vậy hàm mũ trong hằng số của mệnh đề đó là cần thiết.
:::

::: check chk:emx-weak-solutions
1. Cho $u \in H^1(U)$ liên tục trên $\bar U$ với $u \le 0$ trên $\partial U$ tại mỗi điểm. Theo nghĩa của chúng ta, có phải $u \le 0$ trên $\partial U$ không?
2. Chứng minh của @thm:emx-weak-solutions dùng $k \ge 0$ ở đâu?
3. Toán tử liên hợp là $L^* v = -\operatorname{div}(A^T \nabla v + b v) + cv$. Cho $c = 0$. Phương trình $L^* v = \ell$ có đúng một nghiệm yếu trong $H_0^1(U)$ với mỗi $\ell$ không?
4. Trong @ex:emx-outward hãy đổi dấu của $\beta$. Giá trị $u(0)$ là bao nhiêu khi $|\beta|$ lớn?
:::

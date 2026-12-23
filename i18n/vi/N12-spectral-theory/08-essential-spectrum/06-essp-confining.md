---
title: "Các thế giam giữ"
source: content/N12-spectral-theory/08-essential-spectrum/06-essp-confining.md
source_hash: "4beeb876"
translator: agent
reviewed_by: ""
---

Một thế tăng vô hạn tại vô cực nhốt mọi trạng thái có năng lượng bị chặn trong một miền bị chặn. Khi đó phổ cốt yếu là rỗng. Toán tử được định nghĩa bằng dạng của nó, nên $V$ chỉ cần khả tích trên các tập bị chặn.

::: theorem thm:essp-confining (Các thế giam giữ)
Cho $V$ là một hàm thực trên $\mathbb{R}^n$ khả tích trên các tập bị chặn, với $V \ge -c$ với một hằng số $c \ge 0$ và $V(x) \to \infty$ khi $|x| \to \infty$. Cho
$$ q(u) = \int |\nabla u|^2 \, dx + \int V |u|^2 \, dx , \qquad Q(q) = \Big\{ u \in H^1(\mathbb{R}^n) : \int |V| |u|^2 \, dx < \infty \Big\} . $$
Khi đó $q$ đóng và bị chặn dưới bởi $-c$, và toán tử $H$ của nó trong @thm:qfrm-representation có giải thức compact. Vậy $\sigma_{ess}(H) = \emptyset$, và $\sigma(H)$ là một dãy các trị riêng có bội hữu hạn dần tới $\infty$.
:::

Chứng minh là @exr:essp-confining. Dạng này đóng theo @exr:qfrm-form-sum, áp dụng cho $V + c \ge 0$. Về tính compact, như trong @lem:qfrm-compact-embedding, quả cầu đơn vị của $Q(q)$ theo chuẩn $(q(u) + (c + 1) \lVert u \rVert^2)^{1/2}$ thỏa mãn các điều kiện của @thm:lsp-kolmogorov-riesz. Các hàm tịnh tiến ở gần hàm ban đầu vì $\lVert \tau_h u - u \rVert \le |h| \lVert \nabla u \rVert$. Các phần đuôi nhỏ vì
$$ \int_{|x| > R} |u|^2 \, dx \le \frac{1}{m(R)} \int (V + c + 1) |u|^2 \, dx \le \frac{1}{m(R)} , \qquad m(R) = \inf_{|x| > R} (V(x) + c + 1) \to \infty . $$ {#eq:essp-tails}

::: example ex:essp-oscillators (Các dao động tử)
Với $V = x^2$ trên $\mathbb{R}$, định lý cho một toán tử $H$ có giải thức compact. Đó là dao động tử của @ex:sadj-oscillator. Với $u \in C_c^\infty(\mathbb{R})$, lấy tích phân từng phần ta được $q(v, u) = \langle v, -u'' + x^2 u \rangle$ với mọi $v \in Q(q)$. Vậy $H$ mở rộng bao đóng của dao động tử theo phần 4 của @thm:qfrm-representation, và hai toán tử tự liên hợp này bằng nhau theo @prop:sadj-maximal. Do đó $\sigma_{ess}(-\frac{d^2}{dx^2} + x^2) = \emptyset$, như các trị riêng $2n + 1$ đã cho thấy.

Với $\beta \ge 0$, dao động tử phi điều hòa $H(\beta)$ của @eq:krel-anharmonic là toán tử của dạng $\lVert u' \rVert^2 + \lVert x u \rVert^2 + \beta \lVert x^2 u \rVert^2$, tức là $q$ với $V = x^2 + \beta x^4$. Thế $V$ này dần tới $\infty$, nên $H(\beta)$ có giải thức compact, và phổ của nó là một dãy các trị riêng $E_0(\beta) \le E_1(\beta) \le \cdots \to \infty$. Đây là điều mà Chương 7 đã dùng.
:::

Điều kiện $V \to \infty$ không cần thiết. Trên $\mathbb{R}^2$, thế $V(x, y) = x^2 y^2$ bằng không trên cả hai trục, và một hạt cổ điển có năng lượng bất kỳ có thể chạy ra vô cực dọc theo một kênh quanh một trục (@fig:essp-confining). Nhưng $-\Delta + x^2 y^2$ vẫn có giải thức compact. Lập luận của Simon [@simon1983] rất ngắn. Với $y$ cố định, cận của dao động tử $-\frac{d^2}{dx^2} + y^2 x^2 \ge |y|$, có được từ @ex:sadj-oscillator bằng cách đổi tỉ lệ, cho
$$ \int \Big( |\partial_x u|^2 + x^2 y^2 |u|^2 \Big) \, dx \ge |y| \int |u|^2 \, dx . $$
Lấy tích phân theo $y$, rồi làm như vậy với $x$ và $y$ đổi chỗ cho nhau, ta được $q(u) \ge \frac12 \int \big( |\nabla u|^2 + (|x| + |y|) |u|^2 \big)$. Vậy quả cầu đơn vị của $q$ nằm trong một quả cầu của dạng ứng với thế giam giữ $\frac12 (|x| + |y|)$, và chứng minh của định lý áp dụng được. Các kênh hẹp dần như $1/|y|$, và cái giá $|y|$ của sự thu hẹp giam giữ hạt trong cơ học lượng tử.

::: figure fig:essp-confining {fig=n12-essp-confining width=0.95}
(a) Các tập mức $x^2 y^2 = 1$, $4$ và $16$ trong hình vuông $[-5, 5]^2$. Miền $\{ x^2 y^2 < 4 \}$, được tô màu, chứa bốn kênh dọc theo các trục, có độ rộng $4/|y|$ ở độ cao $y$. (b) Trị riêng thấp nhất $|y|$ của $-\frac{d^2}{dx^2} + y^2 x^2$ theo $y$, được tính bằng sai phân hữu hạn, cùng với đường $|y|$.
:::

::: check chk:essp-confining
1. $V(x) = \log(1 + x^2)$ có thỏa mãn các điều kiện của @thm:essp-confining không? $V(x) = -x^2$ thì sao?
2. Chứng minh rằng $\int_{\{ x^2 y^2 < 1 \}} dx \, dy = \infty$. Vì sao điều này không mâu thuẫn với tính compact?
:::

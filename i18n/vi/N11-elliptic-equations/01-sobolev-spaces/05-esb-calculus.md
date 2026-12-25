---
title: "Các quy tắc tính toán"
source: content/N11-elliptic-equations/01-sobolev-spaces/05-esb-calculus.md
source_hash: "9171d48b"
translator: agent
reviewed_by: ""
---

## Tích và hợp

Các đạo hàm yếu tuân theo các quy tắc quen thuộc ngay khi mỗi số hạng có nghĩa.

::: proposition prop:esb-chain (Quy tắc tích và quy tắc dây chuyền)
Cho $1 \le p < \infty$.

1. Nếu $u$ và $v$ thuộc $W^{1,p}(U)$ và bị chặn thì $uv \in W^{1,p}(U)$ và $\partial_i (uv) = u \, \partial_i v + v \, \partial_i u$.
2. Cho $f \in C^1(\mathbb{R})$ với $|f'| \le M$, và cho $f(0) = 0$ nếu $U$ có độ đo vô hạn. Nếu $u \in W^{1,p}(U)$ thì $f(u) \in W^{1,p}(U)$ và $\partial_i f(u) = f'(u) \, \partial_i u$.
:::

::: proof
*Phần 1.* Cho $\varphi$ là một hàm thử, và cho $u_\varepsilon = u * \rho_\varepsilon$ và $v_\varepsilon = v * \rho_\varepsilon$ gần giá của nó. Với các hàm trơn này
$$ \int_U u_\varepsilon v_\varepsilon \, \partial_i \varphi \, dx = -\int_U (u_\varepsilon \, \partial_i v_\varepsilon + v_\varepsilon \, \partial_i u_\varepsilon) \, \varphi \, dx . $$
Dọc theo một dãy $\varepsilon \to 0$ ta có $u_\varepsilon \to u$ hầu khắp nơi và $\partial_i v_\varepsilon \to \partial_i v$ trong $L^p$ gần giá của $\varphi$. Ngoài ra $|u_\varepsilon| \le \lVert u \rVert_{L^\infty}$. Vậy
$$ u_\varepsilon \, \partial_i v_\varepsilon - u \, \partial_i v = u_\varepsilon (\partial_i v_\varepsilon - \partial_i v) + (u_\varepsilon - u) \, \partial_i v \to 0 $$
trong $L^1$ gần giá của $\varphi$: số hạng thứ nhất nhờ cận của $u_\varepsilon$, số hạng thứ hai nhờ định lý hội tụ bị trội. Các số hạng khác cũng tương tự. Lấy giới hạn, ta được điều cần chứng minh, và vế phải của quy tắc tích thuộc $L^p(U)$.

*Phần 2.* Theo @thm:esb-meyers-serrin có các hàm trơn $u_j \to u$ trong $W^{1,p}(U)$, và sau khi chuyển sang một dãy con thì $u_j \to u$ hầu khắp nơi. Theo định lý giá trị trung bình, $|f(u_j) - f(u)| \le M |u_j - u|$, nên $f(u_j) - f(u) \to 0$ trong $L^p(U)$. Với các gradient
$$ f'(u_j) \nabla u_j - f'(u) \nabla u = f'(u_j) (\nabla u_j - \nabla u) + \big( f'(u_j) - f'(u) \big) \nabla u , $$
và cả hai số hạng tiến tới $0$ trong $L^p(U)$, số hạng thứ hai nhờ định lý hội tụ bị trội với hàm trội $2M |\nabla u|$. Bây giờ lấy giới hạn trong @eq:esb-weak-derivative cho $f(u_j)$. Cuối cùng, $|f(u)| \le |f(0)| + M|u|$, và hàm này thuộc $L^p(U)$.
:::

## Phần dương

Cắt một hàm tại một độ cao là phép toán hữu ích nhất của cuốn sách này, vì nó không đòi hỏi tính trơn nào của phương trình. Với mỗi số thực $t$, đặt $t_+ = \max(t, 0)$ và $t_- = \max(-t, 0)$, nên $t = t_+ - t_-$ và $|t| = t_+ + t_-$. Hàm $t_+$ không thuộc lớp $C^1$. Góc của nó không gây hại gì.

::: lemma lem:esb-truncation (Phép cắt cụt)
Cho $1 \le p < \infty$ và $u \in W^{1,p}(U)$.

1. Các hàm $u_+$, $u_-$ và $|u|$ thuộc $W^{1,p}(U)$. Ta có $\nabla u_+ = \nabla u$ hầu khắp nơi trên $\{u > 0\}$ và $\nabla u_+ = 0$ hầu khắp nơi trên $\{u \le 0\}$.
2. Với mỗi $c \in \mathbb{R}$ ta có $\nabla u = 0$ hầu khắp nơi trên $\{u = c\}$.
3. Với $k \ge 0$, các hàm $\min(u, k)$ và $(u - k)_+$ thuộc $W^{1,p}(U)$. Gradient của chúng lần lượt là $\nabla u$ trên $\{u < k\}$ và trên $\{u > k\}$, và là $0$ ở nơi khác.
:::

::: proof
*Phần 1.* Với $\varepsilon > 0$, đặt $f_\varepsilon(t) = \sqrt{t^2 + \varepsilon^2} - \varepsilon$ khi $t > 0$ và $f_\varepsilon(t) = 0$ khi $t \le 0$. Hàm này thuộc lớp $C^1$ với $f_\varepsilon(0) = 0$ và $0 \le f_\varepsilon' < 1$. Theo @prop:esb-chain
$$ \int_U f_\varepsilon(u) \, \partial_i \varphi \, dx = -\int_{\{u > 0\}} \frac{u}{\sqrt{u^2 + \varepsilon^2}} \, \partial_i u \, \varphi \, dx . $$
Khi $\varepsilon \to 0$, $f_\varepsilon(u) \to u_+$ và phân số tiến tới $1$. Các hàm dưới dấu tích phân có giá trị tuyệt đối không vượt quá $|u \, \partial_i \varphi|$ và $|\varphi \, \partial_i u|$. Vậy $u_+$ có đạo hàm yếu $\mathbf{1}_{\{u > 0\}} \partial_i u$. Sau đó dùng $u_- = (-u)_+$ và $|u| = u_+ + u_-$.

*Phần 2.* Với $c = 0$, phần 1 cho $\nabla u = \nabla u_+ - \nabla u_- = \mathbf{1}_{\{u \ne 0\}} \nabla u$. Với $c$ khác, dùng điều này cho $u - c$ trên các hình cầu $B \Subset U$, nơi các hằng số thuộc $W^{1,p}$.

*Phần 3.* Trên mỗi hình cầu $B \Subset U$, áp dụng phần 1 cho $u - k$, ta được gradient của $(u - k)_+$. Vì $0 \le (u - k)_+ \le u_+$ nên hàm này thuộc $L^p(U)$. Còn $\min(u, k) = u - (u - k)_+$.
:::

@fig:esb-truncation cho thấy các phép toán này. Theo phần 2, trong phần 3 ta tính tập $\{u = k\}$ vào phía nào cũng được.

::: figure fig:esb-truncation {fig=n11-esb-truncation width=0.95}
Một hàm $u$ trên một khoảng, phần dương $u_+$ của nó, và hai mảnh $\min(u, k)$ và $(u - k)_+$ của một phép cắt tại độ cao $k$.
:::

::: example ex:esb-split (Năng lượng tách ra tại một độ cao)
Với $u \in H^1(U)$ và $k \ge 0$, đặt $v = \min(u, k)$ và $w = (u - k)_+$. Khi đó $u = v + w$, và $\nabla v \cdot \nabla w = 0$ hầu khắp nơi, vì tại mỗi điểm một trong hai gradient bằng $0$. Vậy $\int |\nabla u|^2 = \int |\nabla v|^2 + \int |\nabla w|^2$. Chương 9 dùng điều này tại vô hạn độ cao.
:::

## Hàm Lipschitz và phép đổi biến

::: proposition prop:esb-lipschitz (Hàm Lipschitz)
1. Cho $u$ là hàm Lipschitz trên mỗi tập con compact của $U$. Khi đó $u$ có gradient yếu, và nó bằng gradient cổ điển hầu khắp nơi. Nếu $|u(x) - u(y)| \le L|x - y|$ trên $U$ thì $|\nabla u| \le L$ hầu khắp nơi.
2. Cho $B$ là một hình cầu. Một hàm $u \in L^\infty(B)$ thuộc $W^{1,\infty}(B)$ khi và chỉ khi nó bằng hầu khắp nơi một hàm Lipschitz. Hằng số Lipschitz nhỏ nhất là cận trên đúng của $|\nabla u|$, sai khác các tập không.
:::

::: proof
*Phần 1.* Cho $\varphi$ là một hàm thử. Sau khi nhân với một hàm cắt cho giá của $\varphi$ và thác triển bằng $0$, $u$ là một hàm Lipschitz trên $\mathbb{R}^n$. Theo định lý Rademacher (@prop:phj-rademacher), các tỉ số $\frac{u(x + h e_i) - u(x)}{h}$ hội tụ tới $\partial_i u(x)$ với hầu hết mọi $x$. Chúng bị chặn bởi hằng số Lipschitz. Một phép tịnh tiến biến cho
$$ \int \frac{u(x + he_i) - u(x)}{h} \, \varphi(x) \, dx = -\int u(x) \, \frac{\varphi(x) - \varphi(x - he_i)}{h} \, dx , $$
và khi $h \to 0$, định lý hội tụ bị trội cho @eq:esb-weak-derivative. Tại một điểm mà $u$ khả vi, $|\nabla u|$ là độ dốc theo hướng của $\nabla u$, nên nó không vượt quá $L$.

*Phần 2.* Một chiều là phần 1. Cho $u \in W^{1,\infty}(B)$ với $|\nabla u| \le L$ hầu khắp nơi. Trên một hình cầu nhỏ hơn có cùng tâm, $|\nabla (u * \rho_\varepsilon)| = |(\nabla u) * \rho_\varepsilon| \le L$ khi $\varepsilon$ nhỏ. Hình cầu là tập lồi, nên $u * \rho_\varepsilon$ có hằng số Lipschitz $L$ ở đó. Cho $\varepsilon \to 0$ ta được $|u(x) - u(y)| \le L|x - y|$ với mọi $x, y$ ngoài một tập không. Vậy $u$ bằng hầu khắp nơi một hàm Lipschitz.
:::

Có thể thay hình cầu bằng một tập mở lồi bất kỳ, nhưng không thể thay bằng một tập mở bất kỳ. Trong đĩa có khe của @pit:esb-boundary-smooth, gradient của $u$ bị chặn, và gần khe thì $u$ gần $0$ ở một phía và gần $2\pi$ ở phía kia.

Để làm phẳng một biên, hoặc để phản xạ một hàm, ta đổi biến bằng các ánh xạ có góc. Một song ánh $\Phi \colon V \to U$ giữa các tập mở là một **ánh xạ song Lipschitz** nếu có một hằng số $M \ge 1$ sao cho
$$ \frac1M |x - y| \le |\Phi(x) - \Phi(y)| \le M |x - y| \qquad \text{với mọi } x, y \in V . $$

::: proposition prop:esb-change (Đổi biến)
Cho $\Phi \colon V \to U$ là một ánh xạ song Lipschitz với hằng số $M$, và cho $1 \le p < \infty$ và $u \in W^{1,p}(U)$. Khi đó $u \circ \Phi \in W^{1,p}(V)$, với $\nabla(u \circ \Phi) = D\Phi^T \, (\nabla u \circ \Phi)$ hầu khắp nơi, và $\lVert u \circ \Phi \rVert_{W^{1,p}(V)} \le C \lVert u \rVert_{W^{1,p}(U)}$. Hằng số $C$ chỉ phụ thuộc vào $n$, $p$ và $M$.
:::

::: proof
*Độ đo.* Một hình lập phương cạnh $s$ trong $U$ nằm trong một hình cầu bán kính $\sqrt n \, s$ có tâm thuộc hình lập phương đó. Vậy ảnh của hình lập phương qua $\Phi^{-1}$ nằm trong một hình cầu bán kính $\sqrt n M s$. Các ánh xạ Lipschitz biến tập không thành tập không (@thm:cvar-lipschitz-null). Dùng các phủ bằng những hình lập phương nhỏ, ta được $|\Phi^{-1}(A)| \le C_1 |A|$ với mọi tập đo được $A \subseteq U$, với $C_1 = \omega_n n^{n/2} M^n$. Từ đó suy ra, trước hết cho các hàm đơn giản và sau đó cho mọi hàm đo được $g \ge 0$, rằng $\int_V g \circ \Phi \, dx \le C_1 \int_U g \, dx$.

*Hàm trơn.* Cho $u \in C^\infty(U) \cap W^{1,p}(U)$. Khi đó $u \circ \Phi$ là hàm Lipschitz trên các tập con compact của $V$. Các thành phần của $\Phi$ là hàm Lipschitz, nên $\Phi$ khả vi hầu khắp nơi. Tại các điểm đó, quy tắc dây chuyền cổ điển cho công thức cần tìm, và theo @prop:esb-lipschitz đây là gradient yếu. Các phần tử của $D\Phi$ có giá trị tuyệt đối không vượt quá $M$, và bước thứ nhất cho ước lượng.

*Mọi hàm.* Cho $u_j \to u$ trong $W^{1,p}(U)$ với các $u_j$ như vậy. Theo ước lượng trên, $(u_j \circ \Phi)$ là một dãy Cauchy trong $W^{1,p}(V)$. Theo bước thứ nhất, $u_j \circ \Phi \to u \circ \Phi$ và $\nabla u_j \circ \Phi \to \nabla u \circ \Phi$ trong $L^p(V)$. Vậy công thức và ước lượng đúng cho $u$.
:::

::: check chk:esb-calculus
1. Cho $u \in H^1(U)$. Hàm $\nabla (u^2)$ là gì, và nó thuộc không gian nào nếu $u$ bị chặn?
2. Hãy tính đạo hàm yếu của $(\sin x)_+$ trên $(-\pi, \pi)$.
3. Cho $u \in H^1(U)$ với $\int_U \nabla u \cdot \nabla u_- \, dx \ge 0$. Suy ra điều gì về $\nabla u_-$?
:::

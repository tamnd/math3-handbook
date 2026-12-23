---
title: "Các siêu mặt là đủ"
source: content/G7-algebraic-varieties/04-dimension-of-varieties/07-vdim-hypersurface-model.md
source_hash: "57a50f87"
translator: agent
reviewed_by: ""
---

## Chiếu một đường cong không gian

Cho $\operatorname{char} k \ne 2$ và cho $X \subseteq \mathbb{A}^3$ là đường cong $y^2 = x + 1$, $z^2 = x - 1$. Chiếu nó đến một mặt phẳng bằng $(x, y, z) \mapsto (x, u)$ với $u = y + z$. Ta có $u^2 = 2x + 2yz$ và $(yz)^2 = x^2 - 1$. Vậy $(u^2 - 2x)^2 = 4(x^2 - 1)$, tức là
$$ u^4 - 4xu^2 + 4 = 0 . $$ {#eq:vdim-plane-model}
Trên $X$ ta có $(y + z)(y - z) = 2$, nên $u \ne 0$ và
$$ y = \tfrac12\Bigl( u + \frac2u \Bigr) , \qquad z = \tfrac12\Bigl( u - \frac2u \Bigr) . $$
Vậy không mất thông tin nào: đường cong không gian đẳng cấu với đường cong phẳng @eq:vdim-plane-model. Trong trường hợp tổng quát ta mất một chút trên một tập đóng nhỏ hơn. Nhưng mọi đa tạp bất khả quy đều song hữu tỉ với một siêu mặt.

## Các mở rộng tách được

Chứng minh dùng định lý phần tử nguyên thủy, và định lý này cần một mở rộng tách được. Đây là một ví dụ về điều có thể hỏng khi đặc số là $p$. Lấy đường thẳng có trường hàm $k(y)$, và cho $x = y^p$. Khi đó $x$ là một cơ sở siêu việt của $k(y)$ trên $k$, nhưng $k(y)$ không tách được trên $k(x)$. Cách chọn khác là $y$ thì tốt. Luôn có một cách chọn tốt.

::: lemma lem:vdim-separating (Một cơ sở siêu việt tách) {lean="none: Mathlib has separable extensions and transcendence bases, but not a separating transcendence basis chosen among the generators over a perfect field"}
Cho $k$ là một trường hoàn chỉnh và $K = k(a_1, \dots, a_m)$ là một trường mở rộng hữu hạn sinh. Khi đó một số phần tử trong các $a_i$ lập thành một cơ sở siêu việt của $K$ trên $k$ sao cho $K$ là một mở rộng tách được hữu hạn của trường mà chúng sinh ra trên $k$.
:::

::: proof
Quy nạp theo $m$. Với $m = 0$ lấy tập rỗng. Nếu $a_1, \dots, a_m$ độc lập đại số thì lấy tất cả chúng. Nếu không, cho $G \in k[T_1, \dots, T_m]$ là một đa thức khác không có bậc tổng cộng nhỏ nhất với $G(a_1, \dots, a_m) = 0$. Ta khẳng định rằng $\partial G/\partial T_i \ne 0$ với một $i$ nào đó.

Giả sử mọi đạo hàm riêng bằng $0$. Vì $G$ không là hằng, điều này không thể xảy ra với đặc số $0$. Với đặc số $p$ mọi số mũ trong $G$ chia hết cho $p$. Trường $k$ là hoàn chỉnh, nên mọi hệ số của $G$ là lũy thừa bậc $p$ (A5, @thm:sepn-perfect-fields). Do đó $G = H^p$ với một đa thức $H$ trên $k$. Khi đó $H(a_1, \dots, a_m) = 0$ và $H$ có bậc nhỏ hơn $G$, mâu thuẫn.

Cho $\partial G/\partial T_i \ne 0$, và cho $L$ là trường sinh trên $k$ bởi mọi $a_j$ với $j \ne i$. Đa thức $g(T) = G(a_1, \dots, T, \dots, a_m) \in L[T]$, với $T$ ở vị trí $i$, triệt tiêu tại $a_i$. Đạo hàm của nó tại $a_i$ là $(\partial G/\partial T_i)(a_1, \dots, a_m)$. Số này khác $0$, vì $\partial G/\partial T_i$ khác không và có bậc nhỏ hơn $G$. Vậy $a_i$ là một nghiệm đơn của $g$. Đa thức tối tiểu của $a_i$ trên $L$ là ước của $g$, nên $a_i$ cũng là một nghiệm đơn của nó, và $a_i$ tách được trên $L$. Theo quy nạp một số phần tử trong các $a_j$ với $j \ne i$ lập thành một cơ sở siêu việt của $L$ trên $k$ sao cho $L$ hữu hạn và tách được trên trường $E$ mà chúng sinh ra. Khi đó $K = L(a_i)$ hữu hạn và tách được trên $E$ (A5, @cor:sepn-separable-tower).
:::

Một trường đóng đại số là hoàn chỉnh (A5, @def:sepn-perfect), nên bổ đề đúng với $k$ của ta.

::: theorem thm:vdim-hypersurface-model (Mọi đa tạp song hữu tỉ với một siêu mặt) {lean="none: Mathlib has no birational equivalence of varieties and no primitive element theorem combined with a separating transcendence basis"}
Cho $X$ là một đa tạp tựa xạ ảnh bất khả quy có số chiều $r$. Khi đó $X$ song hữu tỉ với một siêu mặt bất khả quy trong $\mathbb{A}^{r + 1}$, và với một siêu mặt bất khả quy trong $\mathbb{P}^{r + 1}$.
:::

::: proof
Trường $K = k(X)$ hữu hạn sinh trên $k$. Theo @lem:vdim-separating có một cơ sở siêu việt $t_1, \dots, t_r$ của $K$ trên $k$ sao cho $K$ hữu hạn và tách được trên $E = k(t_1, \dots, t_r)$. Theo định lý phần tử nguyên thủy $K = E(u)$ với một $u \in K$ (A5, @thm:sepn-primitive-element).

Nhân đa thức tối tiểu của $u$ trên $E$ với một mẫu chung, và chia nó cho các nhân tử chung của các hệ số. Ta được một đa thức $G \in k[t_1, \dots, t_r][T]$ với $G(u) = 0$. Nó bất khả quy trên $E$, và các hệ số của nó không có nhân tử chung. Theo bổ đề Gauss nó bất khả quy trong $k[t_1, \dots, t_r, T]$. Vậy $Y = V(G) \subseteq \mathbb{A}^{r + 1}$ là một siêu mặt bất khả quy (@prop:avar-hypersurface).

Xét đồng cấu $k[t_1, \dots, t_r, T] \to K$ với $T \mapsto u$. Nếu $H$ nằm trong hạt nhân của nó thì $G$ là ước của $H$ trong $E[T]$, và theo bổ đề Gauss cũng trong $k[t_1, \dots, t_r, T]$. Vậy hạt nhân là $(G)$, và $k[Y]$ đẳng cấu với vành con $k[t_1, \dots, t_r, u]$ của $K$. Vành này có trường các thương $E(u) = K$. Vậy $k(Y) \cong k(X)$, và $X$ và $Y$ song hữu tỉ (@cor:mrat-birational). Với $\mathbb{P}^{r + 1}$ hãy lấy bao đóng xạ ảnh của $Y$, là một siêu mặt theo @cor:pvar-hypersurface-closure.
:::

Nói riêng, mọi đường cong bất khả quy song hữu tỉ với một đường cong phẳng. Định lý đưa nhiều câu hỏi về một điểm tổng quát của $X$ về một phương trình. Chương 5 dùng nó để chứng tỏ rằng phần lớn các điểm của một đa tạp là trơn. Nó không nói rằng $X$ đẳng cấu với một siêu mặt, và một cách chọn khác của $u$ có thể cho một siêu mặt khác. Đường thẳng và đường có điểm lùi $y^2 = x^3$ đều là các mô hình của đường cong có trường hàm $k(t)$, và chúng không đẳng cấu với nhau (@ex:avar-cusp).

::: check chk:vdim-hypersurface-model
1. Bạn được đường cong phẳng nào từ đường cong $y^2 = x + 1$, $z^2 = x - 1$ nếu bạn chiếu bằng $(x, y, z) \mapsto (y, z)$?
2. Cho $\operatorname{char} k = p$. Phần tử nào trong các phần tử $a_1 = t^p$ và $a_2 = t^{p + 1}$ của $k(t)$ lập thành một cơ sở siêu việt tách như trong @lem:vdim-separating?
3. Chứng minh của @thm:vdim-hypersurface-model dùng việc $K$ tách được trên $E$ ở đâu?
:::

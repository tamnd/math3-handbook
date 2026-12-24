---
title: "Dòng khả trường và dòng nguyên"
source: content/N20-geometric-measure-theory/08-currents/06-curr-integral.md
source_hash: "9786fb97"
translator: agent
reviewed_by: ""
---

Luồng của @ex:curr-spread không phải là một mặt. Với bài toán diện tích nhỏ nhất, ta muốn có các dòng sống trên các tập khả trường của Chương 4 và đếm các tấm bằng số nguyên.

## Các định nghĩa

::: definition def:curr-rectifiable (Dòng khả trường)
Cho $1 \le m \le n$. Một dòng $T \in \mathcal{D}_m(U)$ có giá compact là *khả trường* nếu có

- một tập $m$-khả trường $E \subset U$,
- một hàm đo được $\theta \colon E \to \{1, 2, 3, \dots\}$, gọi là *số bội*, với $\int_E \theta \, d\mathcal{H}^m < \infty$,
- một ánh xạ đo được $\tau$ trên $E$, gọi là *định hướng*, sao cho $\tau(x) = u_1 \wedge \dots \wedge u_m$ với một cơ sở trực chuẩn của $T_xE$ tại $\mathcal{H}^m$-hầu hết mọi $x$,

sao cho
$$ T(\omega) = \int_E \langle \omega, \tau \rangle \, \theta \, d\mathcal{H}^m \qquad \text{với } \omega \in \mathcal{D}^m(U) . $$ {#eq:curr-rectifiable}
Một dòng khả trường có số chiều $0$ là một tổng hữu hạn $\sum_i z_i [\![p_i]\!]$ với các số nguyên $z_i$.
:::

Một số sách gọi đối tượng này là dòng có số bội nguyên, và cho phép $\theta$ thực trong một dòng khả trường. Mặt phẳng $T_xE$ có hai định hướng, và $\tau$ chọn một trong hai. Vì $\theta \ge 1$ nên tập $E$ có độ đo hữu hạn.

Trường $\tau$ là đơn, nên $\lVert \tau \rVert = 1$. Theo tính duy nhất trong @prop:curr-finite-mass,
$$ \lVert T \rVert = \theta \, \mathcal{H}^m \llcorner E , \qquad \vec{T} = \tau , \qquad \mathbf{M}(T) = \int_E \theta \, d\mathcal{H}^m . $$ {#eq:curr-rectifiable-mass}
Vậy $T$ xác định $E$ sai khác một tập có độ đo không, và xác định $\theta$ và $\tau$ hầu khắp nơi.

Tổng của hai dòng khả trường là khả trường. Tại hầu hết mọi điểm thuộc cả hai tập, các mặt phẳng tiếp xúc bằng nhau (@cor:rcfb-locality). Vậy hai định hướng bằng nhau hoặc ngược nhau, và các số bội được cộng hoặc trừ. Những điểm mà chúng triệt tiêu nhau thì rời khỏi tập. Một tổng vô hạn các dòng khả trường có giá trong cùng một tập compact là khả trường nếu tổng các khối lượng hữu hạn.

::: definition def:curr-integral (Dòng nguyên)
Một **dòng nguyên** là một dòng khả trường $T$ có biên $\partial T$ cũng khả trường. Với $m = 0$, mọi dòng khả trường đều là dòng nguyên.
:::

Một dòng nguyên là chuẩn tắc. Định lý về biên của Chương 9 nói rằng điều kiện thứ hai yếu hơn ta tưởng: một dòng khả trường có biên với khối lượng hữu hạn là một dòng nguyên. Biên của một dòng nguyên là dòng nguyên, vì $\partial \partial T = 0$. Các mặt compact có định hướng và có biên cho ta các dòng nguyên. Các *xích đa diện* cũng vậy. Đó là các tổng hữu hạn $\sum_i z_i [\![\sigma_i]\!]$ của các đơn hình có định hướng, có số chiều $m$, với $z_i$ nguyên.

## Ảnh

::: proposition prop:curr-rectifiable-image (Ảnh của dòng khả trường) {lean="none: Mathlib has no currents and no rectifiable sets"}
Cho $T \in \mathcal{D}_m(\mathbb{R}^n)$ với $m \ge 1$ là khả trường với $\mathbf{M}(\partial T) < \infty$, được cho bởi $E, \theta, \tau$. Cho $f \colon \mathbb{R}^n \to \mathbb{R}^p$ là Lipschitz. Khi đó
$$ f_\# T(\omega) = \int_E \langle \omega \circ f, \, \Lambda_m(d^E f) \, \tau \rangle \, \theta \, d\mathcal{H}^m , $$ {#eq:curr-rectifiable-image}
và $f_\# T$ là khả trường. Hầu hết mọi điểm $y$ của tập ứng với nó nằm trong $f(E)$, và số bội tại đó là $\big| \sum_x \pm \theta(x) \big|$ lấy trên các $x \in E$ có $f(x) = y$. Ảnh của một dòng nguyên là một dòng nguyên.
:::

::: proof
Nếu $p < m$ thì $\mathbb{R}^p$ không có $m$-dạng nào và không có $m$-vectơ nào ngoài $0$, và cả hai vế bằng $0$. Giả sử $p \ge m$.

*Các mảnh phẳng.* Cho $\varphi \in C_c^\infty(\mathbb{R}^m)$ và đặt $S = [\![\mathbb{R}^m]\!] \llcorner \varphi$, một dòng chuẩn tắc. Cho $g \colon \mathbb{R}^m \to \mathbb{R}^p$ là Lipschitz, với các hàm được làm trơn $g_j$. Với các hàm này, $g_{j\#} S(\omega) = \int \varphi \, \langle \omega \circ g_j, \partial_1 g_j \wedge \dots \wedge \partial_m g_j \rangle \, dy$. Các đạo hàm của $g_j$ là các đạo hàm được làm trơn của $g$ (@thm:lipf-rademacher). Vậy chúng bị chặn, và theo @prop:lsp-mollify trên các hình cầu, một dãy con hội tụ hầu khắp nơi tới các đạo hàm của $g$. Vậy theo hội tụ bị trội,
$$ g_\# S(\omega) = \int_{\mathbb{R}^m} \varphi \, \langle \omega \circ g, \, \partial_1 g \wedge \dots \wedge \partial_m g \rangle \, dy . $$ {#eq:curr-flat-piece}

*Công thức.* Cho $K = K_i$ là một mảnh của $E$ trong @lem:rcfb-pieces, nằm trong ảnh của một ánh xạ đồ thị $g$. Mở rộng hàm của đồ thị thành một hàm Lipschitz trên $\mathbb{R}^m$, sao cho $g$ vẫn là đơn ánh. Theo công thức diện tích, $T \llcorner K$ là phép lấy tích phân như trong @eq:curr-flat-piece, với $\rho = \pm \theta \circ g \in L^1(\mathbb{R}^m)$ thay cho $\varphi$, và $\rho = 0$ ở ngoài $g^{-1}(K)$. Lấy $\varphi_j \in C_c^\infty(\mathbb{R}^m)$ với $\varphi_j \to \rho$ trong $L^1$, và $N_j = g_\#([\![\mathbb{R}^m]\!] \llcorner \varphi_j)$. Khi đó $\mathbf{M}(N_j - T \llcorner K) \to 0$. Theo @prop:curr-lipschitz-image, $f_\# N_j = (f \circ g)_\#([\![\mathbb{R}^m]\!] \llcorner \varphi_j)$. Dùng @eq:curr-flat-piece cho $f \circ g$ và cho $j \to \infty$. Theo @eq:rcfb-chain, $f_\# N_j(\omega)$ hội tụ tới vế phải của @eq:curr-rectifiable-image với $K$ thay cho $E$. Các tổng hữu hạn theo $i$ xấp xỉ $T$ theo khối lượng. Vậy có các dòng chuẩn tắc $N$ có giá trong cùng một tập compact, với $\mathbf{M}(T - N)$ nhỏ tùy ý, sao cho $f_\# N(\omega)$ gần tùy ý với vế phải của @eq:curr-rectifiable-image. Vì $T - N$ là chuẩn tắc nên $|f_\# T(\omega) - f_\# N(\omega)| \le \operatorname{Lip}(f)^m \, \mathbf{M}(T - N) \sup \lVert \omega \rVert$. Điều này chứng minh công thức.

*Số bội.* Các điểm có $J^E f = 0$ không thêm gì vào @eq:curr-rectifiable-image. Tại các điểm khác, $\Lambda_m(d^E f) \tau = J^E f \, \zeta$ với một $m$-vectơ đơn có độ dài đơn vị $\zeta(x)$ của mặt phẳng $d^E f(T_xE)$. Theo @thm:rcfb-area,
$$ f_\# T(\omega) = \int_{f(E)} \Big\langle \omega(y), \, \sum_{x \in E, \, f(x) = y} \theta(x) \zeta(x) \Big\rangle \, d\mathcal{H}^m(y) , $$ {#eq:curr-image-sum}
và tổng là hữu hạn với hầu hết mọi $y$. Tập $F = f(E)$ khả trường với $\mathcal{H}^m(F) < \infty$. Ta khẳng định rằng với hầu hết mọi $y \in F$, mọi $x$ trong tổng có $\zeta(x) = \pm \tau_F(y)$, trong đó $\tau_F$ là một định hướng của $F$. Phủ $F$, sai khác một tập có độ đo không, bằng các mảnh $K'_1, K'_2, \dots$ nằm trong các đồ thị lớp $C^1$, ký hiệu $G'_l$. Với một mảnh $K = g(A)$ của $E$, hầu hết mọi $u \in A \cap (f \circ g)^{-1}(K'_l)$ là một điểm mật độ của tập này mà tại đó $f \circ g$ khả vi. Các tỉ sai phân dọc theo tập này cho thấy đạo hàm biến vào mặt phẳng tiếp xúc của $G'_l$, và mặt phẳng này là $T_yF$ với hầu hết mọi $y \in K'_l$. Các $x$ ngoại lệ có $J^E f(x) > 0$ tạo thành một tập có độ đo không, và ảnh của chúng cũng vậy, theo công thức diện tích. Các số chiều bằng nhau, nên $\zeta(x)$ là một định hướng của $T_yF$.

Vậy tổng trong @eq:curr-image-sum là một bội nguyên $z(y) \tau_F(y)$ với $z(y) = \sum_x \pm \theta(x)$. Tập mà trên đó $z \ne 0$, số bội $|z|$ và định hướng $\pm \tau_F$ cho ta một dòng khả trường. Nếu $T$ là dòng nguyên thì $\partial f_\# T = f_\# \partial T$ là khả trường theo cùng kết quả này, và với $m = 1$ nó là một tổng hữu hạn các điểm.
:::

Nếu $T$ khả trường thì $[\![0, 1]\!] \times T$ khả trường, với tập $[0, 1] \times E$, định hướng $\partial_t \wedge \tau$ và cùng số bội. Điều này suy ra từ công thức diện tích cho các ánh xạ $(t, u) \mapsto (t, g(u))$.

::: corollary cor:curr-integral-cone (Nón trên các dòng nguyên) {lean="none: Mathlib has no currents"}
Cho $m \ge 1$ và cho $T \in \mathcal{D}_m(\mathbb{R}^n)$ là một dòng nguyên có $\partial T = 0$. Khi đó mọi nón $C_a(T)$ là một dòng nguyên, có biên là $T$.
:::

::: proof
Theo @eq:curr-product-boundary, biên của $[\![0, 1]\!] \times T$ là $[\![1]\!] \times T - [\![0]\!] \times T$. Vậy dòng khả trường này là một dòng nguyên. Ảnh $C_a(T)$ của nó là một dòng nguyên theo @prop:curr-rectifiable-image, nếu ta thay đổi $h$ ở xa giá để nó trở thành Lipschitz. Biên là $T$ theo @cor:curr-cone.
:::

::: check chk:curr-integral
1. Đưa ra $E$, $\theta$ và $\tau$ cho $\partial([\![p, q, r_1]\!] + [\![p, q, r_2]\!] + [\![p, q, r_3]\!])$ trong @ex:curr-triangles.
2. Với một đường tròn $S$, dòng $\frac12 [\![S]\!]$ có phải là dòng chuẩn tắc không? Nó có phải là dòng nguyên không?
3. Phép chiếu một đường tròn lên một đường thẳng cho ảnh $0$. Tổng nào trong @eq:curr-image-sum cho thấy điều này?
:::

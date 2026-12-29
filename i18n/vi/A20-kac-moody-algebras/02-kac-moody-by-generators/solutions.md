---
title: "Lời giải"
source: content/A20-kac-moody-algebras/02-kac-moody-by-generators/solutions.md
source_hash: "e0837d09"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:kmal-opening
Bằng ma trận, $[e_1, e_2] = E_{13}$ và $[E_{32}, E_{13}] = -E_{12} = -e_1$. Bằng các quy tắc, $[f_2, [e_1, e_2]] = [[f_2, e_1], e_2] + [e_1, [f_2, e_2]] = [e_1, -h_2] = [h_2, e_1] = a_{21} e_1 = -e_1$.
:::

::: answer chk:kmal-realization

1. Với $2I_n$, hạng bằng $n$, nên $\dim \mathfrak{h} = n$. Với một ma trận afin không phân tích được cỡ $n$, hạng bằng $n - 1$, nên $\dim \mathfrak{h} = n + 1$. Với $(2, -3; -3, 2)$, định thức bằng $-5$, nên $\dim \mathfrak{h} = 2$.
2. Các bội của $K = (0, 0, 1)$, và chỉ các bội ấy: hạt nhân của $\psi$ có chiều $n - \operatorname{rank} A = 1$, và nó chứa $K$.
:::

::: answer chk:kmal-big
Theo quy tắc 3, $e_1(v_1) = v_1 \otimes e_1(1) + \alpha_1^\vee(1) = l$ và $e_1(v_2) = 0$. Vậy $e_1(v_2 \otimes v_1) = v_2 \otimes e_1(v_1) = l\, v_2$. Từ $v_2$ có trọng $\lambda - \alpha_2$, nên $e_1(v_1 \otimes v_2) = v_1 \otimes e_1(v_2) + \alpha_1^\vee(v_2) = (l - a_{12})\, v_2$.
:::

::: answer chk:kmal-algebra

1. Theo @prop:kmal-centre, các số chiều là $2 - 2 = 0$, $2 - 1 = 1$ và $2 - 2 = 0$.
2. Các phần tử $\alpha_1^\vee, \alpha_2^\vee, d$ tạo thành một cơ sở của $\mathfrak{h}$, nên $\mathfrak{h} = \mathfrak{h}' \oplus \mathbb{C}d$. Cùng với @eq:kmal-triangular và @prop:kmal-derived, ta được $\mathfrak{g}(A) = \mathfrak{g}'(A) \oplus \mathbb{C}d$.
:::

::: answer chk:kmal-recognition

1. Ma trận Cartan của $A_1 \times A_1$ là $C = 2I_2$, nên $A = C^T = 2I_2$.
2. Điều kiện ấy làm cho các $h_i$ độc lập tuyến tính, và cho $\operatorname{rank} C^T = n$, để $\dim H = n = 2n - \operatorname{rank} C^T$.
:::

::: answer chk:kmal-serre
Hệ thức là $(\operatorname{ad} e_1)^4 e_2 = 0$. Theo nhận xét sau @thm:kmal-serre, $k\alpha_1 + \alpha_2$ là một nghiệm với đúng bốn giá trị $k = 0, 1, 2, 3$.
:::

::: answer chk:kmal-ideals
Theo @cor:kmal-simple: $(2)$ cho $\mathfrak{sl}_2$, đơn. Ma trận của $\mathfrak{sl}_3$ không phân tích được và có định thức $3$, nên đại số đơn. $2I_2$ phân tích được, nên đại số không đơn. $(2, -2; -2, 2)$ có định thức $0$, nên đại số không đơn. $(2, -3; -3, 2)$ không phân tích được và có định thức $-5$, nên đại số đơn.
:::

::: answer chk:kmal-examples
Chiều của $\mathfrak{r} \cap \tilde{\mathfrak{g}}_\alpha$ bằng chiều trong đại số tự do trừ đi bội: $2 - 1 = 1$ với $(2, 4)$, $5 - 4 = 1$ với $(3, 4)$, và $8 - 6 = 2$ với $(4, 4)$.
:::

::: answer chk:kmal-next

1. @prop:kmal-locally-nilpotent: mệnh đề này làm cho $\exp(\operatorname{ad} e_i)$ và $\exp(\operatorname{ad} f_i)$ là các tổng hữu hạn trên mỗi phần tử.
2. Chương trình chỉ quyết định từng bậc cho tới chiều cao $12$. Chiều vô hạn là một khẳng định về mọi bậc, và khẳng định ấy cần một chứng minh cho mọi chiều cao.
:::

## Bài tập

::: solution exr:kmal-realization-a2
Định thức bằng $3$, nên $\dim \mathfrak{h} = 2$ và $E$ rỗng. Lấy $\mathfrak{h} = \mathbb{C}^2$ gồm các hàng, $\alpha_1^\vee = (2, -1)$, $\alpha_2^\vee = (-1, 2)$, và $\alpha_1, \alpha_2$ là hai dạng tọa độ. Khi đó $\langle \alpha_i^\vee, \alpha_j \rangle = a_{ij}$. Trong mọi thể hiện, các đối nghiệm tạo thành một cơ sở của $\mathfrak{h}$, và một đẳng cấu phải biến $\alpha_i^\vee$ thành $\beta_i^\vee$, nên đẳng cấu ấy duy nhất.
:::

::: solution exr:kmal-jacobi
Vì $\operatorname{ad} h$ là một phép suy dẫn, $[h, [e_1, e_2]] = [[h, e_1], e_2] + [e_1, [h, e_2]] = \langle \alpha_1, h \rangle [e_1, e_2] + \langle \alpha_2, h \rangle [e_1, e_2]$.
:::

::: solution exr:kmal-omega-order
Trên các phần tử sinh, $e_i \mapsto -f_i \mapsto e_i$, $f_i \mapsto -e_i \mapsto f_i$ và $h \mapsto -h \mapsto h$. Một đồng cấu giữ nguyên các phần tử sinh là ánh xạ đồng nhất, nên $\omega^2 = 1$. Đại số con $\mathfrak{n}_+$ được sinh bởi các $e_i$, nên $\omega(\mathfrak{n}_+)$ được sinh bởi các $-f_i$ và bằng $\mathfrak{n}_-$.
:::

::: solution exr:kmal-degree-11
Trong đại số tự do $\tilde{\mathfrak{n}}_+$, bậc $\alpha_1 + \alpha_2$ được sinh bởi $[e_1, e_2]$. Nếu $a_{12} = 0$ thì $[e_1, e_2] = 0$ theo @thm:kmal-serre. Nếu $a_{12} \neq 0$ thì $[f_1, [e_1, e_2]] = [[f_1, e_1], e_2] = -[\alpha_1^\vee, e_2] = -a_{12} e_2 \neq 0$, nên $[e_1, e_2] \neq 0$.
:::

::: solution exr:kmal-blocks
Cho $A_1$ và $A_2$ có cỡ $n_1, n_2$ và hạng $\ell_1, \ell_2$, với các thể hiện $\mathfrak{h}_1$ và $\mathfrak{h}_2$. Trên $\mathfrak{h} = \mathfrak{h}_1 \oplus \mathfrak{h}_2$, mở rộng mỗi nghiệm bằng $0$ trên hạng tử trực tiếp kia. Các nghiệm và các đối nghiệm vẫn độc lập tuyến tính, phép ghép cặp cho $A$, và $\dim \mathfrak{h} = 2n_1 - \ell_1 + 2n_2 - \ell_2 = 2n - \operatorname{rank} A$. Trong $\mathfrak{g} = \mathfrak{g}(A_1) \oplus \mathfrak{g}(A_2)$, các phần tử sinh thỏa @eq:kmal-relations, vì các móc giữa hai hạng tử bằng $0$ và mỗi nghiệm triệt tiêu trên $\mathfrak{h}_k$ kia. Chúng sinh ra $\mathfrak{g}$.

Cho $I \neq 0$ là một iđêan của $\mathfrak{g}$. Theo @lem:kmal-weight-parts, nó là tổng các thành phần trọng của nó. Nếu $I \subseteq \mathfrak{h}$ thì $I \cap \mathfrak{h} \neq 0$. Nếu không, $I$ có một vectơ trọng $x \neq 0$ với trọng $\alpha \neq 0$. Các trọng khác không của $\mathfrak{g}(A_1)$ nằm trong bao tuyến tính của các nghiệm của nó, các trọng khác không của $\mathfrak{g}(A_2)$ nằm trong bao tuyến tính của các nghiệm còn lại. Hai bao tuyến tính này có giao bằng $0$. Vậy $x$ nằm trong một hạng tử, chẳng hạn $\mathfrak{g}(A_1)$. Khi đó $I \cap \mathfrak{g}(A_1)$ là một iđêan khác không của $\mathfrak{g}(A_1)$, nên nó có giao khác không với $\mathfrak{h}_1$ theo @sec:kmal-algebra. Bây giờ @prop:kmal-recognition cho $\mathfrak{g}(A) \cong \mathfrak{g}$.
:::

::: solution exr:kmal-centralizer
Viết $x = \sum_\alpha x_\alpha$ với $x_\alpha \in \mathfrak{g}_\alpha$. Khi đó $[h, x] = \sum_\alpha \langle \alpha, h \rangle x_\alpha$. Nếu tổng này bằng $0$ với mọi $h$ thì $\langle \alpha, h \rangle x_\alpha = 0$ với mỗi $\alpha$, vì tổng là tổng trực tiếp. Với $\alpha \neq 0$, chọn $h$ sao cho $\langle \alpha, h \rangle \neq 0$. Vậy $x = x_0 \in \mathfrak{g}_0 = \mathfrak{h}$.
:::

::: solution exr:kmal-centre-derived
Theo @prop:kmal-centre, $\mathfrak{c}$ là hạt nhân của $\psi(h) = (\langle h, \alpha_j \rangle)_j$. Phần 3 của chứng minh của @prop:kmal-realization cho thấy $\dim \mathfrak{c} = n - \operatorname{rank} A = \dim (\mathfrak{h}' \cap \mathfrak{c})$, nên $\mathfrak{c} \subseteq \mathfrak{h}'$. Theo @prop:kmal-derived, $\mathfrak{h}' \subseteq \mathfrak{g}'(A)$.
:::

::: solution exr:kmal-free-dims
Với $(a, 0)$ và $a \ge 2$, tổng bằng $\frac{1}{a}\sum_{d \mid a} \mu(d) = 0$, và tương tự với $(0, b)$ và $b \ge 2$. Các giá trị còn lại là $(1, 0) = (0, 1) = 1$, $(1, 1) = 1$, $(2, 1) = (1, 2) = 1$, $(3, 1) = (1, 3) = 1$, $(2, 2) = \frac{1}{4}(6 - 2) = 1$, $(4, 1) = (1, 4) = 1$ và $(3, 2) = (2, 3) = \frac{1}{5} \cdot 10 = 2$. Bằng tay: $[x, x] = 0$, nên bậc $(2, 0)$ bằng $0$; bậc $(1, 1)$ được sinh bởi $[x, y]$; trong bậc $(2, 1)$, các móc $[x, [x, y]]$, $[y, [x, x]] = 0$ và $[[x, y], x] = -[x, [x, y]]$ sinh ra một đường thẳng, và đường thẳng ấy khác $0$ theo công thức.
:::

::: solution exr:kmal-transpose
Theo @exr:kmal-degree-11, bậc $(1, 1)$ có chiều $1$ trong cả hai đại số. Bậc $(2, 1)$ được sinh bởi $(\operatorname{ad} e_1)^2 e_2$, và theo nhận xét sau @thm:kmal-serre, phần tử này khác không khi và chỉ khi $2 \le -a_{12}$. Với $A$ ta có $-a_{12} = 1$, với $A^T$ ta có $-a_{12} = 2$. Hai đại số đẳng cấu vì $A^T$ là $A$ sau khi đổi chỗ hai chỉ số: @prop:kmal-recognition áp dụng cho $\mathfrak{g}(A)$ với các phần tử sinh $e_2, e_1, f_2, f_1$ cho $\mathfrak{g}(A^T) \cong \mathfrak{g}(A)$. Các bậc $(p, q)$ và $(q, p)$ đổi chỗ cho nhau.
:::

::: solution exr:kmal-serre-sharp
Nếu $a_{12} = 0$ thì đã có $[e_1, e_2] = 0$. Nếu $a_{12} = -1$ thì @thm:kmal-serre cho $(\operatorname{ad} e_1)^2 e_2 = 0$. Nếu $a_{12} \le -2$ thì nhận xét sau @thm:kmal-serre cho $x_2 \neq 0$.
:::

::: solution exr:kmal-leibniz
Với $N = 1$, công thức nói rằng $D$ là một phép suy dẫn. Nếu công thức đúng với $N$, áp dụng $D$ cho mỗi số hạng: $D[D^p y, D^{N-p} z] = [D^{p+1} y, D^{N-p} z] + [D^p y, D^{N-p+1} z]$, và $\binom{N}{p-1} + \binom{N}{p} = \binom{N+1}{p}$ cho công thức với $N + 1$. Các phần tử bị một lũy thừa nào đó của $D$ triệt tiêu tạo thành một không gian con, và theo công thức với $N = P + R - 1$, chúng tạo thành một đại số con. Đại số con này chứa tập sinh, nên nó là toàn bộ $\mathfrak{g}$.
:::

::: solution exr:kmal-compute
Chương trình cho bảng của @sec:kmal-examples. Với $a = 4$, chương trình cho $\operatorname{mult}(2, 2) = 1$ và $\operatorname{mult}(3, 3) = 3$. Với $(2, 2)$, bạn có thể kiểm tra bằng tay như trong @ex:kmal-hyperbolic-22: $[f_1, [e_2, x_2]] = 6[e_2, [e_1, e_2]] \neq 0$.
:::

::: solution exr:kmal-diagram-auto
Bộ ba $(\mathfrak{h}, \{\alpha_{\sigma(i)}\}, \{\alpha_{\sigma(i)}^\vee\})$ là một thể hiện của $(a_{\sigma(i)\sigma(j)}) = A$. Theo @prop:kmal-realization, có một song ánh tuyến tính $\phi$ của $\mathfrak{h}$ sao cho $\phi(\alpha_i^\vee) = \alpha_{\sigma(i)}^\vee$ và $\langle \phi(h), \alpha_{\sigma(i)} \rangle = \langle h, \alpha_i \rangle$. Khi đó quy tắc $e_i \mapsto e_{\sigma(i)}$, $f_i \mapsto f_{\sigma(i)}$, $h \mapsto \phi(h)$ tôn trọng @eq:kmal-relations, nên nó định nghĩa một tự đồng cấu của $\tilde{\mathfrak{g}}(A)$, và $\sigma^{-1}$ cùng $\phi^{-1}$ cho nghịch đảo của nó. Nó biến $\mathfrak{h}$ lên $\mathfrak{h}$, nên nó biến $\mathfrak{r}$ lên $\mathfrak{r}$ và cảm sinh một tự đẳng cấu của $\mathfrak{g}(A)$. Tự đẳng cấu này biến tập các $e_i, f_i$ thành chính nó, nên theo @prop:kmal-derived nó biến $\mathfrak{g}'(A)$ lên chính nó.
:::

::: solution exr:kmal-graded-ideals
Làm theo chứng minh của @prop:kmal-ideals, với các bậc thay cho các trọng. Nếu $I \subseteq \mathfrak{h}'$ thì $[h, e_i] = \langle \alpha_i, h \rangle e_i$ nằm trong phần của $I$ ở bậc $\alpha_i$, và phần này bằng $0$, nên $h \in \mathfrak{c}$. Nếu không, $I$ có một phần khác không ở một bậc $\pm\alpha \neq 0$. Các móc với các $f_k$ hoặc các $e_k$ vẫn nằm trong $I$, vì các phần tử này nằm trong $\mathfrak{g}'(A)$, và @lem:kmal-vacuum đúng trong $\mathfrak{g}(A)$. Vậy ta đi tới một $e_i$ hoặc $f_i$ nào đó, rồi tới $\alpha_i^\vee$, và tới mọi phần tử sinh nhờ tính không phân tích được. Với $(2, -2; -2, 2)$, iđêan của đại số vòng sinh bởi $t - 1$ trong @pit:kmal-derived-ideals không phải là tổng các phần của nó ở các bậc, nên bài tập không nói gì về iđêan ấy.
:::

::: solution exr:kmal-two-generators
Gọi $S$ là đại số con sinh bởi các $e_i$ và $f$. Nó chứa $[e_i, f] = \alpha_i^\vee$, nên nó ổn định dưới $\operatorname{ad}\mathfrak{h}'$. Trên bao tuyến tính của các $f_j$, $\operatorname{ad}\alpha_i^\vee$ là chéo với $f_j \mapsto -a_{ij} f_j$, nên $f_j$ là một vectơ trọng của $\mathfrak{h}'$ có trọng là cột $j$ của $A$ đổi dấu. Hai cột $j \neq k$ khác nhau: cột $j$ có $2$ ở hàng $j$, còn cột $k$ có $a_{jk} \le 0$ ở đó. Vậy các $f_j$ có các trọng đôi một khác nhau đối với $\mathfrak{h}'$, và phần 2 của @lem:kmal-weight-parts, áp dụng cho bao tuyến tính của các $f_j$ và không gian con $S \cap \operatorname{span}(f_j)$ của nó, đặt mỗi $f_j$ vào $S$. Theo @prop:kmal-derived, $S = \mathfrak{g}'(A)$.
:::

::: solution exr:kmal-lean
Với $i \neq j$, `(-A i j).toNat` là $-a_{ij} \ge 0$, và $(\operatorname{ad} E_i)^{-a_{ij}}[E_i, E_j] = (\operatorname{ad} E_i)^{1 - a_{ij}} E_j$. Với $i = j$, phần tử ấy là $(\operatorname{ad} E_i)^0 [E_i, E_i] = 0$. Trong `Matrix.ToLieAlgebra`, các hệ thức là $[H_i, E_j] = a_{ij} E_j$, $[H_i, F_j] = -a_{ij} F_j$, $[E_i, F_j] = \delta_{ij} H_i$, $[H_i, H_j] = 0$ và các hệ thức Serre. Xét phép gán $E_i \mapsto e_i$, $F_i \mapsto f_i$, $H_i \mapsto \alpha_i^\vee$. Bốn hệ thức đầu đúng theo @eq:kmal-relations với $h = \alpha_i^\vee$, và các hệ thức Serre đúng theo @thm:kmal-serre. Ảnh là đại số con sinh bởi các $e_i$ và $f_i$, và theo @prop:kmal-derived đại số con ấy là $\mathfrak{g}'(A)$.
:::

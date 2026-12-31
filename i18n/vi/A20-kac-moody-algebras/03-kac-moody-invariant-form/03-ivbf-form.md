---
title: "Dạng trên đại số"
source: content/A20-kac-moody-algebras/03-kac-moody-invariant-form/03-ivbf-form.md
source_hash: "053c76ae"
translator: agent
reviewed_by: ""
---

Tính bất biến buộc các giá trị của dạng ở từng bậc. Ta chứng minh rằng các giá trị bị buộc ấy khớp với nhau, và rằng dạng thu được không suy biến.

Cho $A$ đối xứng hóa được như trong @sec:ivbf-cartan, với $D$ và $\mathfrak{h}''$ đã chọn, và đặt $\mathfrak{g} = \mathfrak{g}(A)$. Với $j \in \mathbb{Z}$, cho $\mathfrak{g}_j$ là tổng của các $\mathfrak{g}_\alpha$ với $\operatorname{ht}(\alpha) = j$. Vậy $\mathfrak{g}_0 = \mathfrak{h}$ và $[\mathfrak{g}_j, \mathfrak{g}_k] \subseteq \mathfrak{g}_{j+k}$. Vì $\mathfrak{n}_+$ là bao tuyến tính của các móc $[e_{i_1}, [e_{i_2}, \dots, e_{i_k}]]$ (@sec:kmal-big), ta có $\mathfrak{g}_j = [\mathfrak{g}_1, \mathfrak{g}_{j-1}]$ và $\mathfrak{g}_{-j} = [\mathfrak{g}_{-1}, \mathfrak{g}_{-j+1}]$ với $j \ge 2$. Đặt $\mathfrak{g}(N) = \bigoplus_{|j| \le N} \mathfrak{g}_j$.

::: theorem thm:ivbf-form (Dạng bất biến) {lean="none: planned for Math3/A20/Ch03Form.lean, which is not written yet"}
Có duy nhất một dạng song tuyến bất biến $(\cdot \mid \cdot)$ trên $\mathfrak{g}(A)$ có thu hẹp trên $\mathfrak{h}$ là dạng của @prop:ivbf-cartan. Dạng ấy đối xứng, và:

1. $(\mathfrak{g}_\alpha \mid \mathfrak{g}_\beta) = 0$ trừ khi $\alpha + \beta = 0$, và $(e_i \mid f_j) = \delta_{ij}\varepsilon_i$;
2. dạng ấy không suy biến, và với mỗi nghiệm $\alpha$, nó đặt $\mathfrak{g}_\alpha$ và $\mathfrak{g}_{-\alpha}$ đối ngẫu với nhau.
:::

::: definition def:ivbf-standard (Dạng bất biến chuẩn) {lean="none: planned for Math3/A20/Ch03Form.lean, which is not written yet"}
Dạng của @thm:ivbf-form là **dạng bất biến chuẩn** của $\mathfrak{g}(A)$ ứng với cách chọn $D$ và $\mathfrak{h}''$.
:::

Phần duy nhất của định lý chỉ cố định dạng trên $\mathfrak{h}$ và không đòi gì khác, kể cả tính đối xứng. Ta chỉ được chọn tự do $D$ và $\mathfrak{h}''$.

::: proof
*Trọng.* Cho $\varphi$ là một dạng song tuyến bất biến bất kỳ, $x \in \mathfrak{g}_\alpha$, $y \in \mathfrak{g}_\beta$ và $h \in \mathfrak{h}$. Khi đó $-\langle \alpha, h \rangle \varphi(x, y) = \varphi([x, h], y) = \varphi(x, [h, y]) = \langle \beta, h \rangle \varphi(x, y)$. Vậy $\varphi(x, y) = 0$ trừ khi $\alpha + \beta = 0$.

*Tính duy nhất.* Cho $\psi$ là hiệu của hai dạng như vậy. Dạng $\psi$ bất biến và bằng $0$ trên $\mathfrak{h} \times \mathfrak{h}$. Chọn $h$ sao cho $\langle \alpha_i, h \rangle \ne 0$. Khi đó $\langle \alpha_i, h \rangle \psi(e_i, f_i) = \psi([h, e_i], f_i) = \psi(h, \alpha_i^\vee) = 0$, và theo cùng cách $\psi(f_i, e_i) = 0$. Với $\operatorname{ht}(\alpha) \ge 2$, một phần tử của $\mathfrak{g}_\alpha$ là một tổng các móc $[e_i, x_i]$, và $\psi([e_i, x_i], y) = \psi(e_i, [x_i, y])$ với $[x_i, y] \in \mathbb{C}f_i$. Vậy $\psi(\mathfrak{g}_\alpha, \mathfrak{g}_{-\alpha}) = 0$, và theo cùng cách $\psi(\mathfrak{g}_{-\alpha}, \mathfrak{g}_\alpha) = 0$. Cùng với bước về trọng, ta được $\psi = 0$.

*Sự tồn tại.* Ta dựng các dạng trên $\mathfrak{g}(N)$, mỗi dạng mở rộng dạng trước, với tính chất $P(N)$:

- (a) dạng đối xứng, trùng với dạng của @prop:ivbf-cartan trên $\mathfrak{h}$, và $(\mathfrak{g}_\alpha \mid \mathfrak{g}_\beta) = 0$ trừ khi $\alpha + \beta = 0$;
- (b) $([x, y] \mid z) = (x \mid [y, z])$ với $x \in \mathfrak{g}_i$, $y \in \mathfrak{g}_j$, $z \in \mathfrak{g}_k$ sao cho $|i|, |j|, |k|, |i + j|, |j + k| \le N$.

Theo (a), cả hai vế của (b) bằng không trừ khi $i + j + k = 0$, và khi đó $|i + j| = |k|$ và $|j + k| = |i|$.

Với $N = 1$, đặt $(e_i \mid f_j) = (f_j \mid e_i) = \delta_{ij}\varepsilon_i$ và đặt dạng bằng $0$ trên các cặp phần tử thuần nhất có tổng hai bậc khác $0$. Trong (b), ba bậc là $1, -1, 0$ theo một thứ tự nào đó, hoặc cả ba bằng $0$, và trong trường hợp sau cả hai vế bằng $0$. Vậy cho $x, y, z$ là $e_i, f_j, h$ theo một thứ tự nào đó. Theo @eq:ivbf-cartan, cả hai vế của (b) bằng $\delta_{ij}\varepsilon_i\langle \alpha_i, h \rangle$ với các thứ tự $(e_i, f_j, h)$, $(f_j, h, e_i)$, $(h, e_i, f_j)$, và bằng số đối của số ấy với ba thứ tự còn lại. Chẳng hạn $([e_i, f_j] \mid h) = \delta_{ij}(\alpha_i^\vee \mid h)$ và $(e_i \mid [f_j, h]) = \langle \alpha_j, h \rangle (e_i \mid f_j)$.

Bây giờ cho $N \ge 2$, và giả sử dạng trên $\mathfrak{g}(N - 1)$ thỏa $P(N - 1)$. Lấy $s \in \mathfrak{g}_c$, $t \in \mathfrak{g}_d$, $u \in \mathfrak{g}_{-a}$, $v \in \mathfrak{g}_{-b}$ với $a, b, c, d \ge 1$ và $a + b = c + d = N$. Mỗi số trong bốn số
$$ \begin{aligned} V_1 &= ([[s, t], u] \mid v), & V_2 &= -([[s, t], v] \mid u), \\ V_3 &= (s \mid [t, [u, v]]), & V_4 &= -(t \mid [s, [u, v]]) \end{aligned} $$ {#eq:ivbf-four}
đều đã xác định, vì mỗi số ghép cặp hai bậc có giá trị tuyệt đối nhỏ hơn $N$. Chúng là bốn cách tính “$([s, t] \mid [u, v])$” bằng một bước dùng tính bất biến. Ta chỉ ra rằng chúng bằng nhau. Theo đồng nhất thức Jacobi,
$$ V_1 = ([s, [t, u]] \mid v) - ([t, [s, u]] \mid v) = (s \mid [[t, u], v]) - (t \mid [[s, u], v]), $$
theo (b) với $N - 1$: các bậc là $c$, $d - a$, $-b$ và $d$, $c - a$, $-b$, và các tổng $b$ và $c$, hoặc $b$ và $d$, đều không quá $N - 1$. Ngoài ra $V_3 = (s \mid [[t, u], v]) + (s \mid [u, [t, v]])$. Với $w = [s, u]$, ba lần dùng (b) với $N - 1$ và tính đối xứng cho
$$ (s \mid [u, [t, v]]) = (w \mid [t, v]) = -(w \mid [v, t]) = -([w, v] \mid t) = -(t \mid [[s, u], v]) . $$
Vậy $V_1 = V_3$. Áp dụng cùng đẳng thức ấy cho $(s, t, v, u)$ ta được $V_2 = V_3$, và cho $(t, s, u, v)$ ta được $V_1 = V_4$.

Bây giờ cho $x \in \mathfrak{g}_N$ và $y \in \mathfrak{g}_{-N}$, và viết $x = \sum_p [s_p, t_p]$ và $y = \sum_q [u_q, v_q]$ với các thừa số như trên. Định nghĩa
$$ (x \mid y) = (y \mid x) = \sum_q ([x, u_q] \mid v_q) . $$
Theo $V_1 = V_3$, số này bằng $\sum_p (s_p \mid [t_p, y])$. Tổng thứ nhất không phụ thuộc vào cách viết $x$, và tổng thứ hai không phụ thuộc vào cách viết $y$, nên $(x \mid y)$ chỉ phụ thuộc vào $x$ và $y$. Đặt $(\mathfrak{g}_j \mid \mathfrak{g}_k) = 0$ với $j + k \ne 0$, và giữ dạng cũ trên $\mathfrak{g}(N - 1)$. Khi đó (a) đúng. Theo @eq:ivbf-four, với $x \in \mathfrak{g}_{\pm N}$ và $u, v$ có bậc $\mp a$, $\mp b$ như trên,
$$ ([x, u] \mid v) = (x \mid [u, v]), \qquad ([s, t] \mid y) = (s \mid [t, y]) = -(t \mid [s, y]) . $$ {#eq:ivbf-step}

Còn phải chứng minh (b) khi $i + j + k = 0$ và một trong các số $|i|, |j|, |k|$ bằng $N$. Cho $x$, $y$, $z$ có trọng $\alpha$, $\beta$, $\gamma$.

- $j = 0$: khi đó $y = h \in \mathfrak{h}$, và $([x, h] \mid z) = -\langle \alpha, h \rangle (x \mid z)$, $(x \mid [h, z]) = \langle \gamma, h \rangle (x \mid z)$. Cả hai bằng $0$ trừ khi $\gamma = -\alpha$, và khi đó chúng bằng nhau.
- $|i| = N$, $k = 0$: khi đó $z = h$ và $j = -i$. Nếu $\beta \ne -\alpha$, cả hai vế bằng $0$ theo (a). Cho $\beta = -\alpha$, $i = N$, và $x = \sum_p [s_p, t_p]$ với $s_p \in \mathfrak{g}_{\gamma_p}$ và $t_p \in \mathfrak{g}_{\alpha - \gamma_p}$. Theo đồng nhất thức Jacobi và (b) với $N - 1$,
$$ ([x, y] \mid h) = \sum_p \Big( \langle \gamma_p, h \rangle (s_p \mid [t_p, y]) - \langle \alpha - \gamma_p, h \rangle (t_p \mid [s_p, y]) \Big) . $$
Theo @eq:ivbf-step, cả hai số hạng đều chứa số $([s_p, t_p] \mid y)$, nên tổng bằng $\langle \alpha, h \rangle (x \mid y) = (x \mid [y, h])$. Trường hợp $i = -N$ cũng vậy.
- $|i| = N$, $j, k \ne 0$: khi đó $j$ và $k$ cùng dấu với $-i$, và (b) là phần thứ nhất của @eq:ivbf-step.
- $|k| = N$, $j \ne 0$: hai trường hợp trước cho $([z, y] \mid x) = (z \mid [y, x])$, và tính đối xứng biến đẳng thức này thành (b).
- $|j| = N$, $i, k \ne 0$: cho $j = N$, vậy $i, k < 0$, và viết $y$ thành một tổng các móc $[u, v]$ với $u \in \mathfrak{g}_a$, $v \in \mathfrak{g}_b$, $a + b = N$. Mỗi lần dùng (b) dưới đây là với $N - 1$:
$$ ([x, [u, v]] \mid z) = ([[x, u], v] \mid z) + ([u, [x, v]] \mid z) = ([x, u] \mid [v, z]) + (u \mid [[x, v], z]), $$
$$ (x \mid [[u, v], z]) = (x \mid [u, [v, z]]) - (x \mid [v, [u, z]]) = ([x, u] \mid [v, z]) - ([x, v] \mid [u, z]) . $$
Cuối cùng $-([x, v] \mid [u, z]) = ([x, v] \mid [z, u]) = ([[x, v], z] \mid u) = (u \mid [[x, v], z])$, nên hai dòng bằng nhau. Trường hợp $j = -N$ cũng vậy, với các dấu đổi ngược.

Vậy $P(N)$ đúng. Hợp của các dạng này là một dạng đối xứng trên $\mathfrak{g}$, và dạng ấy bất biến, vì ba phần tử thuần nhất bất kỳ nằm trong một $\mathfrak{g}(N)$ nào đó đủ lớn để chứa cả các móc của chúng.

*Tính không suy biến.* Căn $R$ là một iđêan: với $x \in R$, $([y, x] \mid z) = -(x \mid [y, z]) = 0$. Nếu $x \in R \cap \mathfrak{h}$, thì $(x \mid \mathfrak{h}) = 0$, nên $x = 0$ theo @prop:ivbf-cartan. Không có iđêan khác không nào của $\mathfrak{g}(A)$ có giao với $\mathfrak{h}$ bằng $0$ (@sec:kmal-algebra), nên $R = 0$. Nếu $x \in \mathfrak{g}_\alpha$ và $(x \mid \mathfrak{g}_{-\alpha}) = 0$, thì $(x \mid \mathfrak{g}) = 0$ theo phần 1, nên $x = 0$. Do đó ánh xạ $\mathfrak{g}_\alpha \to (\mathfrak{g}_{-\alpha})^*$ là đơn ánh, và ánh xạ theo chiều ngược lại cũng vậy. Các chiều đều hữu hạn, nên cả hai ánh xạ là đẳng cấu.
:::

@fig:ivbf-induction cho thấy một bước của phép quy nạp.

::: figure fig:ivbf-induction {fig=a20-ivbf-induction width=0.9}
Bước từ $N - 1 = 2$ sang $N = 3$ với $(2, -3; -3, 2)$. Cột trên $j$ cao $\dim \mathfrak{g}_j$, với $|j| \le 4$. Các bậc $\pm 1$ và $\pm 2$ đã được ghép cặp (các cung xám). Cặp mới $\pm 3$ (cung đậm) nhận các giá trị của nó từ các móc vào các bậc thấp hơn (các mũi tên).
:::

::: example ex:ivbf-sl (Dạng trên $\mathfrak{sl}_n$ và dạng Killing)
Cho $A$ là ma trận Cartan kiểu $A_{n-1}$, một ma trận đối xứng, và $\varepsilon_i = 1$. Theo @thm:kmal-finite và chứng minh của nó, $\mathfrak{g}(A) \cong \mathfrak{sl}_n$ với $e_i = E_{i,i+1}$, $f_i = E_{i+1,i}$ và $\alpha_i^\vee = E_{ii} - E_{i+1,i+1}$. Dạng vết $\operatorname{tr}(xy)$ bất biến (@prop:kill-invariant), và $\operatorname{tr}(\alpha_i^\vee \alpha_j^\vee) = a_{ij}$. Vì $\det A = n \ne 0$, ta có $\mathfrak{h}'' = 0$, và theo tính duy nhất, dạng chuẩn là $\operatorname{tr}(xy)$. Dạng Killing là $2n \operatorname{tr}(xy)$ (@prop:kill-sl-n).
:::

Chương trình `examples/A20/invform` dựng các cơ sở của các $\mathfrak{g}_{-\beta}$ như trong @sec:kmal-examples, và tính dạng từ quy tắc $(e_i \mid f_i) = \varepsilon_i$ và tính bất biến. Các phép kiểm thử của chương trình kiểm tra tính đối xứng và tính bất biến trên mọi bộ ba phần tử cơ sở có chiều cao không quá $3$. Chúng cũng kiểm tra, đến chiều cao $6$ và với sáu ma trận, rằng ma trận của $-(\omega(x) \mid y)$ trên mỗi $\mathfrak{g}_{-\beta}$ đối xứng và khả nghịch.

```go file=examples/A20/invform/invform.go region=form
// Form returns (x | y): the form of h on the parts in h, and -P on the parts in g_beta and g_{-beta}.
func (alg *Algebra) Form(x, y Elem) *big.Rat {
    s := pair(x.H, y.H, alg.g)
    cross := func(pos, neg map[string]Vec) {
        for k, u := range pos {
            if v, ok := neg[k]; ok {
                s.Sub(s, pair(u, v, alg.Gram(alg.spaces[k].deg)))
            }
        }
    }
    cross(x.Pos, y.Neg)
    cross(y.Pos, x.Neg)
    return s
}
```

::: check chk:ivbf-form

1. Dùng tính bất biến để tính $([e_1, e_2] \mid [f_2, f_1])$ trong $\mathfrak{g}(A)$, viết theo các $a_{ij}$ và các $\varepsilon_i$.
2. Định nghĩa của $(x \mid y)$ đã dùng giá trị nào trong bốn giá trị ở @eq:ivbf-four?
:::

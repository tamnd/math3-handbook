---
title: Bổ đề Schwarz
source: content/N5-complex-analysis/09-conformal/05-conf-schwarz.md
source_hash: "9bb693a0"
translator: agent
reviewed_by: ""
---

Nguyên lý môđun cực đại chặn một hàm bên trong một miền bằng các giá trị của nó trên biên. Với các ánh xạ từ đĩa vào chính nó giữ cố định $0$, chặn này có một dạng sắc. Nó có chứng minh ngắn, và có nhiều ứng dụng.

::: theorem thm:conf-schwarz-lemma (Bổ đề Schwarz)
Cho $f \colon \mathbb{D} \to \mathbb{D}$ chỉnh hình với $f(0) = 0$. Khi đó
$$ |f(z)| \le |z| \quad \text{với } z \in \mathbb{D} , \qquad |f'(0)| \le 1 . $$ {#eq:conf-schwarz}
Nếu $|f(z_0)| = |z_0|$ với một $z_0 \ne 0$, hoặc nếu $|f'(0)| = 1$, thì $f(z) = e^{i\theta} z$ với một $\theta$ thực.
:::

::: proof
Theo @thm:cif-analytic, $f(z) = \sum_{n \ge 1} c_n z^n$ trên $\mathbb{D}$, không có số hạng tự do vì $f(0) = 0$. Vậy $g(z) = \sum_{n \ge 1} c_n z^{n-1}$ chỉnh hình trên $\mathbb{D}$, với $g(z) = \frac{f(z)}{z}$ khi $z \ne 0$ và $g(0) = c_1 = f'(0)$. Cho $0 < r < 1$. Trên đường tròn $|z| = r$ ta có $|g(z)| < \frac{1}{r}$, vì $|f| < 1$. Theo @cor:cif-maximum-boundary, cùng chặn đó đúng trên đĩa đóng $|z| \le r$. Cố định $z$ và cho $r \to 1$: khi đó $|g(z)| \le 1$, đó chính là @eq:conf-schwarz.

Nếu $|f(z_0)| = |z_0|$ với $z_0 \ne 0$, hoặc $|f'(0)| = 1$, thì $|g|$ đạt giá trị lớn nhất $1$ tại một điểm của $\mathbb{D}$. Theo nguyên lý môđun cực đại (@thm:cif-maximum-modulus), $g$ là một hằng số có môđun $1$, nên $g = e^{i\theta}$ và $f(z) = e^{i\theta} z$.
:::

::: lean thm:conf-schwarz-lemma
:::

Tên **bổ đề Schwarz** chỉ @thm:conf-schwarz-lemma. @fig:conf-schwarz minh họa nó cho một ánh xạ từ đĩa vào chính nó: mỗi đường tròn $|z| = r$ đi tới một đường cong nằm bên trong cùng đường tròn đó.

::: figure fig:conf-schwarz {fig=n5-conf-schwarz width=0.45}
Các đường tròn $|z| = 0.3, 0.6, 0.9$ (nét đứt) và ảnh của chúng qua $f(z) = z \frac{z + 0.5}{1 + 0.5 z}$, ánh xạ này biến $\mathbb{D}$ vào $\mathbb{D}$ với $f(0) = 0$. Các giá trị lớn nhất của $|f|$ trên ba đường tròn là $0.209$, $0.508$ và $0.869$, đạt tại các điểm $r > 0$. Ở đây $f'(0) = 0.5$.
:::

## Các tự đẳng cấu của đĩa

::: theorem thm:conf-disc-automorphisms (Tự đẳng cấu của đĩa) {lean="none: needs the lemma of Schwarz for a map and for its inverse and the case of equality; the proof is long"}
Các tự đẳng cấu của $\mathbb{D}$ là các ánh xạ
$$ f(z) = e^{i\theta} \frac{z - a}{1 - \bar a z} , \qquad a \in \mathbb{D}, \quad \theta \in \mathbb{R} . $$ {#eq:conf-disc-automorphisms}
Nói riêng, mọi tự đẳng cấu của $\mathbb{D}$ đều là một ánh xạ Möbius, và một tự đẳng cấu giữ cố định $0$ là một phép quay.
:::

::: proof
Các ánh xạ này là tự đẳng cấu theo @prop:conf-phi. Cho $f$ là một tự đẳng cấu của $\mathbb{D}$, và đặt $a = f^{-1}(0)$. Khi đó $g = f \circ \varphi_{-a}$ là một tự đẳng cấu với $g(0) = f(a) = 0$. Bổ đề Schwarz cho $g$ và cho $g^{-1}$ cho $|g(z)| \le |z|$ và $|z| = |g^{-1}(g(z))| \le |g(z)|$. Vậy $|g(z)| = |z|$ với mọi $z$, và $g(z) = e^{i\theta} z$ theo trường hợp đẳng thức. Khi đó $f = g \circ \varphi_a = e^{i\theta} \varphi_a$.
:::

Chứng minh cho thấy bổ đề được dùng như thế nào nói chung: trước hết đưa một điểm về $0$ bằng một ánh xạ $\varphi_a$, rồi áp dụng bổ đề. Cùng các bước đó cho một dạng của bổ đề không cần điểm bất động.

## Bổ đề Schwarz-Pick

::: theorem thm:conf-schwarz-pick (Bổ đề Schwarz-Pick)
Cho $f \colon \mathbb{D} \to \mathbb{D}$ chỉnh hình. Với mọi $z, w \in \mathbb{D}$,
$$ \left| \frac{f(z) - f(w)}{1 - \overline{f(w)} f(z)} \right| \le \left| \frac{z - w}{1 - \bar w z} \right| , \qquad \frac{|f'(z)|}{1 - |f(z)|^2} \le \frac{1}{1 - |z|^2} . $$ {#eq:conf-schwarz-pick}
Nếu đẳng thức xảy ra ở bất đẳng thức thứ nhất với một cặp $z \ne w$, hoặc ở bất đẳng thức thứ hai với một $z$, thì $f$ là một tự đẳng cấu của $\mathbb{D}$, và đẳng thức xảy ra ở mọi nơi.
:::

::: proof
Cố định $w$ và đặt $g = \varphi_{f(w)} \circ f \circ \varphi_{-w}$. Nó ánh xạ $\mathbb{D}$ vào $\mathbb{D}$, và $g(0) = \varphi_{f(w)}(f(w)) = 0$. Theo bổ đề Schwarz, $|g(\zeta)| \le |\zeta|$. Đặt $\zeta = \varphi_w(z)$. Khi đó $g(\zeta) = \varphi_{f(w)}(f(z))$, và bất đẳng thức trở thành $|\varphi_{f(w)}(f(z))| \le |\varphi_w(z)|$, đó là phần thứ nhất của @eq:conf-schwarz-pick. Với phần thứ hai, dùng $|g'(0)| \le 1$ và quy tắc dây chuyền cùng với @eq:conf-phi-derivative:
$$ g'(0) = \varphi_{f(w)}'(f(w)) \, f'(w) \, \varphi_{-w}'(0) = \frac{f'(w) (1 - |w|^2)}{1 - |f(w)|^2} . $$
Trong trường hợp đẳng thức, $g$ là một phép quay theo bổ đề Schwarz, nên $f = \varphi_{-f(w)} \circ g \circ \varphi_w$ là một tự đẳng cấu.
:::

::: lean thm:conf-schwarz-pick
:::

**Bổ đề Schwarz-Pick** nói rằng đại lượng $\rho(z, w) = \big| \frac{z - w}{1 - \bar w z} \big|$ không tăng qua các ánh xạ chỉnh hình từ đĩa vào chính nó, và các tự đẳng cấu giữ nguyên nó. Dạng thứ hai đo độ dài: một đường cong ngắn tại $z$ có độ dài Euclid $\ell$ có "kích thước" $\frac{2 \ell}{1 - |z|^2}$, và các ánh xạ chỉnh hình không làm nó tăng. Thừa số $2$ là một quy ước làm cho độ cong của hình học này bằng $-1$.

## Khoảng cách hyperbolic

::: definition def:conf-hyperbolic-distance (Khoảng cách hyperbolic)
**Khoảng cách hyperbolic** trên $\mathbb{D}$ là
$$ d(z, w) = \log \frac{1 + \rho(z, w)}{1 - \rho(z, w)} = 2 \operatorname{artanh} \rho(z, w) , \qquad \rho(z, w) = \left| \frac{z - w}{1 - \bar w z} \right| . $$ {#eq:conf-hyperbolic-distance}
:::

::: lean def:conf-hyperbolic-distance
:::

Với $0 \le r < 1$ ta được $d(0, r) = \log \frac{1 + r}{1 - r}$, số này dần tới $\infty$ khi $r \to 1$. Vậy đường tròn đơn vị cách xa vô hạn mọi điểm của đĩa. Cùng số đó là tích phân $\int_0^r \frac{2 \, dt}{1 - t^2}$, độ dài hyperbolic của đoạn $[0, r]$. Có thể chứng minh rằng $d(z, w)$ là độ dài hyperbolic $\int_\gamma \frac{2 |dz|}{1 - |z|^2}$ nhỏ nhất của một đường cong từ $z$ tới $w$, và rằng $d$ là một [[metric|mêtric]] trên $\mathbb{D}$. Ta dùng các sự kiện này mà không chứng minh.

::: corollary cor:conf-hyperbolic-contraction (Ánh xạ chỉnh hình không làm tăng khoảng cách)
Cho $f \colon \mathbb{D} \to \mathbb{D}$ chỉnh hình. Khi đó $d(f(z), f(w)) \le d(z, w)$ với mọi $z, w \in \mathbb{D}$. Các tự đẳng cấu của $\mathbb{D}$ giữ nguyên $d$, nên chúng là các phép đẳng cự của $(\mathbb{D}, d)$.
:::

::: proof
Hàm $t \mapsto 2 \operatorname{artanh} t$ tăng trên $[0, 1)$, nên khẳng định thứ nhất là @thm:conf-schwarz-pick. Một tự đẳng cấu $f$ và ánh xạ ngược của nó đều không làm tăng $d$, nên $f$ giữ nguyên $d$.
:::

::: lean cor:conf-hyperbolic-contraction
:::

Với khoảng cách này, đĩa trở thành một mô hình của mặt phẳng hyperbolic trong hình học phi Euclid. Các đường trắc địa là các đường kính và các cung của những đường tròn cắt đường tròn đơn vị theo góc vuông, chẳng hạn ảnh của các bán kính trong @fig:conf-disc-automorphism. G2 nghiên cứu hình học này, còn ở đây ta chỉ dùng khoảng cách.

::: check chk:conf-schwarz
1. Cho $f \colon \mathbb{D} \to \mathbb{D}$ chỉnh hình với $f(0) = 0$ và $f(\frac12) = \frac12$. Tìm $f$.
2. Cho $f \colon \mathbb{D} \to \mathbb{D}$ chỉnh hình với $f(0) = \frac12$. $|f'(0)|$ có thể lớn tới mức nào?
3. Tính $d(0, \frac12)$ và $d(\frac12, -\frac12)$.
:::

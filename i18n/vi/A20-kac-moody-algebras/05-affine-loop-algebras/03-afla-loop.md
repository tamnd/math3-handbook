---
title: "Đại số vòng và đối chu trình của nó"
source: content/A20-kac-moody-algebras/05-affine-loop-algebras/03-afla-loop.md
source_hash: "a3f05804"
translator: agent
reviewed_by: ""
---

Các vòng trong một đại số Lie đơn lập thành một đại số Lie hoàn hảo. Các mở rộng tâm của nó bởi $\mathbb{C}$ đến từ một đối chu trình, dựng từ thặng dư và dạng bất biến.

Từ đây trở đi, $\dot{\mathfrak{g}}$ là một [[simple-lie-algebra|đại số Lie đơn]] hữu hạn chiều trên $\mathbb{C}$. Cố định một đại số con Cartan $\dot{\mathfrak{h}}$ có số chiều $\ell$, tập $\dot\Delta$ các nghiệm (tập $\Phi$ của A9), một cơ sở $\alpha_1, \dots, \alpha_\ell$, và các đối nghiệm $\alpha_i^\vee = h_{\alpha_i}$ (@def:rtsp-coroot). Cho $\theta$ là nghiệm cao nhất (@def:dynk-highest-root) và $\theta^\vee = h_\theta$. Dấu chấm đánh dấu đại số hữu hạn chiều; đại số afin sẽ mang cùng các chữ ấy nhưng không có dấu chấm.

## Dạng chuẩn hóa trên đại số hữu hạn chiều

Dạng Killing $\kappa$ của $\dot{\mathfrak{g}}$ đối xứng, bất biến và không suy biến (@thm:kill-cartan-semisimple). Cho $t_\alpha \in \dot{\mathfrak{h}}$ là phần tử có $\kappa(t_\alpha, h) = \alpha(h)$ với mọi $h$, như trong A9. Vì $\kappa(t_\theta, t_\theta) = \theta(t_\theta) \ne 0$ (@lem:rtsp-root-facts), ta có thể đặt
$$ (x \mid y) = c\,\kappa(x, y), \qquad c = \tfrac12 \kappa(t_\theta, t_\theta) . $$
Đây là *dạng chuẩn hóa* của $\dot{\mathfrak{g}}$. Cho $\nu\colon \dot{\mathfrak{h}} \to \dot{\mathfrak{h}}^*$ là ánh xạ $\nu(h) = (h \mid \cdot)$, và trang bị cho $\dot{\mathfrak{h}}^*$ dạng $(\lambda \mid \mu) = (\nu^{-1}\lambda \mid \nu^{-1}\mu)$. Khi đó $\nu^{-1}(\alpha) = t_\alpha / c$, nên $(\theta \mid \theta) = \kappa(t_\theta, t_\theta)/c = 2$, và với mọi nghiệm
$$ h_\alpha = \frac{2\,\nu^{-1}(\alpha)}{(\alpha \mid \alpha)}, \qquad \theta^\vee = \nu^{-1}(\theta), \qquad [x, y] = (x \mid y)\,\nu^{-1}(\alpha) \quad (x \in \dot{\mathfrak{g}}_\alpha,\ y \in \dot{\mathfrak{g}}_{-\alpha}) . $$ {#eq:afla-finite-form}
Công thức cuối là phần 3 của @lem:rtsp-root-facts, chia cho $c$. Với $\mathfrak{sl}_2$, dạng chuẩn hóa là $\operatorname{tr}(xy)$, vì $\operatorname{tr}(h^2) = 2$ và $\nu^{-1}(\alpha) = h$.

::: lemma lem:afla-invariant-forms (Các dạng bất biến trên một đại số đơn) {lean="none: planned for Math3/A20/Ch05Loop.lean, which is not written yet"}
Mỗi [[invariant-bilinear-form|dạng song tuyến bất biến]] $\beta$ trên $\dot{\mathfrak{g}}$ có dạng $\beta = b\,(\cdot \mid \cdot)$ với một $b \in \mathbb{C}$ duy nhất. Vậy các dạng này lập thành một không gian có số chiều $1$, và chúng đều đối xứng.
:::

::: proof
Dạng $(\cdot \mid \cdot)$ không suy biến, nên có duy nhất một ánh xạ tuyến tính $T$ sao cho $(Tx \mid y) = \beta(x, y)$ với mọi $x, y$. Với $z \in \dot{\mathfrak{g}}$, tính bất biến của cả hai dạng cho
$$ (T[z, x] \mid y) = \beta([z, x], y) = -\beta(x, [z, y]) = -(Tx \mid [z, y]) = ([z, Tx] \mid y) . $$
Vậy $T$ giao hoán với mỗi $\operatorname{ad} z$. Cho $R$ là đại số con của $\operatorname{End}(\dot{\mathfrak{g}})$ sinh bởi các ánh xạ $\operatorname{ad} z$. Một không gian con mà $R$ đưa vào chính nó là một iđêan. Vì $\dot{\mathfrak{g}}$ đơn, nó là một [[simple-module|môđun đơn]] trên $R$. Theo @prop:ssm-schur-closed, $\operatorname{End}_R(\dot{\mathfrak{g}}) = \mathbb{C}$, nên $T = b \cdot \mathrm{id}$.
:::

## Các vòng và đối chu trình

::: definition def:afla-loop-algebra (Đại số vòng) {lean="none: planned for Math3/A20/Ch05Loop.lean, which is not written yet; Mathlib has LieAlgebra.loopAlgebra"}
**Đại số vòng** của $\dot{\mathfrak{g}}$ là $L\dot{\mathfrak{g}} = \mathbb{C}[t, t^{-1}] \otimes \dot{\mathfrak{g}}$ với móc $[a \otimes x, b \otimes y] = ab \otimes [x, y]$. Ta viết $t^n x$ thay cho $t^n \otimes x$. *Bậc* của $t^n x$ là $n$, nên $L\dot{\mathfrak{g}} = \bigoplus_{n \in \mathbb{Z}} t^n \dot{\mathfrak{g}}$.
:::

Móc này song tuyến tính trên $\mathbb{C}[t, t^{-1}]$, và đồng nhất thức Jacobi đúng vì nó đúng trong $\dot{\mathfrak{g}}$. Ta mở rộng dạng và $d/dt$ lên các vòng: $(a \otimes x \mid b \otimes y)_t = ab\,(x \mid y)$, một đa thức Laurent, và $\frac{d}{dt}(a \otimes x) = \frac{da}{dt} \otimes x$. Thặng dư $\operatorname{Res} a$ của một đa thức Laurent $a$ là hệ số của $t^{-1}$ trong $a$. Đặt
$$ \psi(a, b) = \operatorname{Res} \Big( \frac{da}{dt} \;\Big|\; b \Big)_t, \qquad \text{nên} \qquad \psi(t^m x, t^n y) = m\,\delta_{m, -n}\,(x \mid y) , $$ {#eq:afla-psi}
vì $\frac{d}{dt} t^m = m t^{m-1}$ và $t^{m-1} t^n$ có hệ số $\delta_{m+n, 0}$ tại $t^{-1}$. @fig:afla-cocycle cho thấy các bậc $(m, n)$ mà tại đó $\psi$ có thể khác không.

::: figure fig:afla-cocycle {fig=a20-afla-cocycle width=0.5}
Các bậc $(m, n)$ với $|m|, |n| \le 4$. Giá trị $\psi(t^m x, t^n y)$ bằng $0$ tại các chấm rỗng. Trên đường thẳng $m + n = 0$, giá trị ấy bằng $m$ nhân với $(x \mid y)$, và các số ghi giá trị của $m$.
:::

::: lemma lem:afla-psi (Đối chu trình thặng dư) {lean="none: planned for Math3/A20/Ch05Loop.lean, which is not written yet; Mathlib has LieAlgebra.LoopAlgebra.twoCocycleOfBilinear"}
Ánh xạ $\psi$ là một 2-đối chu trình của $L\dot{\mathfrak{g}}$ nhận giá trị trong $\mathbb{C}$.
:::

::: proof
Chỉ cần kiểm tra trên các vectơ cơ sở. Với $a = t^m x$ và $b = t^n y$, @eq:afla-psi cho $\psi(a, b) + \psi(b, a) = (m + n)\delta_{m, -n}(x \mid y) = 0$. Vậy $\psi$ phản đối xứng, và $\psi(a, a) = 0$ với mọi $a$. Bây giờ lấy $t^m x$, $t^n y$, $t^p z$. Vì dạng bất biến và đối xứng, $([x, y] \mid z) = ([y, z] \mid x) = ([z, x] \mid y)$; gọi số này là $v$. Khi đó vế trái của @eq:afla-cocycle là
$$ \big( (m + n) + (n + p) + (p + m) \big)\, \delta_{m+n+p, 0}\, v = 2(m + n + p)\, \delta_{m+n+p, 0}\, v = 0 . $$
:::

Cho $\hat L = L\dot{\mathfrak{g}} \oplus_\psi \mathbb{C}$, và cho $K = (0, 1)$. Theo @prop:afla-extensions, $\hat L$ là một mở rộng tâm của $L\dot{\mathfrak{g}}$, với móc
$$ [t^m x + aK, t^n y + bK] = t^{m+n}[x, y] + m\,\delta_{m, -n}\,(x \mid y)\,K . $$ {#eq:afla-hat-bracket}
Với $\mathfrak{sl}_2$, đây là @eq:afla-sl2-bracket.

::: example ex:afla-psi-value (Một giá trị của đối chu trình)
Trong $L\mathfrak{sl}_2$ lấy $a = (t^2 + t^{-1})e$ và $b = (t - t^{-2})f$. Chỉ các cặp bậc $(2, -2)$ và $(-1, 1)$ có tổng bằng $0$. Với $(e \mid f) = 1$,
$$ \psi(a, b) = 2 \cdot (e \mid -f) + (-1) \cdot (e \mid f) = -2 - 1 = -3 . $$
Tính bằng thặng dư: $\frac{da}{dt} = (2t - t^{-2})e$, và $(2t - t^{-2})(t - t^{-2}) = 2t^2 - 3t^{-1} + t^{-4}$ có thặng dư $-3$.
:::

## Mọi đối chu trình của đại số vòng

Ở đây một 2-đối chu trình là một ánh xạ song tuyến tính thay phiên bất kỳ thỏa @eq:afla-cocycle. Ta không đòi hỏi tính liên tục theo $t$, và chứng minh cũng không cần đến nó, vì chứng minh xét từng cặp bậc một.

::: theorem thm:afla-cohomology (Các đối chu trình của một đại số vòng) {lean="none: planned for Math3/A20/Ch05Loop.lean, which is not written yet"}
Cho $Z$ là một không gian vectơ phức. Mỗi 2-đối chu trình $\omega$ của $L\dot{\mathfrak{g}}$ nhận giá trị trong $Z$ có dạng
$$ \omega = z\,\psi + \mu \circ [\cdot, \cdot] $$
với một $z \in Z$ duy nhất và một ánh xạ tuyến tính $\mu\colon L\dot{\mathfrak{g}} \to Z$. Đối chu trình $\psi$ không phải là một đối bờ. Vậy $z \mapsto z\psi$ cảm sinh một đẳng cấu $Z \to H^2(L\dot{\mathfrak{g}}, Z)$, và $H^2(L\dot{\mathfrak{g}}, \mathbb{C})$ có số chiều $1$, là bao tuyến tính của lớp của $\psi$.
:::

::: proof
Kế hoạch: cố định một bậc $n$ và xem $\omega$ trên $\dot{\mathfrak{g}} \times t^n\dot{\mathfrak{g}}$ như một ánh xạ vào một môđun hữu hạn chiều. Bổ đề thứ nhất của Whitehead biến nó thành một đối bờ ở đó. Phần còn lại bằng không trên $\dot{\mathfrak{g}} \times L\dot{\mathfrak{g}}$, nên trên mỗi cặp bậc nó là một dạng bất biến. Khi đó đồng nhất thức đối chu trình xác định mọi bậc từ một giá trị.

*Bước 1: một môđun.* Cố định $n$. Cho $Z_n \subseteq Z$ là bao tuyến tính của các giá trị $\omega(x, t^n y)$ với $x, y \in \dot{\mathfrak{g}}$. Nó hữu hạn chiều, vì $\dot{\mathfrak{g}}$ hữu hạn chiều. Cho $V_n$ là không gian các ánh xạ tuyến tính $\dot{\mathfrak{g}} \to Z_n$, với $(x \cdot g)(y) = -g([x, y])$. Đồng nhất thức Jacobi cho
$$ \begin{aligned} (x \cdot (x' \cdot g) - x' \cdot (x \cdot g))(y) &= g([x', [x, y]]) - g([x, [x', y]]) \\ &= -g([[x, x'], y]) = ([x, x'] \cdot g)(y) , \end{aligned} $$
nên $V_n$ là một môđun hữu hạn chiều trên $\dot{\mathfrak{g}}$.

*Bước 2: bổ đề Whitehead.* Định nghĩa $D_n\colon \dot{\mathfrak{g}} \to V_n$ bởi $D_n(x)(y) = \omega(x, t^n y)$. Áp dụng @eq:afla-cocycle cho $x$, $x'$ và $t^n y$, và dùng tính thay phiên của $\omega$:
$$ D_n([x, x'])(y) - D_n(x)([x', y]) + D_n(x')([x, y]) = 0 . $$
Theo tác động của Bước 1, đẳng thức này là $D_n([x, x']) = x \cdot D_n(x') - x' \cdot D_n(x)$, tức là @eq:ssla-cocycle. Một đại số đơn thì nửa đơn, nên @prop:ssla-whitehead cho một $g_n \in V_n$ với $D_n(x) = x \cdot g_n$, tức là $\omega(x, t^n y) = -g_n([x, y])$.

*Bước 3: một đối bờ.* Cho $\mu_0\colon L\dot{\mathfrak{g}} \to Z$ là ánh xạ tuyến tính có $\mu_0(t^n y) = g_n(y)$ với mọi $n$ và $y$. Khi đó $\omega' = \omega + \mu_0 \circ [\cdot, \cdot]$ là một 2-đối chu trình, và $\omega'(x, t^n y) = -g_n([x, y]) + g_n([x, y]) = 0$. Vậy $\omega'$ bằng không trên $\dot{\mathfrak{g}} \times L\dot{\mathfrak{g}}$, và trên $L\dot{\mathfrak{g}} \times \dot{\mathfrak{g}}$.

*Bước 4: các dạng bất biến.* Áp dụng @eq:afla-cocycle cho $x \in \dot{\mathfrak{g}}$ và $a, b \in L\dot{\mathfrak{g}}$. Số hạng $\omega'([a, b], x)$ bằng $0$, nên $\omega'([x, a], b) + \omega'(a, [x, b]) = 0$. Cố định $m, n$ và đặt $\beta(y, y') = \omega'(t^m y, t^n y')$. Khi đó $\beta([y, x], y') = \beta(y, [x, y'])$, nên $\beta$ bất biến. Chọn một cơ sở $z_1, \dots, z_r$ của bao tuyến tính các giá trị của $\beta$, và viết $\beta = \sum_k \beta_k z_k$. Mỗi $\beta_k$ là một dạng bất biến nhận giá trị trong $\mathbb{C}$, nên @lem:afla-invariant-forms cho
$$ \omega'(t^m y, t^n y') = c(m, n)\,(y \mid y') \qquad \text{với một } c(m, n) \in Z . $$
Theo Bước 3, $c(0, n) = 0$. Vì $\omega'$ thay phiên, còn dạng thì đối xứng và khác $0$, ta có $c(n, m) = -c(m, n)$.

*Bước 5: các bậc.* Đại số $\dot{\mathfrak{g}}$ hoàn hảo và dạng không suy biến, nên có $x, y, z$ với $([x, y] \mid z) \ne 0$. Như trong chứng minh của @lem:afla-psi, ba số $([x, y] \mid z)$, $([y, z] \mid x)$, $([z, x] \mid y)$ bằng nhau. Vậy @eq:afla-cocycle trên $t^m x, t^n y, t^p z$ cho
$$ c(m + n, p) + c(n + p, m) + c(p + m, n) = 0 \qquad (m, n, p \in \mathbb{Z}) . $$ {#eq:afla-degrees}
Cố định $s \in \mathbb{Z}$ và đặt $\varphi(k) = c(s - k, k)$. Nếu $m + n + p = s$, thì @eq:afla-degrees nói rằng $\varphi(p) + \varphi(m) + \varphi(n) = 0$. Ngoài ra $\varphi(0) = c(s, 0) = -c(0, s) = 0$ và $\varphi(s) = c(0, s) = 0$. Với $p = 0$ ta được $\varphi(m) + \varphi(s - m) = 0$ với mọi $m$. Khi đó, với mọi $m, n$,
$$ \varphi(m) + \varphi(n) = -\varphi(s - m - n) = \varphi(m + n) . $$
Vậy $\varphi(k) = k\varphi(1)$ với mọi $k \in \mathbb{Z}$. Nếu $s \ne 0$, thì $0 = \varphi(s) = s\varphi(1)$ cho $\varphi = 0$. Vậy $c(m, n) = 0$ khi $m + n \ne 0$. Nếu $s = 0$, đặt $z = c(1, -1) = \varphi(-1) = -\varphi(1)$; khi đó $c(m, -m) = \varphi(-m) = mz$. Do đó $\omega'(t^m y, t^n y') = m\,\delta_{m, -n}\,(y \mid y')\,z$, tức là $\omega' = z\psi$. Với $\mu = -\mu_0$ ta được $\omega = z\psi + \mu \circ [\cdot, \cdot]$.

*Bước 6: $\psi$ không phải là một đối bờ.* Giả sử $z\psi = \mu \circ [\cdot, \cdot]$. Lấy $h = \theta^\vee$. Khi đó $[th, t^{-1}h] = [h, h] = 0$, trong khi $\psi(th, t^{-1}h) = (h \mid h) = (\theta \mid \theta) = 2$. Vậy $2z = \mu(0) = 0$ và $z = 0$. Do đó $z \mapsto z\psi$ đơn ánh trên các lớp, và theo Bước 5 nó là toàn ánh.
:::

::: corollary cor:afla-universal (Mở rộng tâm phổ dụng) {lean="none: planned for Math3/A20/Ch05Loop.lean, which is not written yet"}
Mở rộng tâm $\hat L$ của $L\dot{\mathfrak{g}}$ là phổ dụng (@def:afla-universal): với mỗi mở rộng tâm $(E', \pi', \iota')$ của $L\dot{\mathfrak{g}}$ bởi một không gian vectơ phức $Z$ bất kỳ, có đúng một đồng cấu $\varphi\colon \hat L \to E'$ giao hoán với các phép chiếu xuống $L\dot{\mathfrak{g}}$.
:::

::: proof
*$\hat L$ hoàn hảo.* Theo @eq:afla-hat-bracket, $[t^n x, y] = t^n [x, y]$ với $x, y \in \dot{\mathfrak{g}}$, và $\dot{\mathfrak{g}} = [\dot{\mathfrak{g}}, \dot{\mathfrak{g}}]$. Vậy $L\dot{\mathfrak{g}} \subseteq [\hat L, \hat L]$. Ngoài ra $K = \frac12 [t\theta^\vee, t^{-1}\theta^\vee]$. Vậy tính duy nhất suy ra từ @lem:afla-perfect.

*Sự tồn tại.* Theo @prop:afla-extensions có một phép tương đương $E' \cong L\dot{\mathfrak{g}} \oplus_\omega Z$, và nó là song ánh, nên ta có thể lấy $E' = L\dot{\mathfrak{g}} \oplus_\omega Z$. Theo @thm:afla-cohomology, $\omega = z\psi + \mu \circ [\cdot, \cdot]$. Đặt $\varphi(a + cK) = (a, \mu(a) + cz)$. Ánh xạ này giao hoán với các phép chiếu, và
$$ \varphi([a + cK, b + c'K]) = ([a, b], \mu([a, b]) + \psi(a, b)z) = ([a, b], \omega(a, b)) = [\varphi(a + cK), \varphi(b + c'K)] . $$
:::

Chứng minh tính hoàn hảo ở trên cũng cho thấy rằng $L\dot{\mathfrak{g}}$ hoàn hảo.

::: check chk:afla-loop

1. Trong $L\mathfrak{sl}_2$, tính $\psi(th + t^{-2}e,\ t^{-1}h + t^2 f)$.
2. Bước 6 dùng $x = \theta^\vee$ trong $[tx, t^{-1}x] = 0$. Với $\dot{\mathfrak{g}} = \mathfrak{sl}_2$, tìm mọi $x$ mà với chúng cùng lập luận ấy dùng được. Lập luận có dùng được với $x = e$ không?
:::

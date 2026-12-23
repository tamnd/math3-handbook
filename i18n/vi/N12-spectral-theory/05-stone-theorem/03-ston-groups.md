---
title: "Các nhóm unita"
source: content/N12-spectral-theory/05-stone-theorem/03-ston-groups.md
source_hash: "84ef7ca8"
translator: agent
reviewed_by: ""
---

Các chứng minh của chương này lấy tích phân các hàm liên tục $g : [a, b] \to \mathcal{H}$, định nghĩa là giới hạn theo chuẩn của các tổng Riemann. Khi đó $\langle y, \int_a^b g \, dt \rangle = \int_a^b \langle y, g \rangle \, dt$, $\lVert \int_a^b g \, dt \rVert \le \int_a^b \lVert g \rVert \, dt$, $\frac1h \int_t^{t + h} g \, ds \to g(t)$, và các toán tử bị chặn đi qua được dấu tích phân. Trên $[0, \infty)$ tích phân là giới hạn của $\int_0^T$, tồn tại khi $\int_0^\infty \lVert g \rVert \, dt < \infty$.

::: definition def:ston-unitary-group (Nhóm unita liên tục mạnh)
Một **nhóm unita liên tục mạnh**, hay **nhóm unita một tham số**, trên $\mathcal{H}$ là một ánh xạ $t \mapsto U(t)$ từ $\mathbb{R}$ vào các toán tử unita trên $\mathcal{H}$ với $U(0) = I$, $U(s + t) = U(s) U(t)$ với mọi $s$ và $t$ thực, và $t \mapsto U(t) x$ liên tục với mọi $x \in \mathcal{H}$.
:::

Khi đó $U(-t) = U(t)^{-1} = U(t)^*$, và chỉ cần tính liên tục tại $t = 0$, vì $\lVert U(t + h) x - U(t) x \rVert = \lVert U(t) (U(h) x - x) \rVert = \lVert U(h) x - x \rVert$. Các nhóm $e^{-itH}$ của @eq:ston-free-groups thuộc loại này. Chúng không liên tục theo chuẩn: $\lVert e^{-itH} - I \rVert = 2$ với mọi $t \ne 0$.

::: definition def:ston-generator (Toán tử sinh)
**Toán tử sinh của nhóm unita** $U$ là toán tử $A$ với
$$ D(A) = \{ x \in \mathcal{H} : \lim_{t \to 0} \frac{U(t) x - x}{t} \text{ tồn tại} \} , \qquad i A x = \lim_{t \to 0} \frac{U(t) x - x}{t} . $$ {#eq:ston-generator}
:::

Thừa số $i$ được chọn để $U(t) = e^{itA}$ với $A$ tự liên hợp, như kết quả tiếp theo chứng tỏ. Theo @ex:ston-free-gaussian và phép tính sau đó, toán tử sinh của $t \mapsto e^{-itH}$ mở rộng $-H$.

::: proposition prop:ston-exp (Hàm mũ của một toán tử tự liên hợp)
Cho $A$ tự liên hợp và $U(t) = e^{itA}$, tức là hàm $e^{it\lambda}$ của $A$.

1. $U$ là một nhóm unita liên tục mạnh.
2. $x \in D(A)$ khi và chỉ khi $(U(t) x - x)/t$ có giới hạn khi $t \to 0$, và giới hạn đó là $i A x$. Vậy toán tử sinh của $U$ là $A$.
3. $U(t) D(A) = D(A)$ và $A U(t) x = U(t) A x$ với $x \in D(A)$. Với $x$ như vậy, $t \mapsto U(t) x$ khả vi, có đạo hàm $i A U(t) x$.
:::

::: proof
Cho $f_t(\lambda) = e^{it\lambda}$. *Phần 1.* Vì $|f_t| = 1$, $U(t)$ bị chặn với chuẩn $1$ theo phần 1 của @prop:ston-calculus-rules. Theo @prop:spub-integral, $U(t)^* = \overline{f_t}(A) = f_{-t}(A) = U(-t)$, và $U(s) U(t) = (f_s f_t)(A) = U(s + t)$, với dấu bằng vì $f_t$ bị chặn. Vậy $U(t)^* U(t) = U(t) U(t)^* = U(0) = I$, và $U(t)$ là unita. Khi $t \to 0$, $f_t \to 1$ theo từng điểm với $|f_t| \le 1$, nên $U(t) x \to x$ theo phần 3 của @prop:ston-calculus-rules.

*Phần 2.* Cho $B$ là toán tử sinh. Cho $x \in D(A)$ và $g_t(\lambda) = (e^{it\lambda} - 1)/t$ với $t \ne 0$. Khi đó $g_t(A) = (U(t) - I)/t$, theo quy tắc $f(A) + c = (f + c)(A)$ của @prop:spub-integral. Vì $|e^{i\theta} - 1| \le |\theta|$, ta có $|g_t(\lambda)| \le |\lambda|$, và $g_t(\lambda) \to i\lambda$. Hàm $F(\lambda) = |\lambda|$ có $D(F(A)) = D(A)$, vì cả hai là tập các $x$ với $\int \lambda^2 \, d\mu_x < \infty$. Vậy phần 3 của @prop:ston-calculus-rules cho $g_t(A) x \to i A x$. Do đó $x \in D(B)$ và $B x = A x$, tức là $A \subset B$.

Hơn nữa, $B$ đối xứng: với $x, z \in D(B)$, $\langle (U(t) x - x)/t, z \rangle = \langle x, (U(-t) z - z)/t \rangle$, và khi $t \to 0$ điều này cho $\langle i B x, z \rangle = \langle x, -i B z \rangle$. Một toán tử đối xứng nằm trong toán tử liên hợp của nó, và lấy toán tử liên hợp thì đảo chiều các bao hàm, nên $A \subset B \subset B^* \subset A^* = A$. Do đó $B = A$.

*Phần 3.* Theo phần 3 của @prop:spub-integral, với hàm bị chặn $f_t$, $A U(t) = (\lambda f_t)(A)$, và $D((\lambda f_t)(A)) = D(A)$ vì $|\lambda f_t(\lambda)| = |\lambda|$. Vậy $U(t) x \in D(A)$ đúng khi $x \in D(A)$, và $A U(t) x = (\lambda f_t)(A) x = U(t) A x$ với $x \in D(A)$, theo bao hàm $U(t) A \subset (f_t \lambda)(A)$. Cuối cùng $(U(t + h) x - U(t) x)/h = U(t) (U(h) x - x)/h \to U(t) i A x = i A U(t) x$.
:::

Vậy với $x \in D(A)$, quỹ đạo $u(t) = e^{itA} x$ là nghiệm của $u' = i A u$ với $u(0) = x$. Với $A = -H$ đây là $u' = -iHu = i \Delta u$, phương trình Schrödinger tự do của @thm:fpde-schrodinger. @exr:ston-exp-multiplication cho một chứng minh thứ hai của mệnh đề qua dạng nhân.

::: example ex:ston-translations (Các phép tịnh tiến trên đường thẳng)
Cho $(T(s) u)(x) = u(x + s)$ trên $L^2(\mathbb{R})$, có biến đổi $e^{2\pi i s \xi} \hat u(\xi)$. Cho $P = -i \, d/dx$ trên $H^1(\mathbb{R})$. Theo @ex:spub-momentum, $P$ tự liên hợp và $f(P) = \mathcal{F}^{-1} M_{f(2\pi\xi)} \mathcal{F}$, nên $e^{isP}$ là nhân tử $e^{2\pi i s \xi}$, tức là $T(s)$. Theo @prop:ston-exp, các phép tịnh tiến lập thành một nhóm unita liên tục mạnh với toán tử sinh $P$: các thương $(T(t) u - u)/t$ hội tụ trong $L^2$ đúng khi $u \in H^1(\mathbb{R})$, và giới hạn là $i P u = u'$.

Với $u = \chi_{[0, 1]}$ và $0 < |t| \le 1$, $T(t) u - u$ bằng $\pm 1$ trên một tập có độ đo $2|t|$, nên thương có chuẩn $(2/|t|)^{1/2} \to \infty$. @fig:ston-generator so sánh với hàm Gauss $e^{-\pi x^2}$, khi các chuẩn dần tới $\lVert u' \rVert = (\pi / \sqrt 2)^{1/2}$.
:::

::: figure fig:ston-generator {fig=n12-ston-generator width=0.95}
(a) Các thương $(T(t) u - u)/t$ với $u = e^{-\pi x^2}$ tại $t = 0.5$, $0.2$ và $0.05$, và $u'$ (nét đứt). (b) Các chuẩn của chúng theo $t$, và các chuẩn với $\chi_{[0, 1]}$, tăng như $(2/t)^{1/2}$.
:::

::: example ex:ston-rotations (Các phép quay của đường tròn)
Cho $\mathbb{T} = \mathbb{R} / 2\pi\mathbb{Z}$, với $L^2(\mathbb{T})$ theo độ đo $d\theta / 2\pi$, và $(R(s) f)(\theta) = f(\theta + s)$. Chuyển @ex:spub-periodic sang $\mathbb{T}$ bằng $\theta = 2\pi x$, toán tử $A = -i \, d/d\theta$ trên các hàm tuần hoàn trong $H^1$ tự liên hợp, với cơ sở trực chuẩn $e_k = e^{ik\theta}$, $A e_k = k e_k$. Vậy $E(\Omega) = \sum_{k \in \Omega} \langle e_k, \cdot \rangle e_k$ và $e^{isA} e_k = e^{iks} e_k = R(s) e_k$, do đó $R(s) = e^{isA}$ và $R(2\pi) = I$, vì $e^{2\pi i k} = 1$; @fig:ston-group vẽ một quỹ đạo.
:::

::: figure fig:ston-group {fig=n12-ston-group width=0.95}
(a) Quỹ đạo của $f = e_1 + \frac i2 e_2$, vẽ qua phần thực của hai hệ số của nó, $(\cos s, -\frac12 \sin 2s)$ với $0 \le s \le 2\pi$. (b) $\operatorname{Re} R(s) f$ với $s = 0$, $\frac\pi3$ và $\frac{2\pi}3$.
:::

Cùng lập luận đó chứng tỏ rằng một nhóm $e^{itA}$ có chu kỳ $2\pi$ đúng khi $\sigma(A) \subset \mathbb{Z}$, và @exr:ston-oscillator-period áp dụng điều này cho dao động tử.

::: check chk:ston-groups
1. Cho $A$ tự liên hợp và $A x = \lambda x$. Chứng minh rằng $e^{itA} x = e^{it\lambda} x$.
2. Tìm toán tử sinh của $U(t) = e^{iat} I$ với một số thực $a$, và miền xác định của nó.
:::

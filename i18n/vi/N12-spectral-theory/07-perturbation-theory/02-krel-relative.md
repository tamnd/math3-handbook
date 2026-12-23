---
title: "Cận tương đối"
source: content/N12-spectral-theory/07-perturbation-theory/02-krel-relative.md
source_hash: "c55aaaf8"
translator: agent
reviewed_by: ""
---

::: definition def:krel-relatively-bounded (Toán tử bị chặn tương đối)
Cho $A$ và $B$ là các toán tử trong $\mathcal{H}$ với $D(A) \subset D(B)$. $B$ là **bị chặn tương đối** đối với $A$, hay $A$-bị chặn, nếu có $a, b \ge 0$ sao cho
$$ \lVert B x \rVert \le a \lVert A x \rVert + b \lVert x \rVert \qquad (x \in D(A)) . $$ {#eq:krel-relative}
Cận dưới đúng của các số $a$ mà với chúng có một $b$ thỏa @eq:krel-relative là **cận tương đối** của $B$ đối với $A$.
:::

Một $a$ nhỏ hơn thường cần một $b$ lớn hơn. Một toán tử bị chặn $B$ có cận tương đối $0$ (@exr:krel-bounded).

::: proposition prop:krel-relative-resolvent (Cận tương đối qua giải thức)
Cho $A$ tự liên hợp và $D(A) \subset D(B)$. Với $\mu \ne 0$ thực, $B (A - i\mu)^{-1}$ xác định trên toàn bộ $\mathcal{H}$; gọi $c(\mu) \in [0, \infty]$ là chuẩn của nó.

1. Nếu @eq:krel-relative đúng thì $c(\mu) \le a + b/|\mu|$.
2. Nếu $c(\mu) < \infty$ thì @eq:krel-relative đúng với $a = c(\mu)$ và $b = c(\mu) |\mu|$.
3. $c(\mu)$ không tăng khi $|\mu|$ tăng, và cận tương đối là $\lim_{|\mu| \to \infty} c(\mu)$.

Vậy $B$ là $A$-bị chặn với cận tương đối nhỏ hơn $1$ khi và chỉ khi $c(\mu) < 1$ với mọi $|\mu|$ đủ lớn.
:::

::: proof
Với $x \in D(A)$, $\langle A x, x \rangle$ là thực, nên các số hạng chéo triệt tiêu trong
$$ \lVert (A - i\mu) x \rVert^2 = \lVert A x \rVert^2 + \mu^2 \lVert x \rVert^2 . $$ {#eq:krel-pythagoras}
Toán tử $A - i\mu$ ánh xạ $D(A)$ lên $\mathcal{H}$ (@thm:sadj-basic-criterion), nên $(A - i\mu)^{-1}$ ánh xạ $\mathcal{H}$ lên $D(A) \subset D(B)$.

*Phần 1.* Với $X, Y \ge 0$ thực, $a X \le a \sqrt{X^2 + \mu^2 Y^2}$ và $b Y = \frac{b}{|\mu|} |\mu| Y \le \frac{b}{|\mu|} \sqrt{X^2 + \mu^2 Y^2}$. Với $X = \lVert A x \rVert$, $Y = \lVert x \rVert$ và @eq:krel-pythagoras,
$$ \lVert B x \rVert \le a X + b Y \le \Big( a + \frac{b}{|\mu|} \Big) \lVert (A - i\mu) x \rVert . $$
Với $y \in \mathcal{H}$, đặt $x = (A - i\mu)^{-1} y$. Khi đó $\lVert B (A - i\mu)^{-1} y \rVert \le (a + b/|\mu|) \lVert y \rVert$.

*Phần 2.* Với $x \in D(A)$, $\lVert B x \rVert = \lVert B (A - i\mu)^{-1} (A - i\mu) x \rVert \le c(\mu) (\lVert A x \rVert + |\mu| \lVert x \rVert)$.

Phần 3 là @exr:krel-relative-resolvent. Với khẳng định cuối: nếu @eq:krel-relative đúng với $a < 1$ thì phần 1 cho $c(\mu) < 1$ với $|\mu| > b/(1 - a)$; ngược lại, $c(\mu) < 1$ với một $\mu$ cho @eq:krel-relative với $a = c(\mu) < 1$ theo phần 2.
:::

Các cận tương đối thường được chứng minh trên một lõi. Cho $D$ là một lõi của một toán tử đóng $A$ (@def:ubd-core), cho $B$ đóng, và giả sử @eq:krel-relative đúng với mọi $x \in D$. Với $x \in D(A)$, chọn $x_n \in D$ sao cho $x_n \to x$ và $A x_n \to A x$. Theo @eq:krel-relative, $(B x_n)$ là một dãy Cauchy, nên $x \in D(B)$ và $B x_n \to B x$ vì $B$ đóng. Vậy $D(A) \subset D(B)$, và @eq:krel-relative đúng trên $D(A)$.

::: example ex:krel-oscillator-x (Vị trí so với dao động tử)
Cho $A$ là bao đóng của dao động tử $-\frac{d^2}{dx^2} + x^2$ trên $C_c^\infty(\mathbb{R})$, là một toán tử tự liên hợp (@ex:sadj-oscillator), và cho $B = M_x$, phép nhân với $x$ trên miền xác định tối đại của nó, là một toán tử đóng. Với $u \in C_c^\infty(\mathbb{R})$, tích phân từng phần cho
$$ \lVert x u \rVert^2 \le \lVert u' \rVert^2 + \lVert x u \rVert^2 = \langle u, A u \rangle \le \lVert A u \rVert \lVert u \rVert \le \Big( \frac{\varepsilon}{2} \lVert A u \rVert + \frac{1}{2\varepsilon} \lVert u \rVert \Big)^2 $$
với mọi $\varepsilon > 0$, vì $\sqrt{X Y} \le \frac12 (\varepsilon X + Y / \varepsilon)$. Theo lập luận về bao đóng ở trên, $D(A) \subset D(M_x)$ và $\lVert x u \rVert \le \frac\varepsilon2 \lVert A u \rVert + \frac{1}{2\varepsilon} \lVert u \rVert$ trên $D(A)$. Vậy cận tương đối của $x$ là $0$, mặc dù $x$ không bị chặn.
:::

Với hiđrô, hãy thử $V = -1/|x|$ trên các hàm Gauss. Với $u = e^{-r^2/2s^2}$ trong $\mathbb{R}^3$, tọa độ cực cho $\lVert u \rVert^2 = \pi^{3/2} s^3$, $\lVert V u \rVert^2 = 2\pi^{3/2} s$ và $\lVert \Delta u \rVert^2 = \frac{15}{4} \pi^{3/2} s^{-1}$, vì $\Delta u = (r^2 s^{-4} - 3 s^{-2}) u$. Vậy
$$ \frac{\lVert V u \rVert}{\lVert u \rVert} = \frac{\sqrt 2}{s} \to \infty , \qquad \frac{\lVert V u \rVert}{\lVert \Delta u \rVert} = \sqrt{\frac{8}{15}} \, s \to 0 \qquad (s \to 0) , $$ {#eq:krel-gaussian-ratios}
nên $V$ không bị chặn nhưng nhỏ so với $-\Delta$ trên các hàm tập trung trong một vùng hẹp (@fig:krel-relative). @thm:krel-kato chứng minh rằng cận tương đối của nó là $0$.

::: figure fig:krel-relative {fig=n12-krel-relative width=0.95}
(a) Các hàm Gauss $u = e^{-r^2/2s^2}$, được chuẩn hóa trong $L^2(\mathbb{R}^3)$, với $s = 1$, $\frac12$ và $\frac14$, theo $r$. (b) Các tỉ số của @eq:krel-gaussian-ratios theo $s$, trên các thang lôgarit: $\lVert V u \rVert / \lVert u \rVert$ tăng như $s^{-1}$, và $\lVert V u \rVert / \lVert \Delta u \rVert$ giảm như $s$.
:::

::: check chk:krel-relative
1. Cho $A$ tự liên hợp và không bị chặn, và $B = \lambda A$ với $\lambda > 0$. Tìm $c(\mu)$ và cận tương đối của $B$.
2. Cho $A = M_t$ và $B = M_{|t|^{1/2}}$ trên $L^2(\mathbb{R})$. Chứng minh rằng $c(\mu) = (2|\mu|)^{-1/2}$, nên cận tương đối là $0$.
:::

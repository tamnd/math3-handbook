---
title: "Lõi và miền bất biến"
source: content/N12-spectral-theory/05-stone-theorem/05-ston-cores.md
source_hash: "ad604130"
translator: agent
reviewed_by: ""
---

Một toán tử tự liên hợp thường được biết trước hết trên một không gian nhỏ gồm các hàm đẹp. Nhóm unita cho một phép kiểm tra đơn giản xem không gian đó có phải là một lõi hay không (@def:ubd-core).

::: theorem thm:ston-core (Các miền bất biến là lõi)
Cho $A$ tự liên hợp và cho $D \subset D(A)$ là một không gian con trù mật với $e^{itA} D \subset D$ với mọi $t$ thực. Khi đó $D$ là một lõi của $A$.
:::

::: proof
Cho $U(t) = e^{itA}$ và $B = A|_D$, một toán tử đối xứng có miền xác định trù mật. Cho $y \perp \operatorname{ran}(B + i)$, $x \in D$ và $g(t) = \langle y, U(t) x \rangle$. Theo phần 3 của @prop:ston-exp, $g'(t) = \langle y, i A U(t) x \rangle$, và $\langle y, (A + i) U(t) x \rangle = 0$ vì $U(t) x \in D$, nên $g' = g$. Khi đó $g(t) = e^t g(0)$ bị chặn, nên $\langle y, x \rangle = g(0) = 0$, và $y = 0$ vì $D$ trù mật. Với $\operatorname{ran}(B - i)$, $g' = -g$ và $t \to -\infty$ cho cùng kết luận.

Vậy $\operatorname{ran}(B \pm i)$ trù mật, và theo @cor:sadj-essential-criterion $B$ tự liên hợp cốt yếu. Bao đóng $\overline B$ của nó tự liên hợp và $\overline B \subset A$, nên $A = A^* \subset \overline B^* = \overline B$. Do đó $\overline B = A$.
:::

Tính bất biến là điểm mấu chốt: không có nó thì một không gian con trù mật của $D(A)$ không nhất thiết là một lõi, như $C_c^\infty(0, 1)$ trong miền xác định của toán tử tuần hoàn $P_0$ của @ex:spub-periodic, có bao đóng ở đó là toán tử với $u(0) = u(1) = 0$.

::: example ex:ston-cores-free (Các lõi của động lượng và của toán tử Laplace)
Các phép tịnh tiến $T(s)$ của @ex:ston-translations biến $C_c^\infty(\mathbb{R})$ vào chính nó, và $C_c^\infty(\mathbb{R})$ trù mật trong $L^2$ và nằm trong $H^1(\mathbb{R})$. Vậy $C_c^\infty(\mathbb{R})$ là một lõi của $P = -i \, d/dx$, và $\mathcal{S}(\mathbb{R})$ cũng vậy. Với $H = -\Delta$ trên $H^2(\mathbb{R}^n)$, phần 2 của @thm:fpde-schrodinger nói rằng $e^{-itH}$ biến $\mathcal{S}(\mathbb{R}^n)$ lên chính nó, và $\mathcal{S}(\mathbb{R}^n) \subset H^2(\mathbb{R}^n)$ trù mật (@prop:ftr-schwartz-dense). Vậy $\mathcal{S}(\mathbb{R}^n)$ là một lõi của $-\Delta$, mà không cần hàm cắt cụt như trong @prop:ubd-laplacian-core.
:::

## Các phép co giãn

Một phép co giãn kéo giãn một hàm và giữ nguyên chuẩn của nó. Dưới tác động của nó, toán tử Laplace và thế Coulomb được nhân với các lũy thừa của hệ số co giãn, và điều đó cho định lý virial của Chương 10.

::: proposition prop:ston-dilation (Nhóm co giãn)
Trên $L^2(\mathbb{R}^n)$ cho $(U(\theta) f)(x) = e^{n\theta/2} f(e^\theta x)$ với $\theta$ thực.

1. $U$ là một nhóm unita liên tục mạnh.
2. Toán tử sinh $D$ của nó có $\mathcal{S}(\mathbb{R}^n)$ là một lõi, và $D f = -i (x \cdot \nabla f + \frac n2 f)$ với $f \in \mathcal{S}(\mathbb{R}^n)$.
3. $\mathcal{F} U(\theta) = U(-\theta) \mathcal{F}$, và $U(\theta) (-\Delta) U(\theta)^{-1} = e^{-2\theta} (-\Delta)$. Nếu $V$ là một hàm Borel trên $\mathbb{R}^n$ với $V(rx) = r^{-\beta} V(x)$ với $r > 0$, thì $U(\theta) M_V U(\theta)^{-1} = e^{-\beta\theta} M_V$.
:::

::: proof
*Phần 1.* Mỗi $U(\theta)$ là unita và $U(\theta + \varphi) = U(\theta) U(\varphi)$ theo @exr:ston-dilation-unitary. Với $f \in C_c(\mathbb{R}^n)$ có giá trong $|x| \le r$, các hàm $U(\theta) f$ với $|\theta| \le 1$ có giá trong $|x| \le e r$ và dần đều tới $f$, nên cũng hội tụ trong $L^2$. Một lập luận $3\varepsilon$ mở rộng điều này cho mọi $f$.

*Phần 2.* Các phép co giãn biến $\mathcal{S}(\mathbb{R}^n)$ lên chính nó. Với $f \in \mathcal{S}(\mathbb{R}^n)$, quy tắc dây chuyền cho
$$ \frac{\partial}{\partial\theta} (U(\theta) f)(x) = e^{n\theta/2} ( \frac n2 f(e^\theta x) + e^\theta x \cdot \nabla f(e^\theta x) ) = (U(\theta) g)(x) , \qquad g = x \cdot \nabla f + \frac n2 f \in \mathcal{S} . $$
Vậy $U(\theta) f - f = \int_0^\theta U(\varphi) g \, d\varphi$ theo từng điểm, và cũng đúng trong $L^2$, vì cả hai có tích trong với mỗi $y \in C_c(\mathbb{R}^n)$ bằng $\int_0^\theta \langle y, U(\varphi) g \rangle \, d\varphi$ (theo @thm:fub-fubini với vế thứ nhất). Do đó $(U(\theta) f - f)/\theta = \frac1\theta \int_0^\theta U(\varphi) g \, d\varphi \to g$ trong $L^2$, nên $f \in D(D)$ với $i D f = g$. Không gian $\mathcal{S}(\mathbb{R}^n)$ trù mật và bất biến, nên nó là một lõi theo @thm:ston-core.

*Phần 3.* Phép thế $x \mapsto e^{-\theta} x$ trong phép biến đổi cho $\widehat{U(\theta) f}(\xi) = e^{-n\theta/2} \hat f(e^{-\theta} \xi) = (U(-\theta) \hat f)(\xi)$. Khi đó $\mathcal{F} U(\theta) (-\Delta) U(-\theta) \mathcal{F}^{-1} = U(-\theta) M_{4\pi^2 |\xi|^2} U(\theta)$, là phép nhân với $4\pi^2 |e^{-\theta} \xi|^2 = e^{-2\theta} 4\pi^2 |\xi|^2$, trên miền xác định $\{ \hat f : |\xi|^2 \hat f \in L^2 \}$ mà các phép co giãn giữ nguyên. Cuối cùng $(U(\theta) M_V U(-\theta) f)(x) = e^{n\theta/2} V(e^\theta x) e^{-n\theta/2} f(x) = e^{-\beta\theta} V(x) f(x)$.
:::

Vậy $U(\theta)$ biến $H = -\Delta + V$, với $V$ thuần nhất bậc $-\beta$ (với thế Coulomb, $\beta = 1$), thành $e^{-2\theta}(-\Delta) + e^{-\beta\theta} V$. Với một vectơ riêng $\psi$, đạo hàm theo $\theta$ của $\langle U(\theta) \psi, H U(\theta) \psi \rangle$ tại $0$ phải triệt tiêu, và điều đó cho $2 \langle \psi, -\Delta \psi \rangle = \beta \langle \psi, -V \psi \rangle$; Chương 10 chứng minh định lý virial này. @fig:ston-dilation vẽ các phép co giãn của một hàm bướu.

::: figure fig:ston-dilation {fig=n12-ston-dilation width=0.95}
(a) Hàm bướu $f(x) = (1 - x^2)^2$ và $U(\theta) f$ với $\theta = \pm 0.5$. (b) Các mật độ $|U(\theta) f|^2$, tất cả đều có diện tích $\frac{256}{315}$.
:::

::: check chk:ston-cores
1. Cho $f \in \mathcal{S}(\mathbb{R})$ thực. Chứng minh rằng $\langle f, D f \rangle = 0$, với $D$ như trong @prop:ston-dilation.
2. Chứng minh rằng $C_c^\infty(0, \infty)$, xem như một không gian con của $L^2(\mathbb{R})$, bất biến dưới các phép co giãn nhưng không bất biến dưới các phép tịnh tiến.
:::

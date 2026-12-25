---
title: "Các dạng: định lý KLMN và bất đẳng thức Hardy"
source: content/N12-spectral-theory/07-perturbation-theory/04-krel-klmn.md
source_hash: "85ff6d58"
translator: agent
reviewed_by: ""
---

Thế $-c/|x|^2$ trong $\mathbb{R}^3$ không thuộc $L^2 + L^\infty$ (@exr:krel-power), và thế delta không phải là một hàm. Cả hai đều nhỏ so với $-\Delta$ theo nghĩa của các dạng. Cho $A \ge 0$ tự liên hợp với dạng đóng $q$ và miền xác định của dạng $Q(q) = D(A^{1/2})$ (@thm:qfrm-representation).

::: theorem thm:krel-klmn (Định lý KLMN)
Cho $\beta$ là một dạng nửa song tuyến đối xứng trên $Q(q)$ với
$$ |\beta(u)| \le a \, q(u) + b \lVert u \rVert^2 \qquad (u \in Q(q)) $$ {#eq:krel-form-bound}
với $a < 1$ và $b \ge 0$ nào đó. Khi đó $q + \beta$ trên $Q(q)$ đóng và bị chặn dưới bởi $-b$. Vậy có đúng một toán tử tự liên hợp $C \ge -b$ với $D(C) \subset Q(q)$ và $\langle u, C v \rangle = q(u, v) + \beta(u, v)$ với mọi $u \in Q(q)$ và $v \in D(C)$. Mọi lõi của dạng $q$ là một lõi của dạng $q + \beta$.
:::

Đây là **định lý KLMN**, theo tên Kato, Lions, Lax, Milgram và Nelson. Nếu $\beta(u, v) = \int V \bar u v$ với một hàm thực $V$, ta viết toán tử $C$ của @thm:krel-klmn là $A \dotplus V$, mở rộng ký hiệu của @exr:qfrm-form-sum, và là $-\Delta + V$ khi $A = -\Delta$.

::: proof
Theo @eq:krel-form-bound, $(q + \beta)(u) \ge (1 - a) q(u) - b \lVert u \rVert^2 \ge -b \lVert u \rVert^2$. Lấy các chuẩn của dạng $\lVert u \rVert_q^2 = q(u) + \lVert u \rVert^2$ của $q$ và $\lVert u \rVert_{q + \beta}^2 = (q + \beta)(u) + (1 + b) \lVert u \rVert^2$ của $q + \beta$. Lại theo @eq:krel-form-bound,
$$ (1 - a) \lVert u \rVert_q^2 \le \lVert u \rVert_{q + \beta}^2 \le (1 + a + 2b) \lVert u \rVert_q^2 . $$
Vậy hai chuẩn tương đương trên $Q(q)$. $Q(q)$ đầy đủ theo chuẩn thứ nhất, nên cũng đầy đủ theo chuẩn thứ hai, và $q + \beta$ đóng. Các chuẩn tương đương có cùng các không gian con trù mật, từ đó suy ra điều nói về các lõi của dạng. @thm:qfrm-representation cho $C$.
:::

Với $A = -\Delta$ trên $H^2(\mathbb{R}^n)$, $A^{1/2}$ là nhân tử $2\pi |\xi|$ (@prop:spub-laplacian), nên $Q(q) = H^1(\mathbb{R}^n)$ và $q(u) = \int 4\pi^2 |\xi|^2 |\hat u|^2 \, d\xi = \lVert \nabla u \rVert^2$. $H^2$ là một lõi của dạng theo phần 2 của @thm:qfrm-representation, và $C_c^\infty(\mathbb{R}^n)$ cũng vậy, vì nó trù mật trong $H^2$ theo chuẩn mạnh hơn của $H^2$ (@prop:ubd-laplacian-core).

## Bất đẳng thức Hardy

::: theorem thm:krel-hardy (Bất đẳng thức Hardy)
Cho $n \ge 3$. Với mọi $u \in H^1(\mathbb{R}^n)$,
$$ \int_{\mathbb{R}^n} \frac{|u(x)|^2}{|x|^2} \, dx \le \frac{4}{(n - 2)^2} \int_{\mathbb{R}^n} |\nabla u(x)|^2 \, dx , $$ {#eq:krel-hardy}
và không có hằng số nhỏ hơn nào đúng với mọi $u \in H^1(\mathbb{R}^n)$.
:::

Đây là **bất đẳng thức Hardy cho toán tử Laplace**. Trong $\mathbb{R}^3$, hằng số là $4$.

::: proof
Cho $u \in C_c^\infty(\mathbb{R}^n)$, $c = \frac{n - 2}{2}$ và $F(x) = x / |x|^2$, nên $|F|^2 = |x|^{-2}$ và $\operatorname{div} F = (n - 2) |x|^{-2}$ với $x \ne 0$. Vì $2 \operatorname{Re}(\bar u \nabla u) = \nabla |u|^2$,
$$ 0 \le \int |\nabla u + c F u|^2 = \int |\nabla u|^2 + c^2 \int \frac{|u|^2}{|x|^2} + c \int F \cdot \nabla |u|^2 . $$
Lấy tích phân từng phần của số hạng cuối trên $\{|x| > \varepsilon\}$. Số hạng biên không quá $\varepsilon^{-1} \sup |u|^2$ nhân với diện tích $\omega \varepsilon^{n-1}$ của mặt cầu, và tích này dần tới $0$ khi $\varepsilon \to 0$ vì $n \ge 3$. Vậy $c \int F \cdot \nabla |u|^2 = -c(n - 2) \int |u|^2 |x|^{-2} = -2c^2 \int |u|^2 |x|^{-2}$, và bất đẳng thức trở thành $c^2 \int |u|^2 |x|^{-2} \le \int |\nabla u|^2$, tức là @eq:krel-hardy. Với $u \in H^1$, chọn $u_k \in C_c^\infty$ sao cho $u_k \to u$ trong $H^1$ và, theo một dãy con, hầu khắp nơi (@prop:lsp-riesz-subsequence). Bổ đề Fatou cho @eq:krel-hardy với $u$.

*Hằng số.* Với $0 < \varepsilon < 1$, đặt $u_\varepsilon(x) = \varphi(|x|)$ với $\varphi(r) = r^{\varepsilon - c} (1 - r)$ khi $r < 1$ và $\varphi = 0$ khi $r \ge 1$. Khi đó $u_\varepsilon \in H^1(\mathbb{R}^n)$, và theo tọa độ cực,
$$ \begin{gathered} \int \frac{|u_\varepsilon|^2}{|x|^2} = \omega \int_0^1 r^{2\varepsilon - 1} (1 - r)^2 \, dr = \frac{\omega}{\varepsilon (2\varepsilon + 1)(2\varepsilon + 2)} , \\ \int |\nabla u_\varepsilon|^2 = \omega \int_0^1 r^{2\varepsilon - 1} \big( (\varepsilon - c) - (\varepsilon - c + 1) r \big)^2 \, dr . \end{gathered} $$
Tích phân thứ hai bằng $\omega (\varepsilon - c)^2 / 2\varepsilon$ cộng với một số hạng vẫn bị chặn khi $\varepsilon \to 0$. Vậy tỉ số của tích phân bên phải và tích phân bên trái dần tới $c^2$ (@fig:krel-hardy), và không hằng số nào nhỏ hơn $1/c^2$ là đủ.
:::

::: figure fig:krel-hardy {fig=n12-krel-hardy width=0.95}
(a) Các hàm xuyên tâm $\varphi(r) = r^{\varepsilon - 1/2} (1 - r)$ của họ $u_\varepsilon$ trong $\mathbb{R}^3$, với $\varepsilon = 0.4$, $0.2$ và $0.1$, được co giãn để có giá trị $1$ tại $r = 0.1$. (b) Tỉ số $\int |\nabla u_\varepsilon|^2 / \int |u_\varepsilon|^2 |x|^{-2}$ theo $\varepsilon$. Nó bằng $(\varepsilon + \frac12)^2$ và giảm tới $c^2 = \frac14$, nghịch đảo của hằng số tốt nhất $4$, khi $\varepsilon \to 0$.
:::

::: example ex:krel-inverse-square (Thế $-c/|x|^2$ trong $\mathbb{R}^3$)
Cho $\beta(u) = -c \int |u|^2 |x|^{-2}$ trên $H^1(\mathbb{R}^3)$ với $c > 0$. Theo @eq:krel-hardy, $|\beta(u)| \le 4c \lVert \nabla u \rVert^2$.

Với $c < \frac14$, @eq:krel-form-bound đúng với $a = 4c < 1$ và $b = 0$. Theo định lý KLMN, $-\Delta \dotplus (-c/|x|^2)$ tự liên hợp và $\ge 0$, và $C_c^\infty(\mathbb{R}^3)$ là một lõi của dạng.

Với $c > \frac14$, vì hằng số là tốt nhất nên có $u \in H^1$ sao cho $\lVert \nabla u \rVert^2 < c \int |u|^2 |x|^{-2}$, do đó $(q + \beta)(u) < 0$. Với $u_\lambda(x) = u(\lambda x)$, cả hai tích phân được nhân với $\lambda^{2 - 3}$, còn $\lVert u_\lambda \rVert^2$ được nhân với $\lambda^{-3}$, nên $(q + \beta)(u_\lambda) / \lVert u_\lambda \rVert^2 = \lambda^2 (q + \beta)(u) / \lVert u \rVert^2 \to -\infty$ khi $\lambda \to \infty$. Dạng này không bị chặn dưới, nên không có toán tử tự liên hợp bị chặn dưới nào nhận nó làm dạng, và $c = \frac14$ là một ngưỡng. @exr:krel-half-line gặp lại ngưỡng này trên nửa đường thẳng.
:::

## Thế delta

Trong một chiều, $|u(0)|^2$ bị chặn theo nghĩa của các dạng đối với $-\frac{d^2}{dx^2}$ với cận tương đối $0$. Thật vậy, với $u \in H^1(\mathbb{R})$, $|u(0)|^2 = -\int_0^\infty (|u|^2)' \, dx \le 2 \int_0^\infty |u| |u'|$, và điều tương tự đúng trên $(-\infty, 0)$. Trung bình của hai đánh giá cho $|u(0)|^2 \le \lVert u \rVert \lVert u' \rVert \le \varepsilon \lVert u' \rVert^2 + \frac{1}{4\varepsilon} \lVert u \rVert^2$ với mọi $\varepsilon > 0$.

::: proposition prop:krel-delta (Tương tác điểm)
Cho $\alpha \in \mathbb{R}$. Dạng $q_\alpha(u) = \lVert u' \rVert^2 + \alpha |u(0)|^2$ trên $H^1(\mathbb{R})$ đóng và bị chặn dưới. Toán tử $H_\alpha$ của nó có miền xác định gồm các $u \in H^1(\mathbb{R})$ mà thu hẹp lên $(-\infty, 0)$ và $(0, \infty)$ thuộc $H^2$ và thỏa $u'(0+) - u'(0-) = \alpha u(0)$, và $H_\alpha u = -u''$ ngoài $0$.
:::

$H_\alpha$ là **tương tác điểm** $-\frac{d^2}{dx^2} + \alpha \delta$, còn gọi là **thế delta**. Phép chứng minh là @exr:krel-delta. Điều kiện bước nhảy có được khi lấy tích phân của $-u'' + \alpha \delta u = E u$ qua $0$.

::: example ex:krel-delta-bound-state (Trạng thái liên kết của thế delta)
Cho $\alpha < 0$ và $\psi(x) = e^{\alpha |x| / 2} \in H^1(\mathbb{R})$. Các đạo hàm một phía của nó tại $0$ là $\pm \frac\alpha2$, nên $\psi'(0+) - \psi'(0-) = \alpha = \alpha \psi(0)$, và $\psi \in D(H_\alpha)$. Ngoài $0$, $-\psi'' = -\frac{\alpha^2}{4} \psi$. Vậy $-\frac{\alpha^2}{4}$ là một trị riêng của $H_\alpha$. Với $\alpha \ge 0$, dạng này $\ge 0$, nên không có trị riêng âm.
:::

::: check chk:krel-klmn
1. Chứng minh rằng bất đẳng thức $|u(0)|^2 \le \varepsilon \lVert u' \rVert^2 + \frac{1}{4\varepsilon} \lVert u \rVert^2$ và định lý KLMN cho $H_\alpha \ge -\frac{\alpha^2}{4}$ với $\alpha < 0$, nhờ cách chọn $\varepsilon$.
2. Trong $\mathbb{R}^5$, định lý KLMN cùng với bất đẳng thức Hardy định nghĩa $-\Delta \dotplus (-c/|x|^2)$ với những $c$ nào?
:::

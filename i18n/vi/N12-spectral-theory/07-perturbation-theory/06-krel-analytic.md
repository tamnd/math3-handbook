---
title: "Các họ giải tích"
source: content/N12-spectral-theory/07-perturbation-theory/06-krel-analytic.md
source_hash: "0d92b269"
translator: agent
reviewed_by: ""
---

::: definition def:krel-analytic-family (Họ giải tích kiểu (A))
Cho $D \subset \mathbb{C}$ mở và liên thông. Một họ các toán tử đóng $T(\beta)$, $\beta \in D$, là một **họ giải tích kiểu (A)** nếu mọi $T(\beta)$ có cùng miền xác định $D_0$ và $\beta \mapsto T(\beta) x$ giải tích trên $D$ với mọi $x \in D_0$. Họ này là tự liên hợp nếu $D$ cắt $\mathbb{R}$ và $T(\beta)$ tự liên hợp với mọi $\beta \in D$ thực.
:::

Cho $A$ tự liên hợp và $B$ đối xứng với @eq:krel-relative. Với $|\beta| a < 1$, $\lVert A u \rVert \le \lVert (A + \beta B) u \rVert + |\beta| (a \lVert A u \rVert + b \lVert u \rVert)$, nên các chuẩn đồ thị của $A$ và $A + \beta B$ tương đương và $A + \beta B$ đóng trên $D(A)$. Vậy $A + \beta B$, $|\beta| < 1/a$, là một họ giải tích kiểu (A), và họ này tự liên hợp theo @thm:krel-kato-rellich.

::: theorem thm:krel-rellich (Định lý Rellich)
Cho $T(\beta)$ là một họ giải tích kiểu (A) tự liên hợp trên $D$, cho $\beta_0 \in D$ thực, và cho $E_0$ là một trị riêng cô lập của $T(\beta_0)$ có bội $1$, với vectơ riêng $\psi_0$. Khi đó có một đĩa $U$ quanh $\beta_0$, một $\varepsilon > 0$ và các hàm giải tích $E \colon U \to \mathbb{C}$ và $\psi \colon U \to \mathcal{H}$ sao cho $E(\beta_0) = E_0$, $\psi(\beta_0) = \psi_0$, $\psi(\beta) \ne 0$ và $T(\beta) \psi(\beta) = E(\beta) \psi(\beta)$. Với $\beta \in U$, $E(\beta)$ là điểm $z$ duy nhất của $\sigma(T(\beta))$ thỏa $|z - E_0| < \varepsilon$. Với $\beta$ thực, nó là thực và có bội $1$.
:::

::: proof
*Giải thức.* Cố định $z_0 \in \rho(T(\beta_0))$ và viết $R_0(z) = (z - T(\beta_0))^{-1}$. Với mỗi $\beta$, $T(\beta) R_0(z_0)$ đóng và xác định trên toàn bộ $\mathcal{H}$, nên nó bị chặn theo định lý đồ thị đóng (@thm:omap-closed-graph). Mỗi $\beta \mapsto F(\beta) y = T(\beta) R_0(z_0) y$ là giải tích, nên bị chặn trên các đĩa đóng trong $D$, và $\lVert F(\beta) \rVert$ cũng vậy theo định lý Banach-Steinhaus (@thm:omap-banach-steinhaus). Công thức Cauchy $F(\beta) y = \frac{1}{2\pi i} \oint F(\zeta) y \, \frac{d\zeta}{\zeta - \beta}$ đúng với mỗi $y$, và cùng với cận này nó cho thấy các tỉ sai phân của $F$ hội tụ theo chuẩn, nên $F$ giải tích theo chuẩn. Gọi $\Gamma$ là đường tròn $|z - E_0| = \varepsilon$, với $\varepsilon$ nhỏ đến mức $E_0$ là điểm duy nhất của $\sigma(T(\beta_0))$ trong đĩa đóng. Với $z \in \Gamma$, đặt
$$ K(\beta, z) = \big( F(\beta) - F(\beta_0) \big) \big( I + (z_0 - z) R_0(z) \big) = \big( T(\beta) - T(\beta_0) \big) R_0(z) . $$
Nó giải tích theo $\beta$, liên tục theo $z$, và $K(\beta_0, z) = 0$, nên $\lVert K(\beta, z) \rVert \le \frac12$ với $z \in \Gamma$ và $\beta$ trong một đĩa $U$ quanh $\beta_0$. Trên $D_0$, $z - T(\beta) = (I - K(\beta, z)) (z - T(\beta_0))$, nên $\Gamma \subset \rho(T(\beta))$ và
$$ R(\beta, z) = R_0(z) \big( I - K(\beta, z) \big)^{-1} , $$
là hàm giải tích theo $\beta$ theo chuẩn, nhờ chuỗi Neumann, và liên tục theo $z$.

*Trị riêng.* Phép chiếu Riesz $P(\beta) = \frac{1}{2\pi i} \oint_\Gamma R(\beta, z) \, dz$ giải tích theo $\beta$, và $P(\beta_0)$ là phép chiếu lên $\mathbb{C} \psi_0$ theo @prop:krel-riesz-projection. Sau khi thu nhỏ $U$, $\lVert P(\beta) - P(\beta_0) \rVert < 1$, và lập luận trong phép chứng minh @thm:krel-stability cho $\dim \operatorname{ran} P(\beta) = 1$. Đặt $\psi(\beta) = P(\beta) \psi_0$. Nó giải tích, $\psi(\beta_0) = \psi_0$, và $\psi(\beta) \ne 0$ trên một $U$ nhỏ hơn. Theo các phần 1 và 2 của @prop:krel-riesz-projection, $\operatorname{ran} P(\beta) = \mathbb{C} \psi(\beta)$ nằm trong $D_0$, bất biến dưới $T(\beta)$, và phần của $\sigma(T(\beta))$ bên trong $\Gamma$ là trị riêng duy nhất $E(\beta)$ của $T(\beta)$ trên đó. Như trong phần 1 của @prop:krel-riesz-projection, $T(\beta) P(\beta) = \frac{1}{2\pi i} \oint_\Gamma z R(\beta, z) \, dz$ là giải tích, nên
$$ E(\beta) = \frac{\langle \psi_0, T(\beta) P(\beta) \psi_0 \rangle}{\langle \psi_0, P(\beta) \psi_0 \rangle} $$
là giải tích. Mẫu số khác $0$ trên một $U$ nhỏ hơn, vì nó dần tới $\lVert \psi_0 \rVert^2$. Với $\beta$ thực, $T(\beta)$ tự liên hợp, nên $E(\beta)$ thực, và $P(\beta)$ là phép chiếu lên $\ker(T(\beta) - E(\beta))$ theo phần 3, nên bội là $1$.
:::

Phép chứng minh cũng cho thấy $T(\beta_0) P(\beta) = \frac{1}{2\pi i} \oint_\Gamma (z R_0(z) - I) (I - K(\beta, z))^{-1} \, dz$ giải tích theo chuẩn, vì $T(\beta_0) R_0(z) = z R_0(z) - I$. Vậy $T(\beta_0) \psi(\beta) = T(\beta_0) P(\beta) \psi_0$ giải tích, và $\psi$ là hàm giải tích vào $D_0$ với chuẩn đồ thị của $T(\beta_0)$.

## Chuỗi Rayleigh-Schrödinger

Cho $H_0$ tự liên hợp với giải thức compact. Theo @thm:spub-compact-resolvent, nó có một cơ sở trực chuẩn gồm các vectơ riêng $\psi_k$, $k \ge 0$, với các trị riêng $\lambda_k$. Cho $\lambda_0$ là trị riêng đơn, và cho $B$ đối xứng và $H_0$-bị chặn. Chuỗi Taylor $E(\beta) = \sum_{j \ge 0} E_j \beta^j$ của trị riêng của $H_0 + \beta B$ ở gần $\lambda_0$ là **chuỗi Rayleigh-Schrödinger**.

::: proposition prop:krel-rayleigh-schrodinger (Hai số hạng đầu tiên)
Trong tình huống này, trị riêng $E(\beta)$ của $H_0 + \beta B$ với $E(0) = \lambda_0$ giải tích ở gần $\beta = 0$, và
$$ E_1 = \langle \psi_0, B \psi_0 \rangle , \qquad E_2 = - \sum_{k \ge 1} \frac{|\langle \psi_k, B \psi_0 \rangle|^2}{\lambda_k - \lambda_0} . $$ {#eq:krel-second-order}
:::

::: proof
Theo @thm:krel-rellich, áp dụng cho họ $H_0 + \beta B$, $E$ và $\psi$ giải tích ở gần $0$. Vì $\langle \psi_0, \psi(0) \rangle = 1$, $\varphi(\beta) = \psi(\beta) / \langle \psi_0, \psi(\beta) \rangle$ giải tích ở gần $0$, với $\langle \psi_0, \varphi(\beta) \rangle = 1$. Nó là hàm giải tích vào $D(H_0)$ với chuẩn đồ thị, và $B$ bị chặn trên không gian này, nên $B \varphi(\beta)$ giải tích và các hệ số Taylor của nó là $B$ tác động lên các hệ số của $\varphi$. Viết $\varphi(\beta) = \psi_0 + \beta \varphi_1 + O(\beta^2)$, trong đó $\langle \psi_0, \varphi_1 \rangle = 0$. Lấy tích trong của $(H_0 + \beta B) \varphi = E \varphi$ với $\psi_k$, và dùng $\langle \psi_k, H_0 \varphi \rangle = \lambda_k \langle \psi_k, \varphi \rangle$:
$$ (E(\beta) - \lambda_k) \langle \psi_k, \varphi(\beta) \rangle = \beta \langle \psi_k, B \varphi(\beta) \rangle . $$
Với $k = 0$, đó là $E(\beta) - \lambda_0 = \beta \langle \psi_0, B \varphi(\beta) \rangle$, và các số hạng bậc $\beta$ và $\beta^2$ cho $E_1 = \langle \psi_0, B \psi_0 \rangle$ và $E_2 = \langle \psi_0, B \varphi_1 \rangle = \langle B \psi_0, \varphi_1 \rangle$. Với $k \ge 1$, các số hạng bậc $\beta$ cho $(\lambda_0 - \lambda_k) \langle \psi_k, \varphi_1 \rangle = \langle \psi_k, B \psi_0 \rangle$, nên
$$ \varphi_1 = - \sum_{k \ge 1} \frac{\langle \psi_k, B \psi_0 \rangle}{\lambda_k - \lambda_0} \, \psi_k , $$
và $\langle B \psi_0, \varphi_1 \rangle$ là @eq:krel-second-order.
:::

Với trạng thái cơ bản, $\lambda_k > \lambda_0$, nên $E_2 \le 0$.

::: proposition prop:krel-hellmann-feynman (Định lý Hellmann-Feynman)
Cho $A$ và $B$ như trong @thm:krel-kato-rellich, và cho $E(\beta)$ và $\psi(\beta)$ như trong @thm:krel-rellich với họ $A + \beta B$. Khi đó, với $\beta \in U$ thực,
$$ E'(\beta) = \frac{\langle \psi(\beta), B \psi(\beta) \rangle}{\lVert \psi(\beta) \rVert^2} . $$
:::

Đây là **định lý Hellmann-Feynman**; @exr:krel-hellmann-feynman chứng minh nó.

## Các trị riêng cắt nhau

::: example ex:krel-crossing (Hai trị riêng cắt nhau và hai trị riêng tránh nhau)
Cho $\gamma \ge 0$ và
$$ T(\beta) = \begin{pmatrix} \beta & \gamma \\ \gamma & -\beta \end{pmatrix} \quad \text{trên } \mathbb{C}^2 , \qquad \text{với các trị riêng } \pm \sqrt{\beta^2 + \gamma^2} . $$
Với $\gamma = 0$, các trị riêng $\beta$ và $-\beta$ giải tích và cắt nhau tại $\beta = 0$, nơi trị riêng $0$ có bội $2$. @thm:krel-rellich không áp dụng được ở đó, nhưng các nhánh vẫn giải tích. Với $\gamma > 0$, các trị riêng không bao giờ gặp nhau trên $\mathbb{R}$: khe tại $\beta = 0$ là $2\gamma$, và ta nói các trị riêng tránh nhau (@fig:krel-crossing). Nhưng $\sqrt{\beta^2 + \gamma^2}$ có các điểm rẽ nhánh tại $\beta = \pm i\gamma$, nơi hai trị riêng gặp nhau, nên chuỗi Taylor của nó tại $0$ có bán kính $\gamma$. Một khe nhỏ có nghĩa là một đĩa hội tụ nhỏ.
:::

::: figure fig:krel-crossing {fig=n12-krel-crossing width=0.95}
Các trị riêng của @ex:krel-crossing theo $\beta$ thực. (a) Với $\gamma = 0$, các đường thẳng $\pm\beta$ cắt nhau tại $\beta = 0$. (b) Với $\gamma = 0.3$, các đường cong $\pm\sqrt{\beta^2 + \gamma^2}$ giữ khe $2\gamma$ tại $\beta = 0$; các đường đứt nét là các đường của phần (a).
:::

::: check chk:krel-analytic
1. Cho $T(\beta) = \operatorname{diag}(0, 1) + \beta \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$. Tìm $E_1$ và $E_2$ của trị riêng ở gần $0$ từ @eq:krel-second-order, và so sánh với trị riêng chính xác $\frac12 (1 - \sqrt{1 + 4\beta^2})$.
2. Với họ của @ex:krel-crossing khi $\gamma > 0$, chuỗi của $\sqrt{\beta^2 + \gamma^2}$ tại $0$ phân kỳ khi $\beta$ thực vượt ra ngoài những giá trị nào?
:::

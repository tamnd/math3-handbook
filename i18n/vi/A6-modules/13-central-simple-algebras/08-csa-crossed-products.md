---
title: Tích chéo
source: content/A6-modules/13-central-simple-algebras/08-csa-crossed-products.md
source_hash: "4cd796c6"
translator: agent
reviewed_by: ""
---

## Tích chéo {#sec:csa-link-a5 link=A5}

Mục tùy chọn này nối với lý thuyết Galois. A5 nghiên cứu một [[galois-extension|mở rộng Galois]] hữu hạn $L/k$ qua [[galois-group|nhóm Galois]] $G$ của nó. Một mở rộng như vậy dựng ra các đại số đơn tâm chứa $L$ làm một trường con tối đại. Theo một định lý của Brauer, Hasse và Noether và của Albert, mỗi đại số chia tâm trên một mở rộng hữu hạn của $\mathbb{Q}$ là một đại số cyclic, nói riêng là một tích chéo [@brauerhassenoether1932]. Mục này phát biểu các sự kiện. A10 chứng minh các sự kiện dưới đây về tích chéo và về $\operatorname{Br}(L/k)$ bằng đối đồng điều Galois. Định lý về các đại số cyclic cần đến lý thuyết số, và A10 không chứng minh nó.

**Tích chéo.** Cho $L/k$ là mở rộng Galois bậc $n$ với nhóm $G$. Cho $c : G \times G \to L^\times$ thỏa
$$ c(\sigma, \tau)\, c(\sigma\tau, \rho) = \sigma\bigl(c(\tau, \rho)\bigr)\, c(\sigma, \tau\rho) \quad \text{với mọi } \sigma, \tau, \rho \in G . $$ {#eq:csa-cocycle}
Tích chéo $(L, G, c)$ là không gian vectơ trên $L$ có một cơ sở $u_\sigma$, mỗi phần tử ứng với một $\sigma \in G$, và tích cho bởi
$$ u_\sigma\, x = \sigma(x)\, u_\sigma \quad (x \in L), \qquad u_\sigma u_\tau = c(\sigma, \tau)\, u_{\sigma\tau} . $$
Điều kiện @eq:csa-cocycle nói rằng $(u_\sigma u_\tau) u_\rho = u_\sigma (u_\tau u_\rho)$. Đại số $(L, G, c)$ là đại số đơn tâm trên $k$ có bậc $n$, và $L$ là một trường con tối đại. Một cơ sở mới $b_\sigma u_\sigma$ với $b_\sigma \in L^\times$ cho cùng đại số đó và làm thay đổi $c$. Các hàm $c$ sai khác phép thay đổi này tạo thành nhóm đối đồng điều $H^2(G, L^\times)$. Các lớp trong $\operatorname{Br}(k)$ mà $L$ phân rã tạo thành một nhóm con $\operatorname{Br}(L/k)$, và $[(L, G, c)] \leftrightarrow [c]$ là một đẳng cấu $\operatorname{Br}(L/k) \cong H^2(G, L^\times)$.

**Đại số cyclic.** Cho $G$ là nhóm cyclic cấp $n$ với phần tử sinh $\sigma$, và cho $b \in k^\times$. Đại số cyclic $(L/k, \sigma, b)$ có cơ sở $1, u, \dots, u^{n-1}$ trên $L$, với $ux = \sigma(x)u$ cho $x \in L$ và $u^n = b$. Lớp của nó là $1$ đúng khi $b$ là một [[field-norm|chuẩn của mở rộng]] $N_{L/k}(\gamma)$ với $\gamma \in L^\times$, và
$$ \operatorname{Br}(L/k) \cong k^\times / N_{L/k}(L^\times) . $$

**Đại số quaternion là đại số cyclic.** Cho $a \in k$ khác không và không là một số chính phương, và đặt $L = k + ki \cong k(\sqrt a)$ bên trong $(a, b)_k$, với $\sigma(\sqrt a) = -\sqrt a$. Khi đó $ji = \sigma(i)j$ và $j^2 = b$, nên $(a, b)_k = (L/k, \sigma, b)$ với $u = j$. Viết $x = \alpha + \beta j$ với $\alpha = x_0 + x_1 i$ và $\beta = x_2 + x_3 i$ trong $L$. Vì $N_{L/k}(x_0 + x_1\sqrt a) = x_0^2 - ax_1^2$, @eq:csa-norm trở thành
$$ N(x) = N_{L/k}(\alpha) - b\, N_{L/k}(\beta) . $$
Nếu $N(x) = 0$ với $x \neq 0$ thì $\beta \neq 0$ và $b = N_{L/k}(\alpha/\beta)$. Ngược lại, nếu $b = N_{L/k}(\gamma)$ thì $\gamma + j$ có chuẩn $0$. Vậy theo @prop:csa-quaternion-simple, $(a, b)_k \cong M_2(k)$ đúng khi $b$ là một chuẩn từ $k(\sqrt a)$. Với $\mathbb{Q}(\sqrt{-1})/\mathbb{Q}$, số $-1$ không là một chuẩn, vì $x^2 + y^2 = -1$ không có nghiệm hữu tỉ. Vậy $(-1, -1)_{\mathbb{Q}}$ là một vành chia, như @ex:csa-hamilton đã chỉ ra.

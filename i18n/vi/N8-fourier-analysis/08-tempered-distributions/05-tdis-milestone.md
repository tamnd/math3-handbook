---
title: "Cột mốc"
source: content/N8-fourier-analysis/08-tempered-distributions/05-tdis-milestone.md
source_hash: "34ff5fa3"
translator: agent
reviewed_by: ""
---

Trong Chương 5, phép biến đổi ánh xạ $L^1(\mathbb{R}^n)$ vào các hàm liên tục, và nghịch đảo của nó cần thêm một giả thiết. Trong Chương 6 nó là một toán tử unita, nhưng chỉ trên $L^2(\mathbb{R}^n)$. Trên $\mathcal{S}'(\mathbb{R}^n)$ không còn hạn chế nào trong hai hạn chế đó. Định lý tiếp theo là cột mốc của tập này. Với $T \in \mathcal{S}'(\mathbb{R}^n)$, gọi $\check T$ là phiếm hàm $\check T(\varphi) = T(\check \varphi)$. Vì $\check \varphi(x) = \hat \varphi(-x)$, nó ôn hòa theo @eq:tdis-hat-bound. Với một hàm trong $L^1(\mathbb{R}^n)$, nó là biến đổi ngược của @def:ftr-inverse, theo công thức nhân.

::: theorem thm:tdis-isomorphism (Phép biến đổi Fourier trên $\mathcal{S}'$)
1. Ánh xạ $T \mapsto \hat T$ là một song ánh tuyến tính từ $\mathcal{S}'(\mathbb{R}^n)$ lên chính nó, với nghịch đảo $T \mapsto \check T$.
2. Cả hai ánh xạ liên tục đối với tôpô yếu-sao của $\mathcal{S}'(\mathbb{R}^n)$. Vậy phép biến đổi Fourier là một phép đồng phôi của $\mathcal{S}'(\mathbb{R}^n)$ đối với tôpô này.
3. Nếu $T$ là một hàm trong $L^1(\mathbb{R}^n)$, thì $\hat T$ là hàm $\hat T(\xi) = \int T(x) e^{-2\pi i x \cdot \xi} \, dx$.
:::

::: lean thm:tdis-isomorphism
:::

::: theorem thm:tdis-l2-restriction (Hạn chế trên $L^2$)
Cho $T \in \mathcal{S}'(\mathbb{R}^n)$. Khi đó $T \in L^2(\mathbb{R}^n)$ khi và chỉ khi $\hat T \in L^2(\mathbb{R}^n)$. Hạn chế của $T \mapsto \hat T$ trên $L^2(\mathbb{R}^n)$ là toán tử unita $\mathcal{F}$ của @thm:plch-plancherel, và $\langle \hat T, \hat S \rangle = \langle T, S \rangle$ với $T, S \in L^2(\mathbb{R}^n)$.
:::

::: lean thm:tdis-l2-restriction
:::

Chứng minh của cả hai định lý có năm bước.

::: proof
Bước 1: phép biến đổi không ra khỏi không gian. Cận @eq:tdis-hat-bound là tính liên tục của $\varphi \mapsto \hat \varphi$ trên $\mathcal{S}(\mathbb{R}^n)$, từ @thm:ftr-schwartz-invariant. Vậy $\hat T$ và $\check T$ ôn hòa với mỗi $T \in \mathcal{S}'(\mathbb{R}^n)$. Cả hai ánh xạ tuyến tính theo $T$ do công thức của chúng.

Bước 2: phép biến đổi mới mở rộng phép biến đổi cũ. Với $f \in L^1(\mathbb{R}^n)$ đây là công thức nhân, @thm:ftr-multiplication, như trong phần 1 của @prop:tdis-agreement. Điều này chứng minh phần 3.

Bước 3: nghịch đảo. Theo phép nghịch đảo Fourier trên $\mathcal{S}(\mathbb{R}^n)$, @thm:ftr-inversion, biến đổi của $\check \varphi$ và biến đổi ngược của $\hat \varphi$ đều là $\varphi$. Viết $U = \hat T$ và $W = \check T$. Khi đó
$$ \check U(\varphi) = U(\check \varphi) = T(\hat{\check \varphi}) = T(\varphi) , \qquad \hat W(\varphi) = W(\hat \varphi) = T(\check{\hat \varphi}) = T(\varphi) . $$
Vậy mỗi ánh xạ hủy tác dụng của ánh xạ kia, và cả hai là song ánh. Điều này chứng minh phần 1.

Bước 4: tính liên tục yếu-sao. Tôpô là tôpô của @eq:tdis-weak-star, định nghĩa như trong N7 cho đối ngẫu của một không gian định chuẩn. Với $\varphi_1, \dots, \varphi_r \in \mathcal{S}(\mathbb{R}^n)$ và $\varepsilon > 0$, điều kiện $|\hat S(\varphi_i) - \hat T(\varphi_i)| < \varepsilon$ là điều kiện $|S(\hat \varphi_i) - T(\hat \varphi_i)| < \varepsilon$. Vậy $S \mapsto \hat S$ ánh xạ $V(T; \hat \varphi_1, \dots, \hat \varphi_r; \varepsilon)$ vào $V(\hat T; \varphi_1, \dots, \varphi_r; \varepsilon)$, và nó liên tục tại mỗi $T$. Cùng lập luận đó với $\check \varphi_i$ cho tính liên tục của nghịch đảo. Điều này chứng minh phần 2.

Bước 5: hạn chế trên $L^2$. Theo phần 2 của @prop:tdis-agreement, $\hat T = \mathcal{F} T$ với $T \in L^2(\mathbb{R}^n)$. Theo định lý Plancherel, @thm:plch-plancherel, $\mathcal{F}$ là một toán tử unita từ $L^2(\mathbb{R}^n)$ lên chính nó. Vậy $\hat T \in L^2$ và các tích trong bằng nhau. Ngược lại, cho $\hat T \in L^2(\mathbb{R}^n)$. Vì $\mathcal{F}$ là toàn ánh, $\hat T = \mathcal{F} f = \hat f$ với một $f \in L^2(\mathbb{R}^n)$ nào đó. Theo phần 1, phép biến đổi là đơn ánh trên $\mathcal{S}'(\mathbb{R}^n)$, nên $T = f$.
:::

@fig:tdis-milestone vẽ bốn không gian. Phép biến đổi giữ nguyên ba trong số chúng, và chuyển $L^1(\mathbb{R}^n)$ vào $C_0$.

::: figure fig:tdis-milestone {fig=n8-tdis-milestone width=0.9}
Phép biến đổi trên bốn không gian. Một đường màu xám nối một không gian với một không gian lớn hơn ở phía trên nó. Ở đây $C_0$ là không gian các hàm liên tục có giới hạn $0$ ở vô cực. Mũi tên tại $L^1$ là đơn ánh nhưng không toàn ánh lên $C_0$. Ba mũi tên còn lại là song ánh.
:::

## Đọc định lý

Chứng minh ngắn vì công việc đã được làm trên $\mathcal{S}(\mathbb{R}^n)$. Tính liên tục trong bước 4 là một phát biểu về các tập mở, nên nó đúng cho các lưới chứ không chỉ cho các dãy. Với các dãy, nó nói rằng $T_k \to T$ trong $\mathcal{S}'(\mathbb{R}^n)$ khi và chỉ khi $\hat T_k \to \hat T$. Ta đã dùng điều này trong chứng minh của @prop:tdis-principal-value.

Nghịch đảo có dấu ngược lại trong số mũ, nên $\hat{\hat T}$ là phép đối xứng của $T$, tức phiếm hàm $\varphi \mapsto T(\tilde \varphi)$. Phép biến đổi áp dụng bốn lần là ánh xạ đồng nhất, như trên $L^2$. Một $T$ chẵn với $\hat T = U$ có $\hat U = T$.

Nếu hai phân bố ôn hòa có cùng biến đổi, thì chúng bằng nhau. Vậy ta có thể giải một phương trình của $T$ theo $\hat T$ rồi biến đổi ngược lại, và các Mục 8.6 và 8.8 làm điều này. Ở đó không thể bỏ giả thiết $T$ ôn hòa. Trên $\mathbb{R}$, hàm $e^x$ là nghiệm của $T' = T$, trong khi một nghiệm ôn hòa có $(2\pi i \xi - 1) \hat T = 0$, do đó $\hat T = 0$ và $T = 0$.

::: check chk:tdis-milestone
1. Cho $T \in \mathcal{S}'(\mathbb{R}^n)$ lẻ, tức là $T(\tilde \varphi) = -T(\varphi)$. Chứng tỏ rằng $\hat{\hat T} = -T$.
2. Bước nào của chứng minh hỏng nếu $\mathcal{S}(\mathbb{R}^n)$ được thay bằng $C_c^\infty(\mathbb{R}^n)$?
3. Tìm một $T \in \mathcal{S}'(\mathbb{R})$ mà cả $T$ và $\hat T$ đều không phải là hàm.
:::

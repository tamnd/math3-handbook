---
title: "Phép cắt trơn tại mặt cầu"
source: content/N13-harmonic-analysis/11-restriction/07-hrs-bochner-riesz.md
source_hash: "849a6c33"
translator: agent
reviewed_by: ""
---

## Các trung bình

Làm sao ta lấy lại được $f$ từ $\hat f$? Ta có thể lấy tích phân của $e^{2\pi i x \cdot \xi} \hat f(\xi)$ trên hình cầu $|\xi| < R$ rồi cho $R \to \infty$. Phép cắt sắc tại mặt cầu có một nhân giảm chậm. Một phép cắt trơn hơn có một nhân tốt hơn.

::: definition def:hrs-bochner-riesz (Các trung bình Bochner-Riesz) {lean="none: Mathlib has no Bochner-Riesz means"}
Cho $a \ge 0$ và $R > 0$. Với $f \in \mathcal{S}(\mathbb{R}^n)$, **trung bình Bochner-Riesz** cấp $a$ là
$$ B_R^a f(x) = \int_{|\xi| < R} e^{2\pi i x \cdot \xi} \, \Big( 1 - \frac{|\xi|^2}{R^2} \Big)^a \, \hat f(\xi) \, d\xi . $$ {#eq:hrs-bochner-riesz}
:::

Với $a = 0$ đây là phép cắt sắc. Cho $m_a(\xi) = (1 - |\xi|^2)^a$ khi $|\xi| < 1$ và $m_a(\xi) = 0$ khi $|\xi| \ge 1$. Khi đó $B_1^a f = f * K_a$, trong đó $K_a$ là biến đổi ngược của $m_a$. Phép co giãn $x \mapsto Rx$ biến $B_R^a$ thành $B_1^a$. Vậy một cận $\lVert B_1^a f \rVert_p \le C \lVert f \rVert_p$ cho cùng cận đó với mọi $B_R^a$, với cùng hằng số $C$.

Giả sử có một cận như vậy với một $p < \infty$ nào đó. Khi đó $B_R^a f \to f$ trong $L^p$ với mọi $f \in L^p$. Với các hàm $f$ có $\hat f \in C_c^\infty(\mathbb{R}^n)$ điều này đúng, vì $(1 - \frac{|\xi|^2}{R^2})^a \hat f(\xi) \to \hat f(\xi)$ trong $\mathcal{S}(\mathbb{R}^n)$. Các hàm này trù mật trong $L^p$, và phần còn lại có được nhờ cận đó.

::: lemma lem:hrs-kernel (Độ lớn của nhân) {lean="none: Mathlib has no Bochner-Riesz means"}
Cho $n \ge 2$ và $a \ge 0$. Khi đó $|K_a(x)| \le C (1 + |x|)^{-(n+1)/2 - a}$.
:::

::: proof
Hàm $m_a$ bị chặn và có giá compact, nên $K_a$ bị chặn. Cho $|x| \ge 1$. Ta cắt $m_a$ thành các lớp vỏ mỏng ở gần mặt cầu. Cho $\varphi \in C_c^\infty((\frac12, 2))$ với $\sum_{k \ge 0} \varphi(2^k s) = 1$ khi $0 < s \le 1$, và $\tilde\varphi(s) = s^a \varphi(s)$. Khi đó
$$ m_a(\xi) = \sum_{k \ge 0} 2^{-ka} \, \varphi_k(\xi) , \qquad \varphi_k(\xi) = \tilde\varphi\big( 2^k (1 - |\xi|^2) \big) . $$ {#eq:hrs-shells}
Các số hạng với $k = 0$ và $k = 1$ thuộc $C_c^\infty$, nên các biến đổi ngược của chúng giảm nhanh hơn mọi lũy thừa. Với $k \ge 2$ hàm $\varphi_k$ có giá trong một lớp vỏ có bề dày $C 2^{-k}$ nằm trong $\frac12 \le |\xi| \le 1$. Trong tọa độ cực, biến đổi ngược của nó là $\int_{1/2}^1 \tilde\varphi(2^k(1 - r^2)) \, \hat\sigma(rx) \, r^{n-1} \, dr$. Theo @thm:hos-surface-decay số này không quá $C \, 2^{-k} |x|^{-(n-1)/2}$. Hàm $\Delta^N \varphi_k$ cũng xuyên tâm, có giá trong cùng lớp vỏ đó, và không quá $C_N 2^{2Nk}$. Biến đổi ngược của nó là $(-4\pi^2|x|^2)^N$ nhân với biến đổi ngược của $\varphi_k$. Vậy, nếu viết $\check\varphi_k$ cho biến đổi ngược, thì
$$ |\check\varphi_k(x)| \le C_N \, 2^{-k} \, |x|^{-(n-1)/2} \, \min\Big( 1, \frac{2^{2Nk}}{|x|^{2N}} \Big) . $$ {#eq:hrs-shell-kernel}
Lấy $2N > a + 1$ và cộng $2^{-ka} |\check\varphi_k(x)|$ theo $k$. Các số hạng tăng như một chuỗi hình học cho đến $2^k = |x|$, và sau đó giảm như một chuỗi hình học. Vậy tổng không quá $C |x|^{-(n-1)/2} |x|^{-(1 + a)}$.
:::

Nếu $a > \frac{n-1}{2}$, thì $K_a \in L^1$, và $B_1^a$ bị chặn trên mọi $L^p$. Với $a$ nhỏ hơn, số mũ $p$ phải ở gần $2$. Nhân cho thấy phải gần đến mức nào. Trong @exr:hrs-critical ta chứng minh rằng để có $\lVert B_1^a f \rVert_p \le C \lVert f \rVert_p$ với một $p < 2$ thì cần $K_a \in L^p$, và đây là điều kiện $a > \frac np - \frac{n+1}{2}$. Số
$$ a(p) = n \, \Big| \frac1p - \frac12 \Big| - \frac12 $$ {#eq:hrs-critical}
là *chỉ số tới hạn*.

## Định lý

::: theorem thm:hrs-bochner-riesz (Các trung bình Bochner-Riesz và bài toán hạn chế) {lean="none: Mathlib has no Bochner-Riesz means"}
Cho $n \ge 2$, và cho $1 \le p \le \frac{2(n+1)}{n+3}$ hoặc $\frac{2(n+1)}{n-1} \le p \le \infty$. Nếu $a > a(p)$, thì có một hằng số $C$ sao cho $\lVert B_R^a f \rVert_p \le C \lVert f \rVert_p$ với mọi $f \in \mathcal{S}(\mathbb{R}^n)$ và $R > 0$.
:::

Ý tưởng như sau. Ta cắt nhân thành các vành khăn. Một vành khăn bán kính $2^j$ ứng với một lớp vỏ có bề dày $2^{-j}$ quanh mặt cầu. Trong $L^2$ định lý hạn chế chặn $\hat f$ trên mỗi mặt cầu trong lớp vỏ. Vành khăn chỉ dời khối lượng đi một khoảng không quá $2^{j+1}$. Vì thế trên một hình lập phương có cạnh $2^j$, bất đẳng thức Hölder đưa ta từ $L^2$ trở về $L^p$.

::: proof thm:hrs-bochner-riesz
Ta có thể lấy $R = 1$. Trước hết cho $p \le \frac{2(n+1)}{n+3}$, và viết $K = K_a$.

*Các vành khăn.* Cho $\eta \in C_c^\infty(\{\frac12 < |x| < 2\})$ và $\eta_0 \in C_c^\infty(\{|x| < 2\})$ là các hàm xuyên tâm với $\eta_0(x) + \sum_{j \ge 1} \eta(2^{-j}x) = 1$. Cho $\kappa_0 = \eta_0 K$ và $\kappa_j(x) = \eta(2^{-j}x) K(x)$. Hàm $\kappa_0$ bị chặn và có giá compact, nên bất đẳng thức Young chặn tích chập với $\kappa_0$ trên $L^p$. Với $j \ge 1$ @lem:hrs-kernel cho
$$ \lVert \kappa_j \rVert_2^2 \le C \, 2^{jn} \, 2^{-j(n + 1 + 2a)} = C \, 2^{-j(1 + 2a)} . $$ {#eq:hrs-ring-mass}

*Từ $L^p$ đến $L^2$.* Ta khẳng định rằng với $f \in L^p$ có giá bị chặn
$$ \lVert f * \kappa_j \rVert_2 \le C \, 2^{-j(1/2 + a)} \, \lVert f \rVert_p . $$ {#eq:hrs-ring-bound}
Cho $f \in \mathcal{S}(\mathbb{R}^n)$. Hàm $\hat\kappa_j$ xuyên tâm, và ta viết $\hat\kappa_j(r)$ cho giá trị của nó trên $|\xi| = r$. Định lý Plancherel và tọa độ cực cho
$$ \lVert f * \kappa_j \rVert_2^2 = \int_0^\infty |\hat\kappa_j(r)|^2 \Big( \int_{S^{n-1}} |\hat f(r\omega)|^2 \, d\sigma(\omega) \Big) r^{n-1} \, dr . $$ {#eq:hrs-polar}
Hàm $\omega \mapsto \hat f(r\omega)$ là hạn chế lên $S^{n-1}$ của biến đổi của $r^{-n} f(\frac{x}{r})$. Chuẩn của hàm này trong $L^p$ là $r^{-n/p'} \lVert f \rVert_p$. Theo @thm:hrs-stein-tomas tích phân bên trong không quá $C r^{-2n/p'} \lVert f \rVert_p^2$. Với $r \ge \frac12$ thừa số $r^{-2n/p'}$ bị chặn. Vậy phần này của tích phân không quá
$$ C \lVert f \rVert_p^2 \int_{1/2}^\infty |\hat\kappa_j(r)|^2 r^{n-1} \, dr \le C \lVert f \rVert_p^2 \, \lVert \kappa_j \rVert_2^2 , $$
và @eq:hrs-ring-mass cho khẳng định.

*Phần $r < \frac12$.* Ở đây $\hat\kappa_j$ nhỏ, vì $m_a$ trơn trên $|\xi| < 1$. Ta có
$$ \hat\kappa_j(\xi) = \int_{\mathbb{R}^n} m_a(\xi - \zeta) \, 2^{jn} \hat\eta(2^j\zeta) \, d\zeta . $$
Hàm $\eta$ bằng $0$ ở gần gốc, nên $\int \zeta^\beta \, \hat\eta(\zeta) \, d\zeta = 0$ với mọi $\beta$. Ta trừ khỏi $m_a(\xi - \zeta)$ đa thức Taylor bậc $N - 1$ của nó theo $\zeta$. Các hệ số của đa thức này bị chặn khi $|\xi| < \frac12$. Với $|\zeta| \le \frac14$ hiệu không quá $C|\zeta|^N$. Với $|\zeta| \ge \frac14$ hiệu cũng không quá $C |\zeta|^N$, vì $m_a$ bị chặn và bậc của đa thức nhỏ hơn $N$. Tích phân của $|\zeta|^N 2^{jn} |\hat\eta(2^j\zeta)|$ là $C 2^{-jN}$. Vậy $|\hat\kappa_j(r)| \le C_N 2^{-jN}$ khi $r < \frac12$. Tích phân của $r^{n-1-2n/p'}$ trên $(0, \frac12)$ hữu hạn vì $p' > 2$. Với $N \ge \frac12 + a$ ta suy ra khẳng định cho $f \in \mathcal{S}(\mathbb{R}^n)$. Với $f \in L^p$ có giá bị chặn ta dùng các hàm làm trơn và bổ đề Fatou.

*Các hình lập phương.* Ta cắt $\mathbb{R}^n$ thành các hình lập phương $Q$ có cạnh $2^j$ và viết $f = \sum_Q f 1_Q$. Giá của $(f 1_Q) * \kappa_j$ nằm trong hình lập phương $Q^*$ có cùng tâm và có cạnh $5 \cdot 2^j$. Mỗi điểm thuộc không quá $C$ hình lập phương $Q^*$. Vậy theo bất đẳng thức Hölder và @eq:hrs-ring-bound
$$ \lVert f * \kappa_j \rVert_p^p \le C \sum_Q \lVert (f1_Q) * \kappa_j \rVert_p^p \le C \sum_Q \Big( |Q^*|^{\frac1p - \frac12} \lVert (f1_Q) * \kappa_j \rVert_2 \Big)^p \le C \Big( 2^{jn(\frac1p - \frac12)} \, 2^{-j(\frac12 + a)} \Big)^p \sum_Q \lVert f1_Q \rVert_p^p . $$ {#eq:hrs-cubes}
Tổng cuối cùng là $\lVert f \rVert_p^p$. Biểu thức trong ngoặc là $2^{-j(a - a(p))}$. Với $a > a(p)$ tổng theo $j$ hội tụ, và điều này chứng minh định lý với $p \le \frac{2(n+1)}{n+3}$.

*Các số mũ lớn.* Nhân $K$ là hàm thực và chẵn, nên $\int (f * K) \, \overline g \, dx = \int f \, \overline{g * K} \, dx$ với $f, g \in \mathcal{S}(\mathbb{R}^n)$. Theo mệnh đề đảo của bất đẳng thức Hölder, cận cho $p$ cho ta cận cho $p'$, và $a(p') = a(p)$.
:::

::: example ex:hrs-bochner-riesz-three (Các số mũ trong $\mathbb{R}^3$)
Với $n = 3$ định lý bao gồm $p \le \frac43$ và $p \ge 4$. Tại $p = \frac43$ chỉ số tới hạn là $3 \cdot \frac14 - \frac12 = \frac14$. Tại $p = 1$ nó là $1$. Với $p = 2$ mọi $a \ge 0$ đều được phép, vì $0 \le m_a \le 1$.

Giữa $\frac43$ và $2$ ta nội suy trên mỗi vành khăn. Cho $0 < a \le 1$. Khi đó $|m_a(\xi - \zeta) - m_a(\xi)| \le C |\zeta|^a$, và $\int \hat\eta(\zeta) \, d\zeta = 0$. Vậy công thức của $\hat\kappa_j$ trong chứng minh vừa rồi cho $\sup |\hat\kappa_j| \le C 2^{-ja}$, và điều này chặn vành khăn trên $L^2$. Trên $L^{4/3}$ chuẩn của nó không quá $C 2^{-j(a - 1/4)}$ theo @eq:hrs-cubes. Theo định lý Riesz-Thorin chuẩn trên $L^p$ không quá $C 2^{-j(a - \frac1p + \frac12)}$, và tổng theo $j$ hội tụ khi $a > \frac1p - \frac12$. Với $a > 1$ nhân thuộc $L^1$. Miền $a > \max(a(p), 0)$ trong giả thuyết thì lớn hơn (@rem:hrs-conjectures).
:::

Trường hợp $a = 0$ là nhân tử $1_{\{|\xi| < 1\}}$ của hình cầu. Một nhân tử bị chặn trên $L^p$ là một hàm $m$ sao cho $f \mapsto$ (biến đổi ngược của $m \hat f$) bị chặn trên $L^p$. Hàm chỉ thị của hình cầu có phải là một nhân tử như vậy với một $p \ne 2$ nào đó không? Với $n \ge 2$ thì không. Mục 12.7 chứng minh điều này bằng một tập trong mặt phẳng chứa các tam giác mỏng theo nhiều hướng.

::: check chk:hrs-bochner-riesz
1. Với $n = 1$ nhân $K_0$ là $\frac{\sin(2\pi x)}{\pi x}$. Toán tử $B_1^0$ bị chặn trên $L^p(\mathbb{R})$ với những $p$ nào?
2. Chuẩn $\lVert B_1^a \rVert$ trên $L^2(\mathbb{R}^n)$ là bao nhiêu?
3. Chứng minh của @thm:hrs-bochner-riesz dùng giả thiết $p \le \frac{2(n+1)}{n+3}$ ở đâu?
:::

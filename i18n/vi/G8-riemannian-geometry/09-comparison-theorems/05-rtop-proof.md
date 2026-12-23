---
title: "Chứng minh"
source: content/G8-riemannian-geometry/09-comparison-theorems/05-rtop-proof.md
source_hash: "f5140cd4"
translator: agent
reviewed_by: ""
---

*Kế hoạch.* Đặt $\ell(t) = d(p, c(t))$ và $y = \mathrm{md}_k \circ \ell$. Ở nơi $\ell$ trơn, @eq:rtop-md-hessian cho $y'' + ky \le 1$. Trong mô hình, đẳng thức xảy ra (@eq:rtop-model-ode). Vậy hiệu $w$ của hai hàm thỏa mãn $w'' + kw \le 0$, với $w(0) = 0$ và $w'(0) \le 0$, và ý tưởng của Sturm cho $w \le 0$. Vấn đề là $c$ có thể đi qua quỹ tích cắt của $p$. Ở đó $y$ không trơn. Nhưng một hàm trơn chạm nó từ phía trên, và điều này là đủ.

## Một bất đẳng thức cho các hàm không trơn

Cho $y$ là một hàm liên tục trên một khoảng mở, và cho $k, m \in \mathbb{R}$. Ta nói rằng $y'' + ky \le m$ *theo nghĩa hàm tựa* nếu điều sau đúng với mỗi $t_0$ và mỗi $\varepsilon > 0$. Có một hàm $z$ thuộc lớp $C^2$ ở gần $t_0$ với
$$ z \ge y , \qquad z(t_0) = y(t_0) , \qquad z''(t_0) + kz(t_0) \le m + \varepsilon . $$ {#eq:rtop-support}
Với một hàm $y$ thuộc lớp $C^2$, đây là bất đẳng thức thông thường: khi đó $z - y$ có một cực tiểu tại $t_0$, nên $y''(t_0) \le z''(t_0)$. Nếu $h$ thuộc lớp $C^2$ với $h'' + kh = m_1$, thì $y - h$ thỏa mãn bất đẳng thức với $m - m_1$ thay cho $m$.

::: lemma lem:rtop-minimum (Nguyên lý cực tiểu)
Cho $0 < t_1 < D_k$, và cho $u$ liên tục trên $[0, t_1]$ với $u(0) \ge 0$, $u(t_1) \ge 0$ và $u'' + ku \le 0$ trên $(0, t_1)$ theo nghĩa hàm tựa. Khi đó $u \ge 0$.
:::

::: proof
Chọn $k_1 > k$ gần $k$ và một số $\tau > 0$ nhỏ với $t_1 + \tau < D_{k_1}$. Khi đó $s(t) = \mathrm{sn}_{k_1}(t + \tau)$ dương trên $[0, t_1]$, và $s'' = -k_1 s$. Giả sử $u$ âm ở một nơi nào đó. Khi đó $\frac{u}{s}$ có giá trị nhỏ nhất $-\mu < 0$ tại một điểm $t_0 \in (0, t_1)$. Cho $z$ như trong @eq:rtop-support đối với $u$, $t_0$ và $\varepsilon$. Ở gần $t_0$, ta có $z + \mu s \ge u + \mu s \ge 0$, với đẳng thức tại $t_0$. Vậy
$$ 0 \le (z + \mu s)''(t_0) \le \varepsilon - kz(t_0) - \mu k_1 s(t_0) = \varepsilon - \mu (k_1 - k) s(t_0) . $$
Với $\varepsilon$ nhỏ, vế phải âm. Đây là một mâu thuẫn.
:::

## Khoảng cách dọc theo một đường trắc địa

::: proposition prop:rtop-support (Hàm khoảng cách dọc theo một đường trắc địa)
Cho $M$ đầy đủ và liên thông, $n \ge 2$, $K \ge k$ và $p \in M$. Cho $c \colon [0, b] \to M$ là một đường trắc địa có tốc độ đơn vị và $\ell(t) = d(p, c(t))$, và giả sử $\ell < D_k$. Khi đó $y = \mathrm{md}_k \circ \ell$ thỏa mãn $y'' + ky \le 1$ trên $(0, b)$ theo nghĩa hàm tựa.
:::

::: proof
Cho $0 < t_0 < b$ và $\ell_0 = \ell(t_0)$.

*Trường hợp $\ell_0 = 0$.* Khi đó $c(t_0) = p$, và $\ell(t) = |t - t_0|$ ở gần $t_0$. Vậy $y(t) = \mathrm{md}_k(t - t_0)$, và hàm này trơn với $y'' + ky = 1$.

*Một điểm gần hơn.* Cho $\ell_0 > 0$. Cho $\sigma \colon [0, \ell_0] \to M$ là một đường trắc địa ngắn nhất có tốc độ đơn vị từ $p$ đến $x_0 = c(t_0)$. Cho $0 < \delta < \ell_0$, $p_1 = \sigma(\delta)$ và $r_1 = d(p_1, \cdot)$ (@fig:rtop-support). Đường trắc địa $\sigma$ ngắn nhất từ $p_1$ đến $x_0$. Nếu $x_0$ là điểm cắt của $p_1$ dọc theo $\sigma$, thì $p_1$ sẽ là điểm cắt của $x_0$ dọc theo $\sigma$ đi ngược lại (@exr:svar-cut-symmetric). Nhưng $\sigma$ đi ngược lại vẫn ngắn nhất cho đến $p$, điểm nằm sau $p_1$. Vậy $x_0$ đến trước điểm cắt của $p_1$ dọc theo $\sigma$. Theo @thm:svar-cut-domain, $x_0 \notin \operatorname{Cut}(p_1)$, và $r_1$ trơn ở gần $x_0$.

*Hàm tựa.* Theo bất đẳng thức tam giác, $\ell(t) \le \delta + r_1(c(t))$ ở gần $t_0$, với đẳng thức tại $t_0$. Vậy $z(t) = \mathrm{md}_k(\delta + r_1(c(t)))$ trơn ở gần $t_0$, $z \ge y$ và $z(t_0) = y(t_0)$.

*Đạo hàm cấp hai của nó.* Đặt $\rho = \ell_0 - \delta = r_1(x_0)$ và $\lambda = (r_1 \circ c)'(t_0) = \langle \operatorname{grad} r_1, c'(t_0) \rangle$. Theo @thm:rtop-hessian, $(r_1 \circ c)''(t_0) \le \frac{\mathrm{cs}_k(\rho)}{\mathrm{sn}_k(\rho)} (1 - \lambda^2)$. Vậy
$$ z''(t_0) \le \mathrm{cs}_k(\ell_0) \lambda^2 + \mathrm{sn}_k(\ell_0) \frac{\mathrm{cs}_k(\rho)}{\mathrm{sn}_k(\rho)} (1 - \lambda^2) , $$
và $\mathrm{sn}_k(\ell_0) \, \mathrm{cs}_k(\rho) = \mathrm{cs}_k(\ell_0) \, \mathrm{sn}_k(\rho) + \mathrm{sn}_k(\ell_0 - \rho)$ theo công thức cộng. Cùng với @eq:rtop-cs, ta được
$$ z''(t_0) + kz(t_0) \le \mathrm{cs}_k(\ell_0) + k \, \mathrm{md}_k(\ell_0) + \frac{\mathrm{sn}_k(\delta)}{\mathrm{sn}_k(\ell_0 - \delta)} = 1 + \frac{\mathrm{sn}_k(\delta)}{\mathrm{sn}_k(\ell_0 - \delta)} . $$ {#eq:rtop-error}
Số hạng cuối là cái giá phải trả cho điểm gần hơn. Nó tiến đến $0$ cùng với $\delta$.
:::

::: figure fig:rtop-support {fig=g8-rtop-support width=1.0}
(a) Mặt trụ phẳng $\mathbb{R}^2/(\mathbb{Z} \times \{0\})$, với $p = (0, 0)$ và đường trắc địa $c(t) = (t, 0.3)$. Tại $t_0 = \frac12$ nó gặp quỹ tích cắt của $p$ (nét đứt), và hai đường trắc địa ngắn nhất dẫn đến $c(t_0)$. Điểm $p_1$ nằm trên một trong hai đường đó. (b) Hàm $y = \frac12 d(p, c(t))^2$ (nét đậm) có một chỗ gãy tại $t_0$. Ở gần $t_0$, các hàm $z$ với $\delta = 0.1$ và $\delta = 0.2$ trơn, chạm $y$ tại $t_0$, và không bao giờ nhỏ hơn hàm đó.
:::

Tại một điểm cắt, chỗ gãy của $y$ hướng lên trên, như trong hình. Đó là lý do có một hàm tựa từ phía trên. Với $K \le k$, ta sẽ cần một hàm tựa từ phía dưới, và tại một điểm cắt thì không có hàm nào như vậy.

## Phần cuối của chứng minh

::: proof (Chứng minh của @thm:rtop-toponogov)
Như đã thấy trong @sec:rtop-statement, chỉ cần chứng minh phần 1. Cho $p$, $q$, $\gamma$, $c$, $a$, $b$, $\alpha$ như ở đó, và $\ell(t) = d(p, c(t))$. Nếu $a = 0$, thì $p = q$, và $\ell(b) \le b = \operatorname{side}_k(0, b, \alpha)$. Vậy cho $a > 0$.

*Bước 1. Trước hết cho $a$, $b$ và $\ell$ nhỏ hơn $D_k$.* Đặt $y = \mathrm{md}_k \circ \ell$, đặt $\hat{y}(t) = \mathrm{md}_k(\operatorname{side}_k(a, t, \alpha))$ và $w = y - \hat{y}$. Theo @prop:rtop-support và @eq:rtop-model-ode, ta có $w'' + kw \le 0$ trên $(0, b)$ theo nghĩa hàm tựa, và $w(0) = 0$. Ta khẳng định rằng $w \le 0$.

*Hệ số góc ban đầu.* Cho $0 < s < \min(a, \operatorname{inj}(q))$. Khi đó $q \notin \operatorname{Cut}(\gamma(s))$ (@exr:svar-cut-symmetric). Vậy với $t$ nhỏ, hàm $\eta(t) = d(\gamma(s), c(t))$ trơn, và $\eta'(0) = -\cos\alpha$, vì gradient của $d(\gamma(s), \cdot)$ tại $q$ là $-\gamma'(0)$. Phần còn lại của $\gamma$ từ $\gamma(s)$ đến $p$ có độ dài $a - s$. Vậy
$$ \ell(t) \le (a - s) + \eta(t) = a - t \cos\alpha + O(t^2) . $$ {#eq:rtop-initial}
Do đó $y(t) \le \mathrm{md}_k(a) - t \, \mathrm{sn}_k(a) \cos\alpha + O(t^2)$. Theo @eq:rtop-model-ode, có một hằng số $C$ với $w(t) \le Ct^2$ khi $t$ nhỏ.

*So sánh.* Giả sử $w(t_1) > 0$ với một $t_1 \in (0, b]$ nào đó. Đặt $\mu = w(t_1)/\mathrm{sn}_k(t_1) > 0$ và $u = w - \mu \, \mathrm{sn}_k$ trên $[0, t_1]$. Khi đó $u(0) = u(t_1) = 0$ và $u'' + ku \le 0$ theo nghĩa hàm tựa. Theo @lem:rtop-minimum, $u \ge 0$. Vậy $\mu \, \mathrm{sn}_k(t) \le w(t) \le Ct^2$ với $t$ nhỏ. Điều này sai, vì $\mathrm{sn}_k(t) = t + O(t^3)$.

Vậy $\mathrm{md}_k(\ell(b)) \le \mathrm{md}_k(\operatorname{side}_k(a, b, \alpha))$. Vì $\mathrm{md}_k$ tăng trên $[0, D_k]$, đây là khẳng định.

*Bước 2. Trường hợp tổng quát.* Với $k \le 0$, bước 1 là tất cả. Cho $k > 0$. Theo @thm:svar-bonnet-myers, $a \le D_k$ và $\ell \le D_k$, còn $b \le D_k$ là một giả thiết. Cho $0 < k_1 < k$. Khi đó $K \ge k_1$, và $a$, $b$ và $\ell$ nhỏ hơn $D_{k_1}$. Theo bước 1 và @eq:rtop-cosines
$$ \mathrm{md}_{k_1}(\ell(b)) \le \mathrm{md}_{k_1}(a - b) + \mathrm{sn}_{k_1}(a) \, \mathrm{sn}_{k_1}(b) \, (1 - \cos\alpha) . $$
Cả hai vế liên tục theo $k_1$. Khi $k_1 \to k$, ta được $\mathrm{md}_k(\ell(b)) \le \mathrm{md}_k(\operatorname{side}_k(a, b, \alpha))$, và khẳng định được suy ra như trước.
:::

Chứng minh chỉ dùng tính ngắn nhất của $\gamma$ để có $\ell(0) = a$ trong @eq:rtop-initial, và để có $a \le D_k$ nếu $k > 0$.

::: check chk:rtop-proof
1. Chứng minh dùng $n \ge 2$ ở đâu?
2. Cho $u$ liên tục trên $\mathbb{R}$ với $u'' \le 0$ theo nghĩa hàm tựa. Chứng minh bằng @lem:rtop-minimum rằng $u$ lõm.
3. Trong @prop:rtop-support, tại sao ta không lấy chính $z = \mathrm{md}_k(d(p, c(t)))$ tại mỗi $t_0$?
:::

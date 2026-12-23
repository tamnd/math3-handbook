---
title: "Đạo hàm của một độ đo"
source: content/N20-geometric-measure-theory/01-hausdorff-coverings/06-hcov-differentiation.md
source_hash: "e0e93ca9"
translator: agent
reviewed_by: ""
---

N6 đã lấy đạo hàm của một tích phân theo độ đo Lebesgue bằng một hàm cực đại. Ở đây cả hai độ đo đều tổng quát, và định lý lấp đầy thế chỗ cho hàm đó.

## Thương trên các hình cầu nhỏ

Cho $\mu$ và $\nu$ là các độ đo Radon trên một tập mở $\Omega \subset \mathbb{R}^n$. *Giá* $\operatorname{supp} \mu$ là tập các $x \in \Omega$ có $\mu(\overline{B}(x, r)) > 0$ với mọi $r > 0$ nhỏ. Phần bù của nó là một hợp đếm được các hình cầu có độ đo $0$, nên phần bù đó là một tập có độ đo không đối với $\mu$.

::: definition def:hcov-derivative (Đạo hàm của một độ đo)
Với $x \in \operatorname{supp} \mu$, đặt
$$ \overline{D}_\mu \nu(x) = \limsup_{r \to 0} \frac{\nu(\overline{B}(x, r))}{\mu(\overline{B}(x, r))} , \qquad \underline{D}_\mu \nu(x) = \liminf_{r \to 0} \frac{\nu(\overline{B}(x, r))}{\mu(\overline{B}(x, r))} . $$ {#eq:hcov-derivative}
Nếu hai số bằng nhau thì giá trị chung $D_\mu \nu(x) \in [0, \infty]$ của chúng là **đạo hàm của độ đo** $\nu$ theo độ đo $\mu$ tại $x$.
:::

Các hình cầu mở cho cùng các số này. Một hình cầu mở là hợp của các hình cầu đóng có cùng tâm và bán kính nhỏ hơn. Một hình cầu đóng là giao của các hình cầu mở có cùng tâm và bán kính lớn hơn.

::: lemma lem:hcov-derivative-bounds (Các cận từ thương)
Cho $A \subset \operatorname{supp} \mu$ là một tập bất kỳ và cho $0 < \alpha < \infty$.

1. Nếu $\underline{D}_\mu \nu(x) \le \alpha$ với mọi $x \in A$ thì $\nu(A) \le \alpha \, \mu(A)$.
2. Nếu $\overline{D}_\mu \nu(x) \ge \alpha$ với mọi $x \in A$ thì $\nu(A) \ge \alpha \, \mu(A)$.
:::

::: proof
*Phần 1.* Cho $\mu(A) < \infty$ và $\varepsilon > 0$. Lấy một tập mở $U \supset A$ với $\mu(U) \le \mu(A) + \varepsilon$. Mỗi $x \in A$ là tâm của các hình cầu nhỏ tùy ý $\overline{B} \subset U$ có $\nu(\overline{B}) \le (\alpha + \varepsilon) \mu(\overline{B})$. Theo @thm:hcov-fill-radon *cho độ đo* $\nu$, một số đếm được các hình cầu rời nhau $\overline{B}_j$ thuộc loại này phủ $A$, sai khác một tập có độ đo không đối với $\nu$. Vậy
$$ \nu(A) \le \sum_j \nu(\overline{B}_j) \le (\alpha + \varepsilon) \sum_j \mu(\overline{B}_j) \le (\alpha + \varepsilon) \, \mu(U) \le (\alpha + \varepsilon) ( \mu(A) + \varepsilon ) . $$
Cho $\varepsilon \to 0$.

*Phần 2.* Cho $\nu(A) < \infty$ và $0 < \varepsilon < \alpha$. Lấy một tập mở $U \supset A$ với $\nu(U) \le \nu(A) + \varepsilon$, và dùng các hình cầu có $\nu(\overline{B}) \ge (\alpha - \varepsilon) \mu(\overline{B})$. Hãy lấp đầy $A$ cho độ đo $\mu$. Theo cùng cách đó, $(\alpha - \varepsilon) \mu(A) \le \nu(A) + \varepsilon$.
:::

Cả hai hàm trong @eq:hcov-derivative là hàm Borel trên $\operatorname{supp} \mu$. Với $r$ cố định và $x_k \to x$, ta có $\limsup_k 1_{\overline{B}(x_k, r)} \le 1_{\overline{B}(x, r)}$. Như trong @eq:hcov-usc, điều này cho $\limsup_k \mu(\overline{B}(x_k, r)) \le \mu(\overline{B}(x, r))$ nếu các hình cầu ở trong cùng một tập con compact của $\Omega$. Vậy độ đo của hình cầu là một hàm nửa liên tục trên của tâm. Là một hàm của $r$, nó liên tục bên phải, nên trong các giới hạn trên và dưới chỉ cần lấy $r$ hữu tỉ.

## Định lý

::: theorem thm:hcov-differentiation (Đạo hàm của các độ đo Radon)
Cho $\mu$ và $\nu$ là các độ đo Radon trên một tập mở $\Omega \subset \mathbb{R}^n$.

1. Với $\mu$-hầu hết mọi $x$, đạo hàm $D_\mu \nu(x)$ tồn tại và hữu hạn.
2. Gọi $S$ là tập gồm các điểm $x \in \Omega \setminus \operatorname{supp} \mu$ và các điểm của $\operatorname{supp} \mu$ có $D_\mu \nu(x) = \infty$. Khi đó $\mu(S) = 0$, và với mọi tập Borel $B \subset \Omega$ ta có
$$ \nu(B) = \int_B D_\mu \nu \, d\mu + \nu(B \cap S) . $$ {#eq:hcov-decomposition}
:::

Vậy $D_\mu \nu$ là mật độ của phần liên tục tuyệt đối của $\nu$, và thu hẹp $\nu \llcorner S$ là phần kỳ dị. Nếu $\nu$ liên tục tuyệt đối đối với $\mu$ thì $\nu(B) = \int_B D_\mu \nu \, d\mu$.

::: proof
Không gian $\Omega$ là một hợp đếm được các tập mở $\Omega'$ có bao đóng compact trong $\Omega$. Vậy trong mọi phát biểu về các tập có độ đo không, ta có thể làm việc trong một $\Omega'$, nơi $\mu$ và $\nu$ hữu hạn.

*Phần 1.* Đặt $A = \{ x \in \Omega' : \overline{D}_\mu \nu(x) = \infty \}$. Theo @lem:hcov-derivative-bounds, $\mu(A) \le \frac1\alpha \nu(\Omega')$ với mọi $\alpha > 0$, nên $\mu(A) = 0$. Bây giờ cho $0 < a < b$ là các số hữu tỉ, và gọi $A_{ab}$ là tập các $x \in \Omega'$ có $\underline{D}_\mu \nu(x) \le a$ và $\overline{D}_\mu \nu(x) \ge b$. Bổ đề cho $b \, \mu(A_{ab}) \le \nu(A_{ab}) \le a \, \mu(A_{ab}) < \infty$, nên $\mu(A_{ab}) = 0$. Bên ngoài hợp đếm được của các tập có độ đo không này, đạo hàm tồn tại và hữu hạn.

*Phần 2, $\nu$ liên tục tuyệt đối.* Cho $\nu \ll \mu$, viết $f = D_\mu \nu$, và cho $B \subset \Omega'$ là một tập Borel. Các điểm mà tại đó $f$ không tồn tại hoặc vô hạn tạo thành một tập có độ đo không đối với $\mu$, và do đó đối với $\nu$. Theo phần 1 của bổ đề, $\nu(\{ f = 0 \} \cap B) \le \alpha \, \mu(\Omega')$ với mọi $\alpha > 0$, nên số này bằng $0$. Với $t > 1$ và $m \in \mathbb{Z}$, đặt $B_m = \{ x \in B : t^m \le f(x) < t^{m+1} \}$. Bổ đề cho $t^m \mu(B_m) \le \nu(B_m) \le t^{m+1} \mu(B_m)$, nên $\frac1t \int_{B_m} f \, d\mu \le \nu(B_m) \le t \int_{B_m} f \, d\mu$. Lấy tổng theo $m$ và cho $t \to 1$. Ta được $\nu(B) = \int_B f \, d\mu$.

*Phần 2, $\nu$ tổng quát.* Theo @thm:radn-lebesgue-decomposition, ta có $\nu = \nu_a + \nu_s$ với $\nu_a \ll \mu$, và có một tập Borel $Z$ với $\mu(Z) = 0$ và $\nu_s(\Omega \setminus Z) = 0$. Gọi $E$ là tập các $x \in \Omega' \cap \operatorname{supp} \mu \setminus Z$ có $\overline{D}_\mu \nu_s(x) \ge \alpha > 0$. Bổ đề cho $\alpha \, \mu(E) \le \nu_s(E) = 0$. Vậy $D_\mu \nu_s = 0$ và $D_\mu \nu = D_\mu \nu_a$ tại $\mu$-hầu hết mọi điểm, và $\nu_a(B) = \int_B D_\mu \nu \, d\mu$.

Còn phải chứng minh $\nu_s = \nu \llcorner S$. Theo phần 1, ta có $\mu(S) = 0$, nên $\nu_a(S) = 0$. Với $k \ge 1$, gọi $E_k$ là tập các $x \in \Omega' \cap Z \cap \operatorname{supp} \mu$ có $\underline{D}_\mu \nu(x) \le k$. Khi đó $\nu(E_k) \le k \, \mu(Z) = 0$. Hợp của mọi $E_k$ là $(\Omega' \cap Z) \setminus S$, nên $\nu_s(\Omega' \setminus S) = 0$.
:::

::: example ex:hcov-point-mass (Một khối lượng điểm và một mật độ)
Trên đường thẳng, cho $\mu$ là độ đo Lebesgue và $\nu = \delta_0 + f \, dx$ với $f(x) = 1$ khi $x < 0$ và $f(x) = 3$ khi $x \ge 0$. Với $x \ne 0$ và $r < |x|$, thương là $f(x)$, nên $D_\mu \nu(x) = f(x)$. Tại $x = 0$, thương là $\frac{\nu([-r, r])}{2r} = \frac{1 + r + 3r}{2r} = 2 + \frac{1}{2r} \to \infty$. Vậy $S = \{ 0 \}$ và $\nu \llcorner S = \delta_0$. Nếu không có khối lượng điểm, đạo hàm tại $0$ là $2$ chứ không phải $f(0) = 3$. Điều này được phép tại một điểm riêng lẻ.
:::

::: corollary cor:hcov-lebesgue-points (Điểm Lebesgue cho một độ đo Radon)
Cho $\mu$ là một độ đo Radon trên $\Omega$, cho $1 \le p < \infty$, và cho $f \colon \Omega \to \mathbb{R}^N$ là một hàm Borel có $\int_K |f|^p \, d\mu < \infty$ với mọi tập compact $K \subset \Omega$. Khi đó với $\mu$-hầu hết mọi $x$, ta có
$$ \lim_{r \to 0} \frac{1}{\mu(\overline{B}(x, r))} \int_{\overline{B}(x, r)} |f(y) - f(x)|^p \, d\mu(y) = 0 . $$ {#eq:hcov-lebesgue-points}
:::

::: proof
Với $q \in \mathbb{Q}^N$, độ đo $\nu_q = |f - q|^p \mu$ là một độ đo Radon có $\nu_q \ll \mu$. Theo @thm:hcov-differentiation và tính duy nhất trong @thm:radn-radon-nikodym, $D_\mu \nu_q(x) = |f(x) - q|^p$ với $\mu$-hầu hết mọi $x$. Cho $x$ là một điểm mà tại đó điều này đúng cho tất cả $q$, vốn chỉ là một số đếm được. Vì $|f(y) - f(x)|^p \le 2^{p-1} \big( |f(y) - q|^p + |q - f(x)|^p \big)$, giới hạn trên của các trung bình trong @eq:hcov-lebesgue-points không quá $2^p |f(x) - q|^p$. Bây giờ cho $q \to f(x)$.
:::

Với $f = 1_E$, trong đó $E \subset \Omega$ là một tập Borel, ta được
$$ \lim_{r \to 0} \frac{\mu(E \cap \overline{B}(x, r))}{\mu(\overline{B}(x, r))} = 1_E(x) \qquad \text{với } \mu\text{-hầu hết mọi } x \in \Omega . $$

::: check chk:hcov-differentiation
1. Cho $\mu = \delta_0$ và cho $\nu$ là độ đo Lebesgue trên đường thẳng. Tìm $\operatorname{supp} \mu$, $D_\mu \nu$ và $S$.
2. Cho $\mu$ là độ đo Lebesgue trên $\mathbb{R}^2$ và $\nu = \mathcal{H}^1 \llcorner L$ với một đường thẳng $L$. Tìm $D_\mu \nu(x)$ với mọi $x$.
3. Trong phần 1 của @lem:hcov-derivative-bounds, ta lấp đầy $A$ cho $\nu$ chứ không phải cho $\mu$. Nếu làm ngược lại, bất đẳng thức nào của chứng minh sẽ không còn đúng?
:::

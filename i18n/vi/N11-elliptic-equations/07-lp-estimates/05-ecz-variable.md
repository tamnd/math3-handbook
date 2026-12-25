---
title: "Hệ số biến thiên"
source: content/N11-elliptic-equations/07-lp-estimates/05-ecz-variable.md
source_hash: "1a45358c"
translator: agent
reviewed_by: ""
---

## Nghiệm mạnh

Cho $U \subseteq \mathbb{R}^n$ là tập mở và cho
$$ Lu = -\sum_{i,j} a_{ij} \, \partial_{ij} u + b \cdot \nabla u + cu $$ {#eq:ecz-operator}
là một toán tử ở dạng không divergence. Trong mục này, ma trận $A = (a_{ij})$ đối xứng, thỏa mãn @eq:ewk-elliptic và liên tục đều. Gọi $\omega$ là [[modulus-of-continuity|môđun liên tục]] của nó: $|A(x) - A(y)| \le \omega(|x - y|)$ với $\omega(s) \to 0$ khi $s \to 0$, trong đó $|A|$ là căn của tổng bình phương các phần tử. Các hàm $b$ và $c$ chỉ cần đo được, với $|b| + |c| \le \Lambda$.

Một **nghiệm mạnh** của $Lu = f$ là một hàm $u$ thuộc $W^{2,p}(V)$ với mọi tập mở $V \Subset U$, và thỏa mãn $Lu = f$ hầu khắp nơi trong $U$. Khái niệm này nằm giữa nghiệm cổ điển, vốn thuộc $C^2$, và nghiệm yếu của Chương 3, vốn cần dạng divergence.

Các ước lượng của mục này nói rằng $\lVert D^2 u \rVert_p$ bị chặn theo các chuẩn của $f$ và của $u$. Như trong Chương 6, ta đóng băng $A$ tại một điểm. Có một điểm khác. Với ước lượng Schauder, các hệ số phải liên tục Hölder, vì sai số của chúng phải nhỏ hơn một lũy thừa của bán kính. Ở đây sai số chỉ cần nhỏ. Vậy tính liên tục là đủ.

::: lemma lem:ecz-small-support (Các hàm có giá nhỏ)
Cho $1 < p < \infty$. Tồn tại một bán kính $r_0 > 0$ chỉ phụ thuộc vào $n$, $p$, $a_0$, $a_1$ và $\omega$ với tính chất sau. Cho $Q$ là một hình lập phương có cạnh không vượt quá $2 r_0$. Cho $v \in W^{2,p}(\mathbb{R}^n)$ bằng $0$ ngoài $Q$, với $Q \subset U$. Hoặc cho $v \in W^{2,p}(\mathbb{R}^n_+)$ bằng $0$ ngoài $Q$ và có vết $0$ trên $\{ x_n = 0 \}$, với $Q \cap \mathbb{R}^n_+ \subset U$. Khi đó
$$ \lVert D^2 v \rVert_p \le 2 C_0 \, \lVert A : D^2 v \rVert_p , $$ {#eq:ecz-small-support}
với hằng số $C_0$ của @eq:ecz-constant và @eq:ecz-half-space.
:::

::: proof
Lấy $x_0$ là một điểm của $Q$ nằm trong $U$, và $A_0 = A(x_0)$. Trên $Q \cap U$ ta có $|A - A_0| \le \omega(2 r_0 \sqrt n)$. Từ $A_0 : D^2 v = A : D^2 v + (A_0 - A) : D^2 v$ và @eq:ecz-constant hoặc @eq:ecz-half-space,
$$ \lVert D^2 v \rVert_p \le C_0 \lVert A : D^2 v \rVert_p + C_0 \, \omega(2 r_0 \sqrt n) \, \lVert D^2 v \rVert_p . $$
Chọn $r_0$ với $C_0 \, \omega(2 r_0 \sqrt n) \le \frac12$. Chuẩn ở vế phải hữu hạn, nên ta có thể hấp thụ nó.
:::

Ta cũng cần @lem:esm-interpolation với một hằng số tường minh. Một phép lát cho ta điều này. Cắt một hình lập phương hoặc một hình hộp thành các hình lập phương nhỏ và áp dụng bổ đề trên từng hình.

::: lemma lem:ecz-tiling (Nội suy trên các hình lập phương)
Cho $1 \le p < \infty$. Cho $E$ là một hình lập phương có cạnh $2r$, hoặc là nửa của hình đó với $x_n > 0$ nếu tâm của nó nằm trên $\{ x_n = 0 \}$. Với $0 < \varepsilon \le r$ và $u \in W^{2,p}(E)$,
$$ \lVert \nabla u \rVert_{L^p(E)} \le \varepsilon \, \lVert D^2 u \rVert_{L^p(E)} + \frac C\varepsilon \, \lVert u \rVert_{L^p(E)} , $$ {#eq:ecz-tiling}
trong đó $C$ chỉ phụ thuộc vào $n$ và $p$.
:::

::: proof
Lấy một số nguyên $m$ với $\frac\varepsilon2 \le \frac rm \le \varepsilon$. Khi đó $E$ là hợp của các hình lập phương $E_k$ có cạnh $\delta = \frac rm$, đôi một không có điểm trong chung. Theo @lem:esm-interpolation cho hình lập phương đơn vị với $\varepsilon = 1$ và một phép đổi thang,
$$ \lVert \nabla u \rVert_{L^p(E_k)} \le \delta \lVert D^2 u \rVert_{L^p(E_k)} + \frac C\delta \lVert u \rVert_{L^p(E_k)} . $$
Lấy lũy thừa bậc $p$, lấy tổng theo $k$ và dùng bất đẳng thức Minkowski cho tổng.
:::

## Bên trong

::: theorem thm:ecz-interior (Ước lượng bên trong)
Cho $1 < p < \infty$, cho $V$ và $U$ là các tập mở với khoảng cách $d > 0$ từ $V$ tới phần bù của $U$, và cho $u \in L^p(U)$ là một nghiệm mạnh của $Lu = f$ trong $U$ với $f \in L^p(U)$. Khi đó
$$ \lVert u \rVert_{W^{2,p}(V)} \le C \big( \lVert u \rVert_{L^p(U)} + \lVert f \rVert_{L^p(U)} \big) , $$ {#eq:ecz-interior}
trong đó $C$ chỉ phụ thuộc vào $n$, $p$, $a_0$, $a_1$, $\Lambda$, $\omega$ và $d$.
:::

::: proof
*Một hình lập phương.* Với một điểm $x_0$ và $s > 0$, gọi $Q_s$ là hình lập phương có tâm $x_0$ và cạnh $2s$. Cho $r \le \min(r_0, 1)$ với $\bar Q_r \subset U$, và cho $\frac12 \le s < t \le \frac34$. Lấy $\zeta \in C_c^\infty(Q_{tr})$ với $\zeta = 1$ trên $Q_{sr}$, $|\nabla \zeta| \le \frac{C}{(t - s) r}$ và $|D^2 \zeta| \le \frac{C}{(t - s)^2 r^2}$. Khi đó
$$ A : D^2 (\zeta u) = \zeta \, A : D^2 u + 2 A \nabla \zeta \cdot \nabla u + u \, A : D^2 \zeta , \qquad A : D^2 u = b \cdot \nabla u + cu - f . $$ {#eq:ecz-cutoff}
Với @lem:ecz-small-support cho $v = \zeta u$ và $(t - s) r \le 1$,
$$ \lVert D^2 u \rVert_{L^p(Q_{sr})} \le C \lVert f \rVert_{L^p(Q_r)} + \frac{C_1}{(t - s) r} \lVert \nabla u \rVert_{L^p(Q_{tr})} + \frac{C}{(t - s)^2 r^2} \lVert u \rVert_{L^p(Q_r)} . $$
Dùng @lem:ecz-tiling trên $Q_{tr}$ với $\varepsilon = \frac{(t - s) r}{2 C_1}$, trong đó ta có thể giả sử $C_1 \ge 1$. Hàm $h(s) = \lVert D^2 u \rVert_{L^p(Q_{sr})}$ thỏa mãn
$$ h(s) \le \tfrac12 h(t) + C (t - s)^{-2} \big( \lVert f \rVert_{L^p(Q_r)} + r^{-2} \lVert u \rVert_{L^p(Q_r)} \big) \qquad \text{với } \tfrac12 \le s < t \le \tfrac34 . $$
Theo @lem:esc-absorb, $h(\frac12)$ bị chặn bởi một bội của biểu thức trong ngoặc. Với @lem:ecz-tiling trên $Q_{r/2}$, gradient cũng bị chặn:
$$ \lVert u \rVert_{W^{2,p}(Q_{r/2})} \le C r^{-2} \big( \lVert u \rVert_{L^p(Q_r)} + \lVert f \rVert_{L^p(Q_r)} \big) . $$ {#eq:ecz-one-cube}

*Mọi hình lập phương.* Đặt $r = \min \big( r_0, 1, \frac{d}{2\sqrt n} \big)$. Phủ $\mathbb{R}^n$ bằng một lưới các hình lập phương đóng có cạnh $r$, và cho $x_0$ chạy qua tâm của những hình gặp $V$. Khi đó $\bar Q_r(x_0) \subset U$, và mỗi điểm nằm trong nhiều nhất $3^n$ hình lập phương lớn hơn. Lấy lũy thừa bậc $p$ của @eq:ecz-one-cube rồi lấy tổng.
:::

## Tới tận biên

Một biên được gọi là *thuộc lớp $C^2$* nếu có thể chọn các hàm $\psi$ trong @def:esb-lipschitz-domain thuộc lớp $C^2$.

::: theorem thm:ecz-global (Ước lượng toàn cục)
Cho $U$ bị chặn với biên thuộc lớp $C^2$, và cho $1 < p < \infty$. Cho $A$ liên tục trên $\bar U$. Với mọi $u \in W^{2,p}(U) \cap W_0^{1,p}(U)$,
$$ \lVert u \rVert_{W^{2,p}(U)} \le C \big( \lVert u \rVert_{L^p(U)} + \lVert Lu \rVert_{L^p(U)} \big) , $$ {#eq:ecz-global}
trong đó $C$ chỉ phụ thuộc vào $U$, $p$, $a_0$, $a_1$, $\Lambda$ và $\omega$.
:::

::: proof
Đặt $f = Lu$. Như với @thm:esc-global, ta cần nửa hình cầu, phép làm phẳng và một phủ.

*Một nửa hình lập phương.* Cho tâm $x_0$ của $Q_r$ nằm trên $\{ x_n = 0 \}$, đặt $Q_s^+ = \{ x \in Q_s : x_n > 0 \}$ và cho $u \in W^{2,p}(Q_r^+)$ có vết $0$ trên mặt đáy phẳng. Hàm $\zeta u$ của chứng minh trước có vết $0$ trên $\{ x_n = 0 \}$. Bây giờ, với cùng chứng minh đó, @lem:ecz-small-support, @lem:ecz-tiling và @lem:esc-absorb dẫn tới @eq:ecz-one-cube cho $Q_{r/2}^+$ và $Q_r^+$.

*Làm phẳng.* Cho $x_0 \in \partial U$, và gọi $\Phi$ là ánh xạ của @eq:edq-flatten. Ánh xạ này thuộc lớp $C^2$, và $\Psi = \Phi^{-1}$ cũng vậy. Đặt $w = u \circ \Phi$. Theo @prop:esb-change cho $u$ và cho các đạo hàm của nó, $w \in W^{2,p}$, và công thức @eq:esc-chain đúng hầu khắp nơi. Vậy $\tilde L w = f \circ \Phi$ với các hệ số @eq:esc-flat-operator. Các $\tilde a_{kl}$ liên tục, vì trong chúng chỉ có các đạo hàm cấp một của $\Psi$. Các đạo hàm cấp hai của $\Psi$ nằm trong $\tilde b$, và chúng bị chặn. Đó là tất cả những gì ta cần. Vết của $w$ trên mặt đáy phẳng bằng $0$ theo @thm:esb-trace-kernel.

*Phủ.* Do tính compact, hữu hạn tập $\Phi(Q_{r/2}^+)$ phủ phần của $U$ cách $\partial U$ một khoảng nhỏ hơn một số $d > 0$. Trên mỗi tập đó, $u$ bị chặn trong $W^{2,p}$ bởi vế phải của @eq:ecz-global. Phần còn lại của $U$ là một tập $V$ như trong @thm:ecz-interior.
:::

Cả hai định lý là các ước lượng *tiên nghiệm*. Chúng không nói gì về sự tồn tại của $u$. Như trong Chương 6, số hạng $\lVert u \rVert_p$ là cần thiết nếu bài toán thuần nhất có một nghiệm khác không. Nếu không có nghiệm như vậy, thì có thể bỏ số hạng này.

::: corollary cor:ecz-uniqueness (Không có số hạng chứa $u$)
Trong @thm:ecz-global, giả sử $u = 0$ là hàm duy nhất trong $W^{2,p}(U) \cap W_0^{1,p}(U)$ với $Lu = 0$. Khi đó tồn tại một hằng số $C$ với
$$ \lVert u \rVert_{W^{2,p}(U)} \le C \, \lVert Lu \rVert_{L^p(U)} \qquad \text{với mọi } u \in W^{2,p}(U) \cap W_0^{1,p}(U) . $$ {#eq:ecz-uniqueness}
:::

::: proof
Nếu không, thì tồn tại các $u_k$ trong không gian này với $\lVert u_k \rVert_{W^{2,p}} = 1$ và $\lVert L u_k \rVert_p \to 0$. Theo @thm:esm-rellich-kondrachov cho $u_k$, một dãy con hội tụ trong $L^p(U)$. Theo @eq:ecz-global cho các hiệu $u_k - u_l$, đây là một dãy Cauchy trong $W^{2,p}(U)$. Giới hạn $u$ thuộc không gian này, $Lu = 0$ và $\lVert u \rVert_{W^{2,p}} = 1$. Điều này mâu thuẫn với giả thiết.
:::

Chứng minh này không cho giá trị nào của $C$. Với $c \ge 0$, giả thiết đúng. Chứng minh cho hệ số tổng quát và $p \ge n$ nằm trong Chương 10, với một nguyên lý cực đại cho nghiệm mạnh.

::: pitfall pit:ecz-discontinuous (Bước nhảy trong các hệ số)
Không thể bỏ tính liên tục của $A$. Lấy $A(x) = I + \beta \, \frac{x \otimes x}{|x|^2}$ với $\beta > -1$, chỉ có một điểm gián đoạn là $0$. Với $u = |x|^\alpha$ ta có $A : D^2 u = \alpha \, |x|^{\alpha - 2} \big( (1 + \beta)(\alpha - 1) + n - 1 \big)$. Biểu thức này bằng $0$ khi $\alpha = 1 - \frac{n-1}{1+\beta}$. Nếu $\beta$ lớn, thì $\alpha$ nằm trong $(0, 1)$ và gần $1$. Vậy $u$ và hằng số $1$ là hai nghiệm của $A : D^2 u = 0$ trong $B_1$ với cùng giá trị biên, và cả hai thuộc $W^{2,p}(B_1)$ với $p < \frac{n}{2-\alpha}$. Tính duy nhất mất đi với các $p$ này, và @eq:ecz-uniqueness cũng vậy.
:::

::: check chk:ecz-variable
1. @thm:ecz-interior cần những giả thiết nào về $A$, $b$ và $c$, và @thm:esc-interior cần những giả thiết nào?
2. Hãy kiểm tra công thức cho $A : D^2 u$ trong @pit:ecz-discontinuous.
3. Lấy $n = 3$ và $\beta = 7$ trong @pit:ecz-discontinuous. Với những $p$ nào thì $u \in W^{2,p}(B_1)$?
4. Trong chứng minh của @thm:ecz-global, điều kiện $u$ có vết $0$ được dùng ở đâu?
:::

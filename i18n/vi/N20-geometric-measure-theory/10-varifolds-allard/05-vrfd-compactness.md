---
title: "Tính compact"
source: content/N20-geometric-measure-theory/10-varifolds-allard/05-vrfd-compactness.md
source_hash: "dbcbe689"
translator: agent
reviewed_by: ""
---

Một dãy mặt có diện tích bị chặn có thể sinh ra nhiều lỗ nhỏ và nhiều nếp gấp nhỏ. Không gian các varifold đủ rộng để mỗi dãy như vậy có một giới hạn. Định lý đầu tiên chỉ cần tính compact của các độ đo Radon.

::: theorem thm:vrfd-compactness (Tính compact của các varifold) {lean="none: Mathlib has no varifolds"}
Cho $V_1, V_2, \dots$ là các varifold $m$ chiều trong $U$ sao cho $\sup_j \lVert V_j \rVert(K) < \infty$ với mỗi tập compact $K \subset U$.

1. Một dãy con hội tụ tới một varifold $V$ trong $U$.
2. Nếu $V_j \to V$ thì $\delta V_j(X) \to \delta V(X)$ với mỗi $X \in C_c^1(U; \mathbb{R}^n)$, và $|\delta V|(W) \le \liminf_j |\delta V_j|(W)$ với mỗi tập mở $W \subset U$.
3. Nếu $V_j \to V$ và mỗi $V_j$ có độ cong trung bình bị chặn bởi $\Lambda_j$ với $\Lambda_j \to \Lambda$ thì $V$ có độ cong trung bình bị chặn bởi $\Lambda$.
:::

::: proof
*Phần 1.* Xem $V_j$ như một độ đo Radon trên tập mở $U \times \mathbb{R}^{n \times n}$, tập trung trên tập con đóng $U \times \mathbf{G}(n, m)$. Khối lượng của các tập compact bị chặn, nên @thm:hcov-weak-compactness cho một dãy con có giới hạn yếu-sao $V$. Phần bù của $U \times \mathbf{G}(n, m)$ là mở, nên $V$ gán cho nó độ đo $0$ theo @prop:hcov-weak-limits.

*Phần 2.* Hàm $(x, S) \mapsto \operatorname{div}_S X(x)$ liên tục và có giá compact. Điều này cho sự hội tụ. Với $|X| \le 1$ có giá trong $W$, ta được $\delta V(X) = \lim_j \delta V_j(X) \le \liminf_j |\delta V_j|(W)$. Lấy cận trên đúng theo $X$.

*Phần 3.* Cho $j \to \infty$ trong $|\delta V_j(X)| \le \Lambda_j \int |X| \, d\lVert V_j \rVert$. Hàm $|X|$ liên tục và có giá compact, nên vế phải cũng hội tụ. Đây là @eq:vrfd-bounded-curvature cho $V$.
:::

Đặc biệt, một giới hạn của các varifold dừng là dừng. Với các tập có chu vi hữu hạn và với các dòng, cùng bước đó chỉ cho một mặt có diện tích có thể nhỏ hơn giới hạn của các diện tích. Ở đây các diện tích hội tụ.

Giới hạn trông như thế nào? @ex:vrfd-zigzag cho một giới hạn không khả trường, nhưng các biến phân bậc nhất ở đó không bị chặn. Hai định lý của Allard nói rằng một cận cho biến phân bậc nhất loại trừ điều này. Ta phát biểu chúng. Không chứng minh nào trong tập này dùng chúng.

::: theorem thm:vrfd-rectifiability (Tính khả trường, Allard) {lean="none: Mathlib has no varifolds"}
Cho $V$ là một varifold trong $U$ với biến phân bậc nhất bị chặn địa phương, và cho $\Theta^{*m}(\lVert V \rVert, x) > 0$ với $\lVert V \rVert$-hầu hết mọi $x$. Khi đó $V$ là khả trường.
:::

::: theorem thm:vrfd-integral-compactness (Tính compact của các varifold nguyên, Allard) {lean="none: Mathlib has no varifolds"}
Cho $V_1, V_2, \dots$ là các varifold nguyên trong $U$ sao cho $\sup_j ( \lVert V_j \rVert(W) + |\delta V_j|(W) ) < \infty$ với mỗi tập mở $W \Subset U$. Khi đó một dãy con hội tụ tới một varifold nguyên trong $U$.
:::

Cả hai nằm trong [@allard1972], và các bài giảng của Simon cũng có chứng minh [@simon1983a]. Với định lý thứ nhất, người ta chứng minh rằng tại hầu hết mọi điểm, các hình phóng to của $V$ hội tụ tới một mặt phẳng với mật độ hằng. Khi đó @thm:rcfb-measure áp dụng được. De Philippis, De Rosa và Ghiraldin mở rộng định lý cho các năng lượng phụ thuộc vào hướng của mặt phẳng tiếp xúc [@dephilippisderosaghiraldin2018].

::: example ex:vrfd-two-planes (Số bội xuất hiện ở giới hạn)
Cho $V_j$ gồm hai mặt phẳng song song $\{ x_3 = \pm \frac1j \}$ trong $\mathbb{R}^3$ với số bội $1$. Mọi $V_j$ đều dừng. Giới hạn là mặt phẳng $\{ x_3 = 0 \}$ với số bội $2$. Các mặt dây xích $\{ x : jx \in M \}$, với $M$ là mặt dây xích của @ex:vrfd-catenoid, có cùng giới hạn. Ở gần $0$, chúng không phải là đồ thị trên mặt phẳng đó với bất kỳ $j$ nào. Vậy một mặt gần với một mặt phẳng theo nghĩa varifold không nhất thiết là một đồ thị, nếu mặt phẳng đó có số bội $2$. Đây là lý do định lý Allard có một điều kiện về khối lượng.
:::

## Các varifold có một hướng

Bổ đề sau là trường hợp giới hạn của định lý Allard. Mọi mặt phẳng tiếp xúc đều song song, và khối lượng không quá khối lượng của một hình tròn. Ta chỉ dùng công thức đơn điệu và các trường thử.

::: lemma lem:vrfd-one-direction (Một hướng và khối lượng nhỏ) {lean="none: Mathlib has no varifolds"}
Cho $V = \mu \otimes \delta_T$ là một varifold dừng trong $B(0, 1)$ với $T \in \mathbf{G}(n, m)$. Giả sử $\mu(B(0, 1)) \le \omega_m$ và $\mu(B(0, r)) \ge \omega_m r^m$ với mọi $r \in (0, 1)$. Khi đó $\mu = \mathcal{H}^m \llcorner (T \cap B(0, 1))$.
:::

::: proof
Với $r < 1$, thương $r^{-m} \mu(B(0, r))$ ít nhất là $\omega_m$. Theo @thm:vrfd-monotonicity, nó không quá giới hạn của nó khi $r \to 1$, tức $\mu(B(0, 1)) \le \omega_m$. Vậy nó là hằng, và tích phân @eq:vrfd-increase bằng $0$ với mọi $0 < \rho < \sigma < 1$. Mặt phẳng duy nhất là $T$, nên $P_{T^\perp} y = 0$ với $\mu$-hầu hết mọi $y$. Do đó $\mu$ tập trung trên $T \cap B(0, 1)$, mà ta xem như hình cầu đơn vị của $\mathbb{R}^m$.

Cho $e \in T$ và $\zeta \in C_c^1(B(0, 1))$, và lấy trường $X = \zeta e$. Khi đó $\operatorname{div}_T X = \partial_e \zeta$, nên
$$ \int \partial_e \zeta \, d\mu = 0 . $$ {#eq:vrfd-invariant}
Cho $\rho_\varepsilon$ là một hàm làm trơn chẵn trên $T$. Với $|z| < 1 - \varepsilon$, hàm $u_\varepsilon(z) = \int \rho_\varepsilon(z - y) \, d\mu(y)$ có các đạo hàm bằng $0$ theo @eq:vrfd-invariant. Vậy $u_\varepsilon$ là một hằng số $c_\varepsilon$. Với $\zeta \in C_c(T \cap B(0, 1))$, ta được $c_\varepsilon \int \zeta \, d\mathcal{H}^m = \int \rho_\varepsilon * \zeta \, d\mu \to \int \zeta \, d\mu$ khi $\varepsilon \to 0$. Vậy $\mu = c \, \mathcal{H}^m \llcorner (T \cap B(0, 1))$, và $\mu(B(0, r)) = \omega_m r^m$ cho $c = 1$.
:::

::: check chk:vrfd-compactness
1. Vì sao diện tích của một varifold hội tụ khi $V_j \to V$, trong khi chu vi ở Chương 6 chỉ nửa liên tục dưới?
2. Trong @lem:vrfd-one-direction, hãy bỏ cận $\mu(B(0, 1)) \le \omega_m$. Cho một ví dụ với $\mu \ne \mathcal{H}^m \llcorner T$.
3. Giả thiết nào của @thm:vrfd-integral-compactness không đúng với các đường răng cưa?
:::

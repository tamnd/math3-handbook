---
title: "Bài tập"
source: content/C8-classical-mechanics/10-liouville-arnold/exercises.md
source_hash: "2fdc8cb7"
translator: agent
reviewed_by: ""
---

::: exercise exr:larn-two-oscillators {level=1}
Cho $H = \frac12(p_1^2 + p_2^2) + \frac12(q^1)^2 + 2(q^2)^2$. Cho hai tích phân đầu giao hoán Poisson, và tìm mọi điểm mà tại đó chúng phụ thuộc. Mô tả tập mức $M_f$ với $f_1 > 0$ và $f_2 = 0$.
:::

::: exercise exr:larn-oscillator-action {level=1}
Tìm tác dụng $I(E)$ và chu kỳ của dao động tử $H = p^2/(2m) + \frac12m\nu^2q^2$. Sau đó tìm các tác dụng và $E(I)$ cho $n$ dao động tử không ghép cặp.
:::

::: exercise exr:larn-closed-orbits {level=1}
Một chuyển động trên $T^2$ có $\nu = (1, \frac12)$. Chứng tỏ trực tiếp rằng nó tuần hoàn, và tìm chu kỳ của nó. Mỗi góc đi bao nhiêu vòng? Tìm các góc $\varphi' = A\varphi$ mà trong chúng $\nu' = (\frac12, 0)$.
:::

::: exercise exr:larn-central-involution {level=1}
Cho $H = \frac1{2m}(p_1^2 + p_2^2) + U(r)$ trong mặt phẳng, trong các tọa độ $(q^1, q^2, p_1, p_2)$, và cho $M_z = q^1p_2 - q^2p_1$. Tính $\{M_z, H\}$ từ các đạo hàm riêng, và chứng tỏ rằng nó là $0$.
:::

::: exercise exr:larn-commuting {level=2}
Chứng minh @prop:larn-commuting.
:::

::: exercise exr:larn-open-orbit {level=2}
Chứng minh @lem:larn-open-orbit. Nói chính xác bạn dùng tính liên thông của $Y$ ở đâu, và bạn dùng $\dim Y = n$ ở đâu.
:::

::: exercise exr:larn-lagrangian {level=2}
Chứng minh @prop:larn-lagrangian.
:::

::: exercise exr:larn-period {level=2}
Chứng minh @cor:larn-period theo hai cách: từ @lem:larn-actions-independent, và từ @thm:larn-action-angle.
:::

::: exercise exr:larn-separatrix {level=2}
Tính diện tích bên trong đường phân lưu của con lắc $H = \frac12p^2 - \nu^2\cos q$, và tác dụng ở đó. So sánh nó với $E/\nu$, tác dụng của dao động tử tuyến tính có cùng tần số tại đáy, với năng lượng cao hơn đáy $2\nu^2$.
:::

::: exercise exr:larn-central-actions {level=2}
Cho $U = -k/r + c/r^2$ trong mặt phẳng với $k > 0$, và cho $M > 0$, $M^2 + 2mc > 0$. Dùng @prop:larn-kepler-degenerate để chứng tỏ rằng
$$ I_r = k\sqrt{\frac m{-2E}} - \sqrt{M^2 + 2mc} . $$
Tìm $E(I_r, I_\theta)$ và $\nu_\theta/\nu_r$. Chứng tỏ rằng hệ không suy biến nếu $c \ne 0$.
:::

::: exercise exr:larn-discrete-second {level=3}
Đưa ra một chứng minh thứ hai của @prop:larn-discrete-subgroups không dùng phép chiếu. Cho $u_1, \dots, u_d \in \Gamma$ độc lập, với $d$ lớn nhất có thể. Với mỗi $j$ xét các phần tử $\sum_{i \le j}c_iu_i$ của $\Gamma$ với $c_1, \dots, c_{j - 1} \in [0, 1]$ và $c_j \in (0, 1]$. Chọn một phần tử có $c_j$ nhỏ nhất, và gọi nó là $v_j$.
:::

::: exercise exr:larn-tori-second {level=3}
Đưa ra một chứng minh thứ hai của @thm:larn-tori bằng các dạng vi phân. Cho $\alpha^1, \dots, \alpha^n$ là các $1$-dạng trên $Y$ với $\alpha^i(X_j) = \delta_{ij}$. Chứng tỏ rằng chúng đóng. Chứng tỏ rằng $x \mapsto \int_{x_0}^x(\alpha^1, \dots, \alpha^n)$ là một ánh xạ xác định tốt $Y \to \mathbb{R}^n/\Gamma$, và rằng nó là nghịch đảo của ánh xạ quỹ đạo.
:::

::: exercise exr:larn-two-degrees {level=3}
Cho $n = 2$. Đưa ra một chứng minh thứ hai của các khẳng định 1 và 2 của @thm:larn-liouville-arnold từ các Mục 10.2 đến 10.4, không dùng @prop:larn-discrete-subgroups và @thm:larn-tori. Lấy một vectơ ngắn nhất $v \ne 0$ của $\Gamma$, đường cong kín $C = \{g^{sv}(x_0)\}$, và một vectơ $w$ độc lập với $v$. Đi theo các điểm của $C$ dọc theo dòng $g^{rw}$ cho đến khi chúng trở lại $C$ lần đầu tiên.
:::

::: exercise exr:larn-action-angle-one {level=3}
Chứng minh @thm:larn-action-angle với $n = 1$ không dùng các bổ đề của Mục 10.6. Bắt đầu với một đường cong $\sigma(E)$ cắt ngang các mức, và dùng thời gian $t$ tính từ đường cong này và $E$ làm các tọa độ. Chứng tỏ $\omega = dt \wedge dE$. Sau đó tìm $\varphi$ và $I$.
:::

::: exercise exr:larn-top {level=3}
Chứng tỏ rằng con quay Lagrange là một hệ khả tích Liouville. Dùng các góc Euler ở nơi $0 < \theta < \pi$, và tính liên tục ở những nơi khác. Sau đó chứng tỏ rằng $dM_3 = dM_z$ tại các trạng thái của con quay ngủ.
:::

::: exercise exr:larn-delaunay {level=3}
Theo @prop:hjac-delaunay, trên một tập mở các trạng thái của bài toán Kepler có các tọa độ $(\ell, g, h, \Lambda, M, M_3)$ với các góc $\ell, g, h$ modulo $2\pi$, với $\omega = d\ell \wedge d\Lambda + dg \wedge dM + dh \wedge dM_3$ và $H = -mk^2/(2\Lambda^2)$. Các giá trị của $(\Lambda, M, M_3)$ lấp đầy tập $\lvert M_3\rvert < M < \Lambda$. Chứng tỏ rằng chúng là các biến tác dụng-góc. Tìm ánh xạ tần số, mọi cộng hưởng $z$, và các tập đóng nhỏ nhất trên các xuyến chứa một quỹ đạo. Chứng tỏ rằng $\Lambda$, $M$ và $M_3$ là các tích phân $\frac1{2\pi}\oint\lambda$, sai khác các hằng số.
:::

::: exercise exr:larn-liouville-note {level=4 source=liouville1855}
Đây là định lý trong bài báo ngắn của Liouville, cho $H$ không phụ thuộc $t$. Cho $F_1, \dots, F_n$ là các tích phân đầu giao hoán Poisson của $H = E(F_1, \dots, F_n)$ với $\det(\partial F_i/\partial p_j) \ne 0$ gần một điểm của $T^*Q$. (a) Chứng tỏ rằng gần điểm này ta có thể giải $F = a$ theo $p_i = w_i(q, a)$, và rằng $\sum_iw_i\,dq^i$ là dạng khớp với $a$ cố định. (b) Cho $S(t, q, a)$ thỏa mãn $dS = \sum_iw_i\,dq^i - E(a)\,dt$ với $a$ cố định, với $S$ trơn theo $a$. Chứng tỏ rằng $\partial S/\partial a_j$ không đổi dọc theo mỗi chuyển động. (c) Chứng tỏ rằng các phương trình $\partial S/\partial a_j = b_j$ xác định $q(t)$ gần điểm này.
:::

::: exercise exr:larn-ellipsoid {level=4 source=jacobi1866}
Cho $0 < a_1 < a_2 < a_3$, $B = \operatorname{diag}(1/a_1, 1/a_2, 1/a_3)$, và cho $\mathcal{E}$ là ellipsoid $\langle Bx, x\rangle = 1$ trong $\mathbb{R}^3$. Một hạt tự do có khối lượng đơn vị trên $\mathcal{E}$ chuyển động dọc theo các đường trắc địa. (a) Chứng tỏ rằng $x'' = -\mu Bx$ và tìm $\mu$. (b) Chứng tỏ rằng $J = \langle Bx, Bx\rangle\langle Bx', x'\rangle$ không đổi dọc theo chuyển động. (c) Chứng tỏ rằng hệ khả tích Liouville. Các thành phần chính quy của các tập mức trông như thế nào?
:::

::: exercise exr:larn-compute-period {level=2 compute=true}
Tính $K(1/\sqrt2)$ bằng @alg:larn-agm và chu kỳ của con lắc với biên độ $\pi/2$. Sau đó tính cùng chu kỳ đó bằng @alg:larn-action và @alg:larn-frequency với $h = 10^{-2}, 10^{-3}, 10^{-4}$. Sai số phụ thuộc vào $h$ như thế nào?
:::

::: exercise exr:larn-lean {level=2 lean=true}
Một nhóm con rời rạc của $\mathbb{R}$ là nhóm cyclic (@prop:larn-discrete-subgroups với $n = 1$). Chứng minh bằng Lean rằng một nhóm con của $\mathbb{R}$ không cyclic thì trù mật. Tìm `AddSubgroup.dense_or_isCyclic` trong Mathlib.

```lean
example (G : AddSubgroup ℝ) (h : ¬ IsAddCyclic G) : Dense (G : Set ℝ) := by
  sorry
```
:::

::: lean exr:larn-lean
:::

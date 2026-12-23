---
title: Lời giải
source: content/N10-dynamical-systems/09-horseshoe/solutions.md
source_hash: "8251d266"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hors-horseshoe
1. $(\frac14, \frac12) \in V_0$, nên $f(\frac14, \frac12) = (\frac34, \frac16)$. $(\frac56, \frac13) \in V_1$, nên $f(\frac56, \frac13) = (3 - \frac52, 1 - \frac19) = (\frac12, \frac89)$. Điểm $(\frac14, \frac12)$ không có nghịch ảnh trong $S$, vì $\frac12$ không nằm trong $[0, \frac13]$ cũng không nằm trong $[\frac23, 1]$.
2. $T(\frac14) = \frac34$ và $T(\frac34) = \frac34$, nên quỹ đạo của $\frac14$ ở lại trong $[0, \frac13] \cup [\frac23, 1]$ và $\frac14 \in C$. Vậy $(\frac14, \frac14) \in \Lambda$, còn $(\frac14, \frac12)$ và $(\frac12, \frac14)$ không nằm trong $\Lambda$, vì $\frac12 \notin C$.
3. Các điều kiện là $x \in C_2$ và $y \in C_1$, nên diện tích là $\frac49 \cdot \frac23 = \frac{8}{27}$.
:::

::: answer chk:hors-coding
1. Điểm bất động $(\frac34, \frac34)$ nằm trong $V_1$ tại mọi thời điểm, nên mã của nó là $\ldots 111 \ldots$. Điểm $(\frac{3}{10}, \frac{9}{10})$ nằm trong $V_0$ và ảnh $(\frac{9}{10}, \frac{3}{10})$ của nó nằm trong $V_1$, nên mã của nó là $\ldots 0101 \ldots$ với $s_0 = 0$ và $s_1 = 1$.
2. Mã lặp lại $001$, nên $s_0 s_1 = 00$, và $s_{-2} s_{-1} = s_1 s_2 = 01$. Hình vuông nằm ở cột bên trái và hàng trên cùng, và thật vậy $\frac{3}{28} < \frac19$ và $\frac{27}{28} > \frac89$.
3. $\Lambda$ đồng phôi với $\Sigma_2^{\mathbb{Z}}$, là tập không đếm được, còn các điểm tuần hoàn thì đếm được: với mỗi $n$ có $2^n$ điểm có chu kỳ $n$.
:::

::: answer chk:hors-hyperbolic-sets
1. Tại $(0, 0)$ đạo hàm là ma trận đường chéo với các phần tử $3$ và $\frac13$. Lấy $E^s$ là trục $y$ và $E^u$ là trục $x$, $C = 1$ và $\lambda = \frac13$.
2. Không. Đạo hàm là ma trận đường chéo với các phần tử $2$ và $1$ tại mọi điểm. Vectơ $e_2 = (0, 1)$ được mọi $Df^n$ giữ nguyên, nên các điều kiện 2 và 3 không thỏa với nó. Phần 1 của @thm:hors-hyperbolic sẽ đặt $e_2$ vào cả $E^s_p$ lẫn $E^u_p$, nên không có phép tách nào.
3. $A(2, 1) = (5, 3)$ và $A(1, 1) = (3, 2)$. Một ánh xạ tuyến tính gửi nón sinh bởi hai vectơ lên nón sinh bởi các ảnh của chúng.
:::

::: answer chk:hors-properties
1. $[p, q] = (x_p, y_q) = (0, \frac{2}{27})$ và $[q, p] = (\frac{1}{27}, 0)$. Các số $\frac{1}{27} = 0.001$ và $\frac{2}{27} = 0.002$ trong cơ số $3$ chỉ dùng các chữ số $0$ và $2$, nên chúng nằm trong $C$, và cả hai điểm nằm trong $C \times C = \Lambda$. Ngoài ra $\lVert p - q \rVert = \frac{2}{27} < \frac13$.
2. Các ký hiệu $s_0, \ldots, s_5$ giới hạn $x$ vào một khoảng của $C_6$, có độ dài $3^{-6}$, và $s_{-1}, \ldots, s_{-5}$ giới hạn $y$ vào một khoảng của $C_5$, có độ dài $3^{-5}$. Vậy $\lVert p - q \rVert \le 3^{-5}$. Các điểm $f^6(p)$ và $f^6(q)$ nằm trong hai dải khác nhau $V_0$ và $V_1$, có các tọa độ thứ nhất khác nhau ít nhất $\frac13$.
3. Mọi $c < 1$, vì $d(s, t) \le c < 1$ đã cho $d(h(s), h(t)) < 1$ với $h$ là ánh xạ đồng nhất.
:::

::: answer chk:hors-henon
1. $H(1, 1) = (1 - 2 + 1, \frac12) = (0, \frac12)$, và $L(0, \frac12) = (0, 2)$. Ngoài ra $L(1, 1) = (2, 4)$ và $F(2, 4) = (2 - 4 + 2, 2) = (0, 2)$.
2. $\beta = 1.3$, và ngưỡng là $\frac14 (5 + 2\sqrt5)\, 1.69 = 4.00198$. Tại $a = 6$, $R = (1.3 + \sqrt{25.69})/2 = 3.18427$ và $m = \sqrt{6 - 1.3 \cdot 3.18427} = 1.36399$.
3. Tại $a = 4$, $R = 2.75297$ và $m = 0.64895 < 0.65 = \beta/2$. Vậy $\theta = \beta/(2m) > 1$, và $T_s$ không nhất thiết là một ánh xạ co.
:::

::: answer chk:hors-smale-birkhoff
1. $D_0 = \{ \lvert x \rvert \le 0.2/27 \}$, khoảng $\lvert x \rvert \le 0.0074$, và $D_1 = \{ x \in [0.0889, 0.1333] \}$, cả hai với $y \in [-0.2, 1.2]$. Khi đó $F(D_0) = [-0.2, 0.2] \times [-0.0074, 0.0444]$ và $F(D_1) = [-0.2, 0.2] \times [0.9778, 1.1333]$.
2. $27x = x$ và $y/27 = y$ cho $(0, 0)$, chính là điểm yên ngựa $p$.
3. $2^{-n} \cdot 1.2 \le 0.2$ nghĩa là $2^n \ge 6$, nên $n = 3$.
:::

::: answer chk:hors-flows
1. $2^7 - 2 = 126$ điểm có chu kỳ nguyên tố $7$, trong $18$ quỹ đạo đóng; $2^8 - 2^4 = 240$ điểm có chu kỳ nguyên tố $8$, trong $30$ quỹ đạo đóng.
2. Các quỹ đạo có các mã $001$ và $011$, đi qua $(\frac{3}{28}, \frac{27}{28})$ và $(\frac{3}{13}, \frac{9}{13})$.
3. Với $1$ và $-2 \pm i$, $\rho = 2 > \lambda = 1$, nên mệnh đề không áp dụng được. Với $2$ và $-1 \pm i$, $\rho = 1 < 2 = \lambda$, và nó áp dụng được.
:::

## Bài tập

::: solution exr:hors-itinerary
1. $p \in V_0$, nên $f(p) = (0.3, 0.26667)$; điểm này lại nằm trong $V_0$, nên $f^2(p) = (0.9, 0.08889)$; điểm này nằm trong $V_1$, nên $f^3(p) = (0.3, 0.97037)$. Điểm $p$ nằm trong $H_1$, nên $f^{-1}(p) = (1 - \frac{0.1}{3}, 3 - 2.4) = (0.96667, 0.6)$. Tọa độ thứ hai $0.6$ của nó nằm trong phần ba ở giữa, nên nó không nằm trong $H_0 \cup H_1$ và không có nghịch ảnh trong $S$.
2. $x = 0.1 \in V_0$ và $y = 0.8 \in H_1$, nên $p$ nằm trong ô có nhãn $10$. Các ký hiệu là $s_{-1} = 1$, $s_0 = 0$, $s_1 = 0$, $s_2 = 1$ và $s_3 = 0$.
3. Các tọa độ thứ nhất là $0.1, 0.3, 0.9, 0.3, 0.9, \ldots$, tất cả nằm trong $[0, \frac13] \cup [\frac23, 1]$. Từ $k = 1$ trở đi, $f^k(p)$ và điểm $f^{k-1}(\frac{3}{10}, \frac{9}{10})$ có cùng tọa độ thứ nhất và nằm trong cùng các dải, nên khoảng cách giữa các tọa độ thứ hai của chúng co lại theo thừa số $3$ ở mỗi bước.
:::

::: solution exr:hors-henon-inverse
1. $H(H^{-1}(x, y)) = (1 - a y^2/b^2 + x - 1 + a y^2/b^2, \ b \cdot y/b) = (x, y)$, và $H^{-1}(H(x, y)) = (bx/b, \ 1 - a x^2 + y - 1 + a b^2 x^2/b^2) = (x, y)$.
2. Cả $L(H(x, y))$ và $F(L(x, y))$ đều bằng $(a - a^2 x^2 + a y, \ a x)$. Áp dụng $L \circ H = F \circ L$ cho $H^{-1}(z)$ cho $L(z) = F(L(H^{-1}(z)))$, nên $L \circ H^{-1} = F^{-1} \circ L$.
3. $H(0, 0) = (1, 0)$, $H^2(0, 0) = (1 - 1.4, 0.3) = (-0.4, 0.3)$ và $H^{-1}(0, 0) = (0, -1)$.
:::

::: solution exr:hors-henon-fixed
1. $y = bx$ và $x = 1 - a x^2 + bx$ cho $a x^2 + (1 - b) x - 1 = 0$. Với $a \ne 0$ phương trình có nghiệm thực đúng khi $(1 - b)^2 + 4a \ge 0$; với $a = 0$ có nghiệm $1/(1 - b)$ khi $b \ne 1$.
2. $x = (-0.7 \pm \sqrt{6.09})/2.8$, nên $x = 0.63135$ hoặc $x = -1.13135$, và các điểm bất động là $(0.6314, 0.1894)$, điểm $p_+$ của @ex:hgr-henon, và $(-1.1314, -0.3394)$.
3. $u = w$ và $u = a - u^2 + bu$ cho $u^2 + (1 - b) u - a = 0$. Với $a = 5$ và $b = 0.3$ các nghiệm là $u = (-0.7 \pm \sqrt{20.49})/2$, tức $1.91329$ và $-2.61329$.
:::

::: solution exr:hors-period-two
1. Gạch trên đánh dấu khối lặp lại từ vị trí $0$ trở đi. Các điểm với $f^2(p) = p$ là các điểm bất động $(0, 0)$ và $(\frac34, \frac34)$, với các mã $\overline{0}$ và $\overline{1}$. Hai điểm còn lại là $(\frac{3}{10}, \frac{9}{10})$ và $(\frac{9}{10}, \frac{3}{10})$, với các mã $\overline{01}$ và $\overline{10}$.
2. $2^4 = 16$ điểm. Các điểm có chu kỳ $1$ hoặc $2$ là $4$ điểm của phần 1, nên $12$ điểm có chu kỳ nguyên tố $4$, trong $3$ quỹ đạo, với các khối $0001$, $0011$ và $0111$.
3. $x$ là nghiệm của $T_1(T_0(T_0(T_0(x)))) = 3 - 81x = x$, nên $x = \frac{3}{82}$, và $y$ là nghiệm của $T_0(T_0(T_0(T_1(y)))) = 81 - 81y = y$, nên $y = \frac{81}{82}$. Quỹ đạo là $(\frac{3}{82}, \frac{81}{82}) \mapsto (\frac{9}{82}, \frac{27}{82}) \mapsto (\frac{27}{82}, \frac{9}{82}) \mapsto (\frac{81}{82}, \frac{3}{82}) \mapsto (\frac{3}{82}, \frac{81}{82})$.
:::

::: solution exr:hors-linear-dimension
1. Tọa độ thứ nhất đi theo $x \mapsto 4x$ trên $[0, \frac14]$ và $x \mapsto 4 - 4x$ trên $[\frac34, 1]$, và qua $f^{-1}$ tọa độ thứ hai đi theo $y \mapsto 5y$ trên $[0, \frac15]$ và $y \mapsto 5 - 5y$ trên $[\frac45, 1]$. Chứng minh của @prop:hors-product-cantor vẫn đúng, với $C'$ và $C''$ thay cho $C$.
2. $\log 2 / \log 4 = 0.5$ và $\log 2 / \log 5 = 0.43068$, với tổng $0.93068$.
3. Các chứng minh của @lem:hors-tent-itinerary và @thm:hors-horseshoe-conjugacy chỉ dùng điều kiện mỗi nhánh là một ánh xạ afin từ dải của nó lên $[0, 1]$ có độ dốc với môđun lớn hơn $1$, như trong @exr:hors-two-branches.
:::

::: solution exr:hors-cat-cones
1. $A = \begin{pmatrix} F_3 & F_2 \\ F_2 & F_1 \end{pmatrix}$, và $A^{n+1} = A^n A$ có hàng thứ nhất $(2F_{2n+1} + F_{2n}, F_{2n+1} + F_{2n}) = (F_{2n+3}, F_{2n+2})$ và hàng thứ hai $(F_{2n+2}, F_{2n+1})$ theo cùng cách. Các cạnh của $A^n C$ là các cột, với các độ dốc $F_{2n}/F_{2n+1}$ và $F_{2n-1}/F_{2n}$, và $F_{k-1}/F_k \to S$.
2. Với $v_1, v_2 \ge 0$, $\lVert A v \rVert = 3 v_1 + 2 v_2 \ge 2 (v_1 + v_2)$. Với $v_1 \ge 0 \ge v_2$, $A^{-1} v = (v_1 - v_2, \ 2 v_2 - v_1)$ có các dấu $\ge 0$ và $\le 0$, và $\lVert A^{-1} v \rVert = 2 v_1 + 3 \lvert v_2 \rvert \ge 2 \lVert v \rVert$.
3. Các góc phần tư đóng vai trò của $C^u$ và $C^s$, và $\mu = 2$. Chứng minh của @prop:hors-cones, với các nón này và chuẩn của phần 2, cho phép tách với $\lambda = \frac12$ theo chuẩn này.
:::

::: solution exr:hors-jacobian
1. $DH = \begin{pmatrix} -2ax & 1 \\ b & 0 \end{pmatrix}$ có định thức $-b$, và $DF = \begin{pmatrix} -2u & b \\ 1 & 0 \end{pmatrix}$ cũng vậy.
2. Công thức dây giày cho diện tích $1.48139$. Vì $H$ nhân diện tích với $0.3$, diện tích của $H^5(Q)$ là $1.48139 \cdot 0.3^5 = 0.0036$.
3. Với $b > 0$ định thức âm. Đạo hàm biến một cặp cạnh có thứ tự dương của một hình vuông nhỏ thành một cặp có thứ tự âm, nên ảnh của hình vuông được đi theo chiều ngược lại.
:::

::: solution exr:hors-henon-period-two
1. Với $u_{-1} = u_1$ hệ thức truy hồi thành $u_1 = a - u_0^2 + b u_1$ và $u_0 = a - u_1^2 + b u_0$. Trừ hai phương trình cho $(u_1 - u_0)(1 - b) = (u_1 - u_0)(u_1 + u_0)$, nên $u_0 + u_1 = 1 - b$ khi $u_0 \ne u_1$. Cộng hai phương trình cho $(1 - b)^2 = 2a - (u_0^2 + u_1^2) = 2a - (1 - b)^2 + 2 u_0 u_1$, nên $u_0 u_1 = (1 - b)^2 - a$. Hai nghiệm thực khác nhau tồn tại đúng khi $(1 - b)^2 - 4((1 - b)^2 - a) > 0$, tức là $4a > 3(1 - b)^2$. Ngược lại, một cặp như vậy thỏa cả hai phương trình.
2. $u^2 - 0.7u - 4.51 = 0$ cho $2.50232$ và $-1.80232$. Với $u_0 = -1.80232$ và $u_1 = 2.50232$ đây là quỹ đạo của mã $01$ ở Mục 9.5.
3. $u^2 - 0.7u - 0.91 = 0$ cho $1.36612$ và $-0.66612$, và $x = u/a$ cho $0.97580$ và $-0.47580$. Các điểm là $(0.97580, -0.14274)$ và $(-0.47580, 0.29274)$, và $H$ biến mỗi điểm thành điểm kia.
:::

::: solution exr:hors-henon-expansive
1. Cho $z \ne z'$ trong $\Lambda_F$. Theo @thm:hors-henon mã của chúng khác nhau, tại một vị trí $k$ nào đó. Khi đó các tọa độ thứ nhất $u_k$ và $u'_k$ của $F^k(z)$ và $F^k(z')$ trái dấu và có môđun ít nhất là $m$, nên $\lVert F^k(z) - F^k(z') \rVert \ge 2m > c$.
2. $2m = 2.12394$ với $a = 5$ và $2m = 4.45336$ với $a = 10$.
3. Mọi điểm của $\Lambda_F$ nằm trong $Q$, mà các điểm của nó cách nhau nhiều nhất $2R$ theo chuẩn max, nên không có hai ảnh nào cách nhau hơn $2R$.
:::

::: solution exr:hors-model
1. $2^{-n} \cdot 1.2 \le 0.2$ cho $n = 3$ và $M = 4$. Khi đó $D_0 = \{ \lvert x \rvert \le 0.0125 \}$ và $D_1 = \{ 0.1 \le x \le 0.15 \}$ bên trong $D = [-0.2, 0.2] \times [-0.2, 1.2]$, và $F(D_0) = [-0.2, 0.2] \times [-0.0125, 0.075]$, $F(D_1) = [-0.2, 0.2] \times [0.975, 1.15]$.
2. $8x - 1 = x$ và $\frac18 y + 1 = y$ cho $(\frac17, \frac87)$. Quỹ đạo của nó qua $f$ là $(\frac17, \frac87) \mapsto (\frac27, \frac47) \mapsto (\frac47, \frac27) \mapsto (\frac87, \frac17) \mapsto (\frac17, \frac87)$, có chu kỳ $4$.
3. Với $z_0 \in D_0$ và $z_1 = F(z_0) \in D_1$: $8 \cdot 16 x_0 - 1 = x_0$ cho $x_0 = \frac{1}{127}$, và $y_0 = \frac18 \cdot \frac{y_0}{16} + 1$ cho $y_0 = \frac{128}{127}$. Vậy $z_0 = (\frac{1}{127}, \frac{128}{127})$ và $z_1 = (\frac{16}{127}, \frac{8}{127})$.
:::

::: solution exr:hors-compute
1. `Orbit` trả về
$$ \begin{gathered} (-2.74903, -1.70164, 1.27972, 2.85183) \quad \text{với } 0011 , \\ (-2.04250, 1.65198, 1.65822, 2.74590) \quad \text{với } 0111 , \\ (-2.85366, -2.32300, -1.25241, 2.73458) \quad \text{với } 0001 , \end{gathered} $$
với các phần dư nhỏ hơn $10^{-15}$.
2. `Periodic` trả về $2^n$ với mọi $n \le 12$, tới $4096$, và $2^n$ với $b = -0.3$ và $n \le 4$.
3. $74847$ hộp với $4$ mã khi $n = 1$, $6433$ hộp với $16$ mã khi $n = 2$, và $1755$ hộp với $64$ mã khi $n = 3$, không hộp nào chưa quyết định. Với $a = 4$, dưới ngưỡng $4.0020$, `Orbit` trả về lỗi `ErrSmall`.
:::

::: solution exr:hors-lean
```lean
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-- Hénon's map `H(x, y) = (1 - a x² + y, b x)`. -/
noncomputable def henon (a b : ℝ) (p : ℝ × ℝ) : ℝ × ℝ :=
  (1 - a * p.1 ^ 2 + p.2, b * p.1)

/-- The candidate inverse `(x, y) ↦ (y / b, x - 1 + a y² / b²)`. -/
noncomputable def henonInv (a b : ℝ) (p : ℝ × ℝ) : ℝ × ℝ :=
  (p.2 / b, p.1 - 1 + a * p.2 ^ 2 / b ^ 2)

theorem henon_henonInv (a b : ℝ) (hb : b ≠ 0) (p : ℝ × ℝ) :
    henon a b (henonInv a b p) = p := by
  obtain ⟨x, y⟩ := p
  simp only [henon, henonInv, Prod.mk.injEq]
  constructor
  · field_simp
    ring
  · field_simp

theorem henonInv_henon (a b : ℝ) (hb : b ≠ 0) (p : ℝ × ℝ) :
    henonInv a b (henon a b p) = p := by
  obtain ⟨x, y⟩ := p
  simp only [henon, henonInv, Prod.mk.injEq]
  constructor
  · field_simp
  · field_simp
    ring
```

Cặp được tách thành hai tọa độ của nó bằng `Prod.mk.injEq`. Trong mỗi tọa độ `field_simp` khử các mẫu số $b$ và $b^2$, dùng `hb`, và `ring` hoàn tất phần còn lại. Tệp đã được kiểm tra với Mathlib.
:::

::: solution exr:hors-two-branches
1. $K = \bigcap_n K_n$, với $K_n$ là tập các điểm có $n$ bước lặp đầu tiên ở lại trong $I_0 \cup I_1$. Mỗi $K_n$ đóng, nên $K$ compact. Bằng quy nạp $K_n$ là hợp của $2^n$ khoảng có độ dài nhiều nhất là $\kappa^{-n} \lvert I \rvert$, nên $K$ không chứa khoảng nào.
2. Chứng minh của @lem:hors-tent-itinerary đúng từng chữ, với nhánh $g_{w_0}$ thay cho nhánh của $T$, và các khoảng của $K_n$ thay cho các khoảng của $C_n$.
3. Trong mô hình các ánh xạ $X$ và $Y$ thuộc loại này, nên các điểm có $F$-quỹ đạo ở lại trong $D_0 \cup D_1$ tạo thành $C_X \times C_Y$, và mã là một phép liên hợp như trong @thm:hors-horseshoe-conjugacy.
:::

::: solution exr:hors-cones
Đặt $L_n(p) = Df^{-n}(f^n(p))\, C^s$. Điều kiện (S) tại $f^{n+1}(p)$ cho $L_{n+1}(p) \subset L_n(p)$. Mỗi $L_n(p)$ là một hợp đóng của các đường thẳng trong $C^s$, mỗi đường cắt $\{ v_2 = 1 \}$ tại một điểm, nên $E^s_p = \bigcap_n L_n(p)$ chứa một đường thẳng. Với $v \in E^s_p$, $Df^n(p) v \in C^s$, và áp dụng (S) $n$ lần cho $\lvert v_2 \rvert \ge \mu^n \lvert (Df^n(p) v)_2 \rvert$, nên $\lVert Df^n(p) v \rVert \le \mu^{-n} \lVert v \rVert$. Nếu $E^s_p$ chứa hai vectơ độc lập, tính tuyến tính sẽ cho $Df^n(p) w \to 0$ với mọi $w$, nói riêng với $e_1 = (1, 0) \in C^u$, trong khi (U) cho $\lVert Df^n(p) e_1 \rVert \ge \mu^n$. Cuối cùng $Df(p) L_n(p) = L_{n-1}(f(p))$, nên $Df(p) E^s_p = E^s_{f(p)}$.
:::

::: solution exr:hors-henon-bound
1. Cả hai quỹ đạo nằm trong $Q$, nên $e_k \le 2R$. Với $\lvert k \rvert \le n$ các dấu $\epsilon_k$ trùng nhau, và như trong chứng minh của @thm:hors-henon, $e_k \le (e_{k+1} + \lvert b \rvert e_{k-1})/(2m) \le \theta \max(e_{k-1}, e_{k+1})$.
2. Cho $\Phi$ biến một dãy $x$ thành $\Phi(x)_k = \theta \max(x_{k-1}, x_{k+1})$ với $\lvert k \rvert \le n$ và $\Phi(x)_k = 2R$ trong các trường hợp khác. Nó giữ thứ tự, $e \le \Phi(e)$, và $e \le x^0$ với dãy hằng $x^0 = 2R$. Vậy $e \le \Phi^j(x^0)$ với mọi $j$. Bằng quy nạp theo $j$, $\Phi^j(x^0)_k = 2R\theta^{\min(j, n + 1 - \lvert k \rvert)}$, nên $e_k \le 2R \theta^{n + 1 - \lvert k \rvert}$. Nói riêng $e_0 \le 2R\theta^{n+1}$ và $e_{-1} \le 2R\theta^n$.
3. Cho $z_j \in \Lambda_F$ với $h(z_j) \to h(z)$. Với mỗi $n$ các mã của $z_j$ và $z$ trùng nhau tại các vị trí $\lvert k \rvert \le n$ khi $j$ lớn, và khi đó $\lVert z_j - z \rVert \le 2R\theta^n$. Vậy $z_j \to z$, và $h^{-1}$ liên tục. Các mã với các ký hiệu cho trước $s_{-n}, \ldots, s_{n-1}$ trùng nhau tại các vị trí $\lvert k \rvert \le n - 1$, nên tập có đường kính nhiều nhất là $2R\theta^{n-1}$. Với $a = 5$ và $b = 0.3$ số này là $5.957 \cdot 0.612^{n-1}$, vì $2R = 5.957$ và $\theta = 0.612$.
:::

::: solution exr:hors-hyperbolic-limit
Cho $v, w \in K_n(p)$ có tọa độ thứ nhất là $1$. Hiệu của chúng $d = (0, d_2)$ nằm trong $C^s$, nên (S) cho $\lVert Df^{-n}(p) d \rVert \ge \mu^n \lvert d_2 \rvert$. Mặt khác $Df^{-n}(p) v$ và $Df^{-n}(p) w$ nằm trong $C^u$, và (U) cho $\lVert Df^{-n}(p) v \rVert \le \mu^{-n}$, như trong @eq:hors-cone-bound, và cũng vậy với $w$. Vậy $\lvert d_2 \rvert \le 2\mu^{-2n}$.

Với $v \in C^u$ và $v \ne 0$, vectơ $Df^n(f^{-n}(p)) v$ nằm trong $K_n(p)$, và $E^u_p$ cũng vậy. Vậy độ dốc của đường thẳng qua $Df^n(f^{-n}(p)) v$ và độ dốc của $E^u_p$ khác nhau nhiều nhất $2\mu^{-2n}$, một tốc độ cấp số nhân. Lấy $v = e_1$. Với $n$ cố định, độ dốc $\sigma_n(p)$ của $Df^n(f^{-n}(p)) e_1$ liên tục theo $p$, vì $f^{-n}$ và $Df^n$ liên tục. Các độ dốc $\sigma_n$ hội tụ tới độ dốc của $E^u_p$ đều theo $p$, và một giới hạn đều của các hàm liên tục là liên tục.
:::

::: solution exr:hors-smale-source
Smale theo dõi một hình vuông tới và lùi, như trong @fig:hors-opening và @fig:hors-nested. Các điểm ở lại với mọi thời gian nằm trong các giao lồng nhau của các dải, và mỗi điểm được đặt tên bằng dãy các dải mà nó đi qua, điều này biến ánh xạ thành một phép dịch. Một điểm đồng luân hoành cho, gần quỹ đạo của nó, một bước lặp biến một hình chữ nhật mỏng ngang qua chính nó theo cách này, như trong Mục 9.6. Vậy bước lặp có một tập Cantor bất biến mà trên đó nó là một phép dịch, và vi phôi có vô hạn điểm tuần hoàn, gần quỹ đạo đồng luân [@smale1965].
:::

::: solution exr:hors-henon-source
Ánh xạ $(x, y) \mapsto (1 + y - a x^2, b x)$ của Hénon là @eq:hors-henon, và các giá trị $a = 1.4$ và $b = 0.3$ của ông là các giá trị của @fig:hors-henon-attractor. Một chương trình biến bốn cạnh của tứ giác kiểm tra rằng các ảnh của chúng nằm bên trong nó, như chương trình vẽ hình làm với một biên $0.0007$. Hénon phóng to nhiều lần một hộp nhỏ quanh điểm bất động. Ở mỗi tỉ lệ ông thấy vài đường cong song song tách ra thành các nhóm đường cong mới, cấu trúc của một tập Cantor các đường cong [@henon1976].
:::

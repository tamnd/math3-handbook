---
title: Bài tập
source: content/G3-curves-and-surfaces/07-theorema-egregium/exercises.md
source_hash: "0817ab04"
translator: agent
reviewed_by: ""
---

::: exercise exr:egr-sphere-symbols {level=1}
Cho $\mathbf{x}(u, v) = r(\cos v\cos u, \cos v\sin u, \sin v)$ là bản đồ của mặt cầu bán kính $r$ với $-\pi/2 < v < \pi/2$.

1. Tìm $E$, $F$, $G$, và chứng minh rằng các ký hiệu Christoffel khác không duy nhất là $\Gamma^2_{11} = \sin v\cos v$ và $\Gamma^1_{12} = -\tan v$.
2. Chứng minh rằng @eq:egr-gauss cho $K = 1/r^2$.
3. Tìm $K$ lần thứ hai bằng @eq:egr-orthogonal.
:::

::: exercise exr:egr-half-plane-symbols {level=1}
Cho $E = G = 1/v^2$ và $F = 0$ trên nửa mặt phẳng $v > 0$, như trong @ex:egr-half-plane.

1. Tìm sáu ký hiệu Christoffel.
2. Kiểm tra rằng @eq:egr-gauss cho $K = -1$.
3. Chứng minh rằng mêtric $du^2 + e^{2u}\,dv^2$ trên $\mathbb{R}^2$ có $K = -1$. Chứng minh rằng phép thế $w = e^{-u}$ biến nó thành $(dv^2 + dw^2)/w^2$ trên $w > 0$.
:::

::: exercise exr:egr-parabolic {level=1}
Cho $\mathbf{x}(u, v) = (u^2 - v^2, 2uv, 0)$ với $u > 0$, một bản đồ của một tập mở của mặt phẳng.

1. Chứng minh rằng $E = G = 4(u^2 + v^2)$ và $F = 0$.
2. Tìm sáu ký hiệu Christoffel. Chúng có bằng không không?
3. Chứng minh bằng @eq:egr-isothermal rằng $K = 0$.
:::

::: exercise exr:egr-torus-brioschi {level=2}
Cho $E = (A + R\cos v)^2$, $F = 0$, $G = R^2$ là mêtric của mặt xuyến của @eq:gmap-torus, với $A > R > 0$.

1. Dùng @eq:egr-orthogonal để tìm $K$, và so sánh với @eq:gcv-torus.
2. Tìm $K$ lần thứ hai bằng @eq:egr-brioschi. Khai triển hai định thức và chứng minh rằng $K = -\varphi''/(\varphi G)$, trong đó $\varphi(v) = A + R\cos v$.
3. Trên những đường tròn nào của mặt xuyến thì $K = 0$? Dùng @thm:egr-theorema-egregium để chứng minh rằng không có tập mở nào của mặt xuyến gặp đường tròn $v = 0$ mà đẳng cự địa phương với một tập mở của mặt phẳng.
:::

::: exercise exr:egr-codazzi-revolution {level=2}
Cho $\mathbf{x}(u, v) = (\varphi(v)\cos u, \varphi(v)\sin u, \psi(v))$ với $\varphi > 0$ và $\varphi'^2 + \psi'^2 = 1$, như trong @prop:gcv-revolution.

1. Chứng minh rằng pháp tuyến bản đồ cho $e = -\varphi\psi'$, $f = 0$ và $g = \varphi''\psi' - \varphi'\psi''$.
2. Cùng với @ex:egr-revolution, chứng minh rằng dòng thứ nhất của @eq:egr-codazzi là phương trình $\psi'(\varphi'\varphi'' + \psi'\psi'') = 0$. Vì sao nó đúng?
3. Chứng minh rằng dòng thứ hai của @eq:egr-codazzi nói rằng $0 = 0$.
:::

::: exercise exr:egr-flat-metrics {level=2}
Với mỗi mêtric, chứng minh rằng $K = 0$ chỉ từ mêtric. Sau đó kiểm tra rằng bản đồ thực hiện nó.

1. $E = 1$, $F = \cos\alpha$, $G = 1$ với một hằng số $0 < \alpha < \pi$, và bản đồ $(u + v\cos\alpha, \ v\sin\alpha, \ 0)$.
2. $E = 1$, $F = 0$, $G = u^2$ trên $u > 0$, và bản đồ $u\big(\sin a\cos(v/\sin a), \ \sin a\sin(v/\sin a), \ \cos a\big)$ của một mặt nón, với một hằng số $0 < a < \pi/2$.
3. $E = G = e^{2u}$, $F = 0$, và bản đồ $(e^u\cos v, \ e^u\sin v, \ 0)$.
:::

::: exercise exr:egr-log-helicoid {level=2}
Bài tập này kiểm tra @prop:egr-same-k-not-isometric bằng các công thức của Chương 6.

1. Mặt $S_1$ là đồ thị của $h(x, y) = \frac12\log(x^2 + y^2)$. Dùng @prop:gcv-graph để chứng minh rằng $K = -1/(1 + r^2)^2$ tại các điểm nằm trên $r = \sqrt{x^2 + y^2}$.
2. Với bản đồ mặt đinh ốc $\mathbf{y}$, chứng minh rằng $e = g = 0$ và $f = -1/\sqrt{1 + u^2}$, và tìm $K$ bằng @thm:gcv-formulas.
3. Tìm độ dài của đường cong $v = 0$ từ $u = 1$ tới $u = 2$ trên cả hai mặt. Một nguyên hàm của $\sqrt{1 + u^2}/u$ là $\sqrt{1 + u^2} - \operatorname{arsinh}(1/u)$. Chứng minh của @prop:egr-same-k-not-isometric cho thấy rằng một phép đẳng cự địa phương sẽ biến đường cong này thành một đường cong $v = b$ của mặt đinh ốc với cùng miền giá trị của $u$. Vì sao điều này không thể xảy ra?
:::

::: exercise exr:egr-isothermal-gauss {level=3}
Cho $E = G = \lambda$ và $F = 0$, và đặt $a = \lambda_u/(2\lambda)$ và $b = \lambda_v/(2\lambda)$.

1. Chứng minh rằng $\Gamma^1_{11} = \Gamma^2_{12} = a$, $\Gamma^2_{22} = \Gamma^1_{12} = b$, $\Gamma^1_{22} = -a$ và $\Gamma^2_{11} = -b$.
2. Chứng minh rằng vế trái của @eq:egr-gauss là $a_u + b_v$. Điều này chứng minh @eq:egr-isothermal mà không cần công thức Brioschi.
3. Chứng minh rằng @eq:egr-gauss-f đúng với mọi $\lambda$.
4. Tìm $K$ cho mêtric $4(du^2 + dv^2)/(1 - u^2 - v^2)^2$ trên đĩa đơn vị, và so sánh với @ex:egr-sphere-stereo.
:::

::: exercise exr:egr-gradient-k {level=3}
Gradient của $K$ là vectơ tiếp xúc $\nabla K$ với $\langle \nabla K, \mathbf{w} \rangle = dK(\mathbf{w})$ cho mỗi vectơ tiếp xúc $\mathbf{w}$.

1. Trong một bản đồ, chứng minh rằng
$$ \lVert \nabla K \rVert^2 = \frac{G K_u^2 - 2F K_u K_v + E K_v^2}{EG - F^2} , $$
và suy ra rằng $\lVert \nabla K \rVert$ là một tính chất nội tại.
2. Tính $\lVert \nabla K \rVert^2$ trên hai mặt của @prop:egr-same-k-not-isometric như các hàm của $u$.
3. Dùng kết quả để đưa ra một chứng minh thứ hai rằng không có tập mở nào của $S_1$ đẳng cự địa phương với một tập mở của $S_2$.
:::

::: exercise exr:egr-constant-principal {level=3}
Cho $\mathbf{x}$ là một bản đồ với $F = f = 0$, như trong @ex:egr-codazzi-lines, và giả sử $k_1 = e/E$ là một hằng số $c \ne 0$ và $k_2 \ne k_1$ tại mọi điểm.

1. Chứng minh rằng $E_v = 0$.
2. Chứng minh rằng $\mathbf{x} + \mathbf{N}/c$ không đổi dọc theo mỗi đường cong $v = v_0$.
3. Đổi $u$ sao cho $E = 1$. Chứng minh rằng $\mathbf{x}_{uu} = -c^2(\mathbf{x} - \mathbf{m})$ dọc theo mỗi đường cong $v = v_0$, trong đó $\mathbf{m}$ là điểm cố định của phần 2. Suy ra rằng các đường cong này là các cung tròn bán kính $1/\lvert c \rvert$.
4. Độ cong chính nào của mặt xuyến của @eq:gmap-torus là hằng, và phần 3 cho những đường tròn nào?
:::

::: exercise exr:egr-normal-mixed {level=3}
Bài tập này chứng minh khẳng định sau @thm:egr-codazzi rằng các đạo hàm hỗn hợp của $\mathbf{N}$ không cho gì mới.

1. Dùng $\langle \mathbf{N}_u, \mathbf{x}_u \rangle = -e$, $\langle \mathbf{N}_v, \mathbf{x}_u \rangle = -f$ và @eq:egr-frame để chứng minh rằng
$$ \langle \mathbf{N}_{uv} - \mathbf{N}_{vu}, \mathbf{x}_u \rangle = f_u - e_v + e\,\Gamma^1_{12} + f\,(\Gamma^2_{12} - \Gamma^1_{11}) - g\,\Gamma^2_{11} . $$
2. Tìm $\langle \mathbf{N}_{uv} - \mathbf{N}_{vu}, \mathbf{x}_v \rangle$ theo cùng cách.
3. Chứng minh rằng $\langle \mathbf{N}_{uv}, \mathbf{N} \rangle = \langle \mathbf{N}_{vu}, \mathbf{N} \rangle$ với mỗi bản đồ. Suy ra rằng $\mathbf{N}_{uv} = \mathbf{N}_{vu}$ tương đương với @eq:egr-codazzi.
:::

::: exercise exr:egr-gauss1827 {level=4 source=gauss1827}
Trong Mục 11 của cuốn Disquisitiones [@gauss1827], Gauss viết phần tử đường là $ds^2 = E\,dp^2 + 2F\,dp\,dq + G\,dq^2$ trong các tọa độ $p$, $q$. Ông tìm số đo độ cong $k$ từ
$$ \begin{aligned} 4(EG - F^2)^2\,k &= E\big( E_qG_q - 2F_pG_q + G_p^2 \big) + G\big( E_pG_p - 2E_pF_q + E_q^2 \big) \\ &\quad + F\big( E_pG_q - E_qG_p - 2E_qF_q + 4F_pF_q - 2F_pG_p \big) - 2(EG - F^2)\big( E_{qq} - 2F_{pq} + G_{pp} \big) , \end{aligned} $$
trong đó các chỉ số dưới là các đạo hàm riêng. Trong Mục 12 ông kết luận: nếu một mặt cong được trải lên một mặt bất kỳ khác, thì số đo độ cong tại mỗi điểm vẫn như cũ. Ông gọi đây là một egregium theorema.

1. Chứng minh rằng với $F = 0$ công thức này là công thức trong chứng minh của @thm:egr-orthogonal.
2. Với $p = u$ và $q = v$, khai triển hai định thức của @eq:egr-brioschi, và chứng minh rằng $4(EG - F^2)^2$ nhân với vế phải của @eq:egr-brioschi là vế phải của công thức Gauss.
3. Trong Mục 12 Gauss cũng ghi nhận rằng độ cong toàn phần của một hình trên mặt không đổi khi mặt được trải ra. Chứng minh điều này bằng @thm:egr-theorema-egregium.
:::

::: exercise exr:egr-brioschi1852 {level=4 source=brioschi1852}
Trong một bức thư gửi Tortolini được in năm 1852 [@brioschi1852], Brioschi viết rằng ông đã nghiên cứu các tính chất của định thức. Ông nhận thấy rằng định lý về tích của hai định thức cho biểu thức của Gauss cho tích nghịch đảo $1/(R_1R_2)$ của các bán kính cong chính. Ông bắt đầu từ
$$ \frac{1}{R_1R_2} = \frac{DD_1 - D'^2}{(EG - F^2)^2} , $$
trong đó $D$, $D'$ và $D_1$ là các định thức với các hàng $\mathbf{x}_{uu}$, $\mathbf{x}_{uv}$ và $\mathbf{x}_{vv}$, mỗi hàng theo sau bởi các hàng $\mathbf{x}_u$ và $\mathbf{x}_v$.

1. Chứng minh rằng $D = \sqrt{EG - F^2}\,e$, $D' = \sqrt{EG - F^2}\,f$ và $D_1 = \sqrt{EG - F^2}\,g$, và rằng điểm xuất phát của Brioschi là @eq:gcv-formulas cho $K$.
2. Áp dụng công thức của ông cho một đồ thị $(x, y, h(x, y))$, và nhận được @prop:gcv-graph cho $K$.
3. Chứng minh của @thm:egr-brioschi cần hiệu $\langle \mathbf{x}_{uu}, \mathbf{x}_{vv} \rangle - \lvert \mathbf{x}_{uv} \rvert^2$. Đặt $s = (u + v)/\sqrt2$ và $t = (u - v)/\sqrt2$. So sánh bản đồ $(s, t, 0)$ của mặt phẳng với bản đồ $(\cos s, \sin s, t)$ của một mặt trụ. Chứng minh rằng chúng có cùng $E$, $F$, $G$, rằng $\langle \mathbf{x}_{uu}, \mathbf{x}_{vv} \rangle$ khác nhau, còn hiệu ở trên thì không.
:::

::: exercise exr:egr-codazzi1868 {level=4 source=codazzi1868}
Trong phần thứ hai của tập công trình năm 1868 [@codazzi1868], Codazzi viết các điều kiện trên một mặt bằng các côsin chỉ phương của các đường tọa độ. Ở cuối, ông lấy các đường tọa độ trực giao. Ông nói rằng các phương trình của trường hợp này là những phương trình ông đã dùng cho câu hỏi về các mặt áp được lên nhau mà Viện Hàn lâm Paris đặt ra cho giải thưởng năm 1860 của mình. Ông thêm rằng Bonnet đã công bố chúng, với một chứng minh hình học, trong một ghi chú ngày 16 tháng 11 năm 1863.

1. Dùng @eq:egr-christoffel-orthogonal để viết @eq:egr-codazzi với $F = 0$ thành
$$ \begin{aligned} e_v - f_u &= \frac{E_v}{2}\Big( \frac{e}{E} + \frac{g}{G} \Big) - \frac{f}{2}\Big( \frac{E_u}{E} - \frac{G_u}{G} \Big) , \\ g_u - f_v &= \frac{G_u}{2}\Big( \frac{e}{E} + \frac{g}{G} \Big) - \frac{f}{2}\Big( \frac{G_v}{G} - \frac{E_v}{E} \Big) . \end{aligned} $$
2. Lấy $f = 0$, và nhận được hai phương trình của @ex:egr-codazzi-lines.
3. Cho một bản đồ có $F = f = 0$ và các độ cong chính hằng $k_1 = e/E$ và $k_2 = g/G$ với $k_1 \ne k_2$. Chứng minh rằng $E_v = G_u = 0$, và suy ra bằng @eq:egr-orthogonal rằng $k_1k_2 = 0$. Những mặt nào có các bản đồ như thế?
:::

::: exercise exr:egr-bonnet1867 {level=4 source=bonnet1867}
Phần thứ hai của tập công trình của Bonnet về các mặt có thể uốn lên một mặt cho trước ra đời năm 1867 [@bonnet1867]. Trong đó ông chứng minh rằng hai dạng cơ bản xác định một mặt sai khác vị trí của nó trong không gian khi chúng thỏa mãn các phương trình Gauss và Codazzi-Mainardi. Bài tập này tìm các mặt có dạng cơ bản thứ nhất của mặt phẳng và một dạng cơ bản thứ hai với $f = g = 0$.

1. Cho $E = G = 1$, $F = 0$, $f = g = 0$ và $e = e(u, v)$ trên một đĩa. Chứng minh rằng @eq:egr-gauss đúng, và rằng @eq:egr-codazzi đúng khi và chỉ khi $e$ chỉ phụ thuộc vào $u$.
2. Cho $e = c$ là một hằng số $c \ne 0$. Viết hệ @eq:egr-frame-system. Chứng minh rằng $\mathbf{x}_v$ là một vectơ đơn vị hằng, và rằng $\mathbf{x}_u$ thỏa mãn $\mathbf{x}_{uuu} = -c^2\mathbf{x}_u$. Suy ra rằng mặt là một mảnh của một mặt trụ bán kính $1/\lvert c \rvert$.
3. Cho $e = e(u)$. Chứng minh rằng mặt là mặt trụ $\boldsymbol{\gamma}(u) + v\mathbf{b}$ trên một đường cong phẳng $\boldsymbol{\gamma}$ có tốc độ đơn vị và độ cong $\lvert e(u) \rvert$, nằm trong một mặt phẳng trực giao với vectơ đơn vị $\mathbf{b}$. Với $e(u) = u$ đường cong là một đường clothoid, có độ cong tăng tỉ lệ với độ dài của nó.
:::

::: exercise exr:egr-brioschi-compute {level=2 compute=true}
Dùng `Metric`, `Induced`, `BrioschiK` và `Ellipsoid` của gói `examples/G3/surface`.

1. Với mêtric nửa mặt phẳng $E = G = 1/v^2$, $F = 0$, tìm sai số của `BrioschiK` tại $(0, v)$ với $v = 1$, $0.1$, $0.01$ với các bước $h = 10^{-3}$ và $10^{-4}$. Chứng minh rằng sai số vào khoảng $3(h/v)^2$, và rằng bước $h = 10^{-3}v$ cho cùng một sai số tại cả ba điểm. Vì sao sai số chỉ phụ thuộc vào $h/v$?
2. Cho $\mathbf{x}$ là `Ellipsoid(3, 2, 1)`, bản đồ $(3\cos v\cos u, 2\cos v\sin u, \sin v)$. Tại $(0.3, 0.5)$, tính `BrioschiK(Induced(x, h1), 0.3, 0.5, h2)` với $h_1 \in \{10^{-3}, 10^{-5}, 10^{-7}\}$ và $h_2 \in \{10^{-2}, 10^{-3}, 10^{-4}\}$, và so sánh với giá trị chính xác từ công thức của @exr:gcv-level-set. Cặp bước nào tốt nhất? Giải thích các sai số bằng sai số làm tròn $\varepsilon/h_1$ của mêtric và phép chia cho $h_2^2$.
:::

::: exercise exr:egr-lean {level=2 lean=true}
Chứng minh của @thm:egr-gauss-equation dùng hai đồng nhất thức của các hệ số Weingarten, và chứng minh của @thm:egr-orthogonal khai triển hai định thức với $F = 0$. Hãy hoàn thành các chứng minh. Viết $D = EG - F^2$ và dùng @thm:gmap-weingarten cho các hệ số $a_{ij}$. Các tactic `field_simp` và `ring` và bổ đề `Matrix.det_fin_three` sẽ giúp ích.

```lean
example (E F G e f g : ℝ) (hD : E * G - F ^ 2 ≠ 0) :
    e * ((f * F - g * E) / (E * G - F ^ 2)) - f * ((e * F - f * E) / (E * G - F ^ 2))
        = -E * ((e * g - f ^ 2) / (E * G - F ^ 2)) ∧
      e * ((g * F - f * G) / (E * G - F ^ 2)) - f * ((f * F - e * G) / (E * G - F ^ 2))
        = F * ((e * g - f ^ 2) / (E * G - F ^ 2)) := by
  sorry

example (E G Eu Ev Gu Gv Evv Guu : ℝ) :
    Matrix.det !![-Evv / 2 - Guu / 2, Eu / 2, -Ev / 2; -Gu / 2, E, 0; Gv / 2, 0, G]
        - Matrix.det !![0, Ev / 2, Gu / 2; Ev / 2, E, 0; Gu / 2, 0, G]
      = -(Evv + Guu) * E * G / 2 + (Eu * Gu * G + Ev * Gv * E + Ev ^ 2 * G + Gu ^ 2 * E) / 4 := by
  sorry
```
:::

::: lean exr:egr-lean
:::

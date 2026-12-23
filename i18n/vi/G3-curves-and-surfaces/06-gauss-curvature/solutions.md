---
title: Lời giải
source: content/G3-curves-and-surfaces/06-gauss-curvature/solutions.md
source_hash: "4878a902"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:gcv-definitions
1. $K = 3 \cdot (-1) = -3$ và $H = (3 - 1)/2 = 1$. Pháp tuyến ngược lại đổi dấu cả hai độ cong chính, nên vẫn có $K = -3$ và $H = -1$.
2. Theo @eq:gcv-principal-from-kh, $k_{1,2} = -2 \pm \sqrt{4 - 4} = -2$. Vậy $k_1 = k_2$, điểm này là một điểm rốn, và $W_{\mathbf{p}} = -2I$.
:::

::: answer chk:gcv-graphs
1. Gradient của $h$ bằng $\mathbf{0}$ tại gốc tọa độ, và ma trận Hesse của nó có các hàng $(2, 1)$ và $(1, 4)$. Theo @prop:gcv-graph, $K = 8 - 1 = 7$ và $H = (2 + 4)/2 = 3$. Vì $K > 0$ và $H > 0$, theo @thm:gcv-local-shape đồ thị nằm phía trên mặt phẳng tiếp xúc $z = 0$ của nó gần gốc tọa độ, về phía của pháp tuyến hướng lên.
2. Gradient $(\cos x\sin y, \ \sin x\cos y)$ bằng $\mathbf{0}$ tại cả hai điểm. Tại $(\pi/2, \pi/2)$ ma trận Hesse là $-I$, nên $K = 1$, và đồ thị có một đỉnh ở đó. Tại $(0, 0)$ nó có các hàng $(0, 1)$ và $(1, 0)$, nên $K = -1$, và đồ thị có một điểm yên ngựa ở đó.
:::

::: answer chk:gcv-revolution
1. Chỏm cầu có $\varphi(v) = \cos v$ với $v_0 \le v \le \pi/2$. Theo @eq:gcv-revolution-total độ cong toàn phần của nó là $-2\pi\big(-\sin(\pi/2) + \sin v_0\big) = 2\pi(1 - \sin v_0)$. Đây là diện tích của nó trong @ex:ffm-cap, vì $K = 1$.
2. Hàm $x \mapsto 0.5x/(1.2 + 0.5x)$ tăng, nên $K$ lớn nhất ở nơi $\sin s = 1$, tại $s = \pi/2$, trên đường tròn rộng nhất của chỗ phình. Tại đó $K = 0.5/1.7 \approx 0.294$.
:::

::: answer chk:gcv-area-ratio
1. Mặt cầu bán kính $2$ có $K = 1/4$. Theo @thm:gcv-area-ratio và @lem:gcv-normal-cross, ảnh Gauss có diện tích $\iint K\,dA = 0.1/4 = 0.025$.
2. Theo chứng minh của @prop:gcv-torus-total, độ cong toàn phần là $\int_0^{2\pi}\!\int_0^{\pi/2}\cos v\,dv\,du = 2\pi$. Pháp tuyến hướng ra ngoài tại $\mathbf{x}(u, v)$ là $(\cos v\cos u, \ \cos v\sin u, \ \sin v)$. Với $0 \le v \le \pi/2$ các điểm này lấp đầy nửa trên của $S^2$ đúng một lần, với diện tích $2\pi$.
:::

::: answer chk:gcv-compact
1. Các điểm xa nhất là $(\pm a, 0, 0)$, với $r = a$, và @thm:gcv-compact-elliptic cho $K \ge 1/a^2$. Công thức cho $K = a^2/(b^2c^2)$, và $a^2/(b^2c^2) \ge 1/a^2$ vì $a^4 > b^2c^2$.
2. Các điểm xa nhất là các điểm của xích đạo ngoài $v = 0$, với $r = A + R$. Tại đó @eq:gcv-torus cho $K = 1/(R(A + R))$, và giá trị này lớn hơn $1/(A + R)^2$ vì $R < A + R$.
:::

::: answer chk:gcv-parallel
1. Mặt trụ có $k_1 = -1/r$ và $k_2 = 0$, nên $K = 0$ và $H = -1/(2r)$. Theo @eq:gcv-parallel, $K^t = 0$ và $H^t = H/(1 - 2Ht) = -1/(2(r + t))$ với $t > -r$. Mặt song song là mặt trụ bán kính $r + t$ có cùng trục.
2. Với $\iint H\,dA = -4\pi r$ và $\iint K\,dA = 4\pi$, @eq:gcv-steiner-volume cho $V(t) = 4\pi r^2t + 4\pi rt^2 + \frac{4\pi}{3}t^3 = \frac{4\pi}{3}\big((r + t)^3 - r^3\big)$. Đây là thể tích của lớp vỏ với mọi $t > 0$, vì các đường pháp tuyến của mặt cầu không gặp nhau bên ngoài nó.
:::

::: answer chk:gcv-discrete
1. Bốn tam giác đều gặp nhau tại mỗi đỉnh, nên $D_i = 2\pi - 4\pi/3 = 2\pi/3$. Tổng trên sáu đỉnh là $4\pi$.
2. Sáu góc tại tâm bằng $\pi/3$, nên $D_i = 0$. Mọi góc của các tam giác bằng $\pi/3$, nên mỗi cạnh có trọng số $\frac12(\cot\frac\pi3 + \cot\frac\pi3) = 1/\sqrt3$. Khi đó $\mathbf{L}_i = \frac{1}{\sqrt3}\sum_j(\mathbf{x}_j - \mathbf{x}_i)$, và vectơ này bằng $\mathbf{0}$ vì sáu đỉnh ngoài của một lục giác đều có trung bình là tâm $\mathbf{x}_i$.
:::

## Bài tập

::: solution exr:gcv-ellipsoid-vertices
1. Viết $h = c\sqrt{1 - s}$ với $s = x^2/a^2 + y^2/b^2$. Tại gốc tọa độ $h_x = h_y = 0$, $h_{xx} = -c/a^2$, $h_{yy} = -c/b^2$ và $h_{xy} = 0$.
2. Pháp tuyến hướng lên là pháp tuyến hướng ra ngoài tại $(0, 0, c)$. Theo @prop:gcv-graph, $K = c^2/(a^2b^2)$ và $H = -\frac{c}{2}\big(\frac{1}{a^2} + \frac{1}{b^2}\big)$. Phép đối xứng $z \mapsto -z$ biến ellipsoid thành chính nó và biến pháp tuyến hướng ra ngoài thành pháp tuyến hướng ra ngoài, nên $(0, 0, -c)$ có cùng các giá trị. Cùng lập luận đó với các trục được hoán đổi, $(\pm a, 0, 0)$ có $K = a^2/(b^2c^2)$ và $H = -\frac{a}{2}\big(\frac{1}{b^2} + \frac{1}{c^2}\big)$, và $(0, \pm b, 0)$ có $K = b^2/(a^2c^2)$ và $H = -\frac{b}{2}\big(\frac{1}{a^2} + \frac{1}{c^2}\big)$.
:::

::: solution exr:gcv-hyperbolic-paraboloid
1. Ở đây $h_x = y$, $h_y = x$, $h_{xx} = h_{yy} = 0$ và $h_{xy} = 1$, và $w^2 = 1 + x^2 + y^2$. Theo @eq:gcv-graph, $K = -1/w^4$ và $H = -2xy/(2w^3) = -xy/w^3$.
2. $\lvert K \rvert = 1/(1 + x^2 + y^2)^2$ lớn nhất tại gốc tọa độ, nơi nó bằng $1$, và dần tới $0$ khi $x^2 + y^2 \to \infty$. Ở xa gốc tọa độ, mặt gần với các đường tiệm cận của nó.
:::

::: solution exr:gcv-cylinder-mean
1. $\mathbf{x}_u = (-r\sin u, r\cos u, 0)$ và $\mathbf{x}_v = (0, 0, 1)$, nên $E = r^2$, $F = 0$, $G = 1$, và pháp tuyến bản đồ $(\cos u, \sin u, 0)$ hướng ra ngoài. $\mathbf{x}_{uu} = (-r\cos u, -r\sin u, 0)$ và $\mathbf{x}_{uv} = \mathbf{x}_{vv} = \mathbf{0}$ cho $e = -r$, $f = g = 0$. Theo @eq:gcv-formulas, $K = 0$ và $H = -r/(2r^2) = -1/(2r)$.
2. Cho $D = \sqrt{a^2\sin^2 u + b^2\cos^2 u}$. Khi đó $\mathbf{x}_u \times \mathbf{x}_v = (b\cos u, a\sin u, 0)$ có độ dài $D$, $E = D^2$, $F = 0$, $G = 1$, và $e = \langle (-a\cos u, -b\sin u, 0), \mathbf{N} \rangle = -ab/D$, $f = g = 0$. Vậy $K = 0$ và $H = e/(2E) = -ab/(2D^3)$. Đường elip $(a\cos u, b\sin u)$ có độ cong $ab/D^3$, nên $H$ bằng trừ một nửa độ cong của thiết diện ngang, như với đường tròn.
:::

::: solution exr:gcv-catenoid-helicoid
1. $\mathbf{x}_u \times \mathbf{x}_v = \cosh v\,(\cos u, \sin u, -\sinh v)$, nên $\mathbf{N} = (\cos u, \sin u, -\sinh v)/\cosh v$. Với $\mathbf{x}_{uu} = (-\cosh v\cos u, -\cosh v\sin u, 0)$, $\mathbf{x}_{uv} = (-\sinh v\sin u, \sinh v\cos u, 0)$ và $\mathbf{x}_{vv} = (\cosh v\cos u, \cosh v\sin u, 0)$ ta được $e = -1$, $f = 0$, $g = 1$. Với $E = G = \cosh^2 v$ và $F = 0$, @eq:gcv-formulas cho $K = -1/\cosh^4 v$ và $H = (-\cosh^2 v + \cosh^2 v)/(2\cosh^4 v) = 0$.
2. $\mathbf{y}_u = (-w\sin u, w\cos u, 1)$ và $\mathbf{y}_w = (\cos u, \sin u, 0)$ cho $E = 1 + w^2$, $F = 0$, $G = 1$ và $\mathbf{y}_u \times \mathbf{y}_w = (-\sin u, \cos u, -w)$. Khi đó $e = 0$, $f = 1/\sqrt{1 + w^2}$ và $g = 0$. Vậy $K = -f^2/(EG) = -1/(1 + w^2)^2$ và $H = (eG - 2fF + gE)/(2EG) = 0$.
3. Tại $w = \sinh v$, $1 + w^2 = \cosh^2 v$, nên mặt đinh ốc có $K = -1/\cosh^4 v$ tại $\mathbf{y}(u, \sinh v)$, bằng giá trị của mặt dây xích tại $\mathbf{x}(u, v)$. Hai mặt đẳng cự địa phương theo @prop:ffm-helicoid-catenoid, nhưng mặt dây xích là một mặt tròn xoay còn mặt đinh ốc là một mặt kẻ. Chương 7 chứng minh rằng một phép đẳng cự địa phương bảo toàn $K$.
:::

::: solution exr:gcv-level-set
1. Trên $S$ gần $\mathbf{p}$, $F(x, y, h(x, y)) = c$. Đạo hàm theo $x$ là $F_x + F_zh_x = 0$, và $F_x = 0$ tại $\mathbf{p}$, nên $h_x = 0$; tương tự $h_y = 0$. Đạo hàm cấp hai theo $x$ là $F_{xx} + 2F_{xz}h_x + F_{zz}h_x^2 + F_zh_{xx} = 0$, nên $h_{xx} = -F_{xx}/F_z$ tại $\mathbf{p}$. Đạo hàm hỗn hợp và đạo hàm theo $y$ cũng tương tự.
2. Theo @prop:gcv-graph tại điểm tới hạn, $K = h_{xx}h_{yy} - h_{xy}^2 = (F_{xx}F_{yy} - F_{xy}^2)/F_z^2$. Vế phải của công thức bằng $F_z^2$ nhân với phần tử $(3, 3)$ của ma trận phụ hợp, tức là $F_{xx}F_{yy} - F_{xy}^2$, chia cho $F_z^4$. Vậy hai vế bằng nhau. Cho $G(\mathbf{y}) = F(Q\mathbf{y})$ với một phép quay $Q$. Khi đó $\nabla G = Q^{\mathsf T}\nabla F$ và $D^2G = Q^{\mathsf T}(D^2F)Q$, và $\operatorname{adj}(Q^{\mathsf T}D^2F\,Q) = Q^{\mathsf T}(\operatorname{adj}D^2F)\,Q$ vì $\operatorname{adj}Q = Q^{-1} = Q^{\mathsf T}$. Vậy tử số và $\lVert \nabla F \rVert$ không đổi, và $K$ là một tính chất của $S$. Vậy công thức đúng trong mọi hệ trục.
3. $\nabla F = 2(x/a^2, y/b^2, z/c^2)$ và $D^2F = \operatorname{diag}(2/a^2, 2/b^2, 2/c^2)$, với ma trận phụ hợp $4\operatorname{diag}(1/(b^2c^2), 1/(a^2c^2), 1/(a^2b^2))$. Tử số là $\frac{16}{a^2b^2c^2}\big(\frac{x^2}{a^2} + \frac{y^2}{b^2} + \frac{z^2}{c^2}\big) = \frac{16}{a^2b^2c^2}$ trên $S$, và mẫu số là $16\big(x^2/a^4 + y^2/b^4 + z^2/c^4\big)^2$.
:::

::: solution exr:gcv-torus-regions
1. $K = c/(R(A + Rc))$ với $c = \cos v$, và $\frac{d}{dc}\frac{c}{A + Rc} = \frac{A}{(A + Rc)^2} > 0$. Vậy $K$ lớn nhất tại $v = 0$, xích đạo ngoài, với $K = 1/(R(A + R))$, và nhỏ nhất tại $v = \pi$, xích đạo trong, với $K = -1/(R(A - R))$.
2. Theo @eq:gcv-torus, $H = 0$ khi $\cos v = -A/(2R)$. Phương trình này có nghiệm khi và chỉ khi $A/(2R) \le 1$. Khi đó các điểm là hai đường tròn $v = \pm\arccos(-A/(2R))$ trên nửa trong, và chúng là một đường tròn, xích đạo trong, khi $A = 2R$.
3. $\int_0^{2\pi}\!\int_0^{\pi/2}\cos v\,dv\,du = 2\pi$, theo chứng minh của @prop:gcv-torus-total.
:::

::: solution exr:gcv-revolution-flat
1. $K = 0$ nghĩa là $\varphi'' = 0$, nên $\varphi(v) = \alpha v + \beta$ với $\lvert\alpha\rvert \le 1$, và $\psi' = \pm\sqrt{1 - \alpha^2}$ là hằng. Nếu $\alpha = 0$, $\varphi$ là hằng và mặt là một mặt trụ. Nếu $\lvert\alpha\rvert = 1$, $\psi$ là hằng và mặt là một mảnh của một mặt phẳng $z = \psi$. Trong các trường hợp còn lại, đường cong sinh là một đoạn thẳng gặp trục dưới một góc trong $(0, \pi/2)$, và mặt là một mảnh của một mặt nón.
2. Với $\varphi'' = \psi'' = 0$, @eq:gcv-revolution cho $H = -\psi'/(2\varphi)$, và $\psi' \ne 0$ trên một mặt nón.
3. $\varphi' = \alpha$ tại cả hai đầu, nên $-2\pi(\alpha - \alpha) = 0$.
:::

::: solution exr:gcv-polyhedron-corners
1. Ba hình vuông gặp nhau tại một đỉnh của hình lập phương, nên $D = 2\pi - 3\pi/2 = \pi/2$. Ba tam giác đều gặp nhau tại một đỉnh của tứ diện, nên $D = 2\pi - \pi = \pi$.
2. Mỗi đỉnh của lăng trụ có một tam giác và hai hình vuông, nên $D = 2\pi - \pi/3 - \pi = 2\pi/3$.
3. $8 \cdot \pi/2 = 4 \cdot \pi = 6 \cdot 2\pi/3 = 4\pi$. Chương 10 chứng minh rằng tổng bằng $4\pi$ với mọi khối đa diện lồi.
:::

::: solution exr:gcv-area-ratio-proof
1. Cho ma trận $M^{-1}B$ của @eq:gmap-matrix có các cột $(a, c)$ và $(b, d)$, nên $W\mathbf{x}_u = a\mathbf{x}_u + c\mathbf{x}_v$ và $W\mathbf{x}_v = b\mathbf{x}_u + d\mathbf{x}_v$. Khi đó $\mathbf{N}_u \times \mathbf{N}_v = (a\mathbf{x}_u + c\mathbf{x}_v) \times (b\mathbf{x}_u + d\mathbf{x}_v) = (ad - bc)\,\mathbf{x}_u \times \mathbf{x}_v$, và $ad - bc = \det W = K$.
2. Pháp tuyến đơn vị của $S^2$ tại $\mathbf{N}$ là $\mathbf{N}$. Vậy theo phần 1, diện tích có dấu của $\mathbf{N}(R_n)$ là $\iint_{Q_n} \langle \mathbf{N}_u \times \mathbf{N}_v, \mathbf{N} \rangle\,du\,dv = \iint_{Q_n} K\sqrt{EG - F^2}\,du\,dv$, khi $\mathbf{N}$ là một đối một trên $R_n$. Tỉ số với $\iint_{Q_n}\sqrt{EG - F^2}\,du\,dv$ nằm giữa giá trị nhỏ nhất và lớn nhất của $K$ trên $R_n$, và cả hai dần tới $K(\mathbf{p})$ do tính liên tục.
3. $\lVert \mathbf{N}_u \times \mathbf{N}_v \rVert = \lvert K \rvert\sqrt{EG - F^2}$, nên thương nằm giữa $0$ và giá trị lớn nhất của $\lvert K \rvert$ trên $R_n$, giá trị này dần tới $\lvert K(\mathbf{p}) \rvert = 0$. Tích phân không nhỏ hơn diện tích của $\mathbf{N}(R_n)$, nên diện tích này chia cho $A(R_n)$ dần tới $0$.
:::

::: solution exr:gcv-local-shape-proof
1. $f_u = \langle \mathbf{x}_u, \mathbf{N}(\mathbf{p}) \rangle$ và $f_v = \langle \mathbf{x}_v, \mathbf{N}(\mathbf{p}) \rangle$ bằng $0$ tại $(u_0, v_0)$. Các đạo hàm cấp hai là $\langle \mathbf{x}_{uu}, \mathbf{N}(\mathbf{p}) \rangle$ và tương tự, tại $(u_0, v_0)$ chúng bằng $e$, $f$ và $g$.
2. $\det B = \det M \det(M^{-1}B) = (EG - F^2)\,K(\mathbf{p})$. Nếu $K(\mathbf{p}) > 0$, thì $eg > f^2 \ge 0$, nên $B$ xác định dấu, dương khi $e > 0$ và âm khi $e < 0$. Các trị riêng của $M^{-1}B$ là các trị riêng của $M^{-1/2}BM^{-1/2}$, ma trận này xác định dấu cùng dấu với $B$. Vậy $2H = k_1 + k_2$ có dấu của $e$.
3. Nếu $K(\mathbf{p}) > 0$ và $H(\mathbf{p}) > 0$, $f$ có một cực tiểu địa phương ngặt theo @thm:second-derivative-test-rn. Vậy gần $(u_0, v_0)$, $f > 0$ trừ tại $(u_0, v_0)$, và các điểm này nằm về phía của $P$ mà $\mathbf{N}(\mathbf{p})$ hướng tới. Bản đồ ánh xạ một lân cận của $(u_0, v_0)$ lên một lân cận của $\mathbf{p}$ trong $S$. Trường hợp $H(\mathbf{p}) < 0$ tương tự với một cực đại. Nếu $K(\mathbf{p}) < 0$, $\det B < 0$, nên $(u_0, v_0)$ là một điểm yên ngựa của $f$, và $f$ nhận cả hai dấu gần điểm đó.
:::

::: solution exr:gcv-total-at-least
1. Vi phân của $\mathbf{N}$ tại $\mathbf{p}$ là $-W_{\mathbf{p}}$, với định thức $K(\mathbf{p}) \ne 0$. Theo định lý hàm ngược trong các bản đồ, @thm:rsf-inverse-function, $\mathbf{N}$ là một vi phôi gần $\mathbf{p}$.
2. Theo phần 1, mỗi điểm của $\mathbf{N}(S)$ có một lân cận nằm trong $\mathbf{N}(S)$, nên $\mathbf{N}(S)$ mở. Nó là ảnh liên tục của một tập compact, nên nó compact và đóng. Vì $S^2$ liên thông và $\mathbf{N}(S)$ khác rỗng, $\mathbf{N}(S) = S^2$.
3. Mỗi điểm có một lân cận trên đó $\mathbf{N}$ là một đối một, và do tính compact, hữu hạn lân cận như vậy phủ $S$. Cắt $S$ dọc theo các đường cong thành các mảnh $R_1, \ldots, R_m$, mỗi mảnh nằm trong một trong các lân cận này. Theo @thm:change-of-variables và phần 1 của @exr:gcv-area-ratio-proof, $\iint_{R_k} K\,dA$ là diện tích của $\mathbf{N}(R_k)$. Các tập $\mathbf{N}(R_k)$ phủ $S^2$, nên tổng diện tích của chúng ít nhất là $4\pi$.
4. Theo @prop:gcv-graph, $K = 4/(1 + 4x^2 + 4y^2)^2 > 0$. Pháp tuyến $(-2x, -2y, 1)/w$ xác định $(x, y)$, nên $\mathbf{N}$ là một đối một, và ảnh của nó là nửa trên mở của $S^2$. Vậy độ cong toàn phần là $2\pi$. Ở đây phần 2 không đúng: paraboloid không compact, và ảnh Gauss của nó không đóng.
:::

::: solution exr:gcv-steiner-polyhedron
1. Mỗi điểm $\mathbf{q}$ của $P_t$ nằm ngoài $P$ có đúng một điểm gần nhất $\mathbf{q}'$ trong $P$, vì $P$ lồi. Nếu $\mathbf{q}'$ nằm bên trong một mặt, $\mathbf{q}$ nằm trong lăng trụ trên mặt này. Nếu $\mathbf{q}'$ nằm bên trong một cạnh, $\mathbf{q} - \mathbf{q}'$ trực giao với cạnh và nằm giữa các pháp tuyến của hai mặt, nên $\mathbf{q}$ nằm trong cái nêm. Nếu $\mathbf{q}'$ là một đỉnh, $\mathbf{q}$ nằm trong quả cầu bán kính $t$ tâm tại đỉnh đó, bên trong nón các hướng tạo góc tù hoặc góc vuông với mọi cạnh xuất phát từ đỉnh.
2. Các pháp tuyến của hai mặt tại $e$ tạo với nhau góc $\pi - \beta_e$. Cái nêm là phần của hình trụ bán kính $t$ và chiều dài $\ell_e$ nằm giữa chúng, với thể tích $\frac{\pi - \beta_e}{2\pi}\,\pi t^2\ell_e$.
3. Bỏ qua một tập có thể tích $0$, mỗi hướng $\mathbf{d}$ nằm trong nón của phần 1 của đúng một đỉnh. Đó là đỉnh mà tại đó hàm $\langle \mathbf{x}, \mathbf{d} \rangle$ trên $P$ đạt giá trị lớn nhất. Vậy các mảnh tại các đỉnh, khi được dời về cùng một tâm, lấp đầy một quả cầu bán kính $t$ với thể tích $\frac{4\pi}{3}t^3$. Tổng thể tích của $P$, các lăng trụ, các cái nêm và các mảnh tại các đỉnh là công thức cần tìm.
4. Hình lập phương đơn vị có $V = 1$, $A = 6$, và mười hai cạnh độ dài $1$ với $\beta_e = \pi/2$. Vậy $\operatorname{vol}(P_t) = 1 + 6t + 3\pi t^2 + \frac{4\pi}{3}t^3$. Trong @eq:gcv-steiner-volume hệ số $-\iint H\,dA$ của $t^2$ trở thành $\frac12\sum_e\ell_e(\pi - \beta_e)$: độ cong trung bình của một khối đa diện nằm trên các cạnh của nó. Độ cong toàn phần $4\pi$ nằm tại các đỉnh của nó, trong đó mỗi đỉnh có diện tích $D_i$ của mảnh mặt cầu đơn vị tương ứng.
:::

::: solution exr:gcv-gauss1827
1. Với $t = h_x$, $u = h_y$, $T = h_{xx}$, $U = h_{xy}$, $V = h_{yy}$, @eq:gcv-graph cho $K = (TV - U^2)/(1 + t^2 + u^2)^2$, chính là $k$ của Gauss.
2. Vị trí tương tự nghĩa là $\mathbf{N}$ bảo toàn hướng của một hình nhỏ, và vị trí ngược lại nghĩa là nó đảo ngược hướng. Theo @lem:gcv-normal-cross, $\mathbf{N}_u \times \mathbf{N}_v = K\,\mathbf{x}_u \times \mathbf{x}_v$, nên hướng được bảo toàn ở nơi $K > 0$ và bị đảo ngược ở nơi $K < 0$. Nếu thay $\mathbf{N}$ bằng $-\mathbf{N}$, hình ảnh chuyển thành hình xuyên tâm đối của nó, và $(-\mathbf{N})_u \times (-\mathbf{N})_v = \mathbf{N}_u \times \mathbf{N}_v$. Hướng của ảnh và hướng của mặt thay đổi cùng nhau, nên dấu không đổi.
3. Tại gốc tọa độ $t = u = U = 0$. Thiết diện bởi mặt phẳng $xz$ là đường cong $z = \frac12 Tx^2 + \cdots$, có độ cong $T$ tại $x = 0$ và bán kính $1/T$; mặt phẳng $yz$ cho $V$ và $1/V$. Vì $U = 0$ và $M = I$ tại đó, $B = \operatorname{diag}(T, V)$ là ma trận của $W$, nên $T$ và $V$ là các độ cong chính và $k = TV$.
:::

::: solution exr:gcv-steiner1840
1. Với $k_i = -1/r_i$, $(1 + h/r)(1 + h/r_1) = (1 - hk_1)(1 - hk_2) = 1 - 2Hh + Kh^2$, là thừa số của @eq:gcv-parallel-area ở khoảng cách $h$.
2. Hình lập phương có mười hai cạnh độ dài $1$ với góc ngoài $\pi/2$, nên $k = 6\pi$. Tám đỉnh của nó có các góc khối cực $4\pi/8 = \pi/2$, nên $e = 4\pi$, và $B = 6 + 6\pi h + 4\pi h^2$. Đây là đạo hàm của $1 + 6h + 3\pi h^2 + \frac{4\pi}{3}h^3$, thể tích của @exr:gcv-steiner-polyhedron.
3. $H = 0$ cho $A(S^h) = A(S) + h^2\iint K\,dA$ theo @eq:gcv-steiner-area, khi các mặt song song còn chính quy. Vì $K = -k_1^2 \le 0$, $A(S^h) \le A(S)$, nên $S$ có diện tích lớn nhất trong số các mặt song song của nó. Công thức chẵn theo $h$, nên diện tích tại $h$ và $-h$ bằng nhau.
:::

::: solution exr:gcv-meyer2003
1. Cho $O$ là tâm đường tròn ngoại tiếp, nằm bên trong tam giác vì không có góc nào tù. Ô Voronoi của $P$ là tứ giác có các đỉnh $P$, trung điểm của $PQ$, $O$ và trung điểm của $PR$. Góc $POQ$ bằng $2\angle R$, nên $O$ cách $PQ$ một khoảng $\frac12\lVert PQ \rVert\cot\angle R$, và tam giác gồm $P$, trung điểm và $O$ có diện tích $\frac18\lVert PQ \rVert^2\cot\angle R$. Các ô của ba đỉnh lấp đầy tam giác, và tổng diện tích của chúng là $\frac14(a^2\cot\alpha + b^2\cot\beta + c^2\cot\gamma)$. Theo định lý côsin, $\cot\alpha = (b^2 + c^2 - a^2)/(4\,\mathrm{area})$, và công thức Heron $16\,\mathrm{area}^2 = 2(a^2b^2 + b^2c^2 + c^2a^2) - a^4 - b^4 - c^4$ cho đẳng thức.
2. Với cạnh $s$ và $\cot\frac\pi3 = 1/\sqrt3$, ô có diện tích $\frac18 \cdot 2s^2/\sqrt3 = s^2/(4\sqrt3)$. Tam giác có diện tích $\sqrt3 s^2/4 = 3s^2/(4\sqrt3)$.
3. Năm tam giác gặp nhau tại một đỉnh, nên $D_i = 2\pi - 5\pi/3 = \pi/3 \approx 1.0472$. Cạnh bằng $4/\sqrt{10 + 2\sqrt5} \approx 1.05146$, nên một mặt có diện tích $0.47873$ và $A_i = 5 \cdot 0.47873/3 \approx 0.79788$. Khi đó $D_i/A_i \approx 1.3125$, lớn hơn $K = 1$ khoảng $31\%$, vì $20$ mặt phẳng có diện tích nhỏ hơn mặt cầu. Tổng bằng $12 \cdot \pi/3 = 4\pi$, đúng như với mặt cầu.
:::

::: solution exr:gcv-torus-mesh-compute
1. Bảng của @sec:gcv-discrete được tái tạo, với các sai số giảm khoảng $4$ lần khi $n$ tăng gấp đôi. Trên mỗi lưới, sai số lớn nhất của $K$ nằm trên xích đạo trong $v = \pi$, nơi $\lvert K \rvert$ lớn nhất.
2. Các đỉnh có bốn tam giác có sai số lớn nhất $0.521$ với $n = 32$, $64$ và $128$. Các đỉnh có tám tam giác có $0.28$, $0.265$ và $0.262$. Không sai số nào dần tới $0$.
3. Các sai số lớn nhất là $0.0171$, $0.00441$ và $0.00111$, giống như trên lưới đều. Các tổng $D_i + D_j$ và $A_i + A_j$ là các phần của độ cong toàn phần và của diện tích của một miền nhỏ. Lưới xen kẽ gán quá nhiều độ cong của miền cho một loại đỉnh và quá ít cho loại kia, nhưng không làm mất đi phần nào. Vậy độ cong rời rạc đúng khi lấy trung bình và sai tại từng đỉnh, và tổng trên mặt xuyến vẫn bằng $0$ trên mọi lưới.
:::

::: solution exr:gcv-lean
Khai triển định thức của ma trận $2 \times 2$ với các phần tử $1 - ta$, $-tb$, $-tc$, $1 - td$ và so sánh với $1 - t(a + d) + t^2(ad - bc)$. Với phần thứ hai, $(H + s)(H - s) = H^2 - s^2$ và $s^2 = H^2 - K$ theo `Real.sq_sqrt`, vì $H^2 - K \ge 0$.

```lean
example (a b c d t H K : ℝ) (hK : K ≤ H ^ 2) :
    Matrix.det (1 - t • !![a, b; c, d])
        = 1 - t * Matrix.trace !![a, b; c, d] + t ^ 2 * Matrix.det !![a, b; c, d] ∧
      (H + Real.sqrt (H ^ 2 - K)) * (H - Real.sqrt (H ^ 2 - K)) = K := by
  constructor
  · rw [Matrix.det_fin_two, Matrix.trace_fin_two, Matrix.det_fin_two_of]
    simp
    ring
  · have h := Real.sq_sqrt (sub_nonneg.mpr hK)
    linear_combination (-1 : ℝ) * h
```
:::

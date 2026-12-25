---
title: "Nghiệm ổn định và giả thuyết De Giorgi"
source: content/N11-elliptic-equations/08-eigenvalue-problems/08-eei-stable.md
source_hash: "83aec7e4"
translator: agent
reviewed_by: ""
---

## Đạo hàm cấp hai của năng lượng

Hai kim loại, hoặc hai pha của một hợp kim, gặp nhau trong một lớp mỏng. Một mô hình dùng một hàm $u$ có giá trị gần $1$ trong một pha và gần $-1$ trong pha kia, và năng lượng
$$ E(u) = \int \Big( \frac12 |\nabla u|^2 + \frac14 (1 - u^2)^2 \Big) \, dx . $$ {#eq:eei-allen-cahn-energy}
Số hạng thứ nhất lớn khi lớp chuyển tiếp dốc, và số hạng thứ hai lớn khi các giá trị nằm giữa hai pha. Một điểm tới hạn thỏa mãn **phương trình Allen-Cahn** [@allencahn1979]
$$ -\Delta u = u - u^3 . $$ {#eq:eei-allen-cahn}
Trong tự nhiên, ta thấy những điểm tới hạn mà một nhiễu nhỏ không phá hủy được. Vì vậy ta xét đạo hàm cấp hai.

Cho $f$ thuộc lớp $C^1$ trên $\mathbb{R}$, và cho $U \subset \mathbb{R}^n$ là một tập mở, bị chặn hoặc không. Với một nghiệm của $-\Delta u = f(u)$ và một nhiễu $\xi$ có giá compact, năng lượng của $u + s\xi$ có đạo hàm cấp hai $\int ( |\nabla \xi|^2 - f'(u) \xi^2 )$ tại $s = 0$.

::: definition def:eei-stable (Nghiệm ổn định)
Một nghiệm $u$ của $-\Delta u = f(u)$ trong $U$ thuộc lớp $C^2$ là một **nghiệm ổn định** nếu
$$ \int_U |\nabla \xi|^2 \, dx \ge \int_U f'(u) \, \xi^2 \, dx \qquad \text{với mọi } \xi \in C_c^\infty(U) . $$ {#eq:eei-stable}
:::

Nếu $U$ bị chặn và $f'(u)$ bị chặn, thì @eq:eei-stable nói rằng trị riêng đầu tiên của $-\Delta - f'(u)$ trong $U$ là $\ge 0$, theo @eq:eei-minmax. Trị riêng đầu tiên gắn liền với các hàm dương, và đây là tiêu chuẩn mà ta dùng.

::: proposition prop:eei-positive-stable (Một hàm dương chứng minh tính ổn định)
Cho $u$ thuộc lớp $C^2$ trên $U$ với $-\Delta u = f(u)$. Nếu có một hàm $v > 0$ thuộc lớp $C^2$ trên $U$ với $-\Delta v \ge f'(u) v$, thì $u$ ổn định.
:::

::: proof
Cho $\xi \in C_c^\infty(U)$. Nhân bất đẳng thức với $\xi^2 / v \ge 0$ và lấy tích phân từng phần:
$$ \int_U f'(u) \, \xi^2 \, dx \le \int_U \nabla v \cdot \nabla \frac{\xi^2}{v} \, dx = \int_U \Big( 2 \xi \nabla \xi \cdot \frac{\nabla v}{v} - \xi^2 \frac{|\nabla v|^2}{v^2} \Big) \, dx \le \int_U |\nabla \xi|^2 \, dx , $$
vì $2 a \cdot b - |b|^2 \le |a|^2$ với $a = \nabla \xi$ và $b = \xi \nabla v / v$.
:::

Cho $f$ thuộc lớp $C^\infty$, và cho $u$ là một nghiệm trong $\mathbb{R}^n$ tăng theo một hướng, $\partial_n u > 0$. Theo @prop:esc-semilinear, $u$ thuộc lớp $C^\infty$, nên ta có thể lấy đạo hàm của phương trình: $v = \partial_n u$ thỏa mãn $-\Delta v = f'(u) v$. Vậy $u$ ổn định.

::: example ex:eei-log (Tính ổn định phụ thuộc vào số chiều)
Với $n \ge 3$, hàm $v = |x|^{-(n-2)/2}$ thỏa mãn $-\Delta v = \frac{(n-2)^2}{4} \, |x|^{-2} v$ trong $\mathbb{R}^n \setminus \{0\}$. Phép tính trong chứng minh trên cho ta
$$ \int |\nabla \xi|^2 \, dx \ge \frac{(n-2)^2}{4} \int \frac{\xi^2}{|x|^2} \, dx \qquad \text{với mọi } \xi \in C_c^\infty(\mathbb{R}^n \setminus \{0\}) . $$ {#eq:eei-hardy}
Đây là bất đẳng thức Hardy. Hằng số này là tốt nhất: với $\xi = |x|^{-(n-2)/2} \, \psi(\log |x|)$, thương của hai tích phân là $\frac{(n-2)^2}{4} + \int \psi'^2 / \int \psi^2$, và phân số cuối có thể nhỏ tùy ý.

Bây giờ lấy $u = -2 \log |x|$. Hàm này thỏa mãn $-\Delta u = \frac{2(n-2)}{|x|^2} = f(u)$ với $f(s) = 2(n-2) e^s$, và $f'(u) = f(u)$. Vậy $u$ ổn định khi và chỉ khi $2(n-2) \le \frac{(n-2)^2}{4}$, tức là $n \ge 10$. Nghiệm không bị chặn này ổn định, nhưng chỉ khi số chiều lớn.
:::

Ví dụ này cho ta giới hạn của những gì có thể đúng. Cho $U$ bị chặn với biên trơn, và cho $f \ge 0$ tăng và lồi với $f(s)/s \to \infty$. Cabré, Figalli, Ros-Oton và Serra chứng minh năm 2020 rằng nếu $n \le 9$, các nghiệm ổn định thuộc lớp $C^2$ trên $\bar U$ với $u = 0$ trên $\partial U$ có một cận chỉ phụ thuộc vào $U$ và $f$ [@cabre2020]. Ta không chứng minh điều này.

## Một biến là đủ

::: example ex:eei-layer (Biên dạng)
Ta tìm một nghiệm của @eq:eei-allen-cahn chỉ phụ thuộc vào $y$ và đi từ $-1$ tới $1$. Ta có $-g'' = g - g^3$. Nhân với $g'$ và lấy tích phân: $\frac12 g'^2 = \frac14 (1 - g^2)^2$, trong đó hằng số là $0$, vì $g' \to 0$ và $g^2 \to 1$ ở vô cực. Vậy $g' = \frac{1}{\sqrt2} (1 - g^2)$ và
$$ g(y) = \tanh \frac{y - y_0}{\sqrt2} . $$ {#eq:eei-profile}
Năng lượng của nó trên mỗi đơn vị diện tích là $\int_{-\infty}^\infty g'^2 \, dy = \int_{-1}^1 \frac{1 - g^2}{\sqrt2} \, dg = \frac{2 \sqrt2}{3} = 0.9428$. Số này là sức căng bề mặt của lớp chuyển tiếp.
:::

Năm 1978, De Giorgi hỏi [@degiorgi1979]: cho $u$ là một nghiệm bị chặn của @eq:eei-allen-cahn trong toàn bộ $\mathbb{R}^n$ với $\partial_n u > 0$. Các tập mức của $u$ có phải là siêu phẳng không, ít nhất là với $n \le 8$? Khi đó $u$ là biên dạng @eq:eei-profile theo một hướng nào đó. Ta chứng minh điều này trong mặt phẳng. Công cụ là một định lý kiểu Liouville cho một phương trình chứa một trọng số; về trọng số này ta hầu như không biết gì.

::: lemma lem:eei-liouville (Một định lý Liouville có trọng số)
Cho $\varphi > 0$ thuộc lớp $C^1$ và $\sigma$ thuộc lớp $C^2$ trên $\mathbb{R}^n$, với $\operatorname{div}(\varphi^2 \nabla \sigma) = 0$. Giả sử có một hằng số $C$ với
$$ \int_{B_R} \varphi^2 \sigma^2 \, dx \le C R^2 \qquad \text{với mọi } R \ge 1 . $$ {#eq:eei-growth}
Khi đó $\sigma$ là hằng số.
:::

::: proof
Lấy $\eta$ là một hàm Lipschitz với $\eta = 1$ trên $B_R$, $\eta = 0$ ngoài $B_{2R}$ và $|\nabla \eta| \le \frac1R$. Nhân phương trình với $\eta^2 \sigma$ và lấy tích phân từng phần:
$$ I = \int \eta^2 \varphi^2 |\nabla \sigma|^2 \, dx = -2 \int \eta \, \varphi^2 \sigma \, \nabla \eta \cdot \nabla \sigma \, dx \le 2 \Big( \int_{B_{2R} \setminus B_R} \eta^2 \varphi^2 |\nabla \sigma|^2 \, dx \Big)^{1/2} \Big( \int \varphi^2 \sigma^2 |\nabla \eta|^2 \, dx \Big)^{1/2} . $$
Theo @eq:eei-growth, thừa số cuối không vượt quá $2 \sqrt C$. Thừa số còn lại không vượt quá $I^{1/2}$, nên $I \le 16 C$ với mọi $R$. Do đó $\int_{\mathbb{R}^n} \varphi^2 |\nabla \sigma|^2 \, dx$ hữu hạn. Khi đó phần của tích phân này trên $B_{2R} \setminus B_R$ tiến tới $0$ khi $R \to \infty$, và bất đẳng thức cho ta $I \to 0$. Vậy $\nabla \sigma = 0$.
:::

Trong mặt phẳng, điều này giải quyết trọn vẹn câu hỏi. Mọi nghiệm bị chặn tăng theo một hướng đều có biên dạng của @fig:eei-profile.

::: theorem thm:eei-de-giorgi-plane (Giả thuyết De Giorgi trong mặt phẳng)
Cho $u$ là một nghiệm bị chặn của $-\Delta u = u - u^3$ trong $\mathbb{R}^2$ thuộc lớp $C^2$ với $\partial_y u > 0$. Khi đó có một vectơ đơn vị $e$ với $e_2 > 0$ và một số $s_0$ sao cho
$$ u(z) = \tanh \frac{z \cdot e - s_0}{\sqrt2} \qquad \text{với mọi } z \in \mathbb{R}^2 . $$
:::

::: proof
Theo @prop:esc-semilinear, $u$ thuộc lớp $C^\infty$. Theo @prop:emx-bernstein với $R = 1$ trong mỗi hình cầu có bán kính $1$, gradient của $u$ bị chặn trong mặt phẳng.

*Một hướng.* Đặt $\varphi = u_y > 0$ và $\sigma = u_x / u_y$. Cả $u_x$ và $u_y$ đều thỏa mãn phương trình tuyến tính $-\Delta w = f'(u) w$. Vậy
$$ \operatorname{div}(\varphi^2 \nabla \sigma) = \operatorname{div}(u_y \nabla u_x - u_x \nabla u_y) = u_y \Delta u_x - u_x \Delta u_y = 0 . $$
Vì $\varphi \sigma = u_x$ bị chặn nên $\int_{B_R} \varphi^2 \sigma^2 \le C R^2$. Đây là chỗ ta dùng số chiều $2$. Theo @lem:eei-liouville, $\sigma$ là một hằng số $\kappa$. Vậy $\nabla u = u_y \, (\kappa, 1)$, và $u$ là hằng số trên các đường thẳng trực giao với $e = (\kappa, 1) / \sqrt{1 + \kappa^2}$. Do đó $u(z) = g(z \cdot e)$ với một hàm một biến $g$, $g' > 0$, và $-g'' = g - g^3$.

*Biên dạng.* Hàm $g$ bị chặn và tăng, nên nó có các giới hạn $g_- < g_+$ tại $-\infty$ và $\infty$. Hàm $\frac12 g'^2 - \frac14 (1 - g^2)^2$ có đạo hàm $g' (g'' + g - g^3) = 0$, nên nó là một hằng số $h$. Vì $g$ bị chặn, có các điểm $s_j \to \infty$ với $g'(s_j) \to 0$, và tại $-\infty$ cũng vậy. Vậy $h = -\frac14 (1 - g_\pm^2)^2$. Ngoài ra $g''$ hội tụ tới $g_\pm^3 - g_\pm$, và giới hạn này bằng $0$, vì nếu không thì $g'$ sẽ không bị chặn. Vậy $g_\pm \in \{ -1, 0, 1 \}$. Giá trị $0$ cho ta $h = -\frac14$, và các giá trị $\pm 1$ cho ta $h = 0$. Do đó $g_- = -1$, $g_+ = 1$ và $h = 0$, và @ex:eei-layer cho ta $g$.
:::

::: figure fig:eei-profile {fig=n11-eei-profile width=0.95}
(a) Biên dạng $\tanh(s / \sqrt2)$, nét liền, và mật độ năng lượng của nó, nét đứt, với tích phân $0.9428$. (b) Các đường mức của $u(x, y) = \tanh \frac{x + 2y}{\sqrt{10}}$ ứng với các giá trị $-0.9$, $-0.5$, $0$, $0.5$ và $0.9$. Chúng là các đường thẳng song song, trực giao với vectơ $e$.
:::

Nửa đầu của chứng minh đúng với mọi $f$ thuộc lớp $C^\infty$. Với $n = 3$, tích phân trong @eq:eei-growth có thể tăng như $R^3$, và ta cần một cận tốt hơn cho năng lượng trong các hình cầu (@exr:eei-three-dimensions).

Tình hình hiện nay như sau. Ghoussoub và Gui chứng minh trường hợp $n = 2$ năm 1998 [@ghoussoubgui1998], và Ambrosio và Cabré chứng minh trường hợp $n = 3$ năm 2000 [@ambrosiocabre2000]. Với $4 \le n \le 8$, năm 2009 Savin chứng minh giả thuyết với điều kiện bổ sung $u \to \pm 1$ khi $x_n \to \pm \infty$ [@savin2009]. Với $n \ge 9$, giả thuyết sai: del Pino, Kowalczyk và Wei dựng một phản ví dụ năm 2011 [@delpino2011]. Số $8$ đến từ lý thuyết mặt cực tiểu: trên các thang lớn, các tập mức của $u$ trông giống những mặt như vậy.

::: check chk:eei-stable
1. Nghiệm hằng $u = 0$ của @eq:eei-allen-cahn trong $\mathbb{R}^n$ có ổn định không? Còn $u = 1$?
2. Trên $(0, l)$, xét $u = 0$ như một nghiệm của @eq:eei-allen-cahn với giá trị biên bằng không. Nó ổn định với những $l$ nào?
3. Dùng @prop:eei-positive-stable, hãy chứng tỏ rằng biên dạng @eq:eei-profile ổn định.
4. Chứng minh của @thm:eei-de-giorgi-plane dùng $\partial_y u > 0$ ở đâu?
:::

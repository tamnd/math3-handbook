---
title: "Lời giải"
source: content/C8-classical-mechanics/06-rigid-bodies/solutions.md
source_hash: "b570c08d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rigb-opening
1. Vị trí là hướng của thanh, một vectơ đơn vị. Vậy $Q = S^2$. Một phép quay của thanh quanh chính nó không dời điểm nào.
2. Ma trận $R$ là $R(\mathbf{e}_3, \pi/2)$. Điểm này có các thành phần trong không gian $R\mathbf{b} = \mathbf{e}_2 + 2\mathbf{e}_3 = (0, 1, 2)$. Các thành phần trong vật của $\mathbf{e}_1$ là $R^{\mathsf T}\mathbf{e}_1 = -\mathbf{e}_2$.
3. $R\mathbf{e}_3 = \mathbf{e}_3$, nên $\theta = 0$. Khi đó $R = R(\mathbf{e}_3, \varphi + \psi)$, và mọi cặp có $\varphi + \psi = \pi/2$ modulo $2\pi$ cho $R$. Phép quay này nằm trên đường tròn $C_+$.
:::

::: answer chk:rigb-angular-velocity
1. Đặt $P = R(\mathbf{e}_3, t)$ và $S = R(\mathbf{e}_1, t)$. Khi đó $R'R^{\mathsf T} = \hat{\mathbf{e}}_3 + P\hat{\mathbf{e}}_1P^{\mathsf T}$, nên $\boldsymbol{\Omega}_s = \mathbf{e}_3 + P\mathbf{e}_1 = (\cos t, \sin t, 1)$. Trong vật $\boldsymbol{\Omega} = S^{\mathsf T}\mathbf{e}_3 + \mathbf{e}_1 = (1, \sin t, \cos t)$. Tại $t = 0$ cả hai là $(1, 0, 1)$. Tại $t = \pi/2$ chúng là $\boldsymbol{\Omega}_s = (0, 1, 1)$ và $\boldsymbol{\Omega} = (1, 1, 0)$.
2. $(BR)^{\mathsf T}(BR)' = R^{\mathsf T}R'$, nên $\boldsymbol{\Omega}$ không thay đổi. $\boldsymbol{\Omega}_s$ trở thành $BR\boldsymbol{\Omega} = B\boldsymbol{\Omega}_s$.
3. Với $\theta' = 0$ và $\psi' = 0$, @eq:rigb-euler-omega cho $\varphi'(\sin\theta\sin\psi, \sin\theta\cos\psi, \cos\theta)$ với $\psi$ không đổi. Nếu $\varphi' \ne 0$, thì thành phần thứ nhất bằng không với mọi $t$ khi và chỉ khi $\sin\theta\sin\psi = 0$, thành phần thứ hai khi $\sin\theta\cos\psi = 0$, và thành phần thứ ba khi $\theta = \pi/2$. Nói chung không thành phần nào bằng không.
:::

::: answer chk:rigb-inertia
1. Cho các đỉnh là $(\pm d, \pm d, 0)$ và mỗi khối lượng là $m$. Khi đó $\sum m b_1^2 = \sum mb_2^2 = 4md^2$ và $\sum mb_1b_2 = 0$. Vậy $I_1 = I_2 = 4md^2$ và $I_3 = 8md^2$. Một phép quay của hình vuông trong mặt phẳng của nó không làm thay đổi $\mathbb{I}$ hay kết quả, vì $\mathbb{I}$ là một bội của ma trận đơn vị trên mặt phẳng này.
2. Với những vật có khối lượng nằm trên một đường thẳng qua $\mathbf{0}$. Điều này bao gồm cả một điểm duy nhất.
3. Đối với trục qua khối tâm nó là $5 - 2 \cdot 1^2 = 3$. Ở khoảng cách $2$ nó là $3 + 2 \cdot 2^2 = 11$.
:::

::: answer chk:rigb-euler
1. Mọi vế phải bằng $0$, nên $\boldsymbol{\Omega}$ không đổi. Theo @prop:rigb-stationary vật quay đều quanh một trục cố định, và mọi trục đều có thể.
2. $\Omega_1\Omega_1' = -\Omega_1\Omega_2\Omega_3 < 0$, $2\Omega_2\Omega_2' = 2\Omega_1\Omega_2\Omega_3 > 0$ và $3\Omega_3\Omega_3' = -\Omega_1\Omega_2\Omega_3 < 0$. Vậy chỉ $\lvert\Omega_2\rvert$ tăng.
3. Vật. Vectơ $\boldsymbol{\Omega}_s = R\boldsymbol{\Omega}$ gần như không đổi, và $\boldsymbol{\Omega}$ có dấu ngược lại. Vậy $R\mathbf{e}_2$ đã quay từ gần hướng của $\mathbf{M}_s$ đến gần hướng ngược lại.
:::

::: answer chk:rigb-euler-poinsot
1. Theo @eq:rigb-box các mômen tỉ lệ với $13$, $10$ và $5$ đối với các trục dọc theo các cạnh $1$, $2$ và $3$. Mômen ở giữa ứng với cạnh $2$.
2. Phương trình là $\frac12M_1^2 = \frac16M_3^2$, nên $M_3 = \pm\sqrt3M_1$. Các mặt phẳng tạo các góc $\pm60°$ với trục thứ nhất, và góc giữa chúng là $60°$.
3. Điểm tiếp xúc là $\pm$ đầu của một trục chính của $\mathcal{E}$. Nó cố định trong vật và trong không gian, và ellipsoid quay quanh đường thẳng qua điểm này và tâm.
:::

::: answer chk:rigb-quadrature
1. $2E = 6$ và $\lvert\mathbf{M}\rvert^2 = 14$. Vậy $A^2 = (18 - 14)/2 = 2$ và $B^2 = (14 - 6)/2 = 4$. Vì $A < B$, $\Omega_2$ quay lại tại $\pm\sqrt2$, nơi $\Omega_1 = 0$, và $\Omega_3$ không bao giờ triệt tiêu.
2. Bây giờ $2E = 2 + 3\varepsilon^2$ và $\lvert\mathbf{M}\rvert^2 = 4 + 9\varepsilon^2$, nên $A^2 = 1$ và $B^2 = 1 + 3\varepsilon^2$. Vậy $B$ lớn hơn, $\Omega_3$ giữ dấu của nó, và đường polhode đi quanh trục thứ ba.
3. Không ổn định nghĩa là: một khoảng cách cố định nào đó đến trục được đạt tới bởi các nghiệm xuất phát gần trục bao nhiêu tùy ý. Nó không nói gì về thời gian. Thời gian tăng như $\ln(1/\varepsilon)$, và tại $\varepsilon = 0$ vật không bao giờ rời đi.
:::

::: answer chk:rigb-top
1. Bây giờ $M_z = -3\cos60° = -\frac32$, và $\varphi' = (M_z - M_3\cos\theta)/\sin^2\theta = -3(\frac12 - \cos\theta)/\sin^2\theta$. Với $\theta > 60°$ giá trị này âm. Vậy chương động là như cũ, và tiến động có hướng ngược lại.
2. Không. Ở đây $\varphi' = 0$ và $I_1\theta'' = mgl > 0$ lúc xuất phát, nên trục hạ xuống lúc đầu. Để trục giữ nằm ngang thì cần $M_3\varphi' = mgl$.
3. Theo thừa số $1$. Mọi mômen và $m$ tăng gấp đôi, nên cả hai vế của $I_3^2\Omega_3^2 = 4I_1mgl$ tăng theo thừa số $4$.
:::

::: answer chk:rigb-computing
1. $R' = R\hat{\boldsymbol{\Omega}}$ có $\hat{\boldsymbol{\Omega}}$ ở bên phải, vì $\boldsymbol{\Omega}$ chứa các thành phần trong vật. Với các thành phần trong không gian, thừa số $e^{h\hat{\boldsymbol{\Omega}}_s}$ sẽ đứng bên trái.
2. $r = \pi$ cho $q_{k+1} = \cos\frac\pi2 + \sin\frac\pi2\,\mathbf{e}_3 = \mathbf{e}_3$. Theo @thm:lgp-su2-so3 đây là $R(\mathbf{e}_3, \pi)$, một phép quay nửa vòng.
3. Không. Hai phép kiểm tra nói rằng $\boldsymbol{\Omega}(100)$ ở gần đúng đường polhode. Điểm này vẫn có thể đi trước hoặc đi sau trên đường cong.
:::

## Lời giải

::: solution exr:rigb-rod
Tính từ đầu thanh, $\int b_3^2 = \frac ml\int_0^lz^2\,dz = \frac13ml^2$. Vậy $I_1 = I_2 = \frac13ml^2$ và $I_3 = 0$. Đối với tâm $I_1 = \frac{1}{12}ml^2$. Khối tâm cách đầu thanh một khoảng $l/2$, và @prop:rigb-parallel-axis thêm $m(l/2)^2 = \frac14ml^2$ vào $I_1$ và $I_2$. Nó không thêm gì vào $I_3$, vì $\mathbf{a}$ song song với $\mathbf{e}_3$. Tổng $\frac{1}{12} + \frac14 = \frac13$ là khớp.
:::

::: solution exr:rigb-cube
Đối với tâm $\mathbb{I}_c = \frac16ma^2I$. Nhìn từ đỉnh, khối tâm ở $\mathbf{a} = \frac a2(1, 1, 1)$, nên $\lvert\mathbf{a}\rvert^2 = \frac34a^2$ và $\mathbf{a}\mathbf{a}^{\mathsf T} = \frac14a^2J$ với ma trận $J$ gồm toàn số một. Theo @eq:rigb-parallel-axis
$$ \mathbb{I} = ma^2\Bigl(\bigl(\tfrac16 + \tfrac34\bigr)I - \tfrac14J\Bigr) = ma^2\begin{pmatrix} \frac23 & -\frac14 & -\frac14 \\ -\frac14 & \frac23 & -\frac14 \\ -\frac14 & -\frac14 & \frac23 \end{pmatrix} . $$
Ma trận $J$ có trị riêng $3$ trên đường chéo $(1, 1, 1)$ và $0$ trên mặt phẳng trực giao với nó. Vậy đường chéo là một trục chính với mômen $ma^2(\frac{11}{12} - \frac34) = \frac16ma^2$, và hai mômen còn lại là $\frac{11}{12}ma^2$. Đường chéo đi qua khối tâm, nên mômen của nó là mômen của @ex:rigb-rod-box-cube.
:::

::: solution exr:rigb-disk
Mật độ là $m/(\pi r^2)$. Vậy $I_3 = \frac{m}{\pi r^2}\int_0^r2\pi t \cdot t^2\,dt = \frac12mr^2$. Do tính đối xứng $I_1 = I_2$, và $I_1 + I_2 = I_3$ theo @prop:rigb-triangle. Vậy $I_1 = I_2 = \frac14mr^2$.

Điểm của vành cách tâm một khoảng $r$, và vectơ $\mathbf{a}$ nằm dọc theo đường kính. Trục vuông góc nhận $\frac12mr^2 + mr^2 = \frac32mr^2$. Tiếp tuyến cách đường kính song song một khoảng $r$, nên mômen của nó là $\frac14mr^2 + mr^2 = \frac54mr^2$. Đường kính đi qua tâm, và mômen của nó vẫn là $\frac14mr^2$. Quy tắc tổng cho một vật phẳng lại đúng: $\frac54 + \frac14 = \frac32$.
:::

::: solution exr:rigb-wobble
Đĩa là phẳng, nên $I_3 = I_1 + I_2 = 2I_1$. Trục đi quanh $\mathbf{M}_s$ với tốc độ $\lvert\mathbf{M}\rvert/I_1$. Với một sai số nhỏ $\lvert\mathbf{M}\rvert \approx I_3\Omega_3$, nên tốc độ vào khoảng $I_3\Omega_3/I_1 = 2\Omega_3$. Sự lắc trong không gian nhanh gấp khoảng hai lần sự quay. Tốc độ chính xác là $\sqrt{4\Omega_3^2 + \Omega_1^2 + \Omega_2^2}$, vì $M_1 = I_1\Omega_1$ và $M_2 = I_1\Omega_2$.
:::

::: solution exr:rigb-konig
$\mathbf{x}_i' = \mathbf{y}' + R(\boldsymbol{\Omega} \times \mathbf{b}_i)$. Trong $\frac12\sum_im_i\lvert\mathbf{x}_i'\rvert^2$ số hạng hỗn hợp là $\mathbf{y}' \cdot R(\boldsymbol{\Omega} \times \sum_im_i\mathbf{b}_i) = 0$. Hai bình phương cho $\frac12m\lvert\mathbf{y}'\rvert^2$ và $\frac12\mathbb{I}\boldsymbol{\Omega} \cdot \boldsymbol{\Omega}$. Thế năng là $\sum_im_ig\,(\mathbf{x}_i)_3 = mg\,y_3 + g\,(R\sum_im_i\mathbf{b}_i)_3 = mg\,y_3$.

Không gian cấu hình là $\mathbb{R}^3 \times SO(3)$, và $L$ là tổng của một hàm của $(\mathbf{y}, \mathbf{y}')$ và một hàm của $(R, R')$. Vậy các phương trình Lagrange tách ra. Khối tâm rơi như một điểm rơi, và $R$ chuyển động như một vật tự do với điểm cố định ở khối tâm. Ở đây không khí được bỏ qua.
:::

::: solution exr:rigb-angular-velocity
Lấy đạo hàm $R^{\mathsf T}R = I$. Điều này cho $R'^{\mathsf T}R + R^{\mathsf T}R' = 0$, tức là $(R^{\mathsf T}R')^{\mathsf T} = -R^{\mathsf T}R'$. Theo cùng cách $RR^{\mathsf T} = I$ cho thấy $R'R^{\mathsf T}$ là phản đối xứng. Theo @prop:lgp-so3-cross mỗi ma trận phản đối xứng là $\hat{\mathbf{w}}$ với đúng một $\mathbf{w}$. Vậy có đúng một $\boldsymbol{\Omega}$ với $R^{\mathsf T}R' = \hat{\boldsymbol{\Omega}}$ và một $\boldsymbol{\Omega}_s$ với $R'R^{\mathsf T} = \hat{\boldsymbol{\Omega}}_s$. Nhân với $R$ để được $R' = R\hat{\boldsymbol{\Omega}} = \hat{\boldsymbol{\Omega}}_sR$. Với mỗi $\mathbf{x}$, theo @eq:rigb-cross-rotation,
$$ \hat{\boldsymbol{\Omega}}_s\mathbf{x} = R\hat{\boldsymbol{\Omega}}R^{\mathsf T}\mathbf{x} = R(\boldsymbol{\Omega} \times R^{\mathsf T}\mathbf{x}) = (R\boldsymbol{\Omega}) \times \mathbf{x} . $$
Vậy $\boldsymbol{\Omega}_s = R\boldsymbol{\Omega}$.

Bây giờ cho $R' = R\hat{\boldsymbol{\Omega}}$ với một $\boldsymbol{\Omega}(t)$ cho trước, và đặt $P = RR^{\mathsf T}$. Khi đó $P' = R\hat{\boldsymbol{\Omega}}R^{\mathsf T} + R\hat{\boldsymbol{\Omega}}^{\mathsf T}R^{\mathsf T} = 0$. Vậy $P$ giữ giá trị $P(0) = I$ của nó, và $R(t)$ là trực giao. Định thức của nó là $\pm1$, liên tục, và bằng $1$ tại $t = 0$. Vậy $R(t) \in SO(3)$.
:::

::: solution exr:rigb-triangle
Trong các trục chính đặt $J_k = \sum_im_i(\mathbf{b}_i)_k^2 \ge 0$. Theo @eq:rigb-inertia, $I_1 = J_2 + J_3$, $I_2 = J_3 + J_1$ và $I_3 = J_1 + J_2$. Vậy $I_1 + I_2 - I_3 = 2J_3 \ge 0$, và nó bằng $0$ khi và chỉ khi $(\mathbf{b}_i)_3 = 0$ với mọi $i$. Hai bất đẳng thức còn lại suy ra theo cùng cách.

Cho các số dương $I_1, I_2, I_3$ thỏa mãn các bất đẳng thức. Đặt $J_1 = \frac12(I_2 + I_3 - I_1) \ge 0$ và $J_2, J_3$ theo cùng cách. Lấy sáu điểm có khối lượng $\frac12$ tại $\pm\sqrt{J_k}\,\mathbf{e}_k$, $k = 1, 2, 3$. Các tổng hỗn hợp $\sum m_i(\mathbf{b}_i)_j(\mathbf{b}_i)_k$ bằng $0$, và $\sum m_i(\mathbf{b}_i)_k^2 = J_k$. Vậy các mômen quán tính chính là $J_2 + J_3 = I_1$, và $I_2$, $I_3$ theo cùng cách. Nhiều nhất một $J_k$ bằng $0$, vì hai số không sẽ làm một mômen bằng $0$. Vậy các điểm không nằm trên một đường thẳng, và hệ là một vật rắn.
:::

::: solution exr:rigb-integrals
Theo @eq:rigb-euler, $\mathbf{M}'$ trực giao với $\mathbf{M}$ và với $\boldsymbol{\Omega}$. Vậy $(\lvert\mathbf{M}\rvert^2)' = 2\mathbf{M} \cdot \mathbf{M}' = 0$. Vì $\mathbb{I}$ không đổi và đối xứng, $(2E)' = (\mathbf{M} \cdot \boldsymbol{\Omega})' = 2\,\boldsymbol{\Omega} \cdot \mathbf{M}' = 0$. Trong các trục chính hai hàm này là @eq:rigb-integrals.

Mọi nghiệm tồn tại tại mọi thời điểm: vì $I_1, I_2, I_3 > 0$, tập $\{I_1\Omega_1^2 + I_2\Omega_2^2 + I_3\Omega_3^2 = 2E\}$ là một ellipsoid hoặc một điểm, nên nó compact, và một nghiệm ở lại trong nó. Theo @thm:exu-blowup khoảng tối đại của nó là $\mathbb{R}$.
:::

::: solution exr:rigb-stationary
$\boldsymbol{\Omega}$ không đổi khi và chỉ khi $\mathbf{M} \times \boldsymbol{\Omega} = \mathbf{0}$, vì $\mathbb{I}$ khả nghịch. Với $\boldsymbol{\Omega} \ne \mathbf{0}$ điều này nghĩa là $\mathbb{I}\boldsymbol{\Omega} = \lambda\boldsymbol{\Omega}$ với một số $\lambda$. Vậy $\boldsymbol{\Omega}$ là một vectơ riêng, và nó nằm trên một trục chính. Nếu hai mômen bằng nhau, thì mọi hướng trong mặt phẳng của chúng là các trục chính, và nếu cả ba bằng nhau, thì mọi hướng đều vậy.

Với $\boldsymbol{\Omega}$ không đổi, nghiệm của $R' = R\hat{\boldsymbol{\Omega}}$ là $R(t) = R(0)e^{t\hat{\boldsymbol{\Omega}}}$. Vectơ $\boldsymbol{\Omega}$ không đổi trong vật. Trong không gian $\boldsymbol{\Omega}_s = R(t)\boldsymbol{\Omega} = R(0)e^{t\hat{\boldsymbol{\Omega}}}\boldsymbol{\Omega} = R(0)\boldsymbol{\Omega}$, vì $\hat{\boldsymbol{\Omega}}\boldsymbol{\Omega} = \mathbf{0}$. Vậy trục cố định trong không gian, và tốc độ $\lvert\boldsymbol{\Omega}\rvert$ không đổi.
:::

::: solution exr:rigb-precession
Cho $S(t)$ là tích ở vế phải, và $\alpha = \lvert\mathbf{M}\rvert/I_1$. Khi đó $S(0) = R(0)$. Theo quy tắc tích và @eq:rigb-cross-rotation,
$$ S'S^{\mathsf T} = \alpha\hat{\mathbf{m}} - \kappa\,\hat{\mathbf{d}} , \qquad \mathbf{d} = S\mathbf{e}_3 , $$
vì thừa số thứ ba giao hoán với các phép quay quanh $\mathbf{e}_3$ và giữ cố định $\mathbf{e}_3$. Vậy $S$ có vận tốc góc $\mathbf{M}_s/I_1 - \kappa\,S\mathbf{e}_3$ trong không gian. Theo @ex:rigb-symmetric chuyển động $R$ là nghiệm của cùng phương trình $R' = \hat{\mathbf{w}}R$ với $\mathbf{w} = \mathbf{M}_s/I_1 - \kappa\,R\mathbf{e}_3$. Vế phải là một hàm trơn của $R$, nên $S = R$ theo tính duy nhất của nghiệm.

Trục là $R(t)\mathbf{e}_3 = R(\mathbf{m}, \alpha t)R(0)\mathbf{e}_3$. Nó chuyển động trên mặt nón quanh $\mathbf{m}$ với góc $\vartheta$, trong đó $\cos\vartheta = \mathbf{m} \cdot R\mathbf{e}_3 = M_3/\lvert\mathbf{M}\rvert$. Trục đứng yên khi và chỉ khi nó song song với $\mathbf{M}_s$, tức là khi $\Omega_1 = \Omega_2 = 0$. Nếu $I_1 = I_2 = I_3$, thì $\kappa = 0$, và trục tọa độ vẫn chuyển động trên một mặt nón quanh trục quay cố định.
:::

::: solution exr:rigb-flip-time
Hàm `FlipTimes` đi các bước cỡ $10^{-3}$ và tìm các lần đổi dấu của $\Omega_3$, nơi $\Omega_2'= \Omega_3\Omega_1 = 0$. Nó tìm ra $28.7314$, $57.4628$ và $86.1943$. Công thức @eq:rigb-flip-example cho $T_f = 28.731424$, và trung bình cộng-nhân tính $K$. Vậy các thời điểm là $T_f, 2T_f, 3T_f$ với độ chính xác $10^{-4}$.

Với điểm xuất phát $(2 \cdot 10^{-3}, 2, 0)$ mọi thời điểm giảm một nửa: thời điểm đầu tiên là $14.3657$. Nếu $\boldsymbol{\Omega}(t)$ là nghiệm của các phương trình Euler, thì $\lambda\boldsymbol{\Omega}(\lambda t)$ cũng vậy, vì vế phải thuần nhất bậc $2$. Vậy số vòng quay trước lần lật không phụ thuộc vào việc bạn ném cuốn sách nhanh đến mức nào.
:::

::: solution exr:rigb-lean
Hai kết quả đầu là các định nghĩa của hai nhóm, dưới dạng của hai định lý đã nêu tên. Với kết quả thứ ba, chuyển vị của $R^{\mathsf T}A$ là $A^{\mathsf T}R$, và tổng của hai ma trận này bằng không.

```lean
example (R : Matrix (Fin 3) (Fin 3) ℝ) (h : R ∈ Matrix.orthogonalGroup (Fin 3) ℝ) :
    R.transpose * R = 1 := by
  exact (Matrix.mem_orthogonalGroup_iff' _ _).mp h

example (R : Matrix (Fin 3) (Fin 3) ℝ)
    (h : R ∈ Matrix.specialOrthogonalGroup (Fin 3) ℝ) : R.det = 1 :=
  (Matrix.mem_specialOrthogonalGroup_iff.mp h).2

example (R A : Matrix (Fin 3) (Fin 3) ℝ)
    (h : A.transpose * R + R.transpose * A = 0) :
    (R.transpose * A).transpose = -(R.transpose * A) := by
  rw [Matrix.transpose_mul, Matrix.transpose_transpose]
  exact eq_neg_of_add_eq_zero_left h
```
:::

::: solution exr:rigb-torque
Cho $\mathbf{x}_i = R\mathbf{b}_i$ là vị trí. Với mỗi $\mathbf{w} \in \mathbb{R}^3$ đường cong $e^{s\hat{\mathbf{w}}}R$ trong $SO(3)$ dời các điểm với các vận tốc $\mathbf{w} \times \mathbf{x}_i$ tại $s = 0$. Vậy $(\mathbf{w} \times \mathbf{x}_i)_i$ là một dịch chuyển ảo. Nguyên lý d’Alembert @eq:lagm-dalembert nói rằng
$$ 0 = \sum_i(m_i\mathbf{x}_i'' - \mathbf{F}_i) \cdot (\mathbf{w} \times \mathbf{x}_i) = \mathbf{w} \cdot \sum_i\mathbf{x}_i \times (m_i\mathbf{x}_i'' - \mathbf{F}_i) . $$
Điều này đúng với mọi $\mathbf{w}$, nên $\sum_im_i\mathbf{x}_i \times \mathbf{x}_i'' = \sum_i\mathbf{x}_i \times \mathbf{F}_i$. Vế trái là $\mathbf{M}_s'$, vì $\mathbf{x}_i' \times \mathbf{x}_i' = \mathbf{0}$. Đây là công thức thứ nhất.

Với $\mathbf{M}_s = R\mathbf{M}$ ta được $R(\mathbf{M}' + \boldsymbol{\Omega} \times \mathbf{M}) = \mathbf{M}_s'$. Nhân với $R^{\mathsf T}$: $\mathbf{M}' = \mathbf{M} \times \boldsymbol{\Omega} + \mathbf{N}$. Với một vật tự do $\mathbf{F}_i = \mathbf{0}$. Khi đó $\mathbf{M}_s$ không đổi và $\mathbf{M}' = \mathbf{M} \times \boldsymbol{\Omega}$.
:::

::: solution exr:rigb-lagrange-so3
1. Trong bản đồ, $\partial_sL = \frac{\partial L}{\partial q}V + \frac{\partial L}{\partial v}V'$, vì $\partial_s\partial_tq = \partial_t\partial_sq = V'$. Quy tắc tích cho $\frac{d}{dt}\bigl(\frac{\partial L}{\partial v}V\bigr) = \bigl(\frac{d}{dt}\frac{\partial L}{\partial v}\bigr)V + \frac{\partial L}{\partial v}V'$. Hiệu là $\bigl(\frac{d}{dt}\frac{\partial L}{\partial v} - \frac{\partial L}{\partial q}\bigr)V$. Mỗi $V(t)$ trơn đều xuất hiện, với họ $q + sV$. Vậy hiệu bằng $0$ với mọi $V$ khi và chỉ khi các phương trình Lagrange đúng.
2. Từ $\partial_tR = R\hat{\boldsymbol{\Omega}}$ và $\partial_sR = R\hat{\boldsymbol{\eta}}$ ta được $\partial_s\partial_tR = R(\hat{\boldsymbol{\eta}}\hat{\boldsymbol{\Omega}} + \partial_s\hat{\boldsymbol{\Omega}})$ và $\partial_t\partial_sR = R(\hat{\boldsymbol{\Omega}}\hat{\boldsymbol{\eta}} + \partial_t\hat{\boldsymbol{\eta}})$. Chúng bằng nhau, nên $\partial_s\hat{\boldsymbol{\Omega}} = \partial_t\hat{\boldsymbol{\eta}} + [\hat{\boldsymbol{\Omega}}, \hat{\boldsymbol{\eta}}]$. Theo @prop:lgp-so3-cross móc này là ma trận của $\boldsymbol{\Omega} \times \boldsymbol{\eta}$.
3. Số $\frac{\partial L}{\partial v}V$ là đạo hàm của $L$ theo hướng vận tốc $V = R\hat{\boldsymbol{\eta}}$, và như trong chứng minh của @thm:rigb-euler-equations nó là $\mathbf{M} \cdot \boldsymbol{\eta}$. Theo phần 2, $\partial_sL = \mathbf{M} \cdot \partial_s\boldsymbol{\Omega} = \mathbf{M} \cdot \boldsymbol{\eta}' + \mathbf{M} \cdot (\boldsymbol{\Omega} \times \boldsymbol{\eta})$, và số hạng cuối là $(\mathbf{M} \times \boldsymbol{\Omega}) \cdot \boldsymbol{\eta}$. Vậy điều kiện của phần 1 là
$$ \mathbf{M}' \cdot \boldsymbol{\eta} + \mathbf{M} \cdot \boldsymbol{\eta}' = \mathbf{M} \cdot \boldsymbol{\eta}' + (\mathbf{M} \times \boldsymbol{\Omega}) \cdot \boldsymbol{\eta} . $$
Nó đúng với mọi $\boldsymbol{\eta}(t)$ khi và chỉ khi $\mathbf{M}' = \mathbf{M} \times \boldsymbol{\Omega}$. Một đường cong rời khỏi bản đồ được cắt thành các đoạn ngắn. Mỗi đoạn nằm trong một bản đồ, và điều kiện chỉ nói về một thời điểm $t$.
:::

::: solution exr:rigb-stability
1. Số $F = 2I_3E - \lvert\mathbf{M}\rvert^2 = I_1(I_3 - I_1)\Omega_1^2 + I_2(I_3 - I_2)\Omega_2^2$ không đổi. Cả hai hệ số đều dương. Đặt $k_-$ là hệ số nhỏ hơn và $k_+$ là hệ số lớn hơn. Khi đó
$$ k_-(\Omega_1^2 + \Omega_2^2) \le F = F(0) \le k_+(\Omega_1(0)^2 + \Omega_2(0)^2) , $$
nên $C = k_+/k_-$. Năng lượng không đổi, nên $\Omega_3^2$ ở gần $\Omega_3(0)^2$ nếu $\Omega_1$ và $\Omega_2$ vẫn nhỏ, và $\Omega_3$ không thể đổi dấu khi $\Omega_3(0)$ gần $c \ne 0$. Vậy $(0, 0, c)$ ổn định, kể cả với $I_1 = I_2$.
2. Cho $\vartheta$ là góc này. Trong vật, $\mathbf{M}_s$ có các thành phần $\mathbf{M}$ và trục là $\mathbf{e}_3$. Vậy $\sin^2\vartheta = (I_1^2\Omega_1^2 + I_2^2\Omega_2^2)/\lvert\mathbf{M}\rvert^2$. Mẫu số không đổi. Theo phần 1 tử số không quá $CI_2^2/I_1^2$ lần giá trị của nó tại $t = 0$. Vậy $\sin\vartheta$ vẫn nhỏ. Dấu của $\cos\vartheta = I_3\Omega_3/\lvert\mathbf{M}\rvert$ không thay đổi khi $\sin\vartheta < 1$, nên chính $\vartheta$ vẫn nhỏ.
3. Các phép quay quanh trục thứ nhất là ổn định, theo hàm $\lvert\mathbf{M}\rvert^2 - 2I_1E$, có các hệ số $I_2(I_2 - I_1)$ và $I_3(I_3 - I_1)$, đều dương. Các phép quay dừng khác có trục trong mặt phẳng của trục thứ hai và trục thứ ba. Cho $\mathbf{p} = (0, c, 0)$ với $c \ne 0$; mỗi trục trong mặt phẳng này có thể được lấy làm trục thứ hai. Nghiệm từ $(\varepsilon, c, 0)$ có $\Omega_1 = \varepsilon$ không đổi, và $(\Omega_2, \Omega_3)$ quay với tốc độ không đổi $\frac{I_1 - I_2}{I_2}\varepsilon \ne 0$. Nó đến $(\varepsilon, -c, 0)$. Vậy các phép quay này không ổn định. Điểm cân bằng $\mathbf{0}$ là ổn định, vì $E$ không đổi.
:::

::: solution exr:rigb-sleeping-top
Đặt $\theta(0) = \theta_a$, $\theta'(0) = 0$, $M_3 = M_z = p$. Theo @eq:rigb-top-rates $\varphi'(0) = p(1 - \cos\theta_a)/(I_1\sin^2\theta_a) = p/(I_1(1 + \cos\theta_a))$ bị chặn, nên $\Omega_1^2 + \Omega_2^2 = \varphi'^2\sin^2\theta_a \to 0$ khi $\theta_a \to 0$. Ngoài ra $\Omega_3$ là tốc độ đã cho. Vậy các điểm xuất phát này đến gần phép quay thẳng đứng bao nhiêu tùy ý.

Theo @eq:rigb-sleeping-potential, với $w = \tan^2(\theta/2)$,
$$ \frac{dU_{\mathrm{eff}}}{dw} = \frac{p^2}{2I_1} - \frac{2mgl}{(1 + w)^2} . $$
Nó âm tại $w = 0$, vì $p^2 < 4I_1mgl$, và nó tăng theo $w$. Nếu $p \ne 0$, thì nó triệt tiêu tại một $w_* > 0$, với $(1 + w_*)^2 = 4I_1mgl/p^2$. Nếu $p = 0$, thì nó luôn âm, và ta lấy $w_* = 1$. Cho $\theta_* \in (0, \pi)$ là góc của $w_*$. Nó không phụ thuộc vào $\theta_a$. Khi đó $U_{\mathrm{eff}}' < 0$ trên $(0, \theta_*)$.

Cho $\theta_a < \frac12\theta_*$. Chừng nào $\theta_a \le \theta \le \frac12\theta_*$, $I_1\theta'' = -U_{\mathrm{eff}}'(\theta) \ge \eta$, trong đó $\eta > 0$ là giá trị nhỏ nhất của $-U_{\mathrm{eff}}'$ trên $[\theta_a, \frac12\theta_*]$. Do đó $\theta'$ dương với $t > 0$, và $\theta \ge \theta_a + \frac{\eta}{2I_1}t^2$. Vậy $\theta$ đến $\frac12\theta_*$ trong một thời gian hữu hạn. Ở đó $\lvert\boldsymbol{\gamma} - \mathbf{e}_3\rvert = 2\sin(\theta_*/4)$, một độ lớn không phụ thuộc vào $\theta_a$. Vậy phép quay thẳng đứng không ổn định.
:::

::: solution exr:rigb-poinsot-cones
1. Mặt phẳng tiếp xúc tại $\mathbf{w}$ là $\{\mathbf{v} : \mathbb{I}\mathbf{w} \cdot \mathbf{v} = 1\}$, vì $\mathbb{I}\mathbf{w}$ vuông góc với $\mathcal{E}$ và $\mathbb{I}\mathbf{w} \cdot \mathbf{w} = 1$. Khoảng cách từ nó đến $\mathbf{0}$ là $1/\lvert\mathbb{I}\mathbf{w}\rvert$. Trên đường polhode khoảng cách này là $\delta$. Vậy $\mathbb{I}\mathbf{w} \cdot \mathbf{w} = 1 = \delta^2\lvert\mathbb{I}\mathbf{w}\rvert^2$, tức là $\sum_iI_iw_i^2 = \delta^2\sum_iI_i^2w_i^2$. Đây là mặt nón.
2. Vật mang theo mặt nón gồm các đường thẳng từ $\mathbf{0}$ đến các điểm của đường polhode. Trong không gian các đường thẳng từ $\mathbf{0}$ đến các điểm của đường herpolhode lập thành một mặt nón thứ hai, cố định. Tại mỗi thời điểm cả hai chứa đường thẳng của $\boldsymbol{\Omega}_s$. Các điểm của vật trên đường thẳng này có vận tốc $\mathbf{0}$, nên không có sự trượt. Hai mặt nón tiếp xúc nhau ở đó khi $\boldsymbol{\Omega}' \ne \mathbf{0}$. Để thấy điều này, cho $\mathbf{x} = R\mathbf{w}$ là điểm tiếp xúc. Khi đó $\mathbf{x}' = R(\mathbf{w}' + \boldsymbol{\Omega} \times \mathbf{w}) = R\mathbf{w}'$, vì $\boldsymbol{\Omega}$ song song với $\mathbf{w}$. Vậy hai đường cong có cùng vectơ tiếp xúc tại điểm tiếp xúc, và cùng tốc độ: các độ dài bằng nhau của hai đường cong đi qua điểm tiếp xúc trong các thời gian bằng nhau.
3. Ở đây $2E = 6$, $\lvert\mathbf{M}\rvert^2 = 14$ và $\delta^2 = 6/14 = \frac37$. Chân đường vuông góc từ $\mathbf{0}$ đến $\Pi$ cách điểm tiếp xúc một khoảng $\sqrt{\lvert\mathbf{w}\rvert^2 - \delta^2}$. Với $x = \Omega_2^2$, @eq:rigb-eliminate cho $\Omega_1^2 = 2 - x$ và $\Omega_3^2 = \frac43 - \frac x3$. Vậy $\lvert\boldsymbol{\Omega}\rvert^2 = \frac{10}{3} - \frac x3$, và $x$ nhận các giá trị từ $0$ đến $A^2 = 2$. Vậy $\lvert\mathbf{w}\rvert^2 = \lvert\boldsymbol{\Omega}\rvert^2/6$ nằm giữa $\frac49$ và $\frac59$. Hình vành khăn có các bán kính $\sqrt{\frac49 - \frac37} = \sqrt{\frac1{63}} = 0.126$ và $\sqrt{\frac59 - \frac37} = \sqrt{\frac8{63}} = 0.356$. Đường herpolhode chạm cả hai đường tròn hết lần này đến lần khác.
:::

::: solution exr:rigb-kovalevskaya
1. Chia @eq:rigb-heavy cho $I_3$ và dùng $\boldsymbol{\gamma} \times \mathbf{e}_1 = (0, \gamma_3, -\gamma_2)$. Khi đó $2\Omega_1' = \Omega_2\Omega_3$, $2\Omega_2' = -\Omega_3\Omega_1 + \mu\gamma_3$ và $\Omega_3' = -\mu\gamma_2$. Phương trình $\boldsymbol{\gamma}' = \boldsymbol{\gamma} \times \boldsymbol{\Omega}$ cho $\gamma_1' = \gamma_2\Omega_3 - \gamma_3\Omega_2$ và $\gamma_2' = \gamma_3\Omega_1 - \gamma_1\Omega_3$. Dưới dạng phức
$$ 2z' = -i\Omega_3z + i\mu\gamma_3 , \qquad \zeta' = -i\Omega_3\zeta + i\gamma_3z . $$
2. $(z^2)' = 2zz' = -i\Omega_3z^2 + i\mu\gamma_3z$. Trừ đi $\mu\zeta' = -i\Omega_3\mu\zeta + i\mu\gamma_3z$. Các số hạng có $\gamma_3$ triệt tiêu, và
$$ (z^2 - \mu\zeta)' = -i\Omega_3\,(z^2 - \mu\zeta) . $$
Vậy $(\lvert z^2 - \mu\zeta\rvert^2)' = 2\operatorname{Re}\bigl(-i\Omega_3\lvert z^2 - \mu\zeta\rvert^2\bigr) = 0$, vì $\Omega_3$ là số thực. Phần thực và phần ảo của $z^2 - \mu\zeta$ là hai số trong ngoặc.
3. Hàm `Heavy` là trường, và `Kovalevskaya` là tích phân. Với $I = (2, 2, 1)$, $\mu = 1$, điểm xuất phát $\boldsymbol{\Omega} = (0.5, 0.3, 1.2)$, $\boldsymbol{\gamma} = (0.6, 0, 0.8)$ và bước $10^{-3}$, giá trị là $0.2836$, và nó thay đổi ít hơn $10^{-9}$ trong thời gian $100$. Với $I_3 = 1.1$, cùng $mgl = 1$ và cùng hàm đó, nó thay đổi hơn $0.1$, nên điều kiện $I_1 = 2I_3$ là quan trọng. Cùng với $E$, $M_z$ và $\lvert\boldsymbol{\gamma}\rvert^2 = 1$ nó là tích phân thứ tư.
:::

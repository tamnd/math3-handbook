---
title: Ba loài cạnh tranh theo một vòng tròn
source: content/C23-mathematical-biology/02-competing-species/08-lvco-may-leonard.md
source_hash: "281c3972"
translator: agent
reviewed_by: ""
---

Trong trò oẳn tù tì, mỗi dấu thắng một dấu và thua dấu còn lại. Ba loài cạnh tranh có thể cùng sống trong một vòng tròn như vậy không? Trong mặt phẳng, một nghiệm bị chặn của một [[competitive-system|hệ cạnh tranh]] có giới hạn, theo @cor:lvco-planar-convergence. Trong ba chiều điều này không còn đúng, và vòng tròn các loài cạnh tranh cho thấy vì sao.

## Mô hình

::: definition def:lvco-may-leonard (Hệ May-Leonard) {lean="none: một định nghĩa của mô hình, không có mệnh đề nào để kiểm tra"}
Cho $\alpha, \beta > 0$. **Hệ May-Leonard** là
$$ x_i' = x_i \big( 1 - x_i - \alpha x_{i+1} - \beta x_{i+2} \big) , \qquad i = 1, 2, 3 , $$ {#eq:lvco-may-leonard}
với các chỉ số lấy theo môđun $3$, trên góc tọa độ đóng $\mathbf{x} \ge \mathbf{0}$ của $\mathbb{R}^3$.
:::

Mỗi loài có tốc độ tăng trưởng $1$ và sức chứa $1$. Loài $i + 1$ tác động lên loài $i$ với hệ số $\alpha$, và loài $i + 2$ với hệ số $\beta$. Các đạo hàm ngoài đường chéo $-\alpha x_i$ và $-\beta x_i$ đều $\le 0$, nên hệ là một hệ cạnh tranh. Nó là một trường hợp của @eq:lvco-general, và phép dịch vòng $(x_1, x_2, x_3) \mapsto (x_2, x_3, x_1)$ biến nghiệm thành nghiệm.

Ta cần các điểm cân bằng $\mathbf{0}$, các điểm $\mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3$ của cơ sở chuẩn, và điểm cân bằng trong $\mathbf{x}^* = (1, 1, 1)/(1 + \alpha + \beta)$. Đường chéo $\{ x_1 = x_2 = x_3 \}$ là bất biến. Trên đó $u = x_1$ là nghiệm của $u' = u(1 - (1 + \alpha + \beta) u)$, nên một điểm xuất phát trên đường chéo dần tới $\mathbf{x}^*$.

Trên mặt $x_3 = 0$, hệ chính là @eq:lvco-competition với $x = x_1$, $y = x_2$, $a = \alpha$, $b = \beta$ và $\rho = 1$. Cho $\beta < 1 < \alpha$. Khi đó loài thứ hai thắng trên mặt này theo @thm:lvco-two-competitors. Theo phép dịch vòng, $x_3$ thắng trên mặt $x_1 = 0$, và $x_1$ thắng trên mặt $x_2 = 0$.

## Một đẳng thức

Đặt $S = x_1 + x_2 + x_3$, $Q = x_1 x_2 + x_2 x_3 + x_3 x_1$ và $P = x_1 x_2 x_3$.

::: lemma lem:lvco-cyclic-identity (Tỉ số P/S³) {lean="none: đẳng thức đa thức ở cuối là @exr:lvco-lean-identity; các đạo hàm dọc theo nghiệm chưa có trong Mathlib"}
Dọc theo mỗi nghiệm của @eq:lvco-may-leonard trong $\mathbb{R}^3_{>0}$,
$$ S' = S - S^2 + (2 - \alpha - \beta) Q , \qquad \frac{P'}{P} = 3 - (1 + \alpha + \beta) S , $$
$$ \Big( \frac{P}{S^3} \Big)' = \frac{P}{S^4} \Big( 1 - \frac{\alpha + \beta}{2} \Big) \sum_{i < j} (x_i - x_j)^2 . $$ {#eq:lvco-cyclic-identity}
:::

::: proof
Cộng các phương trình lại. Mỗi tích $x_i x_j$ với $i \ne j$ xuất hiện một lần với $\alpha$ và một lần với $\beta$, nên $S' = S - \sum_i x_i^2 - (\alpha + \beta) Q$. Với $\sum_i x_i^2 = S^2 - 2Q$, đây là công thức thứ nhất. Tiếp theo, $P'/P = \sum_i x_i'/x_i = \sum_i (1 - x_i - \alpha x_{i+1} - \beta x_{i+2}) = 3 - (1 + \alpha + \beta) S$. Vậy
$$ \frac{(P/S^3)'}{P/S^3} = \frac{P'}{P} - 3 \frac{S'}{S} = (2 - \alpha - \beta) S - 3 (2 - \alpha - \beta) \frac{Q}{S} = (2 - \alpha - \beta) \frac{S^2 - 3Q}{S} . $$
Cuối cùng, $S^2 - 3Q = \sum_i x_i^2 - Q = \frac12 \sum_{i < j} (x_i - x_j)^2$, và $(2 - \alpha - \beta)/2 = 1 - (\alpha + \beta)/2$.
:::

Tỉ số $V = P/S^3$ không đổi khi bạn nhân $\mathbf{x}$ với một số. Theo bất đẳng thức giữa trung bình cộng và trung bình nhân, $V \le 1/27$ trên $\mathbb{R}^3_{>0}$, và dấu bằng chỉ xảy ra trên đường chéo. Vậy dấu của $2 - \alpha - \beta$ cho biết các nghiệm đi về phía đường chéo hay đi ra xa nó.

## Các quỹ đạo nối các điểm yên ngựa

Cho $\beta < 1 < \alpha$. Tại $\mathbf{e}_1$, ma trận Jacobi của hệ trên mặt theo $(x_1, x_2)$ là $\begin{pmatrix} -1 & -\alpha \\ 0 & 1 - \beta \end{pmatrix}$. Vậy $\mathbf{e}_1$ là một điểm yên ngựa của mặt, và $\mathbf{e}_2$ là một điểm hút của mặt, với các trị riêng $-1$ và $1 - \alpha$.

::: lemma lem:lvco-face-connection (Một quỹ đạo rời điểm yên ngựa) {lean="none: Mathlib chưa có định lý đa tạp ổn định"}
Cho $\beta < 1 < \alpha$, và cho $F$ là mặt mở $\{ x_1 > 0, \ x_2 > 0, \ x_3 = 0 \}$. Các điểm của $F$ có nghiệm tồn tại với mọi $t \le 0$ và dần tới $\mathbf{e}_1$ khi $t \to -\infty$ tạo thành một quỹ đạo $\gamma_{12}$. Các nghiệm của nó dần tới $\mathbf{e}_2$ khi $t \to \infty$.
:::

::: proof
Khẳng định cuối đúng với toàn bộ $F$, theo phần 2 của @thm:lvco-two-competitors. Áp dụng @thm:lzn-stable-manifold, ở dạng cho các tập không ổn định, cho hệ trên mặt tại $(1, 0)$. Ở đây $E^s$ là trục $x_1$, và $E^u$ được sinh bởi $\mathbf{v} = (-\alpha, 2 - \beta)$. Vậy tập không ổn định địa phương là $\{ (1, 0) + s \mathbf{v} + \boldsymbol{\psi}(s \mathbf{v}) \}$ với $\boldsymbol{\psi}$ theo hướng $x_1$. Điểm ứng với tham số $s$ có $x_2 = (2 - \beta) s$, nên tập không ổn định địa phương có nhiều nhất một điểm tại mỗi độ cao $x_2$. Nó có các điểm với $x_2 > 0$, nên $\gamma_{12}$ khác rỗng.

Cho $\boldsymbol{\xi}$ và $\boldsymbol{\zeta}$ nằm trong $F$, có các nghiệm dần tới $\mathbf{e}_1$ khi $t \to -\infty$. Các nửa quỹ đạo lùi của chúng đi vào lân cận $U$ của định lý và ở lại trong đó, nên ta có thể dời $\boldsymbol{\xi}$ và $\boldsymbol{\zeta}$ dọc theo quỹ đạo của chúng vào tập không ổn định địa phương. Nếu $\zeta_2 = \xi_2$, hai điểm bằng nhau. Cho $\zeta_2 < \xi_2$. Một nghiệm theo chiều lùi xuất phát từ một điểm của tập không ổn định địa phương ở lại trong tập ấy, và $x_2$ của nó dần tới $0$. Vậy nó đi qua độ cao $\zeta_2$, tại một điểm của tập không ổn định địa phương. Điểm ấy là $\boldsymbol{\zeta}$. Vậy hai quỹ đạo là một.
:::

Theo phép dịch vòng, quỹ đạo $\gamma_{23}$ trên mặt $x_1 = 0$ đi từ $\mathbf{e}_2$ tới $\mathbf{e}_3$, và $\gamma_{31}$ trên mặt $x_2 = 0$ đi từ $\mathbf{e}_3$ tới $\mathbf{e}_1$. Một quỹ đạo đi từ một điểm cân bằng tới một điểm cân bằng khác là quỹ đạo *dị luân*. Một chuỗi khép kín gồm các điểm cân bằng và các quỹ đạo dị luân nối chúng, trong đó mỗi quỹ đạo rời điểm cân bằng mà quỹ đạo trước nó đi tới, là một **chu trình dị luân**. Ở đây chu trình là
$$ \Gamma = \{ \mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3 \} \cup \gamma_{12} \cup \gamma_{23} \cup \gamma_{31} . $$

## Định lý

::: theorem thm:lvco-may-leonard (Ba loài cạnh tranh theo một vòng tròn) {lean="none: Mathlib chưa có nguyên lý LaSalle và chưa có định lý đa tạp ổn định"}
Cho $\mathbf{x}$ là nghiệm của @eq:lvco-may-leonard với $\mathbf{x}(0) \in \mathbb{R}^3_{>0}$, và cho $c = V(\mathbf{x}(0))$ với $V = P/S^3$. Khi đó nghiệm tồn tại với mọi $t \ge 0$, ở lại trong $\mathbb{R}^3_{>0}$ và bị chặn, và:

1. nếu $\alpha + \beta < 2$ thì $\mathbf{x}(t) \to \mathbf{x}^*$;
2. nếu $\alpha + \beta = 2$, $\alpha \ne \beta$ và $\mathbf{x}(0)$ không nằm trên đường chéo, thì $\omega(\mathbf{x}(0))$ là đường cong đóng $\Gamma_c = \{ \mathbf{x} \in \mathbb{R}^3_{>0} : S = 1, \ P = c \}$, và $\Gamma_c$ là một quỹ đạo tuần hoàn;
3. nếu $\alpha + \beta > 2$ và $\mathbf{x}(0)$ không nằm trên đường chéo, thì $P(\mathbf{x}(t)) \to 0$;
4. nếu $\alpha + \beta > 2$, $\beta < 1 < \alpha$ và $\mathbf{x}(0)$ không nằm trên đường chéo, thì $\omega(\mathbf{x}(0)) = \Gamma$.
:::

Kế hoạch của chứng minh có bốn bước.

1. Chặn $S$ từ trên và từ dưới. Điều này cho sự tồn tại toàn cục và một tập compact cho các tập giới hạn.
2. Với $\alpha + \beta < 2$, dùng $V$ trong nguyên lý LaSalle.
3. Với $\alpha + \beta = 2$, mặt phẳng $S = 1$ hút, và $V$ không đổi. Một đường mức của $P$ trong mặt phẳng là một đường cong đóng không chứa điểm cân bằng.
4. Với $\alpha + \beta > 2$, $V$ giảm về $0$. Khi đó một hộp gần mỗi điểm yên ngựa chỉ cho nghiệm đi ra theo hướng tới điểm yên ngựa tiếp theo.

::: proof
Bước 1. Các cận. Như ở @sec:lvco-averages, nghiệm ở lại trong $\mathbb{R}^3_{>0}$ khi nó còn tồn tại. Vì $0 \le Q \le S^2/3$, bổ đề cho $S - c_2 S^2 \le S' \le S - c_1 S^2$ với $c_1 = \min(1, (1 + \alpha + \beta)/3)$ và $c_2 = \max(1, (1 + \alpha + \beta)/3)$. Vậy $S' < 0$ tại nơi $S > 1/c_1$, và $S' > 0$ tại nơi $S < 1/c_2$. Đặt $s_1 = \min(S(0), 1/c_2)$ và $s_2 = \max(S(0), 1/c_1)$. Khi đó $s_1 \le S(t) \le s_2$ khi nghiệm còn tồn tại. Tập compact $K = \{ \mathbf{x} \ge \mathbf{0} : s_1 \le S \le s_2 \}$ chứa nghiệm, nên nghiệm tồn tại với mọi $t \ge 0$ theo @thm:exu-blowup. Theo @thm:pbt-limit-set, $\omega(\mathbf{x}(0))$ là một tập con khác rỗng, compact, bất biến của $K$, và nó không chứa gốc tọa độ.

Bước 2. Cho $\alpha + \beta < 2$. Khi đó $V$ không giảm dọc theo các nghiệm. Tập $\Omega = \{ \mathbf{x} \in K : V(\mathbf{x}) \ge c \}$ compact, nó nằm trong $\mathbb{R}^3_{>0}$ vì $P \ge c s_1^3 > 0$ trên nó, và nó bất biến dương. Áp dụng @thm:lyap-lasalle cho $-V$ trên $\mathbb{R}^3_{>0}$ và $\Omega$. Đạo hàm của $V$ chỉ bằng $0$ trên đường chéo. Trên đường chéo, một nghiệm khác $\mathbf{x}^*$ dần tới $0$ hoặc tăng không bị chặn khi $t$ giảm, nên nó rời khỏi $\Omega$. Vậy tập con bất biến lớn nhất là $\{ \mathbf{x}^* \}$, và $\mathbf{x}(t) \to \mathbf{x}^*$.

Bước 3. Cho $\alpha + \beta = 2$ và $\alpha \ne \beta$. Khi đó $S' = S - S^2$, nên $S(t) \to 1$, và $V$ không đổi. Cho $\mathbf{x}(0)$ nằm ngoài đường chéo, nên $c < 1/27$. Theo tính liên tục, $\omega(\mathbf{x}(0)) \subseteq \Gamma_c$. Mặt phẳng $S = 1$ là bất biến, và $\Gamma_c$ cũng vậy. Trong tam giác mở $\Delta = \{ S = 1, \ \mathbf{x} > \mathbf{0} \}$, hàm $g = \ln x_1 + \ln x_2 + \ln x_3$ lõm ngặt. Nó có giá trị lớn nhất $\ln(1/27)$ tại tâm $\mathbf{m} = \mathbf{x}^* = (1, 1, 1)/3$, và nó dần tới $-\infty$ tại các cạnh. Trên mỗi tia xuất phát từ $\mathbf{m}$ trong $\Delta$, $g$ giảm ngặt từ $\ln(1/27)$ tới $-\infty$. Vậy mỗi tia gặp $\Gamma_c = \{ g = \ln c \}$ tại một điểm, và $\Gamma_c$ là một đường cong đóng quanh $\mathbf{m}$.

Một điểm cân bằng trong $\mathbb{R}^3_{>0}$ là nghiệm của $(I + \alpha C + \beta C^2) \mathbf{x} = (1, 1, 1)$, trong đó $C$ là ma trận của phép dịch vòng. Các trị riêng của $C$ là $1$, $\omega = e^{2\pi i/3}$ và $\bar\omega$. Vậy ma trận có các trị riêng $3$, $1 + \alpha \omega + \beta \bar\omega$ và số liên hợp của nó, với phần ảo $\pm \sqrt3 (\alpha - \beta)/2 \ne 0$. Vậy $\mathbf{x}^*$ là điểm cân bằng duy nhất trong $\mathbb{R}^3_{>0}$, và nó không nằm trên $\Gamma_c$. (Với $\alpha = \beta = 1$, mỗi điểm có $S = 1$ đều là một điểm cân bằng.) Cho $\mathbf{z} \in \Gamma_c$. Trường $\mathbf{f}(\mathbf{z}) \ne \mathbf{0}$ tiếp xúc với $\Gamma_c$, nên $\nabla g(\mathbf{z}) \cdot \mathbf{f}(\mathbf{z}) = 0$. Theo tính lõm, $\nabla g(\mathbf{z}) \cdot (\mathbf{m} - \mathbf{z}) \ge g(\mathbf{m}) - g(\mathbf{z}) > 0$. Vậy $\mathbf{f}(\mathbf{z})$ không bao giờ song song với $\mathbf{z} - \mathbf{m}$. Gọi $\theta$ là góc của $\mathbf{z} - \mathbf{m}$ trong mặt phẳng. Dọc theo các nghiệm trên $\Gamma_c$, $\theta'$ là một hàm liên tục trên đường cong compact liên thông, và nó không bao giờ bằng $0$. Vậy nó có một dấu, và $\lvert \theta' \rvert \ge \mu > 0$. Một nghiệm trên $\Gamma_c$ quay một vòng quanh $\mathbf{m}$ trong thời gian $2\pi/\mu$ và trở về tia của nó, tức là trở về điểm xuất phát của nó. Trên đường đi, nó gặp mọi tia, nên $\Gamma_c$ là một quỹ đạo tuần hoàn. Tập bất biến $\omega(\mathbf{x}(0))$ chứa một quỹ đạo trong $\Gamma_c$, nên nó bằng $\Gamma_c$.

Bước 4. Cho $\alpha + \beta > 2$, và cho $\mathbf{x}(0)$ nằm ngoài đường chéo. Đường chéo là bất biến, nên nghiệm không bao giờ gặp nó, và $V$ giảm ngặt. Gọi $v$ là giới hạn của $V(\mathbf{x}(t))$. Khi đó $V = v$ trên $\omega(\mathbf{x}(0))$, vì $S \ge s_1 > 0$ ở đó. Nếu $v > 0$, thì $\omega(\mathbf{x}(0))$ là một tập con bất biến của $\mathbb{R}^3_{>0}$ mà trên đó $V$ không đổi, nên nó nằm trên đường chéo, nơi $V = 1/27 > V(\mathbf{x}(0)) > v$. Điều này sai, nên $v = 0$, và $P \le s_2^3 V \to 0$. Điều này chứng minh phần 3.

Với phần 4, cho thêm $\beta < 1 < \alpha$, và viết $\omega = \omega(\mathbf{x}(0))$. Trước hết, $\omega \subseteq \Gamma$. Cho $\mathbf{z} \in \omega$. Vì $P = 0$ trên $\omega$, nên $\mathbf{z}$ nằm trên một mặt. Nếu $\mathbf{z} = s \mathbf{e}_i$ với $s > 0$, thì nghiệm theo chiều lùi của $\mathbf{z}$ chạy trên trục với $s' = s(1 - s)$. Với $s \ne 1$, nó dần tới $0$ hoặc tăng không bị chặn, nên nó rời khỏi tập compact $\omega$, tập chứa nó. Vậy $s = 1$. Cho $\mathbf{z} \in F$. Nghiệm theo chiều lùi ở lại trong $\omega \cap F$. Khi đảo chiều thời gian, hệ trên mặt là hệ hợp tác, nên nghiệm này có một giới hạn $\mathbf{p}$ theo @cor:lvco-planar-convergence, một điểm cân bằng của mặt nằm trong $\omega$. Mặt không có điểm cân bằng trong, và $\mathbf{p} \ne \mathbf{0}$. Vì $\mathbf{e}_2$ là một điểm hút ổn định của mặt theo @thm:lzn-attracting, không quỹ đạo nào trong $F$ đi ra từ nó, như ở Bước 4 của chứng minh @thm:lvco-rosenzweig. Vậy $\mathbf{p} = \mathbf{e}_1$, và $\mathbf{z} \in \gamma_{12}$ theo @lem:lvco-face-connection. Các mặt khác suy ra theo phép dịch vòng.

Tiếp theo, $\omega$ chứa một $\mathbf{e}_i$ nào đó: một điểm của $\omega$ hoặc là một $\mathbf{e}_i$, hoặc nằm trên một quỹ đạo $\gamma_{i, i+1}$ có bao đóng nằm trong $\omega$ và chứa $\mathbf{e}_{i+1}$. Theo phép dịch vòng, ta có thể lấy $\mathbf{e}_1 \in \omega$.

Cuối cùng, $\mathbf{e}_1 \in \omega$ cho $\gamma_{12} \subseteq \omega$. Chọn $0 < \delta < \min(1 - 1/\alpha, 1/\beta - 1)$, rồi chọn $0 < \eta < 1$ với $(\alpha + \beta) \eta < \delta$ và $\kappa = 1 - (1 + \alpha) \eta - \beta (1 + \delta) > 0$. Đặt $N = \{ \mathbf{x} \ge \mathbf{0} : \lvert x_1 - 1 \rvert \le \delta, \ x_2 \le \eta, \ x_3 \le \eta \}$. Trong $N$ ta có $x_2' \ge \kappa x_2$ và $x_3' \le x_3 (1 - \alpha(1 - \delta)) < 0$. Tại $x_1 = 1 + \delta$ ta có $x_1' < 0$, và tại $x_1 = 1 - \delta$ ta có $x_1' \ge x_1 (\delta - (\alpha + \beta) \eta) > 0$. Vậy một nghiệm trong $N$ chỉ có thể rời $N$ qua mặt $x_2 = \eta$, và nó phải rời, vì $x_2$ tăng ít nhất nhanh như $e^{\kappa t}$.

Có các thời điểm $t_k \to \infty$ với $\lvert x_1(t_k) - 1 \rvert < \delta$, $x_2(t_k) < \eta$ và $x_3(t_k) < \eta$. Gọi $\tau_k$ là cận trên đúng của các thời điểm $t \ge t_k$ sao cho $\mathbf{x}(s) \in N$ với mọi $s \in [t_k, t]$. Nó hữu hạn, và $x_2(\tau_k) = \eta$. Một dãy con của $\mathbf{x}(\tau_k)$ dần tới một điểm $\mathbf{z} \in \omega \subseteq \Gamma$ với $z_2 = \eta$ và $z_1 \ge 1 - \delta > 0$. Các điểm $\mathbf{e}_i$ và các điểm của $\gamma_{23}$ và $\gamma_{31}$ có $x_2 \in \{0, 1\}$ hoặc $x_1 = 0$, nên $\mathbf{z} \in \gamma_{12}$. Vậy $\omega$ chứa $\gamma_{12}$ và $\mathbf{e}_2$. Theo phép dịch vòng, nó chứa $\gamma_{23}$, $\mathbf{e}_3$ và $\gamma_{31}$. Vậy $\omega = \Gamma$.
:::

Phần 2 cho các quỹ đạo tuần hoàn của một hệ cạnh tranh trong $\mathbb{R}^3$, điều mà @cor:lvco-planar-convergence cấm trong mặt phẳng. Ở phần 4, nghiệm không có giới hạn.

::: example ex:lvco-cyclic-three (Ba cặp số)
Ta xuất phát tại $(0.3, 0.2, 0.1)$, nơi $V = 0.006/0.216 = 0.0277778$, và giải với bước $h = 0.01$ tới $t = 200$. Các số $\alpha$ và $\beta$ là số tự đặt ra.

1. $\alpha = 0.8$, $\beta = 0.6$, với $\alpha + \beta = 1.4$. Tại $t = 200$, mỗi tọa độ bằng $0.41667 = 1/2.4$, giá trị của $\mathbf{x}^*$, và $V = 0.037037 = 1/27$.
2. $\alpha = 1.3$, $\beta = 0.7$, với $\alpha + \beta = 2$. Tại $t = 200$, nghiệm ở tại $(0.29636, 0.52516, 0.17848)$, với $S = 1.000000$ và $V = 0.0277778$, giá trị tại điểm xuất phát.
3. $\alpha = 1.4$, $\beta = 0.8$, với $\alpha + \beta = 2.2$. Tại $t = 200$, nghiệm ở tại $(0.91397, 0.074405, 1.0539 \times 10^{-12})$, gần $\mathbf{e}_1$, với $V = 7.42 \times 10^{-14}$. @fig:lvco-cyclic cho thấy các nghiệm của phần 1 và phần 3.

Chương trình tính đạo hàm của $V$ theo @eq:lvco-cyclic-identity và theo quy tắc đạo hàm của một thương. Tại $1000$ điểm ngẫu nhiên với $\alpha, \beta < 3$ và các tọa độ nhỏ hơn $2$, hai giá trị chênh nhau không quá $3.57 \times 10^{-16}$.
:::

```go file=examples/C23/competition/cyclic.go region=identity
// Ratio returns P/S^3 with P = x1 x2 x3 and S = x1 + x2 + x3, and its derivative
// along the cyclic system by the identity of the section on three competitors,
// (P/S^4)(1 - (alpha + beta)/2) times the sum of (x_i - x_j)^2 over i < j.
func Ratio(alpha, beta float64, x []float64) (r, dr float64) {
    s := x[0] + x[1] + x[2]
    p := x[0] * x[1] * x[2]
    q := sq(x[0]-x[1]) + sq(x[1]-x[2]) + sq(x[2]-x[0])
    return p / (s * s * s), p / (s * s * s * s) * (1 - (alpha+beta)/2) * q
}
```

::: figure fig:lvco-cyclic {fig=c23-lvco-cyclic width=0.6}
Hai nghiệm xuất phát từ $(0.3, 0.2, 0.1)$, vẽ trong tam giác của các điểm $\mathbf{x}/S$. Với $\alpha = 0.8$ và $\beta = 0.6$, nghiệm đi vào tâm. Với $\alpha = 1.4$ và $\beta = 0.8$, nó xoắn ra phía các cạnh; hình vẽ cho thấy nó tới $t = 45$.
:::

## Thời gian chờ ngày càng dài

Với $\alpha = 1.4$ và $\beta = 0.8$, một nghiệm gần $\Gamma$ ở lâu gần mỗi điểm yên ngựa rồi đi nhanh tới điểm tiếp theo. @fig:lvco-times cho thấy logarit của ba cỡ tới $t = 400$. Ta gọi một lượt ghé $\mathbf{e}_i$ là một khoảng thời gian trong đó $x_i > 1/2$. Từ $(0.3, 0.2, 0.1)$ với bước $h = 0.001$, chương trình `Visits` tìm được bảy lượt ghé tới $t = 400$, theo thứ tự $\mathbf{e}_2, \mathbf{e}_3, \mathbf{e}_1, \mathbf{e}_2$ và cứ thế tiếp tục. Một lần chạy theo các biến $u_i = \ln x_i$, giữ chính xác các cỡ rất nhỏ, với cùng bước tới $t = 1230$, cho cùng bảy độ dài ấy và thêm hai độ dài nữa.

| lượt ghé | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| độ dài | 9.701 | 14.001 | 19.066 | 28.009 | 45.640 | 80.867 | 151.320 | 292.225 | 574.035 |
| $\ln x_j$ nhỏ nhất lúc cuối | $-2.42$ | $-3.43$ | $-5.24$ | $-8.77$ | $-15.8$ | $-29.9$ | $-58.1$ | $-114$ | $-227$ |

Hàng thứ hai cho số nhỏ nhất trong $\ln x_1, \ln x_2, \ln x_3$ vào lúc cuối mỗi lượt ghé. Nó thuộc về loài mà nghiệm đã rời trước đó một lượt ghé. Các tỉ số của các độ dài là $1.44, 1.36, 1.47, 1.63, 1.77, 1.87, 1.93, 1.96$. Chúng dần tới $2 = (\alpha - 1)/(1 - \beta)$. Sau đây là một lý do, không phải một chứng minh. Gần $\mathbf{e}_1$, $x_2$ tăng với tốc độ $1 - \beta$ và $x_3$ giảm với tốc độ $\alpha - 1$. Nếu $x_2$ đến ở mức $e^{-L}$, nó cần thời gian $L/(1 - \beta)$ để tăng lên. Trong thời gian ấy, $\ln x_3$ giảm một lượng $L (\alpha - 1)/(1 - \beta)$. Vậy độ sâu, và cùng với nó là thời gian chờ tiếp theo, tăng theo hệ số $(\alpha - 1)/(1 - \beta)$. @exr:lvco-waiting-times yêu cầu các chi tiết. Lượt ghé thứ chín kết thúc tại $t = 1229.740$.

::: figure fig:lvco-times {fig=c23-lvco-times width=0.9}
Các logarit $\ln x_1, \ln x_2, \ln x_3$ với $\alpha = 1.4$ và $\beta = 0.8$, xuất phát từ $(0.3, 0.2, 0.1)$, theo $t$. Lần lượt từng loài ở gần $0$, trong khi các loài khác giảm tới các cực tiểu ngày càng sâu, và thời gian chờ tăng gần gấp đôi.
:::

Với một quần thể thật, một cỡ $e^{-58}$ có nghĩa là tuyệt chủng: mô hình bỏ qua việc số cá thể là số nguyên. @prop:lvco-averages không áp dụng được, vì nghiệm không có cận dưới dương, và @exr:lvco-cyclic-averages gợi ý, bằng một mô hình đơn giản của các lượt ghé, rằng các trung bình theo thời gian của nó không hội tụ. Ta không chứng minh điều này cho chính hệ ấy.

::: pitfall pit:lvco-diagonal (Một điểm xuất phát trên đường chéo)
Phần 3 của @thm:lvco-may-leonard cần điểm xuất phát nằm ngoài đường chéo. Lấy $\alpha = 1.4$ và $\beta = 0.8$ và điểm xuất phát $(0.2, 0.2, 0.2)$. Nghiệm ở lại trên đường chéo và dần tới $\mathbf{x}^* = (0.3125, 0.3125, 0.3125)$, nên $P \to 0.3125^3 = 0.0305$, không phải $0$. Ở đây $\alpha + \beta > 2$ và điểm xuất phát dương, nên chỉ có giả thiết ấy là không thỏa. Theo phần 3, không điểm xuất phát nào nằm ngoài đường chéo dần tới $\mathbf{x}^*$.
:::

::: check chk:lvco-may-leonard
1. Với $\alpha = 0.5$ và $\beta = 1$, phần nào của @thm:lvco-may-leonard áp dụng được, và giới hạn là gì?
2. Với $\alpha = 1.3$ và $\beta = 0.7$, tìm đường cong đóng là tập giới hạn của nghiệm xuất phát từ $(0.5, 0.25, 0.25)$.
3. Với $\alpha = 1.9$ và $\beta = 0.4$, kiểm tra rằng phần 4 áp dụng được, và tính hệ số $(\alpha - 1)/(1 - \beta)$.
:::

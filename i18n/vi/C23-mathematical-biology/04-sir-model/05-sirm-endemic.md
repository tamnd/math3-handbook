---
title: Sự sinh và một mức lưu hành địa phương
source: content/C23-mathematical-biology/04-sir-model/05-sirm-endemic.md
source_hash: "05713109"
translator: agent
reviewed_by: ""
---

Trong mô hình SIR, những người dễ nhiễm cạn dần, và bệnh biến mất. Sự sinh đem lại những người dễ nhiễm mới. Khi đó một bệnh có thể ở lại mãi không, và ở mức nào?

## Mô hình có sự sinh

Giả sử người ta sinh ra với tốc độ $\mu$ và chết với tốc độ $\mu$, nên quần thể giữ không đổi, và mọi trẻ sơ sinh đều dễ nhiễm. Với các tỉ phần $S$ và $I$, mô hình là
$$ S' = \mu - \beta S I - \mu S , \qquad I' = \beta S I - (\gamma + \mu) I , \qquad R_0 = \frac{\beta}{\gamma + \mu} . $$ {#eq:sirm-endemic}
Một người đang nhiễm vẫn ở trạng thái đang nhiễm trong một thời gian trung bình $1/(\gamma + \mu)$ và lây nhiễm cho người khác với tốc độ $\beta$, nên $R_0$ lại là số ca trung bình sinh ra từ một ca. Tỉ phần đã loại khỏi quá trình lây là $1 - S - I$. Mô hình được xét trên tam giác $D = \{ (S, I) : S \ge 0, I \ge 0, S + I \le 1 \}$. Điểm $(1, 0)$ là một điểm cân bằng không có lây nhiễm. Nếu $R_0 > 1$, có một điểm cân bằng thứ hai,
$$ S^* = \frac{1}{R_0} , \qquad I^* = \frac{\mu (R_0 - 1)}{\beta} , $$ {#eq:sirm-endemic-point}
đó là **điểm cân bằng lưu hành**. Nó nằm trong $D$, vì $I^* = \frac{\mu}{\gamma + \mu} (1 - S^*) < 1 - S^*$.

::: theorem thm:sirm-endemic (Dáng điệu toàn cục của mô hình lưu hành địa phương) {lean="none: chứng minh dùng nguyên lý bất biến LaSalle của N4, nguyên lý này chưa có dạng Lean trong bộ sách này"}
Cho $\beta, \gamma, \mu > 0$. Mọi nghiệm của @eq:sirm-endemic xuất phát trong $D$ tồn tại với mọi $t \ge 0$ và nằm lại trong $D$, và $S(t) > 0$ với $t > 0$.

1. Nếu $R_0 \le 1$, mọi nghiệm xuất phát trong $D$ dần tới $(1, 0)$.
2. Nếu $R_0 > 1$, mọi nghiệm xuất phát trong $D_+ = \{ (S, I) \in D : I > 0 \}$ dần tới $(S^*, I^*)$. Mọi nghiệm xuất phát với $I = 0$ giữ $I = 0$ và dần tới $(1, 0)$.
:::

::: proof
*Tính bất biến.* Vế phải là một đa thức, nên có một nghiệm cực đại duy nhất. Trên khoảng của nó, $I$ là nghiệm của một phương trình tuyến tính, nên $I(t) = I(0) e^{\int_0^t (\beta S - \gamma - \mu)}$. Vậy $I(t) > 0$ nếu $I(0) > 0$, và $I = 0$ với mọi $t$ nếu $I(0) = 0$. Tiếp theo, $S$ là nghiệm của $S' = \mu - (\beta I + \mu) S$, nên với $m(t) = e^{\int_0^t (\beta I + \mu)}$,
$$ S(t) = \frac{1}{m(t)} \Big( S(0) + \mu \int_0^t m \Big) > 0 \qquad (t > 0) . $$
Đặt $u = 1 - S - I$. Khi đó $u' = -\mu u + \gamma I \ge -\mu u$ khi $I \ge 0$, nên $(e^{\mu t} u)' \ge 0$ và $u(t) \ge e^{-\mu t} u(0) \ge 0$. Vậy nghiệm nằm lại trong tập compact $D$, và nó tồn tại với mọi $t \ge 0$ theo @thm:exu-blowup.

Dọc theo một nghiệm, $I' = (\gamma + \mu) I (R_0 S - 1)$.

1\. Cho $R_0 \le 1$, $V(S, I) = I$ và $\Omega = D$. Trên $D$ ta có $S \le 1$, nên $\dot V = (\gamma + \mu) I (R_0 S - 1) \le 0$. Nếu $\dot V = 0$ tại một điểm của $D$, thì $I = 0$ hoặc $R_0 S = 1$. Trường hợp thứ hai cần $R_0 = 1$ và $S = 1$, và khi đó $I = 0$ vì $S + I \le 1$. Vậy $E = \{ \dot V = 0 \} \cap D$ là đoạn thẳng $I = 0$, $0 \le S \le 1$. Trên đoạn này $S' = \mu(1 - S)$, nên $S(t) = 1 - (1 - S(0)) e^{-\mu t}$. Nếu $S(0) < 1$, thì $S(t) < 0$ với một $t < 0$ nào đó, nên quỹ đạo đi qua điểm đó không nằm lại trong $E$. Tập con bất biến lớn nhất của $E$ là $M = \{ (1, 0) \}$, và @thm:lyap-lasalle cho phần 1.

2\. Cho $R_0 > 1$. Trên $U = (0, \infty)^2$ đặt
$$ V(S, I) = S - S^* \ln S + I - I^* \ln I . $$
Các điều kiện cân bằng cho $\mu = \beta S^* I^* + \mu S^*$ và $\gamma + \mu = \beta S^*$. Vậy $S' = \mu(S^* - S) + \beta(S^* I^* - S I)$ và $I' = \beta I (S - S^*)$. Khi đó
$$ \dot V = \frac{S - S^*}{S} S' + (I - I^*) \beta (S - S^*) = -\frac{\mu (S - S^*)^2}{S} + \beta (S - S^*) \Big( \frac{S^* I^*}{S} - I^* \Big) , $$
và do đó
$$ \dot V = -(\mu + \beta I^*) \frac{(S - S^*)^2}{S} \le 0 . $$
Cho $\boldsymbol\xi \in D_+$, và đặt $\boldsymbol\xi_1 = \varphi_1(\boldsymbol\xi)$. Khi đó $\boldsymbol\xi_1$ có $S, I > 0$. Đặt $\Omega = \{ \mathbf{x} \in D : S > 0, I > 0, V(\mathbf{x}) \le V(\boldsymbol\xi_1) \}$. Hàm $x - c \ln x$ với $c > 0$ bị chặn dưới trên $(0, 1]$ và dần tới $+\infty$ khi $x \to 0$. Vậy $\Omega$ giữ một khoảng cách dương tới các trục, và nó đóng và bị chặn, do đó compact. Nó bất biến dương, vì $D$ bất biến dương, $S$ và $I$ luôn dương, và $V$ không tăng. Tập $E$ nơi $\dot V = 0$ là phần của $\Omega$ trên đường thẳng $S = S^*$. Một nghiệm nằm lại trên đường thẳng này có $S' = 0$, nên $\mu - \beta S^* I - \mu S^* = 0$ và $I = I^*$. Vậy $M = \{ (S^*, I^*) \}$, và @thm:lyap-lasalle cho $\varphi_t(\boldsymbol\xi_1) \to (S^*, I^*)$. Một điểm xuất phát với $I(0) = 0$ giữ $I = 0$, và khi đó $S \to 1$ như trong phần 1.
:::

Theo tiêu đề, một bài báo của Korobeinikov cho các hàm Lyapunov của mô hình SEIR và mô hình SEIS; chúng tôi chưa mở bài báo này [@korobeinikov2004]. Sai khác các hằng số, $V$ là hàm @eq:lvco-volterra-function của Mục 2.6 cho các loài cạnh tranh.

## Các dao động gần mức lưu hành địa phương

::: proposition prop:sirm-period (Chu kỳ của các dao động) {lean="none: các trị riêng tường minh, nhưng sự hút dùng định lý tuyến tính hóa của N4, định lý này chưa có dạng Lean trong bộ sách này"}
Cho $R_0 > 1$, và đặt $\omega^2 = \mu(\gamma + \mu)(R_0 - 1) - \mu^2 R_0^2 / 4$. Nếu $\omega^2 > 0$, ma trận Jacobi của @eq:sirm-endemic tại $(S^*, I^*)$ có các trị riêng $-\mu R_0 / 2 \pm i \omega$. Các nghiệm của hệ tuyến tính hóa quay quanh điểm cân bằng với chu kỳ $T = 2\pi/\omega$, và chúng co lại theo thừa số $e^{-\mu R_0 t / 2}$. Đặt $T_0 = 2\pi / \sqrt{\mu(\gamma + \mu)(R_0 - 1)}$. Nếu $\mu \to 0$ trong khi $\gamma$ và $R_0$ giữ cố định, thì $\omega^2 > 0$ với $\mu$ nhỏ, và $T / T_0 \to 1$.
:::

::: proof
Tại $(S^*, I^*)$ ta có $\beta I^* = \mu(R_0 - 1)$ và $\beta S^* = \gamma + \mu$. Vậy
$$ J = \begin{pmatrix} -\beta I^* - \mu & -\beta S^* \\ \beta I^* & \beta S^* - \gamma - \mu \end{pmatrix} = \begin{pmatrix} -\mu R_0 & -(\gamma + \mu) \\ \mu (R_0 - 1) & 0 \end{pmatrix} . $$
Vết là $-\mu R_0$ và định thức là $\mu(\gamma + \mu)(R_0 - 1)$. Các trị riêng là $-\mu R_0/2 \pm \sqrt{\mu^2 R_0^2/4 - \mu(\gamma + \mu)(R_0 - 1)}$, tức là $-\mu R_0/2 \pm i\omega$. Các nghiệm thực của $\mathbf{y}' = J \mathbf{y}$ là $e^{-\mu R_0 t/2}(\mathbf{a} \cos \omega t + \mathbf{b} \sin \omega t)$ với các vectơ hằng $\mathbf{a}$, $\mathbf{b}$. Cuối cùng $\omega^2 / (\mu(\gamma + \mu)(R_0 - 1)) = 1 - \mu R_0^2 / (4(\gamma + \mu)(R_0 - 1))$, và giá trị này dần tới $1$ khi $\mu \to 0$.
:::

Mệnh đề là một phát biểu về hệ tuyến tính. Theo @thm:lzn-attracting, các nghiệm của @eq:sirm-endemic gần $(S^*, I^*)$ tiến tới điểm đó nhanh ít nhất bằng $e^{-\nu t}$, với mỗi $\nu < \mu R_0 / 2$.

::: example ex:sirm-measles (Các số có cỡ như ở bệnh sởi)
Hethcote cho các số này. Thời gian lây nhiễm trung bình của bệnh sởi là khoảng một tuần, và tuổi thọ trung bình ở Hoa Kỳ là khoảng 75 năm [@hethcote2000, pages 603 and 608]. Các ước lượng của $R_0$ cho bệnh sởi là khoảng 16 [@hethcote2000, page 612]. Lấy $\gamma = 1/7$ và $\mu = 1/(75 \cdot 365)$ mỗi ngày, và $R_0 = 16$. Khi đó $S^* = 1/16$, và $\omega^2 = 7.830 \cdot 10^{-5} - 8.5 \cdot 10^{-8}$ trên ngày bình phương. Chu kỳ là $T = 710.5$ ngày, tức là $1.95$ năm, và $T_0$ cho $1.945$ năm. Các dao động co lại còn một nửa trong $2 \ln 2 / (\mu R_0)$, tức là $6.5$ năm. Vậy mô hình cho các dao động khoảng hai năm, tắt dần trong vài thập kỷ. Nó không giải thích các dao động kéo dài.
:::

@fig:sirm-endemic cho thấy một đường xoắn ốc cho các số giả định với tuổi thọ ngắn, ở đó dễ thấy các dao động.

::: figure fig:sirm-endemic {fig=c23-sirm-endemic panels=2 width=1.0}
Mô hình @eq:sirm-endemic với các số giả định $\gamma = 1$, $\mu = 0.05$ và $\beta = 4.2$, nên $R_0 = 4$, xuất phát từ $S = 0.6$, $I = 0.01$. Hình (a) cho thấy $I$ theo $t$, với các dao động chu kỳ $T = 16.36$ quanh $I^* = 0.0357$ (nét đứt). Hình (b) cho thấy quỹ đạo trong mặt phẳng, một đường xoắn ốc đi vào $(S^*, I^*) = (0.25, 0.0357)$.
:::

::: pitfall pit:sirm-axis (Các điểm xuất phát trên trục)
Hàm $V$ của chứng minh không được định nghĩa ở nơi $S = 0$ hoặc $I = 0$. Một điểm xuất phát với $S = 0$ không gây hại, vì $S > 0$ ngay sau đó. Một điểm xuất phát với $I = 0$ vẫn không có lây nhiễm, nên với $R_0 > 1$ điểm cân bằng lưu hành không hút toàn bộ $D$.
:::

::: check chk:sirm-endemic
1. Tìm $S^*$ và $I^*$ với $\beta = 3$, $\gamma = 1$ và $\mu = 0.5$.
2. Chứng minh rằng $(1, 0)$ không ổn định khi $R_0 > 1$, từ định lý và từ ma trận Jacobi tại $(1, 0)$.
3. Vì sao chứng minh của phần 2 bắt đầu tập $\Omega$ tại $\varphi_1(\boldsymbol\xi)$ mà không tại $\boldsymbol\xi$?
:::

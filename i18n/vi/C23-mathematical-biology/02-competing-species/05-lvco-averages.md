---
title: Trung bình và điểm cân bằng trong
source: content/C23-mathematical-biology/02-competing-species/05-lvco-averages.md
source_hash: "bd90e24b"
translator: agent
reviewed_by: ""
---

Trong các chu trình Lotka-Volterra của @thm:phpl-lotka-volterra, các trung bình trên một chu kỳ là các tọa độ của điểm cân bằng. Điều này có đúng với $n$ loài, và với các nghiệm không tuần hoàn không? Và điều gì xảy ra khi không có điểm cân bằng nào mà mọi loài đều có mặt? Mục này trả lời cả hai câu hỏi cho một dạng tổng quát của các phương trình.

## Hệ tổng quát

::: definition def:lvco-general (Hệ Lotka-Volterra của $n$ loài) {lean="none: một định nghĩa của mô hình, không có mệnh đề nào để kiểm tra"}
Cho $\mathbf{r} \in \mathbb{R}^n$ và cho $A = (a_{ij})$ là một ma trận thực $n \times n$. Hệ Lotka-Volterra với các tốc độ tăng trưởng $\mathbf{r}$ và ma trận tương tác $A$ là
$$ x_i' = x_i \Big( r_i + \sum_{j=1}^{n} a_{ij} x_j \Big) = x_i \big( \mathbf{r} + A \mathbf{x} \big)_i , \qquad i = 1, \dots, n . $$ {#eq:lvco-general}
Một **điểm cân bằng trong** là một điểm $\mathbf{x}^*$ với $x_i^* > 0$ với mọi $i$ và $\mathbf{r} + A \mathbf{x}^* = \mathbf{0}$. Ta viết $\mathbf{x} > \mathbf{0}$ khi $x_i > 0$ với mọi $i$, và $\mathbb{R}^n_{>0} = \{ \mathbf{x} : \mathbf{x} > \mathbf{0} \}$ cho góc tọa độ mở.
:::

[[lotka-volterra-system|Hệ Lotka-Volterra]] của N4 là trường hợp $n = 2$ với $\mathbf{r} = (a, -c)$ và $A = \begin{pmatrix} 0 & -b \\ d & 0 \end{pmatrix}$. Hai loài cạnh tranh @eq:lvco-competition là trường hợp $\mathbf{r} = (1, \rho)$ và $A = \begin{pmatrix} -1 & -a \\ -\rho b & -\rho \end{pmatrix}$. Vế phải là một đa thức, nên trường có một dòng. Mỗi mặt $\{ x_i = 0 \}$ là bất biến, nên một nghiệm xuất phát trong $\mathbb{R}^n_{>0}$ ở lại trong $\mathbb{R}^n_{>0}$: như ở Bước 2 của chứng minh @thm:lvco-exclusion, $x_i(t) = x_i(0) \exp \big( \int_0^t (\mathbf{r} + A \mathbf{x})_i \big)$.

## Trung bình theo thời gian

Với một nghiệm $\mathbf{x}$ tồn tại trên $[0, T]$, ta viết $\mathbf{z}(T) = \frac1T \int_0^T \mathbf{x}(t) \, dt$ cho vectơ các trung bình theo thời gian của nó.

::: proposition prop:lvco-averages (Trung bình theo thời gian) {lean="none: Mathlib có tích phân và hàm logarit, nhưng chưa có mệnh đề nào về các hệ này"}
Cho $\mathbf{x}$ là một nghiệm của @eq:lvco-general tồn tại với mọi $t \ge 0$, và giả sử có các số $0 < \delta \le M$ sao cho $\delta \le x_i(t) \le M$ với mọi $i$ và mọi $t \ge 0$.

1. Mọi điểm giới hạn của $\mathbf{z}(T)$ khi $T \to \infty$ đều là một điểm cân bằng trong, có mọi tọa độ thuộc $[\delta, M]$.
2. Nếu $A$ khả nghịch, thì $\mathbf{z}(T) \to \mathbf{x}^* = -A^{-1} \mathbf{r}$, và $\mathbf{x}^*$ là một điểm cân bằng trong.
:::

::: proof
Chia phương trình của $x_i$ cho $x_i$, lấy tích phân trên $[0, T]$ và chia cho $T$:
$$ \frac{\ln x_i(T) - \ln x_i(0)}{T} = r_i + \big( A \mathbf{z}(T) \big)_i . $$
Vế trái nằm giữa $(\ln \delta - \ln M)/T$ và $(\ln M - \ln \delta)/T$, nên nó dần tới $0$. Do đó $\mathbf{r} + A \mathbf{z}(T) \to \mathbf{0}$. Mỗi tọa độ của $\mathbf{z}(T)$ là một trung bình của các số trong $[\delta, M]$, nên $\mathbf{z}(T) \in [\delta, M]^n$, một tập compact. Cho $\bar{\mathbf{z}}$ là một điểm giới hạn, $\mathbf{z}(T_k) \to \bar{\mathbf{z}}$. Khi đó $\bar{\mathbf{z}} \in [\delta, M]^n$ và $\mathbf{r} + A \bar{\mathbf{z}} = \mathbf{0}$, đó là phần 1. Nếu $A$ khả nghịch, nghiệm duy nhất của $\mathbf{r} + A \mathbf{z} = \mathbf{0}$ là $-A^{-1} \mathbf{r}$. Vậy hàm bị chặn $\mathbf{z}$ chỉ có một điểm giới hạn, và nó hội tụ về điểm ấy.
:::

::: example ex:lvco-cycle-averages (Trung bình dọc theo một chu trình)
Lấy $x' = x(1 - y)$, $y' = y(x - 1)$, hệ của @def:phpl-lotka-volterra với $a = b = c = d = 1$. Ở đây $\mathbf{r} = (1, -1)$ và $A = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$, nên $\mathbf{x}^* = (1, 1)$. Quỹ đạo xuất phát từ $(2, 1)$ là một đường cong đóng trong $\mathbb{R}^n_{>0}$ theo @thm:phpl-lotka-volterra, nên nó có các cận $\delta$ và $M$. Chương trình tìm được chu kỳ $6.6085$. Trên một chu kỳ, các trung bình là $1.000003$ và $1.000000$; các giá trị chính xác là $1$ và $1$ theo @eq:phpl-lv-averages. Trên $[0, 10]$ chúng là $0.963655$ và $1.149097$, và trên $[0, 100]$ chúng là $1.006526$ và $1.004266$. Chứng minh cho thấy vì sao sai số giảm như $1/T$: $\mathbf{z}(T) - \mathbf{x}^*$ bằng $A^{-1}$ nhân với vectơ các vế trái, và mỗi vế trái có độ lớn không quá $(\ln M - \ln \delta)/T$.
:::

::: pitfall pit:lvco-average-lower-bound (Một loài bị chết hết)
Cận dưới $\delta$ là cần thiết. Lấy hai loài cạnh tranh với $a = 0.5$, $b = 1.5$ và $\rho = 1$. Ma trận $A = \begin{pmatrix} -1 & -0.5 \\ -1.5 & -1 \end{pmatrix}$ có định thức $0.25 \ne 0$, và $-A^{-1}\mathbf{r} = (2, -2)$, không thuộc $\mathbb{R}^n_{>0}$. Mọi nghiệm xuất phát từ $\mathbb{R}^n_{>0}$ đều bị chặn và dương, và theo @thm:lvco-two-competitors nó dần tới $(1, 0)$, nên các trung bình của nó dần tới $(1, 0)$, không phải tới $(2, -2)$. Chỉ có cận dưới là không thỏa, vì $y(t) \to 0$.
:::

## Không có điểm cân bằng trong

Chứng minh phần 1 của @prop:lvco-averages cho thấy nhiều hơn thế. Nếu một nghiệm luôn nằm giữa hai cận dương, thì có một điểm cân bằng trong. Vậy nếu không có điểm cân bằng trong nào, nghiệm không thể luôn tránh xa các mặt. Bổ đề và định lý sau đây làm cho điều này chính xác.

::: lemma lem:lvco-separation (Một tổng các logarit giảm) {lean="none: Mathlib có định lý tách các tập lồi, nhưng chưa có mệnh đề nào về các hệ này"}
Giả sử $\mathbf{r} + A \mathbf{x} \ne \mathbf{0}$ với mọi $\mathbf{x} \in \mathbb{R}^n_{>0}$. Khi đó có một $\mathbf{c} \in \mathbb{R}^n$ với
$$ \mathbf{c}^{\mathsf T} ( \mathbf{r} + A \mathbf{x} ) < 0 \qquad \text{với mọi } \mathbf{x} \in \mathbb{R}^n_{>0} . $$
:::

::: proof
Trường hợp 1: $\mathbf{r}$ không thuộc ảnh của $A$. Gọi $\mathbf{u}$ là hình chiếu trực giao của $\mathbf{r}$ lên ảnh của $A$, và đặt $\mathbf{c} = \mathbf{u} - \mathbf{r} \ne \mathbf{0}$. Khi đó $\mathbf{c}$ trực giao với ảnh, nên $\mathbf{c}^{\mathsf T} A = \mathbf{0}$. Ngoài ra $\mathbf{c}^{\mathsf T} \mathbf{r} = \mathbf{c}^{\mathsf T} (\mathbf{u} - \mathbf{c}) = -\lvert \mathbf{c} \rvert^2$, vì $\mathbf{c}^{\mathsf T} \mathbf{u} = 0$. Vậy $\mathbf{c}^{\mathsf T}(\mathbf{r} + A\mathbf{x}) = -\lvert \mathbf{c} \rvert^2 < 0$ với mọi $\mathbf{x}$.

Trường hợp 2: $\mathbf{r} = -A \mathbf{b}_0$ với một $\mathbf{b}_0 \in \mathbb{R}^n$ nào đó. Khi đó tập nghiệm của $\mathbf{r} + A\mathbf{x} = \mathbf{0}$ là $E = \mathbf{b}_0 + \ker A$. Nó lồi và khác rỗng, $\mathbb{R}^n_{>0}$ mở, lồi và khác rỗng, và $E \cap \mathbb{R}^n_{>0}$ rỗng theo giả thiết. Theo @thm:hahn-separation-open trong không gian định chuẩn $\mathbb{R}^n$, có một phiếm hàm tuyến tính $f$ và một số $\gamma$ với
$$ f(\mathbf{x}) < \gamma \le f(\mathbf{e}) \qquad \text{với mọi } \mathbf{x} \in \mathbb{R}^n_{>0} , \ \mathbf{e} \in E . $$
Cho $\mathbf{k} \in \ker A$. Khi đó $f(\mathbf{b}_0 + s \mathbf{k}) = f(\mathbf{b}_0) + s f(\mathbf{k}) \ge \gamma$ với mọi số thực $s$, nên $f(\mathbf{k}) = 0$. Viết $f(\mathbf{x}) = \mathbf{w}^{\mathsf T} \mathbf{x}$. Khi đó $\mathbf{w}$ trực giao với $\ker A$, và phần bù trực giao của $\ker A$ là ảnh của $A^{\mathsf T}$. Vậy $\mathbf{w} = A^{\mathsf T} \mathbf{c}$ với một $\mathbf{c}$ nào đó, và $f(\mathbf{x}) = \mathbf{c}^{\mathsf T} A \mathbf{x}$. Do đó, với $\mathbf{x} \in \mathbb{R}^n_{>0}$,
$$ \mathbf{c}^{\mathsf T} ( \mathbf{r} + A \mathbf{x} ) = \mathbf{c}^{\mathsf T} A \mathbf{x} - \mathbf{c}^{\mathsf T} A \mathbf{b}_0 = f(\mathbf{x}) - f(\mathbf{b}_0) \le f(\mathbf{x}) - \gamma < 0 . $$
:::

Phép tách diễn ra trong không gian của các $\mathbf{x}$, không phải trong không gian của các giá trị $\mathbf{r} + A\mathbf{x}$. Tập $\{ \mathbf{r} + A \mathbf{x} : \mathbf{x} \in \mathbb{R}^n_{>0} \}$ không chứa $\mathbf{0}$, nhưng nó chỉ mở khi $A$ khả nghịch. Với $A$ suy biến, nó nằm trong một không gian con afin thực sự, và một phép tách ở đó cần một lập luận riêng.

::: theorem thm:lvco-no-inner-equilibrium (Không có điểm cân bằng trong) {lean="none: Mathlib có tập giới hạn và định lý tách các tập lồi, nhưng chưa có mệnh đề nào về các hệ này"}
Giả sử @eq:lvco-general không có điểm cân bằng trong. Cho $\mathbf{x}(0) \in \mathbb{R}^n_{>0}$, và cho nghiệm của nó tồn tại với mọi $t \ge 0$. Khi đó $\omega(\mathbf{x}(0))$ không chứa điểm nào của $\mathbb{R}^n_{>0}$. Nếu nghiệm còn bị chặn, thì $\min_i x_i(t) \to 0$ khi $t \to \infty$.
:::

::: proof
Lấy $\mathbf{c}$ từ @lem:lvco-separation, và đặt $V(\mathbf{x}) = \sum_i c_i \ln x_i$ trên $\mathbb{R}^n_{>0}$. Nghiệm ở lại trong $\mathbb{R}^n_{>0}$, và
$$ \frac{d}{dt} V(\mathbf{x}(t)) = \sum_i c_i \frac{x_i'}{x_i} = \mathbf{c}^{\mathsf T} \big( \mathbf{r} + A \mathbf{x}(t) \big) < 0 . $$
Vậy $V$ giảm ngặt dọc theo mọi nghiệm trong $\mathbb{R}^n_{>0}$. Ta viết $\varphi$ cho dòng.

Giả sử $\mathbf{p} \in \omega(\mathbf{x}(0)) \cap \mathbb{R}^n_{>0}$, với $\varphi_{t_k}(\mathbf{x}(0)) \to \mathbf{p}$ và $t_k \to \infty$. Vì $V$ liên tục trên $\mathbb{R}^n_{>0}$, nên $V(\varphi_{t_k}(\mathbf{x}(0))) \to V(\mathbf{p})$. Một hàm giảm có các giá trị này tại các thời điểm $t_k$ thì giảm về $V(\mathbf{p})$, nên $V(\mathbf{x}(t)) > V(\mathbf{p})$ với mọi $t \ge 0$. Chọn $\eta > 0$ sao cho nghiệm xuất phát từ $\mathbf{p}$ tồn tại trên $[0, \eta]$ trong $\mathbb{R}^n_{>0}$. Khi đó $V(\varphi_\eta(\mathbf{p})) < V(\mathbf{p})$. Dòng liên tục (@prop:dep-flow-continuous), nên
$$ V \big( \varphi_{t_k + \eta}(\mathbf{x}(0)) \big) = V \big( \varphi_\eta ( \varphi_{t_k}(\mathbf{x}(0)) ) \big) \to V(\varphi_\eta(\mathbf{p})) < V(\mathbf{p}) . $$
Nhưng vế trái lớn hơn $V(\mathbf{p})$ với mọi $k$, điều này sai. Vậy $\omega(\mathbf{x}(0))$ và $\mathbb{R}^n_{>0}$ rời nhau.

Bây giờ cho nghiệm bị chặn. Nó ở lại trong một hộp compact $[0, M]^n$, nên theo @lem:lyap-limit-set tập $\omega(\mathbf{x}(0))$ khác rỗng và khoảng cách từ $\mathbf{x}(t)$ tới nó dần tới $0$. Mỗi điểm $\mathbf{q}$ của nó nằm trong hộp và không nằm trong $\mathbb{R}^n_{>0}$, nên $q_j = 0$ với một $j$ nào đó, và khi đó $\min_i x_i(t) \le x_j(t) \le \lvert \mathbf{x}(t) - \mathbf{q} \rvert$. Lấy cận dưới đúng theo $\mathbf{q}$. Khi đó $\min_i x_i(t)$ không vượt quá khoảng cách từ $\mathbf{x}(t)$ tới $\omega(\mathbf{x}(0))$, và khoảng cách này dần tới $0$.
:::

::: example ex:lvco-no-inner (Hai loài không có điểm cân bằng trong)
Lấy $x' = x(1 - x - y)$ và $y' = y(0.5 - x - y)$. Cả hai loài đều bị mọi cá thể gây hại như nhau, và loài thứ nhất tăng nhanh hơn. Ở đây $A = \begin{pmatrix} -1 & -1 \\ -1 & -1 \end{pmatrix}$ suy biến, ảnh của nó là đường thẳng sinh bởi $(1, 1)$, và $\mathbf{r} = (1, 0.5)$ không nằm trên đường ấy. Vậy không có điểm cân bằng trong, và Trường hợp 1 của chứng minh @lem:lvco-separation áp dụng được. Hình chiếu của $\mathbf{r}$ là $\mathbf{u} = (0.75, 0.75)$, nên $\mathbf{c} = (-0.25, 0.25)$ và $\mathbf{c}^{\mathsf T}(\mathbf{r} + A\mathbf{x}) = -0.125$. Nhân với $4$:
$$ \frac{d}{dt} \ln \frac{y}{x} = -0.5 , \qquad \frac{y(t)}{x(t)} = \frac{y(0)}{x(0)} e^{-t/2} . $$
Tổng $s = x + y$ có $s' \le s(1 - s)$, nên nghiệm bị chặn, và $y \to 0$.
:::

::: pitfall pit:lvco-unbounded (Tăng trưởng không giới hạn)
Khẳng định thứ hai của @thm:lvco-no-inner-equilibrium cần một nghiệm bị chặn. Lấy $n = 1$, $r = 1$ và $A = 0$, sao cho $x' = x$. Không có điểm cân bằng trong, vì $1 + 0 \cdot x \ne 0$. Nghiệm $x(t) = x(0) e^t$ có tập giới hạn $\omega$ rỗng, nên khẳng định thứ nhất đúng, nhưng $x(t) \to \infty$ và không loài nào chết. Ở đây chỉ có tính bị chặn là không thỏa.
:::

::: check chk:lvco-averages
1. Một nghiệm của @eq:lvco-general với $n = 3$ ở lại trong $[0.1, 5]^3$, và $A$ khả nghịch với $-A^{-1}\mathbf{r} = (1, 2, -1)$. Điều gì sai ở đây?
2. Trong @ex:lvco-no-inner, đổi $\mathbf{r}$ thành $(1, 1)$. Bây giờ có điểm cân bằng trong không, và $A$ có khả nghịch không?
3. Vì sao chứng minh của @thm:lvco-no-inner-equilibrium cần dòng liên tục, chứ không chỉ cần $V$ liên tục?
:::

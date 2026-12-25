---
title: "Đạo hàm của exp"
source: content/G12-lie-groups/02-exponential-map/03-gexp-derivative.md
source_hash: "1df36bff"
translator: agent
reviewed_by: ""
---

Với một đường cong các ma trận, quy tắc dây chuyền gợi ý $\frac{d}{dt} e^{X(t)} = e^{X(t)} X'(t)$. Nói chung điều này sai, vì $X(t)$ và $X'(t)$ không nhất thiết giao hoán. Công thức đúng chứa các móc của $X$ với $X'$.

## Vận tốc trái

Vận tốc $g'(t)$ của một đường cong trong $G$ nằm trong không gian tiếp xúc tại $g(t)$. Ta đưa nó về $e$ bằng một phép tịnh tiến trái. [Vận tốc trái]{.idx} của $g$ là đường cong $g^{-1} g' = d(L_{g(t)^{-1}}) \, g'(t)$ trong $\mathfrak{g}$. Với một nhóm ma trận, nó là tích của các ma trận $g(t)^{-1}$ và $g'(t)$.

::: lemma lem:gexp-left-velocity (Các quy tắc cho vận tốc trái) {lean="none: phát biểu dùng vận tốc trái của một đường cong trong một nhóm Lie, mà thư viện này chưa định nghĩa"}
Cho $g$ và $h$ là các đường cong trơn trong $G$, xác định trên cùng một khoảng.

1. Vận tốc trái của $gh$ là $\operatorname{Ad}(h^{-1})(g^{-1} g') + h^{-1} h'$.
2. Vận tốc trái của $g^{-1}$ là $-\operatorname{Ad}(g)(g^{-1} g')$.
3. Nếu $g$ và $h$ có cùng vận tốc trái và $g(t_0) = h(t_0)$ với một $t_0$ thì $g = h$.
:::

::: proof
1. Đạo hàm của phép nhân cho $(gh)' = d(R_h) g' + d(L_g) h'$. Áp dụng $d(L_{(gh)^{-1}}) = d(L_{h^{-1}}) \, d(L_{g^{-1}})$. Số hạng thứ hai trở thành $h^{-1} h'$. Các phép tịnh tiến trái và phải giao hoán, nên số hạng thứ nhất trở thành $d(L_{h^{-1}}) \, d(R_h) (g^{-1} g')$. Đó là $\operatorname{Ad}(h^{-1})(g^{-1} g')$.
2. Đường cong $g g^{-1}$ là hằng. Theo phần 1, $0 = \operatorname{Ad}(g)(g^{-1} g') + u$, ở đó $u$ là vận tốc trái của $g^{-1}$.
3. Theo các phần 1 và 2, vận tốc trái của $g h^{-1}$ là $\operatorname{Ad}(h)(g^{-1} g') - \operatorname{Ad}(h)(h^{-1} h') = 0$. Vậy $g h^{-1}$ là hằng. Giá trị của nó tại $t_0$ là $e$.
:::

## Công thức

Cho $\beta$ là chuỗi lũy thừa
$$ \beta(z) = \frac{1 - e^{-z}}{z} = \sum_{k \ge 0} \frac{(-1)^k z^k}{(k + 1)!} = 1 - \frac{z}{2} + \frac{z^2}{6} - \frac{z^3}{24} + \cdots . $$ {#eq:gexp-beta}
Nó hội tụ với mọi $z \in \mathbb{C}$, với $\beta(0) = 1$. Với một ánh xạ tuyến tính $A \colon \mathfrak{g} \to \mathfrak{g}$, ta viết $\beta(A)$ cho tổng của chuỗi tại $A$. Thương $(1 - e^{-A})/A$ là một tên cho nó, và $A$ không nhất thiết khả nghịch.

::: theorem thm:gexp-derivative (Đạo hàm của ánh xạ mũ) {lean="none: Mathlib không có ánh xạ mũ của một nhóm Lie"}
Cho $X(t)$ là một đường cong trơn trong $\mathfrak{g}$. Vận tốc trái của $\exp X(t)$ là
$$ \beta(\operatorname{ad} X) \, X' = X' - \tfrac{1}{2} [X, X'] + \tfrac{1}{6} [X, [X, X']] - \cdots . $$ {#eq:gexp-derivative}
Vậy **đạo hàm của ánh xạ mũ** tại $X \in \mathfrak{g}$ là $d\exp_X = d(L_{\exp X}) \circ \beta(\operatorname{ad} X)$.
:::

::: proof
Với $Z \in \mathfrak{g}$, cho $\Lambda(Z) = d(L_{\exp(-Z)}) \circ d\exp_Z$, một ánh xạ tuyến tính từ $\mathfrak{g}$ đến $\mathfrak{g}$. Nó phụ thuộc liên tục vào $Z$, và $\Lambda(0) = 1$ theo @prop:lgp-exp-local. Vận tốc trái của $\exp Z(t)$ là $\Lambda(Z) Z'$. Ta phải chứng minh rằng $\Lambda(X) = \beta(\operatorname{ad} X)$.

Cố định $t$ và một số nguyên $m \ge 1$, và cho $h = \exp(X/m)$. Vận tốc trái của nó là $u = \Lambda(X/m) X'/m$. Bây giờ $\exp X = h^m$. Phần 1 của @lem:gexp-left-velocity, dùng $m - 1$ lần, cho vận tốc trái của $h^m$:
$$ \Lambda(X) X' = \sum_{i = 0}^{m - 1} \operatorname{Ad}(h^{-i}) u = \frac{1}{m} \sum_{i = 0}^{m - 1} e^{-(i/m) \operatorname{ad} X} \, \Lambda(X/m) X' , $$
vì $\operatorname{Ad}(h^{-i}) = e^{-(i/m) \operatorname{ad} X}$ theo @eq:gexp-ad. Cho $m \to \infty$. Khi đó $\Lambda(X/m) X' \to X'$, và tổng là một tổng Riemann với các số hạng bị chặn. Vậy
$$ \Lambda(X) X' = \int_0^1 e^{-s \operatorname{ad} X} X' \, ds = \sum_{k \ge 0} \frac{(-1)^k}{(k + 1)!} (\operatorname{ad} X)^k X' = \beta(\operatorname{ad} X) X' . $$
:::

Một thay đổi của $X$ tác động lên mỗi thừa số trong $m$ thừa số của $h^m$, các thừa số ở bên phải nó lấy liên hợp của nó, và tích phân là trung bình của các liên hợp này. Nếu ta đưa vận tốc về $e$ bằng một phép tịnh tiến phải thì ta phải áp dụng $\operatorname{Ad}(\exp X) = e^{\operatorname{ad} X}$ vào @eq:gexp-derivative. Kết quả là
$$ \frac{e^{\operatorname{ad} X} - 1}{\operatorname{ad} X} \, X' = X' + \tfrac{1}{2} [X, X'] + \tfrac{1}{6} [X, [X, X']] + \cdots . $$ {#eq:gexp-right-derivative}

::: pitfall pit:gexp-chain-rule (Quy tắc dây chuyền cho exp)
Công thức $\frac{d}{dt} e^{X(t)} = e^{X(t)} X'(t)$ đúng nếu $[X(t), X'(t)] = 0$, chẳng hạn với $X(t) = tA$. Nói chung có một phần hiệu chỉnh (@fig:gexp-derivative), và dấu của nó phụ thuộc vào phía mà vận tốc được đưa về.
:::

::: figure fig:gexp-derivative {fig=g12-gexp-derivative width=1.0}
Một đường cong trong đại số Lie của các ánh xạ $x \mapsto ax + b$ (bên trái) và ảnh của nó qua $\exp$ (bên phải). Các tọa độ $x$ và $a$ hướng lên trên. Tại điểm được đánh dấu, mũi tên nét liền ở bên phải là vận tốc của $\exp X(t)$. Mũi tên nét đứt là $d(L_{\exp X}) X'$, vectơ mà quy tắc dây chuyền sai sẽ cho.
:::

## Nơi exp không phải là một vi phôi địa phương

::: corollary cor:gexp-regular (Các điểm chính quy của ánh xạ mũ) {lean="none: Mathlib không có ánh xạ mũ của một nhóm Lie"}
Cho $X \in \mathfrak{g}$. Ánh xạ $\exp$ là một vi phôi địa phương tại $X$ đúng khi không có trị riêng nào của $\operatorname{ad} X$ trên $\mathfrak{g} \otimes \mathbb{C}$ là $2\pi i k$ với một số nguyên $k \ne 0$.
:::

::: proof
Theo định lý và định lý hàm ngược (@thm:tgt-inverse-function), $\exp$ là một vi phôi địa phương tại $X$ đúng khi $\beta(\operatorname{ad} X)$ khả nghịch. Trên $\mathbb{C}$ có một cơ sở mà trong đó $\operatorname{ad} X$ là tam giác trên, với các trị riêng $\lambda_1, \dots, \lambda_n$ của nó trên đường chéo. Khi đó $\beta(\operatorname{ad} X)$ là tam giác trên với đường chéo $\beta(\lambda_1), \dots, \beta(\lambda_n)$. Ở đây $\beta(0) = 1$, và với $\lambda \ne 0$ ta có $\beta(\lambda) = 0$ đúng khi $e^{-\lambda} = 1$.
:::

::: example ex:gexp-axb (Các ánh xạ $ax + b$)
Cho $G$ là nhóm các ánh xạ $x \mapsto ax + b$ với $a > 0$, và viết $(x, y)$ cho phần tử $x \, \partial/\partial a + y \, \partial/\partial b$ của $\mathfrak{g} = T_{(1, 0)} G$. Theo @eq:lgp-affine, nhóm con một tham số $(a(t), b(t))$ của $(x, y)$ là nghiệm của $a' = ax$ và $b' = ay$. Vậy $a = e^{tx}$, và
$$ \exp(x, y) = \Big( e^x, \; y \, \frac{e^x - 1}{x} \Big) , $$ {#eq:gexp-axb}
ở đó thương là $1$ tại $x = 0$. Móc là $[(x, y), (x', y')] = (0, xy' - yx')$ (@ex:gliea-ad-affine), nên $\operatorname{ad}(x, y)$ có các trị riêng $0$ và $x$. Chúng là số thực, nên $\exp$ là một vi phôi địa phương ở mọi nơi.
:::

::: example ex:gexp-su2 (Các mặt cầu trong $\mathfrak{su}(2)$)
Lấy cơ sở $X_1, X_2, X_3$ của $\mathfrak{su}(2)$ với các móc @eq:lgp-so3-brackets, và cho $X = \sum a_i X_i$ với $\theta = |\mathbf{a}| > 0$. Khi đó $\operatorname{ad} X$ là ánh xạ $\mathbf{y} \mapsto \mathbf{a} \times \mathbf{y}$, với các trị riêng $0$ và $\pm i\theta$. Vậy các điểm mà $\exp$ không phải là một vi phôi địa phương đúng là các mặt cầu $\theta = 2\pi k$ với $k = 1, 2, \dots$. Ma trận thỏa mãn $X^2 = -\frac{\theta^2}{4} I$, và chuỗi của $e^X$ cho
$$ \exp X = \cos\tfrac{\theta}{2} \, I + \tfrac{2}{\theta} \sin\tfrac{\theta}{2} \, X . $$ {#eq:gexp-su2}
Cả mặt cầu $\theta = 2\pi$ đi đến điểm $-I$ (@fig:gexp-singular). Các vectơ dọc theo mặt cầu nằm trong hạt nhân của $d\exp_X$. Bán kính đi qua $X$ là một phần của một nhóm con một tham số, và nhóm con này có vận tốc khác $0$. Vậy $d\exp_X$ có hạng $1$ ở đó. Trên quả cầu mở $\theta < 2\pi$, ánh xạ là một song ánh lên $SU(2) \setminus \{-I\}$. Vết của $g = \exp X$ cho $\theta$. Ma trận $g - \cos\tfrac{\theta}{2} \, I$ là phản Hermite có vết $0$, và theo @eq:gexp-su2 nó cho $X$. Vì $\exp$ là một vi phôi địa phương tại mỗi điểm của quả cầu, nó là một vi phôi.
:::

::: figure fig:gexp-singular {fig=g12-gexp-singular width=1.0}
(a) Một thiết diện của $\mathfrak{su}(2)$ qua $0$, với các mặt cầu bán kính $2\pi$ và $4\pi$ mà trên đó $\exp$ có hạng $1$. (b) Vết của $\exp X$ trên một tia từ $0$. Mặt cầu thứ nhất đi đến $-I$ và mặt cầu thứ hai đi đến $I$.
:::

Nhóm $SO(3)$ có cùng đại số Lie, nên ánh xạ mũ của nó có cùng các mặt cầu xấu. Ở đó mặt cầu $\theta = 2\pi$ đi đến $I$. Trên mặt cầu $\theta = \pi$, ánh xạ $\exp \colon \mathfrak{so}(3) \to SO(3)$ là một vi phôi địa phương, mặc dù $\hat{\mathbf{a}}$ và $-\hat{\mathbf{a}}$ có cùng ảnh.

::: check chk:gexp-derivative
1. Cho $X(t) = X_0 + tY$ với $[X_0, Y] = 0$. Vận tốc trái của $\exp X(t)$ là gì?
2. Tìm các trị riêng của $\operatorname{ad} H$ với $H = \operatorname{diag}(1, -1)$ trong $\mathfrak{sl}(2, \mathbb{R})$. $\exp$ có phải là một vi phôi địa phương tại $\pi(E - F)$ không?
3. Với những $\theta > 0$ nào thì mặt cầu bán kính $\theta$ trong $\mathfrak{su}(2)$ có ảnh là một điểm duy nhất?
:::

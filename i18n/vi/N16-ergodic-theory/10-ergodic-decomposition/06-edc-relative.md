---
title: "Tích trên một nhân tử"
source: content/N16-ergodic-theory/10-ergodic-decomposition/06-edc-relative.md
source_hash: "2cc4c2a6"
translator: agent
reviewed_by: ""
---

Hãy chọn hai điểm $x$ và $x'$ của $X$ độc lập với nhau, với điều kiện là chúng có cùng ảnh trong nhân tử. Cách này cho một độ đo trên $X \times X$. Trong mục này mọi không gian đều là chuẩn.

::: definition def:edc-relative (Phép nối độc lập tương đối)
Cho $\pi : X \to Y$ và $\pi' : X' \to Y$ là các ánh xạ nhân tử của hai hệ tới cùng một hệ $(Y, \mathcal{C}, \nu, S)$. Cho $\mu_y$ và $\mu'_y$ là các độ đo có điều kiện của chúng trong phần 3 của @thm:edc-disintegration. **Phép nối độc lập tương đối** của hai hệ trên $Y$ là độ đo
$$ \lambda(W) = \int_Y (\mu_y \times \mu'_y)(W) \, d\nu(y) $$ {#eq:edc-relative}
trên $X \times X'$. Với hai bản sao của một hệ và $\mathcal{Y} = \pi^{-1}\mathcal{C}$ ta viết $\mu \times_{\mathcal{Y}} \mu$.
:::

Với $W = A \times A'$, hàm $y \mapsto \mu_y(A) \, \mu'_y(A')$ đo được, và định lý π-λ cho tính đo được với mỗi $W$. Nếu các hệ và $S$ khả nghịch, thì $\lambda$ là một phép nối theo nghĩa của @def:orn-joining. Hãy xem phần 3 ở dưới, và @exr:edc-common-factor cho hai hệ. @fig:edc-relative cho thấy một ví dụ.

::: figure fig:edc-relative {fig=n16-edc-relative width=0.95 panels=2}
Trái: một hệ trên một nhân tử $Y$ có ba điểm. Các thanh là các trọng số của các điểm của $X$. Phải: độ đo $\mu \times_{\mathcal{Y}} \mu$. Trên mỗi điểm của $Y$ có một khối, và độ đo trên khối đó là tích của $\mu_y$ với chính nó. Ở ngoài các khối độ đo bằng $0$.
:::

::: proposition prop:edc-relative (Phép nối độc lập tương đối)
Cho $\pi$ là một ánh xạ nhân tử, $\mathcal{Y} = \pi^{-1}\mathcal{C}$ và $\lambda = \mu \times_{\mathcal{Y}} \mu$.

1. Với mọi hàm đo được bị chặn $f$ và $g$
$$ \int f(x) \, g(x') \, d\lambda(x, x') = \int \mathbb{E}[f \mid \mathcal{Y}] \, \mathbb{E}[g \mid \mathcal{Y}] \, d\mu , $$ {#eq:edc-relative-integral}
và $\lambda$ là độ đo duy nhất có tính chất này.
2. Với mỗi hàm đo được bị chặn $H$ trên $X \times X$ ta có $\int H \, d\lambda = \int \big( \int H(x, x') \, d\mu_x(x') \big) d\mu(x)$.
3. Cả hai phép chiếu của $\lambda$ đều là $\mu$. Nếu $T$ và $S$ khả nghịch, thì $T \times T$ bảo toàn $\lambda$.
4. Tập $X \times_Y X = \{ (x, x') : \pi(x) = \pi(x') \}$ có độ đo $\lambda(X \times_Y X) = 1$. Nếu $C \in \mathcal{Y}$, thì $C \times X$ và $X \times C$ sai khác nhau một tập có độ đo không đối với $\lambda$.
:::

::: proof
*Phần 1.* Theo @eq:edc-relative vế trái là $\int_Y \int f \, d\mu_y \int g \, d\mu_y \, d\nu(y)$. Vì $\nu = \pi_*\mu$ và $\mu_x = \mu_{\pi(x)}$, đây là vế phải. Với $f = 1_A$ và $g = 1_B$ ta được các giá trị của $\lambda$ trên các tập $A \times B$. Các tập này tạo thành một π-hệ sinh ra σ-đại số của $X \times X$, nên các giá trị đó xác định $\lambda$.

*Phần 2.* Tích phân bên trong đo được theo $x$ với $H = 1_{A \times B}$, và theo định lý π-λ điều đó đúng với mỗi $H$. Vậy vế phải là tích phân của $H$ theo một độ đo trên $X \times X$. Với $H = 1_{A \times B}$ giá trị của nó là $\int 1_A \, \mathbb{E}[1_B \mid \mathcal{Y}] \, d\mu = \int \mathbb{E}[1_A \mid \mathcal{Y}] \, \mathbb{E}[1_B \mid \mathcal{Y}] \, d\mu$. Vậy độ đo này là $\lambda$ theo phần 1.

*Phần 3.* Đặt $g = 1$ hoặc $f = 1$ trong @eq:edc-relative-integral. Về tính bất biến, $\mathcal{Y}$ bất biến theo @thm:edc-factors, và @prop:edc-equivariance cho
$$ \int f(Tx) \, g(Tx') \, d\lambda = \int \big( \mathbb{E}[f \mid \mathcal{Y}] \, \mathbb{E}[g \mid \mathcal{Y}] \big) \circ T \, d\mu = \int f(x) \, g(x') \, d\lambda . $$
Vậy $T \times T$ bảo toàn độ đo của mỗi tập $A \times B$. Dùng @prop:mps-pi-system.

*Phần 4.* Tập này đo được, vì đường chéo của không gian mêtric $Y$ là đóng. Với hầu mọi $y$ ta có $\mu_y(\pi^{-1}\{y\}) = 1$, nên $\mu_y \times \mu_y$ cho $X \times_Y X$ độ đo $1$. Nếu $C = \pi^{-1}B$ và $\pi(x) = \pi(x')$, thì $x \in C$ khi và chỉ khi $x' \in C$.
:::

Nếu $T$ và $S$ khả nghịch, thì $\mu \times_{\mathcal{Y}} \mu$ là một phép nối của hệ với chính nó. Theo phần 4, σ-đại số $\mathcal{Y}$ chỉ có một bản sao trong tích. Một σ-đại số bất biến $\mathcal{Y}$ của một hệ chuẩn khả nghịch có một ánh xạ nhân tử theo @thm:edc-factors, sai khác các tập có độ đo không. Vậy $\mu \times_{\mathcal{Y}} \mu$ được xác định. Theo @eq:edc-relative-integral nó chỉ phụ thuộc vào $\mathcal{Y}$ chứ không phụ thuộc vào cách chọn ánh xạ nhân tử.

Hãy áp dụng @eq:edc-relative-integral cho $g \cdot U^n f$ và liên hợp của nó. Với $f, g$ bị chặn và $n \in \mathbb{Z}$ ta được
$$ \int \big\lvert \mathbb{E}[g \cdot U^n f \mid \mathcal{Y}] \big\rvert^2 \, d\mu = \int g(x) \, \overline{g(x')} \, f(T^n x) \, \overline{f(T^n x')} \, d\lambda(x, x') . $$ {#eq:edc-correlation}
Vậy các định lý ergodic cho $(X \times X, \lambda, T \times T)$ áp dụng được cho các tương quan bên trong các thớ.

::: example ex:edc-skew (Một tích lệch trên tọa độ thứ nhất của nó)
Cho $\alpha$ là số vô tỉ, $F(x, y) = (x + \alpha, y + x)$ trên $\mathbb{T}^2$ và $\pi(x, y) = x$. Các độ đo có điều kiện là $\delta_x \times m$. Vậy $\lambda$ là phân phối của cặp $\big( (x, y), (x, y') \big)$ với $x, y, y'$ độc lập và phân bố đều. Trên các bộ ba này $F \times F$ là ánh xạ $(x, y, y') \mapsto (x + \alpha, y + x, y' + x)$. Hàm $y - y'$ bất biến. Vậy phép nối này không ergodic, dù $F$ là ergodic (@prop:uqe-tower). Với mỗi $c$ các cặp có $y - y' = c$ tạo thành một bản sao của hệ $F$, qua ánh xạ $(x, y, y') \mapsto (x, y)$. Các bản sao này là các phần ergodic của $\lambda$. Trong Chương 11 một hệ là một *mở rộng trộn yếu* của $Y$ nếu $\mu \times_{\mathcal{Y}} \mu$ là ergodic. Vậy $F$ không phải là một mở rộng như thế.
:::

::: check chk:edc-relative
1. Cho $X$ có bốn điểm với trọng số $\frac14$, và cho $\pi$ ánh xạ hai điểm trong số đó tới $a$ và hai điểm kia tới $b$. Có bao nhiêu điểm của $X \times X$ có độ đo dương đối với $\mu \times_{\mathcal{Y}} \mu$, và chúng có các trọng số nào?
2. Với những hàm $f$ nào thì $\int f(x) \overline{f(x')} \, d\lambda = 0$?
3. Trong @ex:edc-skew, tính cả hai vế của @eq:edc-correlation với $f(x, y) = e^{2\pi i y}$ và $g = \overline{f}$.
:::

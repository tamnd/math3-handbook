---
title: Cônic như các phương trình bậc hai
source: content/G2-classical-geometry/06-conics-quadrics/02-cnq-matrices.md
source_hash: "93d78a90"
translator: agent
reviewed_by: ""
---

Mỗi cônic của @sec:cnq-conics là tập không điểm của một đa thức bậc $2$, chẳng hạn $x^2/a^2 + y^2/b^2 - 1$. Bây giờ ta bắt đầu từ đa thức. Một đa thức thực bậc $2$ theo $x = (x_1, x_2)$ có dạng
$$ q(x) = a_{11} x_1^2 + 2 a_{12} x_1 x_2 + a_{22} x_2^2 + 2 b_1 x_1 + 2 b_2 x_2 + c = x^{\mathsf T} A x + 2 b^{\mathsf T} x + c , $$
với ma trận đối xứng $A = (a_{ij}) \ne 0$, vectơ $b = (b_1, b_2)$ và số $c$. Các thừa số $2$ làm các công thức dưới đây ngắn hơn. Phần bậc hai $x^{\mathsf T} A x$ là một [[quadratic-form|dạng toàn phương]] theo nghĩa của @def:quadratic-form.

Trong chương này, một cônic là một đa thức $q$ như vậy, sai khác một thừa số khác không: $q$ và $\lambda q$ cho cùng một cônic. Tập $Z(q) = \{x \in \mathbb{R}^2 : q(x) = 0\}$ là tập các điểm của nó. Hai cônic có thể có cùng tập điểm. Các đa thức $x_1^2 + x_2^2 + 1$ và $x_1^2 + 1$ đều có tập điểm rỗng, nhưng chúng là hai cônic khác nhau. Trên $\mathbb{C}$ các tập điểm của chúng khác nhau.

## Ma trận của một cônic

Thêm một tọa độ thứ ba bằng $1$ vào điểm $x$, và viết $\hat x = (x_1, x_2, 1)$, như với các ma trận afin của @sec:graphics.

::: definition def:cnq-conic-matrix (Ma trận của một cônic)
**Ma trận của cônic** $q(x) = x^{\mathsf T} A x + 2 b^{\mathsf T} x + c$ là ma trận đối xứng $3 \times 3$
$$ \hat A = \begin{pmatrix} A & b \\ b^{\mathsf T} & c \end{pmatrix} = \begin{pmatrix} a_{11} & a_{12} & b_1 \\ a_{12} & a_{22} & b_2 \\ b_1 & b_2 & c \end{pmatrix} . $$
:::

Nhân ra để kiểm tra rằng $q(x) = \hat x^{\mathsf T} \hat A \hat x$. Vậy $q$ là thu hẹp của dạng toàn phương của $\hat A$ trên $\mathbb{R}^3$ vào mặt phẳng $x_3 = 1$. Chương 9 dùng toàn bộ dạng đó, và được các cônic xạ ảnh của @def:pmap-projective-conic.

::: example ex:cnq-matrix (Một ma trận)
Cônic $q = x^2 - xy - 2y^2 + x + 4y - 2$ có
$$ A = \begin{pmatrix} 1 & -1/2 \\ -1/2 & -2 \end{pmatrix} , \qquad \hat A = \begin{pmatrix} 1 & -1/2 & 1/2 \\ -1/2 & -2 & 2 \\ 1/2 & 2 & -2 \end{pmatrix} . $$
Ở đây $\det A = -9/4$ và $\det \hat A = 0$. Thật vậy $q = (x - 2y + 2)(x + y - 1)$, nên $Z(q)$ là một cặp đường thẳng cắt nhau tại $(0, 1)$. Vectơ $(0, 1, 1)$ nằm trong không gian null của $\hat A$.
:::

## Đổi tọa độ

Cho $x = M x' + t$ là một ánh xạ afin với một ma trận khả nghịch $M$. Trong tọa độ có thêm $1$, nó là $\hat x = \hat M \hat x'$ với
$$ \hat M = \begin{pmatrix} M & t \\ 0 & 1 \end{pmatrix} . $$
Vậy $q(M x' + t) = \hat x'^{\mathsf T} (\hat M^{\mathsf T} \hat A \hat M) \hat x'$. Trong tọa độ mới, cônic có ma trận
$$ \hat A' = \hat M^{\mathsf T} \hat A \hat M , \qquad \text{với phần bậc hai} \qquad A' = M^{\mathsf T} A M . $$ {#eq:cnq-change}
Các ma trận mới tương đẳng với các ma trận cũ (@def:form-congruent). Theo luật quán tính Sylvester (@thm:form-sylvester), $A'$ có ký số của $A$, và $\hat A'$ có ký số của $\hat A$. Các định thức thay đổi theo một thừa số dương: $\det \hat A' = (\det M)^2 \det \hat A$ và $\det A' = (\det M)^2 \det A$. Thay $q$ bởi $\lambda q$ nhân các định thức với $\lambda^3$ và $\lambda^2$. Nếu $\lambda < 0$, nó hoán đổi hai số của mỗi ký số.

Một phép tịnh tiến $x = x' + t$ đổi phần tuyến tính thành $A t + b$ và hằng số thành $q(t)$. Nếu $A$ khả nghịch, điểm $t = -A^{-1} b$ khử phần tuyến tính. Nó là tâm của cônic, và $q(t + x') = x'^{\mathsf T} A x' + q(t)$. Nếu $\det A = 0$, có thể không có tâm: parabol $x_1^2 - x_2$ không có tâm.

## Cônic suy biến

::: definition def:cnq-degenerate (Cônic suy biến)
Một cônic $q$ là một **cônic suy biến** nếu $q = \ell_1 \ell_2$ với hai đa thức $\ell_1$, $\ell_2$ bậc $1$ có hệ số phức. Trái lại $q$ là không suy biến.
:::

Các cônic suy biến gồm hai đường thẳng cắt nhau $x^2 - y^2 = (x - y)(x + y)$, hai đường thẳng song song $x^2 - 1$ và đường thẳng kép $x^2$. Chúng cũng gồm $x^2 + y^2 = (x + iy)(x - iy)$, với một điểm thực duy nhất $0$, và $x^2 + 1 = (x + i)(x - i)$, không có điểm thực nào.

::: proposition prop:cnq-degenerate-det (Cônic suy biến và định thức)
Một cônic $q$ suy biến khi và chỉ khi $\det \hat A = 0$.
:::

::: proof
Cho $q = \ell_1 \ell_2$, với $\ell_k(x) = u_k^{\mathsf T} \hat x$ cho các vectơ $u_k \in \mathbb{C}^3$. Khi đó
$$ q(x) = \hat x^{\mathsf T} u_1 u_2^{\mathsf T} \hat x = \hat x^{\mathsf T} \tfrac12 (u_1 u_2^{\mathsf T} + u_2 u_1^{\mathsf T}) \hat x . $$
Một ma trận đối xứng cho $q$ theo cách này là $\hat A$, vì các phần tử của $\hat A$ là các hệ số của $q$. Vậy $\hat A = \frac12 (u_1 u_2^{\mathsf T} + u_2 u_1^{\mathsf T})$ có hạng nhiều nhất $2$, và $\det \hat A = 0$.

Ngược lại, cho $\hat A w = 0$ với một vectơ thực $w \ne 0$. Nếu $w_3 \ne 0$, co giãn $w$ thành $w = (p, 1)$, và dùng phép tịnh tiến $x = p + x'$. Ma trận $\hat M$ của nó có cột cuối là $w$, nên cột cuối của $\hat A' = \hat M^{\mathsf T} \hat A \hat M$ là $\hat M^{\mathsf T} \hat A w = 0$. Do đó $q(p + x') = x'^{\mathsf T} A x'$, một dạng toàn phương $\alpha x_1'^2 + 2 \beta x_1' x_2' + \gamma x_2'^2$. Nếu $\alpha \ne 0$, nó bằng $\alpha (x_1' - r_1 x_2')(x_1' - r_2 x_2')$, trong đó $r_1$, $r_2$ là các nghiệm phức của $\alpha r^2 + 2 \beta r + \gamma$. Nếu $\alpha = 0$, nó bằng $x_2' (2 \beta x_1' + \gamma x_2')$.

Nếu $w_3 = 0$, thì $w = (v, 0)$ với $v \ne 0$, $A v = 0$ và $b^{\mathsf T} v = 0$. Chọn một $M$ khả nghịch có cột thứ hai là $v$, và dùng $x = M x'$. Bây giờ hàng thứ hai và cột thứ hai của $\hat A'$ bằng không, nên $q$ không phụ thuộc vào $x_2'$. Nó là một đa thức một biến $\alpha x_1'^2 + 2 \beta x_1' + \gamma$, với $\alpha \ne 0$ vì $A' \ne 0$. Trên $\mathbb{C}$ nó bằng $\alpha (x_1' - r_1)(x_1' - r_2)$. Trong cả hai trường hợp $q$ là tích của hai nhân tử bậc $1$, và phép đổi tọa độ giữ nguyên điều này.
:::

Chứng minh cho thấy nhiều hơn thế. Trong trường hợp thứ nhất, $Z(q)$ là hai đường thẳng thực đi qua $p$, một đường thẳng đi qua $p$, hoặc chỉ điểm $p$, tùy theo biệt thức $\beta^2 - \alpha\gamma$ dương, bằng không hay âm. Trong trường hợp thứ hai, $Z(q)$ là hai đường thẳng song song, một đường thẳng, hoặc rỗng. Vậy các điểm thực của một cônic suy biến nằm trên nhiều nhất hai đường thẳng thực.

::: check chk:cnq-matrices
1. Viết ma trận $\hat A$ của cônic $2xy - 4x + 6y - 1$.
2. Cônic $x^2 + 4xy + 4y^2 - 1$ có suy biến không? Mô tả các điểm của nó.
3. Một phép tịnh tiến biến $x$ thành $x + t$. $\det \hat A$ thay đổi thế nào?
:::

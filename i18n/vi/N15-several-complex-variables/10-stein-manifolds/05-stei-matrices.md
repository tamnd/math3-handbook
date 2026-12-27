---
title: "Các ma trận gần ma trận đơn vị"
source: content/N15-several-complex-variables/10-stein-manifolds/05-stei-matrices.md
source_hash: "df0c71e5"
translator: agent
reviewed_by: ""
---

Cho hai hệ phần tử sinh của một bó, một hệ ở gần một hộp $K'$ và một hệ ở gần một hộp $K''$. Trên $K' \cap K''$, một ma trận đưa hệ này về hệ kia. Nếu ma trận này là một tích $c'c''$ với $c'$ chỉnh hình ở gần $K'$ và $c''$ chỉnh hình ở gần $K''$, thì ta có thể sửa cả hai hệ để chúng trùng nhau. Bổ đề Cartan nói rằng một tích như vậy luôn tồn tại.

Một *hộp đóng* $K \subseteq \mathbb{C}^m$ là tích của $2m$ khoảng đóng, mỗi khoảng ứng với một trong các tọa độ thực $\operatorname{Re} z_1, \operatorname{Im} z_1, \dots, \operatorname{Im} z_m$. Các khoảng có độ dài $0$ được cho phép. Với $r > 0$, gọi $N_r(K)$ là hộp mở mà trong đó mỗi khoảng $[a, b]$ của $K$ được thay bằng $(a - r, b + r)$. Mỗi lân cận của $K$ chứa một $N_r(K)$ nào đó, vì $K$ compact. *Ở gần $K$* có nghĩa là trên một lân cận nào đó của $K$.

Trong mục này, $K'$ và $K''$ là các hộp đóng có cùng các khoảng, trừ ở một tọa độ thực. Ở tọa độ đó, các khoảng là $[a, b]$ và $[b', c]$ với $a \le b' \le b \le c$. Vậy $K' \cap K''$ và $K' \cup K''$ cũng là các hộp, như trong @fig:stei-boxes, và
$$ N_r(K') \cap N_r(K'') = N_r(K' \cap K'') . $$ {#eq:stei-boxes}

::: figure fig:stei-boxes {fig=n15-stei-boxes width=0.9}
Hai hộp trong mặt phẳng của $z_1$ với một lát chung, và các hộp được mở rộng. Tích phân Cauchy chạy trên biên của hình chữ nhật vẽ nét đứt. Cạnh trái của hình chữ nhật này cho ta một hàm trên hộp bên phải. Ba cạnh còn lại cho ta một hàm trên hộp bên trái.
:::

## Bài toán cộng tính

Ta đo các ma trận bằng chuẩn toán tử, để có $|AB| \le |A||B|$.

::: lemma lem:stei-additive (Tách một tổng) {lean="none: dựa trên công thức tích phân Cauchy trên một hình chữ nhật"}
Có một hằng số $C \ge 1$ chỉ phụ thuộc vào $K' \cap K''$ với tính chất sau. Cho $0 < \eta < s \le 1$, và cho $g$ là một hàm chỉnh hình trên $N_s(K' \cap K'')$, có giá trị trong các ma trận $p \times p$, với $|g| \le \varepsilon$. Khi đó có $a'$ chỉnh hình trên $N_{s - \eta}(K')$ và $a''$ chỉnh hình trên $N_{s - \eta}(K'')$ với $g = a' + a''$ trên $N_{s - \eta}(K' \cap K'')$ và $|a'|, |a''| \le C\varepsilon/\eta$.
:::

::: proof
Giả sử tọa độ đặc biệt là $\operatorname{Re} z_1$. Nếu tọa độ đó là $\operatorname{Im} z_1$, ta dùng tọa độ $-iz_1$. Hình chiếu của $K' \cap K''$ xuống mặt phẳng của $z_1$ là một hình chữ nhật với khoảng $[b', b]$ ứng với $\operatorname{Re} z_1$. Gọi $R$ là hình chữ nhật này sau khi mở rộng thêm $s - \eta/2$ về mỗi phía, như trong @fig:stei-boxes. Theo công thức Cauchy đối với biến thứ nhất,
$$ g(z) = \frac{1}{2\pi i}\int_{\partial R} \frac{g(\zeta, z_2, \dots, z_m)}{\zeta - z_1} \, d\zeta , \qquad z \in N_{s - \eta}(K' \cap K'') . $$ {#eq:stei-cauchy}
Gọi $a''(z)$ là phần của tích phân trên cạnh trái của $R$, nơi $\operatorname{Re}\zeta = b' - s + \eta/2$, và $a'(z)$ là phần trên ba cạnh còn lại. Trên $N_{s - \eta}(K'')$ ta có $\operatorname{Re} z_1 > b' - s + \eta$, nên $z_1$ cách cạnh trái ít nhất $\eta/2$, và $a''$ chỉnh hình trên tập này. Trên $N_{s - \eta}(K')$ ta có $\operatorname{Re} z_1 < b + s - \eta$, và $\operatorname{Im} z_1$ cách cạnh trên và cạnh dưới ít nhất $\eta/2$. Vậy $a'$ chỉnh hình trên tập này. Gọi $\ell$ là độ dài của $\partial R$ với $s = 1$ và $\eta = 0$. Cả hai tích phân có chuẩn nhiều nhất là $\frac{1}{2\pi} \cdot \ell \cdot \varepsilon \cdot \frac{2}{\eta}$. Vậy ta có thể lấy $C = \ell/\pi$, và $C \ge 8/\pi > 1$.
:::

Cận này xấu đi khi ta bỏ ra ít chỗ hơn. Chứng minh tiếp theo bù lại mất mát này nhờ sai số giảm theo bậc hai.

## Bài toán nhân tính

Cho $M = I + a' + a''$ với $a'$ và $a''$ nhỏ. Tích $(I + a')(I + a'')$ chỉ khác $M$ một lượng $a'a''$. Vậy ta chia cho hai nhân tử này và được
$$ M_1 = (I + a')^{-1}M(I + a'')^{-1} = I - (I + a')^{-1}a'a''(I + a'')^{-1} . $$ {#eq:stei-step}
Nếu $|a'|, |a''| \le \frac12$, thì các ma trận nghịch đảo có chuẩn nhiều nhất là $2$, theo chuỗi hình học. Do đó $|M_1 - I| \le 4|a'||a''|$. Sai số trở thành một bình phương, và ta lặp lại bước này.

::: lemma lem:stei-close (Các ma trận gần I) {lean="none: dựa trên lem:stei-additive"}
Với mỗi $s \in (0, 1]$, có $\varepsilon > 0$ với tính chất sau. Cho $M$ là một ma trận chỉnh hình trên $N_s(K' \cap K'')$ với $|M - I| \le \varepsilon$. Khi đó $M = c'c''$ trên $N_{s/2}(K' \cap K'')$, trong đó $c'$ và $c''$ là các ma trận chỉnh hình và khả nghịch, lần lượt trên $N_{s/2}(K')$ và $N_{s/2}(K'')$.
:::

::: proof
Cho $C$ là hằng số của @lem:stei-additive, và đặt $D = 64C^2/s^2$ và $\varepsilon = 1/(8D)$. Trong bước $k \ge 0$, ta bỏ ra một khoảng rộng $\eta_k = s/2^{k + 2}$. Đặt $s_0 = s$ và $s_{k + 1} = s_k - \eta_k$. Tổng của mọi $\eta_k$ là $s/2$, nên $s_k > s/2$.

*Phép lặp.* Đặt $M_0 = M$. Khi đã biết $M_k$ trên $N_{s_k}(K' \cap K'')$, gọi $\varepsilon_k$ là cận trên đúng của $|M_k - I|$. Tách $M_k - I = a'_k + a''_k$ theo @lem:stei-additive với $\eta = \eta_k$, và đặt $M_{k + 1} = (I + a'_k)^{-1}M_k(I + a''_k)^{-1}$. Ta có
$$ |a'_k|, |a''_k| \le \frac{4C}{s}2^k\varepsilon_k , \qquad \varepsilon_{k + 1} \le 4\Bigl(\frac{4C}{s}2^k\varepsilon_k\Bigr)^2 = D \, 4^k\varepsilon_k^2 , $$ {#eq:stei-quadratic}
với điều kiện cận thứ nhất nhiều nhất là $\frac12$. Đặt $\theta_k = D \, 4^{k + 1}\varepsilon_k$. Khi đó $\theta_{k + 1} \le \theta_k^2$ và $\theta_0 \le \frac12$, nên $\theta_k \le 2^{-2^k}$. Cận thứ nhất là
$$ \frac{4C}{s}2^k\varepsilon_k = \frac{4C}{s} \cdot \frac{2^k\theta_k}{D \, 4^{k + 1}} = \frac{s}{64C} \cdot \frac{\theta_k}{2^k} \le \frac{1}{64} \cdot 2^{-k} . $$
Vậy cận này nhỏ hơn $\frac12$ trong mỗi bước, và phép lặp không bao giờ dừng.

*Các tích.* Trên $N_{s/2}(K')$, đặt $c'_k = (I + a'_0)(I + a'_1) \cdots (I + a'_{k - 1})$, và trên $N_{s/2}(K'')$, đặt $c''_k = (I + a''_{k - 1}) \cdots (I + a''_1)(I + a''_0)$. Khi đó
$$ M = c'_kM_kc''_k \qquad \text{trên } N_{s/2}(K' \cap K'') . $$ {#eq:stei-products}
Ta có $|c'_k| \le \prod_j(1 + |a'_j|) \le \exp(\frac{1}{32})$ và $|c'_{k + 1} - c'_k| \le |c'_k||a'_k|$, và tổng của các số này hội tụ. Vậy $c'_k$ hội tụ đều đến một ma trận chỉnh hình $c'$. Nghịch đảo của $I + a'_k$ là $I + b_k$ với $|b_k| \le 2|a'_k|$. Vậy các nghịch đảo của các $c'_k$ cũng hội tụ đều, theo cùng lập luận. Tích của hai giới hạn là $I$, và $c'$ khả nghịch. Tương tự, $c''_k$ hội tụ đến một $c''$ khả nghịch. Vì $M_k \to I$, @eq:stei-products cho ta $M = c'c''$.
:::

::: example ex:stei-annulus (Phép lặp trên đường tròn đơn vị)
Cho $a'$ là phần gồm các số hạng $z^k$ với $k \ge 0$ và $a''$ là phần gồm các số hạng với $k < 0$. Khi đó $a'$ chỉnh hình trên đĩa đơn vị và $a''$ chỉnh hình ở ngoài đĩa này, và ta có thể chạy cùng phép lặp đó cho các ma trận trên đường tròn đơn vị.

*Một ma trận tách được trong một bước.* Đặt $M = \begin{pmatrix} 1 & \varepsilon z \\ \varepsilon/z & 1 \end{pmatrix}$. Ở đây $a'$ có một phần tử khác không là $\varepsilon z$, và $a''$ có một phần tử khác không là $\varepsilon/z$. Ta được $a'a'' = \begin{pmatrix} \varepsilon^2 & 0 \\ 0 & 0 \end{pmatrix}$, và @eq:stei-step cho ta
$$ M = \begin{pmatrix} 1 & \varepsilon z \\ 0 & 1 \end{pmatrix} \begin{pmatrix} 1 - \varepsilon^2 & 0 \\ 0 & 1 \end{pmatrix} \begin{pmatrix} 1 & 0 \\ \varepsilon/z & 1 \end{pmatrix} . $$ {#eq:stei-one-step}
Sai số $\varepsilon$ đã trở thành $\varepsilon^2$, và ma trận ở giữa là hằng.

*Một ma trận cần nhiều bước hơn.* Đặt $M = I + \frac15\bigl(zA + z^{-1}B\bigr)$ với $A = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ và $B = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$. Giá trị lớn nhất của $|M - I|$ trên đường tròn là $\frac25$, đạt được chẳng hạn tại $z = e^{i\pi/4}$. Tính bằng tay, ta có $|a'| = |a''| = \frac15$ và $|(I + a')^{-1}| \le \frac54$. Vậy $|M_1 - I| \le \frac{1}{25} \cdot \frac{25}{16} = 0.0625$. Chương trình cho ta
$$ \varepsilon_0 = 0.4 , \qquad \varepsilon_1 = 0.0557 , \qquad \varepsilon_2 = 0.000438 , \qquad \varepsilon_3 = 2.86 \cdot 10^{-8} . $$ {#eq:stei-errors}
Hàm `Step` tính một bước từ các giá trị của $M$ tại 64 điểm của đường tròn.

```go file=examples/N15/cartan-lemma/circle.go region=step
// Step splits M = I + left + right and divides M by I + left on the left side
// and by I + right on the right side.
func Step(M []Matrix) []Matrix {
    left, right := Split(M)
    next := make([]Matrix, len(M))
    for j := range M {
        x := I.Plus(1, left[j]).Inverse()
        y := I.Plus(1, right[j]).Inverse()
        next[j] = x.Times(M[j]).Times(y)
    }
    return next
}
```

Bạn thấy các số này trong @fig:stei-iteration. Hình này cũng cho thấy các sai số đối với ma trận có các hàng $(1, 0.2e^z)$ và $(0.2\cos z, 1 + 0.2z)$ trên hai hình chữ nhật có cạnh chung đi từ $-\frac{i}{2}$ đến $\frac{i}{2}$. Ở đó chương trình dùng các tích phân của @lem:stei-additive.
:::

::: figure fig:stei-iteration {fig=n15-stei-iteration width=0.8}
Giá trị lớn nhất của $|M_k - I|$ với $k = 0, 1, 2, 3$ trên thang lôgarit, đối với hai ma trận của @ex:stei-annulus. Đối với ma trận trên đường tròn, số chữ số không sau dấu chấm thập phân là $0, 1, 3, 7$.
:::

## Mỗi ma trận khả nghịch

Một ma trận không gần $I$ trước hết được chia cho một ma trận gồm các hàm nguyên. Để làm việc này ta cần một định lý xấp xỉ.

::: lemma lem:stei-polynomials (Các đa thức trên một hộp) {lean="none: dựa trên công thức tích phân Cauchy trên một hình chữ nhật"}
Cho $K \subseteq \mathbb{C}^m$ là một hộp đóng và $f$ là một hàm chỉnh hình ở gần $K$. Khi đó trên $K$, $f$ là giới hạn đều của các đa thức theo $z_1, \dots, z_m$.
:::

::: proof
Gọi $S_j$ là hình chiếu của $K$ xuống mặt phẳng của $z_j$, và gọi $R_j$ là một hình chữ nhật đóng lớn hơn một chút bao quanh $S_j$, sao cho $f$ chỉnh hình ở gần $R_1 \times \dots \times R_m$. Ta áp dụng công thức Cauchy lần lượt cho từng biến. Với $z \in K$,
$$ f(z) = \frac{1}{(2\pi i)^m}\int_{\partial R_1} \cdots \int_{\partial R_m} \frac{f(\zeta)}{(\zeta_1 - z_1) \cdots (\zeta_m - z_m)} \, d\zeta_m \cdots d\zeta_1 . $$
Hàm dưới dấu tích phân liên tục đều với $\zeta_j \in \partial R_j$ và $z \in K$. Vậy các tổng Riemann hội tụ đến tích phân, đều theo $z \in K$. Các tổng này là tổ hợp tuyến tính của các tích gồm các hàm $1/(\zeta_j - z_j)$ với $\zeta_j \in \partial R_j$. Do đó chỉ cần xấp xỉ $1/(\zeta - z)$ trên $S = S_j$ bằng các đa thức theo $z$, với một $\zeta \notin S$ cố định.

Cho $S = \{z : s_1 \le \operatorname{Re} z \le s_2, \ s_3 \le \operatorname{Im} z \le s_4\}$, trong đó $s_1 = s_2$ hoặc $s_3 = s_4$ được cho phép. Điểm $\zeta$ vi phạm một trong bốn bất đẳng thức. Vậy một nửa mặt phẳng đóng chứa $S$ và không chứa $\zeta$. Một đĩa lớn $|z - c| \le \rho$ có tâm $c$ nằm sâu trong nửa mặt phẳng này chứa $S$ và không chứa $\zeta$. Với $z \in S$ ta có $|z - c| \le \rho < |\zeta - c|$, nên
$$ \frac{1}{\zeta - z} = \sum_{k \ge 0} \frac{(z - c)^k}{(\zeta - c)^{k + 1}} $$
hội tụ đều trên $S$. Các tổng riêng là các đa thức.
:::

::: lemma lem:stei-cartan (Bổ đề Cartan) {lean="none: dựa trên lem:stei-close và lem:stei-polynomials"}
Cho $K'$ và $K''$ là các hộp đóng như trên, và cho $M$ là một ma trận $p \times p$ chỉnh hình và khả nghịch ở gần $K' \cap K''$. Khi đó $M = c'c''$ ở gần $K' \cap K''$, trong đó $c'$ và $c''$ là các ma trận chỉnh hình khả nghịch, lần lượt ở gần $K'$ và ở gần $K''$.
:::

Đây là **bổ đề Cartan về ma trận chỉnh hình**.

::: proof
Chọn $s \in (0, 1]$ sao cho $M$ xác định trên $N_{2s}(K' \cap K'')$. Gọi $L$ là bao đóng của $N_s(K' \cap K'')$, một hộp đóng, và gọi $z_0$ là tâm của $L$.

*Một tích các hàm mũ.* Ta nối $I$ với $M$ bằng một đường gồm các ma trận khả nghịch. Trước hết, $\det(I + \tau(M(z_0) - I))$ là một đa thức theo $\tau \in \mathbb{C}$, bằng $1$ tại $\tau = 0$. Đa thức này có hữu hạn không điểm, và $\tau = 1$ không phải là một trong số đó. Vậy trong $\mathbb{C}$ ta có thể đi từ $\tau = 0$ đến $\tau = 1$ trên một đường tránh các không điểm này. Đây là một đường từ $I$ đến ma trận hằng $M(z_0)$. Sau đó $M(z_0 + t(z - z_0))$, với $0 \le t \le 1$, là một đường từ $M(z_0)$ đến $M(z)$, và nó chỉnh hình theo $z$ ở gần $L$. Ghép hai đường lại, ta được một họ liên tục $M_t$ các ma trận khả nghịch ở gần $L$. Do tính liên tục đều trên $L$, ta có thể chọn hữu hạn tham số $0 = t_0 < \dots < t_k = 1$ sao cho mỗi $M_{t_{i - 1}}^{-1}M_{t_i}$ cách $I$ một khoảng nhỏ hơn $\frac12$ trên $L$, và do đó cũng ở gần $L$. Nhờ chuỗi lôgarit, một ma trận như vậy có dạng $\exp(g_i)$ với $g_i$ chỉnh hình. Vậy
$$ M = \exp(g_1)\exp(g_2) \cdots \exp(g_k) \qquad \text{ở gần } L . $$ {#eq:stei-exponentials}

*Các đa thức.* Theo @lem:stei-polynomials, có các ma trận $G_i$ gồm các đa thức, gần $g_i$ trên $L$ đến mức ta muốn. Đặt $\tilde M = \exp(G_1) \cdots \exp(G_k)$. Ma trận này chỉnh hình trên $\mathbb{C}^m$, và khả nghịch với nghịch đảo $\exp(-G_k) \cdots \exp(-G_1)$. Nếu các $G_i$ đủ gần các $g_i$, thì $|M\tilde M^{-1} - I| \le \varepsilon$ trên $L$, với số $\varepsilon$ của @lem:stei-close. Vậy $M\tilde M^{-1} = c'c''$ và $M = c'(c''\tilde M)$ ở gần $K' \cap K''$.
:::

::: check chk:stei-matrices
1. Nhân ba ma trận trong @eq:stei-one-step.
2. Cho $m = 1$ và cho $K' \cap K''$ là điểm $0$. Hình chữ nhật $R$ trong chứng minh của @lem:stei-additive là hình nào khi $s = 1$ và $\eta = \frac12$?
3. Chứng minh của @lem:stei-cartan dùng việc $K' \cap K''$ là một hộp, chứ không chỉ là một tập compact, ở chỗ nào?
:::

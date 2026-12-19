---
title: Ma trận symplectic
source: content/N10-dynamical-systems/12-area-preserving/02-apm-symplectic.md
source_hash: "7bdfa1dd"
translator: agent
reviewed_by: ""
---

Đạo hàm của ánh xạ $T_K$ của @eq:apm-standard là
$$ DT_K(\theta, r) = \begin{pmatrix} 1 + K\cos\theta & 1 \\ K\cos\theta & 1 \end{pmatrix} , \qquad \det DT_K = 1 , \qquad \operatorname{tr} DT_K = 2 + K\cos\theta . $$ {#eq:apm-jacobian}
Định thức không đổi, nhưng vết thay đổi từ điểm này sang điểm khác. Tại một điểm bất động, vết quyết định các quỹ đạo ở gần chuyển động thế nào.

::: proposition prop:apm-standard-fixed (Các điểm bất động của ánh xạ chuẩn)
Cho $0 < K < 2\pi$. Trên mặt xuyến $\mathbb{S} \times \mathbb{S}$, ánh xạ $T_K$ có đúng hai điểm bất động, $(0, 0)$ và $(\pi, 0)$. Vết của $DT_K$ tại đó là $2 + K$ và $2 - K$.
:::

::: proof
Một điểm bất động cần $r + K\sin\theta \equiv r$ và $\theta + r + K\sin\theta \equiv \theta$ modulo $2\pi$. Điều kiện thứ hai, cùng với điều kiện thứ nhất, cho $r \equiv 0$, và khi đó $K\sin\theta$ là một bội của $2\pi$. Vì $|K\sin\theta| < 2\pi$, điều này nghĩa là $\sin\theta = 0$. Các vết đến từ @eq:apm-jacobian với $\cos 0 = 1$ và $\cos\pi = -1$.
:::

@fig:apm-trace cho thấy các quỹ đạo của ba ánh xạ tuyến tính có định thức $1$ xuất hiện như các đạo hàm này.

::: figure fig:apm-trace {fig=n10-apm-trace panels=3 width=1.0}
Các quỹ đạo của $M = \begin{pmatrix} 0 & 1 \\ -1 & 1 \end{pmatrix}$, $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ và $\begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$: các đạo hàm của $T_K$ tại $(\pi, 0)$ với $K = 1$, tại một điểm bất kỳ với $K = 0$, và tại $(0, 0)$ với $K = 1$. (a)~Các quỹ đạo nhảy quanh các elip $x^2 - xy + y^2 = c$, sáu bước một vòng. (b)~Chúng di chuyển dọc theo các đường thẳng $y = c$. (c)~Chúng chạy dọc theo các hypebol $x^2 - xy - y^2 = c$, đi vào theo một vectơ riêng và đi ra theo vectơ riêng kia.
:::

::: definition def:apm-symplectic-matrix (Ma trận symplectic)
Một ma trận thực $2m \times 2m$ $M$ là một **ma trận symplectic** nếu $M^{\mathsf T} J M = J$, tức là nếu $\omega(M\mathbf{u}, M\mathbf{w}) = \omega(\mathbf{u}, \mathbf{w})$ với mọi $\mathbf{u}$ và $\mathbf{w}$.
:::

Các ma trận symplectic tạo thành [nhóm symplectic]{.idx} của A2: nếu $M$ và $N$ bảo toàn $\omega$ thì $MN$ và $M^{-1}$ cũng vậy. Theo @thm:form-symplectic-basis, mọi dạng thay phiên không suy biến có một cơ sở mà trong đó ma trận của nó là $J$, nên điều kiện không phụ thuộc vào việc chọn $\omega$, sai khác một phép đổi cơ sở. @lem:apm-flow-omega nói rằng các đạo hàm của một dòng Hamilton là symplectic.

Trong mặt phẳng, điều kiện là định thức. Với một ma trận $2 \times 2$ $M$, ma trận $M^{\mathsf T} J M$ là phản đối xứng, và phần tử ở hàng $1$ cột $2$ của nó là $\omega(M\mathbf{e}_1, M\mathbf{e}_2) = \det M$. Vậy $M^{\mathsf T} J M = (\det M) J$, và $M$ là symplectic khi và chỉ khi $\det M = 1$. Một ánh xạ của mặt phẳng bảo toàn diện tích khi và chỉ khi đạo hàm của nó là symplectic tại mọi điểm. Trong số chiều $2m \ge 4$, điều kiện mạnh hơn $\det M = 1$: nó nói rằng tổng của $m$ diện tích có dấu trong @eq:apm-omega được bảo toàn.

::: theorem thm:apm-eigenvalues (Trị riêng của ma trận symplectic)
Cho $M$ là một ma trận symplectic $2m \times 2m$.

1. $\det M = \pm 1$ và $M^{-1} = J^{-1} M^{\mathsf T} J$, nên $M^{-1}$ đồng dạng với $M^{\mathsf T}$.
2. Nếu $\lambda$ là một trị riêng của $M$ thì $1/\lambda$, $\bar\lambda$ và $1/\bar\lambda$ cũng vậy, với cùng bội.
3. Với $m = 1$, các trị riêng là các nghiệm của $\lambda^2 - t\lambda + 1$, với $t = \operatorname{tr} M$, và tích của chúng bằng $1$.
:::

::: proof
Với $m = 1$: đa thức đặc trưng của một ma trận $2 \times 2$ là $\lambda^2 - t\lambda + \det M$, và $\det M = 1$. Các nghiệm $\lambda_1, \lambda_2$ của nó có $\lambda_1 \lambda_2 = 1$, và vì các hệ số là thực nên chúng hoặc đều thực hoặc là một cặp liên hợp. Trường hợp $m \ge 2$ là @exr:apm-eigenvalues-proof.
:::

Giá trị của $\det M$ thật ra bằng $1$ với mọi $m$ [@arnold1989]; ta không cần điều đó.

::: definition def:apm-elliptic (Điểm bất động eliptic, parabolic và hyperbolic)
Cho $\mathbf{p}$ là một điểm bất động của một ánh xạ bảo toàn diện tích $f$, và cho $t = \operatorname{tr} Df(\mathbf{p})$. Điểm $\mathbf{p}$ là một **điểm bất động eliptic** nếu $|t| < 2$, một điểm bất động parabolic nếu $|t| = 2$, và một điểm bất động hyperbolic nếu $|t| > 2$. Một điểm tuần hoàn chu kỳ $n$ có kiểu của điểm bất động của $f^n$.
:::

Các tên gọi đến từ các đường cong bất biến của ánh xạ tuyến tính $M = Df(\mathbf{p})$, mà @fig:apm-trace cho thấy.

::: proposition prop:apm-trace (Vết quyết định kiểu)
Cho $M$ là một ma trận thực $2 \times 2$ với $\det M = 1$ và $t = \operatorname{tr} M$. Dạng toàn phương $Q(\mathbf{x}) = \omega(\mathbf{x}, M\mathbf{x})$ thỏa mãn $Q(M\mathbf{x}) = Q(\mathbf{x})$, và biệt thức của nó là $t^2 - 4$.

1. Nếu $|t| < 2$, các trị riêng là $e^{\pm i\beta}$ với $\cos\beta = t/2$ và $0 < \beta < \pi$. $Q$ là xác định, và các quỹ đạo nằm trên các elip $Q = c$.
2. Nếu $|t| = 2$, trị riêng duy nhất là $t/2 = \pm 1$, và $Q$ là bình phương của một dạng tuyến tính, sai khác dấu, hoặc bằng $0$.
3. Nếu $|t| > 2$, các trị riêng là thực, $\lambda$ và $1/\lambda$ với $|\lambda| > 1$. $Q$ là không xác định, và các quỹ đạo nằm trên các hypebol $Q = c$.
:::

::: proof
Với các ma trận $2 \times 2$, $\omega(M\mathbf{u}, M\mathbf{w}) = \det M \, \omega(\mathbf{u}, \mathbf{w}) = \omega(\mathbf{u}, \mathbf{w})$. Vậy $Q(M\mathbf{x}) = \omega(M\mathbf{x}, M(M\mathbf{x})) = \omega(\mathbf{x}, M\mathbf{x}) = Q(\mathbf{x})$. Với $M = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$, $Q(x, y) = c x^2 + (d - a) xy - b y^2$, có biệt thức $(d - a)^2 + 4bc = (a + d)^2 - 4(ad - bc) = t^2 - 4$. Một dạng có biệt thức âm là xác định, một dạng có biệt thức dương là tích của hai dạng tuyến tính độc lập, và một dạng có biệt thức $0$ là $\pm$ một bình phương hoặc bằng $0$. Các trị riêng đến từ phần 3 của @thm:apm-eigenvalues.
:::

Với ba ma trận của @fig:apm-trace, $Q$ là $-(x^2 - xy + y^2)$, $-y^2$ và $x^2 - xy - y^2$. Ma trận thứ nhất có $t = 1$ và $\beta = \pi/3$, nên sáu bước làm thành một vòng. Ma trận thứ ba có các trị riêng $(3 \pm \sqrt5)/2$. Một điểm bất động hyperbolic của một ánh xạ bảo toàn diện tích luôn là một điểm yên ngựa theo nghĩa của @def:hgr-hyperbolic-fixed-point, không bao giờ là một điểm hút hay một điểm đẩy. Khi $t < -2$, các trị riêng âm và các quỹ đạo gần điểm đó lật từ bên này sang bên kia.

::: pitfall pit:apm-linear-type
Kiểu là một phát biểu về đạo hàm. Một điểm hyperbolic vẫn là một điểm yên ngựa đối với $f$, theo @thm:hgr-hartman-grobman. Một điểm eliptic là một tâm đối với $Df(\mathbf{p})$, nhưng các số hạng bậc cao hơn có thể làm các quỹ đạo của $f$ lang thang ra xa. @sec:apm-recurrence trở lại điều này.
:::

::: check chk:apm-symplectic
1. $\begin{pmatrix} 3 & 2 \\ 4 & 3 \end{pmatrix}$ có là symplectic không? Kiểu của nó là gì?
2. Chứng minh rằng một ma trận symplectic $2 \times 2$ với $t = 0$ thỏa mãn $M^4 = I$.
3. Chứng minh rằng bản thân $J$ là symplectic, và tìm các trị riêng của nó với $m = 1$.
:::

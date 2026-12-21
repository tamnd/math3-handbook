---
title: "Hệ tuyến tính và phương trình Lyapunov"
source: content/N4-ordinary-differential-equations/10-lyapunov/04-lyap-linear.md
source_hash: "6b30fab0"
translator: agent
reviewed_by: ""
---

Xét $\mathbf{x}' = A\mathbf{x}$ với
$$ A = \begin{pmatrix} 0 & 1 \\ -2 & -3 \end{pmatrix} , $$
có các trị riêng $-1$ và $-2$. Mọi nghiệm đều dần tới $\mathbf{0}$, nên hẳn phải có một hàm Lyapunov. Lần thử đầu tiên là $V = \lVert \mathbf{x} \rVert^2$, với $\dot V = 2 \mathbf{x} \cdot A\mathbf{x} = -2 x_1 x_2 - 6 x_2^2$. Tại $\mathbf{x} = (1, -0.2)$ giá trị này là $0.16 > 0$: nghiệm đi qua điểm này rời xa $\mathbf{0}$ trong một khoảnh khắc. Vậy chuẩn Euclid không phải là một hàm Lyapunov, và ta cần một dạng toàn phương phù hợp với $A$. Mục này chỉ ra rằng một dạng như vậy tồn tại khi và chỉ khi mọi trị riêng của $A$ có phần thực âm, và cách tính nó.

## Phương trình Lyapunov

Cho $P$ là một [[symmetric-matrix|ma trận đối xứng]] thực và $V(\mathbf{x}) = \mathbf{x}^{\mathsf T} P \mathbf{x}$. Dọc theo các nghiệm của $\mathbf{x}' = A\mathbf{x}$,
$$ \dot V(\mathbf{x}) = (A\mathbf{x})^{\mathsf T} P \mathbf{x} + \mathbf{x}^{\mathsf T} P A \mathbf{x} = \mathbf{x}^{\mathsf T} \big( A^{\mathsf T} P + P A \big) \mathbf{x} . $$
Vậy $V$ là một hàm Lyapunov chặt tại $\mathbf{0}$ trên $\mathbb{R}^n$ khi $P$ [[positive-definite|xác định dương]] và $A^{\mathsf T} P + PA$ xác định âm. Điều này dẫn ta tới việc cho trước vế phải. Với một ma trận đối xứng $Q$ cỡ $n \times n$, phương trình tuyến tính
$$ A^{\mathsf T} P + P A = -Q $$ {#eq:lyap-equation}
với ẩn là ma trận $P$ được gọi là **phương trình Lyapunov** của $A$ và $Q$. Nếu $P$ là nghiệm thì $P^{\mathsf T}$ cũng vậy, vì $Q$ đối xứng.

::: example ex:lyap-equation-2x2 (Giải phương trình bằng tay)
Với ma trận $A$ ở trên và $Q = I$, viết $P = \begin{pmatrix} a & b \\ b & c \end{pmatrix}$. Khi đó
$$ A^{\mathsf T} P = \begin{pmatrix} -2b & -2c \\ a - 3b & b - 3c \end{pmatrix} , $$
và $PA$ là chuyển vị của nó. Ba phần tử của @eq:lyap-equation trên và phía trên đường chéo là
$$ -4b = -1 , \qquad a - 3b - 2c = 0 , \qquad 2b - 6c = -1 . $$
Vậy $b = \frac14$, $c = \frac14$ và $a = \frac54$. Các định thức con chính $\frac54$ và $\frac54 \cdot \frac14 - \frac1{16} = \frac14$ đều dương, nên $P$ xác định dương theo @thm:positive-definite-tests. Hình bên trái của @fig:lyap-quadratic cho thấy các ellipse $\mathbf{x}^{\mathsf T} P \mathbf{x} = c$, mà các quỹ đạo cắt theo hướng vào trong.
:::

::: theorem thm:lyap-equation (Phương trình Lyapunov)
Cho $A$ là một ma trận thực cỡ $n \times n$. Các khẳng định sau là tương đương.

1. Mọi trị riêng của $A$ có phần thực âm.
2. Với mọi ma trận đối xứng xác định dương $Q$, phương trình @eq:lyap-equation có đúng một nghiệm $P$, và $P$ đối xứng, xác định dương.
3. Với một ma trận đối xứng xác định dương $Q$ nào đó, phương trình @eq:lyap-equation có một nghiệm $P$ đối xứng, xác định dương.

Khi các khẳng định này đúng, nghiệm là
$$ P = \int_0^\infty e^{tA^{\mathsf T}} Q \, e^{tA} \, dt . $$ {#eq:lyap-integral}
:::

::: proof
Kế hoạch: dưới 1, tích phân hội tụ và là nghiệm của phương trình; ngược lại, một vectơ riêng biến phương trình thành một điều kiện về dấu của trị riêng tương ứng.

Từ 1 suy ra 2. Chọn $\alpha > 0$ sao cho mọi trị riêng của $A$ có phần thực nhỏ hơn $-\alpha$. Ma trận $B = A + \alpha I$ có các trị riêng $\lambda + \alpha$, tất cả đều có phần thực âm, nên $e^{tB} \to 0$ khi $t \to \infty$ theo @cor:jor-stability. Một hàm liên tục trên $[0, \infty)$ dần tới $0$ thì bị chặn, nên $\lVert e^{tB} \rVert \le M$ với mọi $t \ge 0$. Vì $A$ và $\alpha I$ giao hoán, $e^{tA} = e^{-\alpha t} e^{tB}$ theo @lem:lsys-exp-commute, và $\lVert e^{tA} \rVert \le M e^{-\alpha t}$. Cận này cũng đúng cho $e^{tA^{\mathsf T}} = (e^{tA})^{\mathsf T}$. Vậy hàm dưới dấu tích phân của @eq:lyap-integral bị chặn bởi $M^2 \lVert Q \rVert e^{-2\alpha t}$, và tích phân hội tụ.

Ma trận $P$ đối xứng, vì hàm dưới dấu tích phân đối xứng. Với $\mathbf{x} \ne \mathbf{0}$,
$$ \mathbf{x}^{\mathsf T} P \mathbf{x} = \int_0^\infty (e^{tA}\mathbf{x})^{\mathsf T} Q (e^{tA}\mathbf{x}) \, dt > 0 , $$
vì hàm dưới dấu tích phân liên tục, không bao giờ âm, và dương tại $t = 0$. Vậy $P$ xác định dương. Theo @prop:lsys-exp-derivative và quy tắc đạo hàm của tích,
$$ \frac{d}{dt} \Big( e^{tA^{\mathsf T}} Q e^{tA} \Big) = A^{\mathsf T} \big( e^{tA^{\mathsf T}} Q e^{tA} \big) + \big( e^{tA^{\mathsf T}} Q e^{tA} \big) A . $$
Lấy tích phân từ $0$ đến $T$ và cho $T \to \infty$. Vế trái cho $e^{TA^{\mathsf T}} Q e^{TA} - Q \to -Q$, và vế phải cho $A^{\mathsf T} P + PA$. Vậy $P$ là nghiệm của @eq:lyap-equation.

Về tính duy nhất, cho $X$ là nghiệm của $A^{\mathsf T} X + XA = 0$. Khi đó $\frac{d}{dt} \big( e^{tA^{\mathsf T}} X e^{tA} \big) = e^{tA^{\mathsf T}} (A^{\mathsf T} X + XA) e^{tA} = 0$, nên $e^{tA^{\mathsf T}} X e^{tA} = X$ với mọi $t$. Vế trái dần tới $0$, nên $X = 0$. Hiệu của hai nghiệm của @eq:lyap-equation là một $X$ như vậy.

Từ 2 suy ra 3. Lấy $Q = I$.

Từ 3 suy ra 1. Cho $\lambda \in \mathbb{C}$ là một trị riêng của $A$ với vectơ riêng $\mathbf{v} \in \mathbb{C}^n$, và viết $\mathbf{v}^* = \overline{\mathbf{v}}^{\mathsf T}$. Vì $A$ thực, $\mathbf{v}^* A^{\mathsf T} = (A\mathbf{v})^* = \overline{\lambda} \mathbf{v}^*$. Nhân @eq:lyap-equation với $\mathbf{v}^*$ ở bên trái và với $\mathbf{v}$ ở bên phải:
$$ (\overline{\lambda} + \lambda) \, \mathbf{v}^* P \mathbf{v} = -\mathbf{v}^* Q \mathbf{v} . $$
Với $\mathbf{v} = \mathbf{a} + i\mathbf{b}$, trong đó $\mathbf{a}$, $\mathbf{b}$ thực, một ma trận thực đối xứng $P$ cho $\mathbf{v}^* P \mathbf{v} = \mathbf{a}^{\mathsf T} P \mathbf{a} + \mathbf{b}^{\mathsf T} P \mathbf{b}$, là số dương vì $\mathbf{v} \ne \mathbf{0}$. Điều tương tự đúng cho $Q$. Vậy $2 \operatorname{Re} \lambda = -\mathbf{v}^* Q \mathbf{v} / \mathbf{v}^* P \mathbf{v} < 0$.
:::

Bước từ 3 suy ra 1 nói nhiều hơn: chỉ một ma trận xác định dương $P$ với $A^{\mathsf T} P + PA$ xác định âm đã đủ xác nhận rằng mọi trị riêng nằm trong nửa mặt phẳng trái, mà không cần tính chúng. Với một ma trận có trị riêng mang phần thực dương, phương trình vẫn có thể có nghiệm, nhưng nghiệm đó không xác định dương. Với điểm yên ngựa $A = \operatorname{diag}(2, -1)$ và $Q = I$, nghiệm là $P = \operatorname{diag}(-\frac14, \frac12)$. Với một tâm, nghiệm không duy nhất: khi $A$ có các trị riêng $\pm i\omega$, vế trái của @eq:lyap-equation triệt tiêu với một $P \ne 0$ nào đó (@exr:lyap-sylvester).

## Lại nói về tuyến tính hóa

Định lý của Chương 9 về các điểm cân bằng hút nói rằng $\mathbf{p}$ ổn định tiệm cận khi mọi trị riêng của $D\mathbf{f}(\mathbf{p})$ có phần thực âm. Phương trình Lyapunov cho một chứng minh thứ hai, với một hàm Lyapunov tường minh. Ta viết $\lVert P \rVert$ cho [[operator-norm|chuẩn toán tử]].

::: corollary cor:lyap-linearization (Một hàm Lyapunov bậc hai từ tuyến tính hóa)
Cho $\mathbf{f}$ thuộc lớp $C^1$ trên tập mở $W \subseteq \mathbb{R}^n$, cho $\mathbf{p} \in W$ là một điểm cân bằng, và giả sử mọi trị riêng của $A = D\mathbf{f}(\mathbf{p})$ có phần thực âm. Cho $P$ là nghiệm của $A^{\mathsf T} P + PA = -I$. Khi đó $V(\mathbf{x}) = (\mathbf{x} - \mathbf{p})^{\mathsf T} P (\mathbf{x} - \mathbf{p})$ là một hàm Lyapunov chặt của $\mathbf{f}$ trên một hình cầu $B_\rho$ nào đó tâm $\mathbf{p}$, và $\mathbf{p}$ ổn định tiệm cận.
:::

::: proof
Theo @thm:lyap-equation, $P$ đối xứng và xác định dương, nên $V$ thỏa mãn điều kiện 1 của @def:lyap-function trên toàn bộ $\mathbb{R}^n$. Viết $\mathbf{y} = \mathbf{x} - \mathbf{p}$ và $\mathbf{f}(\mathbf{x}) = A\mathbf{y} + \mathbf{g}(\mathbf{x})$. Vì $\mathbf{f}(\mathbf{p}) = \mathbf{0}$,
$$ \mathbf{g}(\mathbf{x}) = \int_0^1 \big( D\mathbf{f}(\mathbf{p} + s\mathbf{y}) - A \big) \mathbf{y} \, ds , $$
nên $\lVert \mathbf{g}(\mathbf{x}) \rVert \le \omega(r) \lVert \mathbf{y} \rVert$ với $\lVert \mathbf{y} \rVert \le r$ và mỗi $r > 0$ mà $\overline{B}_r \subseteq W$, trong đó $\omega(r)$ là giá trị lớn nhất của $\lVert D\mathbf{f}(\mathbf{z}) - A \rVert$ trên $\overline{B}_r$. Vì $D\mathbf{f}$ liên tục, $\omega(r) \to 0$ khi $r \to 0$. Bây giờ $\nabla V(\mathbf{x}) = 2P\mathbf{y}$, và
$$ \dot V(\mathbf{x}) = 2 \mathbf{y}^{\mathsf T} P A \mathbf{y} + 2 \mathbf{y}^{\mathsf T} P \mathbf{g}(\mathbf{x}) = -\lVert \mathbf{y} \rVert^2 + 2 \mathbf{y}^{\mathsf T} P \mathbf{g}(\mathbf{x}) \le \big( -1 + 2 \lVert P \rVert \omega(r) \big) \lVert \mathbf{y} \rVert^2 , $$
trong đó $2 \mathbf{y}^{\mathsf T} P A \mathbf{y} = \mathbf{y}^{\mathsf T} (A^{\mathsf T} P + PA) \mathbf{y}$. Chọn $\rho > 0$ với $\overline{B}_\rho \subseteq W$ và $\omega(\rho) < 1 / (4 \lVert P \rVert)$. Khi đó $\dot V \le -\frac12 \lVert \mathbf{y} \rVert^2 < 0$ trên $B_\rho$ bỏ đi $\mathbf{p}$, và ta áp dụng được @thm:lyap-asymptotic.
:::

::: lean cor:lyap-linearization
:::

Hệ quả cho nhiều hơn định lý của Chương 9: nó cho tốc độ suy giảm (@exr:lyap-exponential), và cùng với @prop:lyap-sublevel nó cho một miền nằm trong miền hút.

::: example ex:lyap-pendulum-quadratic (Con lắc tắt dần)
Với $x_1' = x_2$, $x_2' = -\sin x_1 - \frac12 x_2$, tuyến tính hóa tại $\mathbf{0}$ là $A = \begin{pmatrix} 0 & 1 \\ -1 & -\frac12 \end{pmatrix}$, với các trị riêng $(-1 \pm i\sqrt{15})/4$. Phương pháp của @ex:lyap-equation-2x2 cho
$$ P = \begin{pmatrix} 9/4 & 1/2 \\ 1/2 & 2 \end{pmatrix} . $$
Đạo hàm của $V = \mathbf{x}^{\mathsf T} P \mathbf{x}$ dọc theo trường phi tuyến là $2 \mathbf{x}^{\mathsf T} P \mathbf{f}(\mathbf{x})$. Một chương trình cho thấy nó âm trên các ellipse $V = c$ với $0 < c < c_1 \approx 9.28$, và nó triệt tiêu tại một điểm của ellipse $V = c_1$. Theo @prop:lyap-sublevel, với $U = \{ V < c_1 \}$, mỗi ellipse đóng $V \le c$ với $c < c_1$ nằm trong miền hút của $\mathbf{0}$. Hình bên phải của @fig:lyap-quadratic minh họa điều này. Chương trình lấy mẫu $2000$ mức và $720$ góc, nên đây là một phép tính chứ không phải một chứng minh. @exr:lyap-pendulum-level yêu cầu một chứng minh với một $c$ nhỏ hơn.
:::

::: figure fig:lyap-quadratic {fig=n4-lyap-quadratic width=1.0}
Các hàm Lyapunov bậc hai từ @eq:lyap-equation với $Q = I$. Trái: $A = \begin{pmatrix} 0 & 1 \\ -2 & -3 \end{pmatrix}$ và các ellipse $\mathbf{x}^{\mathsf T} P \mathbf{x} = c$ với $c = 0.25$, $0.5$, $1$ và $1.5$, được các quỹ đạo của $\mathbf{x}' = A\mathbf{x}$ cắt theo hướng vào trong. Phải: con lắc tắt dần của @ex:lyap-pendulum-quadratic. $\dot V$ của nó âm trên các ellipse với $c < c_1 \approx 9.28$ và triệt tiêu tại điểm được đánh dấu trên ellipse $c = c_1$ (màu nhấn).
:::

## Giải phương trình bằng chương trình

Phương trình @eq:lyap-equation tuyến tính theo $n^2$ phần tử của $P$. Phần tử $(i, j)$ của nó là
$$ \sum_{k=1}^n \big( a_{ki} \, p_{kj} + p_{ik} \, a_{kj} \big) = -q_{ij} . $$
Với $n = 2$ hoặc $n = 3$, đây là một hệ gồm $4$ hoặc $9$ phương trình, giải được bằng [[gaussian-elimination|phép khử Gauss]].

::: algorithm alg:lyap-solve (Phương trình Lyapunov như một hệ tuyến tính)
1. đầu vào: một ma trận thực $A$ cỡ $n \times n$ và một ma trận đối xứng $Q$ cỡ $n \times n$
2. đánh số ẩn $p_{kj}$ là $kn + j$, với $k, j = 0$ đến $n - 1$
3. với mỗi cặp $(i, j)$, viết phương trình của phần tử $(i, j)$ thành hàng $in + j$ của một ma trận cỡ $n^2 \times (n^2 + 1)$. Với mỗi $k$, cộng $a_{ki}$ vào cột $kn + j$ và $a_{kj}$ vào cột $in + k$, và đặt $-q_{ij}$ vào cột cuối
4. giải bằng phép khử Gauss với [[partial-pivoting|chọn trụ một phần]]; nếu một phần tử trụ nhỏ hơn $10^{-12}$ lần hệ số lớn nhất, báo rằng phương trình không có nghiệm duy nhất
5. trả về $P$ với các phần tử $(p_{ij} + p_{ji})/2$
6. kiểm tra $P$ có xác định dương không bằng [[cholesky-factorization|phân tích Cholesky]] (@thm:cholesky): phân tích tồn tại với các phần tử trụ dương khi và chỉ khi $P$ xác định dương
:::

Gói Go `lyapunov` có các bước 2 đến 5 dưới tên `Solve` và bước 6 dưới tên `PosDef`. Các bước 2 và 3 là những dòng sau.

```go file=examples/N4/lyapunov/lyapunov.go region=lyap-solve
m := n * n
M := make([][]float64, m)
for i := 0; i < n; i++ {
    for j := 0; j < n; j++ {
        // equation (i, j): sum_k A[k][i] P[k][j] + P[i][k] A[k][j] = -Q[i][j]
        row := make([]float64, m+1)
        for k := 0; k < n; k++ {
            row[k*n+j] += A[k][i]
            row[i*n+k] += A[k][j]
        }
        row[m] = -Q[i][j]
        M[i*n+j] = row
    }
}
```

Các phép kiểm thử đối chiếu `Solve` với @ex:lyap-equation-2x2 và với con lắc của @ex:lyap-pendulum-quadratic. Chúng cũng dùng ma trận $\begin{pmatrix} -1 & 2 & 0 \\ 0 & -1 & 2 \\ 0 & 0 & -1 \end{pmatrix}$, với nghiệm $P = \begin{pmatrix} \frac12 & \frac12 & \frac12 \\ \frac12 & \frac32 & 2 \\ \frac12 & 2 & \frac92 \end{pmatrix}$ và phần dư dưới $10^{-12}$. Với điểm yên ngựa $\operatorname{diag}(2, -1)$, chúng kiểm tra rằng $P$ không xác định dương, và với tâm có các trị riêng $\pm i$, rằng phương pháp báo một hệ suy biến. Phương pháp cần cỡ $n^6$ phép toán, chấp nhận được khi $n$ nhỏ. Với $n$ lớn có những phương pháp cỡ $n^3$, trước hết đưa $A$ về dạng tam giác.

::: check chk:lyap-linear
1. Giải $A^{\mathsf T} P + PA = -I$ với $A = \operatorname{diag}(-1, -3)$.
2. Với những số thực $a$ nào thì $A = \begin{pmatrix} a & 1 \\ 0 & -1 \end{pmatrix}$ cho một nghiệm xác định dương của $A^{\mathsf T} P + PA = -I$?
3. Vì sao nghiệm của @eq:lyap-equation đối xứng khi nó duy nhất?
:::

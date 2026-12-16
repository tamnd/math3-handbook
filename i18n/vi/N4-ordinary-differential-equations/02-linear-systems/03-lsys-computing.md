---
title: Tính hàm mũ
source: content/N4-ordinary-differential-equations/02-linear-systems/03-lsys-computing.md
source_hash: "d60f21ba"
translator: agent
reviewed_by: ""
---

Chuỗi định nghĩa $e^{tA}$, nhưng đó là một cách kém để tìm công thức cho nó. Mục này đưa ra ba cách kết thúc sau hữu hạn bước: bằng vectơ riêng, bằng dạng Jordan, và bằng định lý Cayley-Hamilton. Cách thứ ba chỉ cần các trị riêng.

## Vectơ riêng và trị riêng phức

Nếu $A$ có một cơ sở gồm các vectơ riêng $\mathbf{v}_1, \dots, \mathbf{v}_n$ với các trị riêng $\lambda_1, \dots, \lambda_n$ thì @thm:exp-diagonal cho $e^{tA} = Pe^{tD}P^{-1}$, trong đó $P$ có các cột $\mathbf{v}_j$ và $D = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$. Nói theo nghiệm, nghiệm với $\mathbf{x}(0) = c_1 \mathbf{v}_1 + \dots + c_n \mathbf{v}_n$ là
$$ \mathbf{x}(t) = c_1 e^{\lambda_1 t} \mathbf{v}_1 + \dots + c_n e^{\lambda_n t} \mathbf{v}_n . $$ {#eq:lsys-eigen-solution}
Mỗi vectơ riêng sinh ra một đường thẳng mà các nghiệm không rời khỏi, và trên đó nghiệm tăng hoặc giảm như $e^{\lambda_j t}$.

Một ma trận thực có thể có trị riêng phức. Chúng đi thành cặp $a \pm ib$, và khi đó công thức trên đúng với các vectơ phức. Để có nghiệm thực, ta lấy phần thực và phần ảo.

::: proposition prop:lsys-real-pair (Một cặp trị riêng phức)
Cho $A$ thực, và cho $A\mathbf{v} = \lambda\mathbf{v}$ với $\lambda = a + ib$, $b \ne 0$ và $\mathbf{v} = \mathbf{u} + i\mathbf{w}$ với các vectơ thực $\mathbf{u}$ và $\mathbf{w}$. Khi đó $\mathbf{u}$ và $\mathbf{w}$ độc lập, mặt phẳng do chúng sinh ra bất biến dưới $A$, và trong cơ sở $(\mathbf{u}, \mathbf{w})$ của mặt phẳng này
$$ A \text{ tác động như } M = \begin{bmatrix} a & b \\ -b & a \end{bmatrix}, \qquad e^{tM} = e^{at} \begin{bmatrix} \cos bt & \sin bt \\ -\sin bt & \cos bt \end{bmatrix} . $$ {#eq:lsys-real-pair}
Các nghiệm thực trong mặt phẳng này là $e^{at}(\cos(bt)\mathbf{u} - \sin(bt)\mathbf{w})$ và $e^{at}(\sin(bt)\mathbf{u} + \cos(bt)\mathbf{w})$, cùng các tổ hợp của chúng.
:::

::: proof
Phần thực và phần ảo của $A(\mathbf{u} + i\mathbf{w}) = (a + ib)(\mathbf{u} + i\mathbf{w})$ cho $A\mathbf{u} = a\mathbf{u} - b\mathbf{w}$ và $A\mathbf{w} = b\mathbf{u} + a\mathbf{w}$, nên mặt phẳng bất biến và $A[\mathbf{u} \ \mathbf{w}] = [\mathbf{u} \ \mathbf{w}]M$. Nếu $\mathbf{w} = c\mathbf{u}$ với một số thực $c$ thì $\mathbf{v} = (1 + ic)\mathbf{u}$ và $\mathbf{u}$ sẽ là một vectơ riêng thực với trị riêng $\lambda$, vốn không phải số thực; và trường hợp $\mathbf{u} = \mathbf{0}$ bị loại theo cùng cách. Vậy $\mathbf{u}$ và $\mathbf{w}$ độc lập. Viết $M = aI - bK$ với $K = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$. Các ma trận $aI$ và $K$ giao hoán, và $e^{-btK}$ là phép quay một góc $-bt$ theo @ex:dyn-exp-examples, nên @lem:lsys-exp-commute cho @eq:lsys-real-pair. Các nghiệm là các cột của $[\mathbf{u} \ \mathbf{w}]e^{tM}$.
:::

Đây là dạng Jordan thực của A2 (@thm:jor-real) cho một cặp trị riêng đơn. Trong tọa độ theo $(\mathbf{u}, \mathbf{w})$, mỗi nghiệm quay với tốc độ góc $b$ và độ dài của nó thay đổi theo thừa số $e^{at}$.

::: example ex:lsys-spiral-exp (Một đường xoắn ốc)
Cho $A = \begin{bmatrix} -1 & -4 \\ 1 & -1 \end{bmatrix}$, có các trị riêng $-1 \pm 2i$. Với $\lambda = -1 + 2i$, ma trận $A - \lambda I = \begin{bmatrix} -2i & -4 \\ 1 & -2i \end{bmatrix}$ có hạt nhân sinh bởi $\mathbf{v} = (2i, 1)$, nên $\mathbf{u} = (0, 1)$ và $\mathbf{w} = (2, 0)$. Với $P = [\mathbf{u} \ \mathbf{w}]$, $c = \cos 2t$ và $s = \sin 2t$,
$$ e^{tA} = P e^{tM} P^{-1} = e^{-t} \begin{bmatrix} 0 & 2 \\ 1 & 0 \end{bmatrix} \begin{bmatrix} c & s \\ -s & c \end{bmatrix} \begin{bmatrix} 0 & 1 \\ 1/2 & 0 \end{bmatrix} = e^{-t} \begin{bmatrix} c & -2s \\ s/2 & c \end{bmatrix} . $$
Tại $t = 0$, ma trận này bằng $I$, và đạo hàm của nó tại $t = 0$ là $-I + \begin{bmatrix} 0 & -4 \\ 1 & 0 \end{bmatrix} = A$, đúng như phải thế.
:::

## Dạng Jordan

Nếu $A$ có quá ít vectơ riêng, A2 cho dạng Jordan $A = PJP^{-1}$, với $J$ gồm các khối $\lambda I + N$ trong đó $N$ có các số một ngay trên đường chéo. Khi đó $e^{tA} = Pe^{tJ}P^{-1}$, và $e^{tJ}$ gồm hàm mũ của các khối. Với một khối cỡ $m$, @thm:jor-exp-block cho
$$ e^{t(\lambda I + N)} = e^{\lambda t} \Big( I + tN + \frac{t^2}{2!} N^2 + \dots + \frac{t^{m - 1}}{(m - 1)!} N^{m - 1} \Big) , $$ {#eq:lsys-jordan-exp}
vì $\lambda I$ giao hoán với $N$ và $N^m = 0$. Vậy các phần tử của $e^{tA}$ là tổ hợp của các hàm $t^k e^{\lambda t}$, với $k$ nhỏ hơn cỡ của khối lớn nhất ứng với $\lambda$.

Khi $A$ chỉ có một trị riêng $\lambda$, ta hoàn toàn không cần $P$. Ma trận $N = A - \lambda I$ lũy linh theo định lý Cayley-Hamilton, vì đa thức đặc trưng là $(\lambda - x)^n$, và nó giao hoán với $\lambda I$. Vậy @eq:lsys-jordan-exp đúng với $N = A - \lambda I$ và $m = n$.

::: example ex:lsys-double (Một trị riêng kép)
Cho $A = \begin{bmatrix} 3 & 1 \\ -1 & 1 \end{bmatrix}$. Vết bằng $4$ và định thức bằng $4$, nên đa thức đặc trưng là $(x - 2)^2$. Ở đây $N = A - 2I = \begin{bmatrix} 1 & 1 \\ -1 & -1 \end{bmatrix}$ có $N^2 = 0$, và
$$ e^{tA} = e^{2t}(I + tN) = e^{2t} \begin{bmatrix} 1 + t & t \\ -t & 1 - t \end{bmatrix} . $$
Các vectơ riêng duy nhất là các bội của $(1, -1)$. Các nghiệm nằm ngoài đường thẳng này chứa số hạng $te^{2t}$.
:::

Trường hợp đơn giản nhất là $\lambda = 0$ và $N = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$, với $e^{tN} = \begin{bmatrix} 1 & t \\ 0 & 1 \end{bmatrix}$. Các nghiệm là $x_1 = x_1(0) + t x_2(0)$, $x_2 = x_2(0)$: mỗi điểm di chuyển dọc một đường thẳng nằm ngang với tốc độ $x_2(0)$. Đây là một phép trượt của mặt phẳng, được vẽ trong @fig:lsys-jordan-shear cùng với dòng của một khối có $\lambda < 0$.

::: figure fig:lsys-jordan-shear {fig=n4-lsys-jordan-shear width=0.9}
(a) Dòng của $N = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$: hình vuông $[0, 1]^2$ và các ảnh của nó qua $e^{tN}$ tại $t = 1$ và $t = 2$. Các quỹ đạo là các đường thẳng nằm ngang, và các điểm trên trục $x_2 = 0$ là các điểm cân bằng. (b) Các nghiệm của $\mathbf{x}' = (-I + N)\mathbf{x}$. Chúng đều dần tới $\mathbf{0}$, và mọi nghiệm trừ các nghiệm trên đường thẳng riêng (tô màu nhấn) đều xoay lại để tiến tới $\mathbf{0}$ dọc theo đường thẳng đó.
:::

## Phương pháp Putzer

Dạng Jordan cần các vectơ riêng suy rộng. Phương pháp sau tránh được chúng, và chỉ dùng các trị riêng và định lý Cayley-Hamilton.

::: proposition prop:lsys-putzer (Phương pháp Putzer)
Cho $\lambda_1, \dots, \lambda_n$ là các trị riêng của ma trận $A$ cỡ $n \times n$, mỗi trị riêng được liệt kê số lần bằng bội của nó, theo thứ tự tùy ý. Đặt
$$ P_0 = I, \qquad P_k = (A - \lambda_k I) P_{k - 1} \quad (k = 1, \dots, n) , $$
và cho $r_1, \dots, r_n$ là nghiệm của hệ tam giác
$$ r_1' = \lambda_1 r_1, \quad r_1(0) = 1; \qquad r_k' = \lambda_k r_k + r_{k - 1}, \quad r_k(0) = 0 \quad (k = 2, \dots, n) . $$ {#eq:lsys-putzer-system}
Khi đó
$$ e^{tA} = \sum_{k = 0}^{n - 1} r_{k + 1}(t) P_k . $$ {#eq:lsys-putzer}
:::

::: proof
Các phương trình @eq:lsys-putzer-system là tuyến tính cấp một và có thể giải lần lượt từng phương trình, bằng công thức của Chương 1. Gọi $\Phi(t)$ là vế phải của @eq:lsys-putzer. Khi đó $\Phi(0) = r_1(0)P_0 = I$. Từ định nghĩa của $P_{k + 1}$, $AP_k = P_{k + 1} + \lambda_{k + 1}P_k$. Đặt $r_0 = 0$. Khi đó
$$ \Phi' - A\Phi = \sum_{k = 0}^{n - 1} (\lambda_{k + 1} r_{k + 1} + r_k) P_k - \sum_{k = 0}^{n - 1} r_{k + 1} (P_{k + 1} + \lambda_{k + 1} P_k) = \sum_{k = 0}^{n - 1} r_k P_k - \sum_{k = 1}^{n} r_k P_k = -r_n P_n . $$
Mà $P_n = (A - \lambda_n I) \cdots (A - \lambda_1 I)$ là đa thức đặc trưng của $A$ tính tại $A$, sai khác một dấu, nên $P_n = 0$ theo định lý Cayley-Hamilton (@thm:minp-cayley-hamilton). Vậy $\Phi' = A\Phi$ và $\Phi(0) = I$. Mỗi cột của $\Phi$ giải $\mathbf{x}' = A\mathbf{x}$ với cùng giá trị ban đầu như cột tương ứng của $e^{tA}$, và theo @thm:lsys-exp-solution, $\Phi = e^{tA}$.
:::

Các trị riêng có thể là số phức, và khi đó các $r_k$ và $P_k$ là phức, nhưng tổng của chúng là thực. Với $n = 2$, phương pháp cho một công thức tường minh. Ở đây $r_1 = e^{\lambda_1 t}$, và $r_2$ giải $r_2' = \lambda_2 r_2 + e^{\lambda_1 t}$ với $r_2(0) = 0$:
$$ r_2(t) = \frac{e^{\lambda_1 t} - e^{\lambda_2 t}}{\lambda_1 - \lambda_2} \ (\lambda_1 \ne \lambda_2), \qquad r_2(t) = t e^{\lambda_1 t} \ (\lambda_1 = \lambda_2) , $$
và $e^{tA} = e^{\lambda_1 t} I + r_2(t)(A - \lambda_1 I)$. Với $n = 3$, ba hàm $r_k$ ứng với các trị riêng $-\frac12$, $-1$ và $-2$ được vẽ trong @fig:lsys-putzer.

::: figure fig:lsys-putzer {fig=n4-lsys-putzer width=0.75}
Các hàm $r_1$, $r_2$ và $r_3$ của phương pháp Putzer ứng với các trị riêng $\lambda_1 = -\frac12$, $\lambda_2 = -1$ và $\lambda_3 = -2$. Mỗi $r_k$ với $k \ge 2$ bắt đầu tại $r_k(0) = 0$, tăng lên khi $r_{k - 1}$ nuôi nó, rồi giảm dần. Chương trình giải @eq:lsys-putzer-system bằng phương pháp Runge-Kutta và đối chiếu với các công thức tường minh.
:::

## Một dạng tường minh cho ma trận $2 \times 2$

Với một ma trận thực cỡ $2 \times 2$, một dạng đối xứng của công thức Putzer tránh được số phức. Cho $\tau = \frac12 \operatorname{tr} A$ và $q = \tau^2 - \det A$, và đặt $B = A - \tau I$. Các trị riêng của $A$ là $\tau \pm \sqrt{q}$, và theo định lý Cayley-Hamilton, $B^2 = qI$, vì $B$ có vết $0$ và định thức $-q$. Khi đó chuỗi của $e^{tB}$ tách thành các số hạng chẵn và lẻ, và với $e^{tA} = e^{\tau t} e^{tB}$:

::: algorithm alg:lsys-expm2 (Hàm mũ của một ma trận $2 \times 2$)
1. $\tau \gets \frac12 \operatorname{tr} A$, $q \gets \tau^2 - \det A$, $w \gets \sqrt{|q|}$
2. nếu $q > 0$: $c \gets \cosh wt$, $s \gets (\sinh wt)/w$
3. nếu $q < 0$: $c \gets \cos wt$, $s \gets (\sin wt)/w$
4. nếu $q = 0$: $c \gets 1$, $s \gets t$
5. trả về $e^{\tau t}(cI + s(A - \tau I))$
:::

```go file=examples/N4/linear/linear.go region=expm2
tau := (a[0][0] + a[1][1]) / 2
q := tau*tau - (a[0][0]*a[1][1] - a[0][1]*a[1][0])
var c, s float64
switch w := math.Sqrt(math.Abs(q)); {
case w*math.Abs(t) < 1e-8:
    c, s = 1+q*t*t/2, t*(1+q*t*t/6) // the series, for small |q t^2|
case q > 0:
    c, s = math.Cosh(w*t), math.Sinh(w*t)/w
default:
    c, s = math.Cos(w*t), math.Sin(w*t)/w
}
e := math.Exp(tau * t)
return M2{
    {e * (c + s*(a[0][0]-tau)), e * s * a[0][1]},
    {e * s * a[1][0], e * (c + s*(a[1][1]-tau))},
}
```

Chương trình thay trường hợp $q = 0$ bằng các số hạng đầu của chuỗi khi $w|t|$ rất nhỏ, vì ở đó $\sinh(wt)/w$ sẽ mất chữ số. Các phép thử của nó so sánh nó với chuỗi và với phương pháp co giãn và bình phương của A1 (@alg:expm) trên các điểm yên ngựa, điểm nút, đường xoắn ốc và khối Jordan. Công thức là chính xác, nhưng không phải lúc nào cũng là cách tính tốt nhất: với $q > 0$ lớn, $c$ và $s\,w$ đều gần $\frac12 e^{wt}$, và hai số hạng của một phần tử có thể triệt tiêu nhau. Bài tổng quan của Moler và Van Loan [@molervanloan2003] so sánh nhiều phương pháp tính $e^{tA}$ và những chỗ chúng thất bại.

::: check chk:lsys-computing
1. Dùng công thức $2 \times 2$ để tìm $e^{tA}$ với $A = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}$.
2. Với những ma trận $A$ nào thì $P_1 = 0$ trong phương pháp Putzer, và khi đó công thức cho gì?
3. Những hàm nào của $t$ xuất hiện trong $e^{tA}$ nếu $A$ cỡ $3 \times 3$ chỉ có một trị riêng $-1$ và chỉ một vectơ riêng độc lập?
:::

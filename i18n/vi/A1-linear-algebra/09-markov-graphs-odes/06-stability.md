---
title: Tính ổn định
source: content/A1-linear-algebra/09-markov-graphs-odes/06-stability.md
source_hash: "47960aa9"
translator: agent
reviewed_by: ""
---

Một con lắc treo thẳng xuống sẽ trở lại sau một cú đẩy nhẹ. Một cây bút chì dựng đứng trên đầu nhọn thì đổ. Lúc đầu cả hai đều đứng yên, và sự khác biệt chỉ lộ ra khi có gì đó đẩy chúng. Gần một trạng thái nghỉ, nhiều hệ tuân theo $\mathbf{x}' = A\mathbf{x}$, trong đó $\mathbf{x}$ là độ lệch nhỏ so với trạng thái nghỉ. Trạng thái nghỉ là an toàn nếu mọi độ lệch như vậy đều tắt dần. Mục này chỉ ra rằng các trị riêng của $A$ quyết định điều đó, và câu hỏi tương tự cho các phép lặp có câu trả lời tương tự.

## Hệ ổn định

::: definition def:stable (Ổn định)
Hệ $\mathbf{x}' = A\mathbf{x}$ được gọi là **ổn định** nếu mọi nghiệm đều thỏa $\mathbf{x}(t) \to \mathbf{0}$ khi $t \to \infty$. Phép lặp $\mathbf{u}_{k+1} = A\mathbf{u}_k$ được gọi là ổn định nếu mọi nghiệm đều thỏa $\mathbf{u}_k \to \mathbf{0}$ khi $k \to \infty$.
:::

::: lean def:stable
:::

Nhiều sách gọi tính chất này là “ổn định tiệm cận”, và dành từ “ổn định” cho tính chất yếu hơn là các nghiệm luôn bị chặn. Với một ma trận chéo hóa được, câu trả lời nằm trong @eq:dyn-solution và @eq:eig-recurrence. Ta cho phép trị riêng và vectơ riêng phức, và dùng hàm mũ phức $e^{(a+bi)t} = e^{at}(\cos bt + i\sin bt)$. Độ lớn của nó là $|e^{(a+bi)t}| = e^{at}$, vì $\cos^2 bt + \sin^2 bt = 1$. Với định nghĩa này, $(e^{\lambda t})' = \lambda e^{\lambda t}$ cũng đúng với $\lambda$ phức, và @prop:dyn-diagonalizable vẫn đúng với số phức.

::: proposition prop:stability (Tính ổn định từ các trị riêng)
Cho $A$ là một ma trận thực cỡ $n \times n$ chéo hóa được trên trường số phức, với các trị riêng $\lambda_1, \dots, \lambda_n$.

1. Hệ $\mathbf{x}' = A\mathbf{x}$ ổn định khi và chỉ khi mọi trị riêng đều có phần thực âm.
2. Phép lặp $\mathbf{u}_{k+1} = A\mathbf{u}_k$ ổn định khi và chỉ khi mọi trị riêng đều có $|\lambda_i| < 1$.
:::

::: proof
1. Viết $\mathbf{x}_0 = \sum c_i\mathbf{v}_i$ trong một cơ sở gồm các vectơ riêng. Nghiệm $\mathbf{x}(t) = \sum c_ie^{\lambda_i t}\mathbf{v}_i$ có các số hạng với độ lớn $|c_i|e^{(\operatorname{Re}\lambda_i)t}\|\mathbf{v}_i\|$. Nếu mọi phần thực đều âm thì mỗi số hạng dần tới $\mathbf{0}$, và $\mathbf{x}(t)$ cũng vậy. Nếu có một $\lambda = a + bi$ với $a \ge 0$, với vectơ riêng $\mathbf{v}$, thì $e^{\lambda t}\mathbf{v}$ là một nghiệm có độ lớn $e^{at}\|\mathbf{v}\| \ge \|\mathbf{v}\|$. Phần thực và phần ảo của nó là các nghiệm thực, vì $A$ thực. Chúng không thể cùng dần tới $\mathbf{0}$, vì $e^{\lambda t}\mathbf{v}$ thì không. Vậy hệ không ổn định.
2. Lập luận tương tự với $\lambda_i^k$ thay cho $e^{\lambda_i t}$, có độ lớn $|\lambda_i|^k$.
:::

::: lean prop:stability
:::

Mệnh đề này cũng đúng với mọi $A$, chéo hóa được hay không, nhưng chứng minh cần đến dạng Jordan trong @rem:eig-jordan. Với ma trận $\lambda I + N$ trong @ex:dyn-exp-examples, các nghiệm chứa $te^{\lambda t}$, đại lượng này dần tới 0 khi $\lambda < 0$, vì hàm mũ lấn át thừa số $t$. Tập A2 đưa ra chứng minh tổng quát.

## Vết và định thức

Với ma trận $2 \times 2$, phép kiểm tra không cần đến trị riêng.

::: corollary cor:dyn-trace-det (Tính ổn định của một hệ $2 \times 2$)
Một hệ thực $2 \times 2$ $\mathbf{x}' = A\mathbf{x}$ ổn định khi và chỉ khi $\operatorname{tr} A < 0$ và $\det A > 0$.
:::

::: proof
Nếu các trị riêng là thực, cả hai đều âm khi và chỉ khi tổng của chúng $\operatorname{tr} A$ âm và tích của chúng $\det A$ dương. Nếu chúng là $a \pm bi$ với $b \ne 0$ thì $\operatorname{tr} A = 2a$ và $\det A = a^2 + b^2 > 0$, và phần thực $a$ âm khi và chỉ khi $\operatorname{tr} A < 0$. Các ma trận có trị riêng kép $\lambda$ mà không chéo hóa được có $\operatorname{tr} A = 2\lambda$ và $\det A = \lambda^2$, và chúng ổn định khi và chỉ khi $\lambda < 0$, theo nhận xét sau @prop:stability.
:::

::: lean cor:dyn-trace-det
:::

@fig:trace-det-stability đặt bốn loại chân dung pha của @sec:linear-odes lên mặt phẳng vết-định thức của @fig:trace-det-plane. Bên dưới trục $\det A = 0$ là các điểm yên ngựa. Bên trên trục đó, parabol $\det A = (\operatorname{tr} A)^2/4$ ngăn cách các nút với các tiêu điểm, và nửa trục $\det$ dương chứa các tâm. Các hệ ổn định lấp đầy góc phần tư bên trái phía trên trục.

::: figure fig:trace-det-stability {fig=a1-trace-det-stability width=0.75}
Mặt phẳng vết-định thức của các hệ $2 \times 2$ $\mathbf{x}' = A\mathbf{x}$. Các hệ ổn định lấp đầy góc phần tư được tô màu, $\operatorname{tr} A < 0$ và $\det A > 0$. Parabol $\det A = (\operatorname{tr} A)^2/4$ ngăn cách các nút (trị riêng thực) với các tiêu điểm (trị riêng phức), các điểm yên ngựa nằm dưới trục vết, và các tâm nằm trên nửa dương của trục định thức. Các chấm đánh dấu bốn ma trận của @fig:phase-gallery.
:::

::: example ex:dyn-spring (Lò xo có giảm chấn)
Một vật nặng gắn trên lò xo có ma sát tuân theo $y'' + cy' + ky = 0$ với $k > 0$ và $c \ge 0$. Viết dưới dạng hệ, $A = \begin{bmatrix} 0 & 1 \\ -k & -c \end{bmatrix}$, với $\operatorname{tr} A = -c$ và $\det A = k > 0$. Hệ ổn định khi và chỉ khi $c > 0$: chỉ cần có ma sát là vật sẽ dừng lại. Với $c^2 < 4k$, điểm $(\operatorname{tr} A, \det A)$ nằm phía trên parabol, chân dung pha là một tiêu điểm, và vật dao động với biên độ giảm dần. Với $c^2 > 4k$, đó là một nút, và vật từ từ trở về mà không dao động. Với $c = 0$, đó là một tâm, và vật dao động mãi mãi.
:::

## Phép lặp

Với một phép lặp, đường thẳng $\operatorname{Re}\lambda = 0$ được thay bằng đường tròn $|\lambda| = 1$. Một xích Markov không bao giờ ổn định theo nghĩa của @def:stable, vì nó có trị riêng 1, và quả thật các trạng thái của nó dần tới $\mathbf{q}$, chứ không tới $\mathbf{0}$. Nhưng sai số $\mathbf{e}_k = \mathbf{x}_k - \mathbf{q}$ thỏa $\mathbf{e}_{k+1} = P\mathbf{e}_k$ và có tổng các thành phần bằng 0. Trên không gian con gồm các vectơ như vậy, các trị riêng của một xích chính quy có $|\lambda| < 1$, theo @thm:perron-positive, và phép lặp của các sai số là ổn định.

Một máy tính giải $\mathbf{x}' = A\mathbf{x}$ bằng cách thay nó bằng một phép lặp. Phương pháp đơn giản nhất, [phương pháp Euler]{.idx}, lấy một bước thời gian nhỏ $h$ và đi theo mũi tên $A\mathbf{x}$ trong khoảng thời gian đó:
$$ \mathbf{x}_{k+1} = \mathbf{x}_k + hA\mathbf{x}_k = (I + hA)\mathbf{x}_k . $$
Ma trận $I + hA$ gồm hai số hạng đầu của chuỗi của $e^{hA}$, và $e^{hA}$ cho bước chính xác theo @sec:matrix-exponential. Các trị riêng của nó là $1 + h\lambda_i$, nên theo @prop:stability, phương pháp ổn định khi và chỉ khi mọi $|1 + h\lambda_i| < 1$. Điều này có thể sai khi bản thân hệ ổn định, và có thể đúng khi hệ không ổn định. Một chương trình so sánh hai phép lặp.

::: algorithm alg:phase-portrait (Các bước Euler so với nghiệm chính xác)
1. từ $\mathbf{x}_0$, tính các bước Euler $\mathbf{x}_{k+1} = \mathbf{x}_k + hA\mathbf{x}_k$ với $k = 0, \dots, n - 1$
2. tính $E = e^{hA}$ một lần bằng @alg:expm, và các mẫu chính xác $\mathbf{y}_{k+1} = E\mathbf{y}_k$ từ $\mathbf{y}_0 = \mathbf{x}_0$
3. trả về cả hai danh sách điểm
:::

```go file=examples/A1/ode/phase.go region=euler
pts := [][]float64{x0}
x := x0
for range n {
    ax := mulVec(a, x)
    y := make([]float64, len(x))
    for i := range x {
        y[i] = x[i] + h*ax[i] // one step along the arrow Ax
    }
    x = y
    pts = append(pts, x)
}
return pts
```

```go file=examples/A1/ode/phase.go region=exact
step := Expm(a, h) // computed once
pts := [][]float64{x0}
for k := range n {
    pts = append(pts, mulVec(step, pts[k]))
}
return pts
```

::: example ex:dyn-euler-center (Phương pháp Euler cho một tâm)
Với $J = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$, các nghiệm là những đường tròn. Ma trận Euler $I + hJ = \begin{bmatrix} 1 & -h \\ h & 1 \end{bmatrix}$ là một ma trận quay-co giãn với các trị riêng $1 \pm hi$ có độ lớn $\sqrt{1 + h^2} > 1$. Vậy mỗi bước Euler nhân độ dài với $\sqrt{1 + h^2}$, và các điểm xoắn ra ngoài. Với $h = 0.25$, 25 bước tới $t = 6.25$, khoảng một vòng, nhân độ dài với $(1.0625)^{12.5} \approx 2.13$. @fig:euler-vs-exact cho thấy đường xoắn ốc đó.
:::

::: figure fig:euler-vs-exact {fig=a1-euler-vs-exact width=0.6}
Phương pháp Euler cho $\mathbf{x}' = J\mathbf{x}$ từ $(1, 0)$ với các bước $h = 0.25$ (các chấm, 25 bước) và $h = 0.1$ (đường xoắn ốc bên trong, 63 bước), so với các mẫu chính xác $e^{khJ}\mathbf{x}_0$ trên đường tròn đơn vị (tô màu nhấn). Các bước chính xác nằm yên trên đường tròn; các bước Euler rời khỏi nó.
:::

Với một hệ ổn định, mối nguy là bước quá lớn. Với $x' = -10x$, bước Euler nhân với $1 - 10h$, và phép lặp chỉ ổn định khi $h < 0.2$. Bước $h = 0.3$ cho thừa số $-2$, và các số bùng nổ thành những bước nhảy đổi dấu, mặc dù mọi nghiệm đúng đều tắt dần. Một hệ có các trị riêng với độ lớn chênh lệch nhau rất nhiều, gọi là [hệ cứng]{.idx}, buộc phương pháp Euler phải dùng $h$ rất nhỏ, và giải tích số dùng những phương pháp khác cho nó.

::: pitfall pit:dyn-transient (Ổn định không có nghĩa là nhỏ)
Ma trận $A = \begin{bmatrix} -1 & 20 \\ 0 & -1 \end{bmatrix}$ có trị riêng kép $-1$, và $\mathbf{x}' = A\mathbf{x}$ ổn định. Nhưng $e^{tA} = e^{-t}\begin{bmatrix} 1 & 20t \\ 0 & 1 \end{bmatrix}$, và từ $(0, 1)$, thành phần thứ nhất $20te^{-t}$ đạt tới $20/e \approx 7.4$ tại $t = 1$ trước khi giảm dần. Các trị riêng quyết định dáng điệu về lâu dài, chứ không quyết định độ lớn của nghiệm trên đường đi.
:::

::: check chk:dyn-stability
1. Hệ $\mathbf{x}' = A\mathbf{x}$ có ổn định không với $A = \begin{bmatrix} -3 & 2 \\ 1 & -2 \end{bmatrix}$? Phép lặp $\mathbf{u}_{k+1} = A\mathbf{u}_k$ có ổn định không với cùng $A$ đó?
2. Với những bước $h > 0$ nào thì phương pháp Euler ổn định cho $x' = -4x$?
3. Một ma trận $2 \times 2$ có vết $-1$ và định thức $-6$. Hệ $\mathbf{x}' = A\mathbf{x}$ có loại chân dung pha nào?
:::

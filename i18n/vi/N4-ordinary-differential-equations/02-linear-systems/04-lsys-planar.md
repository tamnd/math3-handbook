---
title: Hệ tuyến tính phẳng
source: content/N4-ordinary-differential-equations/02-linear-systems/04-lsys-planar.md
source_hash: "cd78113e"
translator: agent
reviewed_by: ""
---

Với một hệ trong mặt phẳng, $\mathbf{x}' = A\mathbf{x}$ với $A$ là một ma trận thực cỡ $2 \times 2$, ta có thể vẽ mọi nghiệm trong một bức tranh. Mỗi nghiệm $\mathbf{x}(t)$ vạch ra một đường cong trong mặt phẳng, gọi là quỹ đạo của nó, và một mũi tên trên đường cong chỉ chiều của thời gian. **Chân dung pha** của hệ là mặt phẳng cùng với một số quỹ đạo được chọn để cho thấy dáng điệu của mọi quỹ đạo. A1 đã vẽ bốn chân dung như vậy (@fig:phase-gallery). Mục này đặt tên cho chúng, bổ sung các trường hợp A1 bỏ qua, và chứng minh rằng vết và định thức quyết định bức tranh ta nhận được.

Các quỹ đạo không cắt nhau. Nếu hai quỹ đạo gặp nhau tại một điểm $\mathbf{p}$, với $\mathbf{x}(t_1) = \mathbf{y}(t_2) = \mathbf{p}$, thì $t \mapsto \mathbf{y}(t + t_2 - t_1)$ là một nghiệm có giá trị $\mathbf{p}$ tại $t_1$, và theo @thm:lsys-exp-solution nó bằng $\mathbf{x}$. Vậy hai quỹ đạo là cùng một đường cong. Gốc tọa độ luôn là một điểm cân bằng, và nếu $\det A \ne 0$ thì nó là điểm cân bằng duy nhất.

## Bốn loại

Cho $\lambda_1$ và $\lambda_2$ là các trị riêng của $A$, và giả sử $\det A = \lambda_1 \lambda_2 \ne 0$.

::: definition def:lsys-saddle (Điểm yên ngựa)
Điểm cân bằng $\mathbf{0}$ của $\mathbf{x}' = A\mathbf{x}$ là một **điểm yên ngựa** nếu các trị riêng là thực với $\lambda_1 < 0 < \lambda_2$.
:::

::: lean def:lsys-saddle
:::

Với một điểm yên ngựa, cho $\mathbf{v}_1$ và $\mathbf{v}_2$ là các vectơ riêng. Các nghiệm trên đường thẳng của $\mathbf{v}_1$ đi về $\mathbf{0}$, còn các nghiệm trên đường thẳng của $\mathbf{v}_2$ đi ra xa nó. Trong tọa độ $\mathbf{x} = y_1 \mathbf{v}_1 + y_2 \mathbf{v}_2$, các nghiệm là $y_1 = c_1 e^{\lambda_1 t}$ và $y_2 = c_2 e^{\lambda_2 t}$, nên $|y_1|^{\lambda_2} |y_2|^{-\lambda_1} = |c_1|^{\lambda_2} |c_2|^{-\lambda_1}$ không đổi dọc theo mỗi nghiệm. Các quỹ đạo nằm ngoài hai đường thẳng là các đường cong giống hypebol: chúng đi vào dọc theo đường thẳng của $\mathbf{v}_1$ và đi ra dọc theo đường thẳng của $\mathbf{v}_2$. @fig:lsys-saddle vẽ chúng.

::: figure fig:lsys-saddle {fig=n4-lsys-saddle width=0.55}
Chân dung pha của điểm yên ngựa $\mathbf{x}' = A\mathbf{x}$ với $A = \begin{bmatrix} 1 & 1 \\ 4 & 1 \end{bmatrix}$, các trị riêng $3$ và $-1$. Các đường thẳng riêng (tô màu nhấn) mang các nghiệm đi thẳng ra dọc theo $(1, 2)$ và đi thẳng vào dọc theo $(1, -2)$. Mọi quỹ đạo khác đi vào gần đường thẳng ổn định và đi ra gần đường thẳng không ổn định.
:::

::: definition def:lsys-node (Điểm nút)
Điểm cân bằng $\mathbf{0}$ là một **điểm nút** nếu các trị riêng là thực và cùng dấu. Nó là một điểm nút ổn định nếu cả hai đều âm và một điểm nút không ổn định nếu cả hai đều dương. Một điểm nút với $\lambda_1 = \lambda_2$ là một [điểm nút hình sao]{.idx} nếu $A = \lambda_1 I$, và là một [điểm nút suy biến]{.idx} trong trường hợp còn lại.
:::

::: lean def:lsys-node
:::

Xét một điểm nút ổn định với $\lambda_1 < \lambda_2 < 0$ và các vectơ riêng $\mathbf{v}_1$ và $\mathbf{v}_2$. Trong nghiệm $c_1 e^{\lambda_1 t}\mathbf{v}_1 + c_2 e^{\lambda_2 t}\mathbf{v}_2$, cả hai số hạng đều giảm, và số hạng thứ nhất giảm nhanh hơn. Nếu $c_2 \ne 0$ thì
$$ \frac{\mathbf{x}(t)}{e^{\lambda_2 t}} = c_1 e^{(\lambda_1 - \lambda_2)t}\mathbf{v}_1 + c_2 \mathbf{v}_2 \to c_2 \mathbf{v}_2 , $$
nên nghiệm đi vào $\mathbf{0}$ tiếp xúc với đường thẳng của $\mathbf{v}_2$, vectơ riêng của sự suy giảm chậm hơn. Chỉ có hai nghiệm trên đường thẳng của $\mathbf{v}_1$ đi vào dọc theo $\mathbf{v}_1$. Với một điểm nút hình sao, mọi nghiệm đều là $e^{\lambda t}\mathbf{x}_0$ và các quỹ đạo là các tia. Với một điểm nút suy biến, @ex:lsys-double và @fig:lsys-jordan-shear cho thấy các nghiệm xoay lại và đi vào dọc theo đường thẳng riêng duy nhất. @fig:lsys-nodes vẽ ba loại này.

::: figure fig:lsys-nodes {fig=n4-lsys-nodes width=1}
Ba điểm nút ổn định. (a) $A = \begin{bmatrix} -2 & 1 \\ 1 & -2 \end{bmatrix}$ với các trị riêng $-1$ và $-3$: các quỹ đạo đi vào tiếp xúc với đường thẳng riêng chậm $(1, 1)$. (b) Điểm nút hình sao $A = -I$: các quỹ đạo là các tia. (c) Điểm nút suy biến $A = \begin{bmatrix} -1 & 1 \\ 0 & -1 \end{bmatrix}$: một đường thẳng riêng, và các quỹ đạo xoay lại để đi vào dọc theo nó.
:::

::: definition def:lsys-focus (Điểm tiêu)
Điểm cân bằng $\mathbf{0}$ là một **điểm tiêu**, hay điểm xoắn ốc, nếu các trị riêng là $a \pm ib$ với $b \ne 0$ và $a \ne 0$. Nó ổn định nếu $a < 0$ và không ổn định nếu $a > 0$.
:::

::: lean def:lsys-focus
:::

::: definition def:lsys-center (Tâm)
Điểm cân bằng $\mathbf{0}$ là một **tâm** nếu các trị riêng là $\pm ib$ với $b \ne 0$.
:::

::: lean def:lsys-center
:::

Theo @prop:lsys-real-pair, trong tọa độ theo cơ sở $(\mathbf{u}, \mathbf{w})$, mỗi nghiệm bằng $e^{at}$ nhân với một phép quay với tốc độ góc $b$. Vậy trong tọa độ này, các quỹ đạo của một điểm tiêu là các đường xoắn ốc lôgarit $r = r_0 e^{-(a/b)\theta}$, và các quỹ đạo của một tâm là các đường tròn. Trong tọa độ ban đầu, các đường tròn trở thành elip và các đường xoắn ốc bị biến dạng, như @fig:lsys-spirals cho thấy. Một đường xoắn ốc vẫn quấn quanh $\mathbf{0}$ vô hạn lần, và một elip vẫn là một quỹ đạo đóng: mỗi nghiệm của một tâm là tuần hoàn với chu kỳ $2\pi/b$.

Chiều quay có thể đọc trực tiếp từ $A$. Trong tọa độ cực, góc của một nghiệm thay đổi với tốc độ
$$ \theta' = \frac{x_1 x_2' - x_2 x_1'}{x_1^2 + x_2^2} = \frac{a_{21} x_1^2 + (a_{22} - a_{11}) x_1 x_2 - a_{12} x_2^2}{x_1^2 + x_2^2} . $$
Dạng toàn phương ở tử số có biệt thức $(a_{22} - a_{11})^2 + 4a_{12}a_{21} = T^2 - 4D$, theo ký hiệu của phần sau, và biệt thức này âm với một điểm tiêu và một tâm. Vậy dạng này có một dấu duy nhất trên toàn mặt phẳng trừ $\mathbf{0}$, đó là dấu của giá trị $a_{21}$ của nó tại $(1, 0)$. Chiều quay ngược chiều kim đồng hồ nếu $a_{21} > 0$ và cùng chiều kim đồng hồ nếu $a_{21} < 0$.

::: figure fig:lsys-spirals {fig=n4-lsys-spirals width=0.75}
(a) Điểm tiêu ổn định $A = \begin{bmatrix} -1 & -4 \\ 1 & -1 \end{bmatrix}$ của @ex:lsys-spiral-exp, các trị riêng $-1 \pm 2i$. Các quỹ đạo quấn ngược chiều kim đồng hồ vào $\mathbf{0}$, vì $a_{21} = 1 > 0$. (b) Tâm $A = \begin{bmatrix} 0 & 1 \\ -4 & 0 \end{bmatrix}$, các trị riêng $\pm 2i$. Các quỹ đạo là các elip $4x_1^2 + x_2^2 = \text{hằng số}$, chạy cùng chiều kim đồng hồ.
:::

## Mặt phẳng vết-định thức

Đa thức đặc trưng của $A$ là $x^2 - Tx + D$ với $T = \operatorname{tr} A$ và $D = \det A$. Các nghiệm của nó là
$$ \lambda_{1,2} = \frac{T}{2} \pm \sqrt{\frac{T^2}{4} - D} , $$ {#eq:lsys-eigen-td}
nên hai số $T$ và $D$ xác định các trị riêng và do đó xác định loại của điểm cân bằng. **Mặt phẳng vết-định thức** là mặt phẳng với các tọa độ $(T, D)$, trong đó mỗi ma trận $2 \times 2$ là một điểm.

::: theorem thm:lsys-classification (Phân loại các hệ phẳng)
Cho $A$ là một ma trận thực cỡ $2 \times 2$ với $T = \operatorname{tr} A$ và $D = \det A \ne 0$. Điểm cân bằng $\mathbf{0}$ của $\mathbf{x}' = A\mathbf{x}$ là

1. một điểm yên ngựa nếu $D < 0$;
2. một điểm nút nếu $0 < D < T^2/4$, và một điểm nút hình sao hoặc một điểm nút suy biến nếu $D = T^2/4$;
3. một điểm tiêu nếu $D > T^2/4$ và $T \ne 0$;
4. một tâm nếu $D > 0$ và $T = 0$.

Trong các trường hợp 2 và 3, điểm cân bằng ổn định khi $T < 0$ và không ổn định khi $T > 0$. Mọi nghiệm dần tới $\mathbf{0}$ khi $t \to \infty$ khi và chỉ khi $T < 0$ và $D > 0$.
:::

::: proof
Tích các trị riêng là $D$ và tổng của chúng là $T$. Nếu $T^2/4 - D \ge 0$ thì các trị riêng là thực theo @eq:lsys-eigen-td. Khi đó $D < 0$ nghĩa là trái dấu, một điểm yên ngựa, và $D > 0$ nghĩa là cùng dấu, một điểm nút, có dấu là dấu của $T$; các trị riêng bằng nhau khi và chỉ khi $D = T^2/4$. Nếu $T^2/4 - D < 0$ thì $D > 0$ và các trị riêng là $T/2 \pm ib$ với $b \ne 0$: một điểm tiêu nếu $T \ne 0$ và một tâm nếu $T = 0$, ổn định khi $T < 0$. Các trường hợp này phủ mọi $(T, D)$ với $D \ne 0$. Khẳng định cuối là @cor:dyn-trace-det; nó cũng suy ra từ các mô tả ở trên, vì các nghiệm dần tới $\mathbf{0}$ với các điểm nút và điểm tiêu ổn định, nhưng không như vậy với các điểm yên ngựa, các loại không ổn định hay các tâm.
:::

::: lean thm:lsys-classification
:::

@fig:lsys-trace-det vẽ sự phân loại. Đường thẳng $D = 0$ và parabol $D = T^2/4$ chia mặt phẳng thành các miền, và nửa trục $D$ dương mang các tâm.

::: figure fig:lsys-trace-det {fig=n4-lsys-trace-det width=1}
Mặt phẳng vết-định thức. Bên dưới trục $D = 0$ là các điểm yên ngựa. Bên trên trục, parabol $D = T^2/4$ (tô màu nhấn) tách các điểm nút (bên ngoài) khỏi các điểm tiêu (bên trong), và nửa trục $T = 0$, $D > 0$ mang các tâm. Nửa bên trái ổn định, nửa bên phải không ổn định. Mỗi miền có một chân dung nhỏ.
:::

Một điểm trong các miền mở của mặt phẳng vẫn ở trong miền của nó khi các phần tử của $A$ thay đổi một chút, vì $T$ và $D$ phụ thuộc liên tục vào các phần tử. Vậy các điểm yên ngựa, các điểm nút có trị riêng phân biệt và các điểm tiêu giữ nguyên loại của chúng dưới các thay đổi nhỏ. Một tâm thì không: một thay đổi nhỏ của $A$ làm $T \ne 0$, và các quỹ đạo đóng mở ra thành các đường xoắn ốc. Các điểm nút hình sao và điểm nút suy biến trên parabol cũng không. Chương 10 trở lại điểm này, vì nó quyết định khi nào một hệ phi tuyến gần một điểm cân bằng trông giống phần tuyến tính của nó.

## Các trường hợp suy biến

Nếu $D = 0$ thì $0$ là một trị riêng và hạt nhân của $A$ là một đường thẳng hoặc toàn bộ mặt phẳng gồm các điểm cân bằng. Nếu $A = 0$ thì mọi điểm đều là điểm cân bằng. Nếu $A \ne 0$ và $T \ne 0$, trị riêng kia là $T$ với một vectơ riêng $\mathbf{v}$, và các nghiệm là $\mathbf{x}(t) = \mathbf{p} + c e^{Tt}\mathbf{v}$ với $\mathbf{p}$ trong hạt nhân. Chúng chạy trên các đường thẳng song song về phía đường thẳng các điểm cân bằng nếu $T < 0$, và ra xa nó nếu $T > 0$. Nếu $A \ne 0$ và $T = D = 0$ thì $A^2 = 0$, các nghiệm là $\mathbf{x}_0 + tA\mathbf{x}_0$, và bức tranh là phép trượt của @fig:lsys-jordan-shear.

## Phân loại bằng chương trình

Sự phân loại chỉ gồm vài phép so sánh. Chương trình dưới đây trả về loại và cho biết mọi nghiệm có dần tới $\mathbf{0}$ hay không. Nó coi các giá trị nằm trong phạm vi sai số $\varepsilon$ của đường thẳng, parabol hay trục là nằm trên chúng. Vết và định thức tính được mang sai số làm tròn, và một phép thử bằng nhau chính xác hầu như sẽ không bao giờ báo một tâm.

::: algorithm alg:lsys-classify (Loại của một hệ phẳng)
1. $\Delta \gets T^2 - 4D$
2. nếu $|D| \le \varepsilon$: trả về suy biến
3. nếu $D < 0$: trả về điểm yên ngựa
4. nếu $|T| \le \varepsilon$: trả về tâm
5. nếu $|\Delta| \le \varepsilon$: trả về điểm nút suy biến hoặc điểm nút hình sao, ổn định nếu $T < 0$
6. nếu $\Delta > 0$: trả về điểm nút, ổn định nếu $T < 0$
7. trả về điểm tiêu, ổn định nếu $T < 0$
:::

```go file=examples/N4/linear/linear.go region=classify
disc := tr*tr - 4*det
switch {
case math.Abs(det) <= eps:
    return Degenerate, false
case det < 0:
    return Saddle, false
case math.Abs(tr) <= eps:
    return Center, false
case math.Abs(disc) <= eps:
    return DegenerateNode, tr < 0
case disc > 0:
    return Node, tr < 0
default:
    return Focus, tr < 0
}
```

::: pitfall pit:lsys-portrait-not-graph
Một chân dung pha không cho thấy thời gian. Hai nghiệm trên cùng một đường xoắn ốc có thể cách xa nhau về thời gian, và độ dài của một cung không nói gì về thời gian nghiệm cần để chạy hết cung đó. Để thấy thời gian, hãy vẽ các tọa độ theo $t$, như trong @fig:lsys-opening.
:::

::: check chk:lsys-planar
1. Phân loại $\mathbf{x}' = A\mathbf{x}$ với $A = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$ và với $A = \begin{bmatrix} -1 & 2 \\ -2 & -1 \end{bmatrix}$.
2. Với những $c \ge 0$ nào thì lò xo $y'' + cy' + y = 0$ là một điểm tiêu, một điểm nút hay một tâm?
3. Một điểm yên ngựa có các trị riêng $-1$ và $2$. Các quỹ đạo rời một lân cận của $\mathbf{0}$ dọc theo đường thẳng riêng nào?
:::

---
title: Hàm mũ giải hệ
source: content/N4-ordinary-differential-equations/02-linear-systems/02-lsys-exponential.md
source_hash: "1e46143e"
translator: agent
reviewed_by: ""
---

A1 đã định nghĩa hàm mũ của một ma trận vuông bằng chuỗi $e^A = \sum_{k \ge 0} A^k/k!$ (@def:matrix-exponential), và chứng minh trong @thm:linear-ode rằng $e^{tA}\mathbf{x}_0$ là nghiệm duy nhất của $\mathbf{x}' = A\mathbf{x}$ với $\mathbf{x}(0) = \mathbf{x}_0$. Chứng minh đó dùng sự hội tụ theo từng phần tử và đạo hàm của chuỗi lũy thừa. Mục này chứng minh lại bằng chuẩn. Chuẩn làm cho các ước lượng ngắn gọn, và cùng các ước lượng đó sẽ trở lại trong các Chương 4 và 5.

## Hội tụ theo chuẩn toán tử

Ta trang bị cho $\mathbb{R}^n$ chuẩn Euclid và cho các ma trận cỡ $n \times n$ chuẩn toán tử $\lVert A \rVert$ của @def:operator-norm. Theo @prop:rn-operator-norm-rules, $\lVert AB \rVert \le \lVert A \rVert \lVert B \rVert$, nên $\lVert A^k \rVert \le \lVert A \rVert^k$ với mỗi $k$. Khi đó
$$ \sum_{k = 0}^{\infty} \Big\lVert \frac{A^k}{k!} \Big\rVert \le \sum_{k = 0}^{\infty} \frac{\lVert A \rVert^k}{k!} = e^{\lVert A \rVert} , $$
nên chuỗi của $e^A$ hội tụ tuyệt đối. Không gian các ma trận cỡ $n \times n$ có số chiều hữu hạn, nên nó đầy đủ với mọi chuẩn, và theo @thm:nsp-absolute-series, chuỗi hội tụ, với
$$ \lVert e^A \rVert \le e^{\lVert A \rVert} . $$ {#eq:lsys-exp-bound}
Một dãy ma trận hội tụ theo chuẩn toán tử khi và chỉ khi nó hội tụ theo từng phần tử, nên đây chính là ma trận của A1.

::: lemma lem:lsys-exp-commute (Hàm mũ của một tổng)
Nếu $AB = BA$ thì $e^{A + B} = e^A e^B$.
:::

::: proof
Vì $A$ và $B$ giao hoán nên công thức nhị thức đúng: $(A + B)^k = \sum_{j = 0}^{k} \binom{k}{j} A^j B^{k - j}$. Do đó
$$ \frac{(A + B)^k}{k!} = \sum_{j = 0}^{k} \frac{A^j}{j!} \cdot \frac{B^{k - j}}{(k - j)!} , $$
và $\sum_k (A + B)^k/k!$ là tích Cauchy của hai chuỗi $\sum_j A^j/j!$ và $\sum_m B^m/m!$. Cả hai chuỗi đều hội tụ tuyệt đối. Chứng minh của @thm:cauchy-product vẫn đúng nguyên vẹn cho các chuỗi ma trận hội tụ tuyệt đối, với chuẩn thay cho giá trị tuyệt đối và $\lVert XY \rVert \le \lVert X \rVert \lVert Y \rVert$ thay cho $|xy| = |x||y|$. Vậy tích Cauchy hội tụ tới tích của hai tổng, $e^A e^B$.
:::

::: lean lem:lsys-exp-commute
:::

Với mọi $s$ và $t$, các ma trận $sA$ và $tA$ giao hoán, nên bổ đề cho
$$ e^{(s + t)A} = e^{sA} e^{tA}, \qquad e^{tA} e^{-tA} = e^{0} = I . $$ {#eq:lsys-group}
Vậy mỗi $e^{tA}$ khả nghịch, với nghịch đảo $e^{-tA}$. Họ $t \mapsto e^{tA}$ biến tổng các thời điểm thành tích các ma trận, như $e^{ta}$ làm với các số. @pit:dyn-exp-sum đã chỉ ra rằng bổ đề sai nếu không có $AB = BA$.

## Đạo hàm

::: proposition prop:lsys-exp-derivative (Đạo hàm của $e^{tA}$)
Với mỗi ma trận thực $A$ cỡ $n \times n$, hàm $t \mapsto e^{tA}$ khả vi trên $\mathbb{R}$, và
$$ \frac{d}{dt} e^{tA} = A e^{tA} = e^{tA} A . $$
:::

::: proof
Chuỗi của $e^{hA}$ cho
$$ \Big\lVert e^{hA} - I - hA \Big\rVert \le \sum_{k = 2}^{\infty} \frac{|h|^k \lVert A \rVert^k}{k!} \le \frac{(|h| \lVert A \rVert)^2}{2} e^{|h| \lVert A \rVert} , $$
vì $1/k! \le 1/(2 \cdot (k - 2)!)$ với $k \ge 2$. Chia cho $|h|$: thương $(e^{hA} - I)/h$ dần tới $A$ khi $h \to 0$. Theo @eq:lsys-group,
$$ \frac{e^{(t + h)A} - e^{tA}}{h} = e^{tA} \, \frac{e^{hA} - I}{h} = \frac{e^{hA} - I}{h} \, e^{tA} , $$
và các vế phải dần tới $e^{tA}A$ và $Ae^{tA}$. Phép nhân với ma trận cố định $e^{tA}$ là liên tục, nên các giới hạn tồn tại và bằng nhau.
:::

::: lean prop:lsys-exp-derivative
:::

## Sự tồn tại và tính duy nhất

::: theorem thm:lsys-exp-solution (Nghiệm của $\mathbf{x}' = A\mathbf{x}$)
Cho $A$ là một ma trận thực cỡ $n \times n$, $t_0 \in \mathbb{R}$ và $\mathbf{x}_0 \in \mathbb{R}^n$. Hàm
$$ \mathbf{x}(t) = e^{(t - t_0)A} \mathbf{x}_0 $$ {#eq:lsys-exp-solution}
giải $\mathbf{x}' = A\mathbf{x}$ trên $\mathbb{R}$ với $\mathbf{x}(t_0) = \mathbf{x}_0$. Trên mỗi khoảng $J$ chứa $t_0$, nó là nghiệm duy nhất có giá trị ban đầu này.
:::

::: proof
Theo @prop:lsys-exp-derivative và quy tắc dây chuyền, $\mathbf{x}'(t) = Ae^{(t - t_0)A}\mathbf{x}_0 = A\mathbf{x}(t)$, và $\mathbf{x}(t_0) = I\mathbf{x}_0 = \mathbf{x}_0$.

Cho $\mathbf{y}$ là một nghiệm trên $J$ với $\mathbf{y}(t_0) = \mathbf{x}_0$, và đặt $\mathbf{z}(t) = e^{-(t - t_0)A}\mathbf{y}(t)$. Quy tắc tích đúng cho một hàm ma trận nhân với một hàm vectơ, với các thừa số giữ nguyên thứ tự, vì mỗi phần tử là một tổng các tích của các hàm thực. Do đó
$$ \mathbf{z}'(t) = -Ae^{-(t - t_0)A}\mathbf{y}(t) + e^{-(t - t_0)A}A\mathbf{y}(t) = \mathbf{0} , $$
vì $A$ giao hoán với $e^{-(t - t_0)A}$. Mỗi phần tử của $\mathbf{z}$ có đạo hàm $0$ trên khoảng $J$, nên $\mathbf{z}$ là hằng, $\mathbf{z}(t) = \mathbf{z}(t_0) = \mathbf{x}_0$. Nhân với $e^{(t - t_0)A}$: $\mathbf{y}(t) = \mathbf{x}(t)$.
:::

::: lean thm:lsys-exp-solution
:::

Chứng minh không cần định lý Picard và Lindelöf, cũng không cần một hằng số Lipschitz, và nó cho nhiều hơn định lý đó: nghiệm tồn tại với mọi $t$. Một hệ phi tuyến có thể mất nghiệm trong thời gian hữu hạn, như $y' = y^2$, và Chương 3 nghiên cứu khi nào điều này xảy ra. Một hệ tuyến tính thì không thể: theo @eq:lsys-exp-bound, $\lVert \mathbf{x}(t) \rVert \le e^{|t - t_0| \lVert A \rVert} \lVert \mathbf{x}_0 \rVert$, nên một nghiệm tăng nhiều nhất theo hàm mũ.

::: corollary cor:lsys-solution-space (Không gian nghiệm)
Các nghiệm của $\mathbf{x}' = A\mathbf{x}$ trên $\mathbb{R}$ tạo thành một không gian vectơ có số chiều $n$. Với mỗi $t_0$, ánh xạ gửi một nghiệm $\mathbf{x}$ tới giá trị $\mathbf{x}(t_0)$ của nó là một đẳng cấu lên $\mathbb{R}^n$.
:::

::: proof
Ánh xạ này tuyến tính. Theo @thm:lsys-exp-solution, nó là toàn ánh, vì $e^{(t - t_0)A}\mathbf{x}_0$ có giá trị $\mathbf{x}_0$, và nó là đơn ánh, vì một nghiệm có giá trị $\mathbf{0}$ tại $t_0$ là nghiệm không.
:::

Các cột của $e^{tA}$ là các nghiệm với giá trị ban đầu $\mathbf{e}_1, \dots, \mathbf{e}_n$ tại $t = 0$. Chúng tạo thành một cơ sở của không gian nghiệm, và $e^{tA}$ là nghiệm của phương trình ma trận $X' = AX$ với $X(0) = I$. Mọi ma trận $X(t)$ khác có các cột là $n$ nghiệm độc lập đều bằng $X(t) = e^{tA}X(0)$, theo định lý áp dụng cho từng cột. Chương 5 gọi một ma trận như vậy là một ma trận cơ bản, và dùng nó cho các hệ hệ số biến thiên.

Theo @prop:jor-det-exp, $\det e^{tA} = e^{t \operatorname{tr} A}$. Ánh xạ $\mathbf{x}_0 \mapsto e^{tA}\mathbf{x}_0$ gửi các nghiệm tại thời điểm $0$ tới các nghiệm tại thời điểm $t$, và nó nhân mọi thể tích với $e^{t \operatorname{tr} A}$. Một hệ có vết $0$ bảo toàn thể tích. Chương 4 chứng minh điều tương tự cho các hệ phi tuyến, với độ phân kỳ của trường thay cho vết.

::: pitfall pit:lsys-variable-coefficients
Với một phương trình $x' = a(t)x$, nghiệm là $e^{\int_0^t a} x_0$. Với một hệ có ma trận biến thiên, công thức tương tự $e^{B(t)}\mathbf{x}_0$ với $B(t) = \int_0^t A(s) \, ds$ nói chung là sai. Lấy $A(t) = \begin{bmatrix} 1 & t \\ 0 & 0 \end{bmatrix}$ và $\mathbf{x}_0 = (0, 1)$. Hệ là $x_1' = x_1 + t x_2$, $x_2' = 0$, có nghiệm $x_2 = 1$ và $x_1 = e^t - 1 - t$. Ở đây $B(t) = \begin{bmatrix} t & t^2/2 \\ 0 & 0 \end{bmatrix}$ thỏa mãn $B^2 = tB$, nên $e^{B(t)} = I + \frac{e^t - 1}{t} B(t)$, và giá trị của nó tại $\mathbf{x}_0$ có thành phần thứ nhất $t(e^t - 1)/2$. Tại $t = 1$, hai thành phần thứ nhất là $0.718$ và $0.859$. Công thức sai vì $A(t)$ và $B(t)$ không giao hoán. Chương 5 xét các hệ số biến thiên.
:::

::: check chk:lsys-exponential
1. Tính $e^{tA}$ với $A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ từ chuỗi, và kiểm tra rằng $\frac{d}{dt}e^{tA} = Ae^{tA}$.
2. Chứng tỏ rằng $\lVert e^{tA}\mathbf{x}_0 \rVert \ge e^{-|t| \lVert A \rVert} \lVert \mathbf{x}_0 \rVert$. Một nghiệm khác không của $\mathbf{x}' = A\mathbf{x}$ có bao giờ đạt tới $\mathbf{0}$ không?
3. Nếu $\operatorname{tr} A = 0$ thì $\det e^{tA}$ bằng bao nhiêu?
:::

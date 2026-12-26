---
title: Hệ phương trình vi phân
source: content/A1-linear-algebra/09-markov-graphs-odes/04-linear-odes.md
source_hash: "e2a280da"
translator: agent
reviewed_by: ""
---

Một xích Markov chuyển động theo từng bước. Nhiều quá trình chuyển động liên tục: lượng của hai chất hóa học biến đổi qua lại thành nhau, vị trí và tốc độ của các vật nặng gắn trên lò xo, số lượng thú săn mồi và con mồi gần một trạng thái cân bằng. Các định luật của chúng cho tốc độ thay đổi của các đại lượng, và với những thay đổi nhỏ, các tốc độ này tuyến tính theo các đại lượng. Điều này dẫn tới một hệ phương trình vi phân $\mathbf{x}' = A\mathbf{x}$. Mục này giải hệ đó bằng các vectơ riêng của $A$, như @sec:recurrences đã giải $\mathbf{u}_{k+1} = A\mathbf{u}_k$.

Mục này và mục sau dùng một ít giải tích. Nếu bạn chưa học đạo hàm, bạn có thể đọc các phát biểu và các hình vẽ, rồi quay lại các chứng minh sau. Ta dùng các sự kiện sau về đạo hàm $f'$ của một hàm số $f$ theo biến thực $t$:

- đạo hàm là tuyến tính: $(af + bg)' = af' + bg'$ với các số $a, b$;
- quy tắc đạo hàm của tích $(fg)' = f'g + fg'$;
- $(e^{at})' = ae^{at}$, $(\cos bt)' = -b\sin bt$ và $(\sin bt)' = b\cos bt$;
- một hàm số có $f' = 0$ tại mọi điểm của một khoảng thì là hằng số trên khoảng đó.

## Một phương trình

Phương trình $x' = ax$ nói rằng $x$ tăng với tốc độ tỉ lệ với độ lớn của nó, như tiền gửi với lãi suất cố định, hay một quần thể không bị giới hạn. Hàm số $x(t) = ce^{at}$ là nghiệm với mọi số $c$, theo sự kiện thứ ba. Không có nghiệm nào khác.

::: proposition prop:dyn-scalar (Phương trình $x' = ax$)
Cho $a$ và $x_0$ là các số thực. Hàm số duy nhất $x$ trên $\mathbb{R}$ thỏa $x' = ax$ và $x(0) = x_0$ là $x(t) = x_0e^{at}$.
:::

::: proof
Hàm số $x_0e^{at}$ là một nghiệm. Cho $x$ là một nghiệm bất kỳ, và đặt $y(t) = e^{-at}x(t)$. Theo quy tắc đạo hàm của tích, $y' = -ae^{-at}x + e^{-at}x' = -ae^{-at}x + e^{-at}ax = 0$. Vậy $y$ là hằng số, và $y(t) = y(0) = x_0$. Khi đó $x(t) = e^{at}y(t) = x_0e^{at}$.
:::

::: lean prop:dyn-scalar
:::

Với $a > 0$, nghiệm tăng; với $a < 0$, nó giảm dần về 0; và với $a = 0$, nó là hằng số. Dấu của $a$ quyết định dáng điệu về lâu dài. Với một hệ, các trị riêng của $A$ đóng vai trò của $a$.

## Hệ phương trình

Một hàm vectơ $\mathbf{x}(t) = (x_1(t), \dots, x_n(t))$ có đạo hàm $\mathbf{x}'(t) = (x_1'(t), \dots, x_n'(t))$, lấy theo từng thành phần. Với một ma trận hằng $A$, thành phần thứ $i$ của $A\mathbf{x}$ là $\sum_j a_{ij}x_j$, và đạo hàm của nó là $\sum_j a_{ij}x_j'$, nên $(A\mathbf{x})' = A\mathbf{x}'$. Một [hệ phương trình vi phân tuyến tính]{.idx} hệ số hằng là
$$ \mathbf{x}' = A\mathbf{x}, \qquad \mathbf{x}(0) = \mathbf{x}_0 , $$ {#eq:dyn-system}
với một ma trận thực $A$ cỡ $n \times n$ và một giá trị ban đầu $\mathbf{x}_0$. Một nghiệm là một hàm vectơ thỏa cả hai phương trình với mọi $t$.

Nếu $\mathbf{x}$ và $\mathbf{y}$ là nghiệm của $\mathbf{x}' = A\mathbf{x}$ thì $a\mathbf{x} + b\mathbf{y}$ cũng vậy, vì $(a\mathbf{x} + b\mathbf{y})' = aA\mathbf{x} + bA\mathbf{y} = A(a\mathbf{x} + b\mathbf{y})$. Vậy các nghiệm lập thành một không gian con của không gian vectơ các hàm vectơ. Những nghiệm đơn giản nhất đến từ các vectơ riêng.

::: proposition prop:dyn-eigen-solution (Nghiệm từ vectơ riêng)
Nếu $A\mathbf{v} = \lambda\mathbf{v}$ thì $\mathbf{x}(t) = e^{\lambda t}\mathbf{v}$ là nghiệm của $\mathbf{x}' = A\mathbf{x}$ với $\mathbf{x}(0) = \mathbf{v}$.
:::

::: proof
Mỗi thành phần của $\mathbf{x}$ là $v_ie^{\lambda t}$, có đạo hàm $\lambda v_ie^{\lambda t}$. Vậy $\mathbf{x}'(t) = \lambda e^{\lambda t}\mathbf{v} = e^{\lambda t}A\mathbf{v} = A\mathbf{x}(t)$.
:::

::: lean prop:dyn-eigen-solution
:::

Nghiệm $e^{\lambda t}\mathbf{v}$ nằm trên đường thẳng chứa $\mathbf{v}$, và đi ra xa khi $\lambda > 0$ hoặc đi vào khi $\lambda < 0$. Đây là nghiệm thẳng trong @fig:dynamics-opening. Với một cơ sở gồm các vectơ riêng, ta có thể tổ hợp các nghiệm như vậy để khớp với mọi giá trị ban đầu.

::: proposition prop:dyn-diagonalizable (Giải $\mathbf{x}' = A\mathbf{x}$ bằng vectơ riêng)
Giả sử $A$ có một cơ sở gồm các vectơ riêng $\mathbf{v}_1, \dots, \mathbf{v}_n$ với các trị riêng $\lambda_1, \dots, \lambda_n$, và viết $\mathbf{x}_0 = c_1\mathbf{v}_1 + \dots + c_n\mathbf{v}_n$. Khi đó nghiệm duy nhất của @eq:dyn-system là
$$ \mathbf{x}(t) = c_1e^{\lambda_1 t}\mathbf{v}_1 + c_2e^{\lambda_2 t}\mathbf{v}_2 + \dots + c_ne^{\lambda_n t}\mathbf{v}_n . $$ {#eq:dyn-solution}
:::

::: proof
Theo @prop:dyn-eigen-solution và tính tuyến tính, @eq:dyn-solution là một nghiệm, và tại $t = 0$ nó bằng $\sum c_i\mathbf{v}_i = \mathbf{x}_0$. Để chứng minh tính duy nhất, đặt $P = [\mathbf{v}_1 \cdots \mathbf{v}_n]$ và $D = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$, khi đó $A = PDP^{-1}$. Cho $\mathbf{x}$ là một nghiệm bất kỳ và đặt $\mathbf{y} = P^{-1}\mathbf{x}$. Khi đó $\mathbf{y}' = P^{-1}\mathbf{x}' = P^{-1}PDP^{-1}\mathbf{x} = D\mathbf{y}$. Hệ này nói rằng $y_i' = \lambda_iy_i$ với từng $i$ riêng rẽ, và $y_i(0) = c_i$, vì $\mathbf{y}(0) = P^{-1}\mathbf{x}_0 = (c_1, \dots, c_n)$. Theo @prop:dyn-scalar, $y_i(t) = c_ie^{\lambda_i t}$. Vậy $\mathbf{x} = P\mathbf{y}$ chính là @eq:dyn-solution.
:::

::: lean prop:dyn-diagonalizable
:::

Phép đổi biến $\mathbf{y} = P^{-1}\mathbf{x}$ một lần nữa là ý tưởng của @sec:diagonalization: trong cơ sở gồm các vectơ riêng, hệ tách thành $n$ phương trình riêng rẽ, mỗi phương trình cho một tọa độ. Hãy so sánh @eq:dyn-solution với @eq:eig-recurrence: các lũy thừa $\lambda^k$ của một phép lặp trở thành các hàm mũ $e^{\lambda t}$ của một dòng liên tục.

::: example ex:dyn-saddle (Một điểm yên ngựa)
Cho $A = \begin{bmatrix} 1 & 1 \\ 4 & 1 \end{bmatrix}$, ma trận của @fig:dynamics-opening. Vết của nó là 2 và định thức là $-3$, nên các trị riêng là 3 và $-1$, với các vectơ riêng $(1, 2)$ và $(1, -2)$. Với $\mathbf{x}_0 = (1, 0) = \tfrac12(1, 2) + \tfrac12(1, -2)$,
$$ \mathbf{x}(t) = \frac{e^{3t}}{2}\begin{bmatrix} 1 \\ 2 \end{bmatrix} + \frac{e^{-t}}{2}\begin{bmatrix} 1 \\ -2 \end{bmatrix} = \begin{bmatrix} (e^{3t} + e^{-t})/2 \\ e^{3t} - e^{-t} \end{bmatrix} . $$
Kiểm tra: $x_1' = (3e^{3t} - e^{-t})/2$, và $x_1 + x_2 = (3e^{3t} - e^{-t})/2$. Với $t$ lớn, số hạng thứ nhất áp đảo, và $\mathbf{x}(t)$ chạy ra xa dọc theo đường thẳng chứa $(1, 2)$. Với $t$ âm và có giá trị tuyệt đối lớn, số hạng thứ hai áp đảo, và nghiệm đi vào dọc theo đường thẳng chứa $(1, -2)$.
:::

Một phương trình vi phân cấp hai trở thành một hệ. Phương trình $y'' + 3y' + 2y = 0$ của một lò xo có giảm chấn là hệ $\mathbf{x}' = A\mathbf{x}$ với $\mathbf{x} = (y, y')$ và $A = \begin{bmatrix} 0 & 1 \\ -2 & -3 \end{bmatrix}$, vì $(y)' = y'$ và $(y')' = -2y - 3y'$. Các trị riêng là nghiệm của $\lambda^2 + 3\lambda + 2$, tức là $-1$ và $-2$, và do đó $y(t) = c_1e^{-t} + c_2e^{-2t}$.

## Trị riêng phức

Một ma trận thực có trị riêng phức thì không có vectơ riêng thực, và @eq:dyn-solution sẽ phải dùng số phức. Với ma trận $2 \times 2$, ta có thể ở lại với số thực. Theo @prop:eig-real-form, một ma trận thực $2 \times 2$ có các trị riêng $a \pm bi$, $b \ne 0$, có dạng $A = PCP^{-1}$ với
$$ C = \begin{bmatrix} a & -b \\ b & a \end{bmatrix} . $$
Đặt $\mathbf{y} = P^{-1}\mathbf{x}$ như trước, khi đó $\mathbf{y}' = C\mathbf{y}$.

::: proposition prop:dyn-rotation (Hệ quay-co giãn)
Cho $C = \begin{bmatrix} a & -b \\ b & a \end{bmatrix}$. Hàm số
$$ \mathbf{y}(t) = e^{at}\begin{bmatrix} \cos bt & -\sin bt \\ \sin bt & \cos bt \end{bmatrix}\mathbf{y}_0 $$
là nghiệm của $\mathbf{y}' = C\mathbf{y}$ với $\mathbf{y}(0) = \mathbf{y}_0$.
:::

::: proof
Ký hiệu $R(t)$ là ma trận quay, và đặt $J = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$, khi đó $C = aI + bJ$. Đạo hàm của $R(t)$, lấy theo từng phần tử, là $b\begin{bmatrix} -\sin bt & -\cos bt \\ \cos bt & -\sin bt \end{bmatrix} = bJR(t)$. Theo quy tắc đạo hàm của tích, $\mathbf{y}' = ae^{at}R(t)\mathbf{y}_0 + e^{at}bJR(t)\mathbf{y}_0 = (aI + bJ)\mathbf{y}$.
:::

::: lean prop:dyn-rotation
:::

Nghiệm quay với tốc độ góc $b$ và độ dài của nó thay đổi theo hệ số $e^{at}$. @sec:matrix-exponential chỉ ra rằng đây là nghiệm duy nhất. Trong tọa độ $\mathbf{x} = P\mathbf{y}$, các đường tròn của $\mathbf{y}$ trở thành elip, và các đường cong của $\mathbf{x}$ là elip hoặc đường xoắn ốc.

## Chân dung pha

Một [chân dung pha]{.idx} của một hệ $2 \times 2$ vẽ nhiều nghiệm $\mathbf{x}(t)$ dưới dạng các đường cong trong mặt phẳng, với các mũi tên theo chiều $t$ tăng. Các đường cong không bao giờ cắt nhau, vì mỗi điểm là điểm xuất phát của đúng một nghiệm. Các trị riêng quyết định loại chân dung pha, và @fig:phase-gallery cho thấy bốn loại chính.

1. Một [điểm yên ngựa]{.idx} có các trị riêng thực $\lambda_1 < 0 < \lambda_2$. Các nghiệm đi vào dọc theo đường thẳng riêng của $\lambda_1$ và đi ra dọc theo đường thẳng riêng của $\lambda_2$, như trong @ex:dyn-saddle. Chỉ những nghiệm trên đường thẳng riêng thứ nhất mới tới được $\mathbf{0}$.
2. Một [nút]{.idx} có các trị riêng thực cùng dấu. Nếu cả hai đều âm, mỗi nghiệm tiến về $\mathbf{0}$, và gần $\mathbf{0}$ nó chạy dọc theo đường thẳng riêng của trị riêng có độ lớn nhỏ hơn, tức là trị riêng chậm hơn. Nếu cả hai đều dương, các nghiệm chạy ra xa $\mathbf{0}$.
3. Một [tiêu điểm]{.idx} có các trị riêng $a \pm bi$ với $a \ne 0$ và $b \ne 0$. Các nghiệm xoắn quanh $\mathbf{0}$, đi vào nếu $a < 0$ và đi ra nếu $a > 0$.
4. Một [tâm]{.idx} có các trị riêng $\pm bi$ với $b \ne 0$. Các nghiệm là những elip khép kín, và mỗi nghiệm trở về điểm xuất phát của nó sau thời gian $2\pi/b$.

::: figure fig:phase-gallery {fig=a1-phase-gallery width=1}
Bốn loại chân dung pha, với các đường thẳng riêng tô màu nhấn. (a) Một điểm yên ngựa, $\begin{bmatrix} 1 & 1 \\ 4 & 1 \end{bmatrix}$ với các trị riêng 3 và $-1$. (b) Một nút, $\begin{bmatrix} -2 & 1 \\ 1 & -2 \end{bmatrix}$ với $-1$ và $-3$; các nghiệm đi tới dọc theo đường thẳng riêng chậm của $-1$. (c) Một tiêu điểm, $\begin{bmatrix} -1 & -4 \\ 1 & -1 \end{bmatrix}$ với $-1 \pm 2i$. (d) Một tâm, $\begin{bmatrix} 0 & 1 \\ -4 & 0 \end{bmatrix}$ với $\pm 2i$.
:::

Để phác họa chân dung pha bằng tay, hãy tìm các trị riêng từ vết và định thức. Với trị riêng thực, vẽ các đường thẳng riêng với mũi tên hướng ra cho trị riêng dương và hướng vào cho trị riêng âm. Sau đó lấp đầy mặt phẳng bằng các đường cong đi theo đường thẳng riêng nhanh hơn khi ở xa và theo đường thẳng riêng chậm hơn khi ở gần $\mathbf{0}$. Với trị riêng phức, hãy tìm chiều quay từ một mũi tên: tại $\mathbf{x} = (1, 0)$, vận tốc là cột thứ nhất của $A$. Với tiêu điểm trong @fig:phase-gallery, vận tốc đó là $(-1, 1)$, hướng lên trên, nên chiều quay ngược chiều kim đồng hồ.

::: example ex:dyn-not-linear (Không phải hệ tuyến tính)
Phương trình $x' = x^2$ không tuyến tính: hai lần một nghiệm không phải là nghiệm. Nghiệm của nó với $x(0) = 1$ là $x(t) = 1/(1 - t)$, nghiệm này tiến ra vô cùng tại $t = 1$. Không nghiệm nào của một hệ tuyến tính làm như vậy: theo @eq:dyn-solution, mỗi nghiệm được xác định với mọi $t$. Hệ $\mathbf{x}' = A\mathbf{x} + \mathbf{b}$ với một vectơ hằng $\mathbf{b} \ne \mathbf{0}$ cũng không tuyến tính, nhưng nó trở thành tuyến tính theo $\mathbf{x} - \mathbf{x}^*$, trong đó $A\mathbf{x}^* = -\mathbf{b}$, nếu $A$ khả nghịch.
:::

::: pitfall pit:dyn-signs (Dấu, không phải độ lớn)
Với $\mathbf{x}' = A\mathbf{x}$, chính dấu của một trị riêng, chứ không phải độ lớn của nó, quyết định nghiệm tăng hay giảm: $e^{-0.1t}$ giảm còn $e^{0.1t}$ tăng. Với $\mathbf{u}_{k+1} = A\mathbf{u}_k$, chính độ lớn quyết định: $0.9^k$ giảm còn $(-1.1)^k$ tăng. Đừng lẫn lộn hai quy tắc này.
:::

::: check chk:dyn-odes
1. Giải $\mathbf{x}' = \begin{bmatrix} 2 & 0 \\ 0 & -1 \end{bmatrix}\mathbf{x}$ với $\mathbf{x}(0) = (3, 4)$.
2. Ma trận $A$ có các trị riêng $-2$ và $-5$. Hệ $\mathbf{x}' = A\mathbf{x}$ có loại chân dung pha nào, và các nghiệm đi tới $\mathbf{0}$ dọc theo đường thẳng riêng nào?
3. Viết $y'' + y = 0$ dưới dạng một hệ $\mathbf{x}' = A\mathbf{x}$. Chân dung pha thuộc loại nào?
:::

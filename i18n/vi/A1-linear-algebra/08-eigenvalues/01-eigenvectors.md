---
title: Những phương không quay
source: content/A1-linear-algebra/08-eigenvalues/01-eigenvectors.md
source_hash: "3238c0cb"
translator: agent
reviewed_by: ""
---

Lấy ma trận $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$ của hình mở đầu và nhân nó với vài vectơ:
$$ A\begin{bmatrix} 1 \\ 0 \end{bmatrix} = \begin{bmatrix} 4 \\ 2 \end{bmatrix}, \quad A\begin{bmatrix} 0 \\ 1 \end{bmatrix} = \begin{bmatrix} 1 \\ 3 \end{bmatrix}, \quad A\begin{bmatrix} 1 \\ 1 \end{bmatrix} = \begin{bmatrix} 5 \\ 5 \end{bmatrix}, \quad A\begin{bmatrix} 1 \\ -2 \end{bmatrix} = \begin{bmatrix} 2 \\ -4 \end{bmatrix} . $$
Hai ảnh đầu chỉ theo phương mới. Hai ảnh sau là bội của chính các vectơ ban đầu: $A(1, 1) = 5(1, 1)$ và $A(1, -2) = 2(1, -2)$. @fig:av-circle thử mọi phương cùng một lúc. Tại mỗi điểm $\mathbf{v}$ của đường tròn đơn vị, hình vẽ vectơ $A\mathbf{v}$, thu ngắn lại để hình dễ đọc. Ở hầu hết các điểm, mũi tên nghiêng ra khỏi bán kính. Ở bốn điểm, nó nằm trên bán kính: đó là các phương của $(1, 1)$ và $(1, -2)$ cùng các vectơ đối của chúng.

::: figure fig:av-circle {fig=a1-av-circle width=0.6}
Tại 24 điểm $\mathbf{v}$ của đường tròn đơn vị, cách nhau $15^\circ$, và tại hai điểm trên đường thẳng qua $(1, -2)$, một mũi tên chỉ phương của $A\mathbf{v}$ với $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$, dài bằng một phần năm độ dài thật. Hầu hết các mũi tên nghiêng ra khỏi bán kính. Trên hai đường thẳng tô màu nhấn, qua $(1, 1)$ và $(1, -2)$, mũi tên nằm trên bán kính: ở đó $A\mathbf{v}$ là một bội của $\mathbf{v}$.
:::

## Vectơ riêng và trị riêng

::: definition def:eigenvector (Vectơ riêng)
Cho $A$ là ma trận cỡ $n \times n$. Một vectơ $\mathbf{v}$ thuộc $\mathbb{R}^n$ là một **vectơ riêng** của $A$ nếu $\mathbf{v} \neq \mathbf{0}$ và có một số $\lambda$ sao cho
$$ A\mathbf{v} = \lambda \mathbf{v} . $$ {#eq:eig-equation}
:::

::: lean def:eigenvector
:::

::: definition def:eigenvalue (Trị riêng)
Cho $A$ là ma trận cỡ $n \times n$. Một số $\lambda$ là một **trị riêng** của $A$ nếu có một vectơ $\mathbf{v} \neq \mathbf{0}$ sao cho $A\mathbf{v} = \lambda\mathbf{v}$. Mỗi vectơ $\mathbf{v}$ như vậy là một vectơ riêng của $A$ ứng với trị riêng $\lambda$, và cặp $\lambda$, $\mathbf{v}$ là một [cặp riêng]{.idx}.
:::

::: lean def:eigenvalue
:::

Chữ “eigen” trong tiếng Đức nghĩa là “của riêng mình”: một vectơ riêng là một vectơ giữ nguyên đường thẳng của riêng nó, và trị riêng của nó là hệ số kéo giãn dọc theo đường thẳng đó. Một trị riêng âm làm vectơ quay ngược lại trên đường thẳng của nó, còn trị riêng 0 đưa vectơ về $\mathbf{0}$. Với ma trận $A$ ở trên, $5$ và $2$ là các trị riêng, với các vectơ riêng $(1, 1)$ và $(1, -2)$.

Mọi bội khác không của một vectơ riêng cũng là vectơ riêng. Nếu $A\mathbf{v} = \lambda\mathbf{v}$ thì $A(c\mathbf{v}) = cA\mathbf{v} = \lambda (c\mathbf{v})$ với mọi số $c$, với cùng $\lambda$. Vì vậy ta nói về vectơ riêng sai khác một hệ số khác không, và ta chọn một bội có các thành phần là số nguyên nhỏ.

::: example ex:eig-diagonal (Ma trận đường chéo và ma trận tam giác)
Với ma trận đường chéo $D$ có các phần tử trên đường chéo là $d_1, \dots, d_n$, vectơ cơ sở chính tắc $\mathbf{e}_i$ thỏa mãn $D\mathbf{e}_i = d_i\mathbf{e}_i$. Vậy mỗi $d_i$ là một trị riêng, với vectơ riêng $\mathbf{e}_i$. Với ma trận đơn vị, mọi vectơ khác không là vectơ riêng ứng với $\lambda = 1$; với ma trận không, mọi vectơ khác không là vectơ riêng ứng với $\lambda = 0$.

Một ma trận tam giác trên như $T = \begin{bmatrix} 2 & 5 \\ 0 & 3 \end{bmatrix}$ có $T\mathbf{e}_1 = 2\mathbf{e}_1$, nên 2 là một trị riêng. Vectơ riêng thứ hai của nó không phải là $\mathbf{e}_2$: $T\mathbf{e}_2 = (5, 3)$. Thử $\mathbf{v} = (a, 1)$. Khi đó $T\mathbf{v} = (2a + 5, 3)$, và vectơ này bằng $3\mathbf{v} = (3a, 3)$ khi $2a + 5 = 3a$, tức là $a = 5$. Vậy $(5, 1)$ là một vectơ riêng ứng với $\lambda = 3$. @sec:characteristic-polynomial chỉ ra rằng các trị riêng của một ma trận tam giác luôn là các phần tử trên đường chéo của nó.
:::

## Vectơ riêng từ hình vẽ

Với một ma trận làm một việc mà ta nhìn thấy được, ta tìm các vectơ riêng của nó mà không cần tính toán. @fig:eigen-gallery vẽ bốn ánh xạ của mặt phẳng.

::: example ex:eig-gallery (Bốn ánh xạ của mặt phẳng)
1. Phép chiếu lên đường thẳng $L$ qua $\mathbf{u} = (2, 1)$ là $P = \tfrac15 \begin{bmatrix} 4 & 2 \\ 2 & 1 \end{bmatrix}$. Nó giữ nguyên mọi vectơ của $L$, nên $P\mathbf{u} = \mathbf{u}$: trị riêng là 1. Nó đưa mọi vectơ của đường thẳng vuông góc về $\mathbf{0}$, nên $P(-1, 2) = \mathbf{0}$: trị riêng là 0.
2. Phép đối xứng qua cùng đường thẳng $L$ là $R = 2P - I = \tfrac15 \begin{bmatrix} 3 & 4 \\ 4 & -3 \end{bmatrix}$. Nó giữ nguyên $\mathbf{u}$, nên 1 là một trị riêng, và nó làm $(-1, 2)$ quay ngược lại: $R(-1, 2) = (1, -2)$, nên $-1$ là một trị riêng.
3. Phép trượt $S = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ dịch mỗi đường thẳng nằm ngang một đoạn bằng độ cao của nó: $S(x, y) = (x + y, y)$. Trục $x$ nằm yên, nên $\mathbf{e}_1$ là một vectơ riêng ứng với $\lambda = 1$. Mọi vectơ có $y \neq 0$ dịch sang ngang và rời khỏi đường thẳng của nó. Vậy phép trượt chỉ có một đường thẳng vectơ riêng, không phải hai.
4. Phép quay một góc $90^\circ$ là $Q = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$. Nó đưa mọi vectơ khác không ra khỏi đường thẳng của nó, nên nó không có vectơ riêng thực và không có trị riêng thực. @sec:complex-eigenvalues tìm các trị riêng của nó trong tập số phức.
:::

::: figure fig:eigen-gallery {fig=a1-eigen-gallery width=1}
Các vectơ riêng của bốn ánh xạ, tô màu nhấn, cùng vài vectơ $\mathbf{x}$ khác và ảnh của chúng màu xám. (a) Một phép chiếu lên đường thẳng $L$: trị riêng 1 dọc theo $L$ và 0 theo phương vuông góc. (b) Phép đối xứng qua $L$: các trị riêng 1 và $-1$. (c) Một phép trượt: một đường thẳng vectơ riêng, ứng với trị riêng 1. (d) Một phép quay góc $90^\circ$: không có vectơ riêng thực.
:::

Để kiểm tra một vectơ có phải là vectơ riêng hay không, ta tính một tích. Để kiểm tra một số có phải là trị riêng hay không, ta giải một hệ.

::: example ex:eig-test (Kiểm tra một vectơ và một số)
$(1, 2)$ có là vectơ riêng của $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$ không? Tích là $A(1, 2) = (6, 8)$, không phải là một bội của $(1, 2)$, vì $6/1 \neq 8/2$. Vậy câu trả lời là không.

$3$ có là trị riêng của $A$ không? Ta cần một nghiệm khác không của $A\mathbf{v} = 3\mathbf{v}$, tức là của $(A - 3I)\mathbf{v} = \mathbf{0}$ với $A - 3I = \begin{bmatrix} 1 & 1 \\ 2 & 0 \end{bmatrix}$. Phép khử cho hai phần tử trụ, nên nghiệm duy nhất là $\mathbf{v} = \mathbf{0}$, và 3 không phải là trị riêng. Với $\lambda = 5$, ma trận $A - 5I = \begin{bmatrix} -1 & 1 \\ 2 & -2 \end{bmatrix}$ có một phần tử trụ, và nghiệm đặc biệt $(1, 1)$ chính là vectơ riêng ta đã biết.
:::

Cách kiểm tra thứ hai là ý tưởng của mục sau: $\lambda$ là một trị riêng khi và chỉ khi $A - \lambda I$ có không gian null khác không.

## Các tính chất đầu tiên

::: proposition prop:eig-zero-singular (Trị riêng 0)
Một ma trận vuông $A$ có trị riêng 0 khi và chỉ khi $A$ không khả nghịch.
:::

::: proof
Số 0 là một trị riêng khi và chỉ khi $A\mathbf{v} = 0\mathbf{v} = \mathbf{0}$ có một nghiệm $\mathbf{v} \neq \mathbf{0}$. Theo @thm:invertible-elementary, điều này xảy ra khi và chỉ khi $A$ không khả nghịch.
:::

::: lean prop:eig-zero-singular
:::

Vậy mệnh đề “0 không phải là trị riêng của $A$” được thêm vào danh sách các mệnh đề nói rằng $A$ khả nghịch.

::: proposition prop:eig-powers (Lũy thừa, nghịch đảo và phép dịch)
Cho $A\mathbf{v} = \lambda\mathbf{v}$ với $\mathbf{v} \neq \mathbf{0}$, và cho $c$ là một số. Khi đó:

1. $A^k\mathbf{v} = \lambda^k\mathbf{v}$ với mọi $k \ge 1$;
2. $(A + cI)\mathbf{v} = (\lambda + c)\mathbf{v}$;
3. nếu $A$ khả nghịch thì $\lambda \neq 0$ và $A^{-1}\mathbf{v} = \lambda^{-1}\mathbf{v}$.

Vậy $\mathbf{v}$ là vectơ riêng của $A^k$, của $A + cI$ và của $A^{-1}$, ứng với các trị riêng $\lambda^k$, $\lambda + c$ và $1/\lambda$.
:::

::: proof
1. Quy nạp theo $k$. Trường hợp $k = 1$ là giả thiết. Nếu $A^k\mathbf{v} = \lambda^k\mathbf{v}$ thì $A^{k+1}\mathbf{v} = A(\lambda^k\mathbf{v}) = \lambda^k A\mathbf{v} = \lambda^{k+1}\mathbf{v}$.
2. $(A + cI)\mathbf{v} = A\mathbf{v} + c\mathbf{v} = (\lambda + c)\mathbf{v}$.
3. Theo @prop:eig-zero-singular, $\lambda \neq 0$. Nhân bên trái hai vế của $A\mathbf{v} = \lambda\mathbf{v}$ với $A^{-1}$, ta được $\mathbf{v} = \lambda A^{-1}\mathbf{v}$, rồi chia cho $\lambda$.
:::

::: lean prop:eig-powers
:::

Phần 1 là lý do vectơ riêng quan trọng đối với các quá trình lặp lại một bước. Trên một vectơ riêng, một trăm bước của $A$ chỉ là một phép nhân với số $\lambda^{100}$.

::: remark rem:eig-other-spaces (Vectơ riêng của ánh xạ tuyến tính)
Định nghĩa có nghĩa với mọi ánh xạ tuyến tính $T \colon V \to V$ trên một không gian vectơ bất kỳ: một vectơ $\mathbf{v} \neq \mathbf{0}$ với $T(\mathbf{v}) = \lambda\mathbf{v}$ là một vectơ riêng của $T$. Nếu bạn đã biết đạo hàm, lấy $V$ là không gian các hàm số trên $\mathbb{R}$ có đạo hàm mọi cấp, và $T(f) = f'$. Hàm $f(t) = e^{ct}$ có $f' = cf$, nên nó là một vectơ riêng của phép lấy đạo hàm ứng với trị riêng $c$. Chương 9 xây dựng nghiệm của các phương trình vi phân từ sự kiện này.
:::

::: pitfall pit:eig-zero-vector
Vectơ không không bao giờ là vectơ riêng, mặc dù $A\mathbf{0} = \lambda\mathbf{0}$ đúng với mọi $\lambda$. Nếu cho phép nó, mọi số đều sẽ là trị riêng. Ngược lại, trị riêng 0 thì được phép: nó có nghĩa là một vectơ khác không nào đó biến thành $\mathbf{0}$.
:::

::: pitfall pit:eig-row-operations
Các phép biến đổi hàng làm thay đổi trị riêng. Phép khử đưa $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$ về $U = \begin{bmatrix} 4 & 1 \\ 0 & 5/2 \end{bmatrix}$, có các trị riêng 4 và $\tfrac52$, chứ không phải 5 và 2. Phép khử giữ nguyên nghiệm của $A\mathbf{x} = \mathbf{b}$, nhưng phương trình $A\mathbf{v} = \lambda\mathbf{v}$ có $\mathbf{v}$ ở cả hai vế, và một phép biến đổi hàng chỉ thực hiện trên ma trận $A$ sẽ phá vỡ nó. Hãy dùng phép khử cho $A - \lambda I$, không bao giờ cho $A$.
:::

::: check chk:eig-eigenvectors
1. $(1, -1)$ có là vectơ riêng của $\begin{bmatrix} 3 & 1 \\ 1 & 3 \end{bmatrix}$ không? Nếu có, ứng với trị riêng nào?
2. Một ma trận $A$ có $A\mathbf{v} = 3\mathbf{v}$. Tìm $A^4\mathbf{v}$ và $(A - 5I)\mathbf{v}$.
3. Không tính toán, hãy cho biết các trị riêng và vectơ riêng của phép đối xứng qua trục $x$.
:::

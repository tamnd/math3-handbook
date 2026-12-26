---
title: Không gian riêng
source: content/A1-linear-algebra/08-eigenvalues/03-eigenspaces.md
source_hash: "11e5d8da"
translator: agent
reviewed_by: ""
---

Xét ma trận
$$ B = \begin{bmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix} . $$
Tổng các phần tử của mỗi hàng bằng 4, nên $B(1, 1, 1) = (4, 4, 4)$, và $(1, 1, 1)$ là một vectơ riêng ứng với trị riêng 4. Bây giờ lấy một vectơ bất kỳ $\mathbf{x} = (x, y, z)$ với $x + y + z = 0$. Hàng 1 của $B\mathbf{x}$ là $2x + y + z = x + (x + y + z) = x$, và tương tự, hàng 2 và hàng 3 cho $y$ và $z$. Vậy $B\mathbf{x} = \mathbf{x}$ với mọi vectơ trong mặt phẳng $x + y + z = 0$. Trị riêng 1 có cả một mặt phẳng vectơ riêng, còn trị riêng 4 có một đường thẳng. Mục này đặt tên cho các tập hợp đó và chỉ ra chúng ghép với nhau như thế nào.

## Định nghĩa

Với một trị riêng $\lambda$ cố định, các vectơ riêng là các nghiệm khác không của $(A - \lambda I)\mathbf{v} = \mathbf{0}$. Các nghiệm của một hệ thuần nhất lập thành [[null-space|không gian null]], đó là một [[subspace]]. Vectơ không thuộc không gian này, mặc dù nó không phải là vectơ riêng.

::: definition def:eigenspace (Không gian riêng)
Cho $\lambda$ là một trị riêng của ma trận $A$ cỡ $n \times n$. **Không gian riêng** của $A$ ứng với $\lambda$ là
$$ E_\lambda(A) = N(A - \lambda I) = \{ \mathbf{v} \in \mathbb{R}^n : A\mathbf{v} = \lambda\mathbf{v} \} . $$ {#eq:eig-eigenspace}
Đó là tập các vectơ riêng ứng với $\lambda$ cùng với $\mathbf{0}$. Khi đã rõ là ma trận nào, ta viết $E_\lambda$.
:::

::: lean def:eigenspace
:::

Vì $E_\lambda$ là một không gian null, nó là một không gian con của $\mathbb{R}^n$, và các phương pháp của Chương 5 tìm được một cơ sở của nó. Rút gọn $A - \lambda I$ về dạng bậc thang rút gọn và đọc ra một nghiệm đặc biệt cho mỗi biến tự do. Số chiều của nó bằng số biến tự do, tức là $n - \operatorname{rank}(A - \lambda I)$ theo @thm:rank-nullity. Vì $\lambda$ là một trị riêng nên số chiều này ít nhất bằng 1.

::: example ex:eig-eigenspaces-b (Các không gian riêng của $B$)
Với ma trận $B$ ở trên, @prop:eig-charpoly-coefficients cho $\operatorname{tr} B = 6$, các định thức con chính cấp 2 bằng $3, 3, 3$ với tổng bằng 9, và $\det B = 4$. Vậy $p_B(\lambda) = \lambda^3 - 6\lambda^2 + 9\lambda - 4 = (\lambda - 1)^2(\lambda - 4)$, và các trị riêng là 1 và 4.

Với $\lambda = 1$, ma trận $B - I$ có ba hàng $(1, 1, 1)$. Dạng bậc thang rút gọn của nó có một phần tử trụ và hàng $(1, 1, 1)$, nên $y$ và $z$ là biến tự do. Các nghiệm đặc biệt là $(-1, 1, 0)$ và $(-1, 0, 1)$, và
$$ E_1 = \operatorname{span}\{(-1, 1, 0), (-1, 0, 1)\} , $$
là mặt phẳng $x + y + z = 0$, có số chiều 2.

Với $\lambda = 4$,
$$ B - 4I = \begin{bmatrix} -2 & 1 & 1 \\ 1 & -2 & 1 \\ 1 & 1 & -2 \end{bmatrix} \longrightarrow \begin{bmatrix} 1 & 0 & -1 \\ 0 & 1 & -1 \\ 0 & 0 & 0 \end{bmatrix} . $$
Ở đây $z$ là biến tự do, nghiệm đặc biệt là $(1, 1, 1)$, và $E_4$ là đường thẳng qua $(1, 1, 1)$. Đường thẳng này vuông góc với mặt phẳng, như @fig:eigenspace-plane cho thấy. Mỗi vectơ của mặt phẳng nằm yên tại chỗ, và mỗi vectơ của đường thẳng bị kéo giãn 4 lần.
:::

::: figure fig:eigenspace-plane {fig=a1-eigenspace-plane width=0.65}
Hai không gian riêng của $B$. Mặt phẳng tô bóng $x + y + z = 0$ là $E_1$, nơi $B$ giữ nguyên mọi vectơ. Đường thẳng qua $(1, 1, 1)$ là $E_4$, nơi $B$ kéo giãn 4 lần. Các mũi tên chỉ một vectơ $\mathbf{u}$ của mặt phẳng, vectơ này nằm yên, và vectơ $\mathbf{w} = (1, 1, 1)/2$ cùng ảnh $B\mathbf{w} = 4\mathbf{w}$ của nó.
:::

::: example ex:eig-eigenspaces-shear (Một không gian riêng nhỏ)
Với phép trượt $S = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$, trị riêng duy nhất là 1, một nghiệm kép của $p_S(\lambda) = (\lambda - 1)^2$. Nhưng $S - I = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ có hạng 1, nên $E_1$ có số chiều $2 - 1 = 1$. Đó là trục $x$. Một nghiệm kép không bảo đảm có cả một mặt phẳng vectơ riêng. @sec:multiplicities nghiên cứu khoảng cách này.
:::

::: example ex:eig-not-eigenspace (Một phản ví dụ)
Tập tất cả các vectơ riêng của $B$, thêm $\mathbf{0}$, không phải là một không gian con. Nó là hợp của mặt phẳng $E_1$ và đường thẳng $E_4$. Các vectơ $(-1, 1, 0)$ và $(1, 1, 1)$ thuộc tập này, nhưng tổng $(0, 2, 1)$ của chúng thì không, vì $B(0, 2, 1) = (3, 5, 4)$ không phải là bội của $(0, 2, 1)$. Mỗi không gian riêng là một không gian con. Hợp của chúng thì không.
:::

## Vectơ riêng ứng với các trị riêng khác nhau

Mặt phẳng $E_1$ và đường thẳng $E_4$ của $B$ chỉ gặp nhau tại $\mathbf{0}$. Điều này đúng trong trường hợp tổng quát: một vectơ khác không $\mathbf{v}$ không thể thuộc cả $E_\lambda$ và $E_\mu$ với $\lambda \neq \mu$, vì khi đó $\lambda\mathbf{v} = A\mathbf{v} = \mu\mathbf{v}$ và $(\lambda - \mu)\mathbf{v} = \mathbf{0}$. Định lý sau nói nhiều hơn thế. Các vectơ riêng ứng với các trị riêng khác nhau chỉ theo những phương độc lập.

::: theorem thm:eigenvectors-independent (Trị riêng phân biệt cho vectơ riêng độc lập)
Cho $\mathbf{v}_1, \dots, \mathbf{v}_k$ là các vectơ riêng của $A$ ứng với các trị riêng $\lambda_1, \dots, \lambda_k$, và các trị riêng này đôi một phân biệt. Khi đó $\mathbf{v}_1, \dots, \mathbf{v}_k$ độc lập tuyến tính.
:::

::: proof
Ta quy nạp theo $k$. Với $k = 1$, danh sách $\mathbf{v}_1$ độc lập vì $\mathbf{v}_1 \neq \mathbf{0}$.

Cho $k \ge 2$, và giả sử khẳng định đúng với $k - 1$ vectơ riêng. Giả sử
$$ c_1\mathbf{v}_1 + c_2\mathbf{v}_2 + \dots + c_k\mathbf{v}_k = \mathbf{0} . $$ {#eq:eig-indep-1}
Nhân với $A$. Vì $A\mathbf{v}_i = \lambda_i\mathbf{v}_i$,
$$ c_1\lambda_1\mathbf{v}_1 + c_2\lambda_2\mathbf{v}_2 + \dots + c_k\lambda_k\mathbf{v}_k = \mathbf{0} . $$
Trừ đi $\lambda_k$ lần @eq:eig-indep-1. Số hạng cuối triệt tiêu:
$$ c_1(\lambda_1 - \lambda_k)\mathbf{v}_1 + \dots + c_{k-1}(\lambda_{k-1} - \lambda_k)\mathbf{v}_{k-1} = \mathbf{0} . $$
Theo giả thiết quy nạp, $\mathbf{v}_1, \dots, \mathbf{v}_{k-1}$ độc lập, nên mỗi hệ số $c_i(\lambda_i - \lambda_k)$ bằng 0. Các trị riêng phân biệt, nên $\lambda_i - \lambda_k \neq 0$ và $c_i = 0$ với $i < k$. Khi đó @eq:eig-indep-1 trở thành $c_k\mathbf{v}_k = \mathbf{0}$, và $c_k = 0$ vì $\mathbf{v}_k \neq \mathbf{0}$. Mọi hệ số đều bằng 0.
:::

::: lean thm:eigenvectors-independent
:::

Định lý nói về một vectơ riêng cho mỗi trị riêng. Khi một không gian riêng có số chiều từ 2 trở lên, ta muốn dùng cả một cơ sở của nó. Mệnh đề sau cho phép điều đó.

::: proposition prop:eig-union-independent (Ghép các cơ sở của không gian riêng)
Cho $\lambda_1, \dots, \lambda_k$ là các trị riêng phân biệt của $A$, và với mỗi $i$, cho $\mathcal{B}_i$ là một cơ sở của $E_{\lambda_i}$. Khi đó danh sách tất cả các vectơ trong $\mathcal{B}_1, \dots, \mathcal{B}_k$ độc lập tuyến tính. Do đó $\dim E_{\lambda_1} + \dots + \dim E_{\lambda_k} \le n$.
:::

::: proof
Lấy một tổ hợp tuyến tính của tất cả các vectơ đó bằng $\mathbf{0}$. Nhóm các số hạng theo không gian riêng: gọi $\mathbf{w}_i$ là phần của tổ hợp dùng các vectơ của $\mathcal{B}_i$. Khi đó $\mathbf{w}_i$ thuộc $E_{\lambda_i}$, và
$$ \mathbf{w}_1 + \mathbf{w}_2 + \dots + \mathbf{w}_k = \mathbf{0} . $$
Giả sử có một số $\mathbf{w}_i$ khác không. Mỗi vectơ đó là một vectơ riêng ứng với $\lambda_i$, và tổng của chúng bằng $\mathbf{0}$. Đây là một quan hệ phụ thuộc giữa các vectơ riêng ứng với các trị riêng phân biệt, với mọi hệ số bằng 1, điều mà @thm:eigenvectors-independent không cho phép. Vậy mọi $\mathbf{w}_i = \mathbf{0}$. Khi đó $\mathbf{w}_i$ là một tổ hợp của cơ sở $\mathcal{B}_i$ bằng $\mathbf{0}$, nên các hệ số của nó bằng 0. Mọi hệ số đều bằng 0.

Một danh sách độc lập trong $\mathbb{R}^n$ có nhiều nhất $n$ vectơ, và ta có bất đẳng thức.
:::

::: lean prop:eig-union-independent
:::

Với ma trận $B$, các cơ sở $\{(-1, 1, 0), (-1, 0, 1)\}$ và $\{(1, 1, 1)\}$ ghép lại thành ba vectơ độc lập, một cơ sở của $\mathbb{R}^3$. Theo ngôn ngữ của Chương 5, tổng $E_{\lambda_1} + \dots + E_{\lambda_k}$ là một [[direct-sum|tổng trực tiếp]]. Khi tổng các số chiều bằng $n$, như với $B$, ma trận có một cơ sở gồm các vectơ riêng, và @sec:diagonalization chỉ ra cơ sở này dùng để làm gì.

## Phương pháp

Để tìm mọi trị riêng và mọi không gian riêng của một ma trận nhỏ $A$:

1. Tính $p_A(\lambda)$, chẳng hạn bằng @eq:eig-charpoly-small, và tìm các nghiệm của nó. Đó là các trị riêng.
2. Với mỗi trị riêng $\lambda$, rút gọn $A - \lambda I$ về dạng bậc thang rút gọn. Nó phải có ít nhất một biến tự do. Nếu không có biến tự do nào thì nghiệm đã tìm sai.
3. Đọc ra một nghiệm đặc biệt cho mỗi biến tự do. Chúng lập thành một cơ sở của $E_\lambda$.
4. Kiểm tra một vectơ của mỗi cơ sở: $A\mathbf{v}$ phải bằng $\lambda\mathbf{v}$.

::: example ex:eig-method (Phương pháp trên một ma trận $3 \times 3$)
Cho $C = \begin{bmatrix} 3 & 0 & 0 \\ 1 & 2 & 0 \\ 0 & 0 & 2 \end{bmatrix}$. Đây là ma trận tam giác dưới, nên theo @prop:eig-triangular, các trị riêng là 3, 2 và 2, và $p_C(\lambda) = (\lambda - 3)(\lambda - 2)^2$.

Với $\lambda = 3$: $C - 3I = \begin{bmatrix} 0 & 0 & 0 \\ 1 & -1 & 0 \\ 0 & 0 & -1 \end{bmatrix}$. Các hàng cho $x = y$ và $z = 0$, nên $E_3$ là đường thẳng qua $(1, 1, 0)$. Kiểm tra: $C(1, 1, 0) = (3, 3, 0)$.

Với $\lambda = 2$: $C - 2I = \begin{bmatrix} 1 & 0 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 0 \end{bmatrix}$ có hạng 1. Nó cho $x = 0$, với $y$ và $z$ tự do, nên $E_2$ là mặt phẳng sinh bởi $(0, 1, 0)$ và $(0, 0, 1)$. Kiểm tra: $C(0, 1, 0) = (0, 2, 0)$.

Ba vectơ $(1, 1, 0)$, $(0, 1, 0)$ và $(0, 0, 1)$ lập thành một cơ sở của $\mathbb{R}^3$.
:::

::: pitfall pit:eig-eigenspace-basis
Cơ sở của $E_\lambda$ không duy nhất. Với $E_1$ của $B$, các vectơ $(1, -1, 0)$ và $(0, 1, -1)$ lập thành một cơ sở khác của cùng mặt phẳng đó. Hai người tìm ra các vectơ riêng khác nhau có thể cùng đúng. Hãy so sánh bao tuyến tính, đừng so sánh các danh sách.
:::

::: pitfall pit:eig-wrong-root
Nếu $A - \lambda I$ rút gọn về $I$ thì $\lambda$ không phải là trị riêng, và $E_\lambda$ không phải là “không gian không”. Đã có một lỗi tính toán trong $p_A$ hoặc trong các nghiệm của nó. Hãy quay lại bước 1.
:::

::: check chk:eig-eigenspaces
1. Tìm các không gian riêng của $\begin{bmatrix} 5 & 0 \\ 0 & 5 \end{bmatrix}$ và của $\begin{bmatrix} 5 & 1 \\ 0 & 5 \end{bmatrix}$.
2. Một ma trận $3 \times 3$ có thể có ba không gian riêng số chiều 2 không? Hãy giải thích.
3. Các vectơ $\mathbf{u}$ và $\mathbf{v}$ là vectơ riêng của $A$ ứng với các trị riêng 2 và 7. $\mathbf{u} + \mathbf{v}$ có là vectơ riêng không?
:::

---
title: Trị riêng phức
source: content/A1-linear-algebra/08-eigenvalues/06-complex-eigenvalues.md
source_hash: "0ead0427"
translator: agent
reviewed_by: ""
---

Phép quay $Q = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$ quay mọi vectơ của mặt phẳng một góc $90^\circ$, nên không có vectơ thực nào giữ nguyên phương. Đa thức đặc trưng của nó là $p_Q(\lambda) = \lambda^2 + 1$, không có nghiệm thực. Nhưng $\lambda^2 + 1$ có hai nghiệm [phức]{.idx} là $i$ và $-i$. Thử $\lambda = i$ với các vectơ phức:
$$ Q\begin{bmatrix} 1 \\ -i \end{bmatrix} = \begin{bmatrix} i \\ 1 \end{bmatrix} = i\begin{bmatrix} 1 \\ -i \end{bmatrix} . $$
Vậy $(1, -i)$ là một vectơ riêng của $Q$ ứng với trị riêng $i$, trong không gian $\mathbb{C}^2$ các cặp số phức. Mục này chỉ ra rằng trị riêng phức luôn tồn tại, và rằng chúng mô tả phép quay.

## Vectơ phức và ma trận phức

Các phương pháp của Chương 2 đến Chương 7 chỉ dùng bốn phép tính số học trên các phần tử. Chúng vẫn dùng được khi thay số thực bằng số phức. Không gian $\mathbb{C}^n$ là tập các danh sách gồm $n$ số phức, với các [[scalar-multiple|bội vô hướng]] phức, và một ma trận phức nhân với các vectơ đó theo cùng quy tắc như trước. Phép khử, hạng, không gian null, ma trận nghịch đảo và định thức đều làm việc theo cùng cách, và các định lý về chúng cũng vậy. Theo ngôn ngữ của Chương 4, $\mathbb{C}$ là một [[field|trường]], và đại số tuyến tính của các chương trước đúng trên mọi trường.

Vậy @def:eigenvector và @def:eigenvalue có nghĩa với một ma trận phức $A$ cỡ $n \times n$, với các vectơ riêng thuộc $\mathbb{C}^n$ và các trị riêng thuộc $\mathbb{C}$. @thm:eigenvalue-root vẫn đúng với cùng chứng minh. Một ma trận thực là một ma trận phức mà các phần tử tình cờ đều là số thực. Các trị riêng phức của nó là mọi nghiệm phức của $p_A$, và các nghiệm thực trong số đó là các trị riêng của những mục trước.

[Định lý cơ bản của đại số]{.idx} (@thm:fta-fundamental) nói rằng mọi đa thức bậc $n \ge 1$ với hệ số phức là tích của $n$ nhân tử bậc nhất (@cor:fta-linear-factors). Với $p_A$, có hệ số cao nhất bằng 1,
$$ p_A(\lambda) = (\lambda - \lambda_1)(\lambda - \lambda_2) \cdots (\lambda - \lambda_n) $$ {#eq:eig-factor-complex}
với các số phức $\lambda_1, \dots, \lambda_n$, liệt kê theo bội đại số của chúng. Vậy mỗi ma trận cỡ $n \times n$ có đúng $n$ trị riêng phức, tính cả bội. Định lý sau mở rộng các phép kiểm tra của @ex:eig-three-by-three.

::: theorem thm:trace-det-eigenvalues (Vết và định thức từ các trị riêng)
Cho $A$ là ma trận cỡ $n \times n$ có các trị riêng phức $\lambda_1, \dots, \lambda_n$, liệt kê theo bội đại số của chúng. Khi đó
$$ \lambda_1 + \lambda_2 + \dots + \lambda_n = \operatorname{tr} A \qquad\text{và}\qquad \lambda_1\lambda_2 \cdots \lambda_n = \det A . $$ {#eq:eig-trace-det}
:::

::: proof
Khai triển tích @eq:eig-factor-complex. Số hạng chứa $\lambda^{n-1}$ có được khi chọn $\lambda$ trong $n - 1$ dấu ngoặc và $-\lambda_j$ trong dấu ngoặc còn lại, nên hệ số của nó là $-(\lambda_1 + \dots + \lambda_n)$. Hệ số tự do có được khi chọn $-\lambda_j$ trong mọi dấu ngoặc, nên nó bằng $(-1)^n\lambda_1 \cdots \lambda_n$. Đó là các công thức Vieta (@thm:fta-vieta). Theo @prop:eig-charpoly-coefficients, mà chứng minh của nó cũng đúng với ma trận phức, các hệ số đó bằng $-\operatorname{tr} A$ và $(-1)^n\det A$. So sánh hai kết quả.
:::

::: lean thm:trace-det-eigenvalues
:::

Với phép quay $Q$, các trị riêng $i$ và $-i$ có tổng $0 = \operatorname{tr} Q$ và tích $1 = \det Q$.

## Các cặp liên hợp

Vectơ [liên hợp]{.idx} của một vectơ phức $\mathbf{v}$ là vectơ $\bar{\mathbf{v}}$ gồm các số liên hợp của các thành phần của nó. Với một ma trận thực $A$, các quy tắc $\overline{zw} = \bar{z}\bar{w}$ và $\overline{z + w} = \bar{z} + \bar{w}$ cho $\overline{A\mathbf{v}} = A\bar{\mathbf{v}}$.

::: proposition prop:eig-conjugate (Các cặp liên hợp)
Cho $A$ là ma trận thực cỡ $n \times n$. Nếu $A\mathbf{v} = \lambda\mathbf{v}$ với $\mathbf{v} \neq \mathbf{0}$ thì $A\bar{\mathbf{v}} = \bar{\lambda}\bar{\mathbf{v}}$. Vậy các trị riêng không thực của $A$ đi theo từng cặp $\lambda, \bar{\lambda}$, với các vectơ riêng liên hợp.
:::

::: proof
Lấy liên hợp hai vế của $A\mathbf{v} = \lambda\mathbf{v}$. Vế trái cho $\overline{A\mathbf{v}} = A\bar{\mathbf{v}}$ vì $A$ là ma trận thực. Vế phải cho $\bar{\lambda}\bar{\mathbf{v}}$. Ngoài ra $\bar{\mathbf{v}} \neq \mathbf{0}$.
:::

::: lean prop:eig-conjugate
:::

Theo @thm:fta-conjugate-roots, hai trị riêng trong mỗi cặp cũng có cùng bội đại số. Một ma trận thực $3 \times 3$ hoặc có ba trị riêng thực, hoặc có một trị riêng thực và một cặp liên hợp. Trong cả hai trường hợp, nó có ít nhất một trị riêng thực, nên có một vectơ riêng thực. Một ánh xạ thực của không gian luôn có một trục mà nó giữ nguyên, và một phép quay của không gian quay quanh một trục như vậy.

## Phép quay và phép co giãn

Các trị riêng phức của một ma trận thực $2 \times 2$ có một hình ảnh hình học. Bắt đầu với các ma trận
$$ C = \begin{bmatrix} a & -b \\ b & a \end{bmatrix} = r\begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix} , $$ {#eq:eig-rotation-scaling}
trong đó $r = \sqrt{a^2 + b^2}$ và $(a, b) = (r\cos\theta, r\sin\theta)$. Ma trận $C$ quay mỗi vectơ một góc $\theta$ và nhân độ dài của nó với $r$. Đó là một [ma trận quay-co giãn]{.idx}. Vết của nó là $2a$ và định thức là $a^2 + b^2$, nên $p_C(\lambda) = \lambda^2 - 2a\lambda + a^2 + b^2$, với các nghiệm $\lambda = a \pm bi$. [Môđun]{.idx} của mỗi trị riêng là $r$, hệ số co giãn, và [acgumen]{.idx} của nó là $\pm\theta$, góc quay. Nếu đồng nhất vectơ $(x, y)$ với số phức $x + iy$ thì $C$ là phép nhân với $a + bi$.

Mệnh đề sau chỉ ra rằng mọi ma trận thực $2 \times 2$ có trị riêng không thực đều là một ma trận quay-co giãn trong một cơ sở thích hợp.

::: proposition prop:eig-real-form (Dạng thực)
Cho $A$ là ma trận thực $2 \times 2$ có một trị riêng $\lambda = a - bi$, với $a, b$ thực và $b \neq 0$. Cho $\mathbf{v} = \mathbf{x} + i\mathbf{y}$ là một vectơ riêng ứng với $\lambda$, với $\mathbf{x}, \mathbf{y}$ thuộc $\mathbb{R}^2$. Khi đó ma trận thực $P = [\mathbf{x} \; \mathbf{y}]$ khả nghịch, và
$$ A = PCP^{-1} , \qquad C = \begin{bmatrix} a & -b \\ b & a \end{bmatrix} . $$
:::

::: proof
Tách $A\mathbf{v} = \lambda\mathbf{v}$ thành phần thực và phần ảo:
$$ A\mathbf{x} + iA\mathbf{y} = (a - bi)(\mathbf{x} + i\mathbf{y}) = (a\mathbf{x} + b\mathbf{y}) + i(-b\mathbf{x} + a\mathbf{y}) . $$
Vì $A\mathbf{x}$ và $A\mathbf{y}$ là vectơ thực nên $A\mathbf{x} = a\mathbf{x} + b\mathbf{y}$ và $A\mathbf{y} = -b\mathbf{x} + a\mathbf{y}$. Các cột của $PC$ là $a\mathbf{x} + b\mathbf{y}$ và $-b\mathbf{x} + a\mathbf{y}$, nên $AP = PC$.

Còn phải chứng minh $\mathbf{x}$ và $\mathbf{y}$ độc lập. Giả sử ngược lại. Khi đó cả hai là bội của cùng một vectơ thực $\mathbf{u} \neq \mathbf{0}$, chẳng hạn $\mathbf{x} = s\mathbf{u}$ và $\mathbf{y} = t\mathbf{u}$, và $\mathbf{v} = (s + it)\mathbf{u}$ với $s + it \neq 0$. Chia $A\mathbf{v} = \lambda\mathbf{v}$ cho $s + it$, ta được $A\mathbf{u} = \lambda\mathbf{u}$. Vế trái là vectơ thực. Phần ảo của vế phải là $-b\mathbf{u} \neq \mathbf{0}$. Đây là một mâu thuẫn, nên $P$ khả nghịch và $A = PCP^{-1}$.
:::

::: lean prop:eig-real-form
:::

::: example ex:eig-real-form (Một đường xoắn ốc)
Cho $A = \begin{bmatrix} 3 & -2 \\ 4 & -1 \end{bmatrix}$. Vết của nó bằng 2 và định thức bằng $-3 + 8 = 5$, nên $p_A(\lambda) = \lambda^2 - 2\lambda + 5$ và $\lambda = 1 \pm 2i$. Với $\lambda = 1 - 2i$,
$$ A - \lambda I = \begin{bmatrix} 2 + 2i & -2 \\ 4 & -2 + 2i \end{bmatrix} . $$
Hàng thứ nhất cho $(2 + 2i)v_1 = 2v_2$, nên $\mathbf{v} = (1, 1 + i)$. Hàng thứ hai cũng phù hợp: $4 + (-2 + 2i)(1 + i) = 4 - 4 = 0$. Vậy $\mathbf{x} = (1, 1)$ và $\mathbf{y} = (0, 1)$, và với $a = 1$, $b = 2$,
$$ \begin{bmatrix} 3 & -2 \\ 4 & -1 \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 1 & 1 \end{bmatrix} \begin{bmatrix} 1 & -2 \\ 2 & 1 \end{bmatrix} \begin{bmatrix} 1 & 0 \\ -1 & 1 \end{bmatrix} . $$
Kiểm tra $AP = PC$: cả hai vế đều bằng $\begin{bmatrix} 1 & -2 \\ 3 & -1 \end{bmatrix}$. Trong cơ sở $\mathbf{x}, \mathbf{y}$, ma trận $A$ quay một góc $\theta = \arctan 2 \approx 63.4^\circ$ và kéo giãn $r = |1 + 2i| = \sqrt{5}$ lần. Trong cơ sở thông thường, các đường tròn của phép quay này trở thành các elip, và các điểm $A^k\mathbf{x}_0$ chạy theo một đường xoắn ốc. @fig:rotation-scaling dùng ma trận $0.42A$, với $r = 0.42\sqrt{5} \approx 0.94 < 1$, nên đường xoắn ốc cuộn vào trong.
:::

::: figure fig:rotation-scaling {fig=a1-rotation-scaling}
Các điểm $\mathbf{x}_k = (0.42A)^k\mathbf{x}_0$ với $A = \begin{bmatrix} 3 & -2 \\ 4 & -1 \end{bmatrix}$, $\mathbf{x}_0 = (1, 0)$ và $k = 0, \dots, 30$. (a) Trong tọa độ thông thường, các điểm quay trên một dãy elip nhỏ dần. (b) Trong tọa độ theo cơ sở $\mathbf{x} = (1, 1)$, $\mathbf{y} = (0, 1)$, cũng các điểm đó quay $63.4^\circ$ sau mỗi bước trên các đường tròn nhỏ dần, với hệ số $0.94$.
:::

::: pitfall pit:eig-complex-not-none
“Không có trị riêng thực” không có nghĩa là “không có trị riêng”. Mọi ma trận vuông đều có trị riêng phức. Một ma trận thực không có trị riêng thực thì không có vectơ riêng thực, và tác động của nó trộn một phép quay vào mọi phương.
:::

::: pitfall pit:eig-real-form-order
Trong @prop:eig-real-form, dấu là quan trọng. Nếu bạn lấy vectơ riêng ứng với $a + bi$ thay vì $a - bi$, cùng cách xây dựng đó cho $C$ với $b$ thay bằng $-b$, một phép quay góc $-\theta$. Cả hai câu trả lời đều đúng trong cơ sở của riêng chúng, nhưng bạn không được trộn trị riêng của cách này với vectơ riêng của cách kia.
:::

::: check chk:eig-complex
1. Tìm các trị riêng phức của $\begin{bmatrix} 1 & -1 \\ 1 & 1 \end{bmatrix}$, môđun và acgumen của chúng.
2. Một ma trận thực $3 \times 3$ có các trị riêng $2$ và $1 + i$. Tìm trị riêng thứ ba, vết và định thức của nó.
3. Giải thích vì sao một ma trận thực $2 \times 2$ với $\det A < 0$ có hai trị riêng thực.
:::

---
title: Bội
source: content/A1-linear-algebra/08-eigenvalues/05-multiplicities.md
source_hash: "03469e60"
translator: agent
reviewed_by: ""
---

Các ma trận
$$ 2I = \begin{bmatrix} 2 & 0 \\ 0 & 2 \end{bmatrix} \quad\text{và}\quad J = \begin{bmatrix} 2 & 1 \\ 0 & 2 \end{bmatrix} $$
có cùng đa thức đặc trưng $(\lambda - 2)^2$. Với $2I$, mọi vectơ khác không là vectơ riêng, và không gian riêng $E_2$ là cả mặt phẳng. Với $J$, ma trận $J - 2I = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ có hạng 1, và $E_2$ chỉ là trục $x$. Đa thức đếm trị riêng 2 hai lần, nhưng $J$ chỉ có một phương vectơ riêng, không phải hai. @fig:shear-defective cho thấy sự khác biệt này. Mục này đặt tên cho hai cách đếm và so sánh chúng.

::: figure fig:shear-defective {fig=a1-shear-defective}
Các mũi tên đi từ các điểm $\mathbf{x}$ trên đường tròn đơn vị dọc theo các vectơ ảnh, vẽ với độ dài bằng một phần tư độ dài thật. (a) Với $2I$, mỗi mũi tên chỉ thẳng ra xa gốc tọa độ: mọi phương đều là phương của vectơ riêng. (b) Với $J = \begin{bmatrix} 2 & 1 \\ 0 & 2 \end{bmatrix}$, các mũi tên nghiêng sang phải ở phía trên trục và sang trái ở phía dưới trục, và chỉ hai điểm trên trục $x$ có mũi tên dọc theo phương của chính chúng.
:::

## Hai cách đếm

::: definition def:algebraic-multiplicity (Bội đại số)
Cho $\lambda$ là một trị riêng của ma trận $A$ cỡ $n \times n$. **Bội đại số** của $\lambda$ là số $m$ lớn nhất sao cho $(t - \lambda)^m$ chia hết $p_A(t)$. Đó là số lần $\lambda$ xuất hiện như một nghiệm của đa thức đặc trưng.
:::

::: lean def:algebraic-multiplicity
:::

::: definition def:geometric-multiplicity (Bội hình học)
**Bội hình học** của một trị riêng $\lambda$ của $A$ là số chiều của không gian riêng của nó, $\dim E_\lambda = n - \operatorname{rank}(A - \lambda I)$.
:::

::: lean def:geometric-multiplicity
:::

Trong mục này, ta viết $t$ cho biến của $p_A$, để $\lambda$ vẫn là một trị riêng cố định.

::: example ex:eig-multiplicities (Đếm theo cả hai cách)
1. Với $2I$, trị riêng 2 có bội đại số 2 và bội hình học 2.
2. Với $J$, trị riêng 2 có bội đại số 2 và bội hình học 1.
3. Với $B = \begin{bmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix}$ của @ex:eig-eigenspaces-b, với $p_B(t) = (t - 1)^2(t - 4)$, trị riêng 1 có cả hai bội bằng 2, và trị riêng 4 có cả hai bội bằng 1.
4. Với $M = \begin{bmatrix} 3 & 1 \\ -1 & 1 \end{bmatrix}$, vết bằng 4 và định thức bằng 4, nên $p_M(t) = t^2 - 4t + 4 = (t - 2)^2$. Khi đó $M - 2I = \begin{bmatrix} 1 & 1 \\ -1 & -1 \end{bmatrix}$ có hạng 1. Trị riêng 2 có bội đại số 2 và bội hình học 1, với $E_2$ là đường thẳng qua $(1, -1)$. Thoạt nhìn các phần tử của $M$, ta không thấy được điều này.
:::

Trong mỗi ví dụ, bội hình học không vượt quá bội đại số. Điều này luôn đúng.

::: theorem thm:multiplicity-bound (Bội hình học không vượt quá bội đại số)
Cho $\lambda$ là một trị riêng của ma trận $A$ cỡ $n \times n$. Khi đó
$$ 1 \le \dim E_\lambda \le \text{(bội đại số của } \lambda) . $$ {#eq:eig-multiplicity-bound}
:::

::: proof
Bất đẳng thức thứ nhất đúng vì một trị riêng có một vectơ riêng, nên $E_\lambda \neq \{\mathbf{0}\}$.

Với bất đẳng thức thứ hai, đặt $g = \dim E_\lambda$ và cho $\mathbf{v}_1, \dots, \mathbf{v}_g$ là một cơ sở của $E_\lambda$. Bổ sung nó thành một cơ sở $\mathbf{v}_1, \dots, \mathbf{v}_n$ của $\mathbb{R}^n$, như Chương 5 cho phép, và lấy $P$ có các cột này. Khi đó $P$ khả nghịch, và ta xét $M = P^{-1}AP$. Với $j \le g$, cột $j$ của $M$ là
$$ P^{-1}A\mathbf{v}_j = P^{-1}(\lambda\mathbf{v}_j) = \lambda P^{-1}\mathbf{v}_j = \lambda\mathbf{e}_j , $$
vì $P\mathbf{e}_j = \mathbf{v}_j$. Vậy $g$ cột đầu của $M$ bằng $\lambda$ nhân với $g$ cột đầu của $I$:
$$ M = \begin{bmatrix} \lambda I_g & X \\ 0 & Y \end{bmatrix} $$
với một khối $X$ cỡ $g \times (n - g)$ và một khối vuông $Y$ nào đó. Cột đầu tiên của $tI - M$ là $(t - \lambda)\mathbf{e}_1$. Khai triển $\det(tI - M)$ theo cột này nhờ @prop:cofactor-expansion. Ta được $(t - \lambda)$ nhân với định thức của ma trận nhận được khi bỏ hàng 1 và cột 1, ma trận này có cùng dạng, với $g - 1$ thay cho $g$. Sau $g$ bước,
$$ \det(tI - M) = (t - \lambda)^g \det(tI - Y) . $$
(Đây là quy tắc cho các ma trận tam giác theo khối của @exr:block-triangular.) Theo @prop:similar-charpoly, $p_A(t) = p_M(t) = (t - \lambda)^g \det(tI - Y)$. Vậy $(t - \lambda)^g$ chia hết $p_A$, và bội đại số ít nhất bằng $g$.
:::

::: lean thm:multiplicity-bound
:::

## Trở lại với phép chéo hóa

Khi $p_A$ là tích của các nhân tử bậc nhất thực, tổng các bội đại số bằng bậc $n$. Khi đó, cận trên vừa chứng minh cho một tiêu chuẩn chéo hóa, xét từng trị riêng một.

::: corollary cor:eig-diagonalizable-multiplicities (Chéo hóa được nghĩa là không thiếu hụt)
Cho $A$ là ma trận cỡ $n \times n$ có đa thức đặc trưng là tích của các nhân tử bậc nhất thực, $p_A(t) = (t - \lambda_1)^{m_1} \cdots (t - \lambda_k)^{m_k}$ với các $\lambda_i$ phân biệt. Khi đó $A$ chéo hóa được khi và chỉ khi $\dim E_{\lambda_i} = m_i$ với mọi $i$.
:::

::: proof
So sánh bậc, ta có $m_1 + \dots + m_k = n$. Theo @thm:multiplicity-bound, $\dim E_{\lambda_i} \le m_i$ với mọi $i$, nên
$$ \sum_i \dim E_{\lambda_i} \le \sum_i m_i = n , $$
và dấu bằng xảy ra khi và chỉ khi mọi đẳng thức $\dim E_{\lambda_i} = m_i$ đều đúng. Theo @thm:diagonalizable-criterion, dấu bằng chính là điều kiện để $A$ chéo hóa được.
:::

::: lean cor:eig-diagonalizable-multiplicities
:::

Một ma trận không chéo hóa được gọi là [khiếm khuyết]{.idx}. Theo hệ quả trên, một ma trận khiếm khuyết có các trị riêng thực thì có một trị riêng lặp mà không gian riêng của nó quá nhỏ. Một trị riêng có bội đại số 1 không bao giờ gây rắc rối, vì khi đó $1 \le \dim E_\lambda \le 1$.

::: example ex:eig-family (Một họ ma trận)
Cho $J_a = \begin{bmatrix} 2 & a \\ 0 & 2 \end{bmatrix}$ với một số $a$. Với mọi $a$, $p_{J_a}(t) = (t - 2)^2$. Nếu $a = 0$ thì $J_0 = 2I$ là ma trận đường chéo. Nếu $a \neq 0$ thì $J_a - 2I = \begin{bmatrix} 0 & a \\ 0 & 0 \end{bmatrix}$ có hạng 1, bội hình học bằng 1, và $J_a$ khiếm khuyết. Vậy trong tất cả các số thực, chỉ một giá trị của $a$ cho một ma trận chéo hóa được.

Bây giờ thay vào đó ta thay đổi phần tử ở góc dưới bên phải: $K_\varepsilon = \begin{bmatrix} 2 & 1 \\ 0 & 2 + \varepsilon \end{bmatrix}$. Với $\varepsilon \neq 0$, các trị riêng 2 và $2 + \varepsilon$ phân biệt, nên $K_\varepsilon$ chéo hóa được theo @cor:distinct-eigenvalues, với các vectơ riêng $(1, 0)$ và $(1, \varepsilon)$. Khi $\varepsilon \to 0$, vectơ riêng thứ hai quay dần về vectơ riêng thứ nhất, và cơ sở gồm các vectơ riêng sụp xuống một đường thẳng.
:::

::: remark rem:eig-jordan (Thay thế cho dạng đường chéo)
Một ma trận khiếm khuyết không thể đưa về dạng đường chéo, nhưng có thể đưa về dạng gần như đường chéo. Mỗi ma trận vuông có đa thức đặc trưng phân tích được hoàn toàn đều đồng dạng với một [dạng Jordan]{.idx}, một ma trận chéo theo khối mà các khối trông giống $J$ [@axler2024, Chapter 8]. Mỗi khối có một trị riêng trên đường chéo, và có phần tử 1 ở ngay phía trên mỗi phần tử trên đường chéo trừ phần tử đầu tiên. Tập thứ hai về đại số tuyến tính chứng minh điều này. Trong sách này, bạn gặp lại các ma trận khiếm khuyết ở Chương 9, nơi chúng sinh ra các nghiệm dạng $t e^{\lambda t}$ của phương trình vi phân.
:::

::: pitfall pit:eig-repeated-not-defective
Một trị riêng lặp không làm cho ma trận khiếm khuyết. Ma trận $B$ có trị riêng lặp 1 và vẫn chéo hóa được. Bạn phải tính $\operatorname{rank}(A - \lambda I)$ mới biết được.
:::

::: pitfall pit:eig-count-roots
Hãy đếm các nghiệm kèm theo bội của chúng khi dùng vết và định thức. Với $J$, câu “tổng các trị riêng bằng vết” có nghĩa là $2 + 2 = 4$, không phải $2 = 4$.
:::

::: check chk:eig-multiplicities
1. Tìm cả hai bội của mỗi trị riêng của $\begin{bmatrix} 3 & 1 & 0 \\ 0 & 3 & 0 \\ 0 & 0 & 3 \end{bmatrix}$. Ma trận này có chéo hóa được không?
2. Một trị riêng của một ma trận $5 \times 5$ có bội đại số 2. Bội hình học của nó có thể bằng bao nhiêu?
3. Với những số $b$ nào thì $\begin{bmatrix} 1 & b \\ 0 & 4 \end{bmatrix}$ chéo hóa được?
:::

---
title: Hệ thức truy hồi tuyến tính
source: content/A1-linear-algebra/08-eigenvalues/07-recurrences.md
source_hash: "59d41c52"
translator: agent
reviewed_by: ""
---

Dãy số Fibonacci bắt đầu với $F_0 = 0$ và $F_1 = 1$, và mỗi số tiếp theo bằng tổng của hai số đứng trước nó:
$$ F_{k+2} = F_{k+1} + F_k , \qquad 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, \dots $$ {#eq:eig-fibonacci}
Để tìm $F_{100}$ từ quy tắc này, bạn phải tính mọi số đứng trước nó. Trị riêng cho một công thức tính $F_k$ không cần vòng lặp, và giải thích vì sao tỉ số $F_{k+1}/F_k$ tiến tới số $1.618\ldots$.

## Từ hệ thức truy hồi đến ma trận

Quy tắc dùng hai số ở mỗi bước, nên ta đặt hai số vào một vectơ. Đặt $\mathbf{u}_k = (F_{k+1}, F_k)$. Khi đó
$$ \mathbf{u}_{k+1} = \begin{bmatrix} F_{k+2} \\ F_{k+1} \end{bmatrix} = \begin{bmatrix} F_{k+1} + F_k \\ F_{k+1} \end{bmatrix} = \begin{bmatrix} 1 & 1 \\ 1 & 0 \end{bmatrix}\begin{bmatrix} F_{k+1} \\ F_k \end{bmatrix} = F\mathbf{u}_k , $$
với ma trận $F = \begin{bmatrix} 1 & 1 \\ 1 & 0 \end{bmatrix}$ và giá trị ban đầu $\mathbf{u}_0 = (1, 0)$. Vậy $\mathbf{u}_k = F^k\mathbf{u}_0$, và câu hỏi trở thành câu hỏi về các lũy thừa của $F$. Một quy tắc dạng $\mathbf{u}_{k+1} = A\mathbf{u}_k$ là một [hệ thức truy hồi tuyến tính]{.idx}, hay một [phương trình sai phân]{.idx}. @sec:diagonalization đã giải nó khi $A$ chéo hóa được. Ta phát biểu lại kết quả một lần nữa, ở dạng ta sẽ dùng.

::: proposition prop:eig-recurrence (Giải $\mathbf{u}_{k+1} = A\mathbf{u}_k$)
Cho $A$ là ma trận cỡ $n \times n$ có một cơ sở gồm các vectơ riêng $\mathbf{v}_1, \dots, \mathbf{v}_n$ với các trị riêng $\lambda_1, \dots, \lambda_n$. Viết giá trị ban đầu thành $\mathbf{u}_0 = c_1\mathbf{v}_1 + \dots + c_n\mathbf{v}_n$. Khi đó nghiệm của $\mathbf{u}_{k+1} = A\mathbf{u}_k$ là
$$ \mathbf{u}_k = A^k\mathbf{u}_0 = c_1\lambda_1^k\mathbf{v}_1 + c_2\lambda_2^k\mathbf{v}_2 + \dots + c_n\lambda_n^k\mathbf{v}_n . $$ {#eq:eig-recurrence}
:::

::: proof
Theo @prop:eig-powers, $A^k\mathbf{v}_i = \lambda_i^k\mathbf{v}_i$. Tác động $A^k$ lên tổng biểu diễn $\mathbf{u}_0$ và dùng tính tuyến tính. Bằng quy nạp, dãy $A^k\mathbf{u}_0$ là dãy duy nhất có giá trị ban đầu $\mathbf{u}_0$ và tuân theo quy tắc.
:::

::: lean prop:eig-recurrence
:::

Các hệ số $c_i$ là tọa độ của $\mathbf{u}_0$ trong cơ sở gồm các vectơ riêng, $\mathbf{c} = P^{-1}\mathbf{u}_0$, trong đó $P = [\mathbf{v}_1 \cdots \mathbf{v}_n]$. Trong thực hành, bạn tìm chúng bằng cách giải $P\mathbf{c} = \mathbf{u}_0$.

## Các số Fibonacci

::: example ex:eig-fibonacci (Một công thức cho $F_k$)
Ma trận $F$ có vết bằng 1 và định thức bằng $-1$, nên $p_F(\lambda) = \lambda^2 - \lambda - 1$. Các nghiệm là
$$ \varphi = \frac{1 + \sqrt{5}}{2} \approx 1.618 \qquad\text{và}\qquad \psi = \frac{1 - \sqrt{5}}{2} \approx -0.618 . $$
Với một nghiệm $r$ của $p_F$, vectơ $(r, 1)$ là một vectơ riêng, vì $F(r, 1) = (r + 1, r)$ và $r + 1 = r^2$. Vậy $\mathbf{v}_1 = (\varphi, 1)$ và $\mathbf{v}_2 = (\psi, 1)$. Vì $\varphi - \psi = \sqrt{5}$,
$$ \mathbf{u}_0 = \begin{bmatrix} 1 \\ 0 \end{bmatrix} = \frac{1}{\sqrt{5}}\left( \begin{bmatrix} \varphi \\ 1 \end{bmatrix} - \begin{bmatrix} \psi \\ 1 \end{bmatrix} \right) . $$
Theo @prop:eig-recurrence, $\mathbf{u}_k = \frac{1}{\sqrt{5}}(\varphi^k\mathbf{v}_1 - \psi^k\mathbf{v}_2)$. Thành phần thứ hai của $\mathbf{u}_k$ là $F_k$:
$$ F_k = \frac{\varphi^k - \psi^k}{\sqrt{5}} . $$ {#eq:eig-binet}
Với $k = 10$: $\varphi^{10} \approx 122.992$ và $\psi^{10} \approx 0.008$, nên $F_{10} = (122.992 - 0.008)/2.236 \approx 55.000$.
:::

Công thức @eq:eig-binet là [công thức Binet]{.idx}. Mọi số $F_k$ đều là số tự nhiên, nhưng công thức viết chúng qua $\sqrt{5}$. Vì $|\psi| < 1$, số hạng $\psi^k/\sqrt{5}$ có giá trị tuyệt đối nhỏ hơn $1/2$ với mọi $k \ge 0$, và do đó $F_k$ là số tự nhiên gần $\varphi^k/\sqrt{5}$ nhất.

Công thức cũng giải thích tốc độ tăng. Trị riêng $\varphi$ lớn hơn $|\psi|$, nên số hạng chứa $\varphi^k$ thắng thế. Các vectơ $\mathbf{u}_k$ quay dần về đường thẳng qua $\mathbf{v}_1 = (\varphi, 1)$, và tỉ số
$$ \frac{F_{k+1}}{F_k} = \frac{\varphi^{k+1} - \psi^{k+1}}{\varphi^k - \psi^k} \longrightarrow \varphi $$
khi $k \to \infty$. Số $\psi$ âm, nên tỉ số lần lượt lớn hơn rồi nhỏ hơn $\varphi$. @fig:fibonacci-growth cho thấy cả hai điều này.

::: figure fig:fibonacci-growth {fig=a1-fibonacci-growth}
(a) Các vectơ $\mathbf{u}_k = (F_{k+1}, F_k)$ với $k = 0, \dots, 7$, cùng đường thẳng riêng của $\varphi$ tô màu nhấn. Các điểm tiến đến đường thẳng riêng lần lượt từ hai phía. (b) Các tỉ số $F_{k+1}/F_k$ với $k = 1, \dots, 12$. Chúng dao động quanh $\varphi \approx 1.618$, và khoảng cách giảm theo hệ số $|\psi/\varphi| \approx 0.38$ sau mỗi bước.
:::

## Hệ thức truy hồi cấp hai

Cùng phương pháp đó giải được mọi hệ thức truy hồi $a_{k+2} = p\,a_{k+1} + q\,a_k$ với các hằng số $p$ và $q$. Vectơ $\mathbf{u}_k = (a_{k+1}, a_k)$ thỏa mãn $\mathbf{u}_{k+1} = A\mathbf{u}_k$ với [ma trận đồng hành]{.idx}
$$ A = \begin{bmatrix} p & q \\ 1 & 0 \end{bmatrix} , \qquad p_A(\lambda) = \lambda^2 - p\lambda - q . $$ {#eq:eig-companion}
Phương trình đặc trưng $\lambda^2 = p\lambda + q$ chính là hệ thức truy hồi sau khi thay $a_k$ bằng $\lambda^k$ và chia cho $\lambda^k$. Với một nghiệm $r$, vectơ $(r, 1)$ là một vectơ riêng, vì $A(r, 1) = (pr + q, r) = (r^2, r)$.

::: corollary cor:eig-two-term (Hai nghiệm phân biệt)
Nếu $\lambda^2 - p\lambda - q$ có hai nghiệm phân biệt $r_1$ và $r_2$ thì mọi nghiệm của $a_{k+2} = p\,a_{k+1} + q\,a_k$ có dạng
$$ a_k = c_1 r_1^k + c_2 r_2^k , $$
trong đó các số $c_1, c_2$ được xác định bởi $a_0$ và $a_1$.
:::

::: proof
Các trị riêng $r_1 \neq r_2$ phân biệt, nên theo @cor:distinct-eigenvalues, $(r_1, 1)$ và $(r_2, 1)$ lập thành một cơ sở gồm các vectơ riêng. Theo @prop:eig-recurrence, $\mathbf{u}_k = c_1 r_1^k(r_1, 1) + c_2 r_2^k(r_2, 1)$ với các số $c_1, c_2$ nào đó. Thành phần thứ hai là $a_k$. Với $k = 0$ và $k = 1$, công thức cho $c_1 + c_2 = a_0$ và $c_1 r_1 + c_2 r_2 = a_1$, một hệ có nghiệm duy nhất vì $r_1 \neq r_2$.
:::

::: lean cor:eig-two-term
:::

Nếu các nghiệm là số phức, công thức vẫn đúng với $c_1, c_2$ phức, và @sec:complex-eigenvalues biến nó thành một công thức thực với sin và côsin.

::: example ex:eig-two-term (Một hệ thức truy hồi khác)
Giải $a_{k+2} = a_{k+1} + 2a_k$ với $a_0 = 0$ và $a_1 = 1$. Phương trình $\lambda^2 - \lambda - 2 = (\lambda - 2)(\lambda + 1) = 0$ có các nghiệm 2 và $-1$. Vậy $a_k = c_1 2^k + c_2(-1)^k$. Giá trị ban đầu cho $c_1 + c_2 = 0$ và $2c_1 - c_2 = 1$, nên $c_1 = 1/3$ và $c_2 = -1/3$:
$$ a_k = \frac{2^k - (-1)^k}{3} : \quad 0, 1, 1, 3, 5, 11, 21, 43, \dots $$
Kiểm tra bằng quy tắc: $a_4 = a_3 + 2a_2 = 3 + 2 = 5$, và công thức cho $(16 - 1)/3 = 5$.
:::

::: example ex:eig-repeated-root (Một phản ví dụ)
Hệ thức truy hồi $a_{k+2} = 4a_{k+1} - 4a_k$ có $\lambda^2 - 4\lambda + 4 = (\lambda - 2)^2$, với nghiệm kép 2. Ma trận đồng hành $\begin{bmatrix} 4 & -4 \\ 1 & 0 \end{bmatrix}$ của nó không chéo hóa được: $A - 2I = \begin{bmatrix} 2 & -4 \\ 1 & -2 \end{bmatrix}$ có hạng 1. Hệ quả trên không áp dụng được, và dạng $c_1 2^k + c_2 2^k$ quá hẹp, vì nó không thể cho cùng lúc $a_0 = 0$ và $a_1 = 1$. Bạn có thể kiểm tra rằng $a_k = k\,2^{k-1}$ là nghiệm với giá trị ban đầu này. Tổng quát, một nghiệm kép $r$ cho các nghiệm $(c_1 + c_2 k)r^k$, như @exr:eig-double-root chỉ ra.
:::

::: pitfall pit:eig-recurrence-index
Vectơ là $\mathbf{u}_k = (a_{k+1}, a_k)$, nên $a_k$ là thành phần thứ hai của nó, không phải thành phần thứ nhất. Nhiều lỗi khi dùng công thức Binet đến từ việc đọc nhầm thành phần, hoặc từ việc bắt đầu tại $\mathbf{u}_1$ thay vì $\mathbf{u}_0$.
:::

::: pitfall pit:eig-floating-binet
Trên máy tính, @eq:eig-binet cho các chữ số sai khi $k$ lớn. Một số kiểu double có khoảng 16 chữ số có nghĩa, và sai số làm tròn của $\varphi^k$ tăng theo $k$. Với độ chính xác kép, công thức đã làm tròn khớp với vòng lặp chính xác cho đến $k = 70$. Sau đó, giá trị sai đầu tiên phụ thuộc vào cách thư viện tính $\varphi^k$: với hàm lũy thừa của Python, nó xuất hiện tại $k = 71$, với hàm lũy thừa của Go, tại $k = 76$. Để có giá trị chính xác, hãy dùng hệ thức truy hồi hoặc các lũy thừa của $F$ với số tự nhiên.
:::

::: check chk:eig-recurrences
1. Viết $a_{k+2} = 3a_{k+1} - 2a_k$ dưới dạng $\mathbf{u}_{k+1} = A\mathbf{u}_k$, và tìm các trị riêng của $A$.
2. Giải hệ thức truy hồi của câu 1 với $a_0 = 1$ và $a_1 = 3$.
3. Trị riêng nào quyết định tốc độ tăng của các số Lucas $L_{k+2} = L_{k+1} + L_k$, $L_0 = 2$, $L_1 = 1$?
:::

---
title: Vật đơn vị
source: content/F14-monoidal-categories/01-monoidal-categories/03-mnct-unit.md
source_hash: "a9d06566"
translator: agent
reviewed_by: ""
---

Với các không gian vectơ, $\lambda_K$ và $\rho_K$ đều là ánh xạ $K \otimes K \to K$, $c \otimes d \mapsto cd$. Với các tập hợp, có hai cách đi từ $(1 \times A) \times B$ tới $A \times B$. Ta bỏ điểm đi ngay, hoặc ta dời các dấu ngoặc trước:
$$ ((\ast, a), b) \mapsto (a, b) , \qquad ((\ast, a), b) \mapsto (\ast, (a, b)) \mapsto (a, b) . $$
Các kết quả trùng nhau. Định nghĩa của phạm trù monoidal không có tiên đề nào về hai sự kiện này. Ta phải thêm một tiên đề, hay chúng là hệ quả?

## Vật đơn vị không làm mất gì

Để chứng minh một đẳng thức, ta sẽ nhân nó với $I$ rồi bỏ nhân tử này ở cuối.

::: lemma lem:mnct-cancel (Giản ước vật đơn vị)
Cho $f, g \colon A \to B$ là các cấu xạ của một phạm trù monoidal.

1. Nếu $1_I \otimes f = 1_I \otimes g$, thì $f = g$.
2. Nếu $f \otimes 1_I = g \otimes 1_I$, thì $f = g$.

Vậy các hàm tử $I \otimes -$ và $- \otimes I$ là trung thành.
:::

::: proof
Tính tự nhiên của $\lambda$ nói rằng $f \circ \lambda_A = \lambda_B \circ (1_I \otimes f)$. Vì $\lambda_A$ là một đẳng cấu, $f = \lambda_B \circ (1_I \otimes f) \circ \lambda_A^{-1}$. Vậy $1_I \otimes f$ xác định $f$. Với phần 2, dùng $\rho$ theo cùng cách.
:::

Với một vật $X$ ở chỗ của $I$, điều này sai. Trong phạm trù các $K$-không gian, lấy $X = 0$. Khi đó $1_X \otimes f = 0$ với mọi $f$.

## Định lý Kelly

::: theorem thm:mnct-kelly (Định lý Kelly về vật đơn vị)
Cho $A$ và $B$ là các vật của một phạm trù monoidal. Khi đó
$$ \lambda_{A \otimes B} \circ \alpha_{I, A, B} = \lambda_A \otimes 1_B , $$ {#eq:mnct-kelly-left}
$$ \rho_{A \otimes B} = (1_A \otimes \rho_B) \circ \alpha_{A, B, I} , $$ {#eq:mnct-kelly-right}
$$ \lambda_I = \rho_I . $$ {#eq:mnct-kelly-unit}
:::

Tam giác bỏ một vật đơn vị ở giữa, còn @eq:mnct-kelly-left bỏ một vật đơn vị ở đầu bên trái. Vậy ta đưa vật đơn vị vào giữa: ta nhân thêm một vật $X$ ở bên trái và dùng ngũ giác cho $X, I, A, B$, như trong @fig:mnct-kelly. Sau đó ta lấy $X = I$ và giản ước.

::: figure fig:mnct-kelly {fig=f14-mnct-kelly width=0.95}
Chứng minh đẳng thức thứ nhất của định lý Kelly. Các mũi tên bên ngoài tạo thành ngũ giác cho $X$, $I$, $A$ và $B$, với cách viết $XA$ cho $X \otimes A$. Hai vật ở bên trong không có vật đơn vị. Các mặt ghi "tam giác" giao hoán theo tiên đề tam giác, và các mặt ghi "tự nhiên" giao hoán theo tính tự nhiên của $\alpha$. Vậy mặt có dấu hỏi cũng giao hoán. Mặt đó là $1_X \otimes -$ áp dụng cho đẳng thức thứ nhất.
:::

::: proof
*Đẳng thức thứ nhất.* Cho $X$ là một vật bất kỳ. Ngũ giác cho $X, I, A, B$ là
$$ (1_X \otimes \alpha_{I, A, B}) \circ \alpha_{X, I \otimes A, B} \circ (\alpha_{X, I, A} \otimes 1_B) = \alpha_{X, I, A \otimes B} \circ \alpha_{X \otimes I, A, B} . $$ {#eq:mnct-kelly-pentagon}
Ta hợp thành cả hai vế với $1_X \otimes \lambda_{A \otimes B}$. Ở vế phải, ta tính
$$ \begin{aligned} (1_X \otimes \lambda_{A \otimes B}) \circ \alpha_{X, I, A \otimes B} \circ \alpha_{X \otimes I, A, B} &= (\rho_X \otimes 1_{A \otimes B}) \circ \alpha_{X \otimes I, A, B} \\ &= \alpha_{X, A, B} \circ ((\rho_X \otimes 1_A) \otimes 1_B) \\ &= \alpha_{X, A, B} \circ ((1_X \otimes \lambda_A) \otimes 1_B) \circ (\alpha_{X, I, A} \otimes 1_B) \\ &= (1_X \otimes (\lambda_A \otimes 1_B)) \circ \alpha_{X, I \otimes A, B} \circ (\alpha_{X, I, A} \otimes 1_B) . \end{aligned} $$
Bước thứ nhất là tam giác cho $X$ và $A \otimes B$. Bước thứ hai là tính tự nhiên của $\alpha$ đối với $\rho_X$, $1_A$ và $1_B$, với $1_{A \otimes B} = 1_A \otimes 1_B$. Bước thứ ba là tam giác cho $X$ và $A$, nhân với $1_B$. Bước cuối là tính tự nhiên của $\alpha$ đối với $1_X$, $\lambda_A$ và $1_B$.

Cả hai vế của đẳng thức mới bây giờ có đẳng cấu $\alpha_{X, I \otimes A, B} \circ (\alpha_{X, I, A} \otimes 1_B)$ ở ngoài cùng bên phải. Ta giản ước nó và được
$$ 1_X \otimes (\lambda_{A \otimes B} \circ \alpha_{I, A, B}) = 1_X \otimes (\lambda_A \otimes 1_B) . $$
Điều này đúng với mỗi $X$. Với $X = I$, phần 1 của @lem:mnct-cancel cho @eq:mnct-kelly-left.

*Đẳng thức thứ hai.* Ngũ giác cho $A, B, I, X$ là
$$ (1_A \otimes \alpha_{B, I, X}) \circ \alpha_{A, B \otimes I, X} \circ (\alpha_{A, B, I} \otimes 1_X) = \alpha_{A, B, I \otimes X} \circ \alpha_{A \otimes B, I, X} . $$
Ta hợp thành cả hai vế với $1_A \otimes (1_B \otimes \lambda_X)$. Ở vế phải, tính tự nhiên của $\alpha$ và tam giác cho $A \otimes B$ và $X$ cho
$$ \alpha_{A, B, X} \circ (1_{A \otimes B} \otimes \lambda_X) \circ \alpha_{A \otimes B, I, X} = \alpha_{A, B, X} \circ (\rho_{A \otimes B} \otimes 1_X) . $$
Ở vế trái, tam giác cho $B$ và $X$ rồi tính tự nhiên của $\alpha$ cho
$$ (1_A \otimes (\rho_B \otimes 1_X)) \circ \alpha_{A, B \otimes I, X} \circ (\alpha_{A, B, I} \otimes 1_X) = \alpha_{A, B, X} \circ \bigl( ((1_A \otimes \rho_B) \circ \alpha_{A, B, I}) \otimes 1_X \bigr) . $$
Ta giản ước $\alpha_{A, B, X}$ ở bên trái, lấy $X = I$ và dùng phần 2 của @lem:mnct-cancel. Kết quả là @eq:mnct-kelly-right.

*Đẳng thức thứ ba.* Tính tự nhiên của $\lambda$ đối với cấu xạ $\lambda_I \colon I \otimes I \to I$ nói rằng $\lambda_I \circ \lambda_{I \otimes I} = \lambda_I \circ (1_I \otimes \lambda_I)$. Vì $\lambda_I$ là một đẳng cấu, $\lambda_{I \otimes I} = 1_I \otimes \lambda_I$. Bây giờ dùng @eq:mnct-kelly-left với $A = B = I$, rồi dùng tam giác:
$$ \lambda_I \otimes 1_I = \lambda_{I \otimes I} \circ \alpha_{I, I, I} = (1_I \otimes \lambda_I) \circ \alpha_{I, I, I} = \rho_I \otimes 1_I . $$
Theo phần 2 của @lem:mnct-cancel, $\lambda_I = \rho_I$.
:::

Kelly chỉ ra điều này năm 1964 [@kelly1964]. Với chúng ta, nó có nghĩa là ít việc hơn: một ví dụ mới chỉ cần kiểm tra ngũ giác và tam giác, và không cần gì khác.

*Một lỗi hay gặp.* Với một vật $A$ khác, đẳng thức $\lambda_A = \rho_A$ không có nghĩa, vì $\lambda_A$ bắt đầu ở $I \otimes A$ còn $\rho_A$ bắt đầu ở $A \otimes I$.

## Có bao nhiêu vật đơn vị?

Một vị nhóm chỉ có một phần tử trung hòa, vì $e = e e' = e'$ với hai phần tử trung hòa bất kỳ. Với một phạm trù monoidal, cùng lập luận đó cho một đẳng cấu $I \cong I \otimes I' \cong I'$. Có bao nhiêu đẳng cấu kiểu này?

::: proposition prop:mnct-unit-unique (Vật đơn vị là duy nhất)
Cho $\mathcal{C}$ là một phạm trù với một hàm tử $\otimes$ và một phép kết hợp $\alpha$. Giả sử cả $(I, \lambda, \rho)$ và $(I', \lambda', \rho')$ đều làm cho nó thành một phạm trù monoidal. Khi đó có đúng một cấu xạ $u \colon I \to I'$ với $\lambda'_A \circ (u \otimes 1_A) = \lambda_A$ với mọi $A$. Nó là một đẳng cấu, và nó cũng thỏa mãn $\rho'_A \circ (1_A \otimes u) = \rho_A$ với mọi $A$.
:::

::: proof
*Tính duy nhất.* Với $A = I$, điều kiện nói rằng $u \otimes 1_I = \lambda_I'^{-1} \circ \lambda_I$. Theo @lem:mnct-cancel, có nhiều nhất một $u$ như thế.

*Sự tồn tại.* Đặt $u = \lambda_{I'} \circ \rho_I'^{-1} \colon I \to I \otimes I' \to I'$. Nó là một đẳng cấu. Điều kiện đối với $u$ tương đương với $\lambda'_A \circ (\lambda_{I'} \otimes 1_A) = \lambda_A \circ (\rho'_I \otimes 1_A)$, một đẳng thức giữa các ánh xạ $(I \otimes I') \otimes A \to A$. Nó đúng vì
$$ \begin{aligned} \lambda'_A \circ (\lambda_{I'} \otimes 1_A) &= \lambda'_A \circ \lambda_{I' \otimes A} \circ \alpha_{I, I', A} \\ &= \lambda_A \circ (1_I \otimes \lambda'_A) \circ \alpha_{I, I', A} = \lambda_A \circ (\rho'_I \otimes 1_A) . \end{aligned} $$
Các bước là @eq:mnct-kelly-left cho vật đơn vị $I$, tính tự nhiên của $\lambda$ đối với $\lambda'_A$, và tam giác cho vật đơn vị $I'$.

Điều kiện thứ hai tương đương với $\rho'_A \circ (1_A \otimes \lambda_{I'}) = \rho_A \circ (1_A \otimes \rho'_I)$ trên $A \otimes (I \otimes I')$. Ta hợp thành với đẳng cấu $\alpha_{A, I, I'}$. Vế trái trở thành $\rho'_A \circ (\rho_A \otimes 1_{I'})$ theo tam giác cho $I$. Vế phải trở thành $\rho_A \circ \rho'_{A \otimes I}$ theo @eq:mnct-kelly-right cho vật đơn vị $I'$. Hai vế này bằng nhau theo tính tự nhiên của $\rho'$ đối với $\rho_A$.
:::

Có thể có nhiều đẳng cấu $I \to I'$, cũng như có nhiều đẳng cấu $K \to K$. Chỉ một trong số đó tôn trọng $\lambda$.

::: check chk:mnct-unit
1. Trong chứng minh của @eq:mnct-kelly-left, ta dùng ở đâu việc $\alpha$ là một đẳng cấu?
2. Với một tập $I' = \{0\}$ có một phần tử, ánh xạ $u$ của @prop:mnct-unit-unique từ $I = \{\ast\}$ tới $I'$ là gì?
3. Cho $I = K$ với các ánh xạ thông thường, và cho $I' = K$ với $\lambda'(c \otimes v) = 2cv$ và $\rho'(v \otimes c) = 2cv$, trong đó $2 \neq 0$ trong $K$. Kiểm tra tam giác cho $I'$, và tìm $u$.
:::

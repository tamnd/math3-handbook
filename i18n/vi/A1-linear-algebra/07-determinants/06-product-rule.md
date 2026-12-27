---
title: Quy tắc tích
source: content/A1-linear-algebra/07-determinants/06-product-rule.md
source_hash: "bd14086b"
translator: agent
reviewed_by: ""
---

Định thức không tương thích với tổng (@pit:det-sum), nhưng nó tương thích với tích. Trước khi chứng minh điều này, ta trả lời câu hỏi đầu tiên của chương: những ma trận nào có định thức khác không?

## Ma trận khả nghịch

::: theorem thm:det-invertible (Định thức quyết định tính khả nghịch)
Ma trận vuông $A$ khả nghịch khi và chỉ khi $\det A \neq 0$.
:::

::: proof
Phép khử Gauss-Jordan đưa $A$ về dạng bậc thang rút gọn $R$ của nó, và theo @thm:det-elimination, $\det A$ bằng một số khác không nhân với $\det R$. Nếu $A$ khả nghịch thì $R = I$ theo @thm:invertible-elementary, và $\det A \neq 0$. Nếu $A$ không khả nghịch thì $R \neq I$, nên $R$ có một hàng bằng không và $\det R = 0$, do đó $\det A = 0$.
:::

::: lean thm:det-invertible
:::

Điều này bổ sung một khẳng định thứ tám vào danh sách của @thm:invertible-matrix: $A$ khả nghịch khi và chỉ khi $\det A \neq 0$. Ma trận có $\det A = 0$ được gọi là [suy biến]{.idx}.

Các hàng của $A$ cho một cách hiểu thứ hai. Nếu $\det A = 0$ thì hình hộp dựng trên các hàng bị dẹt, và ánh xạ $\mathbf{x} \mapsto A\mathbf{x}$ ép cả không gian vào một không gian nhỏ hơn, như @fig:singular-flat cho thấy. Đây là phép thử mà Chương 1 đã hứa cho $n$ vectơ $\mathbf{v}_1, \dots, \mathbf{v}_n$ trong $\mathbb{R}^n$: chúng sinh ra $\mathbb{R}^n$ khi và chỉ khi ma trận $A$ nhận các vectơ này làm cột có $\det A \neq 0$. Thật vậy, chúng sinh ra $\mathbb{R}^n$ khi và chỉ khi $A\mathbf{x} = \mathbf{b}$ có nghiệm với mọi $\mathbf{b}$, và với ma trận vuông, điều này xảy ra khi và chỉ khi dạng bậc thang của nó có $n$ phần tử trụ, tức là khi $A$ khả nghịch. Theo @prop:det-transpose, phép thử cũng dùng được khi các vectơ là hàng.

::: figure fig:singular-flat {fig=a1-singular-flat width=0.95}
Ma trận suy biến làm dẹt không gian. (a) Hình lập phương đơn vị. (b) Ảnh của nó qua $A = \begin{bmatrix} 1 & 0 & 1 \\ 0 & 1 & 1 \\ 0 & 1 & 1 \end{bmatrix}$, ma trận có cột thứ ba bằng tổng hai cột đầu, nên $\det A = 0$. Ảnh của hình lập phương là một hình lục giác phẳng trong mặt phẳng đi qua các cột, có thể tích 0.
:::

## Quy tắc tích

::: theorem thm:det-product (Quy tắc tích)
Với các ma trận $A$ và $B$ cỡ $n \times n$,
$$ \det(AB) = \det A \, \det B . $$
Nếu $A$ khả nghịch thì $\det(A^{-1}) = 1 / \det A$.
:::

::: proof
Trước hết cho $A = E$ là một ma trận sơ cấp. Theo @prop:row-operation-product, $EB$ nhận được từ $B$ bằng phép biến đổi hàng của $E$. Phép biến đổi này nhân định thức với $-1$, với $c$ hoặc với $1$, và theo @eq:det-elementary, số đó chính là $\det E$. Vậy $\det(EB) = \det E \det B$.

Bây giờ cho $A$ khả nghịch. Theo @thm:invertible-elementary, $A = E_1 E_2 \cdots E_k$ với các ma trận sơ cấp $E_i$. Áp dụng trường hợp đầu $k$ lần:
$$ \det(AB) = \det E_1 \det(E_2 \cdots E_k B) = \dots = \det E_1 \cdots \det E_k \det B . $$
Cũng các bước đó với $B = I$ cho $\det A = \det E_1 \cdots \det E_k$. Vậy $\det(AB) = \det A \det B$.

Cuối cùng, cho $A$ suy biến. Khi đó $AB$ cũng suy biến: nếu $AB$ có nghịch đảo $C$ thì $A(BC) = I$, và $A$ sẽ khả nghịch theo @thm:one-sided-inverse. Theo @thm:det-invertible, cả hai vế của quy tắc đều bằng 0.

Với nghịch đảo, $\det A \det A^{-1} = \det(AA^{-1}) = \det I = 1$.
:::

::: lean thm:det-product
:::

Nhìn bằng hình ảnh, quy tắc nói rằng các hệ số co giãn nhân với nhau. Ánh xạ $B$ nhân mọi diện tích với $|\det B|$, rồi $A$ nhân mọi diện tích với $|\det A|$. Vậy “trước hết $B$, sau đó $A$”, tức là $AB$ theo @thm:product-composition, nhân mọi diện tích với $|\det A| \, |\det B|$. @fig:product-rule minh họa điều này với hai ánh xạ của mặt phẳng. @sec:volume-scaling chứng minh rằng một ma trận nhân mọi diện tích với cùng một hệ số $|\det A|$, và điều đó làm cho cách hiểu này trở nên chính xác. Các dấu cũng nhân với nhau: hai ánh xạ lật mặt phẳng cho một ánh xạ không lật.

::: figure fig:product-rule {fig=a1-product-rule width=1.0}
Các hệ số co giãn nhân với nhau. (a) Hình vuông đơn vị, diện tích 1. (b) Ảnh của nó qua $B = \begin{bmatrix} 1 & 0.5 \\ 0 & 2 \end{bmatrix}$, diện tích $\det B = 2$. (c) Ảnh của hình đó qua $A = \begin{bmatrix} 1.5 & 0 \\ 0.5 & 1 \end{bmatrix}$, diện tích $\det A \det B = 1.5 \cdot 2 = 3$, chính là $\det(AB)$.
:::

## Hệ quả

Quy tắc này cho cùng lúc nhiều kết quả.

1. $\det(A^k) = (\det A)^k$ với mọi $k \ge 1$, và cả với $k$ âm khi $A$ khả nghịch.
2. $\det(AB) = \det(BA)$, dù nói chung $AB \neq BA$.
3. $\det(S^{-1}AS) = \det A$ với mọi $S$ khả nghịch. Theo @thm:change-of-basis, $S^{-1}AS$ là ma trận của cùng một ánh xạ trong một cơ sở khác, nên định thức thuộc về ánh xạ chứ không thuộc về cơ sở.
4. Nếu $PA = LU$ thì $\det P \det A = \det L \det U$. Ở đây $\det L = 1$, vì $L$ là ma trận tam giác có các số 1 trên đường chéo, và $\det P = \pm 1$. Đây lại là phương pháp của @sec:by-elimination.
5. Nếu $Q^{\mathsf T}Q = I$ thì $(\det Q)^2 = \det Q^{\mathsf T} \det Q = 1$, nên $\det Q = \pm 1$. Phép quay có $\det = 1$ còn phép đối xứng có $\det = -1$.

Chẳng hạn, ma trận có $A^2 = 0$ thì $(\det A)^2 = 0$, nên nó suy biến. Ma trận có $A^2 = A$ thì $\det A = 0$ hoặc $1$.

::: pitfall pit:product-square
Quy tắc tích dành cho các ma trận vuông cùng cỡ. Nếu $A$ cỡ $2 \times 3$ và $B$ cỡ $3 \times 2$ thì $AB$ cỡ $2 \times 2$ còn $BA$ cỡ $3 \times 3$, và hai định thức có thể khác nhau. Ma trận $BA$ có hạng không quá 2, nên $\det(BA) = 0$, trong khi $\det(AB)$ có thể là bất kỳ số nào. Cả $A$ lẫn $B$ đều không có định thức.
:::

::: check chk:product-rule
1. Hai ma trận cỡ $4 \times 4$ có $\det A = 3$ và $\det B = -2$. Tìm $\det(AB)$, $\det(A^{-1}B)$, $\det(A^{\mathsf T}B^2)$ và $\det(2A)$.
2. Chứng minh rằng $\det(A^{\mathsf T}A) \ge 0$ với mọi ma trận vuông $A$.
3. Có ma trận thực $3 \times 3$ nào thỏa mãn $A^2 = -I$ không? Hãy dùng định thức.
:::

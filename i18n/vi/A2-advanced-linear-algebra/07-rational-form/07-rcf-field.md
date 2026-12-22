---
title: Sự đồng dạng không phụ thuộc vào trường
source: content/A2-advanced-linear-algebra/07-rational-form/07-rcf-field.md
source_hash: "2d1843e7"
translator: agent
reviewed_by: ""
---

Một ma trận thực cũng là một ma trận phức. Hai ma trận thực có thể đồng dạng trên $\mathbb{C}$, với một ma trận phức $S$. Chúng có đồng dạng trên $\mathbb{R}$, với một $S$ thực, hay không? Dạng Jordan không trả lời trực tiếp được câu hỏi này, vì nó nằm trên $\mathbb{C}$. Các nhân tử bất biến trả lời ngay.

::: theorem thm:rcf-field-independent (Sự đồng dạng không phụ thuộc vào trường)
Cho $F \subseteq K$ là các trường, và cho $A$ và $B$ là các ma trận cỡ $n \times n$ trên $F$.

1. Các nhân tử bất biến của $A$ trên $K$ chính là các nhân tử bất biến của nó trên $F$.
2. Nếu $A$ và $B$ đồng dạng trên $K$ thì chúng đồng dạng trên $F$.
3. Đa thức tối tiểu của $A$ là như nhau trên $F$ và trên $K$.
:::

::: proof
1. Chạy @alg:rcf-smith trên $xI - A$ trên $F[x]$. Mỗi phép biến đổi cũng là một phép biến đổi sơ cấp trên $K[x]$, vì $F[x] \subseteq K[x]$. Kết quả là một ma trận ở dạng Smith, với các phần tử trong $F[x]$, tương đương với $xI - A$ trên $K[x]$. Theo tính duy nhất trong @thm:rcf-smith-form trên $K$, nó là dạng Smith trên $K$.
2. Nếu $A$ và $B$ đồng dạng trên $K$, chúng có cùng các nhân tử bất biến trên $K$ theo @thm:rcf-similarity trên $K$. Theo phần 1, chúng có cùng các nhân tử bất biến trên $F$. Theo @thm:rcf-similarity trên $F$, chúng đồng dạng trên $F$.
3. $m_A$ là nhân tử bất biến cuối cùng, theo @thm:rcf-rational-form.
:::

::: lean thm:rcf-field-independent
:::

Chứng minh không bao giờ dựng một ma trận $S$ trên $F$ từ ma trận trên $K$. Nó so sánh các bất biến mà cả hai trường tính theo cùng một cách. Cũng có một chứng minh trực tiếp cho $F = \mathbb{R}$ và $K = \mathbb{C}$: viết $S = S_1 + i S_2$ với $S_1, S_2$ thực, và tìm một số thực $t$ sao cho $S_1 + t S_2$ khả nghịch.

::: example ex:rcf-field-rotation (Hai phép quay một phần tư vòng)
Cho $A = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$ và $B = \begin{bmatrix} 1 & -2 \\ 1 & -1 \end{bmatrix}$. Trên $\mathbb{C}$, cả hai có các trị riêng $i$ và $-i$, nên cả hai đồng dạng với $\operatorname{diag}(i, -i)$, và đồng dạng với nhau. Trên $\mathbb{Q}$, cả hai có $\chi = x^2 + 1$ và không có trị riêng. Vì $\chi$ có bậc $2$ và không có nghiệm, $m = \chi$, nên mỗi ma trận có một nhân tử bất biến là $x^2 + 1$. Vậy $A$ và $B$ đồng dạng trên $\mathbb{Q}$. Vectơ cyclic $e_1$ của $B$ cho $S = [e_1 \; Be_1] = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ với $S^{-1} B S = C(x^2 + 1) = A$.
:::

Vậy câu hỏi "$A$ và $B$ có đồng dạng không?" có một câu trả lời duy nhất, trong trường nhỏ nhất chứa các phần tử của chúng. Với các ma trận nguyên, trường này là $\mathbb{Q}$, nơi số học là chính xác. Đây là lý do gói `examples/A2/smith` làm việc trên $\mathbb{Q}$ chứ không trên các số dấu phẩy động. Mục 6.6 đã chỉ ra rằng dấu phẩy động không cho dạng Jordan một cách tin cậy. Dạng chính tắc hữu tỉ tính được chính xác trên $\mathbb{Q}$, từ các phần tử của $A$.

@thm:rcf-field-independent cũng giải thích một sự kiện ở Chương 6. Một ma trận thực và dạng Jordan thực của nó (@def:jor-real-form) đồng dạng trên $\mathbb{C}$, vì chúng có cùng dạng Jordan phức. Vậy chúng đồng dạng trên $\mathbb{R}$.

::: example ex:rcf-field-finite (Một ma trận trên $\mathbb{F}_2$)
Trên $\mathbb{F}_2$, cho $A = \begin{bmatrix} 1 & 1 \\ 1 & 0 \end{bmatrix}$. Khi đó $\chi_A = x^2 + x + 1$, không có nghiệm trong $\mathbb{F}_2$: $0 + 0 + 1 = 1$ và $1 + 1 + 1 = 1$. Vậy $x^2 + x + 1$ bất khả quy, $m_A = \chi_A$, và dạng chính tắc hữu tỉ là $C(x^2 + x + 1) = \begin{bmatrix} 0 & 1 \\ 1 & 1 \end{bmatrix}$, vì $-1 = 1$ trong $\mathbb{F}_2$. Dạng Jordan của $A$ cần trường $\mathbb{F}_4$, nơi $x^2 + x + 1$ có hai nghiệm. Dạng chính tắc hữu tỉ vẫn ở trong $\mathbb{F}_2$.
:::

Điều thay đổi theo trường là sự phân tích các nhân tử bất biến. Vậy các ước sơ cấp phụ thuộc vào trường (@pit:rcf-elementary-field), và dạng Jordan chỉ tồn tại trên một trường mà ở đó $\chi_A$ tách thành các nhân tử bậc nhất. Các nhân tử bất biến là phần cấu trúc mà mọi trường đều thấy.

::: check chk:rcf-field
1. Hai ma trận trên $\mathbb{Q}$ có cùng dạng Jordan trên $\mathbb{C}$. Chúng có đồng dạng trên $\mathbb{Q}$ không?
2. $\begin{bmatrix} 0 & 2 \\ 1 & 0 \end{bmatrix}$ có đồng dạng trên $\mathbb{R}$ với $\operatorname{diag}(\sqrt{2}, -\sqrt{2})$ không? Nó có đồng dạng trên $\mathbb{Q}$ với một ma trận chéo trên $\mathbb{Q}$ không?
:::

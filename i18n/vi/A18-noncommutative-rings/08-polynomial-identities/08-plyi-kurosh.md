---
title: "Bài toán Kurosh"
source: content/A18-noncommutative-rings/08-polynomial-identities/08-plyi-kurosh.md
source_hash: "312f560f"
translator: agent
reviewed_by: ""
---

Một PI-đại số hữu hạn sinh mà mọi phần tử đều đại số thì có chiều hữu hạn, và một PI-đại số hữu hạn sinh và nil thì lũy linh. Khi không có đồng nhất thức, cả hai mệnh đề đều sai.

Nhắc lại từ @sec:plyi-shirshov rằng một phần tử $c$ của một $k$-đại số có đơn vị là đại số trên $k$ nếu $g(c) = 0$ với một $g \in k[t]$ khác không. Đại số đó được gọi là đại số nếu mỗi phần tử của nó đều là đại số. Một đại số có chiều hữu hạn là đại số: các lũy thừa $1, c, c^2, \dots$ phụ thuộc tuyến tính. **Bài toán Kurosh** hỏi về mệnh đề đảo: nếu một đại số hữu hạn sinh có mọi phần tử đều là đại số, thì đại số đó có nhất thiết có chiều hữu hạn không?

## Câu trả lời cho các PI-đại số

Một đại số $N$ không có đơn vị được sinh bởi $y_1, \dots, y_q$ nếu các tích $y_{i_1} \cdots y_{i_l}$ với $l \geq 1$ sinh $N$. Ta ghép thêm một phần tử đơn vị vào $N$: cho $N^1 = k \oplus N$, với tích
$$ (\alpha, u)(\beta, v) = (\alpha \beta, \ \alpha v + \beta u + uv) . $$
Đây là một $k$-đại số với phần tử đơn vị $(1, 0)$, và $N = \{ (0, u) \}$ là một iđêan của $N^1$. Nếu $N$ được sinh bởi $y_1, \dots, y_q$, thì $N^1$ được sinh bởi cùng các phần tử đó như một đại số có đơn vị.

::: proposition prop:plyi-kurosh (Bài toán Kurosh cho các PI-đại số) {lean="none: Mathlib has no polynomial identities"}
Cho $k$ là một trường.

1. Cho $A$ là một $k$-đại số hữu hạn sinh có đơn vị, là đại số và thỏa một đồng nhất thức đa thức. Khi đó $\dim_k A$ hữu hạn.
2. Cho $N$ là một $k$-đại số hữu hạn sinh, có hoặc không có đơn vị, là nil và thỏa một đồng nhất thức đa thức. Khi đó $\dim_k N$ hữu hạn, và $N$ lũy linh.
:::

::: proof
1. Giá trị của mọi từ theo các phần tử sinh là các phần tử của $A$, nên chúng là đại số. Vậy @thm:plyi-shirshov áp dụng được.

2. Nếu $N$ có đơn vị, thì $1$ lũy linh, nên $N = 0$. Vậy giả sử $N$ không có đơn vị, và cho $f \in k\langle x_1, \dots, x_n \rangle$ là một đồng nhất thức của $N$. Hạng tử tự do của $f$ bằng $0$ theo @def:plyi-identity.

*Một đồng nhất thức của $N^1$.* Cho $\varphi : k\langle x_1, \dots, x_n \rangle \to k\langle x_1, \dots, x_{2n} \rangle$ là đồng cấu với $\varphi(x_i) = x_{2i-1} x_{2i} - x_{2i} x_{2i-1}$, và đặt $f' = \varphi(f)$. Với một từ $w = x_{i_1} \cdots x_{i_l}$, đa thức $\varphi(w)$ là một tổng có dấu của $2^l$ từ khác nhau. Mỗi từ đó gồm $l$ khối hai chữ cái, và khối ở vị trí $t$ là $x_{2i_t - 1} x_{2i_t}$ hoặc $x_{2i_t} x_{2i_t - 1}$. Một khối xác định chỉ số $i_t$. Vậy một từ trong $\varphi(w)$ xác định $w$, và các đa thức $\varphi(w)$ với các từ $w$ khác nhau không có từ chung nào. Do đó $f' \neq 0$, và hạng tử tự do của $f'$ bằng $0$. Trong $N^1$,
$$ (\alpha, u)(\beta, v) - (\beta, v)(\alpha, u) = (0, \ uv - vu) \in N . $$
Vậy mọi giá trị của $f'$ trên $N^1$ là một giá trị của $f$ trên $N$, và $N^1$ thỏa $f'$.

*Chiều hữu hạn.* Cho $N$ được sinh bởi $y_1, \dots, y_q$. Một từ độ dài $l \geq 1$ theo các $y_i$ nằm trong $N$. Từ đó lũy linh, nên là đại số, với $g = t^s$ với một $s$ nào đó. Vậy @thm:plyi-shirshov áp dụng được cho $N^1$, và $\dim_k N^1$ hữu hạn.

*Tính lũy linh.* Iđêan $N$ của $N^1$ là nil, nên $N$ nằm trong căn Jacobson $J(N^1)$ theo A6, @prop:jrad-nil-in-radical. Các iđêan trái của $N^1$ là các không gian con của một không gian có chiều hữu hạn, nên $N^1$ là Artin trái. Theo A6, @thm:jrad-artinian-nilpotent, $J(N^1)$ lũy linh. Vậy $N$ lũy linh.
:::

::: example ex:plyi-not-finitely-generated (Cần hữu hạn phần tử sinh)
Iđêan $I$ của @ex:plyi-nil-not-nilpotent là một đại số nil không có đơn vị. Đại số này giao hoán, nên nó thỏa $s_2$. Nó không lũy linh. Vậy theo phần 2 của @prop:plyi-kurosh, nó không hữu hạn sinh. Điều này cũng thấy được trực tiếp: hữu hạn phần tử của $I$ chỉ dùng $x_1, \dots, x_n$ với một $n$ nào đó, và $x_{n+1}$ không nằm trong đại số mà chúng sinh ra.
:::

## Câu trả lời của Golod trong trường hợp tổng quát

Khi không có đồng nhất thức, câu trả lời cho bài toán Kurosh là không. Ta phát biểu kết quả này mà không chứng minh.

::: theorem thm:plyi-golod (Golod) {lean="none: stated without proof; Mathlib has no nil algebras of this kind"}
Cho $k$ là một trường và $q \geq 2$ là một số nguyên. Khi đó có một $k$-đại số kết hợp không có đơn vị, được sinh bởi $q$ phần tử, là nil và có chiều vô hạn [@ershov2012, Theorem 2.4].
:::

Cho $N$ là một đại số như vậy. Theo phần 2 của @prop:plyi-kurosh, $N$ không thỏa đồng nhất thức đa thức nào. Đại số $N^1$ được sinh bởi $q$ phần tử và có chiều vô hạn. $N^1$ là đại số: với $c = (\alpha, u)$ mà $u^s = 0$, ta có $(c - \alpha)^s = (0, u^s) = 0$. Vậy $N^1$ là một phản ví dụ cho bài toán Kurosh. @sec:divr-next bàn về câu hỏi tương tự cho các vành chia.

::: check chk:plyi-kurosh

1. Cho $N$ là đại số các ma trận tam giác trên ngặt cỡ $n \times n$ trên $k$. Chỉ ra rằng $N$ là nil và $N^n = 0$. $N$ thỏa đồng nhất thức nào có bậc nhỏ?
2. Chỉ ra rằng ánh xạ $\varphi$ trong chứng minh của @prop:plyi-kurosh biến $x_1^2$ thành một tổng có dấu của bốn từ, và liệt kê các từ đó.
3. Vì sao đại số $N^1$ sau @thm:plyi-golod không mâu thuẫn với @thm:plyi-shirshov?
:::

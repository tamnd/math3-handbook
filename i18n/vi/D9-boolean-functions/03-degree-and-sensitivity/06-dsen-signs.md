---
title: "Một hình lập phương có dấu"
source: content/D9-boolean-functions/03-degree-and-sensitivity/06-dsen-signs.md
source_hash: "8869fd6a"
translator: agent
reviewed_by: ""
---

Ma trận kề của $Q_n$ có các trị riêng $n - 2k$ với $k = 0, \dots, n$, và giá trị $n - 2k$ có bội $\binom{n}{k}$ (@exr:dsen-adjacency). Ít nhất một nửa số trị riêng, đếm cả bội, không lớn hơn $0$, nên chỉ có ít trị riêng lớn. Ý tưởng của Huang là đặt một dấu lên mỗi cạnh. Với các dấu thích hợp, bình phương của ma trận bằng $n$ lần ma trận đơn vị, và khi đó mỗi trị riêng bằng $\sqrt{n}$ hoặc $-\sqrt{n}$. Một nửa số trị riêng bằng $\sqrt{n}$, và @sec:dsen-huang cần chính nửa này.

## Ma trận

Ta đánh số các điểm của $\{-1, 1\}^n$. Điểm $x$ nhận số $u = \sum_{j=1}^n u_j 2^{j-1}$, trong đó $u_j = 1$ nếu $x_j = -1$ và $u_j = 0$ nếu $x_j = 1$. Vậy các số $0, \dots, 2^{n-1} - 1$ là các điểm có $x_n = 1$, theo cùng thứ tự như các điểm của $\{-1, 1\}^{n-1}$. Nửa còn lại có $x_n = -1$. Các hàng và các cột của những ma trận dưới đây mang các số này.

Gọi $A_1$ là ma trận có các hàng $(0, 1)$ và $(1, 0)$. Với $n \ge 2$, đặt

$$ A_n = \begin{pmatrix} A_{n-1} & I \\ I & -A_{n-1} \end{pmatrix} , $$ {#eq:dsen-signed}

trong đó $I$ là ma trận đơn vị cỡ $2^{n-1}$.

::: lemma lem:dsen-signed-matrix (Ma trận có dấu của Huang) {lean="none: planned for Math3/D9/Ch03Sensitivity.lean, which is not written yet"}
Cho $n \ge 1$. Ma trận $A_n$ là ma trận đối xứng. Phần tử của nó tại $(u, v)$ bằng $0$, trừ khi $u$ và $v$ là số của hai đỉnh kề nhau trong $Q_n$. Nếu hai đỉnh đó khác nhau ở tọa độ $i$ thì phần tử bằng $(-1)^{u_{i+1} + \dots + u_n}$. Hơn nữa $A_n^2 = nI$. Vậy $A_n$ có trị riêng $\sqrt{n}$ với bội $2^{n-1}$ và trị riêng $-\sqrt{n}$ với bội $2^{n-1}$.
:::

::: proof
Kế hoạch: quy nạp theo $n$ qua các khối của @eq:dsen-signed chứng minh ba khẳng định đầu. Sau đó bình phương xác định các trị riêng, và vết xác định số lần xuất hiện của mỗi trị riêng.

Với $n = 1$, mọi khẳng định về các phần tử đều đúng, và $A_1^2 = I$. Cho $n \ge 2$ và giả sử các khẳng định đúng với $n - 1$. Chuyển vị của @eq:dsen-signed có các khối $A_{n-1}^{\mathsf{T}}$, $I$, $I$ và $-A_{n-1}^{\mathsf{T}}$, nên $A_n$ là ma trận đối xứng.

Bây giờ xét các phần tử. Viết $u = u' + 2^{n-1} u_n$ với $u' < 2^{n-1}$, và viết $v$ theo cùng cách.

- Nếu $u_n = v_n = 0$ thì phần tử là phần tử của $A_{n-1}$ tại $(u', v')$. Hai điểm có $x_n = 1$ kề nhau trong $Q_n$ khi và chỉ khi hai điểm gồm $n - 1$ tọa độ đầu của chúng kề nhau trong $Q_{n-1}$. Nếu chúng khác nhau ở $i < n$ thì dấu $(-1)^{u_{i+1} + \dots + u_n}$ có $u_n = 0$, nên nó là dấu của $A_{n-1}$.
- Nếu $u_n = v_n = 1$ thì phần tử là số đối của phần tử của $A_{n-1}$ tại $(u', v')$. Lúc này $u_n = 1$ cộng thêm $1$ vào số mũ, và việc này đổi dấu.
- Nếu $u_n \ne v_n$ thì phần tử là phần tử của $I$ tại $(u', v')$. Nó bằng $1$ khi $u' = v'$, tức là khi hai điểm chỉ khác nhau ở tọa độ $n$, và bằng $0$ trong trường hợp ngược lại. Với $i = n$, số mũ là một tổng rỗng, nên dấu là $+1$.

Bình phương là một tích của các khối:

$$ A_n^2 = \begin{pmatrix} A_{n-1}^2 + I & A_{n-1} - A_{n-1} \\ A_{n-1} - A_{n-1} & I + A_{n-1}^2 \end{pmatrix} = \begin{pmatrix} nI & 0 \\ 0 & nI \end{pmatrix} , $$

theo $A_{n-1}^2 = (n - 1) I$.

Cuối cùng là các trị riêng. Ma trận $A_n$ là ma trận thực đối xứng, nên theo @thm:spectral-real nó có $2^n$ trị riêng thực, đếm cả bội. Nếu $A_n v = \lambda v$ với $v \ne 0$ thì $n v = A_n^2 v = \lambda^2 v$, nên $\lambda = \sqrt{n}$ hoặc $\lambda = -\sqrt{n}$. Gọi $a$ và $b$ là bội của hai trị riêng này, nên $a + b = 2^n$. Đường chéo của $A_n$ bằng $0$, nên theo @thm:trace-det-eigenvalues ta được $0 = \operatorname{tr} A_n = (a - b) \sqrt{n}$. Vì $n \ge 1$, đẳng thức này cho $a = b = 2^{n-1}$.
:::

## Các dấu trên các hình vuông

Mỗi hình vuông của $Q_n$ có một số lẻ cạnh mang dấu $-1$. Lấy $u$ và $w$ có khoảng cách 2 trong $Q_n$. Có hai đường đi $u, v, w$ độ dài 2 giữa chúng, và phần tử của $A_n^2$ tại $(u, w)$ là tổng của hai tích các dấu dọc theo hai đường đi này. Phần tử này bằng $0$, nên hai tích là $1$ và $-1$. Tích của bốn dấu của hình vuông bằng $-1$. @fig:dsen-signs cho thấy điều này với $n = 3$.

::: figure fig:dsen-signs {fig=d9-dsen-signs width=0.55}
Hình lập phương $Q_3$ với các dấu của $A_3$ trên các cạnh. Một cạnh nét liền có dấu $+1$, và một cạnh nét đứt có dấu $-1$. Mỗi đỉnh mang số $u$ của nó. Mặt $x_3 = -1$ có ba cạnh nét đứt, và mỗi mặt trong năm mặt còn lại có một cạnh nét đứt.
:::

::: example ex:dsen-a2-a3 (Các ma trận $A_2$ và $A_3$)
Với $n = 2$, các điểm $0, 1, 2, 3$ là $(1, 1)$, $(-1, 1)$, $(1, -1)$ và $(-1, -1)$, và

$$ A_2 = \begin{pmatrix} 0 & 1 & 1 & 0 \\ 1 & 0 & 0 & 1 \\ 1 & 0 & 0 & -1 \\ 0 & 1 & -1 & 0 \end{pmatrix} , \qquad A_2^2 = \begin{pmatrix} 2 & 0 & 0 & 0 \\ 0 & 2 & 0 & 0 \\ 0 & 0 & 2 & 0 \\ 0 & 0 & 0 & 2 \end{pmatrix} . $$

Hãy tự tay kiểm tra một phần tử của bình phương. Hàng 1 và hàng 4 là $(0, 1, 1, 0)$ và $(0, 1, -1, 0)$, và tích của chúng là $1 - 1 = 0$. Hình vuông $0, 1, 3, 2$ có các dấu $+1, +1, -1, +1$, tức là có đúng một dấu trừ. Nếu không có dấu đó, phần tử sẽ bằng $2$, và đây là lý do bình phương của ma trận kề thông thường không phải là một bội của $I$.

Với $n = 3$, các khối của @eq:dsen-signed cho

$$ A_3 = \begin{pmatrix} 0 & 1 & 1 & 0 & 1 & 0 & 0 & 0 \\ 1 & 0 & 0 & 1 & 0 & 1 & 0 & 0 \\ 1 & 0 & 0 & -1 & 0 & 0 & 1 & 0 \\ 0 & 1 & -1 & 0 & 0 & 0 & 0 & 1 \\ 1 & 0 & 0 & 0 & 0 & -1 & -1 & 0 \\ 0 & 1 & 0 & 0 & -1 & 0 & 0 & -1 \\ 0 & 0 & 1 & 0 & -1 & 0 & 0 & 1 \\ 0 & 0 & 0 & 1 & 0 & -1 & 1 & 0 \end{pmatrix} . $$

Mỗi hàng có ba phần tử khác không, mỗi phần tử ứng với một đỉnh kề. Hai hàng khác nhau có chung không quá hai cột có phần tử khác không, và khi đó hai tích có dấu ngược nhau. Ví dụ, hàng 2 và hàng 5 (các số $1$ và $4$) có chung các cột $0$ và $5$, với các tích $1 \cdot 1 = 1$ và $1 \cdot (-1) = -1$. Vậy $A_3^2 = 3I$, và $A_3$ có các trị riêng $\sqrt{3}$ và $-\sqrt{3}$, mỗi trị riêng bốn lần. Bổ đề dự đoán dấu của cạnh từ $4$ đến $6$: hai đỉnh này khác nhau ở tọa độ $2$, và $u_3 = 1$ với $u = 4$, nên dấu là $-1$.
:::

::: check chk:dsen-signs

1. Trong $A_3$, tìm dấu của cạnh giữa các số $5$ và $7$ bằng công thức của @lem:dsen-signed-matrix, và so sánh với ma trận.
2. Các trị riêng của $A_4$ là gì, và mỗi trị riêng xuất hiện bao nhiêu lần?
3. Chỉ ra rằng $(\sqrt{2}, 1, 1, 0)$ là một vectơ riêng của $A_2$, còn $(1 + \sqrt{2}, 1, 1, 0)$ thì không.
:::

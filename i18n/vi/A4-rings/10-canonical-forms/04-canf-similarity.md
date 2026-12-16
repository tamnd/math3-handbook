---
title: Tính đồng dạng
source: content/A4-rings/10-canonical-forms/04-canf-similarity.md
source_hash: "fcf08a64"
translator: agent
reviewed_by: ""
---

A2 đã kiểm tra tính đồng dạng bằng dạng Smith của $xI - A$ (@thm:rcf-similarity). Môđun $V_A$ giải thích vì sao phép kiểm tra đúng: một phép đổi cơ sở không đổi môđun, và môđun xác định các nhân tử bất biến của nó.

::: theorem thm:canf-similarity (Đồng dạng là đẳng cấu môđun)
Cho $A$ và $B$ là các ma trận cỡ $n \times n$ trên một trường $F$. Các điều sau tương đương:

1. $A$ và $B$ đồng dạng trên $F$;
2. $V_A \cong V_B$ như các $F[x]$-môđun;
3. $xI - A$ và $xI - B$ tương đương trên $F[x]$ (@def:snf-equivalent);
4. $xI - A$ và $xI - B$ có cùng dạng chuẩn Smith;
5. $A$ và $B$ có cùng các nhân tử bất biến.
:::

::: proof
1 và 2. Cho $\varphi: V_B \to V_A$ là một ánh xạ, và cho $S$ là ma trận của nó trong các cơ sở chuẩn, sao cho $\varphi(v) = Sv$. Ánh xạ $\varphi$ là một đồng cấu $F[x]$-môđun khi và chỉ khi nó $F$-tuyến tính và $\varphi(Bv) = A\varphi(v)$ với mọi $v$, tức là $SB = AS$. Nó là song ánh khi và chỉ khi $S$ khả nghịch. Vậy một đẳng cấu $V_B \to V_A$ cũng chính là một $S$ khả nghịch với $B = S^{-1}AS$.

2 và 5. Theo @thm:canf-rational, $V_A$ có các nhân tử bất biến của $A$ làm các nhân tử bất biến của nó với tư cách môđun, và điều tương tự đúng với $B$. Theo @thm:snf-uniqueness, hai môđun xoắn hữu hạn sinh đẳng cấu khi và chỉ khi chúng có cùng các nhân tử bất biến.

3, 4 và 5. Các ma trận tương đương có cùng dạng chuẩn Smith, theo @prop:snf-minors. Các ma trận có cùng dạng chuẩn Smith $D$ đều tương đương với $D$, nên tương đương với nhau. Dạng chuẩn Smith của $xI - A$ là $\operatorname{diag}(1, \dots, 1, d_1, \dots, d_s)$ với $n - s$ số một, nên nó được xác định bởi các nhân tử bất biến và cỡ $n$.
:::

Ta gọi các nhân tử bất biến $d_1, \dots, d_s$ của $A$ là **các bất biến đồng dạng** của nó. Định lý nói rằng chúng tạo thành một danh sách đầy đủ các bất biến cho tính đồng dạng. Hai ma trận đồng dạng khi và chỉ khi danh sách của chúng trùng nhau, và mỗi danh sách $d_1 \mid \dots \mid d_s$ các đa thức đơn khởi có bậc ít nhất $1$ với $\deg d_1 + \dots + \deg d_s = n$ đều xuất hiện, là danh sách của $C(d_1) \oplus \dots \oplus C(d_s)$. Vậy các lớp đồng dạng của các ma trận cỡ $n \times n$ trên $F$ tương ứng một đối một với các danh sách như vậy.

Đa thức đặc trưng và đa thức tối tiểu không đủ. Chúng là $d_1 \cdots d_s$ và $d_s$ (@sec:canf-cayley-hamilton), và các danh sách khác nhau có thể có chung cả hai.

::: example ex:canf-similar-pair (Cùng các đa thức, không đồng dạng)
Cho $N_1 = J_2(0) \oplus J_2(0)$ và $N_2 = J_2(0) \oplus J_1(0) \oplus J_1(0)$, cỡ $4$. Cả hai có $\chi = x^4$ và $m = x^2$. Khối $xI - J_2(0) = \begin{pmatrix} x & -1 \\ 0 & x \end{pmatrix}$ có phần tử khả nghịch $-1$ và định thức $x^2$, nên nó tương đương với $\operatorname{diag}(1, x^2)$. Vậy các dạng chuẩn Smith là
$$ xI - N_1 \approx \operatorname{diag}(1, 1, x^2, x^2), \qquad xI - N_2 \approx \operatorname{diag}(1, x, x, x^2) . $$
Các nhân tử bất biến $x^2, x^2$ và $x, x, x^2$ khác nhau, nên $N_1$ và $N_2$ không đồng dạng. Hạng cũng cho thấy điều đó: $N_1$ có hạng $2$ và $N_2$ có hạng $1$. @fig:canf-similar-pair vẽ hai ma trận.
:::

::: figure fig:canf-similar-pair {fig=a4-canf-similar-pair width=0.9}
Các ma trận $N_1$ và $N_2$ của @ex:canf-similar-pair, có cùng đa thức đặc trưng $x^4$ và cùng đa thức tối tiểu $x^2$. Bên trái: $N_1$ và dạng chuẩn Smith của $xI - N_1$. Bên phải: $N_2$ và dạng chuẩn Smith của $xI - N_2$. Các đường chéo khác nhau, nên hai ma trận không đồng dạng.
:::

Một ma trận trên $F$ cũng là một ma trận trên mỗi trường lớn hơn $E$. Tính đồng dạng trên $E$ cho phép nhiều ma trận $S$ hơn, nên nó có thể gộp các lớp phân biệt trên $F$. Nó không làm vậy.

::: proposition prop:canf-field-extension (Tính đồng dạng không phụ thuộc vào trường)
Cho $F \subseteq E$ là các trường, và cho $A$ và $B$ là các ma trận cỡ $n \times n$ trên $F$.

1. Dạng chuẩn Smith của $xI - A$ trên $E[x]$ là dạng chuẩn Smith của nó trên $F[x]$. Vậy $A$ có cùng các nhân tử bất biến trên $F$ và trên $E$.
2. $A$ và $B$ đồng dạng trên $E$ khi và chỉ khi chúng đồng dạng trên $F$.
:::

::: proof
1. Cho $D = P(xI - A)Q$ là dạng chuẩn Smith trên $F[x]$, với $P$ và $Q$ khả nghịch trên $F[x]$. Nghịch đảo của $P$ và $Q$ có các phần tử trong $F[x] \subseteq E[x]$, nên $P$ và $Q$ cũng khả nghịch trên $E[x]$. Các phần tử trên đường chéo của $D$ đơn khởi, và mỗi phần tử chia hết phần tử tiếp theo trong $F[x]$, nên cũng trong $E[x]$. Vậy $D$ là một dạng chuẩn Smith của $xI - A$ trên $E[x]$. Theo @prop:snf-minors, nó là dạng duy nhất có các phần tử đơn khởi.

2. Nếu $A$ và $B$ đồng dạng trên $F$, chúng đồng dạng trên $E$ với cùng $S$. Ngược lại, nếu chúng đồng dạng trên $E$, thì theo @thm:canf-similarity trên $E$, chúng có cùng các nhân tử bất biến trên $E$. Theo phần 1, đó là các nhân tử bất biến của chúng trên $F$, và @thm:canf-similarity trên $F$ cho thấy chúng đồng dạng trên $F$.
:::

Đây là @thm:rcf-field-independent của A2. Chứng minh không cho ma trận $S$ nào trên $F$. Nó chỉ ra rằng có một ma trận như vậy, vì cả hai ma trận đều đồng dạng với cùng một dạng hữu tỉ trên $F$, và dạng hữu tỉ đến từ một phép tính trên $F$.

::: example ex:canf-field-extension (Hai ma trận thực)
Cho
$$ A = \begin{pmatrix} 1 & -1 \\ 1 & 1 \end{pmatrix}, \qquad B = \begin{pmatrix} 0 & -2 \\ 1 & 2 \end{pmatrix} = C(x^2 - 2x + 2) . $$
Cả hai có vết $2$ và định thức $2$, nên $\chi_A = \chi_B = x^2 - 2x + 2$. Đa thức này có các nghiệm $1 \pm i$, nên nó bất khả quy trên $\mathbb{R}$. Một ma trận cỡ $2 \times 2$ có đa thức đặc trưng bất khả quy $\chi$ có một nhân tử bất biến duy nhất $\chi$, vì $d_1 \mid d_2$ và $d_1 d_2 = \chi$ buộc $d_1 = 1$. Vậy $A$ và $B$ đồng dạng trên $\mathbb{R}$, và thực ra trên $\mathbb{Q}$. Trên $\mathbb{C}$, cả hai đều đồng dạng với $\operatorname{diag}(1 + i, 1 - i)$. @sec:canf-jordan quay lại cặp này.
:::

::: check chk:canf-similarity
1. $\begin{pmatrix} 2 & 1 \\ 0 & 2 \end{pmatrix}$ và $\begin{pmatrix} 2 & 0 \\ 1 & 2 \end{pmatrix}$ có đồng dạng trên $\mathbb{Q}$ không? Dùng các nhân tử bất biến.
2. Cho các bất biến đồng dạng của $\operatorname{diag}(1, 2, 2)$.
3. Hai ma trận cỡ $3 \times 3$ có cùng đa thức đặc trưng và cùng đa thức tối tiểu. Chúng có nhất thiết đồng dạng không?
:::

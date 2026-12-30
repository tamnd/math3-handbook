---
title: "Dạng toàn phương và các sơ đồ con"
source: content/A20-kac-moody-algebras/01-generalized-cartan-matrices/05-gcmx-forms.md
source_hash: "ff624efa"
translator: agent
reviewed_by: ""
---

Hai công cụ giúp ta tính được kiểu. Công cụ thứ nhất so sánh một ma trận với các ma trận con của nó và với các ma trận có phần tử nhỏ hơn. Công cụ thứ hai là ma trận đối xứng $B$ của @sec:gcmx-symmetrizable, đọc như một [[quadratic-form|dạng toàn phương]].

## Phần tử nhỏ hơn, ít đỉnh hơn

::: lemma lem:gcmx-monotone (Tính đơn điệu của nghiệm Perron) {lean="none: planned for Math3/A20/Ch01Cartan.lean, which is not written yet"}
Cho $M \ge 0$ là một ma trận bất khả quy cỡ $n \ge 2$.

1. Nếu $0 \le M' \le M$, thì $\rho(M') \le \rho(M)$, với dấu bằng chỉ khi $M' = M$.
2. Nếu $J$ là một tập con thực sự khác rỗng của tập các chỉ số, thì $\rho(M_J) < \rho(M)$ với ma trận con chính $M_J$.
:::

::: proof
Với phần 1, cho $\lambda$ là một trị riêng của $M'$ với $|\lambda| = \rho(M')$ và cho $M' w = \lambda w$ với $w \ne 0$. Viết $|w|$ cho vectơ gồm các số $|w_i|$. Bất đẳng thức tam giác và $0 \le M' \le M$ cho

$$ |\lambda| \, |w| = |M' w| \le M' |w| \le M |w| . $$ {#eq:gcmx-monotone}

Cho $u > 0$ là một vectơ Perron trái của $M$, tức là $u^T M = \rho(M) u^T$ (@thm:man-perron-frobenius cho $M^T$). Nhân @eq:gcmx-monotone với $u^T$ từ bên trái: $|\lambda| \, u^T |w| \le \rho(M) \, u^T |w|$. Vì $u^T |w| > 0$, ta được $\rho(M') \le \rho(M)$.

Giả sử $\rho(M') = \rho(M)$. Khi đó $u^T (M|w| - \rho(M)|w|) = 0$, và vectơ trong ngoặc $\ge 0$ theo @eq:gcmx-monotone. Vậy $M|w| = \rho(M)|w|$. Theo phần 3 của @thm:man-perron-frobenius, $|w|$ là một bội của vectơ Perron, nên $|w| > 0$. Bây giờ @eq:gcmx-monotone cũng cho $u^T (M - M')|w| = 0$, nên $(M - M')|w| = 0$. Cùng với $|w| > 0$ và $M - M' \ge 0$ điều này buộc $M' = M$.

Với phần 2, cho $M'$ là ma trận $M$ trong đó mỗi phần tử $m_{ij}$ với $i \notin J$ hoặc $j \notin J$ được thay bằng $0$. Các trị riêng của nó là các trị riêng của $M_J$ và số $0$, nên $\rho(M') = \rho(M_J)$. Vì $M$ bất khả quy, có một phần tử $m_{ij}$ với $i \notin J$ là dương, nên $M' \ne M$. Phần 1 cho $\rho(M_J) < \rho(M)$.
:::

Ma trận con $M_J$ không nhất thiết bất khả quy, và phần 2 không cần điều này. Chúng ta áp dụng bổ đề cho $N = 2I - A$. Các phần tử nhỏ hơn của $N$ là các phần tử của $A$ gần $0$ hơn. Vì vậy chúng ta nói rằng một ma trận không phân tích được $A$ *chứa* một ma trận không phân tích được $B'$ cỡ $m$ nếu có một ma trận con chính $A_J$ với $m$ chỉ số, sau một phép đánh số lại, có $|a_{ij}| \ge |b'_{ij}|$ với mọi $i \ne j$. Trong sơ đồ, $B'$ nằm trên một số đỉnh của $A$, với cùng số nét hoặc ít nét hơn.

::: corollary cor:gcmx-contains (Chứa một ma trận afin) {lean="none: planned for Math3/A20/Ch01Cartan.lean, which is not written yet"}
Cho $A$ không phân tích được.

1. Nếu $A$ chứa một ma trận kiểu afin, thì $A$ có kiểu afin hoặc kiểu bất định. Nó có kiểu afin chỉ khi nó bằng ma trận được chứa ấy sau một phép đánh số lại.
2. Nếu $A$ chứa một ma trận kiểu bất định, thì $A$ có kiểu bất định.
3. Nếu $A$ có kiểu hữu hạn, thì mỗi ma trận con chính không phân tích được của $A$ có kiểu hữu hạn.
:::

::: proof
Cho $A$ chứa $B'$ trên tập $J$, với $m \ge 2$ chỉ số. Sơ đồ của $A_J$ chứa sơ đồ liên thông của $B'$ trên cùng các đỉnh, nên $2I - A_J$ bất khả quy. Theo phần 1 của @lem:gcmx-monotone, $\rho(2I - B') \le \rho(2I - A_J)$, với dấu bằng chỉ khi $A_J$ bằng $B'$ sau phép đánh số lại. Theo phần 2, $\rho(2I - A_J) \le \rho(N)$, với dấu bằng chỉ khi $J$ có đủ $n$ chỉ số. Bây giờ @thm:gcmx-trichotomy cho phần 1 và phần 2. Với phần 3, một ma trận con thực sự không phân tích được $A_J$ với ít nhất hai chỉ số có $\rho(2I - A_J) < \rho(N) < 2$, và một ma trận cỡ $1$ có kiểu hữu hạn.
:::

::: proposition prop:gcmx-affine-submatrix (Các ma trận con của một ma trận afin) {lean="none: planned for Math3/A20/Ch01Cartan.lean, which is not written yet"}
Cho $A$ có kiểu afin. Khi đó mỗi ma trận con chính thực sự không phân tích được của $A$ có kiểu hữu hạn.
:::

::: proof
Cho $A_J$ không phân tích được với $J$ là một tập con thực sự. Nếu $J$ có một chỉ số, $A_J = (2)$ có kiểu hữu hạn. Nếu không, phần 2 của @lem:gcmx-monotone cho $\rho(2I - A_J) < \rho(N) = 2$, và @thm:gcmx-trichotomy nói rằng $A_J$ có kiểu hữu hạn.
:::

## Dạng toàn phương

::: theorem thm:gcmx-form (Kiểu và dạng toàn phương) {lean="none: planned for Math3/A20/Ch01Cartan.lean, which is not written yet"}
Cho $A$ là một ma trận Cartan suy rộng không phân tích được.

1. Nếu $A$ có kiểu hữu hạn hoặc kiểu afin, thì $A$ đối xứng hóa được.
2. Cho $A$ đối xứng hóa được, $A = DB$ với $D$ là ma trận chéo có các phần tử dương trên đường chéo và $B$ đối xứng. Khi đó $A$ có kiểu hữu hạn khi và chỉ khi $B$ xác định dương. Nó có kiểu afin khi và chỉ khi $B$ [[positive-semidefinite|nửa xác định dương]] và suy biến. Nó có kiểu bất định khi và chỉ khi $B$ không nửa xác định dương.
3. Nếu $A$ có kiểu afin, thì $B$ có hạng $n - 1$, và hạt nhân của nó là đường thẳng của $\delta$.
:::

::: proof
Kế hoạch: một chu trình trong sơ đồ chứa một chu trình afin, và một ma trận không có chu trình thì đối xứng hóa được. Khi đó $D^{-1/2} A D^{1/2}$ đối xứng, với các trị riêng $2 - \lambda$ ứng với các trị riêng $\lambda$ của $N$.

Với $n = 1$, $A = (2) = (d)(2/d)$ với $d > 0$, nên $B = (2/d)$ xác định dương và $A$ có kiểu hữu hạn. Cho $n \ge 2$.

*Bước 1: các chu trình.* Cho $C_k$ là ma trận cỡ $k \ge 3$ mà sơ đồ của nó là một chu trình gồm $k$ đỉnh với các nét đơn. Mỗi hàng của $C_k$ có số $2$ và hai phần tử $-1$, nên $C_k (1, \dots, 1) = 0$, và $C_k$ có kiểu afin theo @cor:gcmx-vector-test. Giả sử sơ đồ của $A$ có một chu trình với $k$ đỉnh. Trên các đỉnh này $A$ chứa $C_k$. Theo @cor:gcmx-contains, $A$ có kiểu bất định, hoặc có kiểu afin và bằng $C_k$ sau một phép đánh số lại. Ma trận $C_k$ đối xứng. Vậy nếu $A$ có kiểu hữu hạn hoặc kiểu afin, thì $A$ đối xứng hoặc sơ đồ của nó không có chu trình.

*Bước 2.* Một sơ đồ không có chu trình thỏa mãn phép thử của @prop:gcmx-cycles. Cùng với Bước 1, điều này chứng minh phần 1.

*Bước 3: một ma trận đối xứng có cùng phổ với $A$.* Cho $A = DB$ như trong phần 2. Đặt $S = D^{-1/2} A D^{1/2}$, trong đó $D^{\pm 1/2}$ có các phần tử $d_i^{\pm 1/2}$. Khi đó $S = D^{1/2} B D^{1/2}$ đối xứng. Ma trận $2I - S = D^{-1/2} N D^{1/2}$ đồng dạng với $N$, nên nó có cùng các trị riêng với cùng các bội. Chúng là số thực theo @thm:spectral-real. Nghiệm Perron $r$ là một trị riêng, và mỗi trị riêng $\lambda$ có $\lambda \le |\lambda| \le r$, nên $r$ là trị riêng lớn nhất. Vậy các trị riêng của $S$ là các số $2 - \lambda$, và số nhỏ nhất là $2 - r$, với bội $1$.

*Bước 4: dấu.* Nếu $r < 2$, mọi trị riêng của $S$ đều dương, nên $S$ xác định dương. Nếu $r = 2$, chúng $\ge 0$ và $0$ xuất hiện một lần, nên $S$ nửa xác định dương có hạng $n - 1$. Nếu $r > 2$, thì $2 - r < 0$ là một trị riêng, nên $S$ không nửa xác định dương.

*Bước 5: trở lại $B$.* Ta có $B = D^{-1/2} S D^{-1/2}$, và $D^{-1/2}$ đối xứng và khả nghịch. Vậy $B$ và $S$ có cùng ký số theo @thm:form-sylvester. Cùng với Bước 4 và @thm:gcmx-trichotomy, điều này chứng minh phần 2. Cuối cùng, $Bv = 0$ khi và chỉ khi $Av = DBv = 0$, nên hạt nhân của $B$ là hạt nhân của $A$, và trong kiểu afin nó là đường thẳng của $\delta$.
:::

Phần 2 cần ba giả thiết: $A$ đối xứng hóa được, $A$ không phân tích được, và $D$ dương. Không có điều kiện về dấu, nó sai ngay với $A = (2) = (-1)(-2)$, ở đó $B = (-2)$ xác định âm. Với một ma trận phân tích được, hãy áp dụng phần 2 cho mỗi khối, với ma trận $D$ của khối đó.

Với một hệ nghiệm, $B$ là ma trận các tích vô hướng của các nghiệm đơn, nên nó xác định dương, và ma trận có kiểu hữu hạn. @thm:gcmx-form cho một mệnh đề đảo: mỗi ma trận kiểu hữu hạn có một ma trận $B$ xác định dương, nên các nghiệm đơn là một cơ sở của một không gian Euclid với $a_{ij} = 2(\alpha_i, \alpha_j)/(\alpha_i, \alpha_i)$. Với $P_3$ của @eq:gcmx-four, @eq:gcmx-sym cho $d = (1, \frac{1}{4})$ và

$$ B = \begin{pmatrix} 2 & -4 \\ -4 & 8 \end{pmatrix} , $$

với định thức $0$, các phần tử trên đường chéo $2$ và $8$, và hạt nhân sinh bởi $\delta = (2, 1)$. Vậy $B$ nửa xác định dương và suy biến, đúng như phần 2 dự đoán.

::: check chk:gcmx-forms

1. Tìm $D$ và $B$ cho $P_4$ của @eq:gcmx-four, và một vectơ $v$ với $v^T B v < 0$.
2. Cho $A$ không phân tích được, và thay một phần tử $a_{ij} \ne 0$ với $i \ne j$ bằng một số nguyên âm có giá trị tuyệt đối lớn hơn. Chỉ ra rằng nghiệm Perron của $N$ tăng. Bắt đầu từ $P_1$, cho một phép thay mà sau đó kiểu vẫn là hữu hạn, và một phép thay mà sau đó kiểu là afin.
3. Dùng @prop:gcmx-affine-submatrix để chỉ ra rằng tam giác với các nét đơn không chứa ma trận kiểu afin nào trên hai đỉnh của nó.
:::

---
title: Đổi cơ sở
source: content/A1-linear-algebra/06-linear-maps/05-change-of-basis.md
source_hash: "c1c25baa"
translator: agent
reviewed_by: ""
---

Một ánh xạ có nhiều ma trận, mỗi cách chọn cơ sở cho một ma trận. Có những ma trận đơn giản hơn hẳn những ma trận khác. Ánh xạ của $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ trộn lẫn hai tọa độ theo cơ sở chính tắc. Theo cơ sở $(1, 1)$, $(1, -1)$, nó chỉ kéo giãn mỗi vectơ cơ sở, và ma trận của nó là ma trận đường chéo, như @fig:two-bases-one-map cho thấy. Mục này tìm xem ma trận thay đổi thế nào khi cơ sở thay đổi. Sau đó Chương 8 sẽ tìm cơ sở làm cho ma trận đơn giản nhất.

::: figure fig:two-bases-one-map {fig=a1-two-bases-one-map width=0.95}
Một ánh xạ theo hai cơ sở. (a) Theo cơ sở chính tắc, $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ biến hình vuông đơn vị thành một hình bình hành xiên. (b) Theo cơ sở $\mathbf{v}_1 = (1, 1)$, $\mathbf{v}_2 = (1, -1)$, cùng ánh xạ đó kéo giãn $\mathbf{v}_1$ lên 3 lần và giữ nguyên $\mathbf{v}_2$, nên hình bình hành dựng trên $\mathbf{v}_1$, $\mathbf{v}_2$ biến thành hình bình hành dựng trên $3\mathbf{v}_1$, $\mathbf{v}_2$. Ma trận của nó theo cơ sở này là $\begin{bmatrix} 3 & 0 \\ 0 & 1 \end{bmatrix}$.
:::

## Ma trận chuyển cơ sở

Cho $\mathcal{B} = (\mathbf{v}_1, \dots, \mathbf{v}_n)$ và $\mathcal{B}' = (\mathbf{v}'_1, \dots, \mathbf{v}'_n)$ là hai cơ sở của $V$. Ta gọi $\mathcal{B}$ là cơ sở cũ và $\mathcal{B}'$ là cơ sở mới.

::: definition def:change-of-basis-matrix (Ma trận chuyển cơ sở)
**Ma trận chuyển cơ sở** từ $\mathcal{B}$ sang $\mathcal{B}'$ là ma trận $P$ cỡ $n \times n$ có cột $j$ là $[\mathbf{v}'_j]_{\mathcal{B}}$, tức tọa độ của vectơ cơ sở mới $\mathbf{v}'_j$ theo cơ sở cũ.
:::

::: lean def:change-of-basis-matrix
:::

Các cột của $P$ mô tả cơ sở mới qua cơ sở cũ. So sánh với @def:matrix-of-map, $P$ là ma trận của ánh xạ đồng nhất $I \colon V \to V$ với $\mathcal{B}'$ ở tập nguồn và $\mathcal{B}$ ở tập đích: $P = [I]_{\mathcal{B}\mathcal{B}'}$. Cách nhìn này cho ngay các tính chất của nó.

::: proposition prop:change-of-coordinates (Đổi tọa độ)
Cho $P$ là ma trận chuyển cơ sở từ $\mathcal{B}$ sang $\mathcal{B}'$. Với mọi $\mathbf{v}$ thuộc $V$,
$$ [\mathbf{v}]_{\mathcal{B}} = P\,[\mathbf{v}]_{\mathcal{B}'} . $$ {#eq:change-of-coordinates}
Ma trận $P$ khả nghịch, và $P^{-1}$ là ma trận chuyển cơ sở từ $\mathcal{B}'$ sang $\mathcal{B}$. Do đó $[\mathbf{v}]_{\mathcal{B}'} = P^{-1}[\mathbf{v}]_{\mathcal{B}}$.
:::

::: proof
Áp dụng @eq:matrix-coordinates cho ánh xạ đồng nhất, ta được $[\mathbf{v}]_{\mathcal{B}} = [I]_{\mathcal{B}\mathcal{B}'}[\mathbf{v}]_{\mathcal{B}'}$, chính là @eq:change-of-coordinates. Gọi $Q = [I]_{\mathcal{B}'\mathcal{B}}$ là ma trận chuyển cơ sở theo chiều ngược lại. Theo @thm:composition-matrix, $PQ = [I \circ I]_{\mathcal{B}\mathcal{B}} = [I]_{\mathcal{B}}$. Cột $j$ của nó là $[\mathbf{v}_j]_{\mathcal{B}} = \mathbf{e}_j$, nên $PQ$ là ma trận đơn vị. Theo @thm:one-sided-inverse, $P$ khả nghịch và $P^{-1} = Q$.
:::

::: lean prop:change-of-coordinates
:::

Chiều của công thức rất dễ nhầm. Ma trận $P$ được lập từ các vectơ mới viết theo cơ sở cũ, và nó biến tọa độ mới thành tọa độ cũ. Để đi từ tọa độ cũ sang tọa độ mới, ta cần $P^{-1}$.

Trong $\mathbb{R}^n$, khi cơ sở cũ là cơ sở chính tắc, tọa độ của một vectơ chính là các thành phần của nó, nên các cột của $P$ chính là các vectơ cơ sở mới. Khi đó @eq:change-of-coordinates trở thành $\mathbf{x} = P[\mathbf{x}]_{\mathcal{B}'}$, tức công thức @eq:coordinates-inverse của Chương 5.

## Ma trận mới của một toán tử

Bây giờ cho $T \colon V \to V$ là một toán tử. Nó có ma trận $A = [T]_{\mathcal{B}}$ theo cơ sở cũ và ma trận $A' = [T]_{\mathcal{B}'}$ theo cơ sở mới.

::: theorem thm:change-of-basis (Đổi cơ sở)
Cho $P$ là ma trận chuyển cơ sở từ $\mathcal{B}$ sang $\mathcal{B}'$, và $T$ là một toán tử trên $V$. Khi đó
$$ [T]_{\mathcal{B}'} = P^{-1}\,[T]_{\mathcal{B}}\,P . $$ {#eq:change-of-basis}
:::

::: proof
Viết $T = I \circ T \circ I$ và lần lượt dùng các cơ sở $\mathcal{B}'$, $\mathcal{B}$, $\mathcal{B}$, $\mathcal{B}'$ dọc đường. Theo @thm:composition-matrix,
$$ [T]_{\mathcal{B}'\mathcal{B}'} = [I]_{\mathcal{B}'\mathcal{B}}\,[T]_{\mathcal{B}\mathcal{B}}\,[I]_{\mathcal{B}\mathcal{B}'} = P^{-1}\,[T]_{\mathcal{B}}\,P , $$
vì theo @prop:change-of-coordinates, $[I]_{\mathcal{B}\mathcal{B}'} = P$ và $[I]_{\mathcal{B}'\mathcal{B}} = P^{-1}$.
:::

Hãy đọc @eq:change-of-basis từ phải sang trái, như các bước mà nó thực hiện với một vectơ tọa độ $[\mathbf{v}]_{\mathcal{B}'}$. Trước hết, $P$ biến tọa độ mới thành tọa độ cũ. Sau đó $A$ tác động $T$ trong tọa độ cũ. Cuối cùng, $P^{-1}$ đổi kết quả trở lại tọa độ mới. @fig:similarity-diagram vẽ các bước này thành hai con đường quanh một hình vuông. Cả hai con đường đều cho $[T\mathbf{v}]_{\mathcal{B}'}$.

::: figure fig:similarity-diagram {fig=a1-similarity-diagram width=0.7}
Hai con đường từ $[\mathbf{v}]_{\mathcal{B}'}$ đến $[T\mathbf{v}]_{\mathcal{B}'}$. Theo cạnh dưới, ma trận mới $A' = [T]_{\mathcal{B}'}$ tác động trực tiếp. Con đường kia đi lên qua $P$ tới tọa độ cũ, đi ngang qua $A = [T]_{\mathcal{B}}$, rồi đi xuống qua $P^{-1}$. Cả hai con đường cho cùng một kết quả, nên $A' = P^{-1}AP$.
:::

::: example ex:diagonal-basis (Một ma trận đường chéo)
Xét $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ trên $\mathbb{R}^2$ và cơ sở mới $\mathbf{v}_1 = (1, 1)$, $\mathbf{v}_2 = (1, -1)$. Khi đó
$$ P = \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}, \qquad P^{-1} = \frac12\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}, \qquad P^{-1}AP = \frac12\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}\begin{bmatrix} 3 & 1 \\ 3 & -1 \end{bmatrix} = \begin{bmatrix} 3 & 0 \\ 0 & 1 \end{bmatrix} . $$
Tích ở giữa $AP$ có các cột $A\mathbf{v}_1 = 3\mathbf{v}_1$ và $A\mathbf{v}_2 = \mathbf{v}_2$. Đây chính là @fig:two-bases-one-map viết bằng số.
:::

Định lý thường được dùng theo chiều ngược lại: một ánh xạ dễ mô tả theo một cơ sở thích hợp với nó, và @eq:change-of-basis cho ma trận chính tắc của nó là $A = PA'P^{-1}$.

::: example ex:reflection-matrix (Một phép đối xứng)
Tìm ma trận chính tắc của phép đối xứng $T$ của mặt phẳng qua đường thẳng $y = 2x$. Theo cơ sở gồm $\mathbf{u}_1 = (1, 2)$ nằm dọc đường thẳng và $\mathbf{u}_2 = (-2, 1)$ vuông góc với nó, ta có $T\mathbf{u}_1 = \mathbf{u}_1$ và $T\mathbf{u}_2 = -\mathbf{u}_2$. Vậy $[T]_{\mathcal{B}'}$ là ma trận đường chéo với các phần tử $1$ và $-1$. Với $P = \begin{bmatrix} 1 & -2 \\ 2 & 1 \end{bmatrix}$ và $P^{-1} = \frac15\begin{bmatrix} 1 & 2 \\ -2 & 1 \end{bmatrix}$,
$$ A = P\begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}P^{-1} = \begin{bmatrix} 1 & 2 \\ 2 & -1 \end{bmatrix}\cdot\frac15\begin{bmatrix} 1 & 2 \\ -2 & 1 \end{bmatrix} = \frac15\begin{bmatrix} -3 & 4 \\ 4 & 3 \end{bmatrix} . $$
Để kiểm tra, $A(1, 2) = \frac15(5, 10) = (1, 2)$, và $A^2 = I$, đúng như một phép đối xứng thực hiện hai lần phải cho.
:::

Với một ánh xạ $T \colon V \to W$ giữa hai không gian, mỗi không gian có phép đổi cơ sở riêng. Nếu $P$ đổi cơ sở của $V$ và $Q$ đổi cơ sở của $W$, cùng chứng minh trên cho $[T]_{\mathcal{C}'\mathcal{B}'} = Q^{-1}\,[T]_{\mathcal{C}\mathcal{B}}\,P$. Với hai lựa chọn tự do, mỗi ánh xạ tuyến tính hạng $r$ có một ma trận với $r$ số 1 trên đường chéo và các số 0 ở mọi chỗ khác, như @exr:rank-normal-form chỉ ra. Toán tử thì khó hơn, vì một cơ sở phải dùng cho cả hai phía.

## Ma trận đồng dạng

Các ma trận của cùng một toán tử theo các cơ sở khác nhau liên hệ với nhau bởi @eq:change-of-basis. Quan hệ này có một tên gọi.

::: definition def:similar (Ma trận đồng dạng)
Hai ma trận $A$ và $B$ cỡ $n \times n$ là **đồng dạng** nếu có một ma trận khả nghịch $P$ cỡ $n \times n$ với $B = P^{-1}AP$.
:::

::: lean def:similar
:::

Vậy các ma trận của một toán tử theo hai cơ sở là đồng dạng. Điều ngược lại cũng đúng: nếu $B = P^{-1}AP$ thì theo @thm:invertible-matrix, các cột của $P$ lập thành một cơ sở $\mathcal{B}'$ của $\mathbb{R}^n$, và $B$ là ma trận của ánh xạ của $A$ theo cơ sở đó. Các ma trận đồng dạng là các ma trận của cùng một toán tử, nhìn theo các cơ sở khác nhau.

::: proposition prop:similar-equivalence (Đồng dạng là một quan hệ tương đương)
Mỗi ma trận vuông đồng dạng với chính nó. Nếu $A$ đồng dạng với $B$ thì $B$ đồng dạng với $A$. Nếu $A$ đồng dạng với $B$ và $B$ đồng dạng với $C$ thì $A$ đồng dạng với $C$.
:::

::: proof
Thứ nhất, $A = I^{-1}AI$. Thứ hai, nếu $B = P^{-1}AP$ thì $A = PBP^{-1} = (P^{-1})^{-1}B\,P^{-1}$, với ma trận khả nghịch $P^{-1}$. Thứ ba, nếu $B = P^{-1}AP$ và $C = Q^{-1}BQ$ thì $C = Q^{-1}P^{-1}APQ = (PQ)^{-1}A(PQ)$, và $PQ$ khả nghịch.
:::

::: lean prop:similar-equivalence
:::

Vì một tính chất của toán tử không phụ thuộc vào cơ sở, mọi ma trận của nó phải có chung tính chất ấy. Mệnh đề tiếp theo tìm ra hai con số như vậy. Chương 7 bổ sung định thức, nhờ quy tắc tích của nó, và Chương 8 bổ sung các trị riêng.

::: proposition prop:similar-trace (Bất biến của quan hệ đồng dạng)
Các ma trận đồng dạng có cùng vết và cùng hạng.
:::

::: proof
Cho $B = P^{-1}AP$. Theo @exr:trace-ab của Chương 3, $\operatorname{tr}(XY) = \operatorname{tr}(YX)$ với mọi ma trận vuông $X$ và $Y$. Với $X = P^{-1}A$ và $Y = P$, ta được $\operatorname{tr} B = \operatorname{tr}(PP^{-1}A) = \operatorname{tr} A$. Về hạng, ánh xạ của $P$ là toàn ánh, nên các vectơ $AP\mathbf{x}$ là tất cả các vectơ $A\mathbf{y}$, và $\operatorname{im}(AP) = \operatorname{im} A$. Ánh xạ của $P^{-1}$ là đơn ánh. Thu hẹp lên không gian con $\operatorname{im} A$, nó có hạt nhân $\{\mathbf{0}\}$, nên theo @thm:rank-nullity-maps, ảnh $\operatorname{im} B$ của nó có cùng số chiều với $\operatorname{im} A$.
:::

::: lean prop:similar-trace
:::

Do đó vết của một toán tử trên không gian hữu hạn chiều được xác định đúng đắn: ta lấy vết của ma trận của nó theo một cơ sở bất kỳ. Điều tương tự đúng với hạng, vốn trong mọi trường hợp đều bằng $\dim \operatorname{im} T$.

::: pitfall pit:similar-invariants
Cùng vết và cùng hạng không làm cho hai ma trận đồng dạng. Ma trận đơn vị $I$ và $N = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ đều có vết 2 và hạng 2. Nhưng ma trận duy nhất đồng dạng với $I$ là chính $P^{-1}IP = I$, mà $N \neq I$. Vậy $N$ không đồng dạng với $I$.
:::

::: pitfall pit:direction-of-p
Các sách chọn chiều của $P$ khác nhau. Trong sách này, các cột của $P$ là các vectơ cơ sở mới viết theo tọa độ cũ, và $[T]_{\mathcal{B}'} = P^{-1}[T]_{\mathcal{B}}P$. Nếu bạn lấy $P$ gồm các vectơ cũ viết theo tọa độ mới, bạn sẽ được $P[T]_{\mathcal{B}}P^{-1}$. Hãy kiểm tra một cột trước khi dùng một công thức lấy từ nguồn khác.
:::

Thư viện Lean của cuốn sách này định nghĩa ma trận chuyển cơ sở qua các cột của nó và chứng minh rằng nó trùng với `Basis.toMatrix` của Mathlib. Khi đó định lý đổi cơ sở được suy ra từ `basis_toMatrix_mul_linearMap_toMatrix_mul_basis_toMatrix` của Mathlib. Thư viện cũng chứng minh @prop:similar-equivalence và @prop:similar-trace trực tiếp từ định nghĩa của các ma trận đồng dạng.

::: lean thm:change-of-basis
:::

::: check chk:change-of-basis
1. Tìm ma trận chuyển cơ sở từ cơ sở chính tắc của $\mathbb{R}^2$ sang cơ sở $(2, 1)$, $(1, 1)$, và tìm tọa độ mới của $(3, 4)$.
2. Toán tử $T$ có ma trận $\begin{bmatrix} 1 & 2 \\ 0 & 3 \end{bmatrix}$ theo cơ sở chính tắc. Tìm ma trận của nó theo cơ sở $(1, 0)$, $(1, 1)$.
3. Hai ma trận $\begin{bmatrix} 1 & 0 \\ 0 & 2 \end{bmatrix}$ và $\begin{bmatrix} 1 & 0 \\ 0 & 3 \end{bmatrix}$ có thể đồng dạng không?
:::

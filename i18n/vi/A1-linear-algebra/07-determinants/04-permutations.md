---
title: Công thức với hoán vị
source: content/A1-linear-algebra/07-determinants/04-permutations.md
source_hash: "f40064ab"
translator: agent
reviewed_by: ""
---

Phép khử tính được định thức, nhưng nó phụ thuộc vào các lựa chọn: đổi chỗ những hàng nào, dùng những phần tử trụ nào. Để chứng minh rằng ba quy tắc thực sự có một hàm thỏa mãn, ta cần một công thức không có lựa chọn nào. Ta tìm công thức đó bằng cách khai triển mỗi hàng theo các vectơ đơn vị chính tắc, như trong trường hợp $2 \times 2$ của @eq:det-two. Khai triển này chạy qua mọi cách sắp xếp $n$ số theo một thứ tự.

## Hoán vị và dấu của nó

Một [hoán vị]{.idx} $\sigma$ của $\{1, 2, \dots, n\}$ là một danh sách $\sigma(1), \sigma(2), \dots, \sigma(n)$ chứa mỗi số $1, \dots, n$ đúng một lần. Có $n!$ hoán vị: $n$ cách chọn $\sigma(1)$, rồi $n - 1$ cách chọn $\sigma(2)$, và cứ thế. Danh sách $1, 2, \dots, n$ là [hoán vị đồng nhất]{.idx}. Một hoán vị cũng là một hàm số từ $\{1, \dots, n\}$ vào chính nó nhận mỗi giá trị đúng một lần, và [[permutation-matrix|ma trận hoán vị]] của Chương 3 với các hàng $\mathbf{e}_{\sigma(1)}, \dots, \mathbf{e}_{\sigma(n)}$ là ma trận ứng với nó.

Một [nghịch thế]{.idx} của $\sigma$ là một cặp vị trí $i < j$ với $\sigma(i) > \sigma(j)$: một số lớn hơn đứng trước một số nhỏ hơn. Danh sách $3, 1, 2$ có hai nghịch thế $3 > 1$ và $3 > 2$. Danh sách $3, 2, 1$ có ba nghịch thế.

::: definition def:permutation-sign (Dấu của hoán vị)
Gọi $N(\sigma)$ là số nghịch thế của hoán vị $\sigma$. **Dấu** của $\sigma$ là
$$ \operatorname{sgn} \sigma = (-1)^{N(\sigma)} . $$
Hoán vị là [chẵn]{.idx} nếu dấu của nó là $1$ và [lẻ]{.idx} nếu dấu của nó là $-1$.
:::

::: lean def:permutation-sign
:::

Hoán vị đồng nhất không có nghịch thế nào và là hoán vị chẵn. Vẽ hoán vị thành $n$ sợi dây nối các số $1, \dots, n$ ở hàng trên với các vị trí $\sigma(1), \dots, \sigma(n)$ ở hàng dưới. Hai sợi dây cắt nhau khi và chỉ khi cặp của chúng là một nghịch thế. Vậy dấu cho biết số giao điểm là chẵn hay lẻ, như @fig:permutation-sign vẽ cho $n = 3$.

::: figure fig:permutation-sign {fig=a1-permutation-sign width=1.0}
Sáu hoán vị của $1, 2, 3$ vẽ thành các sợi dây. Sợi dây xuất phát từ $i$ ở trên kết thúc tại $\sigma(i)$ ở dưới, và mỗi giao điểm là một nghịch thế. Ba hoán vị có 0 hoặc 2 giao điểm là chẵn, với dấu $+1$; ba hoán vị có 1 hoặc 3 giao điểm là lẻ, với dấu $-1$.
:::

::: lemma lem:sign-exchange (Đổi chỗ làm đổi dấu)
Nếu hai phần tử của danh sách $\sigma(1), \dots, \sigma(n)$ đổi chỗ cho nhau thì dấu của hoán vị đổi.
:::

::: proof
Trước hết xét hai phần tử đứng cạnh nhau, ở các vị trí $i$ và $i + 1$. Cặp hai vị trí này là một nghịch thế trước khi đổi chỗ khi và chỉ khi nó không là nghịch thế sau khi đổi chỗ. Mọi cặp phần tử khác giữ nguyên thứ tự. Vậy $N(\sigma)$ thay đổi 1 đơn vị, và dấu đổi.

Bây giờ xét hai phần tử ở các vị trí $i < j$, và đặt $k = j - i$. Chuyển phần tử ở vị trí $i$ sang phải, vượt qua các phần tử bên cạnh, bằng $k$ phép đổi chỗ hai phần tử kề nhau. Nó đến vị trí $j$, và phần tử ở vị trí $j$ giờ nằm ở vị trí $j - 1$. Chuyển phần tử này sang trái bằng $k - 1$ phép đổi chỗ hai phần tử kề nhau, về vị trí $i$. Các phần tử khác trở về đúng vị trí cũ. Có tất cả $2k - 1$ phép đổi chỗ hai phần tử kề nhau, một số lẻ, nên dấu đã đổi một số lẻ lần.
:::

::: lean lem:sign-exchange
:::

Vậy mọi cách sắp xếp danh sách $\sigma(1), \dots, \sigma(n)$ thành $1, \dots, n$ bằng các phép đổi chỗ đều cần một số chẵn phép đổi chỗ khi $\sigma$ chẵn, và một số lẻ phép đổi chỗ khi $\sigma$ lẻ.

## Công thức

::: theorem thm:det-formula (Công thức với hoán vị)
Định thức của ma trận $A$ cỡ $n \times n$ là
$$ \det A = \sum_{\sigma} \operatorname{sgn} \sigma \; a_{1\sigma(1)} a_{2\sigma(2)} \cdots a_{n\sigma(n)} , $$ {#eq:det-formula}
trong đó tổng chạy qua $n!$ hoán vị $\sigma$ của $\{1, \dots, n\}$. Hàm này thỏa mãn ba quy tắc của @def:determinant.
:::

::: proof
Trước hết cho $D$ là một hàm định thức bất kỳ. Hàng $i$ của $A$ là $a_{i1}\mathbf{e}_1 + \dots + a_{in}\mathbf{e}_n$. Khai triển $D(A)$ theo quy tắc 1 ở từng hàng, lần lượt từng hàng một. Mỗi số hạng chọn một cột $f(i)$ ở mỗi hàng $i$:
$$ D(A) = \sum_{f} a_{1f(1)} \cdots a_{nf(n)}\, D(\mathbf{e}_{f(1)}, \dots, \mathbf{e}_{f(n)}) , $$
trong đó $f$ chạy qua tất cả $n^n$ danh sách chỉ số cột. Nếu hai phần tử của $f$ bằng nhau thì ma trận có hai hàng bằng nhau, và giá trị của nó bằng 0 theo quy tắc 2. Vậy chỉ còn lại các hoán vị $\sigma$. Ma trận với các hàng $\mathbf{e}_{\sigma(1)}, \dots, \mathbf{e}_{\sigma(n)}$ trở thành $I$ qua các phép đổi chỗ hàng sắp xếp lại danh sách $\sigma$. Mỗi phép đổi chỗ làm đổi dấu $D$ (@prop:axiom-consequences), và theo @lem:sign-exchange, số phép đổi chỗ là chẵn khi và chỉ khi $\sigma$ chẵn. Vậy $D(\mathbf{e}_{\sigma(1)}, \dots, \mathbf{e}_{\sigma(n)}) = \operatorname{sgn} \sigma \cdot D(I) = \operatorname{sgn} \sigma$. Điều này cho @eq:det-formula với $D$, và chứng minh lại rằng có nhiều nhất một hàm định thức.

Bây giờ ta kiểm tra ba quy tắc cho vế phải của @eq:det-formula. Quy tắc 1: mỗi số hạng có đúng một thừa số từ hàng $i$, nên mỗi số hạng, và do đó cả tổng, tuyến tính theo hàng $i$. Quy tắc 3: với $A = I$, một số hạng khác không chỉ khi $\sigma(i) = i$ với mọi $i$, và hoán vị đồng nhất cho $1$. Quy tắc 2: giả sử hàng $i$ và hàng $k$ của $A$ bằng nhau, với $i \neq k$. Ghép mỗi hoán vị $\sigma$ với hoán vị $\sigma'$ có $\sigma(i)$ và $\sigma(k)$ đổi chỗ cho nhau. Theo @lem:sign-exchange, $\operatorname{sgn} \sigma' = -\operatorname{sgn} \sigma$. Hai tích bằng nhau, vì $a_{i\sigma(k)} a_{k\sigma(i)} = a_{k\sigma(k)} a_{i\sigma(i)}$ khi hàng $i$ và hàng $k$ trùng nhau. Vậy các số hạng triệt tiêu nhau từng cặp, và tổng bằng 0.
:::

::: lean thm:det-formula
:::

Các sách gọi @eq:det-formula là [công thức Leibniz]{.idx}, và phần ghi chú kể lại lịch sử của nó. Mỗi số hạng lấy một phần tử từ mỗi hàng và một phần tử từ mỗi cột, giống như các quân xe trên bàn cờ không ăn được nhau. Với $n = 2$, các hoán vị là $1, 2$ (chẵn) và $2, 1$ (lẻ), cho ta $a_{11}a_{22} - a_{12}a_{21}$. Với $n = 3$, sáu hoán vị cho sáu số hạng:
$$ \det A = a_{11}a_{22}a_{33} + a_{12}a_{23}a_{31} + a_{13}a_{21}a_{32} - a_{11}a_{23}a_{32} - a_{12}a_{21}a_{33} - a_{13}a_{22}a_{31} . $$ {#eq:det-three}
Ba số hạng mang dấu cộng ứng với $1,2,3$ và $2,3,1$ và $3,1,2$; ba số hạng mang dấu trừ ứng với $1,3,2$ và $2,1,3$ và $3,2,1$. Với các hàng $\mathbf{u}$, $\mathbf{v}$, $\mathbf{w}$, đây là công thức sáu số hạng của @prop:triple-product. Vậy
$$ \det \begin{bmatrix} \mathbf{u} \\ \mathbf{v} \\ \mathbf{w} \end{bmatrix} = \mathbf{u} \cdot (\mathbf{v} \times \mathbf{w}) , $$ {#eq:det-triple}
như Chương 1 đã báo trước.

Với $n = 4$ có 24 số hạng, và với $n = 10$ có $3\,628\,800$ số hạng. Công thức này dùng để chứng minh, không dùng để tính toán.

## Hàng và cột

::: proposition prop:det-transpose (Ma trận chuyển vị)
Với mọi ma trận vuông $A$, $\det A^{\mathsf T} = \det A$.
:::

::: proof
Số hạng ứng với $\sigma$ trong @eq:det-formula cho $A^{\mathsf T}$ là $\operatorname{sgn} \sigma \; a_{\sigma(1)1} \cdots a_{\sigma(n)n}$. Sắp xếp các thừa số của nó theo thứ tự hàng. Thừa số từ hàng $i$ là $a_{i\tau(i)}$, trong đó $\tau$ là [hoán vị nghịch đảo]{.idx}: $\tau(i) = j$ khi $\sigma(j) = i$. Vậy số hạng đó là $\operatorname{sgn} \sigma \; a_{1\tau(1)} \cdots a_{n\tau(n)}$. Một cặp vị trí $j < l$ là nghịch thế của $\sigma$ khi và chỉ khi cặp giá trị $\sigma(l) < \sigma(j)$ là nghịch thế của $\tau$. Vậy $\sigma$ và $\tau$ có cùng số nghịch thế và cùng dấu. Khi $\sigma$ chạy qua mọi hoán vị thì $\tau$ cũng vậy. Tổng cho $A^{\mathsf T}$ chính là tổng cho $A$.
:::

::: lean prop:det-transpose
:::

Vậy mọi khẳng định về hàng cũng đúng cho cột. Định thức tuyến tính theo từng cột, và bằng 0 khi có hai cột bằng nhau hoặc có một cột bằng không. Đổi chỗ hai cột làm định thức đổi dấu, còn cộng một bội của một cột vào cột khác không làm thay đổi gì. Diện tích ở @sec:volume không phân biệt các cạnh là hàng hay là cột.

::: pitfall pit:sarrus
Với ma trận $3 \times 3$, có một hình vẽ giúp nhớ @eq:det-three. Chép hai cột đầu sang bên phải, cộng các tích dọc theo ba đường chéo đi xuống về bên phải, và trừ ba tích dọc theo các đường chéo đi lên. Hình vẽ này không mở rộng được. Với $n = 4$ nó cho 8 tích, không phải 24 tích của công thức.
:::

::: check chk:permutations
1. Tìm dấu của hoán vị $2, 4, 1, 3$ bằng cách đếm các nghịch thế của nó.
2. Số hạng nào của @eq:det-formula chứa các phần tử $a_{13}$, $a_{21}$ và $a_{32}$, và dấu của nó là gì?
3. Dùng @eq:det-three để tính $\det \begin{bmatrix} 1 & 0 & 2 \\ 3 & 1 & 0 \\ 0 & 2 & 1 \end{bmatrix}$.
:::

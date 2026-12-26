---
title: Đồ thị và ma trận Laplace
source: content/A1-linear-algebra/09-markov-graphs-odes/03-laplacian.md
source_hash: "ba62b815"
translator: agent
reviewed_by: ""
---

Đặt một số $x_i$ lên mỗi đỉnh $i$ của một đồ thị: một nhiệt độ, một điện thế, một phỏng đoán về quan điểm chính trị. Các số này thay đổi bao nhiêu dọc theo các cạnh? Nếu các đỉnh kề nhau mang những số gần nhau thì các số trơn trên đồ thị. Nếu đồ thị tách thành hai mảnh, các số có thể không đổi trên mỗi mảnh mà vẫn nhảy từ mảnh này sang mảnh kia. Mục này dựng một ma trận đo sự thay đổi dọc theo các cạnh. Không gian null của nó đếm số mảnh của đồ thị, và các vectơ riêng của nó tìm ra chỗ mà đồ thị gần như bị cắt làm đôi.

Ta dùng các đồ thị của @sec:walks: các đỉnh $1, \dots, n$, và các cạnh nối hai đỉnh phân biệt, với nhiều nhất một cạnh cho mỗi cặp đỉnh. Nhắc lại rằng [bậc]{.idx} $d_i$ của một đỉnh là số cạnh tại đỉnh đó, và ma trận kề $A$ có $a_{ij} = 1$ khi $i$ và $j$ được nối với nhau.

## Ma trận liên thuộc

Gán cho mỗi cạnh một hướng, từ đầu này sang đầu kia, và đánh số các cạnh là $1, \dots, m$. Hướng chỉ là một quy ước về dấu, giống như chiều của dòng điện trong một dây dẫn.

::: definition def:lap-incidence (Ma trận liên thuộc)
Cho một đồ thị có $n$ đỉnh và $m$ cạnh, mỗi cạnh có một hướng. Ta gọi **ma trận liên thuộc** của nó là ma trận $B$ cỡ $m \times n$ có một hàng cho mỗi cạnh. Hàng $k$ có phần tử $-1$ ở cột của điểm đầu cạnh $k$, phần tử $1$ ở cột của điểm cuối của cạnh đó, và 0 ở những chỗ khác.
:::

::: lean def:lap-incidence
:::

Với một vectơ $\mathbf{x}$ gồm các số đặt trên các đỉnh, thành phần thứ $k$ của $B\mathbf{x}$ là $x_j - x_i$ khi cạnh $k$ đi từ $i$ tới $j$. Vậy $B\mathbf{x}$ liệt kê các hiệu của $\mathbf{x}$ dọc theo các cạnh. Trong một mạng điện, đó là độ sụt điện áp dọc theo các dây dẫn.

::: example ex:lap-square (Hình vuông với một đường chéo)
Lấy đồ thị của @ex:graph-walks: các đỉnh 1 đến 4 và các cạnh $1 \to 2$, $2 \to 3$, $3 \to 4$, $4 \to 1$ và $1 \to 3$, với các hướng như vậy. Khi đó
$$ B = \begin{bmatrix} -1 & 1 & 0 & 0 \\ 0 & -1 & 1 & 0 \\ 0 & 0 & -1 & 1 \\ 1 & 0 & 0 & -1 \\ -1 & 0 & 1 & 0 \end{bmatrix} , \qquad B^{\mathsf T}B = \begin{bmatrix} 3 & -1 & -1 & -1 \\ -1 & 2 & -1 & 0 \\ -1 & -1 & 3 & -1 \\ -1 & 0 & -1 & 2 \end{bmatrix} . $$
Đường chéo của $B^{\mathsf T}B$ chứa các bậc 3, 2, 3, 2, và ngoài đường chéo nó chứa $-1$ cho mỗi cạnh.
:::

## Ma trận Laplace

::: definition def:graph-laplacian (Ma trận Laplace)
Cho một đồ thị có ma trận kề $A$ và các bậc $d_1, \dots, d_n$, và đặt $D = \operatorname{diag}(d_1, \dots, d_n)$. Ta gọi **ma trận Laplace** của đồ thị là $L = D - A$.
:::

::: lean def:graph-laplacian
:::

Mỗi hàng của $L$ có bậc $d_i$ trên đường chéo và $d_i$ phần tử bằng $-1$, nên có tổng bằng 0: $L\mathbf{1} = \mathbf{0}$. Ma trận $L$ đối xứng, vì $A$ đối xứng. Thành phần thứ $i$ của $L\mathbf{x}$ là
$$ (L\mathbf{x})_i = d_i x_i - \sum_{j \sim i} x_j = \sum_{j \sim i} (x_i - x_j) , $$
trong đó $j \sim i$ nghĩa là $j$ kề với $i$. Nó so sánh $x_i$ với các số tại những đỉnh kề. Tên gọi xuất phát từ toán tử Laplace của giải tích, toán tử so sánh giá trị của một hàm số tại một điểm với giá trị trung bình của hàm gần điểm đó.

::: proposition prop:lap-incidence ($L = B^{\mathsf T}B$)
Với mọi cách chọn hướng của các cạnh, ma trận liên thuộc $B$ và ma trận Laplace $L$ của một đồ thị thỏa $L = B^{\mathsf T}B$.
:::

::: proof
Phần tử $(i, j)$ của $B^{\mathsf T}B$ là $\sum_k b_{ki}b_{kj}$, tích vô hướng của các cột $i$ và $j$ của $B$. Với $i = j$, mỗi cạnh tại $i$ góp $(\pm 1)^2 = 1$, và tổng bằng $d_i$. Với $i \ne j$, tích $b_{ki}b_{kj}$ chỉ khác không với một cạnh $k$ có hai đầu là $i$ và $j$, và khi đó nó bằng $(-1)(1) = -1$. Vậy phần tử $(i, j)$ bằng $-1$ nếu $i$ và $j$ được nối với nhau và bằng 0 nếu không, tức là bằng $-a_{ij}$.
:::

::: lean prop:lap-incidence
:::

::: proposition prop:laplacian-form (Dạng toàn phương của ma trận Laplace)
Với mọi vectơ $\mathbf{x} \in \mathbb{R}^n$,
$$ \mathbf{x}^{\mathsf T}L\mathbf{x} = \sum_{\text{cạnh } \{i, j\}} (x_i - x_j)^2 . $$
:::

::: proof
Theo @prop:lap-incidence, $\mathbf{x}^{\mathsf T}L\mathbf{x} = \mathbf{x}^{\mathsf T}B^{\mathsf T}B\mathbf{x} = (B\mathbf{x}) \cdot (B\mathbf{x})$. Các thành phần của $B\mathbf{x}$ là các hiệu $x_j - x_i$ dọc theo các cạnh, và tích vô hướng cộng bình phương của chúng lại.
:::

::: lean prop:laplacian-form
:::

Vậy $\mathbf{x}^{\mathsf T}L\mathbf{x} \ge 0$ với mọi $\mathbf{x}$, và $L$ nửa xác định dương, một tính chất được nghiên cứu ở Chương 12. Các trị riêng của nó là số thực theo @thm:symmetric-real-eigenvalues, và chúng không âm: nếu $L\mathbf{x} = \lambda\mathbf{x}$ với một vectơ thực $\mathbf{x} \ne \mathbf{0}$ thì $\lambda\,\mathbf{x} \cdot \mathbf{x} = \mathbf{x}^{\mathsf T}L\mathbf{x} \ge 0$. Ta liệt kê chúng là $0 = \lambda_1 \le \lambda_2 \le \dots \le \lambda_n$; trị riêng đầu tiên bằng 0 vì $L\mathbf{1} = \mathbf{0}$. Dạng toàn phương nhỏ khi $\mathbf{x}$ thay đổi ít dọc theo các cạnh, và bằng 0 khi $\mathbf{x}$ là vectơ hằng.

::: example ex:lap-square-eigen (Các trị riêng của hình vuông)
Với ma trận Laplace $L$ của @ex:lap-square, ta kiểm tra được rằng
$$ L\mathbf{1} = \mathbf{0}, \quad L\begin{bmatrix} 0 \\ 1 \\ 0 \\ -1 \end{bmatrix} = 2\begin{bmatrix} 0 \\ 1 \\ 0 \\ -1 \end{bmatrix}, \quad L\begin{bmatrix} 1 \\ 0 \\ -1 \\ 0 \end{bmatrix} = 4\begin{bmatrix} 1 \\ 0 \\ -1 \\ 0 \end{bmatrix}, \quad L\begin{bmatrix} 1 \\ -1 \\ 1 \\ -1 \end{bmatrix} = 4\begin{bmatrix} 1 \\ -1 \\ 1 \\ -1 \end{bmatrix} . $$
Các trị riêng là 0, 2, 4 và 4, có tổng $10 = \operatorname{tr} L$, bằng hai lần số cạnh. Vectơ $(0, 1, 0, -1)$ ứng với trị riêng khác không nhỏ nhất bằng 0 tại hai đỉnh bậc 3 và có dấu ngược nhau tại hai đỉnh còn lại. @fig:graph-laplacian vẽ đồ thị và ma trận của nó.
:::

::: figure fig:graph-laplacian {fig=a1-graph-laplacian width=0.75}
(a) Đồ thị của @ex:lap-square, với hướng của các cạnh. (b) Ma trận Laplace $L = D - A$ của nó: các bậc trên đường chéo (tô màu), và $-1$ cho mỗi cạnh, hai lần, tại các vị trí $(i, j)$ và $(j, i)$. Mỗi hàng có tổng bằng 0.
:::

Sau đây là thuật toán dựng $L$. Nó đọc danh sách cạnh một lần, và mỗi cạnh thay đổi bốn phần tử.

::: algorithm alg:laplacian (Ma trận Laplace từ các cạnh)
1. bắt đầu với ma trận không $L$ cỡ $n \times n$
2. với mỗi cạnh $\{i, j\}$: cộng 1 vào $l_{ii}$ và vào $l_{jj}$, và trừ 1 khỏi $l_{ij}$ và khỏi $l_{ji}$
3. trả về $L$
:::

```go file=examples/A1/graph/laplacian.go region=laplacian
l := zero(n, n)
for _, e := range edges {
    l[e.I][e.I]++ // each edge adds 1 to the degree of its two ends
    l[e.J][e.J]++
    l[e.I][e.J]-- // and -1 in the two places of the adjacency matrix
    l[e.J][e.I]--
}
return l
```

## Thành phần liên thông

Một đồ thị là [liên thông]{.idx} nếu có một đường đi từ mỗi đỉnh tới mỗi đỉnh khác. Tổng quát hơn, ta gọi hai đỉnh là liên thông khi có một đường đi nối chúng. Khi đó các đỉnh được chia thành các lớp, gọi là các [thành phần liên thông]{.idx}: hai đỉnh nằm trong cùng một thành phần khi và chỉ khi có một đường đi nối chúng. Mỗi cạnh có cả hai đầu nằm trong cùng một thành phần. Với một thành phần $C$, [vectơ chỉ thị]{.idx} $\mathbf{1}_C$ có thành phần bằng 1 tại mỗi đỉnh của $C$ và bằng 0 ở những chỗ khác.

::: theorem thm:laplacian-components (Thành phần liên thông và không gian null)
Không gian null của ma trận Laplace $L$ của một đồ thị có một cơ sở là các vectơ chỉ thị của các thành phần liên thông. Vậy $\dim N(L)$ là số thành phần liên thông, và đồ thị liên thông khi và chỉ khi $\lambda_2 > 0$.
:::

::: proof
Giả sử $L\mathbf{x} = \mathbf{0}$. Khi đó $\mathbf{x}^{\mathsf T}L\mathbf{x} = 0$, và theo @prop:laplacian-form, mỗi bình phương $(x_i - x_j)^2$ ứng với một cạnh đều bằng 0. Vậy $x_i = x_j$ với mỗi cạnh $\{i, j\}$, và dọc theo một đường đi, thành phần của $\mathbf{x}$ không đổi. Do đó $\mathbf{x}$ không đổi trên mỗi thành phần, với giá trị $c_C$ trên thành phần $C$, và $\mathbf{x} = \sum_C c_C\mathbf{1}_C$. Các vectơ chỉ thị sinh ra $N(L)$.

Mỗi vectơ chỉ thị đều thuộc $N(L)$: mỗi cạnh có cả hai đầu trong $C$ hoặc không đầu nào trong $C$, nên $B\mathbf{1}_C = \mathbf{0}$ và $L\mathbf{1}_C = B^{\mathsf T}B\mathbf{1}_C = \mathbf{0}$. Các vectơ chỉ thị của những thành phần phân biệt có các số 1 ở những vị trí phân biệt, nên chúng độc lập tuyến tính. Chúng lập thành một cơ sở, và $\dim N(L)$ là số các vectơ đó. Ma trận đối xứng $L$ chéo hóa được theo @thm:spectral-real, nên bội đại số của trị riêng 0 của nó bằng $\dim N(L)$, và $\lambda_2 > 0$ khi và chỉ khi $\dim N(L) = 1$.
:::

::: lean thm:laplacian-components
:::

::: example ex:lap-two-pieces (Một đồ thị gồm hai mảnh)
Lấy sáu đỉnh, với một tam giác trên các đỉnh 1, 2, 3 và đồ thị đường $4, 5, 6$. Ma trận Laplace của đồ thị này chéo theo khối, với các khối là ma trận Laplace của tam giác và của đồ thị đường. Không gian null của nó được sinh bởi $(1, 1, 1, 0, 0, 0)$ và $(0, 0, 0, 1, 1, 1)$, và có số chiều 2. @fig:components-nullspace vẽ đồ thị và hai vectơ này.
:::

::: figure fig:components-nullspace {fig=a1-components-nullspace width=0.85}
Một đồ thị có hai thành phần liên thông, và ma trận Laplace của nó. Vectơ chỉ thị của mỗi thành phần (các giá trị trên các đỉnh, tô màu nhấn trên thành phần mà chúng bằng 1) thỏa $L\mathbf{x} = \mathbf{0}$. Hai vectơ này lập thành một cơ sở của $N(L)$.
:::

Định lý biến một câu hỏi về đường đi thành một phép tính hạng: số thành phần liên thông là $n - \operatorname{rank} L$. Một phép tìm kiếm dọc theo các cạnh tìm ra các thành phần nhanh hơn, nhưng các trị riêng của $L$ cho biết nhiều hơn. Nếu $\lambda_2$ dương nhưng nhỏ thì đồ thị liên thông, nhưng có một vectơ $\mathbf{x}$ trực giao với $\mathbf{1}$ thay đổi ít dọc theo các cạnh. Miroslav Fiedler gọi $\lambda_2$ là [độ liên thông đại số]{.idx} của đồ thị [@fiedler1973]. Một vectơ riêng ứng với $\lambda_2$ là một [vectơ Fiedler]{.idx}. Dấu các thành phần của nó chia các đỉnh thành hai nhóm có ít cạnh nối giữa chúng, như trong @fig:fiedler-split. Phép [phân hoạch phổ]{.idx} này cắt các lưới lớn thành nhiều phần cho máy tính song song và chia các mạng lưới thành các cộng đồng.

::: figure fig:fiedler-split {fig=a1-fiedler-split width=0.8}
Một đồ thị mười đỉnh gồm hai nhóm dày đặc nối với nhau bởi hai cạnh. Độ liên thông đại số là $\lambda_2 = 0.444$. Các thành phần của vectơ Fiedler chạy từ $0.45$ đến $-0.45$, và diện tích của mỗi hình tròn thể hiện độ lớn của thành phần tương ứng. Các thành phần dương (tô đặc) và các thành phần âm (rỗng) chia đồ thị dọc theo hai cạnh nối.
:::

::: pitfall pit:lap-adjacency (Không phải ma trận nào của đồ thị cũng đếm được thành phần liên thông)
Không gian null của ma trận kề $A$ không cho biết gì về các thành phần liên thông. Với đồ thị chỉ có một cạnh, $A = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ khả nghịch, dù đồ thị có một thành phần liên thông. Ma trận $D + A = \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$ suy biến, nhưng không gian null của nó được sinh bởi $(1, -1)$, chứ không phải bởi $\mathbf{1}$. Chính dấu trừ trong $L = D - A$ làm cho mỗi hàng có tổng bằng 0.
:::

::: pitfall pit:lap-directions (Hướng của các cạnh không ảnh hưởng tới $L$)
Ma trận liên thuộc $B$ phụ thuộc vào hướng được chọn cho các cạnh: đảo hướng một cạnh làm đổi dấu hàng của nó. Ma trận Laplace $L = B^{\mathsf T}B$ không phụ thuộc vào các hướng này, vì một hàng và hàng đối của nó cho cùng các tích.
:::

::: check chk:lap-laplacian
1. Viết ma trận Laplace của đồ thị đường $1 - 2 - 3$, và tìm các trị riêng của nó.
2. Một đồ thị có 10 đỉnh và ma trận Laplace của nó có hạng 7. Đồ thị có bao nhiêu thành phần liên thông?
3. Chứng minh rằng $\operatorname{tr} L$ bằng hai lần số cạnh.
:::

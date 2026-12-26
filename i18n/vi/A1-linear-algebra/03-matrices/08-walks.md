---
title: Đường đi trong đồ thị
source: content/A1-linear-algebra/03-matrices/08-walks.md
source_hash: "baa1030d"
translator: agent
reviewed_by: ""
---

Tích ma trận biết đếm. Phần tử $\sum_k a_{ik}b_{kj}$ cộng lại, theo mọi điểm trung gian $k$, các tích của hai số. Khi các số này đếm số cách đi từ $i$ tới $k$ và từ $k$ tới $j$, tổng đếm số cách đi từ $i$ tới $j$. Mục này áp dụng ý tưởng đó cho một mạng.

## Ma trận kề

Một [đồ thị]{.idx} là một tập hữu hạn các điểm, gọi là các [đỉnh]{.idx}, trong đó một số cặp đỉnh phân biệt được nối với nhau bằng các [cạnh]{.idx}. Hãy hình dung các thị trấn nối với nhau bằng đường sá, hay những người nối với nhau bằng tình bạn. Ta đánh số các đỉnh là $1, \dots, n$.

::: definition def:adjacency-matrix (Ma trận kề)
Cho một đồ thị có các đỉnh $1, \dots, n$. **Ma trận kề** của nó là ma trận $A$ cỡ $n \times n$ với $a_{ij} = 1$ nếu hai đỉnh $i$ và $j$ được nối bằng một cạnh, và $a_{ij} = 0$ nếu không.
:::

::: lean def:adjacency-matrix
:::

Một cạnh nối $i$ với $j$ thì cũng nối $j$ với $i$, nên $A$ đối xứng. Không đỉnh nào được nối với chính nó, nên đường chéo của $A$ bằng không. Hàng $i$ của $A$ có một số 1 cho mỗi đỉnh kề với $i$, và tổng của hàng $i$ là số cạnh tại $i$, gọi là [bậc]{.idx} của $i$.

Một [đường đi]{.idx} độ dài $k$ từ $i$ tới $j$ là một danh sách các đỉnh $i = v_0, v_1, \dots, v_k = j$ trong đó mỗi hai đỉnh liên tiếp $v_{t-1}$ và $v_t$ được nối bằng một cạnh. Một đường đi có thể quay lại một đỉnh và có thể dùng một cạnh nhiều lần. Chẳng hạn, $1, 2, 1, 3$ là một đường đi độ dài 3 khi có các cạnh $1$-$2$ và $1$-$3$.

## Lũy thừa đếm đường đi

::: theorem thm:walks (Đường đi và lũy thừa)
Cho $A$ là ma trận kề của một đồ thị, và cho $k \ge 1$. Phần tử $(i, j)$ của $A^k$ là số đường đi độ dài $k$ từ đỉnh $i$ tới đỉnh $j$.
:::

::: proof
Quy nạp theo $k$. Với $k = 1$, một đường đi độ dài 1 từ $i$ tới $j$ là một cạnh, và có một đường đi như vậy nếu $a_{ij} = 1$, không có đường đi nào nếu $a_{ij} = 0$. Giả sử khẳng định đúng với $k$. Một đường đi độ dài $k + 1$ từ $i$ tới $j$ là một đường đi độ dài $k$ từ $i$ tới một đỉnh $l$ nào đó, tiếp theo là một cạnh từ $l$ tới $j$. Với điểm dừng cuối $l$ cố định, số đường đi như vậy là $(A^k)_{il} \cdot a_{lj}$: bằng số đường đi tới $l$ nếu $l$ được nối với $j$, và bằng 0 nếu không. Các đường đi ứng với những $l$ khác nhau là khác nhau, nên tổng số là
$$ \sum_{l=1}^{n} (A^k)_{il}\, a_{lj} = (A^k A)_{ij} = (A^{k+1})_{ij} , $$
theo @eq:product-entry.
:::

::: lean thm:walks
:::

::: example ex:graph-walks (Đường đi trong một đồ thị nhỏ)
Lấy bốn đỉnh với các cạnh $1$-$2$, $2$-$3$, $3$-$4$, $4$-$1$ và $1$-$3$: một hình vuông với một đường chéo. Khi đó
$$ A = \begin{bmatrix} 0 & 1 & 1 & 1 \\ 1 & 0 & 1 & 0 \\ 1 & 1 & 0 & 1 \\ 1 & 0 & 1 & 0 \end{bmatrix}, \quad A^2 = \begin{bmatrix} 3 & 1 & 2 & 1 \\ 1 & 2 & 1 & 2 \\ 2 & 1 & 3 & 1 \\ 1 & 2 & 1 & 2 \end{bmatrix}, \quad A^3 = \begin{bmatrix} 4 & 5 & 5 & 5 \\ 5 & 2 & 5 & 2 \\ 5 & 5 & 4 & 5 \\ 5 & 2 & 5 & 2 \end{bmatrix}. $$
Phần tử $(A^2)_{11} = 3$ đếm các đường đi $1, l, 1$ ứng với ba đỉnh kề $l = 2, 3, 4$ của đỉnh 1. Phần tử $(A^3)_{24} = 2$ đếm các đường đi $2, 1, 3, 4$ và $2, 3, 1, 4$. Phần tử $(A^2)_{24} = 2$ cho biết hai đỉnh 2 và 4 có hai đỉnh kề chung là 1 và 3.
:::

@fig:graph-walks vẽ các đường đi mà một phần tử của $A^3$ đếm.

::: figure fig:graph-walks {fig=a1-graph-walks width=1.0}
Đường đi và lũy thừa của ma trận kề cho đồ thị trong @ex:graph-walks. (a) Đồ thị, với hai đường đi độ dài 3 từ đỉnh 2 tới đỉnh 4 được tô màu. (b) Ma trận $A^3$, với phần tử $(2, 4)$ được tô màu. (c) Các đường đi độ dài 3 từ đỉnh 1 quay về chính nó, mỗi tam giác trong hai tam giác cho hai đường đi, và chúng cho $(A^3)_{11} = 4$.
:::

## Các con số cho ta biết gì

Đường chéo của $A^2$ chứa các bậc, vì một đường đi $i, l, i$ đi ra rồi quay về dọc theo một cạnh. Một đường đi độ dài 3 từ $i$ quay về $i$ chạy quanh một tam giác, theo một trong hai chiều. Mỗi tam giác có ba đỉnh, nên tổng các phần tử trên đường chéo của $A^3$ đếm mỗi tam giác sáu lần. Với đồ thị trong @ex:graph-walks, $4 + 2 + 4 + 2 = 12$, và $12 / 6 = 2$ tam giác, là $1, 2, 3$ và $1, 3, 4$.

Hai đỉnh $i$ và $j$ được nối bởi một đường đi khi và chỉ khi phần tử $(i, j)$ của $A + A^2 + \dots + A^{n-1}$ dương. Một đường đi ngắn nhất không bao giờ qua một đỉnh hai lần, nên nó có độ dài không quá $n - 1$. [Khoảng cách]{.idx} từ $i$ tới $j$ là số $k$ nhỏ nhất sao cho $(A^k)_{ij} > 0$.

Các tích đó cũng đếm được trong một [đồ thị có hướng]{.idx}, ở đó mỗi cạnh có một hướng, như một phố một chiều hay một liên kết từ trang web này sang trang web khác. Khi đó $a_{ij} = 1$ khi có một cạnh từ $i$ tới $j$, ma trận không nhất thiết đối xứng, và chứng minh của @thm:walks giữ nguyên. Chương 9 thay các số 1 bằng các xác suất, và khi đó các lũy thừa của ma trận cho ta các xác suất của một bước ngẫu nhiên.

::: pitfall pit:walk-not-path
Đường đi không phải là đường đi sơ cấp: nó có thể lặp lại đỉnh và cạnh. $(A^k)_{ij}$ đếm mọi đường đi, còn số đường đi sơ cấp, tức là không lặp lại đỉnh nào, nói chung nhỏ hơn. Với đồ thị trong @ex:graph-walks, $(A^3)_{11} = 4$, nhưng không có đường đi sơ cấp độ dài 3 nào bắt đầu và kết thúc tại đỉnh 1.
:::

::: check chk:walks
1. Viết ma trận kề của đồ thị đường $1$-$2$-$3$, rồi tính $A^2$. Phần tử $(A^2)_{13}$ đếm cái gì?
2. Với đồ thị trong @ex:graph-walks, hãy liệt kê năm đường đi độ dài 3 từ đỉnh 1 tới đỉnh 2.
3. Vì sao $A^k$ đối xứng với mọi $k$ khi $A$ là ma trận kề của một đồ thị?
:::

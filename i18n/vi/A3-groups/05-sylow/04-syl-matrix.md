---
title: Nhóm con Sylow của các nhóm ma trận
source: content/A3-groups/05-sylow/04-syl-matrix.md
source_hash: "0f8548cf"
translator: agent
reviewed_by: ""
---

Các nhóm tuyến tính tổng quát trên các trường hữu hạn cho những nhóm con Sylow mà bạn có thể viết ra được. Với một số nguyên tố $p$, gọi $\mathbb{F}_p$ là $\mathbb{Z}/p$ với phép cộng và phép nhân các lớp. Nó là một trường: các quy tắc số học đúng với các lớp vì chúng đúng với các số nguyên, và mỗi lớp khác không có nghịch đảo, vì mọi lớp khác không đều nằm trong $U(p)$ (@def:grp-units-mod-n). Trường $\mathbb{F}_2$ của A1 là trường hợp $p = 2$. Đại số tuyến tính trên $\mathbb{F}_p$ hoạt động như trên $\mathbb{R}$: một ma trận khả nghịch khi và chỉ khi các cột của nó độc lập tuyến tính (@thm:invertible-matrix, với cùng chứng minh), và $\mathbb{F}_p^n$ có $p^n$ vectơ.

## Cấp của GL_n(F_p)

::: proposition prop:syl-gl-order (Cấp của nhóm tuyến tính tổng quát)
Với một số nguyên tố $p$ và $n \geq 1$,
$$ |\mathrm{GL}_n(\mathbb{F}_p)| = (p^n - 1)(p^n - p)(p^n - p^2) \cdots (p^n - p^{n-1}) . $$ {#eq:syl-gl-order}
:::

::: proof
Một ma trận khả nghịch khi và chỉ khi $n$ cột của nó độc lập tuyến tính. Ta đếm số cách chọn chúng lần lượt từng cột. Giả sử $i$ cột đầu $\mathbf{v}_1, \dots, \mathbf{v}_i$ độc lập. Khi đó các tổ hợp $c_1 \mathbf{v}_1 + \dots + c_i \mathbf{v}_i$ khác nhau với các bộ hệ số khác nhau, nên bao tuyến tính của chúng có đúng $p^i$ vectơ. Các cột $\mathbf{v}_1, \dots, \mathbf{v}_{i+1}$ độc lập khi và chỉ khi $\mathbf{v}_{i+1}$ nằm ngoài bao tuyến tính này. Vậy có $p^n - p^i$ cách chọn cột $i + 1$, với mỗi $i$ từ 0 tới $n - 1$.
:::

::: lean prop:syl-gl-order
:::

Chẳng hạn $|\mathrm{GL}_2(\mathbb{F}_2)| = 3 \cdot 2 = 6$, như ở Chương 1, và
$$ |\mathrm{GL}_2(\mathbb{F}_3)| = 8 \cdot 6 = 48, \qquad |\mathrm{GL}_3(\mathbb{F}_2)| = 7 \cdot 6 \cdot 4 = 168, \qquad |\mathrm{GL}_2(\mathbb{F}_5)| = 24 \cdot 20 = 480 . $$

Hãy rút nhân tử $p^i$ ra khỏi mỗi thừa số: $p^n - p^i = p^i (p^{n-i} - 1)$. Nhân tử thứ hai không phải là bội của $p$, nên lũy thừa lớn nhất của $p$ chia hết $|\mathrm{GL}_n(\mathbb{F}_p)|$ là
$$ p^{0 + 1 + \dots + (n - 1)} = p^{n(n-1)/2} . $$
Đây là cấp của một $p$-nhóm con Sylow. Hãy tìm một nhóm con có số phần tử như vậy: có $n(n-1)/2$ phần tử nằm phía trên đường chéo của một ma trận $n \times n$.

## Nhóm tam giác đơn vị

::: definition def:syl-unitriangular (Ma trận tam giác đơn vị)
Một ma trận $n \times n$ là tam giác đơn vị trên khi các phần tử phía dưới đường chéo của nó bằng 0 và các phần tử trên đường chéo bằng 1. **Nhóm tam giác đơn vị** $U_n(\mathbb{F})$ là tập các ma trận tam giác đơn vị trên cỡ $n \times n$ trên một trường $\mathbb{F}$, với phép nhân ma trận.
:::

::: lean def:syl-unitriangular
:::

::: proposition prop:syl-unitriangular (Một nhóm con Sylow của $\mathrm{GL}_n$)
$U_n(\mathbb{F})$ là một nhóm con của $\mathrm{GL}_n(\mathbb{F})$. Trên $\mathbb{F}_p$, nó có $p^{n(n-1)/2}$ phần tử, nên nó là một $p$-nhóm con Sylow của $\mathrm{GL}_n(\mathbb{F}_p)$.
:::

::: proof
Cho $A$ và $B$ là tam giác đơn vị trên. Phần tử $(AB)_{ij} = \sum_l a_{il} b_{lj}$ chỉ có số hạng khác không khi $i \leq l \leq j$. Vậy nó bằng 0 khi $i > j$, và bằng $a_{ii} b_{ii} = 1$ khi $i = j$. Do đó $AB$ là tam giác đơn vị trên. Viết $A = I + N$, trong đó $N$ có các số không trên và phía dưới đường chéo. Cũng bằng cách đếm số hạng như vậy, phần tử $(N^j)_{il}$ bằng 0 trừ khi $l \geq i + j$, nên $N^n = 0$. Do đó
$$ (I + N)(I - N + N^2 - \dots + (-1)^{n-1} N^{n-1}) = I + (-1)^{n-1} N^n = I , $$
nên $A$ khả nghịch, và nghịch đảo $I - N + N^2 - \dots + (-1)^{n-1} N^{n-1}$ của nó là tam giác đơn vị trên. Vậy $U_n(\mathbb{F})$ là một nhóm con. Trên $\mathbb{F}_p$, mỗi phần tử trong $n(n-1)/2$ phần tử phía trên đường chéo nhận $p$ giá trị.
:::

Theo @thm:syl-second, mọi $p$-nhóm con Sylow của $\mathrm{GL}_n(\mathbb{F}_p)$ là một nhóm con liên hợp $g U_n(\mathbb{F}_p) g^{-1}$. Theo ngôn ngữ của A1, nó là tập các ma trận tam giác đơn vị trong cơ sở cho bởi các cột của $g$.

Với $n = 3$ và $p = 3$, nhóm $U_3(\mathbb{F}_3)$ có 27 phần tử
$$ M(a, b, c) = \begin{bmatrix} 1 & a & c \\ 0 & 1 & b \\ 0 & 0 & 1 \end{bmatrix} , \qquad a, b, c \in \mathbb{F}_3 , $$
mà bạn có thể vẽ như các điểm của một hộp 3 nhân 3 nhân 3 (@fig:syl-heisenberg). Đây là nhóm của @exr:act-heisenberg. Tâm của nó là tập gồm ba ma trận $M(0, 0, c)$.

::: figure fig:syl-heisenberg {fig=a3-syl-heisenberg width=0.55}
27 ma trận $M(a, b, c)$ của $U_3(\mathbb{F}_3)$ như các điểm của một hộp. Ba điểm lớn trên đường thẳng đứng $a = b = 0$ tạo thành tâm. $U_3(\mathbb{F}_3)$ là một 3-nhóm con Sylow của $\mathrm{GL}_3(\mathbb{F}_3)$, nhóm có cấp $26 \cdot 24 \cdot 18 = 11232 = 27 \cdot 416$.
:::

::: example ex:syl-gl-counts (Đếm các nhóm con Sylow của các nhóm ma trận)
1. $\mathrm{GL}_2(\mathbb{F}_3)$ có cấp $48 = 16 \cdot 3$, và $U_2(\mathbb{F}_3)$ là nhóm con cấp 3 gồm các ma trận $\begin{bmatrix} 1 & b \\ 0 & 1 \end{bmatrix}$. Các ma trận này giữ cố định mỗi vectơ trên đường thẳng qua $(1, 0)$. Một 3-nhóm con Sylow $gU_2g^{-1}$ giữ cố định các vectơ của đường thẳng qua cột thứ nhất của $g$, và các đường thẳng khác nhau cho các nhóm con khác nhau. $\mathbb{F}_3^2$ có $8/2 = 4$ đường thẳng qua gốc tọa độ, nên $n_3 = 4$. Thật vậy, $4$ chia hết 16 và $4 \equiv 1 \pmod 3$.
2. $\mathrm{GL}_3(\mathbb{F}_2)$ có cấp $168 = 8 \cdot 3 \cdot 7$. Chương trình của @sec:syl-conjugacy, chạy trên tác động của nhóm lên 7 vectơ khác không của $\mathbb{F}_2^3$, tìm được $n_2 = 21$, $n_3 = 28$ và $n_7 = 8$. Hãy kiểm tra chúng với @thm:syl-third: $21$ chia hết 21 và là số lẻ, $28$ chia hết 56 và $28 \equiv 1 \pmod 3$, và $8$ chia hết 24 và $8 \equiv 1 \pmod 7$.
:::

Số đếm $n_7$ trong ví dụ thứ hai cho $8 \cdot 6 = 48$ phần tử cấp 7, vì hai nhóm con cấp 7 chỉ giao nhau tại $e$. @sec:syl-not-simple dùng các phép đếm kiểu này.

::: check chk:syl-matrix
1. Tìm $|\mathrm{GL}_2(\mathbb{F}_7)|$ và cấp của các 7-nhóm con Sylow của nó.
2. Chứng tỏ rằng $U_2(\mathbb{F}_p)$ đẳng cấu với $\mathbb{Z}/p$.
3. Một 2-nhóm con Sylow của $\mathrm{GL}_4(\mathbb{F}_2)$ có cấp bao nhiêu?
:::

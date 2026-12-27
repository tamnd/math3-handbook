---
title: Phép khử
source: content/A1-linear-algebra/02-systems/02-elimination.md
source_hash: "c11cd0f1"
translator: agent
reviewed_by: ""
---

Trở lại hai phương trình của @eq:two-by-two, $x - 2y = 1$ và $3x + 2y = 11$. Lấy phương trình thứ hai trừ đi 3 lần phương trình thứ nhất. Các số hạng chứa $x$ triệt tiêu, $3x - 3x = 0$, và phần còn lại là

$$ (3x + 2y) - 3(x - 2y) = 11 - 3, \quad\text{tức là,}\quad 8y = 8. $$

Vậy $y = 1$, và phương trình thứ nhất cho $x = 1 + 2y = 3$. Đó là toàn bộ ý tưởng của phép khử: tổ hợp các phương trình để một ẩn biến mất, giải bài toán nhỏ hơn, rồi quay lại tìm ẩn đã tạm gác sang một bên.

Vì sao đáp số đúng? Cặp phương trình mới, $x - 2y = 1$ và $8y = 8$, là một hệ khác, và @fig:row-op-pencil cho thấy đường thẳng thứ hai của nó là một đường thẳng khác. Nhưng đường thẳng mới vẫn đi qua đúng điểm $(3, 1)$. Đó không phải là ngẫu nhiên. Nếu một điểm thỏa mãn cả hai phương trình cũ thì nó thỏa mãn tổ hợp của chúng. Ngược lại, nếu một điểm thỏa mãn $x - 2y = 1$ và $8y = 8$, thì cộng trở lại 3 lần phương trình thứ nhất ta lại được $3x + 2y = 11$. Vậy hệ cũ và hệ mới có cùng tập nghiệm.

::: figure fig:row-op-pencil {fig=a1-row-op-pencil width=0.55}
Một bước khử trong hình ảnh theo hàng. Phép biến đổi $R_2 \to R_2 - 3R_1$ thay đường thẳng $3x + 2y = 11$ bằng đường thẳng $8y = 8$. Đường thẳng mới dễ đọc hơn, và nó đi qua cùng điểm $(3, 1)$.
:::

Mục này biến ý tưởng trên thành một phương pháp cho số phương trình bất kỳ. Ta cần ba thứ: một cách viết hệ gọn gàng, một danh sách các bước biến đổi không bao giờ làm thay đổi tập nghiệm, và một cách kết thúc khi hệ đã có dạng tam giác.

## Ma trận mở rộng

Khi khử, các tên $x$, $y$, $z$ chỉ đi theo cho có; các con số mới làm việc. Vì vậy ta bỏ tên đi và giữ lại các số.

::: definition def:augmented-matrix (Ma trận mở rộng)
**Ma trận mở rộng** của hệ phương trình tuyến tính $A\mathbf{x} = \mathbf{b}$ gồm $m$ phương trình và $n$ ẩn là ma trận $[A \mid \mathbf{b}]$ cỡ $m \times (n + 1)$ có $n$ cột đầu là các cột của $A$ và cột cuối là $\mathbf{b}$.
:::

::: lean def:augmented-matrix
:::

Hàng $i$ của $[A \mid \mathbf{b}]$ là phương trình thứ $i$ của hệ, viết thành một danh sách $n + 1$ số. Ma trận mở rộng của @eq:three-by-three là

$$ [A \mid \mathbf{b}] = \left[\begin{array}{rrr|r} 1 & 1 & 1 & 6 \\ 2 & 1 & -1 & 1 \\ 1 & -1 & 2 & 5 \end{array}\right]. $$

Vạch đứng nhắc ta rằng cột cuối chứa các vế phải. Nó không phải là một phần của ma trận.

## Phép biến đổi hàng

Có ba cách biến đổi phương trình không bao giờ làm thay đổi tập nghiệm: viết các phương trình theo một thứ tự khác, nhân một phương trình với một số khác không, và cộng một bội của phương trình này vào phương trình khác. Trên ma trận mở rộng, chúng tác động lên các hàng.

::: definition def:row-operation (Phép biến đổi hàng)
Một **phép biến đổi hàng** trên một ma trận là một trong ba thao tác: đổi chỗ hai hàng; nhân một hàng với một số khác không; cộng một bội của một hàng vào một hàng khác.
:::

::: lean def:row-operation
:::

Ta viết $R_i$ cho hàng $i$. Khi đó ba loại phép biến đổi là $R_i \leftrightarrow R_j$ (đổi chỗ hàng $i$ và hàng $j$), $R_i \to cR_i$ với $c \neq 0$ (nhân hàng $i$ với $c$), và $R_i \to R_i + cR_j$ với $i \neq j$ (cộng $c$ lần hàng $j$ vào hàng $i$). Ở loại cuối, chỉ hàng $i$ thay đổi; hàng $j$ giữ nguyên. Khi $c$ âm, ta viết $R_i \to R_i - 3R_j$ thay cho $R_i \to R_i + (-3)R_j$.

Mỗi phép biến đổi hàng có thể được hoàn tác bằng một phép biến đổi hàng cùng loại. Một phép đổi chỗ được hoàn tác bằng chính phép đổi chỗ đó. Nhân hàng $i$ với $c$ được hoàn tác bằng cách nhân nó với $1/c$, số này tồn tại vì $c \neq 0$. Cộng $c$ lần hàng $j$ vào hàng $i$ được hoàn tác bằng cách cộng $-c$ lần hàng $j$ vào hàng $i$, vì hàng $j$ không thay đổi. Đó là lý do mỗi thao tác trong ba thao tác trên được phép, và vì sao “nhân một hàng với 0” không nằm trong số đó: nó không hoàn tác được.

::: definition def:row-equivalent (Ma trận tương đương hàng)
Hai ma trận $A$ và $B$ cùng cỡ là **tương đương hàng** nếu có một dãy hữu hạn các phép biến đổi hàng biến $A$ thành $B$. Ta viết $A \sim B$.
:::

::: lean def:row-equivalent
:::

Vì mỗi bước đều hoàn tác được nên $A \sim B$ kéo theo $B \sim A$: thực hiện các bước ngược theo thứ tự ngược lại. Ngoài ra $A \sim A$ (dãy rỗng), và $A \sim B$ cùng với $B \sim C$ cho $A \sim C$. Bây giờ ta có thể phát biểu sự kiện làm cho phép khử đúng đắn.

::: theorem thm:row-operations-preserve (Phép biến đổi hàng giữ nguyên tập nghiệm)
Một phép biến đổi hàng trên ma trận mở rộng $[A \mid \mathbf{b}]$ không làm thay đổi tập nghiệm của $A\mathbf{x} = \mathbf{b}$. Do đó các ma trận mở rộng tương đương hàng cho các hệ có cùng tập nghiệm.
:::

::: proof
Cho $[A' \mid \mathbf{b}']$ là kết quả của một phép biến đổi hàng trên $[A \mid \mathbf{b}]$. Ký hiệu $E_i$ là phương trình thứ $i$ của hệ cũ và $E'_i$ là phương trình thứ $i$ của hệ mới. Trước hết ta chứng minh mọi nghiệm $\mathbf{x}$ của hệ cũ đều là nghiệm của hệ mới.

Đổi chỗ hàng $i$ và hàng $j$ chỉ liệt kê cùng các phương trình theo thứ tự khác, nên $\mathbf{x}$ thỏa mãn tất cả chúng. Nhân hàng $i$ với $c$ biến $E_i$, tức là $a_{i1}x_1 + \dots + a_{in}x_n = b_i$, thành $ca_{i1}x_1 + \dots + ca_{in}x_n = cb_i$; nếu $\mathbf{x}$ thỏa mãn $E_i$ thì nhân hai vế với $c$ cho thấy nó thỏa mãn $E'_i$. Cộng $c$ lần hàng $j$ vào hàng $i$ biến $E_i$ thành phương trình $\sum_k (a_{ik} + ca_{jk})x_k = b_i + cb_j$; nếu $\mathbf{x}$ thỏa mãn $E_i$ và $E_j$ thì vế trái bằng $\sum_k a_{ik}x_k + c\sum_k a_{jk}x_k = b_i + cb_j$. Các phương trình khác không đổi. Vậy trong mọi trường hợp, $\mathbf{x}$ là nghiệm của hệ mới.

Đối với chiều ngược lại, hệ mới trở về hệ cũ bằng một phép biến đổi hàng, đó là bước ngược đã mô tả ở trên. Áp dụng lập luận của đoạn đầu cho bước này, ta thấy mọi nghiệm của hệ mới đều là nghiệm của hệ cũ. Vậy hai tập nghiệm bằng nhau.

Với các ma trận mở rộng tương đương hàng, ta áp dụng điều trên cho từng bước của dãy nối chúng. Tập nghiệm không đổi sau bước thứ nhất, không đổi sau bước thứ hai, và cứ thế đến bước cuối cùng.
:::

## Phép khử và thế ngược

Nhờ các phép biến đổi hàng, ta có thể đưa một hệ về dạng giải được từ dưới lên. **Phép khử** dùng các phép biến đổi hàng để làm triệt tiêu các phần tử nằm dưới đường chéo, lần lượt từng cột, từ trái sang phải. Trong mỗi cột, phần tử trên đường chéo khử các phần tử nằm dưới nó. Nếu phần tử đó là $p$ và một phần tử bên dưới nó ở hàng $i$ là $q$, thì bước $R_i \to R_i - (q/p)R_k$ biến phần tử ấy thành không. Số $q/p$ là hệ số nhân.

::: example ex:elimination-three (Phép khử trên ví dụ xuyên suốt)
Bắt đầu với ma trận mở rộng của @eq:three-by-three. Ở cột 1, phần tử trên đường chéo là 1. Các bước $R_2 \to R_2 - 2R_1$ và $R_3 \to R_3 - R_1$ khử các phần tử nằm dưới nó:

$$ \left[\begin{array}{rrr|r} 1 & 1 & 1 & 6 \\ 2 & 1 & -1 & 1 \\ 1 & -1 & 2 & 5 \end{array}\right] \longrightarrow \left[\begin{array}{rrr|r} 1 & 1 & 1 & 6 \\ 0 & -1 & -3 & -11 \\ 0 & -2 & 1 & -1 \end{array}\right]. $$

Với hàng thứ hai: $2 - 2 \cdot 1 = 0$, $1 - 2 \cdot 1 = -1$, $-1 - 2 \cdot 1 = -3$ và $1 - 2 \cdot 6 = -11$. Ở cột 2, phần tử trên đường chéo bây giờ là $-1$, và phần tử bên dưới nó là $-2$, nên hệ số nhân là $(-2)/(-1) = 2$ và bước khử là $R_3 \to R_3 - 2R_2$:

$$ \left[\begin{array}{rrr|r} 1 & 1 & 1 & 6 \\ 0 & -1 & -3 & -11 \\ 0 & -2 & 1 & -1 \end{array}\right] \longrightarrow \left[\begin{array}{rrr|r} 1 & 1 & 1 & 6 \\ 0 & -1 & -3 & -11 \\ 0 & 0 & 7 & 21 \end{array}\right]. $$

Ba thành phần cuối của hàng cuối là $(-2 + 2, \; 1 + 6, \; -1 + 22) = (0, 7, 21)$. Bây giờ hệ có dạng tam giác:

$$ \begin{aligned} x + y + z &= 6 \\ -y - 3z &= -11 \\ 7z &= 21 \end{aligned} $$

Đọc từ dưới lên. Phương trình cuối cho $z = 3$. Phương trình giữa cho $-y = -11 + 3z = -2$, nên $y = 2$. Phương trình đầu cho $x = 6 - y - z = 1$. Nghiệm là $(1, 2, 3)$, chính là điểm trong @fig:systems-opening.
:::

Các số 1, $-1$ và 7 trên đường chéo của hệ tam giác đã làm việc: mỗi số khử cột của nó. @sec:row-reduction gọi chúng là các phần tử trụ. @fig:elimination-steps cho thấy ba bước này làm gì trong hình ảnh theo hàng. Mỗi bước thay một mặt phẳng bằng một mặt phẳng khác đi qua cùng điểm đó, và các mặt phẳng cuối cùng đơn giản hơn. Sau hai bước đầu, mặt phẳng thứ hai và thứ ba không còn phụ thuộc vào $x$, và sau bước thứ ba, mặt phẳng cuối là $z = 3$.

::: figure fig:elimination-steps {fig=a1-elimination-steps width=0.85}
Các mặt phẳng của @eq:three-by-three trong quá trình khử. (a) Hệ ban đầu. (b) Sau $R_2 \to R_2 - 2R_1$ và $R_3 \to R_3 - R_1$, mặt phẳng thứ hai và thứ ba chứa phương của trục $x$. (c) Sau $R_3 \to R_3 - 2R_2$, mặt phẳng thứ ba là $z = 3$. Nghiệm $(1, 2, 3)$ không dịch chuyển.
:::

Nửa sau của phương pháp giải một hệ tam giác từ dưới lên. Đây là phép **thế ngược**: phương trình cuối có một ẩn; giải nó, thay giá trị vừa tìm vào phương trình phía trên, phương trình này khi đó chỉ còn một ẩn, và cứ thế đi lên đến phương trình đầu. Cho $U$ là ma trận cỡ $n \times n$ có các phần tử dưới đường chéo bằng không và không có số không nào trên đường chéo, và cho $\mathbf{c}$ thuộc $\mathbb{R}^n$. Thuật toán sau giải $U\mathbf{x} = \mathbf{c}$.

::: algorithm alg:back-substitution (Thế ngược)
1. với $i = n, n - 1, \dots, 1$
2. | đặt $s = c_i - (u_{i,i+1}x_{i+1} + \dots + u_{in}x_n)$
3. | đặt $x_i = s / u_{ii}$
4. trả về $\mathbf{x}$
:::

Hàm Go `BackSubstitute` trong phần ví dụ làm đúng như vậy, với các hàng và cột được đánh số từ 0 theo cách của Go. Hàm `Solve` trong cùng gói thực hiện phép khử rồi gọi `BackSubstitute`, và phần kiểm thử của nó giải @eq:three-by-three và thu được $(1, 2, 3)$.

```go file=examples/A1/rref/backsub.go region=backsub
n := len(u)
x := make([]float64, n)
for i := n - 1; i >= 0; i-- { // from the last equation up
    if u[i][i] == 0 {
        return nil, ErrSingular
    }
    s := c[i]
    for j := i + 1; j < n; j++ {
        s -= u[i][j] * x[j] // move the known terms to the right
    }
    x[i] = s / u[i][i]
}
return x, nil
```

## Khi một phần tử trên đường chéo bằng không

Phép khử cần một phần tử khác không trên đường chéo để khử phần cột nằm dưới nó. Đôi khi phần tử đó bằng không. Trong hệ $y + z = 3$, $x + y = 2$, $x + z = 3$, phương trình thứ nhất không chứa $x$. Cách chữa là đổi chỗ. Đổi hai hàng đầu, $R_1 \leftrightarrow R_2$, để một phương trình có $x$ đứng đầu, rồi tiếp tục. Tổng quát, nếu phần tử trên đường chéo của cột $k$ bằng không, hãy tìm bên dưới nó một hàng có phần tử khác không ở cột $k$ và đổi hàng đó lên. Nếu mọi phần tử bên dưới cũng bằng không thì cột này không có gì để khử, và @sec:row-reduction giải thích điều đó có ý nghĩa gì đối với tập nghiệm.

::: example ex:nine-chapters (Bài toán trong Nine Chapters)
Trở lại bài toán thóc ở đầu chương, với $x$, $y$, $z$ là lượng thóc của một bó lúa loại tốt, loại vừa và loại kém. Phương pháp bàn tính của *Nine Chapters* tránh phân số cho đến bước cuối: để khử một phần tử, trước hết nó nhân hàng đó với phần tử trụ rồi trừ đi một bội của hàng chứa phần tử trụ [@hart2011, Chapter 1]. Đó là hai phép biến đổi hàng gộp làm một, một phép nhân với số khác không và một phép cộng. Ta làm theo cách đó:

$$ \left[\begin{array}{rrr|r} 3 & 2 & 1 & 39 \\ 2 & 3 & 1 & 34 \\ 1 & 2 & 3 & 26 \end{array}\right] \longrightarrow \left[\begin{array}{rrr|r} 3 & 2 & 1 & 39 \\ 0 & 5 & 1 & 24 \\ 0 & 4 & 8 & 39 \end{array}\right] \longrightarrow \left[\begin{array}{rrr|r} 3 & 2 & 1 & 39 \\ 0 & 5 & 1 & 24 \\ 0 & 0 & 36 & 99 \end{array}\right]. $$

Mũi tên thứ nhất là $R_2 \to 3R_2 - 2R_1$ và $R_3 \to 3R_3 - R_1$; chẳng hạn $3 \cdot (2, 3, 1, 34) - 2 \cdot (3, 2, 1, 39) = (0, 5, 1, 24)$. Mũi tên thứ hai là $R_3 \to 5R_3 - 4R_2$, và $5 \cdot (0, 4, 8, 39) - 4 \cdot (0, 5, 1, 24) = (0, 0, 36, 99)$. Thế ngược cho $z = 99/36 = 11/4$, rồi $5y = 24 - 11/4 = 85/4$, nên $y = 17/4$, rồi $3x = 39 - 2 \cdot 17/4 - 11/4 = 111/4$, nên $x = 37/4$. Một bó lúa tốt cho $9\frac{1}{4}$ đấu thóc, bó lúa vừa cho $4\frac{1}{4}$ và bó lúa kém cho $2\frac{3}{4}$, đúng đáp số mà *Nine Chapters* đưa ra.
:::

::: lean thm:row-operations-preserve
:::

Đây là phát biểu hình thức đầu tiên của tập sách. Khung trên trình bày định lý đúng như nó được phát biểu và chứng minh trong math3-lean, thư viện Lean đi kèm cuốn sách này; phụ lục “Cách đọc Lean” giải thích cách đọc nó. Bạn có thể bỏ qua mọi khung Lean: phần văn bản không bao giờ phụ thuộc vào chúng.

::: pitfall pit:right-side
Một phép biến đổi hàng tác động lên cả hàng, kể cả vế phải. Từ $x - 2y = 1$ và $3x + 2y = 11$, bước $R_2 \to R_2 - 3R_1$ cho $8y = 8$. Nếu quên cột cuối, bạn sẽ được $8y = 11$ và đáp số sai $y = 11/8$.
:::

::: pitfall pit:one-at-a-time
Hãy thực hiện từng phép biến đổi một, mỗi phép trên các hàng hiện thời. Với $x + y = 2$, $x - y = 0$, hai bước “$R_1 \to R_1 - R_2$ và $R_2 \to R_2 - R_1$”, nếu cả hai đều tính từ các hàng cũ, sẽ cho $2y = 2$ và $-2y = -2$. Cặp phương trình đó đã mất $x$: mọi điểm $(x, 1)$ đều là nghiệm. Làm đúng thứ tự thì bước thứ hai dùng $R_1$ mới và cho $R_2 = (x - y) - 2y$, tức là $x - 3y = -2$, và hệ vẫn có nghiệm duy nhất $(1, 1)$.
:::

::: check chk:elimination
1. Giải hệ $2x + y = 5$, $4x - y = 7$ bằng phép khử và thế ngược.
2. Phép biến đổi hàng nào hoàn tác $R_3 \to R_3 - 4R_1$?
3. $R_1 \to 2R_1 + R_2$ có phải là một phép biến đổi hàng không? Nó có làm thay đổi tập nghiệm không?
4. Phép khử đã đưa một hệ về $x + y + z = 2$, $y - z = 1$, $2z = 4$. Tìm $x$, $y$ và $z$.
:::

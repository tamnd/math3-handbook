---
title: "Dãy con và phép gióng hàng"
source: content/D12-algorithms/08-dynamic-programming/03-dyp-sequences.md
source_hash: "286f3aec"
translator: agent
reviewed_by: ""
---

## Dãy con tăng

Chương 4 của D1 chia các lá bài thành các chồng để tìm một dãy con tăng dài nhất của $a_1, \dots, a_n$ trong $O(n \log n)$ bước (@alg:patience-sorting, @prop:patience-sorting). Đây là quy hoạch động đơn giản, và sau đó lại là các chồng bài như một bảng tốt hơn cho cùng bài toán.

Cho $\ell(j)$ là độ dài của một dãy con tăng dài nhất kết thúc tại $a_j$. Một dãy con như vậy là số hạng duy nhất $a_j$, hoặc một dãy con dài nhất kết thúc tại một $a_i$ nào đó với $i < j$ và $a_i < a_j$, theo sau bởi $a_j$. Vậy
$$
\ell(j) = 1 + \max\{\ell(i) : i < j,\ a_i < a_j\},
$$
với giá trị lớn nhất của tập rỗng được lấy là 0, và câu trả lời là $\max_j \ell(j)$. Bài toán con $j$ có $j - 1$ cung, nên chi phí là $O(n^2)$ theo @prop:dyp-memo-cost. Với $3, 1, 4, 1, 5, 9, 2, 6, 5, 3$, các giá trị là $1, 1, 2, 1, 3, 4, 2, 4, 3, 3$, và câu trả lời là 4, chẳng hạn $1, 4, 5, 6$.

```go file=examples/D12/dynprog/sequences.go region=lis
l := make([]int, len(a)) // l[j] is the longest increasing subsequence that ends at a[j]
for j := range a {
    l[j] = 1
    for i := 0; i < j; i++ {
        if a[i] < a[j] {
            l[j] = max(l[j], l[i]+1)
        }
    }
    best = max(best, l[j])
}
```

::: algorithm alg:dyp-lis (Dãy con tăng dài nhất bằng một bảng các điểm cuối)
Đầu vào: một dãy số $a_1, \dots, a_n$.

1. đặt $L = 0$
2. với $j = 1, \dots, n$:
3. $\quad$ tìm $k$ nhỏ nhất với $1 \le k \le L$ và $T[k] \ge a_j$, bằng tìm kiếm nhị phân, hoặc đặt $k = L + 1$ nếu không có
4. $\quad$ đặt $T[k] = a_j$, và nếu $k = L + 1$ thì đặt $L = L + 1$
5. trả về $L$
:::

Mảng $T$ chứa các lá trên cùng của các chồng bài của @alg:patience-sorting. Mệnh đề dưới đây đọc chúng như một bảng của một quy hoạch động.

::: proposition prop:dyp-lis-patience (Các lá trên cùng là các điểm cuối nhỏ nhất) {lean="none: thư viện này chưa phát biểu sắp xếp patience"}
Sau bước $j$ của @alg:dyp-lis, với mỗi $k \le L$, mục $T[k]$ là số hạng cuối nhỏ nhất của một dãy con tăng có độ dài $k$ trong $a_1, \dots, a_j$, và không tồn tại dãy con tăng nào có độ dài $L + 1$. Vậy $T[1] < T[2] < \dots < T[L]$, và đầu ra $L$ là độ dài của một dãy con tăng dài nhất.
:::

::: proof
Viết $E_j(k)$ cho số hạng cuối nhỏ nhất của một dãy con tăng có độ dài $k$ trong $a_1, \dots, a_j$, với $E_j(k) = \infty$ nếu không có. Các giá trị $E_j(k)$ tăng ngặt theo $k$: nếu một dãy con có độ dài $k + 1$ kết thúc tại $e$, thì $k$ số hạng đầu của nó kết thúc dưới $e$.

Dùng quy nạp theo $j$, không có gì để chứng minh với $j = 0$. Một dãy con tăng của $a_1, \dots, a_j$ hoặc tránh $a_j$, hoặc kết thúc tại $a_j$ và các số hạng khác của nó tạo thành một dãy con của $a_1, \dots, a_{j-1}$ kết thúc dưới $a_j$. Vậy $E_j(k) = a_j$ nếu $E_{j-1}(k-1) < a_j < E_{j-1}(k)$ hoặc $k = 1$ và $a_j < E_{j-1}(1)$, và $E_j(k) = E_{j-1}(k)$ trong mọi trường hợp khác. Vì các $E_{j-1}$ tăng dần, $k$ duy nhất có thể thay đổi là $k$ nhỏ nhất với $E_{j-1}(k) \ge a_j$. Đây là $k$ của bước 3, và bước 4 đặt $T[k] = a_j$. Nếu $k = L + 1$, thì $a_j$ kết thúc một dãy con có độ dài $L + 1$, nên $L$ tăng thêm một.
:::

Bảng $\ell$ có một mục cho mỗi vị trí. Bảng $T$ có một mục cho mỗi độ dài và chỉ giữ điểm cuối tốt nhất cho độ dài đó. Đây là một tập bài toán con nhỏ hơn với cùng thông tin, và thứ tự của $T$ cho phép tìm kiếm nhị phân. Do đó chi phí giảm từ $O(n^2)$ xuống $O(n \log n)$.

## Dãy con chung dài nhất

Một dãy $z$ là một *dãy con* của $x$ nếu $z$ thu được từ $x$ bằng cách xóa một số số hạng, với thứ tự được giữ nguyên. Với các từ ALGEBRA và LIBRARY, LBRA là một dãy con của cả hai.

::: definition def:dyp-lcs (Dãy con chung dài nhất)
Cho $x = x_1 \cdots x_m$ và $y = y_1 \cdots y_n$ là các từ trên một bảng chữ cái. Một **dãy con chung dài nhất** của $x$ và $y$ là một từ có độ dài lớn nhất là dãy con của cả $x$ và $y$. Viết $\operatorname{lcs}(x, y)$ cho độ dài của nó.
:::

::: lean def:dyp-lcs
:::

Các bài toán con là các cặp tiền tố. Cho $x_{\le i} = x_1 \cdots x_i$ và $c(i, j) = \operatorname{lcs}(x_{\le i}, y_{\le j})$.

::: theorem thm:dyp-lcs (Hệ thức truy hồi cho dãy con chung)
Với mọi $i, j \ge 0$, $c(i, 0) = c(0, j) = 0$. Với $i, j \ge 1$,
$$
c(i, j) = \begin{cases} c(i - 1, j - 1) + 1 & \text{nếu } x_i = y_j, \\ \max\bigl(c(i - 1, j),\ c(i, j - 1)\bigr) & \text{nếu } x_i \ne y_j. \end{cases}
$$
:::

::: proof
Một từ rỗng chỉ có dãy con rỗng, nên dòng thứ nhất đúng. Cho $i, j \ge 1$, và cho $z = z_1 \cdots z_k$ là một dãy con chung dài nhất của $x_{\le i}$ và $y_{\le j}$.

Cho $x_i = y_j$. Nếu $z_k \ne x_i$, hoặc $z$ rỗng, thì $z x_i$ là một dãy con chung dài hơn, điều này sai. Vậy $z_k = x_i = y_j$. Ta có thể lấy số hạng $z_k$ từ vị trí $i$ của $x$ và từ vị trí $j$ của $y$, vì cả hai đều là các chữ cái cuối. Khi đó $z_1 \cdots z_{k-1}$ là một dãy con chung của $x_{\le i-1}$ và $y_{\le j-1}$, nên $k - 1 \le c(i-1, j-1)$. Ngược lại, một dãy con chung của các tiền tố ngắn hơn, theo sau bởi $x_i$, là một dãy con chung của $x_{\le i}$ và $y_{\le j}$. Vậy $c(i, j) = c(i-1, j-1) + 1$.

Cho $x_i \ne y_j$. Số hạng cuối của $z$ không thể dùng cả $x_i$ và $y_j$. Nếu nó không dùng $x_i$, thì $z$ là một dãy con chung của $x_{\le i-1}$ và $y_{\le j}$. Nếu nó không dùng $y_j$, thì $z$ là một dãy con chung của $x_{\le i}$ và $y_{\le j-1}$. Vậy $k$ nhiều nhất bằng giá trị lớn nhất, và giá trị lớn nhất nhiều nhất bằng $k$, vì một dãy con chung của các tiền tố ngắn hơn là một dãy con chung của $x_{\le i}$ và $y_{\le j}$.
:::

::: lean thm:dyp-lcs
:::

::: algorithm alg:dyp-lcs (Dãy con chung dài nhất)
Đầu vào: các từ $x_1 \cdots x_m$ và $y_1 \cdots y_n$.

1. đặt $c(i, 0) = 0$ và $c(0, j) = 0$ với mọi $i$ và $j$
2. với $i = 1, \dots, m$, với $j = 1, \dots, n$: tính $c(i, j)$ theo @thm:dyp-lcs
3. đặt $i = m$, $j = n$ và $z$ rỗng; chừng nào $i > 0$ và $j > 0$:
4. $\quad$ nếu $x_i = y_j$: đặt $x_i$ vào trước $z$, và đặt $i = i - 1$, $j = j - 1$
5. $\quad$ ngược lại nếu $c(i - 1, j) \ge c(i, j - 1)$: đặt $i = i - 1$, ngược lại đặt $j = j - 1$
6. trả về $z$
:::

Bảng có $(m+1)(n+1)$ mục và mỗi mục dùng nhiều nhất ba mục khác, nên thời gian và bộ nhớ là $O(mn)$. Việc đi ngược mất nhiều nhất $m + n$ bước. @fig:dyp-lcs-table cho thấy bảng cho ALGEBRA và LIBRARY.

::: figure fig:dyp-lcs-table {fig=d12-dyp-lcs-table width=0.62}
Bảng $c(i, j)$ cho các tiền tố của ALGEBRA (các hàng) và LIBRARY (các cột). Các ô tô bóng là đường đi ngược từ góc, và các chỗ khớp L, B, R, A trên đó, có màu nhấn, tạo thành một dãy con chung dài nhất có độ dài 4.
:::

```go file=examples/D12/dynprog/sequences.go region=lcs
c := make([][]int, m+1) // c[i][j] is the length for the prefixes x[:i] and y[:j]
for i := range c {
    c[i] = make([]int, n+1)
}
for i := 1; i <= m; i++ {
    for j := 1; j <= n; j++ {
        if x[i-1] == y[j-1] {
            c[i][j] = c[i-1][j-1] + 1
        } else {
            c[i][j] = max(c[i-1][j], c[i][j-1])
        }
    }
}
```

Mỗi hàng của bảng chỉ dùng hàng phía trên nó. Vậy hai hàng cho $\operatorname{lcs}(x, y)$ trong bộ nhớ $O(n)$, nhưng khi đó việc đi ngược không có bảng để đi trên đó. Hirschberg tìm ra một cách vượt qua điều này [@hirschberg1975]. Ông tính hàng giữa từ trên xuống và từ dưới lên, tìm nơi một đường đi tối ưu cắt qua nó, và đệ quy trên hai nửa. Thời gian vẫn là $O(mn)$ và bộ nhớ giảm xuống $O(m + n)$, với chính dãy con là đầu ra (@exr:dyp-hirschberg).

## Khoảng cách chỉnh sửa

Một trình kiểm tra chính tả tìm một từ trong từ điển gần với một từ mà người dùng đã gõ. Một thước đo độ gần đếm các thay đổi, mỗi thay đổi một chữ cái. Một *phép chèn* đặt một chữ cái vào từ, một *phép xóa* bỏ một chữ cái, và một *phép thay thế* thay một chữ cái bằng một chữ cái khác.

Các thay đổi dễ đếm hơn trong một hình. Viết $x$ phía trên $y$, từng chữ cái một, với một ký hiệu khoảng trống $-$ ở một số chỗ, sao cho cả hai hàng có cùng độ dài và không cột nào chứa hai khoảng trống. Đây là một phép **gióng hàng chuỗi** của $x$ và $y$. Một cột $(a, b)$ với $a \ne b$ là một phép thay thế, một cột $(a, -)$ là một phép xóa, và một cột $(-, b)$ là một phép chèn. Chi phí của phép gióng hàng là số cột có hai mục khác nhau.

::: definition def:dyp-edit-distance (Khoảng cách chỉnh sửa)
*Khoảng cách chỉnh sửa* $d(x, y)$ của hai từ $x$ và $y$ là chi phí nhỏ nhất của một phép gióng hàng $x$ và $y$.
:::

::: lean def:dyp-edit-distance
:::

Mỗi phép gióng hàng có chi phí $k$ cho một danh sách $k$ thay đổi biến $x$ thành $y$. Wagner và Fischer chứng minh điều ngược lại: số thay đổi ít nhất biến $x$ thành $y$ là chi phí nhỏ nhất của một phép gióng hàng [@wagner1974]. Vậy $d(x, y)$ là số ít nhất các phép chèn, phép xóa và phép thay thế biến $x$ thành $y$. Đây là khoảng cách mà Levenshtein dùng cho các mã sửa các lỗi như vậy [@levenshtein1966]. Chẳng hạn $d(\text{kitten}, \text{sitting}) = 3$: thay k bằng s và e bằng i, và chèn g.

::: theorem thm:dyp-edit-distance (Hệ thức truy hồi cho khoảng cách chỉnh sửa)
Cho $d(i, j) = d(x_{\le i}, y_{\le j})$. Khi đó $d(i, 0) = i$, $d(0, j) = j$, và với $i, j \ge 1$,
$$
d(i, j) = \min\bigl(d(i - 1, j) + 1,\ d(i, j - 1) + 1,\ d(i - 1, j - 1) + [x_i \ne y_j]\bigr),
$$
trong đó $[x_i \ne y_j]$ là 1 nếu các chữ cái khác nhau và 0 nếu chúng bằng nhau.
:::

::: proof
Một phép gióng hàng $x_{\le i}$ với từ rỗng có $i$ cột $(a, -)$, nên $d(i, 0) = i$, và theo cùng cách $d(0, j) = j$. Cho $i, j \ge 1$. Cột cuối của một phép gióng hàng $x_{\le i}$ và $y_{\le j}$ là $(x_i, -)$, $(-, y_j)$ hoặc $(x_i, y_j)$. Khi bỏ nó đi, phần còn lại là một phép gióng hàng $x_{\le i-1}$ và $y_{\le j}$, $x_{\le i}$ và $y_{\le j-1}$, hoặc $x_{\le i-1}$ và $y_{\le j-1}$. Chi phí của cột cuối là 1, 1 hoặc $[x_i \ne y_j]$. Vậy chi phí của một phép gióng hàng tối ưu ít nhất bằng giá trị nhỏ nhất. Ngược lại, mỗi trường hợp trong ba trường hợp, với một phép gióng hàng tối ưu của các tiền tố nhỏ hơn, cho một phép gióng hàng $x_{\le i}$ và $y_{\le j}$ với chi phí đó. Vậy $d(i, j)$ nhiều nhất bằng giá trị nhỏ nhất.
:::

::: lean thm:dyp-edit-distance
:::

::: algorithm alg:dyp-edit-distance (Khoảng cách chỉnh sửa)
Đầu vào: các từ $x_1 \cdots x_m$ và $y_1 \cdots y_n$.

1. đặt $d(i, 0) = i$ với $i = 0, \dots, m$ và $d(0, j) = j$ với $j = 0, \dots, n$
2. với $i = 1, \dots, m$, với $j = 1, \dots, n$: tính $d(i, j)$ theo @thm:dyp-edit-distance
3. trả về $d(m, n)$, và đi ngược từ $(m, n)$ qua một số hạng cho giá trị nhỏ nhất để tìm một phép gióng hàng tối ưu
:::

```go file=examples/D12/dynprog/sequences.go region=edit-distance
d := make([][]int, m+1) // d[i][j] is the distance of x[:i] and y[:j]
for i := range d {
    d[i] = make([]int, n+1)
    d[i][0] = i
}
for j := 0; j <= n; j++ {
    d[0][j] = j
}
for i := 1; i <= m; i++ {
    for j := 1; j <= n; j++ {
        sub := 1
        if x[i-1] == y[j-1] {
            sub = 0
        }
        d[i][j] = min(d[i-1][j]+1, d[i][j-1]+1, d[i-1][j-1]+sub)
    }
}
```

Chi phí lại là thời gian $O(mn)$, và hai hàng cho khoảng cách trong bộ nhớ $O(n)$. Một phép gióng hàng tối ưu không nhất thiết duy nhất. @fig:dyp-alignment cho thấy hai phép gióng hàng LOGARITHM và ALGORITHM, mỗi phép có chi phí 3, và hai phép này là tất cả các phép tối ưu.

::: figure fig:dyp-alignment {fig=d12-dyp-alignment width=0.8}
Hai phép gióng hàng tối ưu của LOGARITHM và ALGORITHM. Các cột có chi phí 1 có màu nhấn. Phép thứ nhất dùng ba phép thay thế. Phép thứ hai dùng một phép chèn, một phép thay thế và một phép xóa. Cả hai có chi phí 3, nên $d = 3$.
:::

Khoảng cách chỉnh sửa là một mêtric trên các từ: nó bằng 0 chỉ với các từ bằng nhau, nó đối xứng, và nó thỏa mãn bất đẳng thức tam giác, vì hai danh sách thay đổi có thể nối với nhau. Trong sinh học, các chữ cái là các bazơ của DNA hoặc các axit amin của một protein. Needleman và Wunsch chấm điểm một phép gióng hàng hai protein bằng một điểm cho mỗi cặp chữ cái và một mức phạt cho mỗi khoảng trống. Họ tìm điểm tốt nhất bằng một bảng có dạng này [@needleman1970].

::: check chk:dyp-sequences
1. Tìm $\ell(j)$ và bảng $T$ sau mỗi bước với $2, 7, 1, 8, 2, 8$.
2. Tính bảng $c(i, j)$ với $x = \text{ABCB}$ và $y = \text{BACB}$, và một dãy con chung dài nhất.
3. Tính $d(\text{cat}, \text{act})$ và cho một phép gióng hàng tối ưu.
:::

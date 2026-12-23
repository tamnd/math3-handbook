---
title: "Cây tìm kiếm nhị phân"
source: content/D12-algorithms/04-data-structures/03-dst-bst.md
source_hash: "64bf9f08"
translator: agent
reviewed_by: ""
---

Một mảng đã sắp xếp tìm kiếm trong $O(\log n)$ bước, nhưng một lần chèn dời tới $n$ khóa. Một cây tìm kiếm nhị phân giữ thứ tự của các khóa trong các liên kết giữa các nút của nó, nên nó có thể chèn một khóa mà không dời các khóa khác.

## Thứ tự của cây tìm kiếm

Một [cây nhị phân]{.idx} là một [[rooted-tree|cây có gốc]] trong đó mỗi nút có nhiều nhất hai con, một con trái và một con phải, như trong D1. Cây con trái của một nút là cây con dưới con trái của nó. Chiều cao của một nút là số cạnh trên đường đi dài nhất từ nó xuống một lá, như trong Chương 2, và cây rỗng có chiều cao $-1$.

::: definition def:dst-bst (Cây tìm kiếm nhị phân)
Một **cây tìm kiếm nhị phân** là một cây nhị phân có một khóa tại mỗi nút, trong đó các khóa phân biệt và lấy từ một tập được sắp thứ tự toàn phần. Với mỗi nút $x$, mọi khóa trong cây con trái của $x$ nhỏ hơn khóa của $x$, và mọi khóa trong cây con phải của nó lớn hơn.
:::

::: lean def:dst-bst
:::

Để tìm kiếm $k$, bắt đầu ở gốc. Tại một nút $x$ có khóa $k$, dừng. Nếu $k$ nhỏ hơn khóa của $x$, đi tới con trái, ngược lại đi tới con phải. Nếu con đó không có, thì $k$ không có trong cây. Phép tìm kiếm thăm một nút trên mỗi mức, nên nó tốn $O(h)$ bước trong một cây có chiều cao $h$. Giá trị nhỏ nhất là nút trái nhất: đi theo các con trái từ gốc. Nút kế tiếp của một nút $x$ là nút trái nhất của cây con phải của nó, nếu $x$ có con phải. Ngược lại, nó là tổ tiên thấp nhất của $x$ có cây con trái chứa $x$ (@exr:dst-successor). Để chèn $k$, tìm kiếm nó. Nếu phép tìm kiếm kết thúc ở một con không có, đặt một nút mới có khóa $k$ vào đó.

::: proposition prop:dst-inorder (Duyệt trung thứ tự)
Phép duyệt trung thứ tự thăm cây con trái, rồi gốc, rồi cây con phải, mỗi cây con theo cùng cách đó. Trong một cây tìm kiếm nhị phân, nó liệt kê các khóa theo thứ tự tăng dần. Một cây nhị phân có các khóa phân biệt là một cây tìm kiếm nhị phân khi và chỉ khi phép duyệt trung thứ tự của nó liệt kê các khóa theo thứ tự tăng dần.
:::

::: proof
Bằng quy nạp mạnh theo số nút. Khẳng định đúng với cây rỗng. Gọi $r$ là gốc, có khóa $k$. Theo giả thiết quy nạp, phép duyệt cây con trái liệt kê các khóa của nó theo thứ tự tăng dần, và mọi khóa đó nhỏ hơn $k$. Điều tương tự đúng với cây con phải, có các khóa lớn hơn $k$. Vậy cả danh sách là tăng. Ngược lại, nếu danh sách là tăng, thì mỗi khóa của cây con trái đứng trước $k$ trong đó nên nhỏ hơn $k$, và mỗi khóa của cây con phải lớn hơn. Các cây con cũng có danh sách tăng, nên theo giả thiết quy nạp chúng là cây tìm kiếm.
:::

::: lean prop:dst-inorder
:::

Một cây có $n$ nút liệt kê các khóa của nó trong $O(n)$ bước, vì phép duyệt thăm mỗi nút một lần. Vậy một cây tìm kiếm sắp xếp các khóa của nó, và một phép sắp xếp bằng $n$ lần chèn làm ít nhất $\log_2 n!$ phép so sánh theo cận dưới của Chương 2.

## Xóa

Một nút có nhiều nhất một con được bỏ đi bằng cách nối con của nó, hoặc không gì cả, vào nút cha của nó. Một nút có hai con không thể bỏ đi theo cách này. Khóa của nó được thay bằng khóa của nút kế tiếp $y$ của nó, là nút trái nhất của cây con phải của nó, và $y$ được bỏ đi. Nút $y$ không có con trái, nên việc bỏ nó là trường hợp dễ.

::: algorithm alg:dst-bst-delete (Xóa khỏi một cây tìm kiếm nhị phân)
Đầu vào: một cây tìm kiếm nhị phân và một khóa $k$.

1. tìm kiếm $k$; nếu nó không có, dừng; ngược lại gọi nút của nó là $x$
2. nếu $x$ không có con trái, thay $x$ bằng cây con phải của nó
3. ngược lại, nếu $x$ không có con phải, thay $x$ bằng cây con trái của nó
4. ngược lại:
5. $\quad$ gọi nút trái nhất của cây con phải của $x$ là $y$
6. $\quad$ thay $y$ bằng cây con phải của nó, và chép khóa và giá trị của $y$ vào $x$
:::

Thứ tự vẫn đúng sau dòng 6. Khóa của $y$ là khóa nhỏ nhất trong cây con phải của $x$, nên nó lớn hơn mỗi khóa trong cây con trái và nhỏ hơn mỗi khóa khác trong cây con phải. @fig:dst-bst-delete cho thấy dòng 6 trên một cây có chiều cao 4. Phương thức Go `Delete` giữ một con trỏ $p$ tới liên kết chứa nút hiện tại, để dòng 2 là một phép gán `*p = x.right`.

::: figure fig:dst-bst-delete {fig=d12-dst-bst-delete width=1.0}
Xóa khóa 50 ở gốc, nút có hai con. Nút kế tiếp 60 của nó là nút trái nhất của cây con phải. Khóa 60 chuyển lên gốc, và cây con phải của 60, có gốc 65, thế chỗ của 60 làm con trái của 70. Chiều cao giảm từ 4 xuống 3.
:::

```go file=examples/D12/dict/bst.go region=bst-delete
func (t *BST) Delete(k int) bool {
    p := &t.root // p points to the link that holds the current node
    for *p != nil && (*p).key != k {
        if k < (*p).key {
            p = &(*p).left
        } else {
            p = &(*p).right
        }
    }
    x := *p
    if x == nil {
        return false
    }
    switch {
    case x.left == nil:
        *p = x.right
    case x.right == nil:
        *p = x.left
    default: // two children: take the successor y, the leftmost node of the right subtree
        q := &x.right
        for (*q).left != nil {
            q = &(*q).left
        }
        y := *q
        *q = y.right // y has no left child
        x.key = y.key
    }
    t.n--
    return true
}
```

Search, Insert, Delete, Min và Successor đều đi dọc theo một đường đi từ gốc, hoặc hai đường đi với Delete. Vậy mỗi thao tác tốn $O(h)$ bước. Chiều cao phụ thuộc vào thứ tự của các lần chèn. Thứ tự đã sắp xếp $1, 2, \dots, n$ cho một đường đi có chiều cao $n - 1$, như trong @fig:dst-tree-heights.

## Cây tìm kiếm ngẫu nhiên

Chèn $n$ khóa phân biệt theo một thứ tự ngẫu nhiên, với cả $n!$ thứ tự đồng khả năng. Độ sâu của một nút là số cạnh từ gốc tới nó, và một phép tìm kiếm một khóa trong cây thăm số nút bằng độ sâu của nó cộng 1.

::: proposition prop:dst-random-bst-depth (Độ sâu của một cây tìm kiếm ngẫu nhiên) {lean="none: phát biểu dùng các cây tìm kiếm dựng từ một thứ tự chèn ngẫu nhiên, mà thư viện này chưa phát biểu"}
Giả sử các khóa $1, \dots, n$ được chèn theo một thứ tự ngẫu nhiên. Tổng độ sâu của các nút có trung bình $2(n + 1)H_n - 4n$. Vậy độ sâu trung bình của một nút là $2(1 + 1/n)H_n - 4 = 2 \ln n + O(1)$.
:::

::: proof
Cố định hai khóa $i \ne j$. Mọi khóa từ $\min(i, j)$ tới $\max(i, j)$ đi theo cùng một đường đi từ gốc cho tới khi khóa đầu tiên trong số chúng được chèn, vì mọi nút trên đường đi đó chứa một khóa nằm ngoài khoảng này. Gọi $\ell$ là khóa đầu tiên của khoảng được chèn. Nếu $\ell = j$, phép tìm kiếm $i$ về sau đi qua $j$, nên $j$ là một tổ tiên của $i$. Nếu $\ell$ nằm thực sự giữa $i$ và $j$, hai khóa đi về hai phía khác nhau của $\ell$, và không khóa nào là tổ tiên của khóa kia. Nếu $\ell = i$, thì $j$ không là tổ tiên của $i$. Vậy $j$ là một tổ tiên của $i$ đúng khi $j$ đứng đầu trong $|i - j| + 1$ khóa của khoảng, và điều này có xác suất $1/(|i - j| + 1)$.

Độ sâu của $i$ là số tổ tiên thực sự của nó, nên theo tính tuyến tính của kỳ vọng (@thm:linearity-expectation-finite), tổng độ sâu có trung bình
$$
\sum_{i \ne j} \frac{1}{|i - j| + 1} = 2 \sum_{d=1}^{n-1} \frac{n - d}{d + 1} = 2 \sum_{k=2}^{n} \frac{n + 1 - k}{k} = 2(n + 1)(H_n - 1) - 2(n - 1) .
$$
Giá trị này là $2(n + 1)H_n - 4n$. Chia cho $n$, và dùng $H_n = \ln n + O(1)$ (@prop:harmonic-log).
:::

Tổng này bằng số phép so sánh trung bình của sắp xếp nhanh trong @thm:srt-quicksort-expected. Đây không phải là ngẫu nhiên. Khóa được chèn đầu tiên là gốc, và nó chia các khóa khác vào cây con trái và cây con phải, như một phần tử chốt. Mỗi khóa được so sánh với các tổ tiên của nó trên đường đi xuống, và sắp xếp nhanh so sánh mỗi khóa với các phần tử chốt ở trên nó. Với $n = 1000$, độ sâu trung bình là $10.99$, trong khi cây của @fig:dst-tree-heights có chiều cao 19. Qua 100 thứ tự ngẫu nhiên, chiều cao cuối cùng có trung bình $21.17$. Chiều cao lớn hơn độ sâu trung bình, nhưng trong các lần chạy này nó vẫn gần gấp đôi độ sâu trung bình.

::: pitfall pit:dst-sorted-input (Đầu vào đã sắp xếp tạo ra một đường đi)
@prop:dst-random-bst-depth là một trung bình trên các thứ tự ngẫu nhiên. Dữ liệu thực thường đến theo thứ tự đã sắp xếp, ví dụ các bản ghi theo ngày hoặc theo một số tăng dần. Khi đó mỗi lần chèn thêm một nút ở cuối một đường đi, và $n$ lần chèn tốn $1 + 2 + \dots + n = \Theta(n^2)$ bước. Xáo trộn các khóa trước các lần chèn chỉ có ích khi mọi khóa đã biết trước. Các cây cân bằng của hai mục tiếp theo cho $O(\log n)$ bước với mọi thứ tự.
:::

::: check chk:dst-bst
1. Chèn $8, 3, 10, 1, 6, 14, 4, 7, 13$ vào một cây tìm kiếm rỗng. Chiều cao của nó là bao nhiêu, và nút nào là nút kế tiếp của 7?
2. Xóa 3 khỏi cây này bằng @alg:dst-bst-delete. Khóa nào thế chỗ của nó?
3. Những thứ tự nào của các khóa $1, 2, 3$ cho một cây có chiều cao 1?
:::

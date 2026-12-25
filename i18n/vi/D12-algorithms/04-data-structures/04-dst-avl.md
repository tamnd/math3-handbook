---
title: "Cây AVL"
source: content/D12-algorithms/04-data-structures/04-dst-avl.md
source_hash: "410fe5b0"
translator: agent
reviewed_by: ""
---

Một cây tìm kiếm có $n$ nút có chiều cao ít nhất $\log_2(n + 1) - 1$ (@prop:tree-binary-height), và một đường đi có chiều cao $n - 1$. Một cây tìm kiếm cân bằng giữ chiều cao của nó là $O(\log n)$ sau mỗi lần chèn và xóa. Nó thay đổi hình dạng bằng các phép quay, giữ nguyên thứ tự của các khóa. Cây AVL của Adelson-Velsky và Landis [@adelson1962] là cây tìm kiếm cân bằng đầu tiên.

## Phép quay

Gọi $y$ là một nút của một cây tìm kiếm có con trái $x$. Gọi $A$ và $B$ là cây con trái và cây con phải của $x$, và $C$ là cây con phải của $y$. Một phép quay phải tại $y$ đặt $x$ vào chỗ của $y$, làm $y$ thành con phải của $x$, và làm $B$ thành cây con trái của $y$. Một phép quay trái tại $x$ hoàn tác nó. Mỗi phép trong hai phép này là một **phép quay cây**. @fig:dst-rotation cho thấy cả hai.

::: figure fig:dst-rotation {fig=d12-dst-rotation width=0.85}
Một phép quay phải tại $y$ và phép quay trái tại $x$ hoàn tác nó. Các cây con $A$, $B$ và $C$ di chuyển như các khối. Dãy trung thứ tự là $A, x, B, y, C$ ở cả hai phía. Trong phép quay phải, các nút của $A$ đi lên một mức, và các nút của $C$ đi xuống một mức.
:::

::: proposition prop:dst-rotation (Phép quay giữ thứ tự)
Một phép quay thay đổi ba liên kết, trong $O(1)$ bước. Nó giữ nguyên dãy trung thứ tự của cây. Vậy một phép quay trong một cây tìm kiếm nhị phân cho một cây tìm kiếm nhị phân với cùng các khóa.
:::

::: proof
Một phép quay phải đổi liên kết từ nút cha của $y$ thành $x$, liên kết phải của $x$ thành $y$, và liên kết trái của $y$ thành $B$. Trước phép quay, dãy trung thứ tự của cây con là $A, x, B, y, C$: cây con trái của $y$ liệt kê $A, x, B$. Sau phép quay, $x$ đứng sau cây con trái $A$ của nó và trước cây con phải của nó, có dãy là $B, y, C$. Vậy dãy lại là $A, x, B, y, C$, và phần còn lại của cây không đổi. Khẳng định cuối suy ra từ @prop:dst-inorder.
:::

::: lean prop:dst-rotation
:::

## Điều kiện cân bằng

::: definition def:dst-avl (Cây AVL)
Một **cây AVL** là một cây tìm kiếm nhị phân trong đó, tại mỗi nút, chiều cao của cây con trái và cây con phải chênh nhau nhiều nhất 1. Cây con rỗng có chiều cao $-1$.
:::

::: lean def:dst-avl
:::

Mỗi nút lưu chiều cao của nó, để việc kiểm tra cân bằng tại một nút tốn $O(1)$ bước. Câu hỏi là một cây AVL có chiều cao $h$ có thể nhỏ tới mức nào. Gọi $N(h)$ là số nút nhỏ nhất của một cây AVL có chiều cao $h$. Khi đó $N(0) = 1$ và $N(1) = 2$. Một cây nhỏ nhất có chiều cao $h \ge 2$ có một cây con có chiều cao $h - 1$ và, để nhỏ, cây con kia có chiều cao $h - 2$, và cả hai là các cây AVL nhỏ nhất với chiều cao của chúng. Vậy
$$
N(h) = N(h - 1) + N(h - 2) + 1 \quad (h \ge 2) .
$$
Các giá trị là $1, 2, 4, 7, 12, 20, 33, \dots$, và @fig:dst-avl-fibonacci cho thấy các cây với $h \le 4$.

::: figure fig:dst-avl-fibonacci {fig=d12-dst-avl-fibonacci width=1.0}
Các cây AVL nhỏ nhất có chiều cao từ 0 tới 4, với $n = 1, 2, 4, 7, 12$ nút. Với $h \ge 2$, gốc có cây có chiều cao $h - 1$ ở bên trái và cây có chiều cao $h - 2$ ở bên phải. Gốc của mỗi cây được tô bóng. Các kích thước là $F_{h+3} - 1$.
:::

::: theorem thm:dst-avl-height (Chiều cao của một cây AVL)
Một cây AVL có chiều cao $h$ có ít nhất $F_{h+3} - 1$ nút, trong đó $F_k$ là [[fibonacci-number|số Fibonacci]] thứ $k$. Vậy một cây AVL có $n$ nút có chiều cao
$$
h < 1.4405 \log_2(n + 2) - 1.3277 < 1.45 \log_2(n + 2) .
$$
:::

::: proof
Cộng 1 vào hai vế của hệ thức truy hồi: $N(h) + 1 = (N(h-1) + 1) + (N(h-2) + 1)$. Với $N(0) + 1 = 2 = F_3$ và $N(1) + 1 = 3 = F_4$, quy nạp cho $N(h) + 1 = F_{h+3}$. Gọi [[golden-ratio|tỉ số vàng]] là $\phi = (1 + \sqrt5)/2$ và đặt $\psi = (1 - \sqrt5)/2$. Theo công thức Binet (@thm:binet), $F_k = (\phi^k - \psi^k)/\sqrt5 > \phi^k/\sqrt5 - 1$, vì $|\psi| < 1$. Vậy
$$
n + 2 \ge N(h) + 2 = F_{h+3} + 1 > \phi^{h+3}/\sqrt5 .
$$
Lấy lôgarit cơ số $\phi$: $h < \log_\phi(n + 2) + \log_\phi \sqrt5 - 3$. Ta có $\log_\phi x = \log_2 x / \log_2 \phi$ với $1/\log_2 \phi = 1.44042\ldots$, và $\log_\phi \sqrt5 - 3 = -1.32772\ldots$. Điều này cho cận trên.
:::

::: lean thm:dst-avl-height
:::

Cận này gần với thực tế: các cây của @fig:dst-avl-fibonacci có chiều cao $h$ và $F_{h+3} - 1$ nút. Vậy một cây AVL có thể cao hơn một cây hoàn hảo khoảng 44 phần trăm, nhưng không cao hơn thế. Search, Min và Successor tốn $O(\log n)$ bước.

## Chèn

Một lần chèn thêm một lá và có thể làm tăng chiều cao của các nút trên đường đi từ lá mới tới gốc. Tại một nút như vậy, hai cây con khi đó có thể chênh nhau 2. Một hoặc hai phép quay sửa nút thấp nhất như vậy, và sau đó cả cây lại cân bằng.

::: algorithm alg:dst-avl-insert (Chèn vào một cây AVL)
Đầu vào: một cây AVL với chiều cao được lưu tại mỗi nút, và một khóa $k$.

1. chèn $k$ như trong một cây tìm kiếm nhị phân, làm một lá mới có chiều cao 0
2. với mỗi nút $x$ trên đường đi từ lá mới lên tới gốc:
3. $\quad$ tính lại chiều cao của $x$ từ chiều cao của các con của nó
4. $\quad$ nếu cây con trái của $x$ cao hơn 2, gọi con trái của $x$ là $\ell$:
5. $\quad\quad$ nếu cây con phải của $\ell$ cao hơn cây con trái, quay trái tại $\ell$
6. $\quad\quad$ quay phải tại $x$, và dừng
7. $\quad$ nếu cây con phải của $x$ cao hơn 2, làm các dòng 4 tới 6 với trái và phải đổi chỗ cho nhau
:::

Gọi $x$ là nút thấp nhất mất cân bằng sau dòng 1, với cây con cao hơn ở bên trái. Trước lần chèn, cây con trái có chiều cao $h + 1$ nào đó và cây con phải $R$ có chiều cao $h$. Giờ con trái $\ell$ có chiều cao $h + 2$. Một cây con của $\ell$ có chiều cao $h + 1$ và cây con kia có chiều cao $h$, vì $\ell$ cân bằng và chiều cao của nó đã tăng. Nếu cây con cao hơn là cây con trái của $\ell$, phép quay phải tại $x$ đặt $\ell$ lên trên. Cây con trái của nó có chiều cao $h + 1$, và con phải mới $x$ của nó chứa hai cây con có chiều cao $h$. Nếu cây con cao hơn là cây con phải, có gốc $g$, hai phép quay đặt $g$ lên trên. Các con $\ell$ và $x$ của nó mỗi nút nhận hai cây con có chiều cao $h$ và $h$ hoặc $h - 1$. Trong cả hai trường hợp, mỗi nút đều cân bằng và cây con có chiều cao $h + 2$, như trước lần chèn. Vậy các nút ở trên nó giữ nguyên chiều cao, và lần chèn làm nhiều nhất một phép quay đơn hoặc một phép quay kép.

```go file=examples/D12/dict/avl.go region=avl-insert
func (t *AVL) insert(x *avlNode, k int) *avlNode {
    if x == nil {
        t.n++
        return &avlNode{key: k}
    }
    switch {
    case k < x.key:
        x.left = t.insert(x.left, k)
    case k > x.key:
        x.right = t.insert(x.right, k)
    default:
        return x
    }
    return t.rebalance(x)
}

func (t *AVL) rebalance(x *avlNode) *avlNode {
    fix(x)
    switch ht(x.left) - ht(x.right) {
    case 2: // the left side is too high
        if ht(x.left.left) < ht(x.left.right) {
            x.left = t.rotateLeft(x.left) // first half of a double rotation
        }
        return t.rotateRight(x)
    case -2: // the right side is too high
        if ht(x.right.right) < ht(x.right.left) {
            x.right = t.rotateRight(x.right)
        }
        return t.rotateLeft(x)
    }
    return x
}
```

Phương thức Go gọi `rebalance` tại mỗi nút trên đường quay lên, và một nút cân bằng chỉ được tính lại chiều cao. Theo @thm:dst-avl-height và @prop:dst-rotation, một lần chèn tốn $O(\log n)$ bước và giữ một cây tìm kiếm. Phép thử chèn 20000 khóa đã sắp xếp và 20000 khóa ngẫu nhiên. Sau mỗi lần chèn, nó kiểm tra thứ tự, sự cân bằng và các chiều cao đã lưu, nó kiểm tra rằng đã làm nhiều nhất 2 phép quay, và nó kiểm tra $n \ge F_{h+3} - 1$. Phép xóa bỏ một nút như trong @alg:dst-bst-delete và sửa đường đi tới gốc theo cùng cách. Một lần xóa có thể hạ chiều cao của cây con đã sửa, nên việc sửa có thể tiếp tục đi lên theo đường đi, với tổng cộng $O(\log n)$ phép quay (@exr:dst-avl-paper).

::: check chk:dst-avl
1. Cây có gốc 5, các con 3 và 8, lá 1 dưới 3, và các lá 9 và 10 dưới 8 có phải là một cây AVL không? Nó có phải là một cây tìm kiếm không?
2. Số nút nhỏ nhất của một cây AVL có chiều cao 6 là bao nhiêu?
3. Chèn 3, 2, 1 vào một cây AVL rỗng. Phép quay nào xảy ra, và tại nút nào?
:::

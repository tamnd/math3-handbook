---
title: "Từ dự đoán tới chứng minh"
source: content/D11-olympiad-combinatorics/01-attack/03-atk-guess-to-proof.md
source_hash: "90feba6d"
translator: agent
reviewed_by: ""
---

Một dự đoán từ một bảng nói điều gì đúng; một chứng minh phải nói vì sao. Trong tổ hợp, cây cầu thường dùng là một hệ thức truy hồi: đáp số cho $n$ đến từ các đáp số cho các giá trị nhỏ hơn, và [[proof-by-induction|quy nạp]] chứng minh dự đoán. Hệ thức truy hồi đến từ cấu trúc của bài toán, không phải từ bảng: ta tìm một bản sao nhỏ hơn của bài toán bên trong bài toán lớn hơn.

## Vòng tròn Josephus

Chơi trò chơi với $2n$ người. Trong vòng đầu tiên quanh vòng tròn, những người $2, 4, \dots, 2n$ rời đi, và lượt quay lại người 1, người này được bỏ qua. Những người còn đứng là $1, 3, 5, \dots, 2n - 1$, và trò chơi tiếp tục đúng như một trò chơi với $n$ người, bắt đầu lại từ người đầu tiên trong số họ. Chỉ có tên là khác: người được gọi là $k$ trong trò chơi nhỏ là người $2k - 1$ trong trò chơi lớn.

Với $2n + 1$ người, vòng đầu tiên loại $2, 4, \dots, 2n$, và khi đó người sau $2n + 1$ là người 1, người này rời đi tiếp theo. Những người còn đứng là $3, 5, \dots, 2n + 1$, và người tiếp theo được bỏ qua là 3. Đây lại là một trò chơi với $n$ người, trong đó người được gọi là $k$ là $2k + 1$.

::: lemma lem:atk-josephus-rec (Hệ thức truy hồi chia đôi)
Với mỗi $n \ge 1$,
$$ J(2n) = 2J(n) - 1 \qquad \text{và} \qquad J(2n + 1) = 2J(n) + 1 , $$
với $J(1) = 1$.
:::

::: proof
Theo hai đoạn ở trên, một vòng quanh vòng tròn biến trò chơi với $2n$ người thành trò chơi với $n$ người dưới phép đặt lại tên $k \mapsto 2k - 1$. Nó biến trò chơi với $2n + 1$ người thành trò chơi với $n$ người dưới phép đặt lại tên $k \mapsto 2k + 1$. Người sống sót của trò chơi nhỏ là $J(n)$, nên người sống sót của trò chơi lớn là $2J(n) - 1$ hoặc $2J(n) + 1$. Với một người, người đó sống sót.
:::

::: lean lem:atk-josephus-rec
:::

::: proposition prop:atk-josephus (Người sống sót)
Nếu $n = 2^m + l$ với $m \ge 0$ và $0 \le l < 2^m$, thì $J(n) = 2l + 1$.
:::

::: proof
Ta quy nạp theo $m$. Với $m = 0$ ta có $n = 1$, $l = 0$ và $J(1) = 1$. Cho $m \ge 1$ và giả sử mệnh đề đúng với $m - 1$. Nếu $l$ chẵn, thì $n = 2k$ với $k = 2^{m-1} + l/2$ và $0 \le l/2 < 2^{m-1}$. Theo @lem:atk-josephus-rec và giả thiết quy nạp,
$$ J(n) = 2J(k) - 1 = 2\left(2 \cdot \tfrac{l}{2} + 1\right) - 1 = 2l + 1 . $$
Nếu $l$ lẻ, thì $n = 2k + 1$ với $k = 2^{m-1} + (l - 1)/2$ và $0 \le (l - 1)/2 < 2^{m-1}$, và
$$ J(n) = 2J(k) + 1 = 2\left(2 \cdot \tfrac{l - 1}{2} + 1\right) + 1 = 2l + 1 . $$
:::

::: lean prop:atk-josephus
:::

Chứng minh đi theo hình dạng của bài toán: một vòng quanh vòng tròn chia đôi nó. Phép quy nạp của ta chạy theo $m$, số chữ số nhị phân của $n$ trừ đi một, vì chia đôi $n$ bỏ đi một chữ số nhị phân. Các bài tập cho thấy $J(n)$ có một mô tả gọn gàng trong cơ số 2.

## Bài toán cái cân

Bài toán tiếp theo là Bài 4 của Olympic Toán học Quốc tế năm 2011, tổ chức tại Amsterdam [@imo2011].

::: example ex:atk-balance-problem (IMO 2011, Bài 4)
Cho $n \ge 1$. Ta có một cái cân và $n$ quả cân nặng $1, 2, 4, \dots, 2^{n-1}$ đơn vị. Ta đặt từng quả cân lên cân: ở mỗi bước ta chọn một quả cân chưa được đặt và đặt nó lên đĩa trái hoặc đĩa phải. Đĩa phải không bao giờ được nặng hơn đĩa trái. Có bao nhiêu cách đặt tất cả các quả cân?
:::

**Đọc bài toán.** Một cách đặt là một thứ tự của $n$ quả cân cùng với một đĩa cho mỗi quả cân, và hai cách khác nhau nếu thứ tự hay một đĩa khác nhau. Điều kiện phải đúng sau mỗi bước, không chỉ ở cuối. Đáp số là một số $f(n)$ cho mỗi $n$, nên ta muốn một công thức.

**Trường hợp nhỏ.** Với $n = 1$, quả cân duy nhất phải đặt bên trái: $f(1) = 1$. Với $n = 2$, vẽ mọi lựa chọn thành một cây, như trong @fig:atk-balance-tree. Nếu quả cân 2 được đặt trước, nó phải đặt bên trái, và sau đó quả cân 1 có thể đặt lên đĩa nào cũng được, vì $2 > 1$. Nếu quả cân 1 được đặt trước, nó phải đặt bên trái, và sau đó quả cân 2 cũng phải đặt bên trái, vì $2 > 1$. Vậy $f(2) = 3$.

::: figure fig:atk-balance-tree {fig=d11-atk-balance-tree}
Mọi cách đặt các quả cân 1 và 2. Mỗi tầng của cây là một bước. Một bước làm cho đĩa phải nặng hơn kết thúc nhánh của nó bằng một dấu chéo. Ba nhánh đi tới cuối, nên $f(2) = 3$.
:::

Với $n = 3$, cây quá lớn để vẽ cho thoải mái, và ở đây một chương trình giúp ích. Chương trình `Balance` trong `examples/D11/smallcases` thử mọi thứ tự và mọi đĩa, và dừng một nhánh ngay khi đĩa phải nặng hơn.

```go file=examples/D11/smallcases/smallcases.go region=balance
used := make([]bool, n)
var count func(placed, left, right int) int
count = func(placed, left, right int) int {
    if placed == n {
        return 1 // every weight is on the balance: one more way
    }
    ways := 0
    for i := 0; i < n; i++ {
        if used[i] {
            continue
        }
        used[i] = true
        w := 1 << i
        ways += count(placed+1, left+w, right) // weight i on the left pan
        if right+w <= left {
            ways += count(placed+1, left, right+w) // weight i on the right pan, if it may go there
        }
        used[i] = false
    }
    return ways
}
return count(0, 0, 0)
```

Nó cho bảng của @fig:atk-table.

::: figure fig:atk-table {fig=d11-atk-table}
Số $f(n)$ cách đặt các quả cân $1, 2, \dots, 2^{n-1}$, do chương trình tìm ra với $n \le 6$. Mỗi mục bằng mục trước nhân với một số lẻ, và các số lẻ đến theo thứ tự: 3, 5, 7, 9, 11.
:::

**Dự đoán.** Các số $1, 3, 15, 105, 945$ tăng nhanh, nên hãy nhìn vào các tỉ số: $3, 5, 7, 9$. Dự đoán là
$$ f(n) = 1 \cdot 3 \cdot 5 \cdots (2n - 1) , $$
tích của $n$ số lẻ đầu tiên. Tỉ số $f(n)/f(n-1) = 2n - 1$ gợi ý một chứng minh có thể đi thế nào: từ một cách đặt $n - 1$ quả cân, ta nên có đúng $2n - 1$ cách đặt $n$ quả cân. Vậy ta tìm một quả cân để thêm vào, và $2n - 1$ cách để thêm nó.

**Cấu trúc.** Trước khi thêm một quả cân, ta cần hiểu điều kiện rõ hơn. Các quả cân là lũy thừa của 2, và một lũy thừa của 2 lớn hơn tổng của mọi lũy thừa nhỏ hơn của 2: $2^k > 2^{k-1} + \dots + 2 + 1 = 2^k - 1$. Vậy quả cân nặng nhất trên cân quyết định đĩa nào nặng hơn.

::: lemma lem:atk-heaviest (Quả cân nặng nhất quyết định)
Tại mọi thời điểm sau bước đầu tiên, đĩa phải không nặng hơn đĩa trái khi và chỉ khi quả cân nặng nhất trên cân nằm trên đĩa trái.
:::

::: proof
Cho $2^k$ là quả cân nặng nhất trên cân. Các quả cân khác trên cân là các lũy thừa đôi một khác nhau của 2 nhỏ hơn $2^k$, nên cộng lại chúng nặng nhiều nhất $2^{k-1} + \dots + 1 = 2^k - 1 < 2^k$. Nếu $2^k$ ở bên trái, đĩa trái nặng ít nhất $2^k$ và đĩa phải nặng ít hơn $2^k$, nên đĩa phải nhẹ hơn. Nếu $2^k$ ở bên phải, cùng lập luận đó cho thấy đĩa trái nhẹ hơn.
:::

Vậy quy tắc của bài toán là: tại mọi thời điểm, quả cân nặng nhất đã được đặt nằm ở bên trái.

**Thêm quả cân nào?** Quả cân nặng nhất là một lựa chọn tồi. Một khi đã đặt xuống, nó là quả cân nặng nhất trên cân trong suốt phần còn lại của quá trình, nên nó thay đổi quy tắc cho mọi quả cân sau nó. Quả cân nhẹ nhất, 1, thì ngược lại. Nó không bao giờ là quả cân nặng nhất trên cân, trừ khi nó được đặt đầu tiên, nên nó không thay đổi gì cho các quả cân khác. Đây là quả cân cần thêm.

::: proposition prop:atk-balance (Bài toán cái cân)
Số cách đặt các quả cân $1, 2, 4, \dots, 2^{n-1}$ là
$$ f(n) = 1 \cdot 3 \cdot 5 \cdots (2n - 1) . $$
:::

::: proof
Trước hết ta so sánh hai bài toán. Đặt các quả cân $2, 4, \dots, 2^{n-1}$ cũng giống như đặt $1, 2, \dots, 2^{n-2}$: chia đôi mọi quả cân, và các phép so sánh không thay đổi. Vậy có $f(n - 1)$ cách đặt $n - 1$ quả cân nặng hơn.

Lấy một cách đặt hợp lệ của cả $n$ quả cân và xóa bước đặt quả cân 1. Phần còn lại là một cách đặt các quả cân $2, 4, \dots, 2^{n-1}$. Nó hợp lệ: tại mỗi thời điểm, quả cân nặng nhất trên cân, khác quả cân 1, vẫn như trước, và theo @lem:atk-heaviest nó nằm bên trái. (Tại thời điểm quả cân 1 là quả cân duy nhất trên cân, cách đặt ngắn hơn không có gì trên cân, và không có gì để kiểm tra.)

Ngược lại, lấy một cách đặt hợp lệ của $n - 1$ quả cân nặng hơn. Các bước của nó là một danh sách $n - 1$ lần đặt, và ta có thể chèn quả cân 1 vào $n$ vị trí: trước bước đầu tiên, giữa hai bước, hay sau bước cuối cùng. Nếu ta chèn nó đầu tiên, nó là quả cân nặng nhất trên cân, nên theo @lem:atk-heaviest nó phải đặt bên trái: 1 cách. Nếu ta chèn nó vào một trong $n - 1$ vị trí còn lại, một quả cân nặng hơn đã nằm trên cân. Khi đó quả cân nặng nhất vẫn như khi không có quả cân 1, và quả cân 1 có thể đặt lên đĩa nào cũng được: 2 cách. Các bước khác vẫn hợp lệ, vì quả cân 1 không bao giờ là quả cân nặng nhất sau khi một quả nặng hơn đã được đặt xuống.

Hai ánh xạ này là ngược của nhau. Vậy mỗi cách đặt hợp lệ của các quả cân nặng hơn cho đúng $1 + 2(n - 1) = 2n - 1$ cách đặt hợp lệ của mọi quả cân, và mọi cách đặt hợp lệ của mọi quả cân xuất hiện một lần. Do đó $f(n) = (2n - 1) f(n - 1)$ với $n \ge 2$, và với $f(1) = 1$, quy nạp cho công thức.
:::

Chứng minh giải thích bảng: thừa số $2n - 1$ là số chỗ cho quả cân nhẹ nhất, đếm cùng với các đĩa của nó. Bảng cho tỉ số, tỉ số đòi một quả cân để thêm vào theo $2n - 1$ cách, và bổ đề nói quả cân nào.

## Cùng một khuôn mẫu ở nơi khác

D1 Chương 6 đã đếm các miền do $n$ đường thẳng ở vị trí tổng quát cắt ra theo cùng cách (@prop:lines-regions): một bảng, một dự đoán, và một chứng minh thêm đường thẳng cuối cùng. Mục 5 làm điều tương tự cho hình tròn, nơi đối tượng được thêm là một dây cung.

::: pitfall pit:atk-induction-wrong-object
Một phép quy nạp phải thêm đúng đối tượng, và theo đúng cách. Một chứng minh bắt đầu từ một cấu hình cỡ $n - 1$, thêm một đối tượng và nhận được “mọi” cấu hình cỡ $n$ phải kiểm tra rằng mọi cấu hình cỡ $n$ đều xuất hiện theo cách này. Trong bài toán cái cân, đây là bước “xóa quả cân 1”: nó cho thấy mọi cách đặt $n$ quả cân đến từ một cách đặt $n - 1$ quả cân. Một chứng minh chỉ dựng các cách đặt mới từ các cách đặt cũ thì đếm được một số cách, và có thể bỏ sót những cách khác.
:::

::: check chk:atk-guess-to-proof
1. Dùng @lem:atk-josephus-rec để tính $J(20)$ từ $J(10) = 5$, và tính $J(21)$.
2. Cách đặt “4 bên trái, rồi 2 bên phải” của các quả cân 2 và 4 là hợp lệ. Liệt kê 5 cách đặt các quả cân 1, 2 và 4 mà chứng minh của @prop:atk-balance dựng từ nó, và kiểm tra rằng mỗi cách đều hợp lệ.
3. Trong bao nhiêu cách đặt hợp lệ của $1, 2, 4$ thì quả cân 1 được đặt đầu tiên?
:::

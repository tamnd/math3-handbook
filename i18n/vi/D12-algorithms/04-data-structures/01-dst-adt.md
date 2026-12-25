---
title: "Kiểu dữ liệu trừu tượng"
source: content/D12-algorithms/04-data-structures/01-dst-adt.md
source_hash: "297ab0b7"
translator: agent
reviewed_by: ""
---

Một chương trình giữ một tập tên phải tra một tên, thêm một tên và bỏ một tên. Nó không cần biết tập được lưu như thế nào. Mục này tách riêng hai câu hỏi: các thao tác làm gì, và một cấu trúc trong bộ nhớ làm chúng như thế nào với một chi phí cho trước.

## Giao diện và chi phí của chúng

::: definition def:dst-dictionary (Kiểu dữ liệu trừu tượng và từ điển)
Một **kiểu dữ liệu trừu tượng** là một tập các trạng thái cùng với một danh sách các thao tác. Mỗi thao tác được cho bởi kết quả của nó và tác động của nó lên trạng thái, chứ không bởi một phương pháp. Một **từ điển** có các trạng thái là các tập hữu hạn $S$ gồm các cặp $(k, v)$ của một khóa và một giá trị, với nhiều nhất một cặp cho mỗi khóa. Các thao tác của nó là:

- Search($k$): trả về $v$ nếu $(k, v) \in S$, và “không có” nếu $S$ không có cặp nào với khóa $k$;
- Insert($k, v$): bỏ cặp có khóa $k$, nếu có, và thêm $(k, v)$ vào $S$;
- Delete($k$): bỏ cặp có khóa $k$, nếu có.

Nếu các khóa lấy từ một tập được sắp thứ tự toàn phần, một từ điển có thứ tự còn có các thao tác Min, Max, Successor($k$) và Predecessor($k$).
:::

::: lean def:dst-dictionary
:::

Một cấu trúc dữ liệu cài đặt một kiểu dữ liệu trừu tượng: nó lưu trạng thái trong bộ nhớ của máy RAM theo từ (@def:amz-word-ram) và cho một phương pháp cho mỗi thao tác. Hai cấu trúc cho cùng một kiểu có thể có chi phí khác nhau. Ta viết $n$ cho số khóa được lưu.

Ba kiểu đơn giản đến trước. Một [ngăn xếp]{.idx} có các thao tác Push và Pop, và Pop bỏ phần tử được đẩy vào sau cùng. Một [hàng đợi]{.idx} có Enqueue và Dequeue, và Dequeue bỏ phần tử được đưa vào hàng đợi đầu tiên. Mảng động của @alg:amz-dynamic-array cho một ngăn xếp với $O(1)$ bước khấu hao cho mỗi thao tác, và hai ngăn xếp cho một hàng đợi (@alg:amz-two-stack-queue). Một [danh sách liên kết]{.idx} lưu mỗi phần tử trong một khối bộ nhớ cùng với địa chỉ của phần tử tiếp theo. Nó chèn hoặc bỏ một phần tử cạnh một phần tử đã biết trong $O(1)$ bước, nhưng nó chỉ tới được phần tử thứ $i$ sau $i$ bước. Một mảng tới được phần tử thứ $i$ trong một bước, nhưng một lần chèn vào giữa phải dời tới $n$ phần tử.

::: definition def:dst-priority-queue (Hàng đợi ưu tiên)
Một **hàng đợi ưu tiên** lưu một tập hữu hạn các phần tử, và mỗi phần tử $v$ có một khóa $\kappa(v)$ thuộc một tập được sắp thứ tự toàn phần. Các thao tác của nó là:

- Insert($v, k$): thêm phần tử $v$ với $\kappa(v) = k$;
- Min: trả về một phần tử có khóa nhỏ nhất;
- ExtractMin: bỏ một phần tử có khóa nhỏ nhất và trả về nó;
- DecreaseKey($v, k$): với một phần tử $v$ trong hàng đợi và $k \le \kappa(v)$, đặt $\kappa(v) = k$.

Một hàng đợi ưu tiên gộp được còn có thao tác Union($Q_1, Q_2$), trả về một hàng đợi chứa các phần tử của cả hai.
:::

::: lean def:dst-priority-queue
:::

DecreaseKey chỉ định phần tử $v$, chứ không chỉ định khóa của nó. Vậy cấu trúc phải tìm ra $v$ mà không tìm kiếm theo khóa, qua một con trỏ hoặc một chỉ số mà nó giữ cho mỗi phần tử. Một từ điển cũng có thể tìm khóa nhỏ nhất, nhưng một hàng đợi ưu tiên cần ít hơn một từ điển và có thể nhanh hơn.

## Bảng chi phí

Bảng dưới đây cho chi phí trong trường hợp xấu nhất của mỗi thao tác với các cấu trúc của chương này. Một mảng đã sắp xếp tìm kiếm bằng tìm kiếm nhị phân, và một đống là đống nhị phân của Chương 2. Bảng băm có các chi phí kỳ vọng, trên lựa chọn ngẫu nhiên của hàm băm của nó. Các chi phí của nó cho Insert cũng là khấu hao, vì bảng tăng kích thước bằng cách gấp đôi.

| Cấu trúc | Search | Insert | Delete | Min | Mục |
| --- | --- | --- | --- | --- | --- |
| mảng chưa sắp xếp | $O(n)$ | $O(1)$ | $O(n)$ | $O(n)$ | |
| mảng đã sắp xếp | $O(\log n)$ | $O(n)$ | $O(n)$ | $O(1)$ | |
| đống nhị phân | $O(n)$ | $O(\log n)$ | $O(\log n)$ | $O(1)$ | @sec:dst-priority-queues |
| cây tìm kiếm có chiều cao $h$ | $O(h)$ | $O(h)$ | $O(h)$ | $O(h)$ | @sec:dst-bst |
| cây AVL hoặc cây đỏ đen | $O(\log n)$ | $O(\log n)$ | $O(\log n)$ | $O(\log n)$ | @sec:dst-avl, @sec:dst-red-black |
| bảng băm | $O(1)$ | $O(1)$ | $O(1)$ | $O(n)$ | @sec:dst-chaining, @sec:dst-open-addressing |

Không cấu trúc nào tốt nhất ở mọi cột. Một bảng băm là từ điển nhanh nhất, nhưng nó không giữ thứ tự nào, nên Min và Successor tốn $O(n)$ bước. Một cây cân bằng cho mọi thao tác của từ điển có thứ tự trong $O(\log n)$ bước. Một đống tìm giá trị nhỏ nhất trong một bước và có DecreaseKey trong $O(\log n)$ bước, nhưng nó không thể tìm kiếm. Các thao tác mà một chương trình dùng quyết định nên lấy cấu trúc nào.

::: pitfall pit:dst-change-key (Không được thay đổi một khóa đã lưu)
Mỗi cấu trúc trong chương này đặt một cặp theo khóa của nó: một cây tìm kiếm theo thứ tự của các khóa, một bảng băm theo giá trị băm. Nếu một chương trình thay đổi tại chỗ khóa của một cặp đã lưu, thì cặp đó giờ nằm sai chỗ. Một phép tìm kiếm khóa mới thất bại, và một phép tìm kiếm khóa cũ cũng thất bại. Để thay đổi một khóa, hãy xóa cặp đó và chèn nó lại với khóa mới. Một hàng đợi ưu tiên thì khác: DecreaseKey là một thao tác riêng của nó, và nó di chuyển phần tử.
:::

::: check chk:dst-adt
1. Một chương trình chèn $n$ khóa rồi hỏi $n$ lần khóa nhỏ nhất mà nó chưa bỏ đi. Hàng nào của bảng là tốt nhất, và tổng chi phí là bao nhiêu?
2. Tại sao một mảng chưa sắp xếp chèn trong $O(1)$ bước, trong khi Delete tốn $O(n)$?
3. Một từ điển chứa $\{(3, a), (5, b)\}$. Cho trạng thái sau Insert($3, c$), Delete($4$) và Insert($4, d$).
:::

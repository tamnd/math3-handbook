---
title: "Bài toán các tập rời nhau"
source: content/D12-algorithms/05-union-find/01-dsu-problem.md
source_hash: "4351cb1e"
translator: agent
reviewed_by: ""
---

Thuật toán Kruskal (@alg:kruskal) lấy các cạnh của một đồ thị theo thứ tự trọng số của chúng. Với mỗi cạnh, nó hỏi một câu hỏi: hai đầu có nằm trong cùng một thành phần của rừng đã dựng tới lúc đó không? Các thành phần chỉ lớn lên, vì các cạnh được thêm vào và không bao giờ bị bỏ đi. Một phép tìm kiếm trên rừng cho mỗi cạnh tốn $O(n)$ bước, và khi đó $m$ cạnh tốn $O(mn)$. Chương này trả lời câu hỏi đó trong một thời gian khấu hao là hằng số với mọi mục đích thực tế.

## Thao tác trên các tập rời nhau

::: definition def:dsu-disjoint-sets (Cấu trúc các tập rời nhau)
Một **cấu trúc các tập rời nhau** giữ một họ các tập rời nhau. Mỗi tập có một phần tử của nó làm phần tử đại diện. Cấu trúc có ba thao tác:

1. $\mathrm{MakeSet}(x)$ thêm tập mới $\{x\}$, với một phần tử $x$ chưa nằm trong tập nào;
2. $\mathrm{Find}(x)$ trả về phần tử đại diện của tập chứa $x$;
3. $\mathrm{Union}(x, y)$ thay các tập của $x$ và $y$ bằng hợp của chúng, nếu chúng khác nhau, và cho hợp đó một phần tử đại diện.
:::

::: lean def:dsu-disjoint-sets
:::

Một cấu trúc các tập rời nhau cũng được gọi là một cấu trúc union-find. Hai phần tử $x$ và $y$ nằm trong cùng một tập đúng khi $\mathrm{Find}(x) = \mathrm{Find}(y)$, miễn là không có phép hợp nào xen giữa hai lần tìm. Trong chương này, $n$ là số thao tác MakeSet và $m$ là số mọi thao tác, nên $m \geq n$. Các tập là các khối của một phân hoạch của $n$ phần tử, và phân hoạch chỉ trở nên thô hơn.

Bài toán có nhiều ứng dụng:

- Trong thuật toán Kruskal, các tập là các tập đỉnh của các thành phần của rừng. Một cạnh $uv$ được lấy khi $\mathrm{Find}(u) \neq \mathrm{Find}(v)$, và khi đó $\mathrm{Union}(u, v)$ nối hai thành phần.
- Một đồ thị có các cạnh đến từng cạnh một có các thành phần chỉ lớn lên. Cấu trúc cho biết tại mỗi thời điểm hai đỉnh có được nối bởi một đường đi hay không.
- Một trình biên dịch đọc các câu lệnh nói rằng “hai tên này là cùng một biến”. Các lớp tên là các tập, và mỗi câu lệnh là một phép hợp [@galler1964].

## Danh sách liên kết

Cấu trúc đơn giản nhất giữ mỗi tập dưới dạng một danh sách các phần tử của nó, và mỗi phần tử lưu tên tập của nó. Tên đó là phần tử đại diện. Khi đó $\mathrm{Find}(x)$ đọc tên của $x$ trong một bước. $\mathrm{Union}$ phải đổi tên của mỗi phần tử của một trong hai danh sách. Quy tắc tiết kiệm thời gian là đổi nhãn danh sách ngắn hơn.

```go file=examples/D12/unionfind/lists.go region=lists
a, b := l.name[x], l.name[y]
if a == b {
    return false
}
if len(l.members[a]) < len(l.members[b]) { // relabel the smaller list
    a, b = b, a
}
for _, z := range l.members[b] {
    l.name[z] = a
    l.Relabels++
}
l.members[a] = append(l.members[a], l.members[b]...)
l.members[b] = nil
```

::: proposition prop:dsu-lists (Danh sách với việc đổi nhãn danh sách nhỏ hơn) {lean="none: thư viện này chưa phát biểu các danh sách liên kết với việc đổi nhãn danh sách nhỏ hơn như một chương trình có đếm số bước"}
Với danh sách liên kết và quy tắc đổi nhãn danh sách ngắn hơn, một dãy $m$ thao tác chứa $n$ thao tác MakeSet tốn $O(m + n \log n)$ bước.
:::

::: proof
Một MakeSet và một Find mỗi thao tác tốn $O(1)$ bước. Một phép hợp tốn $O(1)$ bước cộng một bước cho mỗi phần tử mà nó đổi nhãn. Theo dõi một phần tử $x$. Khi $x$ được đổi nhãn, danh sách của nó là danh sách ngắn hơn, nên danh sách của $x$ sau phép hợp dài ít nhất gấp đôi trước đó. Một danh sách có nhiều nhất $n$ phần tử, nên $x$ được đổi nhãn nhiều nhất $\log_2 n$ lần. Vậy mọi phép hợp cộng lại đổi nhãn nhiều nhất $n \log_2 n$ phần tử.
:::

Cận này là chặt với cấu trúc này. Bắt đầu với $n = 2^k$ tập một phần tử và hợp chúng theo từng cặp, rồi hợp các cặp theo từng cặp, và cứ thế, như trong một giải đấu. Mỗi vòng trong $k$ vòng đổi nhãn $n/2$ phần tử, nên $n - 1$ phép hợp đổi nhãn $\frac{n}{2} \log_2 n$ phần tử. Phần còn lại của chương thay các danh sách bằng các cây, trong đó một phép hợp thì rẻ và một lần tìm làm phần việc.

::: check chk:dsu-problem
1. Bắt đầu từ các tập $\{1\}, \dots, \{6\}$ và làm $\mathrm{Union}(1, 2)$, $\mathrm{Union}(3, 4)$, $\mathrm{Union}(2, 4)$ và $\mathrm{Union}(5, 6)$. Những tập nào còn lại?
2. Trong các danh sách của @prop:dsu-lists, các phép hợp của câu 1 làm bao nhiêu lần đổi nhãn?
3. Những câu hỏi nào của thuật toán Kruskal là các lần tìm, và những bước nào là các phép hợp?
:::

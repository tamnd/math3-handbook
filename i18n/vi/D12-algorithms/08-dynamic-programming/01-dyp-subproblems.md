---
title: "Bài toán con và ghi nhớ kết quả"
source: content/D12-algorithms/08-dynamic-programming/01-dyp-subproblems.md
source_hash: "4d135935"
translator: agent
reviewed_by: ""
---

## Số Fibonacci bằng đệ quy

Phép đệ quy $F_n = F_{n-1} + F_{n-2}$ với $F_0 = 0$ và $F_1 = 1$ (@def:fibonacci) trở thành một chương trình ngay lập tức. Hàm Go `FibNaive` gọi chính nó cho $n - 1$ và cho $n - 2$. Cho $C(n)$ là số lời gọi mà nó thực hiện cho $n$. Khi đó $C(0) = C(1) = 1$ và $C(n) = 1 + C(n-1) + C(n-2)$ với $n \ge 2$. Vậy $C(n) + 1 = (C(n-1) + 1) + (C(n-2) + 1)$, và $C(n) + 1$ thỏa mãn hệ thức truy hồi Fibonacci với các giá trị đầu 2 và 2. Theo quy nạp, $C(n) = 2F_{n+1} - 1$. Với $n = 6$, điều này cho 25 lời gọi của @fig:dyp-opening. Vì $F_{n+1} \ge \varphi^{n-1}$ với $\varphi = (1 + \sqrt 5)/2 \approx 1.618$, thời gian tăng theo hàm mũ.

Các lời gọi lặp lại. Lời gọi cho $F_n$ thực hiện một lời gọi cho $F_{n-2}$, và lời gọi của nó cho $F_{n-1}$ thực hiện một lời gọi khác nữa. Mỗi lời gọi lặp lại làm lại toàn bộ công việc của nó. Chỉ có $n + 1$ lời gọi khác nhau, một cho mỗi $k \le n$.

## Ghi nhớ kết quả

Cách chữa thứ nhất giữ phép đệ quy và thêm một bảng. Trước khi một lời gọi tính $F_k$, nó tìm trong bảng. Nếu $F_k$ có ở đó, lời gọi trả về nó. Ngược lại, lời gọi tính $F_k$ bằng phép đệ quy và lưu nó. Kỹ thuật này là **ghi nhớ kết quả**: một hàm đệ quy lưu câu trả lời của mỗi lời gọi, và lời gọi tiếp theo với cùng đối số tra cứu nó. Trong hàm Go `FibMemo`, bảng là một ánh xạ từ $k$ tới $F_k$.

```go file=examples/D12/dynprog/fib.go region=fib-memo
var f func(k int) int
f = func(k int) int {
    if k < 2 {
        return k
    }
    if v, ok := memo[k]; ok { // solved before: look it up
        return v
    }
    memo[k] = f(k-1) + f(k-2)
    return memo[k]
}
```

Bây giờ mỗi $k \le n$ chỉ làm công việc của phép cộng một lần. Mỗi lời gọi sau đó cho $k$ tốn một lần tra cứu. Có nhiều nhất hai lời gọi từ mỗi $k$, nên toàn bộ phép tính mất $O(n)$ bước trên máy RAM theo từ, chừng nào các số còn vừa một từ. Phép đệ quy vẫn có $n$ mức, và điều đó cần một ngăn xếp gồm $n$ khung.

Cách chữa thứ hai bỏ phép đệ quy. Nó điền bảng từ dưới lên: $F_0$ và $F_1$ trước, rồi $F_2$, và cứ thế. Mỗi mục chỉ cần các mục đã có sẵn. Với Fibonacci, chỉ hai mục cuối là quan trọng, nên hai biến là đủ. Hàm Go `FibTable` mất $O(n)$ bước và $O(1)$ bộ nhớ.

```go file=examples/D12/dynprog/fib.go region=fib-table
a, b := 0, 1 // F(k) and F(k+1), for k = 0
for k := 0; k < n; k++ {
    a, b = b, a+b
}
return a
```

## Đồ thị bài toán con

Hai chương trình có chung một cấu trúc. Một bài toán được giải bằng các câu trả lời của các bài toán nhỏ hơn, các bài toán con của nó. Một số bài toán con được dùng chung. Một bảng chứa câu trả lời của mỗi bài toán con, và mỗi câu trả lời được tính một lần. Phương pháp này là **quy hoạch động**. Câu trả lời của một bài toán được viết theo các câu trả lời của các bài toán con cùng loại, và mỗi câu trả lời này được tính một lần và lưu vào một bảng. Cái tên đến từ R. Bellman, người dùng nó cho các bài toán ra quyết định theo từng giai đoạn. Chữ “programming” nghĩa là lập kế hoạch, như trong quy hoạch tuyến tính, không phải viết mã.

::: definition def:dyp-subproblem-graph (Đồ thị bài toán con)
**Đồ thị bài toán con** của một hệ thức truy hồi là đồ thị có hướng với một đỉnh cho mỗi bài toán con và một cung từ $P$ tới $Q$ khi hệ thức truy hồi cho $P$ dùng trực tiếp câu trả lời của $Q$.
:::

::: lean def:dyp-subproblem-graph
:::

Đồ thị bài toán con của phép đệ quy Fibonacci có các đỉnh $0, \dots, n$ và, với mỗi $k \ge 2$, các cung từ $k$ tới $k - 1$ và tới $k - 2$. @fig:dyp-opening vẽ nó với $n = 6$, bên cạnh cây các lời gọi. Cây trải phẳng đồ thị: mỗi đường đi từ gốc của đồ thị trở thành một nút của cây. Một đồ thị nhỏ có thể có một số đường đi lớn theo hàm mũ, và phép đệ quy thông thường trả giá cho mỗi đường đi.

Đồ thị phải không có chu trình. Một chu trình $P \to \dots \to P$ có nghĩa là câu trả lời của $P$ phụ thuộc vào chính nó, và phép đệ quy sẽ không dừng. Ghi nhớ kết quả duyệt đồ thị theo thứ tự của một tìm kiếm theo chiều sâu từ bài toán trên cùng, và một bài toán con hoàn tất sau mọi bài toán con mà nó dùng. Việc điền từ dưới lên cần một thứ tự trong đó mỗi bài toán con đứng sau các bài toán con mà nó dùng. Đây là một thứ tự tôpô của đồ thị ngược (@def:gra-topological). Trong hầu hết các bài toán, thứ tự là tự nhiên: $k$ tăng dần, các tiền tố tăng dần, hoặc độ dài tăng dần của các khoảng.

::: proposition prop:dyp-memo-cost (Chi phí của một quy hoạch động) {lean="none: phát biểu đếm số lời gọi của một phép đệ quy có ghi nhớ, mà thư viện này chưa có mô hình cho việc ghi nhớ"}
Cho một hệ thức truy hồi có tập $V$ các bài toán con, và cho câu trả lời của $P \in V$ mất $w(P)$ bước khi các câu trả lời mà nó dùng đã biết. Nếu mỗi lần tra bảng mất $O(1)$ bước, thì ghi nhớ kết quả và việc điền từ dưới lên theo một thứ tự tôpô đều mất $O\bigl(\sum_{P \in V} (1 + w(P))\bigr)$ bước.
:::

::: proof
Việc điền từ dưới lên thăm mỗi $P$ một lần, và mỗi lần thăm mất $O(1 + w(P))$ bước, vì các câu trả lời mà nó dùng đã có trong bảng. Với ghi nhớ kết quả, một lời gọi cho $P$ hoặc tìm thấy $P$ trong bảng hoặc tính nó. Nó tính $P$ chỉ một lần, với chi phí $O(1 + w(P))$ bước ngoài các lời gọi mà nó thực hiện. Mỗi lần tính như vậy thực hiện nhiều nhất $w(P)$ lời gọi. Vậy số lời gọi tìm thấy câu trả lời của chúng trong bảng nhiều nhất là $\sum_P w(P)$, và mỗi lời gọi tốn $O(1)$ bước.
:::

Thường thì $w(P)$ xấp xỉ bậc ra của $P$ trong đồ thị bài toán con. Khi đó chi phí là $O(|V| + |A|)$ với tập $A$ các cung, như cho một phép tìm kiếm trên đồ thị. Với Fibonacci, $|V| = n + 1$ và $|A| = 2n - 2$, nên chi phí là $O(n)$.

## Cấu trúc con tối ưu

Hầu hết các bài toán của chương này hỏi một nghiệm tốt nhất: một tập có giá trị lớn nhất, một đường đi có trọng số nhỏ nhất, một lộ trình ngắn nhất. Một hệ thức truy hồi cho giá trị tốt nhất cần một tính chất của bài toán. Một bài toán có **cấu trúc con tối ưu** khi một nghiệm tối ưu được tạo từ các nghiệm tối ưu của các bài toán con. Khi đó giá trị tốt nhất của một bài toán đến từ một vài lựa chọn của bước đầu tiên hoặc bước cuối cùng. Nó là giá trị tốt nhất, qua các lựa chọn này, của chi phí của bước cộng với giá trị tốt nhất của bài toán con còn lại.

Mỗi mục dưới đây theo cùng một kế hoạch.

1. Định nghĩa các bài toán con, thường bằng một vài số nguyên, chẳng hạn một độ dài tiền tố hoặc một khoảng chỉ số.
2. Viết hệ thức truy hồi và chứng minh nó, bằng cấu trúc con tối ưu và một phép trao đổi một phần của một nghiệm.
3. Điền bảng theo một thứ tự trong đó mỗi mục chỉ dùng các mục trước đó.
4. Đi ngược qua bảng để khôi phục một nghiệm, không chỉ giá trị của nó.
5. Chặn chi phí bằng @prop:dyp-memo-cost.

@sec:dyp-shortest-paths trở lại cấu trúc con tối ưu, dưới tên nguyên lý tối ưu. Nó cũng cho một bài toán mà tính chất này thất bại, nên không có hệ thức truy hồi nào có dạng này.

::: check chk:dyp-subproblems
1. `FibNaive` thực hiện bao nhiêu lời gọi với $n = 10$, và `FibTable` thực hiện bao nhiêu phép cộng?
2. Vẽ đồ thị bài toán con của hệ thức truy hồi $T_n = T_{n-1} + T_{n-2} + T_{n-3}$ với $n = 5$. Nó có bao nhiêu cung?
3. Các hệ số nhị thức thỏa mãn $\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}$. Các bài toán con cho $\binom{n}{k}$ là gì, và bảng mất bao nhiêu bước?
:::

---
title: "Các biến thể và cận dưới"
source: content/D12-algorithms/05-union-find/06-dsu-lower-bounds.md
source_hash: "50396d41"
translator: agent
reviewed_by: ""
---

Nén đường đi leo mỗi đường đi hai lần: một lần để tìm gốc và một lần để đổi các nút cha. Hai biến thể đổi các nút cha ngay trong lần leo thứ nhất. Chia đôi đường đi làm cho cứ cách một nút của đường đi lại có một nút thành con của nút ông của nó. Tách đường đi làm cho mọi nút của đường đi thành con của nút ông của nó.

::: algorithm alg:dsu-halving (Find với chia đôi đường đi)
Đầu vào: một phần tử $x$ của một rừng các tập rời nhau.

1. chừng nào $p(x) \neq x$:
2. $\quad$ đặt $p(x) = p(p(x))$
3. $\quad$ đặt $x = p(x)$
4. trả về $x$
:::

Dòng 2 treo $x$ dưới nút ông của nó, và dòng 3 nhảy tới nút ông đó. Vậy lần tìm đi qua $x_0, x_2, x_4, \dots$ của đường đi, và mỗi nút được đi qua dời lên một mức. Tách đường đi thay dòng 3 bằng một bước tới nút cha cũ $p(x)$, nên nó đi qua mọi nút của đường đi. Đây là chia đôi đường đi trong Go. Phép thử `g != p` tiết kiệm lần ghi khi nút cha là gốc:

```go file=examples/D12/unionfind/forest.go region=halving
f.Steps++
for f.parent[x] != x {
    p := f.parent[x]
    g := f.parent[p]
    if g != p { // hang x below its grandparent and jump there
        f.parent[x] = g
        f.Changes++
        f.Steps++
    }
    f.Steps++
    x = g
}
return x
```

R. E. Tarjan và J. van Leeuwen chứng minh rằng chia đôi đường đi và tách đường đi cùng với hợp theo hạng giữ được cận $O(m \, \alpha(n))$ của @thm:dsu-alpha [@tarjan1984]. Họ cũng chứng minh các cận đó cho hợp theo kích thước, quy tắc của D1. @exr:dsu-halving-log-star chứng minh cận yếu hơn $O(m \log^{*} n)$ cho chia đôi đường đi, với các khối của @sec:dsu-log-star.

Nén đường đi không có hợp theo hạng cũng nhanh, và Tarjan và van Leeuwen cũng đã phân tích nó [@tarjan1984]. @exr:dsu-compression-only chứng minh cận $O(m \log n)$ cho nó. Hình mở đầu cho thấy một cấu trúc như vậy chậm hơn khi có hạng, nhưng chỉ chậm hơn một thừa số nhỏ trên các lần hợp ngẫu nhiên.

## Cận dưới

Thừa số $\alpha(n)$ có cần thiết không, hay một phép phân tích tốt hơn có thể bỏ nó đi? Câu trả lời là không cấu trúc nào thuộc một lớp rộng có thể tránh nó. Cả hai kết quả bên dưới phát biểu cận với một hàm $\alpha(m, n)$ hai đối số [@tarjan1975]. Nó cũng là hàm ngược của một dạng của hàm Ackermann, nó không tăng theo $m$, và giống như $\alpha(n)$, nó nhiều nhất là một hằng số nhỏ với mọi $m$ và $n$ trong thực tế.

Một thuật toán con trỏ giữ các tập trong các nút trỏ tới các nút khác. Mỗi phần tử có một nút, và một lần tìm phải đi theo các con trỏ từ nút của phần tử tới nút của tên tập chứa nó. Các rừng của chương này là các thuật toán con trỏ. Định lý của Tarjan cần một điều kiện gọi là tính tách được, nói đại khái rằng các nút của các tập khác nhau không trỏ tới nhau. Mọi rừng của chương này đều thỏa điều kiện đó.

::: theorem thm:dsu-lower-bound (Cận dưới cho các tập rời nhau) {lean="none: thư viện này chưa có thuật toán con trỏ tách được, cũng chưa có mô hình dò ô"}
1. Mỗi thuật toán con trỏ tách được cho bài toán các tập rời nhau cần $\Omega(m \, \alpha(m, n))$ bước với một dãy nào đó gồm $n - 1$ lần hợp và $m \geq n$ lần tìm trên $n$ phần tử [@tarjan1979].
2. Trong mô hình dò ô nhớ với các ô nhớ $\log_2 n$ bit, mỗi cấu trúc các tập rời nhau cần $\Omega(m \, \alpha(m, n))$ lần dò ô nhớ với một dãy nào đó gồm $m \geq n$ thao tác trên $n$ phần tử [@fredman1989].
:::

Mô hình dò ô nhớ chỉ đếm các lần đọc và ghi ô nhớ, và phần còn lại của phép tính là miễn phí. Vậy cận thứ hai đúng với mọi cấu trúc trên một máy RAM theo từ với các từ $\log_2 n$ bit, kể cả các cấu trúc tính địa chỉ bằng số học. Bài báo năm 1975 của Tarjan cũng chứng minh cận trên $O(m \, \alpha(m, n))$ với $m \geq n$ [@tarjan1975], dạng sắc hơn của @thm:dsu-alpha. Vậy hợp theo hạng cùng với nén đường đi là tối ưu sai khác một thừa số hằng.

Các chứng minh của cận dưới dựng các dãy khó gồm các lần hợp và lần tìm, và chúng dài nhiều trang. R. Seidel và M. Sharir tìm ra một chứng minh ngắn hơn cho cận trên năm 2005 [@seidel2005]. Nó tách rừng thành một phần trên và một phần dưới theo hạng, và chặn chi phí của các lần tìm trong mỗi phần bằng một hệ thức truy hồi. Phép phân tích đó được gọi là từ trên xuống. Các lần tách lặp lại dẫn tới cùng cận $O(m \, \alpha(n))$.

::: check chk:dsu-lower-bounds
1. Chạy chia đôi đường đi từ $x_0$ trên đường đi $x_0, x_1, \dots, x_5$ với gốc $x_5$. Những nút cha nào thay đổi?
2. Vì sao cận của @thm:dsu-lower-bound không mâu thuẫn với cận $O(1)$ cho một lần tìm trong các danh sách của @sec:dsu-problem?
3. Mô hình dò ô nhớ có đếm các phép so sánh hạng không?
:::

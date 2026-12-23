---
title: Các bài toán không quyết định được trong toán học
source: content/F5-computability/07-reductions/07-rice-mathematics.md
source_hash: "5abfc991"
translator: agent
reviewed_by: ""
---

Các từ xuất hiện trong nhiều lĩnh vực của toán học, và cùng với chúng là các bài toán không quyết định được. Mục này nêu tên hai bài toán như vậy rồi hỏi một bài toán không quyết định được nói gì về một câu hỏi riêng lẻ.

## Ma trận

Cho một tập hữu hạn các ma trận vuông có phần tử nguyên, có tích nào của chúng, cho phép lặp lại, bằng ma trận không hay không? Một tập như vậy được gọi là *khả tử*. Cặp
$$ A = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 1 \\ 1 & 1 & 0 \end{pmatrix}, \qquad B = \begin{pmatrix} 0 & 1 & 0 \\ -1 & 1 & 0 \\ 1 & 0 & 0 \end{pmatrix} $$
là khả tử: $B A B B A B = 0$, và không có tích nào ngắn hơn bằng $0$ (@fig:rice-mortality). Ma trận $A$ có định thức $-1$, nên các lũy thừa của nó không bao giờ bằng $0$. $B$ suy biến, nhưng $B^4 = -B$, nên mọi lũy thừa của $B$ là $\pm B$, $\pm B^2$ hoặc $\pm B^3$, và không ma trận nào trong số đó bằng $0$. Ma trận không cần cả hai ma trận.

::: figure fig:rice-mortality {fig=f5-rice-mortality width=1.0}
Các tích $B$, $B A$, $B A B$, cho đến $B A B B A B$, mỗi bước thêm một thừa số ở bên phải. Hạng của tích giảm từ $2$ xuống $1$ rồi xuống $0$. Mỗi ma trận được vẽ thành một lưới các phần tử của nó, với các số không để trống.
:::

::: theorem thm:rice-mortality (Paterson; chỉ phát biểu) {lean="none: sách phát biểu kết quả này mà không chứng minh"}
Không có thuật toán nào quyết định được, với mỗi tập hữu hạn các ma trận $3 \times 3$ có phần tử nguyên, tập đó có khả tử hay không.
:::

Paterson chứng minh điều này năm 1970 bằng một phép quy dẫn từ bài toán tương ứng Post. Với các tập hữu hạn ma trận $2 \times 2$, câu hỏi vẫn còn mở.

## Phương trình trên số nguyên

Bài toán thứ mười của Hilbert năm 1900 đòi một phương pháp quyết định xem một phương trình đa thức có hệ số nguyên, chẳng hạn $x^2 - 2 y^2 = 1$, có nghiệm nguyên hay không. Năm 1970 Matiyasevich chứng minh, hoàn tất công trình của Davis, Putnam và Robinson, rằng không có phương pháp nào như vậy. Chứng minh chỉ ra rằng mọi tập liệt kê được là tập các $a$ sao cho một đa thức cố định $p(a, x_1, \dots, x_k) = 0$ có nghiệm trong các số tự nhiên [@matiyasevich1970]. Lấy $K$ làm tập đó ta được một phép quy dẫn từ $K$ về bài toán, sau khi thay mỗi ẩn $x$ bằng $a^2 + b^2 + c^2 + d^2$, vì theo Lagrange các tổng của bốn bình phương chính là các số tự nhiên. Chương 13 chứng minh điều này.

## Từng câu hỏi một

Một bài toán không quyết định được là một họ câu hỏi không có một phương pháp chung nào trả lời được tất cả. Mỗi câu hỏi đều có câu trả lời. Với mỗi $e$ cố định, hoặc $e \in K$ hoặc $e \notin K$, nên một trong hai chương trình “trả lời $1$” và “trả lời $0$” trả lời đúng câu hỏi “$e \in K$?”, dù ta có thể không biết là chương trình nào. Cái không có là một phương pháp đồng nhất.

Một câu hỏi riêng lẻ vẫn có thể nằm ngoài tầm với. Lấy một lý thuyết phi mâu thuẫn mà một chương trình có thể liệt kê và chứa đủ số học. Chương 9 chỉ ra rằng có những chương trình $P_e$ sao cho $P_e$ không dừng trên $e$, nhưng lý thuyết không chứng minh được điều đó.

::: check chk:rice-mathematics
1. Tập $\{ A \}$, với $A$ là ma trận ở trên, có khả tử không? Còn $\{ B \}$ thì sao?
2. Với mỗi $e$, một chương trình có đầu ra hằng trả lời câu hỏi “$e \in K$?”. Vì sao điều này không mâu thuẫn với @thm:halt-halting?
3. Câu hỏi “$x^2 - 2y^2 = 1$ có nghiệm nguyên không?” có quyết định được không?
:::

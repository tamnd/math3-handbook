---
title: Những gì nằm phía trước
source: content/D1-discrete-mathematics/16-asymptotics/07-what-lies-beyond.md
source_hash: "cb6a89f9"
translator: agent
reviewed_by: ""
---

Sắp xếp trộn thực hiện $O(n \log n)$ phép so sánh. Liệu một phương pháp khéo hơn có thể làm tốt hơn không? Để trả lời một câu hỏi như vậy, ta phải nói về mọi thuật toán cùng một lúc, kể cả những thuật toán chưa ai tìm ra. Với sắp xếp bằng so sánh thì điều này làm được, và câu trả lời là không. Với nhiều bài toán khác, câu hỏi còn mở, và mục này kết thúc bằng câu hỏi nổi tiếng nhất trong số đó.

## Cây quyết định

Một thuật toán sắp xếp bằng so sánh chỉ biết về đầu vào của nó qua câu trả lời cho các câu hỏi “$a_i \le a_j$ không?”. Câu hỏi tiếp theo có thể phụ thuộc vào các câu trả lời trước đó. Vậy thuật toán, trên các đầu vào có độ dài cố định $n$, được mô tả bằng một cây các câu hỏi.

::: definition def:asy-decision-tree (Cây quyết định)
Một **cây quyết định** để sắp xếp $n$ phần tử là một cây nhị phân trong đó mỗi đỉnh có con mang một câu hỏi “$a_i \le a_j$ không?”, với con trái ứng với câu trả lời có và con phải ứng với không. Mỗi lá mang một hoán vị của các vị trí $0, \dots, n - 1$, là thứ tự mà thuật toán đưa ra.
:::

Lần chạy của thuật toán trên một đầu vào là đường đi từ gốc đến một lá mà các câu trả lời chọn ra. Số phép so sánh trên đầu vào này là độ dài của đường đi. Vậy số phép so sánh trong trường hợp xấu nhất là chiều cao của cây. @fig:decision-tree cho thấy cây của sắp xếp chèn với $n = 3$.

::: figure fig:decision-tree {fig=d1-decision-tree width=1.0}
Cây quyết định của sắp xếp chèn trên ba phần tử $a, b, c$. Mỗi đỉnh trong so sánh hai phần tử; nhánh trái là câu trả lời có. Mỗi lá trong 6 lá cho một thứ tự của đầu vào. Chiều cao là 3, và $\lceil \log_2 6 \rceil = 3$, nên không phương pháp nào sắp xếp ba phần tử với ít phép so sánh hơn trong trường hợp xấu nhất.
:::

::: theorem thm:comparison-lower-bound (Cận dưới cho sắp xếp)
Mỗi thuật toán sắp xếp $n$ số phân biệt bằng so sánh thực hiện ít nhất $\lceil \log_2 n! \rceil$ phép so sánh trên một đầu vào nào đó. Vậy nó cần $\Omega(n \log n)$ phép so sánh trong trường hợp xấu nhất.
:::

::: proof
Cố định thuật toán và $n$, và xét cây quyết định của nó. Lấy $n!$ đầu vào là các thứ tự sắp xếp của $1, 2, \dots, n$. Hai thứ tự khác nhau cần các đầu ra khác nhau, vì hoán vị sắp xếp một trong hai không sắp xếp được cái kia. Vậy chúng kết thúc ở các lá khác nhau, và cây có ít nhất $n!$ lá.

Một cây nhị phân có chiều cao $h$ có nhiều nhất $2^h$ lá. Điều này đúng với $h = 0$, khi cây chỉ là một lá. Một cây có chiều cao $h \ge 1$ có một gốc với nhiều nhất hai cây con có chiều cao nhiều nhất $h - 1$, và theo quy nạp mỗi cây con có nhiều nhất $2^{h-1}$ lá. Vậy $2^h \ge n!$, cho ta $h \ge \log_2 n!$, và $h \ge \lceil \log_2 n! \rceil$ vì $h$ là số nguyên. Theo @eq:asy-log-factorial, $\log_2 n! \ge \frac{n}{2} \log_2 \frac{n}{2}$, là $\Omega(n \log n)$.
:::

::: lean thm:comparison-lower-bound
:::

Vậy sắp xếp trộn là tối ưu, sai khác một hằng số nhân. Với $n$ nhỏ, cận này gần như chính xác. Với $n = 4$, nó cho $\lceil \log_2 24 \rceil = 5$, và sắp xếp trộn thực hiện nhiều nhất 5 phép so sánh. Với $n = 5$, nó cho $\lceil \log_2 120 \rceil = 7$, và sắp xếp trộn có thể thực hiện 8; một phương pháp khéo hơn của L. R. Ford và S. M. Johnson sắp xếp năm phần tử với 7 phép so sánh.

Cận này cũng đúng theo trung bình, trên một thứ tự ngẫu nhiên đều của đầu vào: độ sâu trung bình của các lá của một cây nhị phân có $N$ lá ít nhất là $\log_2 N$ (@exr:asy-sorting-average). Vậy sắp xếp nhanh, với trung bình $2 n \ln n \approx 1.39 \, n \log_2 n$ phép so sánh, nằm trong phạm vi một hệ số khoảng 1.4 so với trung bình tốt nhất có thể.

::: pitfall pit:asy-lower-bound-model (Một cận dưới đúng trong mô hình của nó)
Định lý nói về các thuật toán chỉ dùng phép so sánh. Một thuật toán nhìn vào các chữ số của các số không bị nó ràng buộc. Ví dụ, để sắp xếp $n$ số nguyên trong khoảng $0, \dots, k - 1$, hãy đếm xem mỗi giá trị xuất hiện bao nhiêu lần, rồi viết mỗi giá trị đúng bấy nhiêu lần. Việc này mất $O(n + k)$ bước, ít hơn $n \log_2 n$ khi $k$ nhỏ.
:::

## Bài toán dễ và bài toán khó

Phần lớn các thuật toán trong cuốn sách này chạy trong thời gian là một lũy thừa của kích thước đầu vào: $O(n + m)$ cho tìm kiếm theo chiều rộng, $O(n \log n)$ cho sắp xếp, $O((n + m) \log n)$ cho thuật toán Dijkstra. Điều tương tự đúng với việc kiểm tra một đồ thị có hai phía không (@thm:bipartite-odd-cycle), việc kiểm tra một đồ thị có đường đi Euler không (@thm:euler-trail), và việc tìm một cặp ghép lớn nhất của một đồ thị hai phía (@alg:bipartite-matching). Những bài toán khác dường như cưỡng lại các thuật toán như vậy. Có cách tô màu một đồ thị cho trước bằng 3 màu không? Một đồ thị có chu trình Hamilton (@def:hamiltonian-cycle) không? Với cả hai bài toán, mọi phương pháp đã biết đều mất thời gian tăng theo hàm mũ của số đỉnh trong trường hợp xấu nhất.

Lý thuyết độ phức tạp làm cho sự khác biệt này trở nên chính xác. Một bài toán quyết định đặt một câu hỏi có câu trả lời có hoặc không về một đầu vào có kích thước $n$.

- Lớp [P]{.idx} gồm các bài toán quyết định mà một thuật toán nào đó giải được trong $O(n^k)$ bước, với một $k$ cố định.
- Lớp [NP]{.idx} gồm các bài toán quyết định mà mỗi câu trả lời có đều có một chứng chỉ, tức một mẩu thông tin thêm có kích thước $O(n^k)$ cho phép một thuật toán kiểm tra câu trả lời có trong $O(n^k)$ bước.

Một cách tô màu bằng 3 màu là một chứng chỉ cho “đồ thị này tô được bằng 3 màu”: để kiểm tra nó, bạn xét mỗi cạnh một lần. Một chu trình Hamilton là một chứng chỉ cho “đồ thị này có một chu trình Hamilton”. Vậy cả hai bài toán đều nằm trong NP. Mọi bài toán trong P cũng nằm trong NP, vì thuật toán có thể kiểm tra một câu trả lời có mà không cần chứng chỉ nào.

Năm 1971, S. Cook chứng minh rằng một số bài toán trong NP là những bài toán khó nhất [@cook1971]: nếu một trong số chúng nằm trong P, thì mọi bài toán trong NP đều nằm trong P. Những bài toán như vậy được gọi là [NP-đầy đủ]{.idx}. Một năm sau, R. Karp chỉ ra rằng 21 bài toán nổi tiếng là NP-đầy đủ [@karp1972], trong đó có bài toán tô màu đồ thị bằng 3 màu và bài toán chu trình Hamilton. Ngày nay người ta biết thêm hàng nghìn bài toán như vậy.

P có bằng NP hay không là câu hỏi còn mở. Phần lớn các nhà nghiên cứu tin rằng P khác NP, tức là không bài toán NP-đầy đủ nào có thuật toán chạy trong thời gian đa thức. Viện Toán học Clay treo giải thưởng một triệu đô la cho một chứng minh theo hướng nào cũng được. C2 Thuật toán trình bày các lớp này với các mô hình tính toán chính xác, và chứng minh rằng các bài toán là NP-đầy đủ.

::: check chk:asy-beyond
1. $\lceil \log_2 n! \rceil$ bằng bao nhiêu với $n = 6$? Sắp xếp trộn có đạt được nó không?
2. Vẽ cây quyết định của sắp xếp trộn với $n = 3$. Chiều cao của nó là bao nhiêu?
3. Bài toán “đồ thị này có chu trình không?” có nằm trong P không? Có nằm trong NP không? Hãy đưa ra một chứng chỉ.
:::

---
title: "Quy hoạch động"
source: content/D12-algorithms/08-dynamic-programming/index.md
source_hash: "883fc7e3"
translator: agent
reviewed_by: ""
---

Các số Fibonacci thỏa mãn $F_n = F_{n-1} + F_{n-2}$. Một chương trình tính $F_6$ theo quy tắc này, với một lời gọi cho mỗi số hạng, thực hiện 25 lời gọi. @fig:dyp-opening cho thấy chúng dưới dạng một cây. Chỉ có bảy câu hỏi khác nhau xuất hiện trong cây, $F_0, \dots, F_6$, và chương trình trả lời $F_2$ năm lần và $F_1$ tám lần. Với $F_{50}$, nó thực hiện hơn $4 \cdot 10^{10}$ lời gọi, nhưng chỉ có 51 câu hỏi. Một bảng gồm 51 câu trả lời, được điền từ $F_0$ trở lên, cần 49 phép cộng.

::: figure fig:dyp-opening {fig=d12-dyp-opening width=0.95}
Trái: 25 lời gọi của phép đệ quy cho $F_6$, mỗi lời gọi được ghi đối số của nó. Năm lời gọi cho $F_2$ có màu nhấn. Phải: bảy bài toán con $F_0, \dots, F_6$, với một cung từ $F_k$ tới hai bài toán con $F_{k-1}$ và $F_{k-2}$ mà nó dùng.
:::

Đây là ý tưởng của quy hoạch động. Viết câu trả lời của một bài toán theo các câu trả lời của các bài toán nhỏ hơn cùng loại. Nếu các bài toán nhỏ hơn chồng lên nhau, giải mỗi bài một lần và lưu câu trả lời của nó vào một bảng. Công việc là tìm đúng các bài toán con: đủ ít để vừa một bảng, và đủ phong phú để mỗi câu trả lời suy ra từ một vài câu trả lời trước đó. Khi hệ thức truy hồi đã đúng, thuật toán là một vòng lặp trên bảng, và chứng minh của nó là một phép quy nạp theo cùng thứ tự đó.

Chương bắt đầu với phương pháp và chi phí của nó. Sau đó nó giải một loạt bài toán, mỗi bài với một loại bài toán con mới. Đó là các tiền tố của một danh sách khoảng, các cặp tiền tố của hai từ, và các tiền tố của một danh sách đồ vật với một sức chứa. Tiếp theo là các khoảng của một dãy, các cây con của một cây và các tập con của một tập thành phố. Chương kết thúc với các đường đi ngắn nhất của Chương 6 được đọc như các quy hoạch động, với một bài toán mà phương pháp thất bại, và với các số Fibonacci, các hệ số nhị thức và các dãy con trong Lean.

Gói Go `examples/D12/dynprog` chứa mọi thuật toán của chương, với các phép kiểm thử so với vét cạn trên các đầu vào nhỏ.

## Mục tiêu

Học xong chương này, bạn có thể:

- tìm các bài toán con của một bài toán, viết hệ thức truy hồi, và điền bảng từ trên xuống bằng ghi nhớ kết quả hoặc từ dưới lên theo một thứ tự của đồ thị bài toán con;
- chặn chi phí của một quy hoạch động bằng tổng qua các bài toán con của công việc cho mỗi bài, và khôi phục một nghiệm từ bảng;
- giải bài toán lập lịch khoảng có trọng số, dãy con tăng dài nhất và dãy con chung dài nhất, khoảng cách chỉnh sửa và phép gióng hàng hai từ;
- giải bài toán cái túi 0-1 và bài toán tổng tập con trong thời gian giả đa thức, và giải thích tại sao đây không phải thời gian đa thức;
- tìm thứ tự tốt nhất của một dãy phép nhân ma trận và một cây tìm kiếm nhị phân tối ưu, một tập độc lập lớn nhất của một cây, và một lộ trình ngắn nhất qua $n$ thành phố trong $O(2^n n^2)$ bước;
- đọc các thuật toán Bellman-Ford và Floyd-Warshall như các quy hoạch động, và phát biểu nguyên lý tối ưu và một bài toán mà nó thất bại.

## Kiến thức cần có

Từ D1, bạn cần các hệ thức truy hồi, các [[catalan-number|số Catalan]] (@def:catalan-number, @thm:catalan-formula), sắp xếp patience cho [[longest-increasing-subsequence|dãy con tăng dài nhất]] (@alg:patience-sorting, @prop:patience-sorting), các [[independent-set|tập độc lập]] (@def:col-clique-independent) và các [[hamiltonian-cycle|chu trình Hamilton]] (@def:hamiltonian-cycle). Từ F1, bạn cần các [[fibonacci-number|số Fibonacci]] (@def:fibonacci) và các hệ số nhị thức (@def:binomial-coefficient). Từ tập này, bạn cần máy RAM theo từ (@def:amz-word-ram), cây tìm kiếm nhị phân (@def:dst-bst), thứ tự tô pô (@def:gra-topological, @alg:gra-dag-paths) và các thuật toán Bellman-Ford và Floyd-Warshall (@alg:gra-bellman-ford, @alg:gra-floyd-warshall).

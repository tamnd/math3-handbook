---
title: "Bài toán sắp xếp"
source: content/D12-algorithms/02-sorting-selection/01-srt-problem.md
source_hash: "fa633aaa"
translator: agent
reviewed_by: ""
---

Một danh sách học sinh xếp theo điểm, một danh sách tệp xếp theo ngày, các từ của một cuốn từ điển xếp theo thứ tự chữ cái: mỗi thứ là một danh sách bản ghi được sắp xếp theo một khóa. Mục này cố định các từ ngữ cho bài toán và nhắc lại hai phương pháp sắp xếp của D1.

## Khóa, bản ghi và phép so sánh

Đầu vào là một dãy $n$ bản ghi $a_0, a_1, \dots, a_{n-1}$ trong một mảng. Mỗi bản ghi có một [khóa]{.idx}, và các khóa lấy từ một tập được sắp thứ tự toàn phần, như các số nguyên hay các từ theo thứ tự chữ cái. Bản ghi có thể chứa thêm dữ liệu, và dữ liệu này di chuyển cùng khóa của nó. Sắp xếp dãy là hoán vị các bản ghi sao cho các khóa theo thứ tự không giảm. Hai bản ghi có thể có khóa bằng nhau, và khi đó thứ tự nào cũng đúng.

Một [thuật toán sắp xếp dựa trên so sánh]{.idx} chỉ biết về các khóa bằng cách so sánh hai khóa: nó hỏi liệu $a_i \le a_j$ và nhận câu trả lời có hoặc không. Sắp xếp chèn và sắp xếp trộn của D1 là các thuật toán sắp xếp dựa trên so sánh. Chi phí của một thuật toán sắp xếp dựa trên so sánh được đếm bằng số phép so sánh, và với mỗi phương pháp của chương này, các bước khác của máy RAM theo từ (@def:amz-word-ram) nhiều nhất bằng một hằng số nhân với số phép so sánh. @sec:srt-linear rời mô hình này: nó dùng các khóa như những số nguyên, làm chỉ số của một mảng.

Ngoài số bước, hai tính chất của một phương pháp sắp xếp có ý nghĩa trong thực tế.

::: definition def:srt-stable (Sắp xếp ổn định và sắp xếp tại chỗ)
Một phương pháp sắp xếp là một **sắp xếp ổn định** nếu các bản ghi có khóa bằng nhau xuất hiện ở đầu ra theo cùng thứ tự như ở đầu vào. Một thuật toán là một **thuật toán tại chỗ** nếu ngoài mảng đầu vào, nó chỉ dùng thêm $O(1)$ từ bộ nhớ, hoặc $O(\log n)$ từ cho một ngăn xếp các lời gọi đệ quy.
:::

::: lean def:srt-stable
:::

Tính ổn định có ý nghĩa khi các bản ghi được sắp xếp hai lần. Sắp xếp danh sách một lớp theo tên rồi, bằng một sắp xếp ổn định, theo điểm. Khi đó các học sinh có điểm bằng nhau vẫn theo thứ tự chữ cái. Sắp xếp theo cơ số ở @sec:srt-linear dùng ý này cho mỗi chữ số của các khóa. Bộ nhớ có ý nghĩa khi dữ liệu vừa đủ chứa trong bộ nhớ của máy. Khi đó một phương pháp cần một mảng thứ hai gồm $n$ bản ghi sẽ thất bại, còn một phương pháp tại chỗ vẫn chạy được.

::: example ex:srt-stable-sorts
Sắp xếp chèn (@alg:insertion-sort) là ổn định và tại chỗ. Nó chỉ chuyển một bản ghi $x$ sang trái qua các khóa lớn hơn, vì vòng lặp dừng tại một khóa $a_{j-1} \le x$, nên nó không bao giờ chuyển một bản ghi qua một khóa bằng nó. Nó dùng thêm hai từ, $x$ và $j$. Sắp xếp trộn (@alg:merge-sort) là ổn định nếu phép trộn lấy bản ghi của nửa trái khi hai khóa bằng nhau, như @lem:asy-merge làm. Nó không phải là tại chỗ: phép trộn ghi vào một mảng thứ hai gồm $n$ bản ghi. Sắp xếp vun đống và sắp xếp nhanh ở @sec:srt-heapsort và @sec:srt-quicksort là tại chỗ nhưng không ổn định.
:::

Có thể làm cho mọi thuật toán sắp xếp trở nên ổn định với một cái giá. Thay mỗi khóa $k_i$ bằng cặp $(k_i, i)$, và so sánh các cặp theo thứ tự từ điển. Khi đó không có hai khóa nào bằng nhau, và thứ tự đầu ra của các khóa bằng nhau là thứ tự đầu vào. Việc này cần thêm $n$ từ cho các chỉ số, nên phép sắp xếp không còn là tại chỗ.

## Nghịch thế

Một dãy cách trạng thái đã sắp xếp bao xa? Một cách đo đếm các cặp sai thứ tự.

::: definition def:srt-inversion (Nghịch thế)
Cho $a_0, \dots, a_{n-1}$ là một dãy các khóa. Một **nghịch thế của dãy** là một cặp chỉ số $(i, j)$ với $i < j$ và $a_i > a_j$. Số nghịch thế của $a$ được viết là $\operatorname{inv}(a)$.
:::

::: lean def:srt-inversion
:::

Dãy $5, 2, 4, 6, 1, 3$ có 9 nghịch thế: $(5, 2)$, $(5, 4)$, $(5, 1)$, $(5, 3)$, $(2, 1)$, $(4, 1)$, $(4, 3)$, $(6, 1)$ và $(6, 3)$, viết theo các khóa của chúng. Một dãy đã sắp xếp không có nghịch thế nào, và một dãy $n$ khóa phân biệt theo thứ tự giảm có mọi cặp trong $\binom{n}{2} = n(n-1)/2$ cặp là nghịch thế. Với một hoán vị của $\{1, \dots, n\}$, đây là nghịch thế của hoán vị mà D2 dùng để định nghĩa dấu.

Một phép đổi chỗ hai phần tử kề nhau $a_k$ và $a_{k+1}$ với $a_k > a_{k+1}$ xóa đúng một nghịch thế, là cặp $(k, k+1)$. Các cặp khác giữ thứ tự của chúng. Một khóa thứ ba nằm bên trái cả hai hay bên phải cả hai vẫn ở đó, và các cặp của nó với hai khóa giữ thứ tự. Sắp xếp chèn dịch một bản ghi $x$ qua mỗi khóa lớn hơn ở bên trái nó, và mỗi lần dịch là một phép đổi chỗ như vậy.

::: proposition prop:srt-insertion-inversions (Nghịch thế và các phép đổi chỗ cục bộ)
1. Một phương pháp sắp xếp chỉ thay đổi thứ tự của các bản ghi bằng các phép đổi chỗ hai phần tử kề nhau thực hiện ít nhất $\operatorname{inv}(a)$ phép đổi chỗ trên đầu vào $a$. Sắp xếp chèn thực hiện đúng $\operatorname{inv}(a)$ lần dịch và nhiều nhất $n - 1 + \operatorname{inv}(a)$ phép so sánh.
2. Nếu $a$ là một hoán vị ngẫu nhiên đều của $n$ khóa phân biệt thì $\mathbb{E}[\operatorname{inv}(a)] = n(n-1)/4$.
:::

::: proof
1. Mỗi phép đổi chỗ hai phần tử kề nhau làm số nghịch thế thay đổi đúng 1, tăng hoặc giảm, như đã chỉ ra ở trên. Đầu ra không có nghịch thế nào, nên cần ít nhất $\operatorname{inv}(a)$ phép đổi chỗ. Phát biểu về sắp xếp chèn là @prop:asy-insertion-cost.
2. Với $i < j$, gọi $X_{ij}$ là biến chỉ thị (@def:indicator-variable) của biến cố $a_i > a_j$. Khi đó $\operatorname{inv}(a) = \sum_{i < j} X_{ij}$. Đổi chỗ các khóa ở vị trí $i$ và $j$. Đây là một song ánh trên các hoán vị, và nó biến các hoán vị có $a_i > a_j$ thành các hoán vị có $a_i < a_j$. Vậy $\mathbb{P}(a_i > a_j) = \frac12$, và $\mathbb{E}[X_{ij}] = \frac12$. Theo tính tuyến tính của kỳ vọng (@thm:linearity-expectation-finite),
$$
\mathbb{E}[\operatorname{inv}(a)] = \sum_{i < j} \mathbb{E}[X_{ij}] = \binom{n}{2} \cdot \frac12 = \frac{n(n-1)}{4} .
$$
:::

::: lean prop:srt-insertion-inversions
:::

Vậy sắp xếp chèn thực hiện trung bình từ $n(n-1)/4$ đến $n(n-1)/4 + n - 1$ phép so sánh. Chi phí trung bình của nó là $\Theta(n^2)$, cùng bậc với trường hợp xấu nhất của nó. Phần 1 nói nhiều hơn: mọi phương pháp chỉ di chuyển các bản ghi bằng các phép đổi chỗ hai phần tử kề nhau, như [sắp xếp nổi bọt]{.idx}, có chi phí trung bình $\Omega(n^2)$. Một thuật toán sắp xếp nhanh phải di chuyển các bản ghi qua những khoảng cách xa. Sắp xếp trộn chuyển chúng sang một mảng thứ hai, sắp xếp vun đống chuyển chúng giữa gốc và các lá của một cây, và sắp xếp nhanh chuyển chúng qua một phần tử chốt.

Sắp xếp chèn nhanh khi $\operatorname{inv}(a)$ nhỏ. Trên một danh sách đã sắp xếp trừ $k$ bản ghi sai chỗ, nó thực hiện $O(nk)$ phép so sánh. Vì lý do này, trong thực tế các thuật toán sắp xếp nhanh thường hoàn tất các đoạn ngắn của mảng bằng sắp xếp chèn. Ví dụ, hàm sắp xếp của thư viện Go dùng nó cho các đoạn có nhiều nhất 12 bản ghi.

::: pitfall pit:srt-random-input (Đầu vào ngẫu nhiên không phải là điều được cho sẵn)
Chi phí trung bình của @prop:srt-insertion-inversions là một giá trị trung bình trên các đầu vào ngẫu nhiên. Đầu vào thật thường khác xa ngẫu nhiên: chúng thường gần như đã sắp xếp, hoặc được sắp xếp ngược. Khi đó một phương pháp nhanh trung bình có thể chậm trên mọi đầu vào xuất hiện. @sec:srt-quicksort thay vào đó đặt tính ngẫu nhiên vào thuật toán, để cận của nó đúng với mỗi đầu vào.
:::

::: check chk:srt-problem
1. Đếm số nghịch thế của $3, 1, 4, 1, 5, 9, 2, 6$.
2. Sắp xếp các bản ghi $(2, a), (1, b), (2, c), (1, d)$ theo các số của chúng bằng một sắp xếp ổn định. Những đầu ra nào là đúng với một sắp xếp không ổn định?
3. Một hoán vị của $\{1, \dots, n\}$ và hoán vị đảo ngược của nó có tổng cộng bao nhiêu nghịch thế?
:::

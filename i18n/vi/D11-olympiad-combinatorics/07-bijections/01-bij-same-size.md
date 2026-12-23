---
title: "Hai tập cùng kích thước"
source: content/D11-olympiad-combinatorics/07-bijections/01-bij-same-size.md
source_hash: "9d6dbddd"
translator: agent
reviewed_by: ""
---

Một chứng minh song ánh của D1 Chương 1 chỉ ra rằng hai tập hữu hạn $A$ và $B$ có cùng kích thước bằng một ánh xạ $f \colon A \to B$ là đơn ánh và toàn ánh (@prop:cnt-same-size). Trong thực hành ta đưa ra hai ánh xạ, $f \colon A \to B$ và $g \colon B \to A$, và kiểm tra rằng $g(f(a)) = a$ và $f(g(b)) = b$. Khi đó mỗi ánh xạ là ngược của ánh xạ kia, và cả hai đều là song ánh. Phép kiểm tra này thường dễ hơn một chứng minh trực tiếp rằng $f$ là đơn ánh và toàn ánh, và nó là thói quen của chương này: mỗi song ánh đi kèm ánh xạ ngược của nó.

## Hợp thành

Một hợp thành của một số nguyên dương $n$ là một dãy $(a_1, \dots, a_k)$ các số nguyên dương với $a_1 + \dots + a_k = n$. Thứ tự có ý nghĩa, nên $1 + 2$ và $2 + 1$ là hai hợp thành khác nhau của 3. Các hợp thành của 3 là $3$, $2 + 1$, $1 + 2$ và $1 + 1 + 1$.

::: example ex:bij-compositions (Vạch giữa các chấm)
Viết $n$ chấm thành một hàng. Có $n - 1$ khe giữa các chấm kề nhau. Một hợp thành $(a_1, \dots, a_k)$ đặt một vạch sau $a_1$ chấm đầu tiên, một vạch sau $a_2$ chấm tiếp theo, và cứ thế, không có vạch sau phần cuối cùng. Vậy nó cho một tập gồm $k - 1$ khe, các khe ở các vị trí $a_1$, $a_1 + a_2$, ..., $a_1 + \dots + a_{k-1}$. Ngược lại, một tập các khe cắt hàng thành các khối, và kích thước của các khối từ trái sang phải tạo thành một hợp thành. Hai ánh xạ là ngược của nhau. Vậy số hợp thành của $n$ thành $k$ phần là $\binom{n-1}{k-1}$, và số hợp thành của $n$ là $2^{n-1}$, số tập con của các khe. Với $n = 3$, bốn tập con của hai khe cho bốn hợp thành ở trên.
:::

Cùng bức tranh đó với $k - 1$ vạch và $n - k$ chấm, trong đó các phần có thể rỗng, cho phương pháp sao và vạch của D1 Chương 2 (@thm:stars-and-bars). Các hợp thành có phần bị hạn chế dẫn đến những phép đếm khác, chẳng hạn các số Fibonacci của @exr:bij-ones-twos.

## Ánh xạ $k$ đối 1

Một song ánh là một ánh xạ 1 đối 1. Một ánh xạ $f \colon A \to B$ là $k$ đối 1 khi mỗi phần tử của $B$ có đúng $k$ nghịch ảnh, tức là đúng $k$ phần tử $a$ với $f(a) = b$. Khi đó $\lvert A \rvert = k \lvert B \rvert$. Đây là quy tắc chia của D1 Chương 2 (@prop:sel-division-rule), với các lớp của $A$ cho bởi giá trị của $f$. Trong một bài toán Olympic, ánh xạ là phần khó, và việc đếm các nghịch ảnh thường là một bài toán nhỏ riêng.

Các ngọn đèn của IMO 2008 là một ví dụ gọn. Có $2n$ ngọn đèn, đánh số từ 1 đến $2n$, ban đầu đều tắt. Ở mỗi bước ta đổi trạng thái một đèn, từ tắt sang bật hoặc từ bật sang tắt. Cho $k \ge n$ với $k - n$ chẵn. Gọi $N$ là số dãy $k$ bước kết thúc với các đèn 1 đến $n$ bật và các đèn $n + 1$ đến $2n$ tắt. Gọi $M$ là số dãy như vậy trong đó không đèn nào từ $n + 1$ đến $2n$ từng được bật. Một dãy là danh sách các đèn được đổi trạng thái, từng bước một, như trong @fig:bij-lamps.

::: figure fig:bij-lamps {fig=d11-bij-lamps}
Ánh xạ của @prop:bij-lamps với $n = 2$ đèn mỗi bên và $k = 4$ bước: một hàng cho mỗi bước, một cột cho mỗi đèn, và một chấm tại đèn được đổi trạng thái. Trái: dãy $1, 1, 1, 2$ thuộc loại được đếm bởi $M$. Phải: $2^{k-n} = 4$ dãy thuộc loại được đếm bởi $N$ mà ánh xạ gửi về nó. Mỗi dãy chuyển một số chẵn trong ba lần đổi trạng thái của đèn 1 sang đèn 3.
:::

::: proposition prop:bij-lamps (IMO 2008, Bài 5)
Với $N$ và $M$ như trên, $N = 2^{k-n} M$ [@imo2008].
:::

::: proof
Một dãy thuộc loại được đếm bởi $M$ chỉ đổi trạng thái các đèn 1 đến $n$, vì một lần đổi trạng thái đèn $n + i$ sẽ bật nó lên. Đèn $i$ kết thúc ở trạng thái bật, nên nó được đổi trạng thái một số lẻ lần. Cho $f$ gửi một dãy thuộc loại được đếm bởi $N$ đến dãy trong đó mỗi lần đổi trạng thái đèn $n + i$ trở thành một lần đổi trạng thái đèn $i$.

Ảnh thuộc loại được đếm bởi $M$. Trong dãy ban đầu, đèn $i$ được đổi trạng thái một số lẻ lần và đèn $n + i$ một số chẵn lần, vì đèn $i$ kết thúc bật và đèn $n + i$ kết thúc tắt. Trong ảnh, đèn $i$ được đổi trạng thái bằng số lần của cả hai đèn gộp lại, một số lẻ lần, nên nó kết thúc bật. Các đèn $n + 1$ đến $2n$ không bao giờ được đổi trạng thái trong ảnh.

Bây giờ đếm các nghịch ảnh của một dãy $m$ thuộc loại được đếm bởi $M$. Giả sử đèn $i$ được đổi trạng thái $k_i$ lần trong $m$, nên mỗi $k_i$ lẻ và $k_1 + \dots + k_n = k$. Một nghịch ảnh chọn, cho mỗi đèn $i$, một tập $T_i$ trong $k_i$ bước đổi trạng thái đèn $i$. Tại các bước này nghịch ảnh đổi trạng thái đèn $n + i$ thay cho nó. Kết quả kết thúc ở đúng trạng thái khi và chỉ khi đèn $n + i$ được đổi trạng thái một số chẵn lần, tức là khi mỗi $T_i$ có kích thước chẵn. Khi đó đèn $i$ được đổi trạng thái $k_i - \lvert T_i \rvert$ lần, một số lẻ. Theo @prop:cnt-even-odd, một tập gồm $k_i \ge 1$ phần tử có $2^{k_i - 1}$ tập con kích thước chẵn. Vậy $m$ có
$$ 2^{k_1 - 1} \cdot 2^{k_2 - 1} \cdots 2^{k_n - 1} = 2^{k - n} $$
nghịch ảnh, một số không phụ thuộc vào $m$. Vậy $f$ là $2^{k-n}$ đối 1, và $N = 2^{k-n} M$.
:::

Tỉ số là một lũy thừa của 2 với mọi $n$ và $k$, nhưng bản thân $M$ là một tổng đan dấu dài, mà @exr:bij-lamps-count sẽ tìm ra. Điều này là điển hình. Một ánh xạ nhiều đối một có thể tìm ra tỉ số của hai phép đếm khi không phép đếm nào dễ. Một cách tiếp cận trực tiếp sẽ phải tính cả hai số rồi chia.

::: check chk:bij-same-size
1. Liệt kê các hợp thành của 5 thành 3 phần, và cho biết tập các khe của mỗi hợp thành.
2. Với $n = 1$ và $k = 3$, liệt kê $N = 4$ dãy của bài toán các ngọn đèn và $M = 1$ dãy, và kiểm tra @prop:bij-lamps.
3. Trong @fig:bij-lamps, vì sao đèn 2 phải được đổi trạng thái ở bước 4 trong mỗi nghịch ảnh trong bốn nghịch ảnh?
:::

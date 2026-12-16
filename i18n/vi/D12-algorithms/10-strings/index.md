---
title: "Thuật toán trên xâu"
source: content/D12-algorithms/10-strings/index.md
source_hash: "0264804b"
translator: agent
reviewed_by: ""
---

Tìm từ $a^{31}b$ trong văn bản $a^{63}b$. Một chương trình thử từng vị trí và so sánh từng chữ cái tới chỗ không khớp đầu tiên thực hiện 1056 phép so sánh. Tại mỗi vị trí trong 33 vị trí, nó đọc 31 chữ a trước khi chữ b thất bại. Một bộ so khớp không bao giờ lùi lại trong văn bản thực hiện nhiều nhất 128 phép so sánh, gấp đôi độ dài của văn bản. @fig:str-opening cho thấy cả hai số đếm với các mẫu có độ dài từ 1 tới 32.

::: figure fig:str-opening {fig=d12-str-opening width=0.85}
Số phép so sánh chữ cái để tìm $p = a^{m-1}b$ trong văn bản $t = a^{63}b$, theo độ dài $m$ của mẫu. Bộ so khớp ngây thơ thực hiện $m(n - m + 1)$ phép so sánh, với $n = 64$. Bộ so khớp của Knuth, Morris và Pratt nằm dưới đường nét đứt $2n = 128$ với mọi $m$.
:::

Bộ so khớp thứ hai dùng những gì các phép so sánh đã cho thấy. Sau một chỗ không khớp, các chữ cái đã khớp là đã biết, và chúng là các chữ cái của mẫu. Vậy chương trình có thể tính trước, từ mẫu, mẫu được phép dịch đi bao xa. Bảng này là hàm tiền tố, và nó đến từ các biên của các tiền tố của mẫu: các từ vừa là tiền tố vừa là hậu tố. Cũng các biên này cho các chu kỳ của một từ, và định lý của Fine và Wilf về hai chu kỳ.

Chương này xét hai loại câu hỏi. Ở loại thứ nhất, một văn bản được tìm một lần với một mẫu. Bộ so khớp ngây thơ, các dấu vân tay của Karp và Rabin, và thuật toán của Knuth, Morris và Pratt trả lời câu hỏi này. Ở loại thứ hai, một văn bản được tìm nhiều lần. Khi đó việc sắp xếp mọi hậu tố của văn bản một lần là đáng giá. Việc này cho mảng hậu tố, và một phép tìm kiếm nhị phân trong nó tìm một mẫu trong $O(m \log n)$ bước. Mảng hậu tố được dựng bằng nhân đôi tiền tố với sắp xếp theo cơ số như trong Chương 2, và các tiền tố chung dài nhất của các phần tử đứng cạnh nhau có được trong thời gian tuyến tính. Chương này kết thúc với tiền tố, hậu tố và chu kỳ của danh sách trong Lean.

Gói Go `examples/D12/strings` chứa mọi thuật toán của chương, với các phép thử so với thư viện chuẩn và so với phép vét cạn trên các văn bản ngẫu nhiên trên các bảng chữ cái nhỏ.

## Mục tiêu

Học xong chương này, bạn có thể:

- phát biểu bài toán so khớp xâu, và chặn bộ so khớp ngây thơ trong trường hợp xấu nhất và trên các văn bản ngẫu nhiên;
- tính các dấu vân tay trượt modulo một số nguyên tố, và chặn xác suất của một lần khớp giả của thuật toán Rabin-Karp;
- tính hàm tiền tố của một mẫu trong $O(m)$ bước, và chạy thuật toán Knuth-Morris-Pratt với nhiều nhất $2n$ phép so sánh;
- tìm mọi chu kỳ của một từ từ các biên của nó, và phát biểu và chứng minh định lý của Fine và Wilf;
- dựng một mảng hậu tố bằng nhân đôi tiền tố, tìm một mẫu trong nó, và tính mảng lcp của nó bằng phương pháp của Kasai và các cộng sự;
- đếm các xâu con phân biệt của một từ và tìm xâu con lặp lại dài nhất của nó từ mảng lcp.

## Kiến thức cần có

Từ D1, bạn cần các từ trên một bảng chữ cái (@def:word), và các xâu của các chương trình ở trường là đủ cho ký hiệu. Từ F1, bạn cần ước chung lớn nhất (@def:gcd), số nguyên tố (@def:prime), đồng dư (@def:congruence) và phần tử nghịch đảo modulo một số nguyên tố (@prop:inverse-mod-n). Từ P1, bạn cần kỳ vọng (@def:expectation-discrete) và tính tuyến tính của nó (@thm:linearity-expectation). Từ tập này, bạn cần máy RAM theo từ (@def:amz-word-ram), phương pháp thế năng (@def:amz-potential, @thm:amz-potential-method), cùng sắp xếp đếm và sắp xếp theo cơ số (@alg:srt-counting-sort, @alg:srt-radix-sort, @prop:srt-radix-correct).

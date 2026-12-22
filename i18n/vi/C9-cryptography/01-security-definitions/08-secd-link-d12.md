---
title: "Thời gian đa thức và các lớp P và NP"
source: content/C9-cryptography/01-security-definitions/08-secd-link-d12.md
source_hash: "4c948ab9"
translator: agent
reviewed_by: ""
---

## Thời gian đa thức và các lớp P và NP {#sec:secd-link-d12 link=D12}

Mục này nối chương với các lớp P và NP của D12, và phần còn lại của cuốn sách không phụ thuộc vào nó. D12 gọi một bài toán quyết định là dễ khi có một thuật toán giải nó trong [[polynomial-time|thời gian đa thức]] (@def:npc-class-p). Lớp NP chứa các bài toán mà mỗi câu trả lời “có” đều kèm một chứng chỉ ngắn, kiểm tra được trong thời gian đa thức (@def:npc-class-np). Cả hai khái niệm đếm các bước trong một mô hình tính toán cố định. Các mô hình thông thường mô phỏng lẫn nhau với thời gian chỉ tăng theo một đa thức, nên @def:secd-efficient không phụ thuộc vào cách chọn mô hình.

Một hệ mã có khóa ngắn luôn gặp NP. Cho các khóa có $\lambda$ bit và các thông điệp có $2\lambda$ bit. Cho trước $c$ và $m$, có khóa $k$ nào để $\mathrm{Dec}(k, c) = m$ không? Khóa là một chứng chỉ, nên câu hỏi này thuộc NP. Nếu $\mathrm{P} = \mathrm{NP}$, một kẻ tấn công trả lời nó trong thời gian đa thức. Trong trò chơi một thông điệp, nó chọn đều $m_0$ và $m_1$, rồi trả lời $b' = 0$ nếu câu trả lời cho $(c, m_0)$ là có. Trong thế giới $b = 0$, nó luôn đúng. Trong thế giới $b = 1$, $m_0$ độc lập với $c$, và $2^\lambda$ khóa giải mã $c$ thành không quá $2^\lambda$ trong số $2^{2\lambda}$ thông điệp. Vậy nó sai với xác suất không quá $2^{-\lambda}$. Lợi thế của nó ít nhất là $\frac12 (1 - 2^{-\lambda})$. Một chứng minh rằng một hệ mã nào đó thuộc loại này an toàn sẽ chứng minh $\mathrm{P} \ne \mathrm{NP}$. Đó là lý do vì sao các chứng minh của cuốn sách này bắt đầu từ các giả thiết.

Bảng sau so sánh các phép quy dẫn của D12 (@def:npc-reduction) với các phép quy dẫn của chương này.

| | Phép quy dẫn thời gian đa thức | Phép quy dẫn chứng minh an toàn |
| --- | --- | --- |
| từ đâu tới đâu | từ một bài toán quyết định tới một bài toán khác | từ một trò chơi tới một trò chơi khác |
| nó dùng gì | một thuật toán giải đúng trên mọi đầu vào | một kẻ tấn công có lợi thế, trên các đầu vào ngẫu nhiên |
| cái gì phải đúng | câu trả lời, với mỗi đầu vào | phân phối của các tin mà kẻ tấn công thấy |
| đếm cái gì | thời gian đa thức | thời gian và độ hao hụt lợi thế |
| kết luận | khó trong trường hợp xấu nhất | khó trong trường hợp trung bình, theo phân phối của trò chơi |

Có thể dựng một hệ mã trên một bài toán [[np-complete|NP-đầy đủ]] và dùng độ khó của nó không? Dòng cuối của bảng cho thấy khoảng cách. Tính NP-khó nói rằng không thuật toán thời gian đa thức nào đúng trên mọi đầu vào, nếu $\mathrm{P} \ne \mathrm{NP}$. Nó vẫn cho phép có một thuật toán đúng trên gần như mọi đầu vào. Một khóa là một đầu vào ngẫu nhiên, nên một hệ mã cần một bài toán khó trong trường hợp trung bình.

::: example ex:secd-average-case (Một bài toán NP-đầy đủ mà dễ trong trường hợp trung bình)
Quyết định xem một đồ thị có một cách [[coloring|tô màu]] với 3 màu hay không là NP-đầy đủ (@thm:ckl-colouring). Hãy lấy ngẫu nhiên một đồ thị có 4000 đỉnh, trong đó mỗi cặp đỉnh là một cạnh với xác suất $1/2$. Chia các đỉnh thành 1000 nhóm bốn đỉnh. Một nhóm có đủ sáu cạnh của nó với xác suất $2^{-6}$, và khi đó không có cách tô nào với 3 màu. Các nhóm độc lập, nên xác suất để không nhóm nào thuộc loại này là $(63/64)^{1000} = 1.45 \cdot 10^{-7}$. Một thuật toán luôn nói không thì chỉ sai với xác suất không quá số này, và nó không hề nhìn đồ thị.
:::

Vậy một bài toán khó dùng cho mật mã học cần một phân phối trên các đầu vào của nó. Nó cũng cần một cách lấy ngẫu nhiên một đầu vào cùng với lời giải của đầu vào đó, vì chủ của khóa phải giữ lời giải. Các hàm một chiều trong Chương 2 có cả hai. Với một số bài toán, có một phép quy dẫn từ trường hợp xấu nhất tới trường hợp trung bình. Chương 6 chỉ ra điều này cho lôgarit trong một nhóm cố định, và Chương 10 cho các dàn. Chưa ai biết một phép quy dẫn như vậy cho một bài toán NP-đầy đủ.

::: check chk:secd-link-d12
1. Kẻ tấn công của mục này dùng $\mathrm{P} = \mathrm{NP}$. Nó thất bại ở đâu với đệm dùng một lần?
2. Có người chứng minh rằng phá một hệ mã với mọi khóa là NP-khó. Vì sao hệ mã vẫn có thể vô dụng?
3. Trong câu hỏi về $c$ và $m$, khóa đóng vai phần nào của @def:npc-class-np?
:::

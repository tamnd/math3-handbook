---
title: Thuật toán trước khi có máy
source: content/F5-computability/01-register-machines/01-rgm-algorithms.md
source_hash: "bd567b8b"
translator: agent
reviewed_by: ""
---

Con người đã tính toán theo các quy tắc cố định trong hàng nghìn năm trước khi có ai định nghĩa một quy tắc tính toán là gì. Mục này xem xét ba quy tắc như vậy, câu hỏi năm 1928 đã khiến một định nghĩa trở nên cần thiết, và những gì định nghĩa đó phải đem lại.

## Ba thuật toán cổ

Quyển VII của bộ *Cơ sở* của Euclid tìm ước chung lớn nhất của hai số bằng một danh sách lệnh cố định [@heath1908, Volume 2, Book VII, Proposition 2]. Ở dạng dùng số dư, nó như sau.

::: example ex:rgm-euclid
Để tìm $\gcd(a, b)$ với các số tự nhiên $a$ và $b$:

1. nếu $b = 0$ thì đáp số là $a$; dừng;
2. thay $(a, b)$ bởi $(b, r)$, trong đó $r$ là số dư của $a$ khi chia cho $b$, và đi tới bước 1.

Với $84$ và $36$, các cặp là $(84, 36)$, $(36, 12)$ và $(12, 0)$, nên $\gcd(84, 36) = 12$. Lần chạy dừng với mọi đầu vào, vì số thứ hai giảm sau mỗi lần qua bước 2 và một dãy giảm các số tự nhiên là hữu hạn.
:::

Phép nhân nhiều chữ số ở trường phổ thông là một ví dụ thứ hai. Nó nhân hai số viết trong hệ cơ số mười bằng một bảng tích của các chữ số, một quy tắc nhớ và một quy tắc cộng các hàng. Sàng Eratosthenes là ví dụ thứ ba. Để liệt kê các số nguyên tố tới $N$, hãy viết $2, 3, \dots, N$, và với mỗi số chưa bị gạch, gạch đi các bội của nó lớn hơn chính nó. Các số còn lại là các số nguyên tố.

Ba quy tắc này có chung một dạng. Mỗi quy tắc là một văn bản hữu hạn. Mỗi quy tắc làm việc trên các đối tượng hữu hạn, các số hoặc các danh sách chữ số, theo các bước rời rạc. Mỗi bước được xác định bởi văn bản và bởi các đối tượng đang có, không có sự lựa chọn và không có may rủi trong đó. Người làm theo văn bản không cần hiểu sâu bài toán, chỉ cần cẩn thận. Mỗi lần chạy hoặc dừng với một đáp số hoặc tiếp tục mãi, và văn bản không cố định trước một cận nào cho số bước hay cho kích thước của các đối tượng.

Một **thuật toán** là một danh sách hữu hạn các lệnh thuộc loại này. Nó tác động lên dữ liệu hữu hạn theo các bước rời rạc, mỗi bước được xác định bởi các lệnh và dữ liệu hiện tại, và một lần chạy dừng thì cho một đáp số. Đây là một mô tả, chưa phải một định nghĩa. Nó không nêu tên lệnh cụ thể nào, và nó không nói “được xác định bởi” nghĩa là gì.

## Bài toán quyết định

Năm 1928 Hilbert và Ackermann đòi hỏi một thuật toán có phạm vi mới [@hilbert1928]. *Entscheidungsproblem* của họ, bài toán quyết định, đòi hỏi một thuật toán nhận một công thức bất kỳ của logic bậc nhất và quyết định trong hữu hạn bước nó có hằng đúng logic hay không. Họ gọi đó là bài toán chính của logic toán. Với logic mệnh đề, một thuật toán như vậy tồn tại: bảng chân trị của F2 (@alg:plf-truth-table) đi qua $2^n$ phép gán của $n$ biến của một công thức và tính giá trị của công thức tại mỗi phép gán.

Định lý đầy đủ của Gödel, từ F2, cho một nửa điều được đòi hỏi: nếu một công thức hằng đúng logic thì một phép tìm kiếm qua mọi phép suy dẫn sẽ tìm thấy một phép suy dẫn của nó trong hữu hạn bước. Nếu công thức không hằng đúng logic thì phép tìm kiếm không bao giờ kết thúc. Một thuật toán phải trả lời trong cả hai trường hợp.

Church và Turing chứng minh năm 1936 rằng bài toán quyết định không có lời giải [@church1936; @turing1937]. F2 phát biểu kết quả này thành @cor:inc-church và chứng minh nó từ định lý bất toàn, với từ “quyết định được” hiểu theo nghĩa không hình thức. Cuốn sách này làm cho nghĩa đó chính xác.

## Vì sao cần một định nghĩa

Để chỉ ra rằng một bài toán có thuật toán, chỉ cần viết một thuật toán và kiểm tra rằng nó đúng; không ai cần một định nghĩa tổng quát cho việc đó. Để chỉ ra rằng một bài toán không có thuật toán, ta phải chứng minh một mệnh đề về mọi thuật toán, và việc đó cần một định nghĩa của lớp mọi thuật toán. Một định nghĩa phải đáp ứng hai đòi hỏi kéo về hai hướng ngược nhau:

1. Nó phải đủ hẹp để chứng minh được các định lý về nó: các đối tượng của nó phải đơn giản và ít loại, để có thể lập luận về tất cả chúng cùng một lúc.
2. Nó phải đủ rộng để bao gồm mọi thuật toán, kể cả những thuật toán chưa ai viết ra. Nếu không, một chứng minh rằng không đối tượng nào của định nghĩa giải được một bài toán không nói gì về các thuật toán nói chung.

Chương này đáp ứng đòi hỏi thứ nhất bằng một máy mà các chương trình của nó có ba loại lệnh. Đòi hỏi thứ hai không chứng minh được, vì “mọi thuật toán” không phải là một lớp toán học. Các Chương 2 đến 5 đưa ra bằng chứng cho nó: bốn mô hình tính toán, được định nghĩa theo bốn cách khác nhau, tính đúng cùng các hàm. Đó là nội dung của luận đề Church-Turing ở Chương 4.

Hai đặc điểm của mô tả một thuật toán sẽ quan trọng ngay. Không có cận nào cố định trước cho thời gian hay cho bộ nhớ, nên một lần chạy có thể tiếp tục mãi, và một định nghĩa phải cho phép điều này. Một lần chạy tiếp tục mãi thì không cho đáp số, nên các hàm mà thuật toán tính là các hàm bộ phận, xác định tại những nơi lần chạy dừng.

::: check chk:rgm-algorithms
1. Chạy thuật toán của @ex:rgm-euclid với $105$ và $45$, và liệt kê các cặp.
2. Đặc điểm nào của mô tả một thuật toán không thỏa mãn với quy tắc “để quyết định một công thức có hằng đúng logic hay không, hãy xem xét mọi diễn giải của nó”?
3. Vì sao một phép tìm kiếm qua mọi phép suy dẫn không quyết định được tính hằng đúng logic trong logic bậc nhất?
:::

---
title: "Máy đã kiểm tra điều gì?"
source: content/F9-forcing/12-forcing-proof-assistant/01-fpax-opening.md
source_hash: "5d20f591"
translator: agent
reviewed_by: ""
---

Trong dự án của Han và van Doorn [@han2020], một máy tính đã chấp nhận dòng cuối của một tệp dài. Nói bằng lời thông thường, dòng này khẳng định rằng không có chứng minh nào của CH từ các tiên đề của ZFC, và cũng không có chứng minh nào của phủ định của CH. Làm sao một máy tính kiểm tra được một câu nói về mọi chứng minh? Có vô hạn chứng minh.

Máy không xem hết tất cả các chứng minh. Nó kiểm tra *một* chứng minh của câu đó, và chứng minh này là một văn bản hữu hạn viết bằng ngôn ngữ của chương trình.

## Hạng thức và kiểu

Một trợ lý chứng minh như Lean chỉ biết hai loại đối tượng: *kiểu* và *hạng thức*. Số $2$ là một hạng thức có kiểu $\mathbb{N}$. Một phát biểu cũng là một kiểu, và một chứng minh của phát biểu đó là một hạng thức có kiểu này. Để kiểm tra một chứng minh, chương trình tính kiểu của một hạng thức và so sánh kiểu đó với phát biểu. Phần nhỏ của chương trình làm việc này là *nhân kiểm tra*. Mọi phần khác, chẳng hạn phần tìm kiếm chứng minh, chỉ tạo ra các hạng thức để đưa cho nhân kiểm tra.

Vậy chương trình không biết thế nào là một tập hợp, một mô hình hay một poset forcing. Để có định lý Cohen, phải có người cho chương trình biết những điều đó.

## Ba thứ phải viết ra

“CH độc lập với ZFC” là một câu về các văn bản hữu hạn. Trước bổ đề đầu tiên, phải có ba thứ.

1. *Các tiên đề.* ZFC là một tập các câu, và tập này vô hạn: với mỗi công thức có một tiên đề tách. Vậy các công thức phải là các đối tượng của chương trình. Ta cần một kiểu các công thức, và trong kiểu đó cần một tập mang tên ZFC và một câu mang tên CH.
2. *Khái niệm chứng minh.* Ta cần một quan hệ “$\varphi$ suy dẫn được từ $T$”, với các quy tắc chính xác của một hệ suy dẫn.
3. *Nơi các mô hình tồn tại.* Để chỉ ra rằng không có phép suy dẫn nào, ta cần một cấu trúc mà trong đó các tiên đề đúng và CH thì không. Chương trình không có lớp $\mathbf{V}$. Các kiểu của chính chương trình phải làm việc này.

Hai thứ đầu thuộc về Mục 12.3, còn thứ ba thuộc về Mục 12.2 và Mục 12.4.

Nếu muốn tin kết quả, bạn phải đọc hai thứ đầu. Nếu tệp có một tiên đề thay thế bị viết sai, thì chứng minh được kiểm tra là chứng minh của một định lý về một lý thuyết khác. Nhưng bạn không cần đọc chứng minh. Trong dự án bằng Lean 3, hai thứ đầu là một phần nhỏ của hơn 21000 dòng.

## Lý thuyết nào chứng minh định lý này?

Hãy nhìn lại dòng cuối của tệp. Dòng này không có giả thiết “nếu ZFC phi mâu thuẫn”. Một lý thuyết mâu thuẫn chứng minh được mọi thứ, nên dòng này kéo theo rằng ZFC phi mâu thuẫn. Theo định lý thứ hai của Gödel (@thm:inc-second), ZFC không chứng minh được điều đó, nếu ZFC phi mâu thuẫn. Vậy chương trình dùng những nguyên lý mà ZFC không có.

Với Lean, người ta biết các nguyên lý này mạnh đến đâu. Carneiro [@carneiro2019] cho một mô hình của lý thuyết kiểu của Lean trong lý thuyết tập hợp. Lý thuyết mà ông cần là ZFC cùng với vô hạn tiên đề nữa: với mỗi số tự nhiên $n$, ta thêm tiên đề “có ít nhất $n$ bản số không đạt tới được” (@def:cum-inaccessible). Theo chiều ngược lại, Lean cùng với tiên đề chọn của nó có thể dựng mô hình của mỗi phần hữu hạn của lý thuyết này. Vậy “Lean đã chứng minh điều đó” là một khẳng định tương đối so với các bản số này.

@thm:cnch-independence nói ít hơn: *nếu* ZF phi mâu thuẫn, thì ZFC không chứng minh được CH và cũng không chứng minh được $\neg$CH. Một lý thuyết yếu về các đối tượng hữu hạn có thể chứng minh khẳng định này, vì chứng minh biến một phép suy dẫn thành một phép suy dẫn khác. Vậy dòng trong Lean và định lý của Mục 6.4 là hai định lý khác nhau, và máy buộc ta phải nói rõ ta muốn nói định lý nào.

::: pitfall
“Đã được máy tính kiểm tra” không có nghĩa là “đúng mà không cần giả thiết nào”. Nhân kiểm tra xác nhận rằng dòng cuối suy ra được từ các quy tắc của lý thuyết kiểu. Giả thiết rằng các quy tắc này phi mâu thuẫn vẫn còn đó, và câu hỏi liệu dòng cuối có nói đúng điều ta muốn nói hay không cũng vẫn còn đó.
:::

::: check chk:fpax-opening
1. Một tệp định nghĩa một kiểu các công thức, một tập `ZFC` và một câu `CH_f`, rồi chứng minh rằng không có phép suy dẫn nào của `CH_f` từ `ZFC`. Do nhầm lẫn, `ZFC` là tập rỗng. Nhân kiểm tra có báo lỗi không? Tệp này đã chứng minh điều gì?
2. Vì sao liệt kê lần lượt các tiên đề của ZFC trong tệp là không đủ?
3. Giả sử Lean chứng minh được “ZFC phi mâu thuẫn”. Điều này có mâu thuẫn với định lý thứ hai của Gödel không?
:::

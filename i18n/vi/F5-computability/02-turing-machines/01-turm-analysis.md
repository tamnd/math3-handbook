---
title: Phân tích của Turing
source: content/F5-computability/02-turing-machines/01-turm-analysis.md
source_hash: "d12d77df"
translator: agent
reviewed_by: ""
---

Turing không bắt đầu từ một cái máy. Ông bắt đầu từ một người tính toán bằng giấy và bút chì theo một quy tắc cố định, và ông hỏi phần nào của công việc đó là cốt yếu. Mục này đi theo lập luận của ông, từng bước một. Mỗi bước bỏ đi một sự tự do mà một quy tắc không thể dùng, và cái còn lại ở cuối là máy của @sec:turm-machine.

## Một người tính toán

Năm 1936, từ “computer” có nghĩa là một người tính toán. Turing xét một người như vậy đang thực hiện một phương pháp cố định, chẳng hạn phép chia nhiều chữ số hay việc tìm một phép suy dẫn trong một hệ hình thức [@turing1937, Section 9]. Người đó viết các ký hiệu lên giấy, nhìn chúng, và quyết định viết gì tiếp theo. Không có gì được để lại cho trực giác: tại mỗi thời điểm, quy tắc và tờ giấy xác định hành động tiếp theo. Đây là đòi hỏi của @sec:rgm-algorithms rằng mỗi bước được xác định bởi các lệnh và dữ liệu hiện tại.

Tờ giấy được chia thành các ô vuông, như trong vở số học của trẻ em, với một ký hiệu trong mỗi ô. Sau đó Turing lập luận cho năm hạn chế, mỗi hạn chế đúng với mọi người tính toán.

1. *Hữu hạn ký hiệu.* Một người chỉ phân biệt được hữu hạn ký hiệu. Nếu có vô hạn ký hiệu, một số ký hiệu sẽ khác nhau ít tùy ý, và người đó không thể chắc một ô chứa ký hiệu nào. Một số dài như $17\,325$ không phải là một ký hiệu: người đó đọc nó từng chữ số một.
2. *Hữu hạn trạng thái tinh thần.* Việc người đó làm tiếp theo phụ thuộc vào cái họ nhìn thấy và vào trạng thái tinh thần của họ. Trạng thái tinh thần ghi lại họ đang ở bước nào của phương pháp và họ đã để ý thấy gì. Turing lập luận rằng chỉ cần tính đến hữu hạn trạng thái tinh thần, vì cùng lý do như với các ký hiệu. Mọi thứ khác mà người đó cần nhớ có thể được viết ra giấy.
3. *Một tầm nhìn bị chặn.* Tại một thời điểm, người đó chỉ quan sát một số bị chặn các ô. Để đọc thêm, họ phải di chuyển.
4. *Mỗi lần một thay đổi.* Một hành động thay đổi ký hiệu trong một ô đang được quan sát, hoặc chuyển sự chú ý sang các ô khác. Một thay đổi lớn hơn là một dãy các hành động như vậy.
5. *Các bước di chuyển bị chặn.* Một bước chuyển sự chú ý đưa nó tới một ô nằm trong một khoảng cách bị chặn tính từ một ô đã được quan sát trước đó. Một người “tra tới chỗ được đánh dấu sao” có thể được mô hình hóa bằng một phép tìm dấu sao, từng ô một.

## Từ người tới máy

Năm hạn chế để lại một quá trình có hữu hạn ký hiệu và hữu hạn trạng thái, mà ở mỗi bước đọc một vùng bị chặn và thay đổi nó một chút. Sau đó Turing đơn giản hóa nó thêm nữa, mà không mất gì trong những thứ nó tính được.

Tầm nhìn của một số bị chặn các ô có thể được thay bằng tầm nhìn của một ô. Đọc $k$ ô cũng giống như đọc chúng từng ô một và nhớ những gì đã đọc trong trạng thái. Có hữu hạn điều nhớ như vậy, nên hữu hạn trạng thái vẫn đủ. Một bước di chuyển với khoảng cách bị chặn là một số bị chặn các bước di chuyển một ô. Một tờ giấy hai chiều có thể được thay bằng một hàng ô. Một tờ giấy là một danh sách các hàng của nó, và các hàng có thể được viết nối tiếp nhau với một dấu đánh dấu giữa chúng. Hàng phải không có điểm cuối, vì không có cận nào cho tờ giấy được cố định trước.

Cái còn lại là một máy với một tập hữu hạn các trạng thái và một băng gồm các ô xếp thành một hàng, với một đầu đọc ở trên một ô. Ở mỗi bước, máy đọc ký hiệu dưới đầu đọc, viết một ký hiệu vào đó, dịch đầu đọc một ô sang trái hoặc sang phải, và chuyển sang một trạng thái mới, tất cả đều được xác định bởi một bảng hữu hạn. @fig:turm-machine vẽ nó. Cùng năm đó, Post mô tả một người thợ đi dọc theo một hàng hộp và đánh dấu hoặc xóa chúng, một mô hình gần với mô hình của Turing [@post1936].

::: figure fig:turm-machine {fig=f5-turm-machine width=0.9}
Một máy Turing. Băng là một hàng ô không có điểm cuối theo cả hai hướng. Mọi ô trừ hữu hạn ô chứa ký hiệu trống, ở đây để trống. Đầu đọc ở trên một ô, có khung. Bộ điều khiển hữu hạn giữ trạng thái và bảng các phép chuyển. Trong một bước, nó đọc ký hiệu dưới đầu đọc, viết một ký hiệu, dịch đầu đọc một ô và đổi trạng thái.
:::

## Lập luận cho thấy gì

Lập luận của Turing không phải là một định lý. Tiền đề của nó, một người tính toán theo quy tắc, không phải là một đối tượng toán học, và không chứng minh nào có thể nối một khái niệm không hình thức với một khái niệm hình thức. Việc lập luận làm được là làm cho các hạn chế hiện ra rõ ràng. Ai nghi ngờ rằng máy tính được mọi thứ có thể tính được thì phải chỉ ra một bước của phân tích không đúng với một phương pháp tính toán nào đó. Gödel, người đã nghi ngờ các định nghĩa trước đó, chấp nhận định nghĩa này.

Khẳng định rằng máy Turing tính đúng các hàm mà một thuật toán nào đó tính là luận đề Church-Turing. Chương 4 phát biểu nó và thu thập các bằng chứng. Bằng chứng mạnh nhất là mọi định nghĩa chính xác của thuật toán từng được đề xuất đều cho cùng các hàm. Chương này chứng minh trường hợp đầu tiên của sự trùng khớp đó: máy Turing và máy thanh ghi tính đúng cùng các hàm bộ phận (@thm:turm-equivalence).

::: check chk:turm-analysis
1. Một người cộng hai số có $20$ chữ số bằng phương pháp ở trường. Phương pháp cần ít nhất những trạng thái tinh thần nào? Cái gì phải được viết ra thay vì được nhớ?
2. Theo lập luận của Turing, vì sao một người không được dùng vô hạn ký hiệu? Vì sao một chữ số viết có $20$ chữ số không phải là một ký hiệu?
3. Một phương pháp yêu cầu người đó so sánh ký hiệu đầu tiên và ký hiệu cuối cùng của một từ dài. Một người với tầm nhìn bị chặn thực hiện bước này như thế nào?
:::

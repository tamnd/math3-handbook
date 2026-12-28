---
title: "Các hệ con của số học bậc hai"
source: content/F13-proof-theory/10-second-order-arithmetic/index.md
source_hash: "9acaedb6"
translator: agent
reviewed_by: ""
---

Trên một màn hình có một số nằm giữa 0 và 1. Số ấy bắt đầu từ 0. Thỉnh thoảng nó nhảy lên, và nó không bao giờ giảm. Một chương trình tính nó, và bạn được phép đọc chương trình ấy và nhìn màn hình bao lâu tùy ý. Bạn có nói được rằng cuối cùng số trên màn hình sẽ ở gần số nào không?

Có một số như vậy, theo một định lý của giải tích: một dãy không giảm có một cận trên thì có giới hạn. Nhưng có thể phải sau một triệu năm mới có một lần nhảy lớn. Trong @fig:soar-opening, số trên màn hình đứng yên một thời gian, rồi nó lại nhảy.

::: figure fig:soar-opening {fig=f13-soar-opening width=0.9}
Các tổng của ví dụ trong @sec:soar-opening, theo từng giai đoạn. Số trên màn hình nhảy ở các giai đoạn 2, 3, 5 và 7, mỗi lần thêm phần của một chương trình đã dừng. Đường nét đứt là giới hạn $\frac{45}{64}$. Ở giai đoạn 4, không có gì cho thấy rằng sẽ còn hai lần nhảy nữa.
:::

Ta sẽ dựng một màn hình mà không chương trình nào tìm được giới hạn của số trên đó. Vậy định lý cho ta một số mà ta không thể tính được. Đây không phải là một lỗi của định lý. Điều này cho ta biết rằng chứng minh dùng một tập hợp số mà không chương trình nào quyết định được, và ta có thể hỏi đó là tập nào.

Các lý thuyết của hai chương trước chỉ nói về các số. Bây giờ chúng nói về các số và về các tập hợp số, và một số thực là một tập như vậy. Lý thuyết yếu nhất chỉ đòi hỏi những tập mà một chương trình tính được từ các tập cho trước. Các lý thuyết mạnh hơn đòi hỏi nhiều tập hơn, và chứng minh được nhiều định lý hơn. Khi đó ta có thể đặt một loại câu hỏi mới. Hãy lấy một định lý của giải tích. Một lý thuyết *phải* có những tập nào để chứng minh được định lý ấy? Với nhiều định lý, câu trả lời là chính xác: trên lý thuyết yếu nhất, định lý và tiên đề về các tập hợp suy ra lẫn nhau. Việc tìm những câu trả lời như vậy được gọi là toán học đảo ngược, vì nó đi từ định lý trở về tiên đề.

@sec:soar-opening dựng dãy không có giới hạn tính được. @sec:soar-language đưa ra ngôn ngữ và lý thuyết nền $\mathsf{RCA}_0$, và @sec:soar-omega-models mô tả các mô hình của lý thuyết này với các số chuẩn. @sec:soar-aca nói về tiên đề mà định lý về giới hạn cần đến. @sec:soar-wkl có một tiên đề yếu hơn, về các cây 0-1, và @sec:soar-low-basis chứng minh rằng tiên đề ấy yếu hơn. @sec:soar-conservation hỏi các tập mới cho ta biết điều gì về các số. @sec:soar-five xem xét cả năm hệ, và trong @sec:soar-computing, một chương trình tính các giai đoạn đầu tiên.

## Mục tiêu

Sau chương này bạn có thể:

- chỉ ra rằng một dãy phân số tính được, không giảm có thể có một giới hạn không tính được;
- nói một lý thuyết về số và tập hợp phải chứa những tập nào, và kiểm tra xem một họ tập hợp có phải là một mô hình hay không;
- chứng minh rằng một định lý tương đương với một tiên đề về các tập hợp, theo cả hai chiều;
- tìm trong một cây 0-1 một đường đi mà từ đường đi ấy không tính được bài toán dừng;
- chỉ ra rằng một lý thuyết có các tập hợp không chứng minh thêm câu mới nào về các số;
- kể tên năm hệ, một định lý tương đương với mỗi hệ, và nói điều gì được chứng minh ở đây, điều gì chỉ được phát biểu.

## Kiến thức cần có

Từ F5 bạn cần bài toán dừng (@thm:halt-halting), các chương trình có lời sấm và bước nhảy (@def:ahier-turing-reducible, @def:ahier-jump, @thm:ahier-jump). Từ F2 bạn cần định lý đầy đủ, các mô hình của số học có số không chuẩn, và bổ đề König (@thm:psc-konig). Từ Chương 8 bạn cần $\mathsf{I}\Sigma_1$ và những gì lý thuyết này chứng minh (@sec:frag-isigma-one).

@sec:soar-conservation còn dùng số thứ tự của $\mathsf{PA}$ trong Chương 4, và @sec:soar-five dùng @thm:frag-parsons. Nếu bạn không biết Chương 4, bạn có thể bỏ qua @cor:soar-aca-ordinal.

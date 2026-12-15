---
title: Ghi chú
source: content/P1-probability/02-conditional-probability/notes.md
source_hash: "ffe0d6ea"
translator: agent
reviewed_by: ""
---

## Lịch sử

Công thức mang tên Thomas Bayes xuất hiện trong một tiểu luận của ông, được người bạn Richard Price công bố năm 1763, sau khi ông mất [@bayes1763]. Bayes hỏi làm thế nào để biết được khả năng chưa biết của một biến cố từ số lần nó đã xảy ra, một câu hỏi về xác suất của một nguyên nhân khi biết các kết quả của nó. Pierre-Simon Laplace tìm lại công thức này trong một công trình năm 1774 và dùng nó rộng rãi [@laplace1986]; dạng hiện đại với một phân hoạch chỉ cách công trình của ông một bước ngắn.

Định nghĩa xác suất có điều kiện như một thương, và định nghĩa tính độc lập như một quy tắc tích, là một phần của hệ tiên đề mà Kolmogorov viết năm 1933 [@kolmogorov1933]. Trước ông, tính độc lập là một tính chất của phép thử: hai lần tung độc lập vì đồng xu không có trí nhớ. Kolmogorov biến nó thành một tính chất của độ đo xác suất, một đẳng thức mà ta có thể kiểm tra.

Émile Borel nghiên cứu các dãy vô hạn phép thử độc lập năm 1909 [@borel1909]. Ông muốn biết mỗi chữ số xuất hiện thường xuyên đến đâu trong khai triển thập phân của một số ngẫu nhiên, và trên đường đi ông đã chứng minh một dạng của bổ đề thứ nhất. Năm 1917, Francesco Paolo Cantelli chứng minh rằng bổ đề thứ nhất không cần tính độc lập [@cantelli1917]. Bổ đề thứ hai, cần tính độc lập, bắt nguồn từ bài báo của Borel.

Bài toán ba cánh cửa được Steve Selvin nêu ra trong một bức thư năm 1975 [@selvin1975]. Bài toán hai đứa trẻ cũ hơn, và đã xuất hiện trong các chuyên mục toán học đại chúng vào thập niên 1950. William Thompson và Edward Schumann đặt tên cho ngụy biện của công tố viên năm 1987, sau các thí nghiệm cho thấy người ta mắc lỗi này thường xuyên đến mức nào [@thompson1987]. Dennis Lindley giải bài toán thư ký của @exr:cp-secretary năm 1961 [@lindley1961]; năm 1989, Thomas Ferguson kể lại lịch sử rối rắm của bài toán này [@ferguson1989].

## Đi tiếp đến đâu

Chương 3 định nghĩa tính độc lập cho các biến ngẫu nhiên thông qua các biến cố mà chúng xác định, và Chương 7 dùng nó cho các phân phối đồng thời. Chương 8 lấy điều kiện theo một biến ngẫu nhiên thay vì một biến cố, kể cả các biến cố có xác suất $0$ như trong @ex:cp-zero-condition. Chương 10 dùng bổ đề thứ nhất để chứng minh luật mạnh số lớn cho việc tung đồng xu. Chương 12 xây dựng xích Markov, trong đó bước tiếp theo phụ thuộc vào trạng thái hiện tại nhưng không phụ thuộc vào quá khứ. Bổ đề thứ hai là trường hợp đầu tiên của các luật 0-1 trong P3: với các biến cố độc lập, một số biến cố về tương lai xa có xác suất $0$ hoặc $1$.

## Sách khác

[@grimmett2020, Chapter 1] trình bày nội dung chương này ở cùng trình độ, với khung lý thuyết độ đo được phát biểu từ sớm. [@feller1968, Chapter V] có nhiều ví dụ về xác suất có điều kiện và một cách trình bày kinh điển về công thức Bayes. [@blitzstein2019, Chapter 2] là một trình bày thân thiện với nhiều câu đố, trong đó có bài toán ba cánh cửa với mọi biến thể của nó, và [@grinstead1997, Chapter 4] bổ sung các mô phỏng và lịch sử.

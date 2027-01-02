---
title: Ghi chú
source: content/C24-control-theory/03-observability/notes.md
source_hash: "1b6ced92"
translator: agent
reviewed_by: ""
---

## Lịch sử

Tính quan sát được, tính đối ngẫu của nó với tính điều khiển được và ý tưởng về một thể hiện chính tắc đều xuất hiện vào đầu những năm 1960. Phần ghi chú của Sontag ở Mục 6.9 [@sontag1998] nói như vậy, và trong số các công trình sớm, phần ghi chú đó nêu tên bài báo năm 1960 của Kalman về điều khiển tối ưu [@kalman1960b]. Cũng theo phần ghi chú đó, bài báo đầu tiên của Kalman về lọc [@kalman1960] đã nhắc tới một tính đối ngẫu. Tính đối ngẫu này nối bài toán phản hồi tuyến tính bậc hai với việc ước lượng trạng thái. Chương 7 trở lại bộ lọc đó.

Bài báo năm 1963 của Kalman về việc mô tả các hệ tuyến tính [@kalman1963] có một phần tóm tắt. Phần tóm tắt đó phát biểu rằng các đầu vào và đầu ra chỉ xác định phần hoàn toàn điều khiển được và hoàn toàn quan sát được. @thm:obsv-four-parts và @prop:obsv-external làm cho điều này chính xác. Cũng phần tóm tắt đó báo trước các phương pháp tìm các thể hiện bất khả quy của một ma trận các đáp ứng xung. Nó cũng báo trước một thủ tục tìm số biến trạng thái nhỏ nhất của một ma trận các hàm truyền. @thm:obsv-minimal là một kết quả loại này.

Cách xây dựng của @thm:obsv-ho-kalman mang tên Ho và Kalman, theo bài báo năm 1966 của họ [@hokalman1966]. Tiêu đề của bài báo nói về việc xây dựng hiệu quả các mô hình tuyến tính có trạng thái từ các hàm của đầu vào và đầu ra.

Theo phần ghi chú của Sontag ở Mục 6.9, người ta gọi điều kiện về trị riêng cho việc lấy mẫu là định lý lấy mẫu, hay định lý Shannon. Nó là một nền tảng của xử lý tín hiệu số. Cũng phần ghi chú đó cảnh báo về @sec:obsv-hankel: một thay đổi nhỏ của các tham số Markov thường cho một dãy mà không hệ nào là thể hiện của nó. Phần ghi chú đó cũng nói rằng các thủ tục tìm thể hiện của cuốn sách ấy, ở dạng đã phát biểu, không ổn định về mặt số, và các dạng cải biên của chúng thì ổn định.

## Đi tiếp đến đâu

Chương 4 xây dựng một bộ quan sát, tức là một hệ có trạng thái bám theo trạng thái của đối tượng điều khiển, và bộ quan sát đó tồn tại khi và chỉ khi cặp $(C, A)$ phát hiện được. Sau đó Chương 4 kết hợp nó với một phản hồi trạng thái. Chương 6 dùng tính phát hiện được để chỉ ra rằng phản hồi tối ưu của bộ điều chỉnh là ổn định. Chương 8 làm việc với các thể hiện ổn định hóa được và phát hiện được, và với các thể hiện cực tiểu của các ma trận hữu tỉ. Chương 12 chứng minh bất đẳng thức quan sát (@eq:obsv-inequality) cho một sợi dây, trong một không gian vô hạn chiều, và suy ra từ đó tính điều khiển được chính xác.

## Sách khác

Chương 6 của sách của Sontag [@sontag1998], với tiêu đề “Đầu ra”, xét tính quan sát được, cả cho các hệ phi tuyến bằng tuyến tính hóa, và lý thuyết thể hiện, với các thể hiện bộ phận và các thể hiện trừu tượng. Chương 3 của sách của Trentelman, Stoorvogel và Hautus [@trentelmanstoorvogelhautus2001], “Các hệ có đầu vào và đầu ra”, xét các câu hỏi này bằng các không gian con. Chương 5 của sách đó, “Các không gian con bất biến có điều kiện”, tiếp tục với các không gian con đến từ một đầu ra. Sách của Hespanha [@hespanha2018] có các chương “Tính quan sát được” và “Các thể hiện cực tiểu”, bằng ngôn ngữ của trạng thái.

Trong Mathlib [@mathlib2026], `Matrix.rank_transpose` nói rằng một ma trận và chuyển vị của nó có cùng hạng, tức là bước đi từ $\mathcal{C}(A, B)$ tới $\mathcal{O}(B^{\mathsf T}, A^{\mathsf T})$ trong @thm:obsv-duality. `Matrix.aeval_self_charpoly` là định lý Cayley-Hamilton, định lý biến điều kiện cho mọi lũy thừa $A^k$ thành điều kiện chỉ cho $k < n$ trong @thm:obsv-kalman.

---
title: Ghi chú
source: content/D3-graph-theory/04-hamiltonicity/notes.md
source_hash: "bb988aff"
translator: agent
reviewed_by: ""
---

## Lịch sử

W. R. Hamilton phát minh trò chơi icosian năm 1857, và T. P. Kirkman nghiên cứu các chu trình qua mọi đỉnh của các khối đa diện vào khoảng cùng thời gian. A. S. Herschel mô tả đồ thị của @fig:ham-opening năm 1862. G. A. Dirac chứng minh điều kiện bậc của mình năm 1952 [@dirac1952], và O. Ore làm yếu nó thành điều kiện trên các cặp đỉnh không kề nhau năm 1960 [@ore1960]. L. Pósa tìm ra một điều kiện trên dãy bậc năm 1962 [@posa1962], và V. Chvátal tìm ra điều kiện tốt nhất thuộc loại này năm 1972 [@chvatal1972b]. J. A. Bondy và V. Chvátal đưa ra bao đóng năm 1976 và chỉ ra rằng nó thống nhất các điều kiện này [@bondy1976]. Chvátal và P. Erdős công bố định lý của họ về độ liên thông và tính độc lập năm 1972, trong một bài báo dài ba trang [@chvatal1972].

Chvátal đưa ra độ bền năm 1973 và phát biểu giả thuyết của mình trong cùng bài báo đó [@chvatal1973]. D. Bauer, H. J. Broersma và H. J. Veldman tìm ra các đồ thị có độ bền gần $9/4$ mà không có chu trình Hamilton năm 2000 [@bauer2000]. W. T. Tutte bác bỏ giả thuyết Tait năm 1946 [@tutte1946], và E. Grinberg tìm ra công thức của mình năm 1968 [@grinberg1968]. R. Bellman và, một cách độc lập, M. Held và R. M. Karp đưa ra quy hoạch động trên các tập con năm 1962 [@bellman1962; @held1962]. Karp đưa bài toán chu trình Hamilton vào danh sách các bài toán NP-đầy đủ của mình năm 1972 [@karp1972]. Pósa đưa ra các phép quay cho đồ thị ngẫu nhiên năm 1976 [@posa1976].

## Đi tiếp từ đây

Chương 5 chuyển sang tô màu, và Chương 9 chứng minh rằng mọi giải đấu liên thông mạnh đều có một chu trình Hamilton. D12 Thuật toán và D14 Độ phức tạp tính toán chứng minh rằng bài toán chu trình Hamilton là NP-đầy đủ. C7 Tối ưu tổ hợp trình bày bài toán người bán hàng, dạng có trọng số của câu hỏi này. Các đồ thị ngẫu nhiên trở thành đồ thị Hamilton đúng lúc bậc nhỏ nhất của chúng đạt tới 2, một kết quả phát triển từ các phép quay của Pósa. Giả thuyết của Chvátal về độ bền vẫn còn mở.

## Sách khác

[@bondy2008, Chapter 18] trình bày sâu bao đóng, định lý Chvátal-Erdős và độ bền. [@west2001, Section 7.2] đưa ra các điều kiện của Ore và Chvátal với nhiều bài tập. [@diestel2017, Chapter 10] chứng minh định lý Chvátal-Erdős và điều kiện bậc của Chvátal ở dạng ngắn gọn.

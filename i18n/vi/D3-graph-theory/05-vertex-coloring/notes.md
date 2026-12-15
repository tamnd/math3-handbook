---
title: Ghi chú
source: content/D3-graph-theory/05-vertex-coloring/notes.md
source_hash: "95df9521"
translator: agent
reviewed_by: ""
---

## Lịch sử

R. L. Brooks chứng minh định lý của mình năm 1941 [@brooks1941], và L. Lovász đưa ra chứng minh ngắn của Mục 5.2 năm 1975 [@lovasz1975]. G. Szekeres và H. S. Wilf chứng minh cận theo bậc nhỏ nhất của các đồ thị con năm 1968 [@szekeres1968]. A. A. Zykov dựng các đồ thị không có tam giác với sắc số bất kỳ năm 1949 [@zykov1949], và J. Mycielski đưa ra phép dựng đơn giản hơn của mình năm 1955 [@mycielski1955]. P. Erdős chứng minh sự tồn tại của các đồ thị có chu vi vòng lớn và sắc số lớn năm 1959 [@erdos1959].

G. A. Dirac đưa ra các đồ thị tới hạn năm 1952 [@dirac1952b]. T. Gallai nghiên cứu các đỉnh bậc thấp của chúng năm 1963 [@gallai1963], và G. Hajós đưa ra phép dựng của mình năm 1961 [@hajos1961]. G. D. Birkhoff đưa ra đa thức sắc độ năm 1912 [@birkhoff1912], với bài toán bốn màu trong đầu. K. Appel và W. Haken chứng minh định lý bốn màu bằng máy tính năm 1977 [@appel1977]. R. Stanley tìm ra ý nghĩa của giá trị tại $-1$ năm 1973 [@stanley1973].

C. Berge đưa ra các đồ thị hoàn hảo và phát biểu hai giả thuyết của mình năm 1961 [@berge1961]. Lovász chứng minh giả thuyết thứ nhất năm 1972 [@lovasz1972b]. Giả thuyết thứ hai, định lý đồ thị hoàn hảo mạnh, được M. Chudnovsky, N. Robertson, P. Seymour và R. Thomas chứng minh năm 2006 [@chudnovsky2006]. Dirac chứng minh bổ đề của mình về các đỉnh đơn hình năm 1961 [@dirac1961], và D. J. Rose, R. E. Tarjan và G. S. Lueker đưa ra phép tìm kiếm theo chiều rộng theo thứ tự từ điển năm 1976 [@rose1976].

## Đi tiếp từ đây

Chương 6 tô màu các cạnh, Chương 7 cho mỗi đỉnh một danh sách màu riêng, và Chương 8 liên hệ các cách tô màu với các số cực trị. Chương 10 chặn $\chi(G)$ bằng các giá trị riêng của ma trận kề, và Chương 12 trở lại với định lý bốn màu và với tô màu trên các mặt. D4 Phương pháp xác suất phát triển đồ thị ngẫu nhiên $\mathcal{G}(n, p)$ vượt xa Mục 5.4. D10 Lý thuyết đồ thị cấu trúc trình bày các đồ thị hoàn hảo và định lý đồ thị hoàn hảo mạnh. Đa thức sắc độ là một trường hợp đặc biệt của đa thức Tutte của một matroid, mà D13 nghiên cứu.

## Sách khác

[@west2001, Sections 5.1 to 5.3 and 8.1] trình bày chương này với nhiều bài tập, kể cả đồ thị dây cung và đồ thị hoàn hảo. [@diestel2017, Sections 5.2 and 5.5] chứng minh định lý Brooks và định lý đồ thị hoàn hảo ở dạng ngắn gọn. [@bondy2008, Chapters 14 and 15] trình bày các đồ thị tới hạn, phép dựng Hajós và đa thức sắc độ. [@alon2016, Chapter 3] đưa định lý Erdős về chu vi vòng làm ví dụ đầu tiên của phương pháp xóa.

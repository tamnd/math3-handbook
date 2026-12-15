---
title: Ghi chú
source: content/F1-proofs/04-sets/notes.md
source_hash: "ad868b1c"
translator: agent
reviewed_by: ""
---

## Lịch sử

Georg Cantor xây dựng lý thuyết tập hợp trong khoảng từ năm 1874 đến năm 1897. Ông đến với nó từ một câu hỏi về sự hội tụ của chuỗi lượng giác, câu hỏi đã dẫn ông tới việc nghiên cứu các tập hợp điểm trên đường thẳng và so sánh các tập hợp vô hạn. Bản trình bày cuối cùng của ông về lý thuyết này mở đầu bằng một mô tả về tập hợp: sự gom lại thành một tổng thể những đối tượng xác định và phân biệt của trực giác hay của tư duy chúng ta [@cantor1895]. @def:set của chúng ta gần với mô tả đó. Chương 10 kể lại cách Cantor so sánh các tập hợp vô hạn.

Các luật ở @sec:set-algebra có trước lý thuyết tập hợp. George Boole viết ra các luật của “và”, “hoặc” và “không” vào năm 1847 và năm 1854, dưới dạng một đại số của các lớp, và Augustus De Morgan phát biểu các luật mang tên ông trong cùng những năm đó. Năm 1880, John Venn vẽ các lớp của một đại số như vậy thành những đường cong đóng chồng lên nhau [@venn1880]. Ông cũng chỉ ra cách vẽ bốn lớp trở lên bằng những đường cong không phải là đường tròn.

Gottlob Frege xây dựng số học trên logic trong bộ sách “Các luật cơ bản của số học”, tập đầu tiên ra đời năm 1893. Hệ thống của ông cho phép mọi tính chất đều có một tập hợp. Tháng 6 năm 1902, khi tập thứ hai đang được in, Bertrand Russell viết thư cho ông, nêu mâu thuẫn của @thm:russell. Chỉ trong vài ngày, Frege trả lời rằng lá thư đã làm lung lay nền móng mà ông định xây số học trên đó. Cả hai lá thư đều được dịch trong tuyển tập tư liệu của van Heijenoort [@vanheijenoort1967, pages 124 to 128]. Ernst Zermelo đã tự mình tìm ra cùng mâu thuẫn đó, sớm hơn Russell một chút. Năm 1908, ông đưa ra danh sách tiên đề đầu tiên cho tập hợp, trong đó có tiên đề tách của @sec:russell-paradox [@zermelo1908]. Các tiên đề mà phần lớn các nhà toán học dùng ngày nay, hệ tiên đề Zermelo-Fraenkel, mở rộng danh sách của ông.

Cũng trong năm 1908, Russell công bố lý thuyết kiểu của mình, câu trả lời còn lại ở @sec:russell-paradox. Qua công trình của Alonzo Church năm 1940 và của nhiều tác giả về sau, nó dẫn tới các lý thuyết kiểu của những trợ lý chứng minh hiện đại như Lean.

## Đi tiếp từ đây

Mọi chương sau của tập sách này đều dùng tập hợp. Chương 5 định nghĩa một hàm từ $A$ vào $B$ là một tập con của $A \times B$ có đúng một cặp cho mỗi phần tử của $A$. Chương 6 định nghĩa một quan hệ là một tập con bất kỳ của $A \times B$, và một quan hệ tương đương chia một tập hợp thành các lớp rời nhau có hợp là cả tập hợp đó. Chương 7 chứng minh @prop:sets-power-set-size bằng quy nạp. Chương 10 so sánh kích thước của các tập hợp vô hạn và chứng minh định lý Cantor, rằng $\mathcal{P}(A)$ lớn hơn $A$, bằng đường chéo của @fig:russell-table. Trong tập sách về đại số tuyến tính, một không gian con là một tập con đóng đối với tổng và bội, và tập nghiệm của một hệ phương trình tuyến tính là một giao của các siêu phẳng. Trong giải tích, các tập mở và các tập đóng của đường thẳng được dựng từ các khoảng, với hợp và giao của các họ như ở @sec:indexed-families. Xác suất xem các biến cố là các tập con của một tập các kết quả, và các luật của chương này trở thành các quy tắc cho “hoặc”, “và” và “không” của các biến cố. Các tiên đề của Zermelo và lý thuyết kiểu sẽ trở lại trong tập sách về logic và nền tảng.

## Sách khác

[@halmos1960] là một giáo trình ngắn và dễ đọc về tập hợp, xuất phát từ các tiên đề của Zermelo, và các chương đầu của nó trình bày nội dung của chương này sâu hơn. [@velleman2019, Chapter 1] nối các phép toán trên tập hợp với logic của các phép nối theo cùng cách như @sec:set-algebra. [@hammack2018, Chapters 1 and 8] cho nhiều ví dụ về tập hợp và nhiều chứng minh bằng cách đuổi theo phần tử, và sách được đọc miễn phí.

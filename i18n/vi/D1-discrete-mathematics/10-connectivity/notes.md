---
title: Ghi chú
source: content/D1-discrete-mathematics/10-connectivity/notes.md
source_hash: "dd3e341a"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1736, Euler phát biểu rằng một đa đồ thị liên thông có nhiều nhất hai đỉnh bậc lẻ thì có một đường đi không lặp cạnh đi qua mọi cạnh, nhưng ông không chứng minh điều đó [@euler1741]. Hierholzer đưa ra chứng minh bằng cách ghép các đường đi khép kín. Ông qua đời năm 1871, và đồng nghiệp của ông là Wiener viết bài báo năm 1873 dựa trên những gì ông nhớ được từ một buổi nói chuyện [@hierholzer1873].

Hamilton tìm ra phép tính icosian đứng sau trò chơi của ông năm 1856 và giới thiệu trò chơi Icosian năm 1857. Kirkman đã hỏi về các chu trình như vậy trên mọi khối đa diện vào năm 1855, sớm hơn công trình đầu tiên của Hamilton một năm [@kirkman1856]. Dirac chứng minh điều kiện về bậc của ông năm 1952 [@dirac1952], và Ore thay nó bằng một điều kiện trên các cặp đỉnh năm 1960 [@ore1960]. Bondy và Chvátal tìm ra bao đóng năm 1976 [@bondy1976], và nhiều điều kiện cũ hơn suy ra được từ nó. Karp đưa bài toán chu trình Hamilton vào danh sách các bài toán NP-đầy đủ đầu tiên của ông năm 1972.

Tìm kiếm theo chiều rộng xuất hiện trong công trình của Moore về mê cung, trình bày trong một buổi nói chuyện năm 1957 và in năm 1959 [@moore1959], và trong công trình của Lee về việc đi dây năm 1961 [@lee1961]. Năm 1895, Tarry đưa ra một quy tắc đi qua mê cung, đi dọc theo mỗi hành lang đúng một lần theo mỗi chiều [@tarry1895], và tìm kiếm theo chiều sâu đi theo một trường hợp đặc biệt của quy tắc đó. Đầu những năm 1970, Hopcroft và Tarjan chỉ ra tìm kiếm theo chiều sâu có thể tìm ra được bao nhiêu thứ trong thời gian tuyến tính, trong đó có các cầu của @sec:depth-first-search [@tarjan1972].

## Đi tiếp từ đây

Chương 11 nghiên cứu cây, tức là các đồ thị liên thông không có chu trình; các cây tìm kiếm của chương này là những ví dụ. Chương 12 dùng các đường đi xen kẽ giữa hai loại cạnh để tìm các cặp ghép. Chương 13 tô màu đồ thị, và một đồ thị có một cách tô bằng hai màu khi và chỉ khi nó là hai phía. Trong A1, các lũy thừa của ma trận kề đếm các hành trình, và P1 cho một người đi bộ di chuyển ngẫu nhiên trên một đồ thị. Đường đi ngắn nhất trong đồ thị có trọng số, như trong thuật toán Dijkstra, thuộc về một tập sách sau về thuật toán, và lý thuyết về tính NP-đầy đủ cũng vậy.

## Sách khác

[@west2001, Sections 1.2 and 7.2] trình bày hành trình, tính liên thông, chu trình Euler và chu trình Hamilton, với nhiều bài tập. [@bondy2008, Chapters 3, 6 and 18] bàn sâu về cùng các chủ đề đó, kể cả bao đóng. [@diestel2017, Chapters 1 and 10] ngắn gọn và cô đọng. [@lovasz2003, Chapter 7] là một điểm khởi đầu nhẹ nhàng hơn.

---
title: Ghi chú
source: content/D1-discrete-mathematics/09-graphs/notes.md
source_hash: "86b2ac6b"
translator: agent
reviewed_by: ""
---

## Lịch sử

Lý thuyết đồ thị bắt đầu từ bài báo của Euler về các cây cầu ở Königsberg, được ông trình bày năm 1736 và in năm 1741 [@euler1741]. Euler không vẽ đồ thị. Ông đặt tên các vùng đất bằng chữ cái và viết mỗi cuộc dạo thành một từ. [@biggs1986] in lại bài báo này bằng tiếng Anh cùng nhiều văn bản ban đầu khác, và đó là chỗ tốt nhất để đọc lịch sử hai trăm năm đầu tiên của ngành.

Từ “graph” (đồ thị) đến từ hóa học. Năm 1878, Sylvester so sánh các công thức của các nhà hóa học, vốn vẽ nguyên tử bằng chữ cái và liên kết bằng đường thẳng, với các bất biến của đại số, và ông gọi một hình vẽ như thế là một graph [@sylvester1878]. Đồ thị Petersen xuất hiện trong một bài báo của Kempe năm 1886. Năm 1898, Petersen dùng nó làm ví dụ về một đồ thị bậc ba mà tập cạnh không phân hoạch được thành ba cặp ghép hoàn hảo, điều mà Chương 12 sẽ giải thích. Cuốn sách đầu tiên về đồ thị do Kőnig viết năm 1936.

Phép thử của @thm:graph-havel-hakimi được tìm ra hai lần: bởi Havel năm 1955 [@havel1955] và bởi Hakimi năm 1962 [@hakimi1962]. Erdős và Gallai đưa ra các bất đẳng thức của @exr:graph-erdos-gallai năm 1960. Định lý của họ có nhiều chứng minh ngắn. Lời giải của bài tập theo chứng minh của Choudum năm 1986 [@choudum1986].

Bài toán đẳng cấu đồ thị là một trong số ít bài toán tự nhiên thuộc lớp NP mà chưa biết có thuộc P hay không và cũng chưa biết có NP-đầy đủ hay không. Thuật toán của Babai năm 2016 [@babai2016] chạy trong thời gian tựa đa thức.

## Đi tiếp từ đây

Chương 10 nghiên cứu các hành trình, đường đi và đồ thị liên thông, và chứng minh định lý Euler cho bài toán các cây cầu. Chương 11 nghiên cứu cây, những đồ thị liên thông có ít cạnh nhất, và dùng kiểu đồ thị của @alg:graph-type để tìm các mạng lưới rẻ. Chương 12 nghiên cứu các cặp ghép trong đồ thị hai phía, tức là bài toán công việc của @sec:graphs-as-models. Chương 13 tô màu các đỉnh của một đồ thị, như trong bài toán các kỳ thi, và vẽ đồ thị trên mặt phẳng. Chương 14 chứng minh rằng mọi đồ thị trên 6 đỉnh đều có một tam giác trong nó hoặc trong đồ thị bù của nó, và còn nhiều hơn thế. A1 dùng ma trận kề để đếm các hành trình, và P1 cho một người đi bộ di chuyển ngẫu nhiên trên một đồ thị. D3 Lý thuyết đồ thị đưa tất cả các chủ đề này đi xa hơn.

## Sách khác

[@west2001, Chapter 1] trình bày nội dung của chương này với nhiều bài tập hơn, trong đó có nhiều bài khó hơn. [@bondy2008, Chapter 1] và [@diestel2017, Chapter 1] là sách cho bậc sau đại học; chương đầu của Diestel ngắn và cô đọng. [@lovasz2003, Chapter 7] là một khởi đầu nhẹ nhàng hơn với các câu đố. [@levin2019, Chapter 4] miễn phí trên mạng và trình bày đồ thị trong khuôn khổ toán rời rạc, như tập sách này.

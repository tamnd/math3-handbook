---
title: Ghi chú
source: content/D1-discrete-mathematics/11-trees/notes.md
source_hash: "a7ba0902"
translator: agent
reviewed_by: ""
---

## Lịch sử

Kirchhoff đã đếm các cây khung của một mạng điện bằng một định thức vào năm 1847 [@kirchhoff1847], trước khi từ “cây” được dùng theo nghĩa này. Cayley đặt tên cho cây vào năm 1857, khi ông đếm chúng trong một nghiên cứu về các toán tử vi phân, và về sau ông dùng chúng để đếm các phân tử hóa học. Năm 1889 ông phát biểu rằng có $n^{n-2}$ cây trên $n$ đỉnh có nhãn [@cayley1889]. Borchardt đã tìm ra số này vào năm 1860 bằng định thức [@borchardt1860], và Cayley có dẫn bài báo của ông. Chứng minh bằng mã là của Prüfer năm 1918 [@pruefer1918].

Thuật toán đầu tiên cho cây khung nhỏ nhất là của Borůvka năm 1926, khi ông lập kế hoạch cho một mạng điện ở miền nam Moravia [@boruvka1926]. Jarník mô tả thuật toán cho một cây lớn dần vào năm 1930, trong một bài báo được viết dưới dạng một lá thư gửi Borůvka [@jarnik1930]. Kruskal đưa ra thuật toán của mình năm 1956 [@kruskal1956], và Prim tìm lại thuật toán của Jarník năm 1957, cho các mạng điện thoại [@prim1957]. Galler và Fischer mô tả rừng của union-find năm 1964 [@galler1964]. Tarjan chứng minh năm 1975 rằng hợp theo cỡ cùng với nén đường đi mất thời gian tỉ lệ với $m \, \alpha(n)$ cho $m$ phép toán trên $n$ phần tử [@tarjan1975]. Schrijver kể lại lịch sử ban đầu của cây khung nhỏ nhất với các trích dẫn từ nguồn gốc [@schrijver2005].

## Đi tiếp từ đây

Chương 12 tìm các cặp ghép bằng những đường đi luân phiên giữa hai loại cạnh, và phép tìm kiếm của nó cho các cây lớn dần. Chương 13 tô màu đồ thị, và một cây chỉ cần hai màu. Các cây có gốc của chương này là các cây tìm kiếm nhị phân và các đống của một tập sau về thuật toán, nơi cây khung nhỏ nhất cũng trở lại cùng với đường đi ngắn nhất và luồng trên mạng. Định lý ma trận và cây thuộc về lý thuyết đồ thị đại số, ngành nghiên cứu đồ thị qua các giá trị riêng của ma trận của chúng. Cây ngẫu nhiên và số cây khi không phân biệt các cây đẳng cấu là các chủ đề của tổ hợp giải tích.

## Sách khác

[@west2001, Sections 2.1 to 2.3] trình bày các cách mô tả cây, mã Prüfer, định lý ma trận và cây và các thuật toán Kruskal và Prim, với nhiều bài tập. [@bondy2008, Chapter 4] trình bày cây và cây khung một cách cẩn thận. [@diestel2017, Section 1.5] ngắn và cô đọng. [@lovasz2003, Chapters 8 and 9] đếm cây theo nhiều cách và bàn về các thuật toán tham lam.

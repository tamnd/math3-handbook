---
title: "Ghi chú"
source: content/D12-algorithms/07-greedy/notes.md
source_hash: "cd116c7a"
translator: agent
reviewed_by: ""
---

## Lịch sử

O. Borůvka tìm ra thuật toán đầu tiên cho cây khung nhỏ nhất năm 1926, cho một mạng điện ở Moravia [@boruvka1926]. V. Jarník đưa ra phương pháp phát triển một cây năm 1930 [@jarnik1930], và J. B. Kruskal và R. C. Prim tìm lại các thuật toán của họ năm 1956 và 1957 [@kruskal1956; @prim1957]. R. L. Graham và P. Hell kể lại lịch sử này [@graham1985]. H. Whitney định nghĩa matroid năm 1935, từ tính độc lập của các vectơ và các rừng của đồ thị [@whitney1935]. R. Rado chứng minh năm 1957 rằng việc chọn theo trọng số giảm dần là tối ưu trong một matroid [@rado1957]. D. Gale chứng minh dạng mạnh hơn của @exr:grd-gale-paper năm 1968 [@gale1968], và J. Edmonds chứng minh chiều ngược lại và mô tả của đa diện năm 1971 [@edmonds1971].

C. E. Shannon sáng lập lý thuyết thông tin năm 1948 và chứng minh các cận bằng entropy [@shannon1948]. L. G. Kraft chứng minh bất đẳng thức của mình trong một luận văn thạc sĩ năm 1949 [@kraft1949]. D. A. Huffman tìm ra các mã tối ưu khi là sinh viên tại MIT và công bố chúng năm 1952 [@huffman1952]. J. R. Jackson chứng minh năm 1955 rằng hạn chót sớm nhất trước làm cực tiểu độ trễ lớn nhất [@jackson1955], và W. E. Smith đưa ra quy tắc tỉ số năm 1956 [@smith1956]. V. Chvátal chứng minh cận $H_n$ cho phủ tập tham lam có trọng số năm 1979 [@chvatal1979]. J. Kleinberg và É. Tardos đặt tên cho hai phương pháp chứng minh là “tham lam luôn dẫn trước” và “lập luận trao đổi” [@kleinberg2006]. D. R. Karger, P. N. Klein và R. E. Tarjan tìm ra thuật toán ngẫu nhiên chạy trong thời gian kỳ vọng tuyến tính năm 1995 [@karger1995].

## Đi tiếp từ đây

Chương 8 giải bài toán đồng xu và bài toán cái túi 0-1 bằng quy hoạch động. Chương 9 thêm từng đường đi một vào một luồng, nhưng hoàn tác các lựa chọn trước đó dọc theo các cạnh ngược. Chương 11 chứng minh rằng phủ tập và bài toán cái túi 0-1 là NP-khó. D13 xử lý sâu các matroid. C7 Tối ưu tổ hợp và D25 nghiên cứu thuật toán tham lam như một phép xấp xỉ, cho phủ tập và cho các hàm submodular.

## Sách khác

J. Kleinberg và É. Tardos [@kleinberg2006, Chapter 4] trình bày lập lịch khoảng, độ trễ, mã Huffman và cây khung nhỏ nhất bằng hai phương pháp chứng minh của chương này. T. H. Cormen, C. E. Leiserson, R. L. Rivest và C. Stein [@cormen2022, Chapters 15 and 21] trình bày các thuật toán tham lam, mã Huffman và cây khung nhỏ nhất. J. Oxley [@oxley2011] là sách chuẩn về matroid, và A. Schrijver [@schrijver2005] kể lại lịch sử của thuật toán tham lam cho cây khung và các bài toán khác.

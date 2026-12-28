---
title: "Ghi chú"
source: content/F13-proof-theory/11-predicativity/notes.md
source_hash: "2b450b09"
translator: agent
reviewed_by: ""
---

## Lịch sử

O. Veblen đưa ra các hàm của ông năm 1908 [@veblen1908]. Từ “có tính vị từ” đến từ cuộc thảo luận giữa B. Russell và H. Poincaré sau năm 1905. H. Weyl xây dựng một phần của giải tích trên cơ sở này năm 1918 [@weyl1918a]. Năm 1958, G. Kreisel đề nghị chỉ dùng một hệ phân tầng ở những tầng mà ta đã biện minh từ trước. S. Feferman năm 1964 [@feferman1964] và K. Schütte năm 1965 [@schutte1965] công bố giới hạn $\Gamma_0$, mỗi người một cách độc lập. Đối với những điều này, trừ điều đầu tiên, nguồn của ta là bài tổng quan của Feferman [@feferman2005].

@thm:pdic-girard-hirst là của J.-Y. Girard, trong cuốn sách năm 1987 của ông [@girard1987]. J. Hirst đưa ra một chứng minh trực tiếp [@hirst1994], và A. Marcone cùng A. Montalbán sửa đổi nó một chút [@marcone2011]. Chứng minh của ta là một biến thể của chứng minh của họ. Nó dùng một danh sách của tập giá trị thay cho dạng bước nhảy của họ. Bài khó nhất trong các bài tập của ta, @exr:pdic-epsilon-numbers, đi một con đường riêng đến các số thứ tự đạt tới được.

J. Kruskal chứng minh định lý của ông năm 1960 [@kruskal1960]. Chứng minh bằng một dãy xấu nhỏ nhất là của C. Nash-Williams [@nashwilliams1963]. H. Friedman thấy mối liên hệ với $\Gamma_0$. Một bài báo của S. Simpson có các kết quả này của Friedman [@simpson1985]. Hàm $h$ cần được xử lý cẩn thận. J. Gallier tìm ra rằng hai định nghĩa trước đó không đơn điệu. Ông nói điều này ở cuối Mục 8 và trong Mục 9 của bài báo của ông, và ông nói thêm rằng chính Simpson đã chỉ ra vấn đề ấy [@gallier1991]. Bảng của ta là định nghĩa mà ông đã sửa lại, và @sec:pdic-kruskal có một chứng minh đầy đủ.

*Những gì ta đã đọc.* Trong bài báo của Marcone và Montalbán, ta đã đọc các Mục từ 1 đến 4, trong bản trên arXiv. Ta cũng đã đọc nguyên bản bài báo của Gallier, bài tổng quan của Feferman và bản thảo của Weaver. Ta đã đọc các bài của Gallier và Feferman trong những bản ở trang của các tác giả. Có một bản đính chính năm 1997 cho bài báo của Gallier mà ta không mở được. Trong bài tổng quan của Rathjen và Sieg, ta đã đọc Mục 5.2 [@rathjensieg2024]. Ta không mở được các công trình năm 1964 của Feferman, của Schütte [@schutte1965; @schutte1977] và của Pohlers. Những gì ta nói về chúng dựa theo các bài tổng quan. Chỗ duy nhất mà ta trích dẫn trong chúng, Chương VIII trong cuốn sách của Schütte, được lấy từ bài tổng quan của Feferman. Với mọi công trình khác, ta chỉ kiểm tra dữ liệu thư mục. @thm:pdic-well-ordering-principles, @thm:pdic-gamma-lower và @thm:pdic-atr được phát biểu không kèm chứng minh.

## Các quy ước khác

Nhiều tác giả viết $\varphi \alpha \beta$ hoặc $\varphi(\alpha, \beta)$. Một số tác giả bắt đầu bằng các điểm bất động, nên $\varphi_0(\beta)$ của họ là $\varepsilon_{\beta}$ của ta. Trong một số sách, $\mathsf{RA}_{\alpha}$ có các tầng cho đến $\alpha$, và trong những sách khác là các tầng dưới $\alpha$. @def:pdic-reachable được đặt ra cho cuốn sách này. Nhiều tác giả cho các con của một nút một thứ tự mà phép nhúng phải giữ. Dạng này của định lý Kruskal mạnh hơn. Chứng minh của ta cũng cho dạng ấy, vì bổ đề Higman giữ thứ tự của các chữ cái.

## Đi tiếp từ đây

Chương 12 đi lên trên $\Gamma_0$, với những định nghĩa không có tính vị từ. Cuốn sách dự kiến F20 nói về toán học đảo ngược.

## Sách khác

W. Pohlers [@pohlers2009] và K. Schütte [@schutte1977] trình bày đầy đủ việc phân tích các hệ có tính vị từ. Bài báo của Gallier là một lối vào tốt đến các cây hữu hạn và $\Gamma_0$. Về độ mạnh chính xác của định lý Kruskal, hãy xem bài báo của M. Rathjen và A. Weiermann [@rathjenweiermann1993]. Ta chưa đọc hai cuốn sách và bài báo này.

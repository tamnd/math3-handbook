---
title: Ghi chú
source: content/S16-euclidean-geometry/03-parallels-and-angle-sum/notes.md
source_hash: "03fd7ef9"
translator: agent
reviewed_by: ""
---

## Lịch sử

Euclid viết bộ *Cơ sở* ở Alexandria vào khoảng năm 300 trước Công nguyên. Định đề thứ năm của ông nói: nếu một đường thẳng cắt hai đường thẳng và tạo ra các góc trong cùng phía có tổng nhỏ hơn hai góc vuông, thì hai đường thẳng đó, khi kéo dài vô hạn, sẽ cắt nhau ở phía đó [@heath1908]. Đây là @thm:pll-euclid-fifth. Euclid chứng minh 28 mệnh đề đầu tiên của Quyển I mà không dùng nó. Mệnh đề 16 là bất đẳng thức góc ngoài, @thm:pll-exterior-inequality, và Mệnh đề 27 và 28 là các dấu hiệu nhận biết hai đường thẳng song song của @sec:pll-alternate. Mệnh đề 29, mệnh đề đảo @thm:pll-parallel-alternate, là chỗ đầu tiên ông dùng định đề này. Mệnh đề 32 là tổng các góc. Thứ tự các định lý của chúng ta là thứ tự của Euclid.

Định đề này dài hơn và kém hiển nhiên hơn bốn định đề kia, và ngay từ đầu người đọc đã cố chứng minh nó từ bốn định đề đó. Vào thế kỷ thứ năm sau Công nguyên, Proclus viết một bài bình giải về Quyển I. Ông kể lại một cố gắng của Ptolemy, bác bỏ nó, và đưa ra một chứng minh của riêng mình [@heath1908]. Chứng minh của ông trước hết lập luận rằng một đường thẳng cắt một trong hai đường thẳng song song thì cũng cắt đường thẳng kia. Đó là khẳng định của @exr:pll-proclus, và nó là định đề này ở một dạng khác. Lập luận của ông cho khẳng định đó đã ngầm giả sử, mà không nói ra, rằng hai đường thẳng song song không bao giờ cách xa nhau. Nhiều chứng minh sau này thất bại theo cùng cách đó: mỗi chứng minh giả sử một khẳng định mạnh ngang với định đề. Dạng của Tiên đề 6 là của John Playfair, người đã dùng nó trong ấn bản sách Euclid của ông năm 1795 [@oconnor1999pl].

Năm 1733, linh mục người Ý Giovanni Girolamo Saccheri xuất bản một cuốn sách tên là “Euclid được gột sạch mọi khiếm khuyết” [@oconnor2009sa]. Ông nghiên cứu tứ giác của @exr:pll-saccheri. Hai góc bằng nhau của nó là góc vuông, góc tù hoặc góc nhọn. Saccheri chứng minh rằng trường hợp góc tù không thể xảy ra, và ông dành nhiều trang cho trường hợp góc nhọn, với hy vọng tìm ra một mâu thuẫn. Ông không tìm thấy mâu thuẫn thật sự nào, nhưng trên đường đi ông đã chứng minh nhiều định lý của một hình học mới. Adrien-Marie Legendre chứng minh rằng tổng các góc của một tam giác nhiều nhất là $180^\circ$ mà không cần định đề (@exr:pll-legendre). Ông đưa điều này và nhiều chứng minh của chính định đề vào các lần xuất bản cuốn sách giáo khoa của mình, lần đầu năm 1794, và mỗi chứng minh của định đề đều có một lỗ hổng [@oconnor1999le].

Khoảng năm 1817, Carl Friedrich Gauss đã tin chắc rằng một hình học với trường hợp góc nhọn không có mâu thuẫn, nhưng ông không công bố điều này [@oconnor1996ne]. Câu trả lời được in ra vào năm 1829 và 1832. Nikolai Lobachevsky ở Kazan công bố một hình học như vậy năm 1829 [@oconnor2000lo], và János Bolyai ở Hungary công bố nó vào năm 1831 và 1832, như một phụ lục trong một cuốn sách của cha ông [@oconnor2004bo]. Trong hình học của họ, qua một điểm không nằm trên một đường thẳng có nhiều đường thẳng song song, và tổng các góc của mọi tam giác nhỏ hơn $180^\circ$. Các nhà sử học không chắc rằng Gauss có định dùng tam giác đo đạc ở phần mở đầu như một phép thử Tiên đề 6 hay không, nhưng phép đo đó đã có thể là một phép thử như vậy [@miller1972; @breitenberger1984; @scholz2004].

Bước cuối cùng là một chứng minh rằng hình học mới không có mâu thuẫn nếu hình học Euclid không có mâu thuẫn. Năm 1868, Eugenio Beltrami đưa ra một mô hình của nó, dựng bên trong không gian Euclid [@oconnor1996ne]. Vậy Tiên đề 6 không suy ra được từ các tiên đề khác. David Hilbert đưa điều này vào hệ tiên đề hình học của ông năm 1899 [@hilbert1902], với tiên đề song song ở dạng của Playfair. Lịch sử của phía Hy Lạp trong câu chuyện này có trong [@heath1921v1].

## Kiến thức này dẫn tới đâu

Hình học của Lobachevsky và Bolyai ngày nay được gọi là hình học hyperbolic. Trong đó, tổng các góc của một tam giác bằng $180^\circ$ trừ đi một số dương, và số đó tỉ lệ với diện tích của tam giác. Các tam giác nhỏ có tổng các góc gần với $180^\circ$, nên một phép đo trên một mảnh không gian nhỏ không thể phân biệt hai hình học. Trên một mặt cầu, với các đường tròn lớn là đường thẳng, tổng các góc lớn hơn $180^\circ$, như @rem:pll-sphere cho thấy. Trong thuyết tương đối rộng, hình học của không gian phụ thuộc vào vật chất trong đó, nên câu hỏi mà câu chuyện gán cho Gauss là một câu hỏi của vật lý.

Trong cuốn sách này, Tiên đề 6 ở lại với chúng ta. Chương 4 dùng tổng các góc cho cạnh lớn hơn đối diện với góc lớn hơn và cho trường hợp bằng nhau của tam giác vuông. Chương 5 dùng @thm:pll-parallel-alternate cho mọi định lý về hình bình hành. Chương 6 cần các tam giác đồng dạng có kích thước khác nhau, và John Wallis đã chỉ ra năm 1663 rằng sự tồn tại của chúng là thêm một dạng nữa của tiên đề song song [@oconnor1996ne]. Tổng các góc của @thm:pll-polygon-sum trở lại cùng với các góc nội tiếp của Chương 8.

## Sách tham khảo

Kiselev [@kiselev2006] có cùng thứ tự: bất đẳng thức góc ngoài trước các đường thẳng song song, rồi đến tiên đề, rồi tổng các góc và các đa giác. Jacobs [@jacobs2003] cho nhiều bài tập về đường thẳng song song và tổng các góc với chứng minh hai cột. Hadamard [@hadamard2008] chứng minh các định lý của chương này một cách cẩn thận và có nhiều bài tập khó hơn, một số về tổng các góc. Rusczyk [@rusczyk2006] có một chương về các bài toán góc trong các kỳ thi, theo kiểu của @exr:pll-star và @exr:pll-bisectors-angle.

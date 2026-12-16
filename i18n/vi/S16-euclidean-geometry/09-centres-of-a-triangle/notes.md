---
title: "Ghi chú"
source: content/S16-euclidean-geometry/09-centres-of-a-triangle/notes.md
source_hash: "6eccf8eb"
translator: agent
reviewed_by: ""
---

## Lịch sử

Hai trong bốn tâm có trong bộ *Cơ sở* của Euclid. Quyển IV, Mệnh đề 4, vẽ một đường tròn nội tiếp một tam giác cho trước: Euclid chia đôi hai góc, lấy giao điểm của hai đường phân giác làm tâm, và chỉ ra rằng các đường vuông góc kẻ đến ba cạnh bằng nhau [@joyce1996iv4]. Mệnh đề 5 vẽ một đường tròn ngoại tiếp một tam giác bằng hai đường trung trực [@joyce1996iv5]. Euclid không phát biểu rằng đường trung trực thứ ba đi qua cùng điểm đó, mặc dù các chứng minh của ông cho thấy điều này [@heath1908].

Archimedes, vào thế kỷ thứ ba trước Công nguyên, viết một cuốn sách về sự cân bằng của các hình phẳng. Trong đó ông chứng minh rằng trọng tâm của một tam giác nằm trên mỗi đường trung tuyến, và do đó nằm tại điểm mà các đường trung tuyến cùng đi qua [@heath1897]. Lập luận với các dải mỏng ở @rem:ctr-balance là một dạng rút gọn của chứng minh của ông.

Sự đồng quy của các đường cao không có trong bộ *Cơ sở*. Các nhà hình học Hy Lạp có thể đã biết điều này: một bổ đề được cho là của Archimedes và một đoạn văn của Pappus dùng nó mà không chứng minh. Một trong những chứng minh in sớm nhất nằm trong cuốn *Cursus Mathematicus* của Pierre Hérigone, năm 1634. Chứng minh bằng tam giác lớn hơn ở @thm:ctr-orthocentre được François-Joseph Servois in năm 1804, và Carl Friedrich Gauss đưa ra lại vào năm 1810. Tên gọi trực tâm (*orthocentre*) chỉ xuất hiện vào những năm 1860 [@mackay1883].

Leonhard Euler muốn dựng một tam giác khi chỉ biết bốn tâm của nó. Trong một bài báo công bố năm 1767, ông tính khoảng cách giữa các tâm theo các cạnh, và trên đường đi đã phát hiện ra rằng $O$, $G$ và $H$ thẳng hàng với $GH = 2\,OG$ [@euler1767]. Chứng minh của ông dùng những phép tính dài. Chứng minh bằng tam giác đồng dạng ở @thm:ctr-euler-line ra đời muộn hơn nhiều.

Đường tròn chín điểm được nhiều người tìm ra. Charles Brianchon và Jean-Victor Poncelet công bố chín điểm này vào năm 1821 [@brianchon1821]. Karl Feuerbach chứng minh vào năm 1822 rằng đường tròn này tiếp xúc với đường tròn nội tiếp và với ba đường tròn nằm ngoài tam giác tiếp xúc với các đường thẳng chứa các cạnh của nó [@oconnor2010fe]. Coxeter và Greitzer kể lại câu chuyện này và chứng minh định lý Feuerbach [@coxeter1967].

## Đi tiếp đến đâu

Chương 10 chứng minh từ các tiên đề diện tích những sự kiện về diện tích mà công thức $\operatorname{area} = r s$ dùng đến. Chương 11 chứng minh rằng các phép dựng hình bằng thước thẳng và compa trong chương này là đúng, và Chương 12 chứng minh lại các sự kiện về trọng tâm và tâm đường tròn ngoại tiếp bằng tọa độ. Trọng tâm trở lại trong N2 dưới dạng khối tâm của một tấm phẳng, được tính bằng tích phân kép.

Bốn tâm của chương này mới chỉ là khởi đầu. Cuốn *Encyclopedia of Triangle Centers* của Clark Kimberling liệt kê hàng chục nghìn điểm của tam giác được định nghĩa theo cách tương tự, nhiều điểm trong số đó nằm trên đường thẳng Euler. Phương pháp của chương này cũng có một dạng tổng quát, định lý Ceva năm 1678: ba đoạn thẳng $AD$, $BE$, $CF$ nối các đỉnh với các cạnh đối diện cùng đi qua một điểm khi và chỉ khi
$$ \frac{BD}{DC} \cdot \frac{CE}{EA} \cdot \frac{AF}{FB} = 1 . $$
Với các đường trung tuyến, mỗi tỉ số bằng 1. Với các đường phân giác, định lý đường phân giác ở Chương 6 cho tích $\tfrac{c}{b} \cdot \tfrac{a}{c} \cdot \tfrac{b}{a} = 1$.

## Các sách khác

Kiselev [@kiselev2006] chứng minh bốn định lý về sự đồng quy trong một mục ngắn về các điểm đặc biệt của tam giác. Jacobs [@jacobs2003] có một chương về các định lý đồng quy với nhiều bài tập dựng hình. Hadamard [@hadamard2008] chứng minh đường thẳng Euler và đường tròn chín điểm và đưa ra nhiều bài toán khó hơn. Coxeter và Greitzer [@coxeter1967] mở đầu cuốn sách của họ với các điểm này, định lý Ceva và đường tròn chín điểm. Rusczyk [@rusczyk2006] dùng các tâm trong các bài toán thi.

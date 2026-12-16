---
title: Ghi chú
source: content/F3-set-theory/03-well-orders-ordinals/notes.md
source_hash: "0e450efd"
translator: agent
reviewed_by: ""
---

## Lịch sử

Georg Cantor đưa vào các số siêu hạn năm 1883, trong phần thứ năm của loạt bài của ông về các tập điểm [@cantor1883]. Ông đi tới chúng nhờ hai nguyên lý sinh: thêm một đơn vị vào một số đã được tạo ra, và lấy giới hạn của một dãy các số đã được tạo ra. Trong cùng công trình đó ông định nghĩa các tập được sắp tốt và xem các số mới của mình là số của những tập như vậy. Trình bày cuối cùng của Cantor về lý thuyết này là phần thứ hai của *Beiträge* năm 1897 [@cantor1897]. Ở đó ông chứng minh định lý so sánh, Định lý N ở trang 215: hai tập được sắp tốt là đồng dạng, hoặc tập này đồng dạng với một đoạn của tập kia. Bài báo đó cũng chứa số học số thứ tự và dạng chuẩn của Chương 5.

Cesare Burali-Forti công bố bài báo của ông về các số siêu hạn năm 1897 [@buraliforti1897]. Ông làm việc với cái mà ông gọi là các lớp được sắp hoàn hảo, và ông cho rằng chúng là các tập được sắp tốt của Cantor, dù chúng không giống nhau. Từ lập luận của mình, ông kết luận rằng các kiểu thứ tự của những lớp như vậy không phải lúc nào cũng so sánh được, điều sẽ mâu thuẫn với định lý của Cantor. Ông không trình bày nó như một nghịch lý. Moore và Garciadiego [@moore1981] lần theo cách các tác giả về sau đọc lập luận này như một mâu thuẫn trong lý thuyết tập hợp, và cách nó mang tên ông. Cantor đưa ra một lập luận cùng loại trong một bức thư gửi Dedekind năm 1899. Trong đó ông gọi toàn thể mọi số thứ tự là một đa tạp không nhất quán, một thứ không thể được xem như một đối tượng duy nhất. Cả hai văn bản đều được dịch trong tuyển tập tư liệu của van Heijenoort [@vanheijenoort1967].

Định nghĩa các số thứ tự là các tập là của John von Neumann, trong một bài báo năm 1923 mà ông viết lúc 19 tuổi [@vonneumann1923]. Nguyên lý của ông là mỗi số thứ tự là tập các số thứ tự đứng trước nó. Ông chứng minh rằng mỗi tập được sắp tốt đồng dạng với đúng một số thứ tự, và công trình của ông làm rõ lý thuyết số thứ tự phụ thuộc vào tiên đề thay thế đến mức nào. Dạng định nghĩa trong @def:wo-ordinal, một tập bắc cầu được sắp tốt bởi $\in$, là dạng của các sách giáo khoa về sau.

## Đi tiếp từ đây

Chương 4 chứng minh các điều về mọi số thứ tự bằng quy nạp siêu hạn, và định nghĩa các hàm trên chúng bằng đệ quy siêu hạn, với ba trường hợp của @prop:wo-three-kinds. Chương 5 dùng đệ quy để định nghĩa tổng, tích và lũy thừa của các số thứ tự, và biến các tên $\omega + 1$, $\omega \cdot 2$, $\omega^2$, $\omega^\omega$ và $\varepsilon_0$ của chương này thành các đẳng thức thực sự. Chương 6 dựng $\omega_1$ và các số thứ tự đầu nói chung, bằng định lý Hartogs, và dùng chúng làm các bản số. Chương 7 chứng minh định lý Zermelo rằng mọi tập đều có thể được sắp tốt, nhờ tiên đề chọn. Chương 10 dựng phân cấp tích lũy $V_\alpha$, mỗi số thứ tự một tầng, và chứng minh rằng tầng $V_{\omega + \omega}$ thỏa mãn các tiên đề khác tiên đề thay thế.

Trong F4 và trong Lean, các số thứ tự của Mathlib là các thứ tự tốt sai khác một đẳng cấu, như trong @sec:wo-lean, và quy nạp trên chúng là một công cụ của các chứng minh hằng ngày.

## Sách khác

Cuốn *Elements of Set Theory* của H. Enderton [@enderton1977] trình bày thứ tự tốt, định lý so sánh và các số thứ tự von Neumann ở mức của chương này, với nhiều bài tập. Cuốn *Introduction to Set Theory* của K. Hrbacek và T. Jech [@hrbacek1999] đi cùng con đường, từ các tập được sắp tốt tới các số thứ tự, và nói thêm về các kiểu thứ tự đếm được. Cuốn *Set Theory* của K. Kunen [@kunen2011] ngắn hơn và đi nhanh hơn, và bắt đầu từ định nghĩa của số thứ tự. Cuốn *Set Theory* của T. Jech [@jech2003, Chapter 2] là tài liệu tham khảo chuẩn, và phát biểu các sự kiện của chương này trong vài trang.

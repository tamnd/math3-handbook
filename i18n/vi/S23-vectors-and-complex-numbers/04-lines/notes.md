---
title: Ghi chú
source: content/S23-vectors-and-complex-numbers/04-lines/notes.md
source_hash: "e89bcdd5"
translator: agent
reviewed_by: ""
---

## Lịch sử

Việc một phương trình bậc nhất theo $x$ và $y$ mô tả một đường thẳng là một trong những kết quả đầu tiên của hình học tọa độ. Pierre de Fermat chứng minh điều này trong một công trình ngắn viết vào khoảng năm 1636, và René Descartes xuất bản cuốn *Géométrie* của ông năm 1637 [@stillwell2010, Chương 7]. Cả hai cuốn sách đều gọi tên các điểm bằng các số, nhưng không cuốn nào dùng vectơ. Một đường thẳng là tập hợp các điểm có các số thỏa mãn một phương trình, như trong @prop:line-normal-equation.

Dạng vectơ $\mathbf{r} = \mathbf{a} + t\mathbf{d}$ ra đời hai thế kỷ sau, cùng với phép tính vectơ. Hermann Grassmann tính toán với các điểm và các đoạn thẳng có hướng trong cuốn sách năm 1844 của ông [@crowe1967]. Josiah Willard Gibbs viết tích vô hướng bằng một dấu chấm, như chúng ta. Ông tự in cuốn *Elements of Vector Analysis* vào các năm 1881 và 1884 cho sinh viên của ông ở Yale [@crowe1967]. Từ đó, ký hiệu của chương này đi vào các sách giáo khoa vật lý và kỹ thuật.

## Đi tiếp từ đây

Ở Chương 5, phương trình vectơ của đường thẳng vẫn dùng được trong không gian mà không cần thay đổi: các vectơ chỉ có thêm thành phần thứ ba. Phương trình $n_1 x + n_2 y = c$ thì không còn là một đường thẳng trong không gian. Với số hạng thứ ba, $n_1 x + n_2 y + n_3 z = c$ mô tả một mặt phẳng, và chứng minh của @thm:distance-point-line cho khoảng cách từ một điểm đến một mặt phẳng.

Trong vật lý, $\mathbf{r} = \mathbf{a} + t\mathbf{d}$ là một chuyển động với vận tốc không đổi $\mathbf{d}$, như con tàu. Trong giải tích, vị trí $\mathbf{r}(t)$ có thể phụ thuộc vào $t$ theo những cách khác, và khi đó điểm chuyển động trên một đường cong. Đồ họa máy tính phát các tia sáng từ mắt theo các đường thẳng $\mathbf{a} + t\mathbf{d}$ với $t \ge 0$, và tìm chỗ mỗi tia gặp một vật thể lần đầu tiên. Trong A1 Đại số tuyến tính, các đường thẳng và mặt phẳng đi qua gốc tọa độ trở thành những ví dụ đầu tiên của không gian con, và chân đường vuông góc trở thành hình chiếu lên một không gian con.

## Sách khác

Gelfand, Glagoleva và Kirillov [@gelfand1990] dạy tọa độ trong mặt phẳng và trong không gian cho học sinh phổ thông, với nhiều bài toán. Strang và Herman [@strang2016, Mục 2.5] trình bày đường thẳng và mặt phẳng dưới dạng vectơ, trong không gian cũng như trong mặt phẳng. Rusczyk [@rusczyk2009] có các bài toán về đường thẳng và vectơ ở mức thi học sinh giỏi. Coxeter và Greitzer [@coxeter1967] chứng minh các sự kiện về các đường thẳng của tam giác mà không dùng tọa độ; @exr:bisectors-meet chứng minh một trong các sự kiện đó bằng vectơ.

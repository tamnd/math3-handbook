---
title: "Ghi chú"
source: content/G24-olympiad-geometry/12-pascal-feuerbach/notes.md
source_hash: "8417cbbc"
translator: agent
reviewed_by: ""
---

## Lịch sử

Blaise Pascal phát biểu định lý về lục giác năm 1640, khi mới mười sáu tuổi, trên một tờ giấy in [@pascal1640]. Ông chứng minh định lý cho một đường tròn và chuyển nó sang các đường cônic khác bằng phép chiếu. Năm 1806, Charles-Julien Brianchon tìm ra định lý về sáu tiếp tuyến từ cực và đường đối cực của các điểm trong định lý Pascal [@brianchon1806], như trong @sec:pbf-brianchon.

Năm 1821, Brianchon và Jean-Victor Poncelet chỉ ra rằng chín điểm nằm trên một đường tròn [@brianchon1821]. Năm 1822, Karl Wilhelm Feuerbach tính khoảng cách giữa các tâm bằng lượng giác [@feuerbach1822]. Ông thấy rằng đường tròn đi qua chân các đường cao tiếp xúc với cả bốn đường tròn tiếp xúc với các cạnh, trong đó đường tròn ở bên trong tam giác tiếp xúc trong với nó, còn các đường tròn ở bên ngoài tiếp xúc ngoài với nó.

@exr:pbf-imo2019, @exr:pbf-imo2021 và @exr:pbf-imo2011 lấy từ các đề thi chính thức năm 2019, 2021 và 2011 [@imo2019; @imo2021; @imo2011].

## Đi tiếp từ đây

Định lý Pascal đúng với mọi đường cônic (@exr:pbf-conic), và định lý Pappus là trường hợp hai đường thẳng của nó. Trong mặt phẳng xạ ảnh của G2, ba trường hợp của @thm:pbf-pascal trở thành một, vì hai đường thẳng song song cắt nhau tại một điểm ở vô cực. Ở đó, từ mỗi phát biểu đúng về điểm và đường thẳng, ta được một phát biểu đúng thứ hai bằng cách đổi vai trò của điểm và đường thẳng. Định lý Brianchon là phát biểu thứ hai ứng với định lý Pascal.

Định lý Feuerbach khép lại phần hình học về các đường tròn của tam giác trong tập này. Mathlib có đường tròn chín điểm của một đơn hình, nhưng không có định lý này và cũng không có các định lý Pascal và Brianchon.

## Sách khác

Coxeter và Greitzer [@coxeter1967] chứng minh định lý Pascal trong Mục 3.8, và trong Mục 3.9, họ đưa ra một chứng minh của định lý Brianchon cho đường tròn mà không dùng đường đối cực. Trong Mục 5.6, họ chứng minh định lý Feuerbach bằng cùng phép nghịch đảo như @sec:pbf-feuerbach. Richter-Gebert [@richtergebert2011] trình bày cả hai định lý về lục giác trong mặt phẳng xạ ảnh, bằng định thức.

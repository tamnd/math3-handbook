---
title: "Ghi chú"
source: content/D13-posets-lattices-matroids/07-order-complexes/notes.md
source_hash: "df5cc6c4"
translator: agent
reviewed_by: ""
---

## Lịch sử

Phần ghi chú của [@stanley2012, Chapter 3] cho biết L. Weisner tìm ra công thức nghịch đảo Möbius cho các tập sắp thứ tự năm 1935, và P. Hall tìm lại công thức đó không lâu sau. Hall chứng minh phép đếm các xích của @thm:mob-hall, và vì thế phép đếm này mang tên ông. Bài báo của ông về các hàm Euler của một nhóm ra đời năm 1936 [@hall1936]. Cũng phần ghi chú đó cho biết G.-C. Rota, năm 1964, là người đầu tiên thấy mối liên hệ giữa đồng điều của một tập sắp thứ tự và hàm Möbius của nó. Dạng định lý Hall của chúng tôi, $\mu(s, t) = \tilde{\chi}(\Delta(s, t))$, là [@wachs2007, Proposition 1.2.6].

Phần ghi chú của [@stanley2012, Chapter 3] cũng cho biết J. Folkman chứng minh một kết quả tương đương với khẳng định rằng các dàn hình học là Cohen-Macaulay. Wachs phát biểu định lý của ông ở dạng của @sec:ocx-ranks và ghi năm 1966 [@wachs2007, Section 1.3]. Chúng tôi không mở bài báo của Folkman.

Năm 1976, I. Rival chứng minh rằng một tập sắp thứ tự hữu hạn tháo rời được như trong @sec:ocx-dismantling có tính chất điểm bất động. Chúng tôi theo phát biểu của [@gargantiniottina2020, Section 2], ở đó kết quả này được trích dẫn là [@rival1976, Corollary 2]. Gargantini và Ottina gọi các phần tử gỡ được là “điểm bất khả quy”.

Trong những năm 1970, Stanley nghiên cứu các số chọn hạng $\alpha(S)$ và $\beta(S)$ cho các tập sắp thứ tự ngày càng tổng quát [@stanley2012, Chapter 3, Notes]. Trong cùng những năm đó, ông dùng các cách gán nhãn trên các quan hệ phủ để đếm các xích theo tập điểm giảm của chúng. A. Björner đưa các cách gán nhãn này về dạng cuối cùng [@bjorner1980]. Sau đó ông và M. Wachs mở rộng chúng thành các nhãn gắn với các cặp gồm một xích tối đại và một quan hệ phủ trong xích đó, tức là các cách gán nhãn CL, và áp dụng chúng cho dàn các mặt của các đa diện lồi [@bjornerwachs1983]. Về sau họ mở rộng khái niệm thứ tự bóc vỏ cho các phức không thuần túy [@wachs2007, Theorem 3.1.3]. Chứng minh của @thm:ocx-labelling theo [@wachs2007, Theorem 3.2.2].

## Đi tiếp từ đây

Cuốn G5 định nghĩa đồng điều và chứng minh các sự kiện mà @sec:ocx-ranks phát biểu bằng lời. Cuốn G26 nghiên cứu các thứ tự bóc vỏ, các f-vectơ và các h-vectơ của các đa diện lồi. Chương 9 gặp các dàn các phẳng của matroid, và định lý Folkman áp dụng được cho các dàn đó. Chương 12 và Chương 13 dùng hàm Möbius của dàn các giao của một sắp xếp siêu phẳng để đếm các miền của nó.

## Sách khác

[@stanley2012, Sections 3.8, 3.13 and 3.14] trình bày định lý Hall, phép chọn hạng và các cách gán nhãn trên các quan hệ phủ. Stanley dùng các cách gán nhãn R, trong đó mỗi đoạn có đúng một xích với các nhãn tăng không ngặt; các cách gán nhãn EL của chúng tôi theo [@wachs2007, Definition 3.2.1], ở đó “tăng” có nghĩa là tăng ngặt. [@wachs2007] là một giáo trình đầy đủ về tôpô của các tập sắp thứ tự, với đồng điều, các thứ tự bóc vỏ và các định lý thớ.

Trong Mathlib [@mathlib2026], `PreAbstractSimplicialComplex` là một họ các tập hữu hạn đóng với phép lấy tập con khác rỗng, nên nó không có mặt rỗng. `Geometry.SimplicialComplex` là một phức gồm các đơn hình trong một không gian vectơ. `IncidenceAlgebra.mu` là hàm Möbius, và `IncidenceAlgebra.eulerChar` là giá trị của nó tại phần tử nhỏ nhất và phần tử lớn nhất của một thứ tự bị chặn, không dùng đến phức nào; `IncidenceAlgebra.eulerChar_prod` là định lý tích. Các xích là `IsChain`, các xích tối đại là `Flag`, các ánh xạ bảo toàn thứ tự là `OrderHom`, các phần tử bất khả quy đối với hội là `SupIrred`, và `IsUpperModularLattice` là tính nửa môđula. Phiên bản Mathlib mà ấn bản này dùng không có phức thứ tự, không có định lý Hall, không có thứ tự bóc vỏ và không có cách gán nhãn EL.

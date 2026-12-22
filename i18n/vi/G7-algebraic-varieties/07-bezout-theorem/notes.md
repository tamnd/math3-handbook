---
title: "Ghi chú"
source: content/G7-algebraic-varieties/07-bezout-theorem/notes.md
source_hash: "3394669f"
translator: agent
reviewed_by: ""
---


## Lịch sử

Trong nửa đầu thế kỷ mười tám con số $de$ đã được dùng, và nó dẫn đến một nghịch lý. Hai đường bậc ba có chín điểm chung, nhưng lẽ ra chín điểm phải xác định một đường bậc ba. Gabriel Cramer mô tả điều này trong cuốn sách năm 1750 của ông [@cramer1750]. Leonhard Euler viết về nó trong một bài báo in cùng năm đó [@euler1750]. Étienne Bézout nghiên cứu việc khử các ẩn khỏi những hệ có số phương trình bất kỳ. Trong cuốn sách năm 1779 của ông, phương trình cuối cùng nói chung có bậc bằng tích của các bậc [@bezout1779].

Max Noether công bố định lý của ông về các dạng $AF + BG$ năm 1873 [@noether1873]. Định lý về điểm thứ chín của hai đường bậc ba là của Michel Chasles [@eisenbudgreenharris1996]. Arthur Cayley phát biểu một dạng cho mọi bậc năm 1843, nhưng thiếu điều kiện mà nó cần. Isaak Bacharach sửa sai sót này trong luận án năm 1881 của ông [@eisenbudgreenharris1996]. Bài báo năm 1886 của ông có tên của Cayley trong tiêu đề [@bacharach1886]. Pascal phát biểu định lý của ông về lục giác năm 1640, trên một tờ in duy nhất [@pascal1640].

## Đi tiếp từ đây

Chương 8 dùng @cor:bzt-noether-smooth để tìm mọi hàm trên một đường cong phẳng trơn với các cực điểm cho trước, và từ đó tìm giống của đường cong. Chương 9 nổ các điểm của một đường cong, và các số của @prop:bzt-singular-bound trở thành hiệu của hai giống.

Tập T4 dùng @thm:bzt-cayley-bacharach cho luật nhóm trên một đường bậc ba trơn: chín điểm của hai bộ ba đường thẳng cho thấy phép cộng có tính kết hợp. Tập G2 chứng minh lại định lý Pascal ngay trong hình học xạ ảnh, không dùng một phép đếm.

Với các đa tạp có số chiều cao hơn, độ dài của vành địa phương không phải lúc nào cũng là số đúng. Nếu $X$ và $Y$ có các số chiều bù nhau trong $\mathbb{P}^n$ thì công thức Serre điều chỉnh độ dài của $\mathcal{O}_p/(I(X) + I(Y))$ bằng các số hạng bổ sung. Trong @thm:bzt-hypersurface chúng bằng $0$, vì dạng này không phải là ước của không. Trong ngôn ngữ của các lược đồ, $\mathcal{O}_p/(F, G)_p$ là vành của lược đồ $F \cap G$ tại $p$, và @exr:bzt-cayley-bacharach có một phiên bản cho các lược đồ như thế có số chiều $0$.

Trong Mathlib [@mathlib2026] kết thức là `Polynomial.resultant`, và `Polynomial.resultant_eq_zero_iff` nói khi nào nó bằng $0$. Đa thức trùng với các hệ số của $p/(1 - X)^d$ với các số mũ đủ lớn là `Polynomial.hilbertPoly p d`. Vào lúc viết cuốn sách này chúng tôi không tìm thấy định lý Bézout nào cho các đường cong phẳng ở đó.

## Sách khác

Fulton trình bày bảy quy tắc trong Chương 3, và định lý Bézout cùng với định lý Noether trong Chương 5 [@fulton1969]. Harris trình bày các đa thức Hilbert trong Bài giảng 13 và bậc trong Bài giảng 18, với nhiều ví dụ [@harris1992]. Eisenbud, Green và Harris kể câu chuyện về điểm thứ chín từ Pappus đến đại số hiện đại [@eisenbudgreenharris1996]. Brieskorn và Knörrer chứng minh định lý Bézout trong Chương 6 và trình bày các công thức Plücker trong Chương 9 [@brieskornknorrer1986].

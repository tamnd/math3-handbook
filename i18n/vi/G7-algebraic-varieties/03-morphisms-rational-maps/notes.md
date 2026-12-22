---
title: "Ghi chú"
source: content/G7-algebraic-varieties/03-morphisms-rational-maps/notes.md
source_hash: "adc344e0"
translator: agent
reviewed_by: ""
---

## Lịch sử

Khoảng năm 1860 các nhà hình học biết các phép biến đổi của mặt phẳng là một đối một tại phần lớn các điểm và chuyển các đường thẳng thành các đường conic đi qua ba điểm cố định. Ánh xạ $\kappa$ của @prop:mrat-cremona là ví dụ chuẩn. Từ công trình của hai tác giả trước đó, dường như không có gì tổng quát hơn thế. Năm 1863 Luigi Cremona chỉ ra rằng một hợp của các ánh xạ như vậy lại là một đối một tại phần lớn các điểm, và rằng nó chuyển các đường thẳng thành các đường cong có bậc cao hơn [@cremona1863]. Ông tìm ra hai phương trình giữa bậc và số các điểm chung của các đường cong này. Ngày nay mọi ánh xạ song hữu tỉ từ mặt phẳng đến chính nó mang tên ông.

Giuseppe Veronese mô tả hình học của các không gian có số chiều bất kỳ bằng các phép chiếu và các thiết diện. Bài báo của ông nằm trong tập 19 của tạp chí Mathematische Annalen, ra năm 1881 và thường được trích dẫn là năm 1882 [@veronese1882]. Mặt của các đường conic trong $\mathbb{P}^5$ mang tên ông. Năm 1891 Corrado Segre nghiên cứu các đa tạp mà các điểm của chúng biểu diễn các cặp điểm của hai không gian xạ ảnh [@segre1891]. Jacob Lüroth chứng minh định lý mà ta đã dùng trong @cor:mrat-luroth vào năm 1876 [@luroth1876]. Trong một thời gian dài người ta không biết các đa tạp đơn hữu tỉ có số chiều $3$ trên $\mathbb{C}$ có hữu tỉ hay không. Herbert Clemens và Phillip Griffiths đưa ra câu trả lời phủ định cho các siêu mặt bậc ba trơn vào năm 1972 [@clemensgriffiths1972].

## Đi tiếp từ đây

Chương 4 định nghĩa số chiều của một đa tạp. Đó là bậc siêu việt của trường hàm, nên các đa tạp song hữu tỉ có cùng số chiều. Chương đó cũng tính số chiều của các nghịch ảnh của các điểm qua một cấu xạ trội. Chương 8 chứng minh khẳng định của @exr:mrat-curve-extend cho mọi đường cong trơn, và nghiên cứu các không điểm và cực điểm của các hàm hữu tỉ trên chúng. Chương 9 thay một điểm bằng các đường thẳng đi qua nó, và tách phép biến đổi Cremona thành các bước loại này. Chương 12 mô tả một đa tạp bằng các hàm chính quy của nó, không cần một không gian bao quanh.

T4, Đường cong elliptic, chứng minh bằng các điểm hữu tỉ của đường cong rằng $y^2 = x^3 - x$ không có phép tham số hóa nào trên $\mathbb{Q}$ (@thm:cubc-not-rational). Cuốn đó cũng chứng tỏ rằng các điểm của một đường cong như vậy lập thành một nhóm.

Trong Mathlib [@mathlib2026] các ánh xạ của chương này có mặt cho các lược đồ, là một tổng quát hóa của các đa tạp. Một ánh xạ hữu tỉ là `AlgebraicGeometry.Scheme.RationalMap`, và miền xác định của nó là `AlgebraicGeometry.Scheme.RationalMap.domain`. Trường hàm là `AlgebraicGeometry.Scheme.functionField`. Định lý đứng sau @thm:mrat-function-fields là `AlgebraicGeometry.Scheme.RationalMap.equivFunctionField`: một ánh xạ hữu tỉ từ $X$ đến $Y$ cũng là một ánh xạ đến $Y$ từ phổ của trường hàm của $X$. Tệp `Mathlib/AlgebraicGeometry/ProjectiveSpectrum/Proper.lean` chứng minh rằng một phổ xạ ảnh là riêng trên phổ của phần bậc $0$ của nó. Đây là dạng tổng quát của @thm:mrat-complete.

## Sách khác

Shafarevich trình bày cùng các chủ đề trong Chương I, Mục 3 đến 5, và cũng chứng minh @thm:mrat-complete [@shafarevich2013]. Harris cho nhiều ví dụ: Bài giảng 2 có các ánh xạ Veronese và Segre, Bài giảng 3 có các phép chiếu, và Bài giảng 7 có các ánh xạ hữu tỉ [@harris1992]. Mục 2 của cuốn sách của Reid chứa phép xuống thang của @prop:mrat-cubic-not-rational, và các Mục 4 và 5 của ông trình bày các hàm và các ánh xạ song hữu tỉ [@reid1988]. Chương đầu của Mumford định nghĩa các đa tạp bằng các vành hàm của chúng và chứng minh tính đầy đủ bằng ngôn ngữ về sau dẫn đến các lược đồ [@mumford1999].

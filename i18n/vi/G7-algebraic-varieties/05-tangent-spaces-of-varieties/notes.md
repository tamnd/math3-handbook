---
title: "Ghi chú"
source: content/G7-algebraic-varieties/05-tangent-spaces-of-varieties/notes.md
source_hash: "c559439b"
translator: agent
reviewed_by: ""
---


## Lịch sử

Julius Plücker dùng các phương trình thuần nhất cho đường cong phẳng trong cuốn sách năm 1835 của ông, cuốn sách bàn chi tiết về các đường bậc ba [@plucker1835]. Các con số nối một đường cong phẳng với đường cong đối ngẫu của nó ngày nay được gọi là các công thức Plücker.

Eugenio Bertini phát biểu hai định lý về các hệ tuyến tính những siêu mặt trong một bài báo đề tháng mười hai năm 1880 và xuất bản năm 1882 [@bertini1882]. Một trong hai định lý nói rằng một phần tử tổng quát không có điểm kỳ dị nào ngoài các không điểm chung của hệ và các điểm kỳ dị của đa tạp bao quanh. Bản thân Bertini làm việc trong toàn bộ không gian xạ ảnh trên $\mathbb{C}$. Steven Kleiman kể lịch sử của hai định lý và so sánh các chứng minh của chúng [@kleiman1997]. Năm 1974 ông chứng minh định lý về các tịnh tiến tổng quát của @exr:tspc-kleiman [@kleiman1974].

Năm 1947 Oscar Zariski làm sáng tỏ thế nào là một điểm đơn của một đa tạp trên một trường bất kỳ [@zariski1947]. Trên một trường không hoàn chỉnh, điều kiện trên vành địa phương và điều kiện trên các đạo hàm khác nhau. Trên trường $k$ của ta chúng trùng nhau, theo @thm:tspc-cotangent.

## Đi tiếp từ đây

Chương 6 nghiên cứu các đường cong phẳng. Tại một điểm trơn của một đường cong, một tham số địa phương $t$ là đủ, và vành địa phương là một vành định giá rời rạc. Chương 7 đếm các điểm chung của hai đường cong, và một điểm cắt hoành được đếm một lần. Chương 8 dùng các chuỗi lũy thừa của @sec:tspc-parameters cho các vi phân trên một đường cong, và Chương 9 làm việc với các vi phân này. Chương 11 cần các mặt bậc ba trơn.

Với các lược đồ, không gian tiếp xúc của một thớ là toàn bộ hạt nhân của vi phân. Tập $\operatorname{Sing} X$ là điểm khởi đầu của việc giải kỳ dị. Năm 1964 Hironaka chứng minh rằng điều này làm được trong đặc số $0$ [@hironaka1964].

Trong Mathlib [@mathlib2026] không gian đối tiếp xúc của một vành địa phương là `IsLocalRing.CotangentSpace`. Một vành địa phương chính quy là `IsRegularLocalRing`, và `IsRegularLocalRing.iff_finrank_cotangentSpace` so sánh số chiều của vành với số chiều của không gian đối tiếp xúc. Đồng nhất thức Euler là `MvPolynomial.IsHomogeneous.sum_X_mul_pderiv`.

## Sách khác

Shafarevich bàn về nội dung của chương này trong Chương II, các Mục 1 đến 3 và 6 [@shafarevich2013]. Reid trình bày ngắn gọn về các không gian tiếp xúc trong Mục 6 [@reid1988]. Harris có nhiều ví dụ trong các Bài giảng 14 đến 17, trong đó có các đa tạp đối ngẫu, các đa tạp định thức và định lý Bertini [@harris1992]. Hartshorne chứng minh định lý Bertini bằng cùng phép đếm các cặp trong Chương II, Mục 8, và tính trơn tổng quát trong Chương III, Mục 10 [@hartshorne1977].

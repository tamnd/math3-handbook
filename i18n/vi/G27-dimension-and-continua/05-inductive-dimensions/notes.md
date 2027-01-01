---
title: "Ghi chú"
source: content/G27-dimension-and-continua/05-inductive-dimensions/notes.md
source_hash: "62a00b3d"
translator: agent
reviewed_by: ""
---

## Lịch sử

Poincaré mô tả chiều bằng các lát cắt trong một tạp chí triết học năm 1912, năm cuối cùng của đời ông [@hurewicz1941, Chapter I, §1]. Brouwer đưa ra một định nghĩa chính xác năm 1913 [@brouwer1913]. Đặc trưng của tập Cantor trong Mục 5.3 là một định lý của Brouwer [@brouwer1910]. Hurewicz và Wallman kể rằng Menger và Urysohn đã tìm lại định nghĩa quy nạp năm 1922, độc lập với Brouwer và độc lập với nhau [@hurewicz1941, Chapter I, §1]. Menger công bố năm 1923 [@menger1923], và bản chuyên khảo dài của Urysohn ra đời năm 1925 [@urysohn1925b]. Čech định nghĩa chiều quy nạp lớn cho các không gian chuẩn tắc.

Erdős chứng minh năm 1940 rằng các điểm hữu tỉ của $\ell^2$ không tạo thành một không gian 0 chiều [@erdos1940]. Cuốn sách năm 1941 của Hurewicz và Wallman trình bày lý thuyết của chương này cho các không gian mêtric khả li [@hurewicz1941]. Ví dụ của Dowker về một không gian chuẩn tắc với $\operatorname{ind} < \operatorname{Ind}$ ra đời năm 1955 [@dowker1955]. Katětov năm 1952 và Morita năm 1954 chứng minh $\operatorname{Ind} = \dim$ với mọi không gian mêtric [@katetov1952; @morita1954], và không gian mêtric của Roy với $\operatorname{ind} < \operatorname{Ind}$ ra đời năm 1968 [@roy1968].

Chứng minh của @lem:indd-compact bằng định lý phạm trù Baire không phải là chứng minh cổ điển. Hurewicz và Wallman đi đến định lý phủ bằng những công cụ khác [@hurewicz1941, Chapter V, Theorem V 8].

## Đi tiếp từ đây

Một chương sau chứng minh rằng hai vách ngăn giữa các cạnh đối diện của một hình vuông giao nhau, và nhờ đó chỉ ra rằng $\mathbb{R}^n$ có chiều $n$. Những chương sau khác nhúng các không gian mêtric compact $n$ chiều vào không gian Euclid và nghiên cứu các continuum có chiều $1$. Định lý phân tích của Mục 5.4 là công cụ chính để ước lượng $\operatorname{ind}$ từ phía trên.

## Sách khác

Hurewicz và Wallman [@hurewicz1941] trình bày ngắn gọn và đầy đủ cho các không gian mêtric khả li. Chương này theo Chương II và Chương III của họ cho định lý tổng và định lý phân tích. Với các không gian mêtric và các không gian tổng quát, tài liệu tham khảo chuẩn là cuốn sách của Engelking [@engelking1978]. Thư viện Lean Mathlib [@mathlib2026] định nghĩa chiều quy nạp nhỏ và các không gian 0 chiều, nhưng chưa định nghĩa $\operatorname{Ind}$ hay $\dim$.

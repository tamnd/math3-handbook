---
title: "Ghi chú"
source: content/A10-homological-algebra/07-lie-hochschild/notes.md
source_hash: "67977692"
translator: agent
reviewed_by: ""
---

## Lịch sử

J. H. C. Whitehead nghiên cứu các phương trình trong các đại số Lie nửa đơn vào năm 1936 [@whitehead1936] và năm 1937 [@whitehead1937]. Hai bổ đề của @sec:lieh-whitehead mang tên ông. Chevalley và Eilenberg định nghĩa đối đồng điều của một đại số Lie bằng @eq:lieh-ce vào năm 1948, trong một bài báo xuất phát từ các nhóm Lie [@chevalleyeilenberg1948]. Việc căn chẻ ra thì cũ hơn: bài báo của E. E. Levi là từ năm 1905 [@levi1905], và bài báo của Wedderburn về các đại số là từ năm 1908 [@wedderburn1908].

Hochschild đưa ra các nhóm của mình vào năm 1945 [@hochschild1945]. Gerstenhaber nối chúng với các biến dạng của các vành vào năm 1964 [@gerstenhaber1964]. Định lý về các dạng vi phân là từ năm 1962 [@hochschildkostantrosenberg1962]. Xem thêm [@weibel1999].

## Đi tiếp từ đây

Chương 10 có một dãy phổ cho một nhóm con chuẩn tắc, và có một dãy phổ cùng dạng cho một iđêan của một đại số Lie. Với một nhóm Lie compact liên thông, đối đồng điều thực của đại số Lie của nó là đối đồng điều của không gian, và điều này giải thích nhóm $H^3(\mathfrak{sl}_2, k)$. Các biến dạng của các đa tạp đại số và của các đa tạp phức theo cùng sơ đồ, với các biến dạng cấp một trong một nhóm và các cản trở trong nhóm tiếp theo. Đồng điều Hochschild là điểm bắt đầu của đồng điều cyclic [@loday1998].

Mathlib [@mathlib2026] có `UniversalEnvelopingAlgebra`, các mở rộng của các đại số Lie trong `LieAlgebra.Extension`, và các đại số tách được dưới dạng `Algebra.IsSeparable` cho các trường. `LieModule.Cohomology` có các đối xích bậc thấp. Chúng tôi không tìm thấy đối đồng điều Hochschild.

## Sách khác {#sec:lieh-other-books}

Weibel [@weibel1994, Chapters 7 and 9] có cả hai lý thuyết. Jacobson [@jacobson1962] chứng minh các định lý về đại số Lie với các đối chu trình tường minh. Loday [@loday1998] là tài liệu tham khảo cho đồng điều Hochschild. Trước hết, hãy so sánh các dấu của @eq:lieh-ce.

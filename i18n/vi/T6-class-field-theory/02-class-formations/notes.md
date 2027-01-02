---
title: "Ghi chú"
source: content/T6-class-field-theory/02-class-formations/notes.md
source_hash: "a1d47ed3"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các đối chu trình bậc $2$ xuất hiện một cách ngầm ẩn trong lý thuyết trường lớp từ những năm 1920. Milne nói rằng Nakayama, Hochschild và Tate đã dùng đối đồng điều một cách có hệ thống trong những năm 1950 [@milne2020, Chapter V, Section 3, Notes]. Hochschild và Nakayama chỉ ra cách đối đồng điều có thể thay thế các lập luận với nhóm Brauer [@hochschildnakayama1952] [@milne2020, Introduction, Notes].

Tate công bố định lý của ông năm 1952 [@tate1952]. Chứng minh của Milne cho định lý này trong Chương II của ông đi theo chứng minh gốc của Tate. Milne nói rằng khi đó chưa có tài liệu in nào trình bày các nhóm Tate. Vì vậy Tate chỉ chứng minh định lý ở các bậc $r \geq 0$, và ông hứa các bậc âm và ánh xạ Artin cho sau này [@milne2020, Chapter II, Section 4, Notes]. Mục 2.3 đưa ra định lý ở mọi bậc, vì Chương 1 dựng các nhóm Tate ở mọi bậc.

Trong các năm 1951 và 1952, Artin và Tate tổ chức một seminar tại Princeton. Milne mô tả cách seminar này trình bày lý thuyết trường lớp là thuần túy đại số và đối đồng điều, và ông gọi seminar này là có ảnh hưởng [@milne2020, Chapter V, Section 3, Notes]. Các ghi chép của seminar về sau được in thành sách [@artintate2009]. Mục 2.4 phát biểu các tiên đề với một ánh xạ bất biến cho mỗi tầng chuẩn tắc.

Chủ đề của @exr:clfm-periodic có lịch sử riêng của nó [@hambleton2014, Section 2]. Trong những năm 1940, P. A. Smith chỉ ra rằng một nhóm hữu hạn tác động tự do bằng các phép đồng phôi lên một mặt cầu không có nhóm con $C_p \times C_p$. Sách của Cartan và Eilenberg chỉ ra rằng các nhóm hữu hạn có tính chất này chính là các nhóm có đối đồng điều tuần hoàn. Cuối những năm 1950, Milnor tìm ra một điều kiện thứ hai trên các nhóm con cấp $2p$ [@milnor1957].

## Đi tiếp từ đây

Chương về đối đồng điều của các trường địa phương chứng minh hai tiên đề của @def:clfm-formation cho các nhóm nhân của các mở rộng hữu hạn của một trường địa phương. Sau đó chương về lý thuyết trường lớp địa phương áp dụng @thm:clfm-reciprocity và @thm:clfm-functorial cho chúng. Ở đó phép kiểm tra dấu của @ex:clfm-zhat-rec trở thành quy tắc: ánh xạ thuận nghịch gửi một phần tử đơn trị hóa đến Frobenius trên các mở rộng không phân nhánh.

Các chương về đối đồng điều của các idele và về luật thuận nghịch Artin chứng minh các tiên đề cho các nhóm các lớp idele của các trường số. Khi đó ánh xạ thuận nghịch toàn cục là ánh xạ thuận nghịch của một thành hệ lớp. Chương về định lý tồn tại và trường lớp Hilbert dùng định lý giới hạn chuẩn và @prop:clfm-lattice. Nó suy ra định lý iđêan chính từ quy tắc đồng cấu chuyển, phần 3 của @thm:clfm-functorial. Như @exr:clfm-zp cho thấy, các tiên đề không cho định lý tồn tại, nên chương đó cần thêm dữ kiện.

Chúng tôi không tìm thấy tích cup trên các nhóm Tate của Mathlib và cũng không tìm thấy thành hệ lớp nào trong đó [@mathlib2026]. Vì lý do này, các kết quả của chương không có bản tương ứng trong Lean.

## Sách khác

[@milne2020, Chapter II, Section 3] chứng minh định lý của Tate với cùng các giả thiết trên mọi nhóm con. [@milne2020, Chapter III, Sections 2 and 3] dựng ánh xạ bất biến và ánh xạ Artin địa phương cho các trường địa phương. Ở đó bất biến là một ánh xạ duy nhất trên hợp của các nhóm $H^2(L/K)$, và công thức đặc trưng của @prop:clfm-character-formula xuất hiện cho các trường địa phương.

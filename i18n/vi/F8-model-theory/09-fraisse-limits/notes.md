---
title: "Ghi chú"
source: content/F8-model-theory/09-fraisse-limits/notes.md
source_hash: "59998207"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1954, Fraïssé công bố bài báo của ông về việc mở rộng các tính chất của thứ tự sang các quan hệ [@fraisse1954]. Năm 1963, Erdős và Rényi viết về các đồ thị bất đối xứng [@erdosrenyi1963]. Năm 1964, Rado dựng đồ thị chữ số của Mục 9.1 và chứng minh rằng mỗi đồ thị đếm được là một đồ thị con cảm sinh của nó [@rado1964].

Năm 1971, Henson chỉ ra rằng đồ thị của Rado là siêu thuần nhất. Cũng trong bài báo ấy, với mỗi $p \geq 3$, ông dựng một đồ thị siêu thuần nhất phổ dụng không có đồ thị con đầy đủ có $p$ đỉnh [@henson1971].

Gurevich kể lại lịch sử của luật 0-1 [@gurevich2023]. Glebsky thông báo luật này tại Đại hội Toán học Quốc tế ở Moskva năm 1966. Năm 1969, ông công bố một chứng minh cùng với ba sinh viên của mình là Kogan, Liogonky và Talanov [@glebskii1969]. Fagin tìm ra luật này một cách độc lập và thông báo nó năm 1972, còn bài báo của ông được in năm 1976 [@fagin1976]. Chứng minh của Fagin dùng một lý thuyết đầy đủ mà ông ghi công cho Gaifman [@gaifman1964a].

Năm 1980, Lachlan và Woodrow tìm ra tất cả các đồ thị đếm được siêu thuần nhất [@lachlanwoodrow1980]. Cherlin tìm ra tất cả các đồ thị có hướng đếm được siêu thuần nhất [@cherlin1998]. Năm 2005, Kechris, Pestov và Todorcevic liên hệ các giới hạn với động lực học tôpô [@kechrispestovtodorcevic2005].

## Đi tiếp từ đây

Chương 12 chỉ ra rằng đồ thị ngẫu nhiên không ổn định. Tập F19, đang được lên kế hoạch, xét các lý thuyết đơn giản (simple theory), một lớp chứa lý thuyết của đồ thị ngẫu nhiên. Chương 11 của tập D7 xét giới hạn của các đồ thị dày, một khái niệm giới hạn khác.

Những công trình gần đây về câu hỏi trong Mục 9.7 chưa được bình duyệt, và không lập luận nào của chương này dùng đến chúng. Ngày 28 tháng 11 năm 2026, Carter đăng một bản thảo tuyên bố dựng được, với mỗi $k$, một đồ thị hữu hạn không có tam giác thỏa mãn các tiên đề mở rộng của các đồ thị không có tam giác cho $k$ đỉnh [@carter2026]. Ngày 16 tháng 12 năm 2026, Martinez Lockhart đăng một bản thảo tuyên bố rằng mỗi giới hạn Fraïssé của một lớp có phép hợp nhất tự do trong một ngôn ngữ hữu hạn chỉ gồm các ký hiệu quan hệ là giả hữu hạn [@martinezlockhart2026].

## Sách khác

- Một cách trình bày phép xây dựng của Fraïssé trong một giáo trình sau đại học [@hodges1993, Chương 7].
- Một phần trình bày ngắn về các giới hạn Fraïssé [@tentziegler2012, Mục 4.4].
- Một bài tổng quan về các cấu trúc siêu thuần nhất, cùng với sự phân loại chúng [@macpherson2011].
- Các bài giảng có danh sách các đồ thị siêu thuần nhất [@hubicka2019].
- Thư viện Mathlib có tuổi `FirstOrder.Language.age`, các lớp `FirstOrder.Language.IsFraisse`, tính duy nhất của giới hạn `FirstOrder.Language.IsFraisseLimit.nonempty_equiv`, và @thm:frai-age dưới tên `FirstOrder.Language.exists_countable_is_age_of_iff` [@mathlib2026].

---
title: "Ghi chú"
source: content/F9-forcing/07-chain-conditions/notes.md
source_hash: "1611dd91"
translator: agent
reviewed_by: ""
---

## Lịch sử

Paul Cohen đã dùng điều kiện xích đếm được trong những bài báo đầu tiên của ông về forcing [@cohen1963]. Năm 1963, Robert Solovay thay đổi hữu hạn giá trị $2^{\aleph_n}$ theo cùng cách này, và không lâu sau William Easton làm việc đó cho mọi bản số chính quy cùng một lúc [@kanamori2008; @easton1970]. Các tích của Mục 7.5 là công cụ chính trong công trình của Easton và trong bài báo của Solovay về các tập số thực đo được [@solovay1970]. Bài báo ấy dùng phép sụp của mọi bản số nhỏ hơn một bản số không đạt tới được, và phép sụp này được đặt tên theo Azriel Lévy.

Edward Marczewski chứng minh rằng các tích của các không gian tô pô bảo toàn tính chất mang tên Bronisław Knaster [@marczewski1947]. Ông đặt cùng câu hỏi ấy cho điều kiện xích đếm được. Đuro Kurepa chỉ ra rằng bình phương của một đường thẳng Suslin không thỏa mãn điều kiện này. Một bài tổng quan về sau kể lại câu chuyện đó [@rinot2014]. Paul Erdős và Alfred Tarski nghiên cứu các lực lượng có thể có của các phản xích vào năm 1943 [@erdostarski1943]. Các cây có nhiều nhánh được đặt tên theo Kurepa, và Jack Silver đã tìm ra mô hình không có các cây ấy [@silver1971a].

James Baumgartner, Leo Harrington và Eugene Kleinberg thêm một tập club vào trong một tập dừng trong một bài báo dài hai trang [@baumgartnerharringtonkleinberg1976]. Saharon Shelah đưa ra forcing thích đáng, và cuốn sách của ông [@shelah1998] vẫn là nguồn chính về đề tài này. Matthew Foreman, Menachem Magidor và Shelah nghiên cứu lớp rộng hơn gồm mọi poset bảo toàn các tập con dừng của $\omega_1$ [@foremanmagidorshelah1988].

## Đi tiếp từ đây

Chương 8 thay đổi các giá trị $2^\kappa$ tại nhiều bản số chính quy cùng một lúc. Chương ấy dùng @thm:pcar-product để tách poset tại mỗi bản số: một phần đóng ở trên và một phần có điều kiện xích ở dưới. Mục 9.4 trở lại với tính chất Knaster khi có tiên đề Martin, và Chương 9 cũng phát biểu tiên đề forcing thích đáng. Mục 11.8 dùng phép sụp Lévy của một bản số không đạt tới được xuống $\omega_1$ để xây dựng một mô hình trong đó mỗi tập số thực đều đo được.

## Sách khác

Cuốn sách [@kunen2011, Sections III.6, IV.7, V.1 and V.7] có các định lý chính của chương này với cùng các quy ước. Cuốn sách [@jech2003, Chapters 15 and 31] trình bày các điều kiện xích, các tích, phép sụp Lévy và forcing thích đáng. Trong cuốn sách ấy, “$\kappa$-đóng” cũng cho phép các dãy có độ dài $\kappa$. Theo cách nói của chúng ta, một poset $\kappa$-đóng của cuốn sách ấy là $\kappa^+$-đóng.

Mathlib có các kết quả về hợp của các tập nhỏ mà @thm:pcar-cc dùng, ví dụ `Set.countable_iUnion`, và có số thứ tự $\omega_1$ dưới tên `Ordinal.omega 1` [@mathlib2026]. Forcing trên một mô hình của ZFC thì chưa có trong thư viện này.

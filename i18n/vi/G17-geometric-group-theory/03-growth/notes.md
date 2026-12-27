---
title: "Ghi chú"
source: content/G17-geometric-group-theory/03-growth/notes.md
source_hash: "ef475660"
translator: agent
reviewed_by: ""
---

## Lịch sử

Švarc năm 1955 và Milnor năm 1968 nghiên cứu sự tăng trưởng của các nhóm cơ bản, để trả lời các câu hỏi về thể tích và độ cong [@svarc1955; @milnor1968]. Cùng năm 1968, Milnor và Wolf xét các nhóm giải được [@milnor1968b; @wolf1968]. Bass và Guivarc'h tìm ra bậc cho các nhóm lũy linh [@bass1972; @guivarch1973]. Năm 1983 Grigorchuk trả lời câu hỏi của Milnor về sự tăng trưởng nằm ở giữa [@grigorchuk1985; @grigorchuk2014, Section 3]. Còn @lem:grow-kronecker bắt nguồn từ Kronecker [@kronecker1857].

Gromov chứng minh định lý của ông năm 1981 [@gromov1981b]. Chứng minh của ông lấy một giới hạn của các không gian $(G, \frac1n d)$, như trong Mục 2.7. Tăng trưởng đa thức làm cho giới hạn này là một không gian hữu hạn chiều. Khi đó một định lý về nhóm các phép đẳng cự của một không gian như vậy cho tác động bằng các ma trận mà ta đã tìm được nhờ các hàm điều hòa. Van den Dries và Wilkie đơn giản hóa cách dựng giới hạn này bằng các siêu lọc [@vandendrieswilkie1984]. Năm 2010 Kleiner đưa ra chứng minh bằng các hàm điều hòa [@kleiner2010], với các ý tưởng của Colding và Minicozzi về hàm điều hòa trên đa tạp. Shalom và Tao đưa chứng minh này về một dạng hữu hạn [@shalomtao2010].

## Đi tiếp từ đây

Chương 4 nghiên cứu các nhóm hyperbolic. Chúng có tăng trưởng theo hàm mũ, hoặc là hữu hạn, hoặc là $\mathbb{Z}$ ảo. Chương 7 dùng bất đẳng thức trong chứng minh của @lem:grow-laplacian: một nhóm có tăng trưởng dưới hàm mũ là amenable. Toán tử $A$ mô tả một bước ngẫu nhiên trên $G$, và P4 xét các bước ngẫu nhiên. D8 xét các nhóm xấp xỉ, và A24 xét định lý của Breuillard, Green và Tao về chúng.

## Sách khác

Tao chứng minh định lý Gromov theo cách của chương này và bằng các nhóm xấp xỉ trong [@tao2014]. Druţu và Kapovich chứng minh nó bằng các nón tiệm cận [@drutukapovich2018]. De la Harpe viết về sự tăng trưởng và nhóm Grigorchuk trong [@delaharpe2000, Chapters VI to VIII], và Mann có một cuốn sách chỉ viết về sự tăng trưởng [@mann2011].

Mathlib có bổ đề Fekete với tên `Subadditive.tendsto_lim` và các nhóm lũy linh ảo với tên `Group.IsVirtuallyNilpotent` [@mathlib2026]. Ta không tìm thấy chứng minh nào của định lý Gromov ở đó.

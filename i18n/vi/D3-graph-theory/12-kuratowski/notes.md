---
title: "Ghi chú"
source: content/D3-graph-theory/12-kuratowski/notes.md
source_hash: "f3f6b144"
translator: agent
reviewed_by: ""
---

## Lịch sử

K. Kuratowski công bố định lý của ông năm 1930 [@kuratowski1930], với một chứng minh bằng ngôn ngữ tô pô phẳng. K. Wagner đưa ra dạng phát biểu bằng minor năm 1937 [@wagner1937]. C. Thomassen chứng minh năm 1980 rằng một đồ thị 3-liên thông khác $K_4$ có một cạnh mà phép co của nó giữ được tính 3-liên thông, và ông dùng điều đó cho một chứng minh ngắn [@thomassen1980]. Năm 1981 ông đưa ra ba chứng minh ngắn của định lý [@thomassen1981], và Mục 3 đi theo chứng minh dùng phép co.

I. Fáry chứng minh năm 1948 rằng các cạnh thẳng là đủ [@fary1948]. W. T. Tutte tìm ra cách vẽ theo trọng tâm năm 1963 [@tutte1963], trong một bài báo có tên "How to draw a graph". G. Demoucron, Y. Malgrange và R. Pertuiset công bố phép kiểm tra của họ năm 1964 [@demoucron1964], và J. Hopcroft và R. Tarjan đưa ra phép kiểm tra tuyến tính đầu tiên năm 1974 [@hopcroft1974]. Chứng minh của @thm:kur-dmp có trong [@bondymurty1976, Section 9.8].

Bài toán bốn màu có từ năm 1852. A. B. Kempe công bố một chứng minh năm 1879 [@kempe1879], và P. J. Heawood chỉ ra năm 1890 rằng chứng minh đó có một lỗ hổng [@heawood1890]. Cùng bài báo đó của Heawood chứng minh cận $H(g)$ cho các mặt. P. Wernicke tìm ra tập không tránh được của ông năm 1904 [@wernicke1904], và G. D. Birkhoff bắt đầu nghiên cứu các cấu hình khả quy năm 1913 [@birkhoff1913]. K. Appel và W. Haken hoàn thành chứng minh năm 1976 [@appel1977], và N. Robertson, D. Sanders, P. Seymour và R. Thomas đưa ra chứng minh thứ hai năm 1997 [@robertson1997]. G. Ringel và J. W. T. Youngs hoàn thành việc tính giống của $K_n$ năm 1968 [@ringel1968], điều này giải quyết bài toán của Heawood cho mọi mặt có giống $g \ge 1$. G. Gonthier và B. Werner hoàn thành chứng minh hình thức trong Coq năm 2005 [@gonthier2008].

## Đi tiếp từ đây

Các đồ thị phẳng tạo thành một họ đóng với minor có hai minor bị loại trừ. N. Robertson và P. Seymour chứng minh rằng mọi họ đóng với minor có một danh sách hữu hạn các minor bị loại trừ [@robertson2004]. Chẳng hạn, các đồ thị nằm trên một mặt cho trước có một danh sách như vậy, dù với mặt xuyến danh sách này dài và chưa được biết đầy đủ. D10 Lý thuyết đồ thị cấu trúc trình bày minor và định lý này.

Mục 7 dùng các hệ quay và nhận các mặt từ tô pô mà không chứng minh. Kệ G định nghĩa các mặt, và G5 Tô pô đại số chứng minh phép phân loại chúng: mỗi mặt đóng định hướng được là một mặt cầu với $g$ quai. F1, Chương 12 và F4 cho thấy cách các chứng minh được kiểm tra trong Lean, bối cảnh của Mục 8.

## Sách khác

[@diestel2017, Chapter 4] chứng minh định lý Kuratowski bằng phương pháp của Thomassen, và chứng minh các sự kiện về hình vẽ mà chương này phát biểu. [@bondymurty1976, Chapter 9] đưa ra phép kiểm tra tính phẳng của Mục 5 với chứng minh đầy đủ, và bài toán bốn màu.

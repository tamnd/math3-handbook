---
title: "Ghi chú"
source: content/T8-diophantine-approximation/10-thue-s-unit-equations/notes.md
source_hash: "3b4ccd9d"
translator: agent
reviewed_by: ""
---

## Lịch sử

Thue chứng minh tính hữu hạn cho các phương trình của ông vào năm 1909 [@thue1909]. Siegel cải tiến số mũ vào năm 1921 [@siegel1921a] và giải quyết bài toán về điểm nguyên trên các đường cong vào năm 1929 [@siegel1929]. Mahler thêm các lũy thừa của những số nguyên tố cho trước vào năm 1933 [@mahler1933]. Các cận tường minh đầu tiên là của Baker, cho $\sqrt[3]2$ vào năm 1964 [@baker1964] và cho mọi phương trình Thue vào năm 1968 [@baker1968b]. Győry chặn các nghiệm của phương trình phần tử $S$-khả nghịch vào năm 1979 [@gyory1979], còn Evertse chặn số nghiệm vào năm 1984 [@evertse1984]. Chứng minh của Mục 10.5 theo ý tưởng của Beukers và Schlickewei [@beukersschlickewei1996], không có phép đếm của họ. Định lý Bennett có từ năm 2001 [@bennett2001]. Evertse, Schlickewei và Schmidt xét nhiều số hạng vào năm 2002 [@evertseschlickeweischmidt2002].

Stothers chứng minh định lý về ba đa thức vào năm 1981 [@stothers1981], và Mason chứng minh nó vào năm 1984 [@mason1984]. Giả thuyết abc còn mở trong các tài liệu đã qua phản biện mà ta biết, với một ngoại lệ còn bị tranh cãi. Các bài báo của Mochizuki, in năm 2021 [@mochizuki2021], tuyên bố có một chứng minh. Năm 2018, Scholze và Stix giải thích vì sao họ thấy có một lỗ hổng trong đó [@scholzestix2018]. Mochizuki không đồng ý rằng có lỗ hổng. Tuyên bố này không được chấp nhận rộng rãi. Tính đến ngày 2026-12-25, một bản thảo tháng 12 năm 2026 cũng tuyên bố có một chứng minh [@openai2026ak]. Bản thảo này chưa qua phản biện.

## Đi tiếp từ đây

T4 xét các điểm nguyên trên các đường cong eliptic. Trong Mathlib [@mathlib2026], định lý Mason-Stothers là `Polynomial.abc`, và `Set.unit` là nhóm các phần tử $S$-khả nghịch.

## Sách khác

Sách của Evertse và Győry [@evertsegyory2015] viết về các phương trình phần tử khả nghịch, với các cận tường minh và các ứng dụng. Bombieri và Gubler [@bombierigubler2006, Chapters 5, 12 and 14] trình bày phương trình phần tử khả nghịch, giả thuyết abc và các mối liên hệ của nó. Tzanakis và de Weger [@tzanakisdeweger1989] cho thấy cách giải các phương trình Thue trong thực hành.

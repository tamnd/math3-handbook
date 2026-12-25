---
title: "Các kết quả mới hơn"
source: content/N20-geometric-measure-theory/12-simons-cone-bernstein/08-scon-recent.md
source_hash: "6f8501da"
translator: agent
reviewed_by: ""
---

Mục này phát biểu các kết quả mà không chứng minh. Với mỗi kết quả, ta nêu tình trạng công bố vào ngày 24 tháng 12 năm 2026. Một kết quả trong một bản thảo là một tuyên bố chưa được bình duyệt, và không có gì trong cuốn sách này phụ thuộc vào nó.

## Các siêu mặt ổn định và đầy đủ

Định lý Bernstein nói về các đồ thị, và các đồ thị là ổn định (@exr:scon-graphs-stable). Ta có thể thay “đồ thị” bằng “ổn định” không? Cho $M$ là một siêu mặt cực tiểu đầy đủ, liên thông của $\mathbb{R}^n$ với một trường pháp tuyến đơn vị, không nhất thiết được nhúng. *Đầy đủ* có nghĩa là mọi đường trắc địa của $M$ có thể kéo dài cho mọi giá trị của thời gian. Giả sử $M$ thỏa mãn bất đẳng thức ổn định @eq:scon-stability. Có phải $M$ nhất thiết là một siêu phẳng không?

- Với $n = 3$, câu trả lời là có. Do Carmo và Peng và, một cách độc lập, Fischer-Colbrie và Schoen đã chứng minh điều đó [@docarmopeng1979; @fischercolbrieschoen1980].
- Với $n = 4$, câu trả lời là có, theo Chodosh và Li [@chodoshli2024]. Họ đưa ra một chứng minh thứ hai [@chodoshli2023], và Catino, Mastrolia và Roncoroni đưa ra một chứng minh bằng một phép biến đổi bảo giác của mêtric [@catinomastroliaroncoroni2024].
- Với $n = 5$, câu trả lời là có, theo Chodosh, Li, Minter và Stryker, công bố năm 2026 [@chodoshlimintstryker2026].
- Với $n = 6$, một bản thảo của Mazet vào tháng 5 năm 2024 tuyên bố rằng câu trả lời là có [@mazet2024]. Ta không tìm thấy thông tin nào về việc nó được đăng trên một tạp chí.
- Với $n = 7$, một bản thảo của Hong, Li và Wang vào tháng 9 năm 2026, với phiên bản thứ tư vào ngày 24 tháng 12 năm 2026, tuyên bố rằng câu trả lời là có [@hongliwang2026].
- Với $n \ge 8$, câu trả lời là không. Nghiệm trong @rem:scon-nonaffine cho một phản ví dụ với $n = 9$, và các mặt trơn trong @fig:scon-foliation cho một phản ví dụ với $n = 8$. Chúng là biên của các tập cực tiểu hóa chu vi [@bombieri1969; @hardtsimon1985], nên chúng ổn định. Tích với các đường thẳng cho một phản ví dụ với mỗi $n$ lớn hơn.

Chỗ khó là diện tích. Nếu phần của $M$ trong một hình cầu bán kính $R$ có diện tích không quá $C R^{n-1}$ với mọi $R$, thì các ước lượng độ cong của Schoen, Simon và Yau cho câu trả lời với $n \le 6$ [@schoensimonyau1975]. @exr:scon-ssy xét một trường hợp đơn giản. Một tập cực tiểu hóa có một cận như vậy cho diện tích nhờ so sánh với hình cầu. Một siêu mặt ổn định đầy đủ thì không có sẵn một cận nào.

## Các điểm kỳ dị và các biến đổi nhỏ

Với $n = 8$, các điểm kỳ dị của các tập cực tiểu hóa có tồn tại, nhưng chúng hiếm. Hardt và Simon chứng minh cho các tập cực tiểu hóa trong $\mathbb{R}^8$ rằng một thay đổi nhỏ của dữ kiện biên làm mất các điểm kỳ dị [@hardtsimon1985]. Smale chứng minh kết quả tương ứng cho các lớp đồng điều trong các đa tạp có số chiều $8$, với một thay đổi nhỏ của mêtric [@smale1993]. Chodosh, Mantoulidis và Schulze mở rộng cả hai kết quả sang các số chiều $9$ và $10$, công bố năm 2026 [@chodoshmantoulidisschulze2026]. Một bản thảo của các tác giả này cùng với Wang vào tháng 6 năm 2025 tuyên bố kết quả cho số chiều $11$ [@chodoshmantoulidisschulzewang2025]. Tính tới tháng 12 năm 2026, theo những gì ta biết, các thay đổi nhỏ có thể làm mất các điểm kỳ dị trong mọi số chiều hay không vẫn là một câu hỏi mở.

## Hình dạng của tập kỳ dị

@thm:scon-regularity chặn số chiều của $\operatorname{sing} E$ bởi $n - 8$. Năm 1993, Simon chứng minh rằng tập kỳ dị của các đa tạp con cực tiểu trong một số lớp nhất định là khả trường [@simon1993]. Naber và Valtorta chứng minh rằng với một siêu mặt cực tiểu hóa, tập kỳ dị là $(n-8)$-khả trường, với một cận cho độ đo $\mathcal{H}^{n-8}$ của nó [@nabervaltorta2020]. Khái niệm tập khả trường ở đây là khái niệm của Chương 4.

Một nón tiếp xúc tại một điểm kỳ dị cô lập vẫn có thể có cả một đường thẳng gồm các điểm kỳ dị. Székelyhidi dựng các siêu mặt cực tiểu có một điểm kỳ dị cô lập mà nón tiếp xúc là một tích $C \times \mathbb{R}$ với một nón kỳ dị $C$ [@szekelyhidi2026]. Vậy nón tiếp xúc không cho thấy hình dạng của tập kỳ dị.

::: check chk:scon-recent
1. Vì sao nón trên $S^3 \times S^3$ không được tính là một phản ví dụ cho các siêu mặt đầy đủ?
2. Hãy đưa ra một siêu mặt cực tiểu ổn định đầy đủ trong $\mathbb{R}^{10}$ không phải là một siêu phẳng, nếu đã biết một siêu mặt như vậy trong $\mathbb{R}^8$.
3. Những kết quả nào trong mục này là bản thảo?
:::

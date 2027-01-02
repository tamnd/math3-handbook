---
title: "Mặt phẳng xạ ảnh hữu hạn, định lý Bruck-Ryser và mặt phẳng cấp 10"
source: content/G25-incidence-geometry-and-buildings/05-finite-planes/index.md
source_hash: "41f7168e"
translator: agent
reviewed_by: ""
---

Viết các điểm của một mặt phẳng hữu hạn thành các cột và các đường thẳng của nó thành các hàng, và đặt một ô đen ở chỗ một điểm nằm trên một đường thẳng. @fig:fnpl-matrix cho thấy kết quả cho mặt phẳng cấp $3$, với $13$ hàng và $13$ cột. Mỗi hàng có bốn ô đen, và hai hàng bất kỳ có chung đúng một cột. Toàn bộ mặt phẳng nằm trong hình này, nên mỗi câu hỏi về một mặt phẳng là một câu hỏi về một ma trận gồm các số 0 và số 1.

::: figure fig:fnpl-matrix {fig=g25-fnpl-matrix width=0.6}
Ma trận liên thuộc của mặt phẳng cấp $3$: ô đen nghĩa là điểm của cột nằm trên đường thẳng của hàng. Cột $x$ là lớp dư $x$ modulo $13$, và hàng $j$ là đường thẳng $D + j$ cho tập hiệu $D = \{0, 1, 3, 9\}$ của @sec:fnpl-singer. Mỗi hàng và mỗi cột có $4$ ô đen, và hai hàng bất kỳ, hoặc hai cột bất kỳ, có chung đúng một ô đen.
:::

Các Chương 1 đến 4 có nhiều mặt phẳng có tọa độ và một số mặt phẳng không có tọa độ. Chương này hỏi những cấp hữu hạn nào thực sự xuất hiện. Mỗi mặt phẳng hữu hạn đã biết có cấp là một lũy thừa của số nguyên tố. Đại số loại trừ một số cấp khác: định lý của Bruck và Ryser loại trừ $6$, $14$, $21$ và $22$, và nhiều cấp khác nữa. Định lý này không loại trừ $10$. Với cấp này, câu trả lời đến từ máy tính, sau hai mươi năm làm việc, và chương này nói máy tính đã làm gì và bạn phải tin vào điều gì.

Trên đường đi, ta gặp các công cụ của hình học hữu hạn. Đó là các trị riêng của ma trận, các oval và định lý Segre, các mặt phẳng cyclic của Singer và các số nhân của Hall, và mã của một mặt phẳng trên một trường có $p$ phần tử.

## Mục tiêu

Sau chương này, bạn có thể:

- tính toán với ma trận liên thuộc của một mặt phẳng, và đếm các điểm tuyệt đối của một phép đối cực;
- dùng định lý của Bruck và Ryser để quyết định định lý này có loại trừ một cấp cho trước hay không;
- chứng minh rằng mỗi oval của một mặt phẳng trên một trường có cấp lẻ là một cônic, và tìm hạch của một oval khi cấp chẵn;
- dựng các mặt phẳng cyclic từ các trường theo cách của Singer, và dùng các số nhân để loại trừ các mặt phẳng cyclic của một số cấp;
- tính số chiều và trọng số nhỏ nhất của mã của một mặt phẳng, và giải thích cuộc tìm kiếm mặt phẳng cấp $10$;
- chứng minh rằng với mỗi cấp $2$, $3$ và $4$, có đúng một mặt phẳng.

## Kiến thức cần có

Chương này dùng các tiên đề của một [[projective-plane|mặt phẳng xạ ảnh]] và các số đếm của @thm:rpp-counts: một mặt phẳng cấp $n$ có $n^2 + n + 1$ điểm và $n^2 + n + 1$ đường thẳng, với $n + 1$ điểm trên mỗi đường thẳng. Các phép cộng tuyến được hiểu như trong @def:pmap-collineation. Từ đại số tuyến tính, chương dùng [[spectral-decomposition|phân tích phổ]] của một ma trận đối xứng (@thm:spectral-real), và trên các số nguyên, chương dùng [[smith-normal-form|dạng chuẩn Smith]] (@thm:snf-smith). Từ lý thuyết nhóm, chương dùng [[burnside-lemma|bổ đề Burnside]] (@thm:act-burnside). Từ lý thuyết số, chương dùng các số nguyên tố là tổng hai bình phương (@thm:ufd-two-squares). Từ A5, chương dùng các [[finite-field|trường hữu hạn]] (@thm:ffld-existence) và nhóm cyclic các phần tử khả nghịch của chúng (@prop:ffld-generators). Từ G2, chương dùng các mục tiêu xạ ảnh (@thm:pmap-frame) và cônic $xz = y^2$ (@thm:pmap-conic-normal-form). Từ Chương 1, chương dùng bộ bài của @prop:plax-deck.

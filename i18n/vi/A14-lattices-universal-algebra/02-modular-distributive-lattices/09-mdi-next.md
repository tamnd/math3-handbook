---
title: "Dàn tự do và các luật khác"
source: content/A14-lattices-universal-algebra/02-modular-distributive-lattices/09-mdi-next.md
source_hash: "a98ac5f4"
translator: agent
reviewed_by: ""
---

Mục này phát biểu các kết quả mà không chứng minh. Mỗi kết quả đánh dấu một chỗ mà các phương pháp của chương này dừng lại.

Dàn môđula tự do trên ba phần tử sinh là hữu hạn. Dedekind đã mô tả nó, và nó có $28$ phần tử [@dedekind1900; @burrissankappanavar1981, Recent Developments and Open Problems, Section 3]. Vậy ta có thể quyết định những luật nào trong ba biến đúng trong mọi dàn môđula.

Các dàn tự do không có thêm luật nào thì cần một phương pháp khác. Whitman đưa ra một quy tắc đệ quy quyết định $s \le t$ với hai hạng thức dàn $s$ và $t$. Ví dụ, $s_1 \wedge s_2 \le t_1 \vee t_2$ đúng trong dàn tự do khi và chỉ khi một trong bốn bất đẳng thức đơn giản hơn sau đây đúng: $s_1 \le t_1 \vee t_2$, $s_2 \le t_1 \vee t_2$, $s_1 \wedge s_2 \le t_1$ hoặc $s_1 \wedge s_2 \le t_2$. Ông cũng chứng minh rằng mỗi phần tử có một hạng thức ngắn nhất, duy nhất nếu không kể đến các luật giao hoán và kết hợp [@whitman1941].

Với các dàn môđula, nói chung không có quy tắc như vậy. Freese chứng minh rằng không có thuật toán nào quyết định được những luật nào trong năm biến đúng trong mọi dàn môđula. Burris và Sankappanavar thuật lại kết quả này và dẫn một bản tóm tắt năm 1979 của Freese [@burrissankappanavar1981, Recent Developments and Open Problems, Section 3]. Bài báo năm 1980 của ông có tên *Free modular lattices* [@freese1980].

Chứng minh của @thm:mdi-prime-ideal dùng bổ đề Zorn. Halpern và Lévy chứng minh rằng trường hợp riêng của các đại số Boole không kéo theo tiên đề chọn [@halpernlevy1971]. Vậy trường hợp đó yếu hơn tiên đề chọn đầy đủ.

Các số Dedekind tăng rất nhanh. Vào tháng 4 năm 2023, hai nhóm đã tìm ra giá trị
$$ d(9) = 286386577668298411128469151667598498812366 $$
bằng các phép tính lớn. Jäkel đăng bản thảo của ông ngày 3 tháng 4 năm 2023, và một tạp chí đã công bố nó sau đó trong năm 2023 [@jakel2023]. Van Hirtum và sáu đồng tác giả đăng bản thảo của họ ngày 6 tháng 4 năm 2023 [@vanhirtum2023]. Hai giá trị trùng nhau.

@sec:ltc-next đã nêu các bước tiếp theo của cuốn sách. Chương 3 bàn đến phần bù: nó nghiên cứu các dàn phân phối trong đó mỗi phần tử có một phần bù, tức là các đại số Boole của F2.

::: check chk:mdi-next

1. Kết quả nào của chương này cho thấy dàn môđula tự do trên ba phần tử sinh không phân phối?
2. Có bao nhiêu hàm Boole đơn điệu của $9$ biến không phải hàm hằng?
:::

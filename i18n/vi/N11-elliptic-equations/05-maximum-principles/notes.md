---
title: "Ghi chú"
source: content/N11-elliptic-equations/05-maximum-principles/notes.md
source_hash: "fc879f9a"
translator: agent
reviewed_by: ""
---

## Lịch sử

Hopf chứng minh nguyên lý cực đại mạnh cho các toán tử tổng quát vào năm 1927, trong một bài báo dài sáu trang [@hopf1927b]. Nguyên lý này chỉ cần các hệ số bị chặn, và phép so sánh của ông trong một vành vẫn là chứng minh thường dùng. Ông công bố bổ đề về đạo hàm theo pháp tuyến vào năm 1952 [@hopf1952]. Định lý Bernstein năm 1915 nói rằng một đồ thị cực tiểu trên toàn mặt phẳng là phẳng [@bernstein1915].

Phép phản xạ qua các mặt phẳng di động có nguồn gốc trong hình học. Alexandrov dùng nó để chứng tỏ rằng một mặt đóng được nhúng có độ cong trung bình hằng là một mặt cầu [@alexandrov1962]. Serrin đưa nó vào phương trình vi phân năm 1971. Ông chứng minh khẳng định của @exr:emx-serrin, khẳng định này xuất phát từ một câu hỏi về dòng chảy của một chất lỏng trong một ống [@serrin1971]. Gidas, Ni và Nirenberg chứng minh @thm:emx-moving-planes năm 1979 và đưa ra nhiều trường hợp khác [@gidas1979]. Berestycki và Nirenberg thay việc nghiên cứu biên bằng nguyên lý cho các miền nhỏ [@berestyckinirenberg1991]. Chứng minh của chúng tôi theo hai ông. Coffman tìm ra các nghiệm không xuyên tâm trong một hình vành khăn [@coffman1984].

## Đi tiếp từ đây

Trong Chương 6, cận của @prop:emx-bound loại số hạng có $\sup |u|$ khỏi các ước lượng Schauder, và điều này cho nghiệm của bài toán Dirichlet với $c \ge 0$. Chương 8 thay số $\pi^2$ của @ex:emx-threshold bằng trị riêng chính của $L$: nguyên lý cực đại đúng khi và chỉ khi trị riêng này dương. Chương 10 chứng minh một nguyên lý cực đại trong đó $f$ chỉ xuất hiện qua chuẩn của nó trong $L^n$. Trong Chương 11, các hàm so sánh ở biên chặn gradient của nghiệm của một phương trình tựa tuyến tính.

Hệ số trôi có thể lớn đến đâu? Với $n \ge 3$, điều kiện $b \in L^\infty$ trong @thm:emx-weak-solutions có thể thay bằng $b \in L^n(U)$. Điều kiện $b \in L^2(U)$ là không đủ. Cho $n \ge 3$, $\kappa > n - 2$ và $b = \kappa x / |x|^2$ trong hình cầu đơn vị. Khi đó $u = 1 - |x|^{\kappa - n + 2}$ thỏa mãn $-\Delta u + b \cdot \nabla u = 0$ với $x \ne 0$. Nó thuộc $H_0^1(B_1)$, nó là một nghiệm yếu đối với các hàm thử trong $C_c^\infty(B_1)$, và nó khác $0$. Ở đây $|b| = \kappa / |x|$ thuộc $L^q$ với mọi $q < n$.

## Sách khác

[@gilbargtrudinger2001, Chương 3] là tài liệu chuẩn cho các toán tử ở dạng không divergence. Sách này có cận gradient của @exr:emx-cube. Nguyên lý cho nghiệm yếu, với cùng hàm thử, nằm trong [@gilbargtrudinger2001, Mục 8.1]. Nguyên lý yếu và nguyên lý mạnh chiếm vài trang trong [@evans2010, Mục 6.4], và các Mục 9.3 và 9.5 ở đó có phép lặp và các mặt phẳng di động. Cuốn sách của Han và Lin [@hanlin2011, Chương 2] thêm nhiều cận tiên nghiệm, và các dạng của nguyên lý cho các miền mỏng và các miền nhỏ.

Mathlib có nguyên lý môđun cực đại cho các hàm chỉnh hình và tiêu chuẩn đạo hàm cấp hai cho các hàm một biến [@mathlib2026]. Vào lúc viết, chúng tôi không tìm thấy ở đó nguyên lý cực đại nào cho các toán tử eliptic. @exr:emx-lean-maximum là một bước đầu tiên.

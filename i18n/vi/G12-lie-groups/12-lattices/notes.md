---
title: "Ghi chú"
source: content/G12-lie-groups/12-lattices/notes.md
source_hash: "6e91923f"
translator: agent
reviewed_by: ""
---

## Lịch sử

Việc rút gọn có trước các nhóm Lie. Nó bắt đầu với các dạng toàn phương: một cơ sở $v_1, \dots, v_n$ của một dàn cho dạng $\sum_{i,j} \langle v_i, v_j \rangle x_ix_j$, và một cơ sở tốt cho các hệ số nhỏ. Lagrange và Gauss xét hai biến, và Hermite xét $n$ biến vào khoảng năm 1850 [@hermite1851]. Minkowski lấy các dàn điểm và các vật thể lồi làm chủ đề của một cuốn sách, hình học của các số [@minkowski1896]. Sách [@cassels1997] và cuốn T2 của bộ sách này tiếp tục từ đó.

Năm 1945, Siegel chứng minh định lý giá trị trung bình [@siegel1945b], và một năm sau Mahler công bố bài báo có tiêu chuẩn của ông [@mahler1946]. Macbeath và Rogers trở lại định lý giá trị trung bình năm 1958 [@macbeathrogers1958]. Năm 1962, Borel và Harish-Chandra chứng minh rằng các điểm nguyên của một nhóm nửa đơn trên $\mathbb{Q}$ là một dàn [@borelharishchandra1962]. Họ và, trong cùng năm đó, Mostow và Tamagawa [@mostowtamagawa1962] chứng minh tiêu chuẩn compact mà Godement đã phỏng đoán. Trong @thm:mahl-siegel và @thm:mahl-mahler, ta đi theo thứ tự hiện đại thông thường: trước hết là việc rút gọn cơ sở, rồi đến tiêu chuẩn.

## Nghiên cứu gần đây

Không gian $X_n$ giờ là một công cụ chính của lý thuyết số, vì các câu hỏi về số nguyên trở thành các câu hỏi về quỹ đạo. Oppenheim phỏng đoán rằng một dạng toàn phương không suy biến và không xác định dấu theo ít nhất ba biến nhận các giá trị khác không nhỏ tùy ý tại các điểm nguyên, trừ khi nó là một bội của một dạng có hệ số hữu tỉ. Margulis chứng minh điều này bằng cách nghiên cứu các quỹ đạo của $SO(2, 1)$ trong $X_3$ [@margulis1989]. @lem:mahl-closed-orbit là trường hợp ngoại lệ: với một dạng nguyên, quỹ đạo là đóng.

Mục 12.8 có một điều tương tự cho hai số cùng một lúc. Giả thuyết Littlewood nói rằng $\inf_q q\,\lVert q\alpha \rVert\,\lVert q\beta \rVert = 0$ với mọi số thực $\alpha$ và $\beta$. Đây là một mệnh đề về các quỹ đạo của một nhóm ma trận đường chéo trong $X_3$. Einsiedler, Katok và Lindenstrauss chứng minh rằng tập các ngoại lệ $(\alpha, \beta)$ có số chiều Hausdorff $0$ [@einsiedlerkatoklindenstrauss2006]. Bản thân giả thuyết vẫn còn mở. Trái lại, các số xấp xỉ kém không hiếm: chúng lập thành một tập có số chiều Hausdorff đầy đủ. Dani dùng một định lý thuộc loại này của Schmidt cho các ma trận để chỉ ra rằng các quỹ đạo bị chặn là một tập lớn [@dani1985].

## Sách khác

Cuốn sách chuẩn về các dàn trong nhóm Lie là [@raghunathan1972], và [@margulis1991] trình bày các nhóm nửa đơn. [@einsiedlerward2011] dùng các không gian $X_2$ và $\mathrm{Heis}/\Gamma$ trong lý thuyết ergodic, với một chương về liên phân số và một chương về dòng trắc địa. Hình học hyperbolic của $\mathcal{F}$ thuộc về cuốn G2, và các dòng trên $X_n$ thuộc về cuốn X8.

Mathlib có miền $\mathcal{F}$ là `ModularGroup.fd`, và phần 1 của @thm:mahl-modular là `ModularGroup.exists_smul_mem_fd` [@mathlib2026]. Nó có đối thể tích của một nhóm con là `MeasureTheory.covolume`. Nó không có các tập Siegel, tiêu chuẩn Mahler hay định lý giá trị trung bình Siegel.

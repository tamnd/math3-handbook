---
title: "Gödel: AC và GCH đúng trong L"
source: content/F9-forcing/03-choice-gch-in-l/index.md
source_hash: "2d7caffb"
translator: agent
reviewed_by: ""
---

Có bao nhiêu số thực? Cantor hỏi liệu bản số không đếm được nhỏ nhất $\aleph_1$ có phải là câu trả lời không. Trong sáu mươi năm, không ai biết giả thuyết continuum của ông có thể bị bác bỏ hay không. Năm 1938, Gödel chỉ ra rằng không thể, nếu các tiên đề của lý thuyết tập hợp phi mâu thuẫn. Chứng minh của ông là một câu chuyện về ngày sinh. @fig:gchl-opening cho thấy cảnh cuối của câu chuyện.

::: figure fig:gchl-opening {fig=f9-gchl-opening width=0.95}
Các tầng của $\mathbf{L}$ đến $\omega_1$ và xa hơn. Mỗi tầng $L_\alpha$ với $\alpha$ đếm được là một tập đếm được, nên nó thiếu một số thực nào đó, và các số thực mới (các chấm) xuất hiện ở những tầng đếm được sau đó. Chương này chỉ ra rằng không có số thực mới nào xuất hiện ở $\omega_1$ hay muộn hơn, nếu $\mathbf{V} = \mathbf{L}$. Vậy có đúng $\aleph_1$ số thực.
:::

Chương 2 đã dựng vũ trụ xây dựng được $\mathbf{L}$ và chỉ ra rằng ZF đúng trong đó. Trong chương này, ta xem xét kỹ thứ tự của phép dựng ấy. Thứ tự này trả lời những câu hỏi mà các tiên đề để ngỏ: tiên đề chọn, giả thuyết continuum suy rộng, và một bài toán của Suslin về đường thẳng thực.

Mục 3.1 hỏi một số thực xuất hiện khi nào. Mục 3.2 xếp mọi tập của $\mathbf{L}$ vào một danh sách, và điều này chứng minh tiên đề chọn trong $\mathbf{L}$. Mục 3.3 có công cụ chính, bổ đề cô đặc: một phần nhỏ của một tầng là một bản sao của một tầng nhỏ. Mục 3.4 chứng minh GCH trong $\mathbf{L}$, và Mục 3.5 nói từ đó suy ra gì về các chứng minh từ các tiên đề. Mục 3.6 tìm một danh sách các phỏng đoán, mỗi phỏng đoán là một tập đếm được, và danh sách này dùng được cho mỗi tập con của $\omega_1$. Mục 3.7 dùng danh sách này để dựng một đường thẳng trông giống đường thẳng thực mà không khả li. Mục 3.8 thêm một tập con của $\omega_1$ vào $\mathbf{L}$. Trong Mục 3.9, một chương trình sắp thứ tự 65536 tập đầu tiên.

## Mục tiêu

Sau chương này bạn có thể:

- so sánh hai tập xây dựng được theo tầng, công thức và tham số;
- chứng minh tiên đề chọn và GCH với giả thiết $\mathbf{V} = \mathbf{L}$;
- áp dụng phép co cho một mô hình con đếm được của $L_{\omega_2}$, và tìm ảnh của $\omega_1$ và của các tập con của $\omega_1$;
- giải thích định lý Gödel khẳng định điều gì về các chứng minh trong ZFC, và không khẳng định điều gì;
- phát biểu nguyên lý kim cương và dùng nguyên lý này trong một phép dựng có độ dài $\omega_1$;
- dựng một cây Aronszajn trong ZFC và một cây Suslin từ $\Diamond$, và biến một đường thẳng Suslin thành một cây Suslin và ngược lại.

## Kiến thức cần có

Bạn cần Chương 2, trước hết là câu $\sigma$ của @thm:cstr-recognition. Từ Chương 1, bạn cần phép co (@lem:absm-collapse) và các mô hình con sơ cấp đếm được (@sec:absm-elementary-submodels). Từ F2, bạn cần định lý Löwenheim-Skolem đi xuống (@thm:lsk-downward). Từ F3, bạn cần bản số, độ đồng cuối, tập club và tập dừng (@def:club-stationary).

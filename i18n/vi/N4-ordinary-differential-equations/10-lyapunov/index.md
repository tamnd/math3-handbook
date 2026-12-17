---
title: "Ổn định và hàm Lyapunov"
source: content/N4-ordinary-differential-equations/10-lyapunov/index.md
source_hash: "94175d9d"
translator: agent
reviewed_by: ""
---

Một con lắc tắt dần đung đưa qua lại với biên độ ngày càng nhỏ, và dừng lại ở vị trí treo thẳng xuống. Ta không giải được phương trình của nó, nhưng ta thấy được vì sao nó dừng lại: ma sát lấy đi năng lượng, và trạng thái duy nhất có năng lượng nhỏ nhất là trạng thái nghỉ ở điểm thấp nhất. @fig:lyap-opening cho thấy điều này. Quỹ đạo cắt các đường mức của năng lượng theo hướng vào trong, và năng lượng giảm về $0$. Chương này biến lập luận đó thành một phương pháp. Một hàm giảm dọc theo các nghiệm gần một điểm cân bằng chứng minh rằng điểm cân bằng đó ổn định, và thường chứng minh rằng nó hút các nghiệm ở gần. Ta không bao giờ tính một nghiệm nào.

::: figure fig:lyap-opening {fig=n4-lyap-opening width=1.0}
Con lắc tắt dần $x_1' = x_2$, $x_2' = -\sin x_1 - \frac14 x_2$ xuất phát từ điểm $(0, 1.9)$. Trái: quỹ đạo (màu nhấn) và các đường mức $E = 0.25, 0.75, 1.25, 1.75$ của năng lượng $E = \frac12 x_2^2 + 1 - \cos x_1$. Phải: $E$ dọc theo nghiệm. Vì $\dot E = -\frac14 x_2^2$, năng lượng giảm, và nó nằm ngang trong một khoảnh khắc mỗi lần quỹ đạo cắt trục $x_1$.
:::

Aleksandr Lyapunov đưa ra những hàm như vậy trong luận án năm 1892 của ông [@lyapunov1992]. Chương 9 quyết định tính ổn định từ tuyến tính hóa, khi các trị riêng của nó nằm ngoài trục ảo. Phương pháp của Lyapunov vẫn dùng được khi chúng nằm trên trục ảo, và nó cho các vùng nằm trong miền hút của một điểm cân bằng, chứ không chỉ các lân cận nhỏ. Với các hệ tuyến tính, một hàm Lyapunov bậc hai tồn tại mỗi khi gốc tọa độ ổn định tiệm cận, và phương trình Lyapunov tính ra nó. Nguyên lý bất biến LaSalle [@lasalle1960] chứng minh sự hút khi hàm chỉ giảm theo nghĩa yếu, như với con lắc. Các hệ gradient và các hệ Hamilton có sẵn một hàm Lyapunov tự nhiên. Định lý Chetaev chứng minh tính không ổn định bằng một hàm tăng.

## Mục tiêu

Sau chương này bạn có thể:

- định nghĩa các điểm cân bằng ổn định, ổn định tiệm cận và không ổn định, và quyết định chúng cho các hệ tuyến tính trong mặt phẳng;
- tính đạo hàm $\dot V$ dọc theo các nghiệm, và chứng minh tính ổn định và tính ổn định tiệm cận bằng một hàm Lyapunov;
- tìm một vùng nằm trong miền hút từ một tập mức dưới, và ước lượng miền hút trên một lưới;
- giải phương trình Lyapunov $A^{\mathsf T} P + PA = -Q$, và dùng nó để chứng minh tính ổn định tiệm cận từ tuyến tính hóa;
- chứng minh nguyên lý bất biến LaSalle và dùng nó khi $\dot V$ triệt tiêu trên một tập lớn hơn điểm cân bằng;
- dùng hàm $V$ của một hệ gradient và hàm Hamilton $H$ của một hệ Hamilton để quyết định tính ổn định;
- chứng minh tính không ổn định bằng định lý Chetaev.

## Kiến thức cần có

Từ Chương 3, bạn cần dòng (@def:exu-flow) và tính chất nhóm của nó (@thm:exu-flow), các tập bất biến (@def:exu-invariant), các tích phân đầu (@def:exu-first-integral) và sự kiện một nghiệm cực đại bị chặn tồn tại với mọi thời gian (@thm:exu-blowup). Từ Chương 4, bạn cần tính liên tục của dòng (@prop:dep-flow-continuous), và từ Chương 2 hàm mũ ma trận và sự phân loại các hệ tuyến tính trong mặt phẳng (@thm:lsys-classification). Từ A1, bạn cần các ma trận xác định dương và các tiêu chuẩn của chúng (@thm:positive-definite-tests). Từ N2, bạn cần quy tắc dây chuyền và tiêu chuẩn đạo hàm cấp hai (@thm:second-derivative-test-rn). Chương 9 có ích nhưng không bắt buộc: ta nhắc lại bằng lời định lý của nó về các điểm cân bằng hút.

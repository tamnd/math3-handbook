---
title: "Định lý không nén được của Gromov"
source: content/G16-symplectic-geometry/10-non-squeezing/index.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Một đám bụi trong một không gian pha chuyển động theo dòng của một hệ cơ học. Đám bụi thay đổi hình dạng và giữ nguyên thể tích. Trong một không gian pha có bốn chiều trở lên, điều này có vẻ là một hạn chế yếu, vì một tập có thể tích cho trước có thể trở nên dài theo một hướng và mảnh theo các hướng khác. @fig:nsqz-needle so sánh hai ánh xạ tuyến tính của một hình cầu. Ánh xạ thứ nhất giữ nguyên thể tích, và nó đặt hình cầu vào trong một hình trụ mảnh. Ánh xạ thứ hai còn giữ nguyên dạng symplectic, và nó không làm được điều đó.

::: figure fig:nsqz-needle {fig=g16-nsqz-needle width=0.95}
Hình cầu đơn vị của $\mathbb{R}^4$, màu xanh lam, và hình trụ $\{ |z_1| < \frac25 \}$, màu xám. (a) Mặt phẳng $(q_1, q_2)$ trước khi dùng ánh xạ. (b) Cùng mặt phẳng đó sau ánh xạ $(z_1, z_2) \mapsto (\frac25z_1, \frac52z_2)$, một ánh xạ giữ nguyên thể tích. Ảnh nằm trong hình trụ. (c) Mặt phẳng $(q_1, p_1)$ sau ánh xạ $q_1 \mapsto \frac25q_1$, $p_1 \mapsto \frac52p_1$, một ánh xạ giữ nguyên $\omega_0$. Hình chiếu của ảnh dài và đi ra khỏi đĩa.
:::

Năm 1985 Gromov chứng minh rằng không ánh xạ symplectic nào, tuyến tính hay không, làm được điều mà ánh xạ thứ nhất làm. Một hình cầu chỉ đặt vừa vào một hình trụ dựng trên một đĩa của mặt phẳng $(q_1, p_1)$ nếu bán kính của nó nhiều nhất là bằng bán kính của đĩa. Đây là một bước ngoặt của ngành này. Trước đó người ta biết rất ít về câu hỏi liệu các ánh xạ symplectic có một hình học riêng, hay chúng chỉ là các ánh xạ giữ nguyên thể tích với thêm vài phương trình.

Chương này có một chứng minh đầy đủ, và đó là chứng minh dài nhất của cuốn sách. Chứng minh không dùng các đường cong chỉnh hình. Nó tìm một quỹ đạo đóng của một hàm trong hình trụ, và tìm được quỹ đạo này như một điểm tới hạn của tác dụng trên một không gian các vòng.

Ba câu hỏi dẫn dắt ta. Số nào không đổi dưới các ánh xạ symplectic và hữu hạn với một hình trụ có thể tích vô hạn? Làm thế nào để chứng minh rằng một hàm có một quỹ đạo đóng, khi ta chỉ biết giá trị lớn nhất của nó và miền mà nó sống trên đó? Và điều gì vẫn còn có thể, nếu ta bỏ một trong các giả thiết? Chương này trả lời từng câu hỏi.

## Đường đi qua chương

@sec:nsqz-opening thử nén một hình cầu bằng các dòng và nói một chứng minh phải làm được gì. @sec:nsqz-theorem phát biểu định lý, cùng với các hệ quả đầu tiên và hai cách đi vòng qua nó. @sec:nsqz-curves trình bày lập luận của Gromov trong một trang. Lập luận này dựa trên một định lý về các mặt cầu chỉnh hình mà Chương 9 phát biểu mà không có chứng minh đầy đủ.

Sau đó chứng minh đầy đủ bắt đầu. @sec:nsqz-periodic-orbits thay mặt cầu bằng một quỹ đạo đóng. @sec:nsqz-loops chuyển quỹ đạo thành một điểm tới hạn của một hàm trên các tổng Fourier hữu hạn. @sec:nsqz-extension thay đổi hàm Hamilton ở xa, để hàm này có dạng của một yên ngựa, và gom mọi hằng số của chứng minh vào một danh sách. @sec:nsqz-linking tìm điểm tới hạn bằng một lập luận tôpô, và @sec:nsqz-limit cho số các số hạng Fourier tiến tới vô cực.

@sec:nsqz-packing phát biểu những gì đã biết về nhiều hình cầu trong một hình cầu, và về một hình cầu di chuyển qua một cái lỗ.

Nếu bạn chỉ muốn theo mạch chính, hãy đọc hai mục đầu rồi đọc từ @sec:nsqz-periodic-orbits đến @sec:nsqz-limit. Chứng minh không dùng @sec:nsqz-curves và @sec:nsqz-packing.

## Mục tiêu

Sau chương này bạn có thể:

- phát biểu định lý không nén được, và nói định lý cấm những ánh xạ nào và cho phép những ánh xạ nào;
- suy ra nó từ một định lý về các quỹ đạo đóng, với một hàm tăng chậm trên một hình cầu;
- viết tác dụng của một vòng theo các hệ số Fourier, và tính gradient của nó;
- giải thích một lập luận móc nối, và dùng bậc của một ánh xạ để chứng minh rằng hai tập chuyển động cắt nhau;
- đi từ các quỹ đạo xấp xỉ đến một quỹ đạo, với các cận không phụ thuộc vào số chiều;
- quyết định với các bán kính cho trước xem cận theo thể tích hay cận của hai hình cầu cấm một phép xếp.

## Kiến thức cần có

Từ Chương 1 ta dùng định lý tuyến tính (@thm:slin-nonsqueezing), từ Chương 2 là vi phôi symplectic đưa một điểm đến một điểm khác (@thm:darb-transitive), và từ Chương 3 là các trường Hamilton. Chỉ @sec:nsqz-curves dùng Chương 9 (@thm:jhol-spheres-exist, @thm:jhol-monotonicity).

Từ các cuốn khác ta dùng một hàm bậc thang trơn (@lem:pou-step), các nghiệm toàn cục và sự phụ thuộc trơn của các phương trình vi phân (@prop:exu-linear-growth, @cor:dep-ck) và bậc của một ánh xạ giữa các mặt cầu (@thm:cell-degree-properties). Phần giới hạn cần định lý Arzelà và Ascoli (@thm:asc-arzela-ascoli) và tính trù mật của các tổng lượng giác (@cor:sw-trigonometric).

Các dấu là các dấu của cả cuốn sách. Ta viết $z = q + ip$, $\omega_0 = \sum_j dq_j \wedge dp_j$ và $\lambda = \sum_j p_j \, dq_j$. Trường của $H$ là $X_H = -i\nabla H$. Vậy dòng của $\pi|z|^2$ là $e^{-2\pi it}z$, và nó chạy theo chiều kim đồng hồ trong mỗi mặt phẳng $(q_j, p_j)$. Các hình cầu và các hình trụ là mở.

---
title: Ghi chú
source: content/N10-dynamical-systems/06-circle-homeomorphisms/notes.md
source_hash: "54d37f59"
translator: agent
reviewed_by: ""
---

## Lịch sử

Poincaré gặp các ánh xạ đường tròn trong phần thứ ba của bản chuyên khảo của ông về các đường cong xác định bởi phương trình vi phân [@poincare1885]. Một dòng trên mặt xuyến không có điểm cân bằng có một đường cong đóng mà mọi đường cong tích phân đều cắt qua, và ánh xạ trở về lên đường cong này là một đồng phôi đường tròn. Poincaré định nghĩa độ quay trung bình của nó, chứng minh rằng độ quay này không phụ thuộc vào điểm xuất phát, và chỉ ra rằng nó hữu tỉ đúng khi có một đường cong tích phân đóng. Với một số vô tỉ, ông chứng minh rằng các quỹ đạo được sắp thứ tự như các quỹ đạo của một phép quay, và ông hỏi liệu tập giới hạn của một quỹ đạo có luôn là cả đường tròn không.

Denjoy trả lời câu hỏi này năm 1932 [@denjoy1932]. Ông chứng minh rằng câu trả lời là có khi ánh xạ trở về có đạo hàm với biến phân bị chặn, và ông dựng một ánh xạ $C^1$ có một khoảng lang thang, với nó câu trả lời là không. Chứng minh của @thm:rotn-denjoy theo ý tưởng của ông là so sánh các đạo hàm của $f^q$ tại các điểm của các cung cho tới một lần trở về gần nhất.

Arnold quay lại các ánh xạ đường tròn năm 1961 [@arnold1961], trong bài báo mở đầu công trình của ông về các mẫu số nhỏ. Ông nghiên cứu họ $x \mapsto x + \omega + \varepsilon \sin 2\pi x$ và vẽ các miền có số quay hữu tỉ mà ngày nay được gọi là lưỡi Arnold. Ông chứng minh rằng một ánh xạ giải tích gần một phép quay, có số quay Diophantus, thì liên hợp giải tích với phép quay đó. Herman bỏ được điều kiện gần cho các ánh xạ trơn trong một bản chuyên khảo dài [@herman1979]. Yoccoz hoàn thiện bức tranh trong những năm 1980, với điều kiện số học chính xác và với các ánh xạ có điểm tới hạn [@demelo1993]. Tại $K = 1$ cầu thang của họ Arnold là đầy đủ: Świątek chứng minh rằng các tham số có số quay vô tỉ có độ dài $0$ [@swiatek1988].

Định lý ba khoảng cách do Steinhaus phỏng đoán. Vera Sós, Stanisław Świerczkowski và những người khác chứng minh nó vào khoảng năm 1958 [@swierczkowski1958], và từ đó nó đã có nhiều chứng minh.

## Đi tiếp

Chương 5 gặp lại đường tròn, dưới dạng đường tròn bất biến sinh ra trong một rẽ nhánh Neimark-Sacker, và ánh xạ trên đường tròn đó có một số quay. Họ Arnold là mô hình đơn giản nhất của một bộ dao động cưỡng bức, và các lưỡi của nó xuất hiện lại ở bất cứ nơi nào hai nhịp tương tác với nhau, từ tim tới các mạch điện tử. Chương 11 chứng minh rằng một phép quay vô tỉ là ergodic duy nhất: mọi quỹ đạo ở trong một cung một phần thời gian bằng độ dài của cung đó. Cùng với @thm:rotn-poincare, điều đó cũng đúng với mọi đồng phôi đường tròn có số quay vô tỉ. Các liên phân số của @sec:rotn-link-t1 trở lại trong các mẫu số nhỏ của lý thuyết Kolmogorov, Arnold và Moser cho các ánh xạ xoắn của Chương 12.

## Sách khác

[@devaney2003] trình bày các đồng phôi đường tròn, số quay và định lý Denjoy ở mức của chương này, với họ Arnold làm ví dụ. [@strogatz2018, Section 8.6] nghiên cứu các dòng trên mặt xuyến và sự khóa nhịp của hai bộ dao động ghép với nhau, với nhiều ứng dụng. [@demelo1993, Chapter I] là chuyên khảo tham khảo: nó chứng minh định lý Denjoy, định lý Yoccoz cho các ánh xạ có điểm tới hạn và các kết quả về độ trơn của phép liên hợp.

Mathlib có các phép nâng của ánh xạ đường tròn bậc $1$ dưới dạng kiểu `CircleDeg1Lift`, với số tịnh tiến `CircleDeg1Lift.translationNumber`, tức số $\rho(F)$ của @def:rotn-rotation-number [@mathlib2026]. `translationNumber_conj_eq` là @prop:rotn-conjugacy cho các phép nâng, `translationNumber_pow` cho $\rho(F^n) = n\rho(F)$, và `translationNumber_eq_of_dist_bounded` nói rằng hai phép nâng có các phép lặp luôn cách nhau một khoảng bị chặn thì có cùng số tịnh tiến, như trong @exr:rotn-semiconjugate-rho. `translationNumber_eq_rat_iff` là phần thứ nhất của @thm:rotn-rational, và `translationNumber_mono` là phần thứ nhất của @prop:rotn-continuity. @exr:rotn-lean dùng `translationNumber_translate`. Phân loại của Poincaré và định lý Denjoy chưa có trong Mathlib.

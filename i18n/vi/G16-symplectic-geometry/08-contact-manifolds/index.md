---
title: "Đa tạp tiếp xúc và định lý Gray"
source: content/G16-symplectic-geometry/08-contact-manifolds/index.md
source_hash: "69fd2cae"
translator: agent
reviewed_by: ""
---

Một chiếc giày trượt băng lướt dọc theo lưỡi của nó và không bao giờ trượt ngang. Dù vậy, người trượt vẫn có thể đưa chiếc giày sang một bên: tiến về bên trái, tiến về bên phải, rồi lùi lại theo cùng cách đó. @fig:cntc-skate cho thấy một động tác như vậy với bốn cung. Tại mỗi thời điểm, các vận tốc mà mặt băng cho phép tạo thành một mặt phẳng trong không gian của mọi vị trí. Các mặt phẳng này xoay từ điểm này sang điểm khác, và chúng xoay nhiều đến mức không mặt nào có thể đi theo chúng. Một trường mặt phẳng như vậy là một *cấu trúc tiếp xúc*.

::: figure fig:cntc-skate {fig=g16-cntc-skate width=1.0}
(a) Đường đi của một chiếc giày trượt trên băng. Hai cung đầu, màu xanh lam, đi tới, và hai cung cuối, màu cam và nét đứt, đi lùi. Các đoạn ngắn cho thấy lưỡi giày. Chiếc giày kết thúc ở bên trái điểm xuất phát và chỉ theo cùng một hướng như lúc đầu. (b) Góc $\theta$ của lưỡi giày trong động tác này.
:::

Các cấu trúc tiếp xúc sống trong các số chiều lẻ, còn các dạng symplectic sống trong các số chiều chẵn. Hai lý thuyết cần đến nhau. Mức của một hàm năng lượng trong một không gian pha thường mang một dạng tiếp xúc, và khi đó chuyển động trên mức là dòng của một trường vectơ do dạng này xác định.

Ba câu hỏi dẫn dắt chương này. Phần nào của một dạng tiếp xúc thuộc về các mặt phẳng, và phần nào thuộc về dòng? Các cấu trúc tiếp xúc ở gần nhau có trông giống nhau không? Dòng có luôn có một quỹ đạo đóng không? Hai câu hỏi đầu có câu trả lời đầy đủ. Câu hỏi thứ ba là một giả thuyết của Weinstein, và ta chỉ chứng minh nó cho một số ví dụ.

@sec:cntc-opening tính động tác của chiếc giày trượt. @sec:cntc-forms định nghĩa các dạng tiếp xúc và các trường Reeb của chúng, với dòng trắc địa là ví dụ chính. @sec:cntc-symplectization nối các dạng tiếp xúc với các dạng symplectic theo cả hai chiều, và tìm các quỹ đạo đóng của một ellipsoid. @sec:cntc-darboux chỉ ra rằng các dạng tiếp xúc không có bất biến địa phương. @sec:cntc-gray chứng minh định lý Gray: một đường các cấu trúc tiếp xúc trên một đa tạp đóng đến từ một phép đẳng luân. @sec:cntc-legendrian nghiên cứu các đường cong tiếp xúc với các mặt phẳng, và @sec:cntc-overtwisted dùng chúng để phân biệt hai cấu trúc tiếp xúc. @sec:cntc-weinstein phát biểu giả thuyết.

## Mục tiêu

Sau chương này bạn có thể:

- kiểm tra rằng một 1-dạng là một dạng tiếp xúc, và tìm trường Reeb của nó;
- nhận ra một siêu mặt kiểu tiếp xúc, và tìm các đường đặc trưng đóng trên các mặt cầu và các ellipsoid;
- di chuyển một cấu trúc tiếp xúc bằng dòng của một hàm Hamilton tiếp xúc;
- dùng định lý Gray, và nói được vì sao nó nói về các mặt phẳng chứ không nói về các dạng;
- vẽ hình chiếu front của một nút Legendre, và đọc hai số của nó từ các điểm lùi và các điểm bắt chéo.

## Kiến thức cần có

Ta dùng các đường đặc trưng của các siêu mặt (@prop:hflw-characteristics), phương pháp Moser (@sec:darb-moser), định lý Darboux (@thm:darb-darboux), các lân cận Weinstein (@thm:lagr-weinstein) và các dạng liên thông (@sec:redu-stages). Từ G4 ta dùng định lý Frobenius (@prop:frb-form-criterion), các dòng (@thm:vff-flow-box) và bậc của một ánh xạ (@def:drc-degree).

Các dấu là các dấu của cả cuốn sách: $\omega_0 = \sum_i dq_i \wedge dp_i$ và $\omega(X_H, \cdot) = dH$. Dạng $\lambda = \sum_i p_i \, dq_i$ có $d\lambda = -\omega_0$. Dạng tiếp xúc chuẩn là $dz - \sum_i p_i \, dq_i$, nên đạo hàm của nó là $\omega_0$.

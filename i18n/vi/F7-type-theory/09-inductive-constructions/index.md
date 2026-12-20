---
title: "Phép tính các cấu trúc quy nạp"
source: content/F7-type-theory/09-inductive-constructions/index.md
source_hash: "3219258e"
translator: agent
reviewed_by: ""
---

Chương 7 kết thúc với phép tính các cấu trúc, và Chương 8 thêm các kiểu quy nạp vào Lean từng khai báo một. Chương này ghép hai thứ đó thành một hệ quy tắc duy nhất, chính là lý thuyết mà nhân của Coq và của Lean kiểm tra. @fig:cic-opening cho thấy mỗi quy tắc cùng với chương nơi nó xuất hiện lần đầu.

::: figure fig:cic-opening {fig=f7-cic-opening width=1.0}
Các quy tắc của phép tính các cấu trúc quy nạp. Các quy tắc cho biến, λ và phép áp dụng đến từ phép tính có kiểu đơn giản của Chương 2, còn quy tắc cho Π và quy tắc chuyển đổi đến từ Chương 7. Các loại cùng với cấp của chúng đến từ F4, và các quy tắc cho kiểu quy nạp cùng hàm đệ quy nguyên thủy của chúng đến từ Chương 8. Các hằng và các bước δ là mới trong chương này.
:::

Chương này phát biểu các quy tắc, liệt kê các điều kiện mà nhân kiểm tra trên một khai báo, so sánh hàm đệ quy nguyên thủy với các điểm bất động có canh của Coq, và phát biểu siêu lý thuyết. Gói Go `examples/F7/cic` là một nhân nhỏ kiểm tra các hạng thức và in ra từng phán đoán cùng từng bước chuyển đổi, và Lean 4.36.0 kiểm tra cùng các ví dụ đó. Mục cuối cùng cho thấy những gì các quy tắc còn để ngỏ trong Lean.

## Mục tiêu

Sau chương này, bạn có thể:

- phát biểu các quy tắc định kiểu của phép tính này, với các loại, các hằng và quy tắc chuyển đổi của nó;
- kiểm tra các điều kiện trên một khai báo quy nạp, và quy một kiểu tương hỗ hay lồng về một kiểu thông thường;
- so sánh một hàm đệ quy nguyên thủy với một điểm bất động có canh;
- phát biểu tính bảo toàn kiểu qua rút gọn, tính hợp lưu, tính chuẩn hóa và tính quyết định được, và nói mỗi tính chất cần gì;
- theo dõi vết của một nhân qua β, δ, ι và η;
- chỉ ra chỗ mà đẳng thức định nghĩa trong Lean thôi có tính bắc cầu.

## Kiến thức cần có

Từ Chương 7 bạn cần các hệ kiểu thuần (@def:dept-pts), phép chuyển đổi (@def:dept-conversion) và phép tính các cấu trúc cùng tính chuẩn hóa của nó (@thm:dept-coc-sn). Từ Chương 8 bạn cần các khai báo quy nạp (@def:indt-declaration), tính dương ngặt (@def:indt-positive), hàm đệ quy nguyên thủy và các quy tắc ι (@def:indt-recursor), và việc biên dịch các định nghĩa đệ quy (@prop:indt-compile). Từ F4 bạn cần các vũ trụ của Lean (@sec:typ-universes).

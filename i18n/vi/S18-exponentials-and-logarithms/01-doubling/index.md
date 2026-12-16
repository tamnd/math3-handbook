---
title: "Hạt gạo trên bàn cờ: nhân đôi"
source: content/S18-exponentials-and-logarithms/01-doubling/index.md
source_hash: "3fb7a75d"
translator: agent
reviewed_by: ""
---

Một câu chuyện cổ kể về người đã nghĩ ra cờ vua. Nhà vua thích trò chơi này và muốn ban thưởng. Người đó xin gạo: một hạt trên ô thứ nhất của bàn cờ, hai hạt trên ô thứ hai, bốn hạt trên ô thứ ba, và trên mỗi ô gấp đôi số gạo trên ô liền trước. Nhà vua bật cười vì một mong muốn nhỏ như vậy. Trên bàn cờ có bao nhiêu gạo?

::: figure fig:dbl-opening {fig=s18-dbl-opening width=1}
Gạo trên bàn cờ. (a) Số hạt gạo trên 16 ô đầu tiên, và ô cuối cùng với $2^{63}$ hạt. Màu của một ô càng đậm khi số chữ số của số hạt trên ô đó càng nhiều. (b) Số hạt trên mười ô đầu tiên dưới dạng các cột. Mỗi cột cao gấp đôi cột liền trước.
:::

Hàng thứ nhất của bàn cờ chứa $1 + 2 + 4 + \dots + 128 = 255$ hạt, chưa tới một chén. Hàng thứ hai bắt đầu với 256 hạt và kết thúc với 32 768 hạt. Riêng ô cuối cùng đã chứa nhiều gạo hơn lượng gạo cả thế giới trồng được trong hai thế kỷ. Nhân đôi trông chậm lúc đầu, rồi lớn vượt khỏi mọi hình vẽ. Trong chương này ta đếm chính xác số gạo, và ta nghiên cứu những đại lượng tăng lên, hoặc giảm đi, theo cùng một hệ số ở mỗi bước.

::: note {for=teachers}
@sec:dbl-chessboard đếm số gạo và chứng minh $1 + 2 + \dots + 2^{n-1} = 2^n - 1$ bằng cách nhân đôi tổng. @sec:dbl-growth-factor định nghĩa hệ số tăng và giá trị ban đầu, và chứng minh rằng các tỉ số bằng nhau cho dạng $a \cdot b^n$. @sec:dbl-halving làm điều tương tự cho sự suy giảm, và chỉ ra rằng một đại lượng bị chia đôi liên tục sẽ xuống dưới mọi mức nhưng không bao giờ bằng 0. @sec:dbl-linear so sánh phép cộng với phép nhân và chứng minh bất đẳng thức Bernoulli. @sec:dbl-back-in-time cho đồng hồ chạy ngược với số mũ âm, và kết thúc bằng một câu hỏi mà Chương 2 trả lời. Mọi số mũ trong chương này đều là số tự nhiên hoặc số nguyên.
:::

## Mục tiêu

Sau chương này bạn có thể:

1. tính độ lớn của một đại lượng nhân đôi, và tổng $1 + 2 + 4 + \dots + 2^{n-1}$;
2. nhận ra sự tăng trưởng và suy giảm theo hàm mũ trong một bảng nhờ các tỉ số bằng nhau, và viết quy tắc $a \cdot b^n$;
3. đổi một phần trăm tăng hay giảm thành một hệ số tăng hay một hệ số giảm;
4. chứng minh rằng một đại lượng tăng theo một hệ số cố định $b > 1$ sẽ vượt qua mọi đại lượng tăng thêm một lượng cố định;
5. dùng số mũ âm cho quá khứ, và thay đổi độ dài của một bước.

## Kiến thức cần có

Từ S15, Chương 1, bạn cần lũy thừa với số mũ nguyên và các quy tắc của chúng (@thm:exp-laws-integers), và ký hiệu khoa học. Từ S9, Chương 7 và 8, bạn cần hệ số nhân của một sự thay đổi phần trăm và lãi kép. Từ S14 bạn cần hàm số bậc nhất và đồ thị của chúng.

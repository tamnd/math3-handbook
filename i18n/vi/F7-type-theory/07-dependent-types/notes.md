---
title: Ghi chú
source: content/F7-type-theory/07-dependent-types/notes.md
source_hash: "4a2079a8"
translator: agent
reviewed_by: ""
---

## Lịch sử

Kiểu phụ thuộc đi vào việc kiểm tra chứng minh cùng với Automath, ngôn ngữ mà de Bruijn khởi đầu ở Eindhoven năm 1967 [@debruijn1970]. Martin-Löf đặt các kiểu Π và kiểu Σ của chương này làm lõi của một lý thuyết về toán học kiến thiết [@martinlof1975; @martinlof1984]. Lý thuyết đầu tiên của ông có một kiểu của mọi kiểu, và Girard chỉ ra rằng nó mâu thuẫn [@girard1972]. Lý thuyết năm 1975 thay vào đó bằng một dãy các vũ trụ, cách làm mà Lean đi theo.

Coquand và Huet ghép các kiểu phụ thuộc của Automath với lượng từ phi vị từ của Hệ F trong phép tính các cấu trúc [@coquand1988]. Barendregt đặt tám hệ vào tám đỉnh của khối lập phương λ [@barendregt1991]. Berardi và Terlouw đưa ra dạng tổng quát với các loại, tiên đề và quy tắc, như Barendregt thuật lại trong bài tổng quan của ông, bài này cũng chứng minh các tính chất của @lem:dept-pts-basic cho mọi hệ kiểu thuần [@barendregt1992].

Chuẩn hóa bằng tính giá trị bắt đầu với Berger và Schwichtenberg, những người chuẩn hóa các hạng thức có kiểu đơn giản bằng một phép ngược của phép tính giá trị [@berger1991]. Coquand dùng các giá trị có bao đóng và bước đọc ngược để kiểm tra phép chuyển đổi trong một lý thuyết kiểu phụ thuộc [@coquand1996], cũng là cách làm của bộ kiểm tra trong chương này. Hai chế độ của kiểm tra kiểu hai chiều trở nên phổ biến nhờ phép suy luận kiểu cục bộ của Pierce và Turner [@pierce2000]. Dunfield và Krishnaswami tổng quan phương pháp này, cùng tính đúng đắn và tính đầy đủ của nó [@dunfield2021].

## Đi tiếp từ đây

Chương 8 thêm các kiểu quy nạp như `Nat` và `Vec`, và Chương 9 ghép chúng với phép tính các cấu trúc. Chương 10 nghiên cứu các vũ trụ của Lean, Chương 11 nghiên cứu kiểu đồng nhất, và Chương 12 nghiên cứu nhân kiểm tra của Lean và đẳng thức định nghĩa của nó.

## Sách khác

[@nederpelt2014] leo khối lập phương λ từng đỉnh một, với các phép suy dẫn viết đầy đủ. [@barendregt1992] chứng minh đầy đủ lý thuyết của các hệ kiểu thuần.

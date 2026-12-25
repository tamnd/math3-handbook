---
title: "Ghi chú"
source: content/F9-forcing/05-forcing-theorem/notes.md
source_hash: "94fd540a"
translator: agent
reviewed_by: ""
---

## Lịch sử

Trong dạng forcing đầu tiên của Cohen, các tập mới được cho bởi các hạng thức của một ngôn ngữ đặc biệt, với các lượng từ cho mỗi giai đoạn của một hệ phân cấp giống như hệ phân cấp các tập xây dựng được của Gödel [@cohen1963; @cohen1966]. Quan hệ cưỡng bức được định nghĩa trong $M$ cho ngôn ngữ này. Dana Scott đề xuất ký hiệu $\Vdash$ vào năm 1963, cùng với điều khoản riêng cho phủ định: $p$ cưỡng bức $\neg \varphi$ nếu không có điều kiện mạnh hơn nào cưỡng bức $\varphi$. Solomon Feferman đưa vào dạng mà trong đó một điều kiện cưỡng bức những gì đúng trong mọi mở rộng generic của nó, sai khác một phép phủ định kép [@kanamori2008]. Đây là quan hệ của @def:fnam-forces.

Tháng 9 năm 1965, Robert Solovay kể với Scott ý tưởng của mình là gán cho mỗi công thức một giá trị trong một đại số Boole đầy đủ. Sau đó hai người phát triển các mô hình giá trị Boole, mỗi người làm việc độc lập [@kanamori2008; @scott1967]. Với các mô hình này, không cần đến ngôn ngữ đặc biệt nữa, và phép đệ quy đi theo hạng của các tên. Petr Vopěnka có một cách tiếp cận tương tự ở Praha [@kanamori2008]. Joseph Shoenfield đưa ra các tên đơn giản cho các thứ tự bộ phận với bộ lọc generic trong các bài giảng của ông ở Los Angeles năm 1967 [@shoenfield1971]. Các chứng minh trong chương này thuộc loại đó.

## Đi tiếp từ đây

Chương 6 thêm nhiều số thực bằng $\operatorname{Fn}(\omega_2^M \times \omega, 2)$. Chương đó đếm các tên đẹp để tìm continuum, và dùng các giá trị có thể có của một tên (@lem:fnam-decide) để chỉ ra rằng các bản số vẫn là bản số. Chương đó cũng cho các tự đẳng cấu của poset tác động lên các tên, và nhận được một mô hình trong đó tiên đề chọn sai. Trong Chương 9, chính poset cũng có một tên, và forcing được lặp lại. Mục 12.4 biến các giá trị Boole của Mục 5.8 thành một mô hình có các phần tử là tất cả các tên.

Nếu $M$ là $L_\alpha$ với một $\alpha$ đếm được và $c \notin M$, thì $M[c]$ có một tập không xây dựng được trong $M[c]$, vì $M[c]$ có cùng các số thứ tự với $M$. Vậy tiên đề về tính xây dựng được sai trong mô hình này.

## Sách khác

Cuốn sách [@kunen2011, Sections IV.2 and IV.5] gần với chương này nhất. Quan hệ $\Vdash^*$ trong cuốn đó có cùng các điều khoản cho đẳng thức và quan hệ thuộc. Cuốn sách [@jech2003, Chapter 14] chứng minh định lý forcing bằng các mô hình giá trị Boole. Timothy Chow giải thích các ý tưởng cho những người đọc chưa biết lý thuyết tập hợp [@chow2009]. Justin Moore cho thấy cách dùng forcing để chứng minh các định lý của ZFC [@moore2026].

Mathlib không có forcing hay mở rộng generic của các mô hình của lý thuyết tập hợp. Thư viện này có các kiểu `PSet` và `ZFSet` cho các tập, và lời giải của @exr:fnam-lean dùng kiểu thứ hai [@mathlib2026]. Jesse Han và Floris van Doorn đã chứng minh trong Lean 3 rằng giả thuyết continuum độc lập với ZFC, bằng các mô hình giá trị Boole [@han2020].

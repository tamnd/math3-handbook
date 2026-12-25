---
title: "Ghi chú"
source: content/N20-geometric-measure-theory/12-simons-cone-bernstein/notes.md
source_hash: "cef95914"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bernstein chứng minh định lý của ông cho các hàm hai biến vào năm 1915, như một ứng dụng của một kết quả về các mặt có độ cong không dương [@bernstein1915]. Fleming đưa ra một chứng minh mới vào năm 1962 bằng các nón cực tiểu hóa [@fleming1962]. De Giorgi đạt tới $m = 3$ vào năm 1965 [@degiorgi1965], và Almgren đạt tới $m = 4$ vào năm 1966 [@almgren1966]. Simons tìm ra đồng nhất thức của ông và chứng minh định lý với $m \le 7$ vào năm 1968, và ông chứng minh rằng nón trên $S^3 \times S^3$ là ổn định [@simons1968]. Một năm sau, Bombieri, De Giorgi và Giusti chứng minh rằng nón này có diện tích nhỏ nhất, và họ dựng đồ thị trên $\mathbb{R}^8$ không phải là một siêu phẳng [@bombieri1969]. Định lý Moser cho các gradient bị chặn có từ năm 1961 [@moser1961].

Federer chứng minh cận $n - 8$ cho tập kỳ dị vào năm 1970 [@federer1970]. Lawson nghiên cứu các mặt có tính đối xứng dưới dạng các đường cong có trọng số, và chứng minh rằng một số nón khác nữa cũng có diện tích nhỏ nhất [@lawson1972]. Schoen, Simon và Yau tìm ra các cận cho độ cong của các siêu mặt ổn định vào năm 1975 [@schoensimonyau1975]. Chứng minh ngắn của @thm:scon-simons có từ năm 2009 [@dephilippispaolini2009].

## Đi tiếp từ đây

N34 xét biến phân bậc hai trong một không gian cong, nơi độ cong Ricci xuất hiện, và tìm các mặt cực tiểu có chỉ số cho trước. G44 dùng các siêu mặt ổn định để nghiên cứu các đa tạp có độ cong vô hướng dương. G3, Chương 11 có các ví dụ về mặt cực tiểu trong $\mathbb{R}^3$.

## Sách khác

[@giusti1984] xét các nón cực tiểu và bài toán Bernstein trong phần thứ hai của nó, và [@maggi2012] xét các tập có chu vi nhỏ nhất. [@simon1983a] làm việc với dòng và varifold. [@coldingminicozzi2011] là một giáo trình về các mặt cực tiểu với tính ổn định là một chủ đề chính. Mathlib không có diện tích của các đa tạp con và không có các tập có chu vi hữu hạn [@mathlib2026], nên ở đây chỉ @exr:scon-lean có một chứng minh hình thức.

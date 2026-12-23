---
title: Ghi chú
source: content/N5-complex-analysis/07-argument-principle/notes.md
source_hash: "9c6594ed"
translator: agent
reviewed_by: ""
---

## Lịch sử

Cauchy đã đếm các nghiệm của một phương trình bên trong một đường cong đóng vào những năm 1830, bằng phép tính thặng dư và phép tính chỉ số của ông. Phép đếm bằng tích phân của $f'/f$ là cùng ý tưởng đó dưới dạng của @thm:argp-argument-principle.

Eugène Rouché nghiên cứu cùng câu hỏi cho chuỗi Lagrange, chuỗi viết một nghiệm của $z = a + t \varphi(z)$ dưới dạng một chuỗi lũy thừa theo $t$. Trong công trình năm 1862 của mình, ông chứng minh rằng nếu $|g| < |f|$ trên một đường cong đóng thì $f$ và $f + g$ có cùng số không điểm bên trong nó [@rouche1862]. Ông cần điều này để quyết định chuỗi cho nghiệm nào của phương trình.

Adolf Hurwitz chứng minh định lý của mình năm 1889, trong một bài báo về các không điểm của hàm Bessel [@hurwitz1889]. Ông tìm các không điểm của hàm Bessel như giới hạn của các không điểm của những đa thức hội tụ tới các hàm đó. Năm 1895 kỹ sư Aurel Stodola hỏi ông khi nào mọi nghiệm của một đa thức thực có phần thực âm, một câu hỏi đến từ việc điều khiển tua bin. Hurwitz trả lời bằng các định thức của @thm:argp-routh-hurwitz [@hurwitz1895]. Edward Routh đã tìm ra một quy tắc tương đương năm 1877 bằng cách đếm với các dãy Sturm.

Harry Nyquist làm việc về các bộ khuếch đại có phản hồi tại Phòng thí nghiệm Bell Telephone. Năm 1932 ông đưa ra quy tắc của @thm:argp-nyquist [@nyquist1932]. Quy ước dấu của ông cho vòng phản hồi khác, nên ông phát biểu quy tắc với điểm $1$ thay cho $-1$. Gábor Szegő chứng minh năm 1924 rằng các không điểm đã co giãn của các tổng riêng của $e^z$ tiến tới đường cong của @eq:argp-szego [@szego1924]. Delves và Lyness biến các tổng lũy thừa của @thm:argp-power-sums thành một chương trình năm 1967 [@delveslyness1967]. Họ cắt một đĩa lớn thành các đĩa nhỏ hơn cho đến khi mỗi phần chứa ít không điểm, như trong @exr:argp-delves-lyness.

## Đi tiếp từ đây

Chương 9 dùng @prop:argp-univalent-derivative để chứng tỏ rằng các ánh xạ đơn diệp là bảo giác tại mỗi điểm. Chương 10 dùng @cor:argp-univalent-limits để chứng tỏ rằng giới hạn của các ánh xạ trong chứng minh định lý ánh xạ Riemann là đơn diệp. Chương 11 đếm các không điểm của hàm nguyên trong các đĩa lớn bằng công thức Jensen, một tích phân của $\log |f|$ gần với nguyên lý acgumen. Chương 13 áp dụng @thm:argp-argument-principle cho một hình bình hành chu kỳ và chứng tỏ rằng một hàm eliptic nhận mỗi giá trị số lần bằng số cực điểm của nó.

## Sách khác

[@ahlfors1979, Chapter 4] chứng minh nguyên lý acgumen cho chu trình, định lý Rouché và dạng địa phương của @thm:argp-local-form. [@steinshakarchi2003, Chapter 3] trình bày nguyên lý acgumen, định lý Rouché và định lý ánh xạ mở với các chu tuyến “đồ chơi”.

Trong Mathlib [@mathlib2026], đạo hàm lôgarit là `logDeriv`, với `logDeriv_mul` và `logDeriv_comp`. Định lý ánh xạ mở là `AnalyticAt.eventually_constant_or_nhds_le_map_nhds` tại một điểm và `AnalyticOnNhd.is_constant_or_isOpen` trên một miền, như trong @exr:argp-lean. Định lý `AnalyticOnNhd.eq_const_of_re_eq_const` nói rằng một hàm có phần thực là hằng trên một miền thì là hằng. Số nghiệm của một đa thức bị chặn bởi bậc của nó trong `Polynomial.card_roots'`. Nguyên lý acgumen, định lý Rouché và định lý Hurwitz chưa có trong Mathlib.

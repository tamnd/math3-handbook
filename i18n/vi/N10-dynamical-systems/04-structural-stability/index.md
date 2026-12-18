---
title: Ổn định cấu trúc
source: content/N10-dynamical-systems/04-structural-stability/index.md
source_hash: "4ff66fa6"
translator: agent
reviewed_by: ""
---

Hệ $x' = 1 - x^2$, $y' = xy$ có hai điểm yên ngựa, tại $(-1, 0)$ và $(1, 0)$, và đoạn thẳng nối chúng là một quỹ đạo rời một điểm yên ngựa và đi vào điểm yên ngựa kia. Thêm một hằng số $\varepsilon$ vào phương trình thứ hai, như trong @fig:sst-opening. Với mọi $\varepsilon \ne 0$, dù nhỏ đến đâu, quỹ đạo rời điểm yên ngựa thứ nhất trượt qua điểm yên ngựa thứ hai, cách nó $\pi\varepsilon$ ở giữa đường. Chân dung pha đã thay đổi, và các quỹ đạo trước kia kết thúc phía trên điểm yên ngựa thứ hai thì nay kết thúc phía dưới nó. Không thể tin một mô hình có một quỹ đạo như vậy, vì mọi hệ số đo được đều sai một chút. Những hệ nào giữ nguyên chân dung pha dưới mọi thay đổi nhỏ?

::: figure fig:sst-opening {fig=n10-sst-opening panels=3 width=1.0}
Hệ $x' = 1 - x^2$, $y' = xy + \varepsilon$ với hai điểm yên ngựa của nó (các chấm), đa tạp không ổn định của điểm yên ngựa bên trái (màu nhấn) và đa tạp ổn định của điểm yên ngựa bên phải (nét đứt). Các đường thẳng đứng $x = -1$ và $x = 1$ là các đường phân lưu còn lại: đa tạp ổn định của điểm yên ngựa bên trái và đa tạp không ổn định của điểm yên ngựa bên phải. (b) Với $\varepsilon = 0$ chúng trùng nhau thành một đường nối yên ngựa. (a) Với $\varepsilon = -0.15$ và (c) với $\varepsilon = 0.15$ đường nối bị đứt, và các quỹ đạo màu xám giữa các nhánh đi về hai phía khác nhau của điểm yên ngựa bên phải.
:::

Chương này trả lời câu hỏi đó cho các ánh xạ và các dòng có số chiều thấp. Một hệ là ổn định cấu trúc khi mọi hệ gần nó, với các đạo hàm cũng gần, đều liên hợp với nó. Điều kiện đầu tiên mang tính địa phương: các điểm bất động hyperbolic còn tồn tại qua các thay đổi nhỏ, như ánh xạ co của Chương 2 cho thấy một lần nữa. Với điều kiện đó ta chứng minh rằng các vi phôi của một khoảng có các điểm bất động hyperbolic là ổn định. Ánh xạ con mèo của mặt xuyến và các ánh xạ giãn của đường tròn có vô hạn điểm tuần hoàn, và chúng cũng ổn định. Ánh xạ con mèo ổn định nhờ ánh xạ co Hartman-Grobman trong một không gian các ánh xạ tuần hoàn. Các ánh xạ giãn liên hợp với $x \mapsto dx$, qua một phép liên hợp dựng từ các chữ số nhị phân. Với các dòng trên mặt, định lý Andronov, Pontryagin và Peixoto cho các điều kiện: các điểm cân bằng và các quỹ đạo tuần hoàn hyperbolic, không có đường nối yên ngựa và không có sự hồi quy nào khác. Các hệ Morse-Smale mở rộng các điều kiện này cho mọi số chiều. Chúng ổn định theo định lý Palis và Smale, nhưng chúng không phải là các hệ ổn định duy nhất.

## Mục tiêu

Sau chương này bạn có thể:

- tính khoảng cách $C^1$ của hai ánh xạ, và giải thích vì sao khoảng cách $C^0$ quá yếu cho tính ổn định;
- chứng minh rằng một điểm bất động hyperbolic còn tồn tại qua các thay đổi $C^1$ nhỏ, ước lượng nó dịch chuyển bao xa, và theo dõi nó trong một họ;
- chứng minh rằng một vi phôi tăng của một khoảng có các điểm bất động hyperbolic là ổn định cấu trúc;
- đếm các điểm tuần hoàn của ánh xạ con mèo và tính chu kỳ của nó trên một lưới $N \times N$, như trong @alg:sst-cat-period;
- chứng minh rằng ánh xạ con mèo là ổn định cấu trúc và giãn cách, và rằng các đường ổn định và không ổn định của nó là trù mật;
- chứng minh rằng một ánh xạ giãn của đường tròn liên hợp với $x \mapsto dx$, và tính phép liên hợp bằng @alg:sst-circle-conjugacy;
- quyết định một dòng phẳng có thể ổn định cấu trúc hay không, dựa vào các điểm cân bằng, các quỹ đạo tuần hoàn và các đường nối yên ngựa của nó;
- kiểm tra một dòng gradient trên mặt xuyến có phải là một hệ Morse-Smale hay không.

## Kiến thức cần có

Từ Chương 1 bạn cần phép liên hợp (@def:orb-conjugacy, @thm:orb-conjugacy-keeps), phép nâng và bậc của các ánh xạ đường tròn (@def:orb-lift, @def:orb-degree) và các phép quay đường tròn (@thm:orb-irrational-rotation). Từ Chương 2 bạn cần các điểm bất động hyperbolic (@def:hgr-hyperbolic-fixed-point), chuẩn thích nghi (@thm:hgr-adapted-norm), phép liên hợp của hai nhiễu (@lem:hgr-unique) và các nhân tử của một quỹ đạo tuần hoàn (@prop:hgr-cycle-multipliers). Từ Chương 3 bạn cần các giao hoành (@def:stm-transverse). Từ N4 bạn cần phép liên hợp của các dòng (@def:lzn-conjugate), các tập giới hạn (@def:pbt-omega-limit), định lý Poincaré-Bendixson (@thm:pbt-poincare-bendixson) và các hệ gradient (@def:lyap-gradient-system). Từ N3 bạn cần định lý ánh xạ co (@thm:cmap-banach) và định lý hàm ẩn (@thm:bder-implicit-function). Từ G1 bạn cần mặt xuyến như một thương của hình vuông (@fig:spq-torus).

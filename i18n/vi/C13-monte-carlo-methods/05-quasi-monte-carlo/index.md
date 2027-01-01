---
title: "Tựa Monte Carlo và độ lệch"
source: content/C13-monte-carlo-methods/05-quasi-monte-carlo/index.md
source_hash: "36194411"
translator: agent
reviewed_by: ""
---

Các điểm ngẫu nhiên tụ thành cụm và để lại những lỗ trống, và sai số của chúng chỉ giảm như $n^{-1/2}$. Chương này thay chúng bằng những điểm lấp đầy hình lập phương đơn vị một cách đều đặn, và chặn sai số bằng độ lệch của các điểm nhân với một biến phân của hàm dưới dấu tích phân. Chương dựng các điểm Halton, các lưới Sobol' và các quy tắc dàn, chứng minh cận dưới của Roth, và ngẫu nhiên hóa các điểm để lấy lại một khoảng tin cậy.

::: figure fig:qmcd-opening {fig=c13-qmcd-opening width=0.95}
Ba tập gồm 256 điểm trong hình vuông đơn vị. Bên trái: các điểm đều độc lập, có cụm và có lỗ trống. Ở giữa: $16 \times 16$ tâm ô, chỉ có 16 giá trị khác nhau ở mỗi tọa độ. Bên phải: 256 điểm Halton đầu tiên với các cơ số 2 và 3.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- tính độ lệch sao trong một biến và tính độ lệch $L^2$ bằng công thức Warnock;
- chứng minh các bất đẳng thức của Koksma và của Koksma và Hlawka, và nói khi nào cận đó vô dụng;
- tính các nghịch đảo cơ số và các số chỉ hướng Sobol', và chứng minh các cận độ lệch của các điểm Halton và của các lưới $(t, m, d)$;
- chứng minh cận dưới Roth $D_2 \ge c \sqrt{\log n}/n$ trong hình vuông;
- viết sai số của một quy tắc dàn hạng 1 thành một tổng trên dàn đối ngẫu, và chứng minh cận sai số của cách dựng từng thành phần (component-by-component construction);
- ngẫu nhiên hóa một quy tắc dàn hoặc một lưới để có một khoảng tin cậy, và dùng số chiều hiệu dụng để quyết định khi nào tựa Monte Carlo có ích.

## Kiến thức cần có

Từ Chương 1, bạn cần [[monte-carlo-estimator|ước lượng Monte Carlo]] thô, hàm dưới dấu tích phân thử của @eq:mcin-exp-product, khoảng tin cậy của @thm:mcin-clt-interval và các quy tắc ngẫu nhiên hóa của @def:mcin-randomized-rule. Từ N3, bạn cần [[bounded-variation|biến phân bị chặn]] trong một biến (@def:bv-bounded-variation) và phân tích Jordan (@thm:bv-jordan). Từ N6, bạn cần các định lý Tonelli và Fubini (@thm:fub-tonelli, @thm:fub-fubini) để viết một trung bình thành một tích phân theo các mức của một hàm. Bạn cũng cần các tổng của các căn của đơn vị, các hàm mũ phức và định lý phần dư Trung Hoa. @sec:qmcd-randomized so sánh một lưới xáo trộn (scrambled net) với lấy mẫu siêu lập phương Latin của Chương 3.

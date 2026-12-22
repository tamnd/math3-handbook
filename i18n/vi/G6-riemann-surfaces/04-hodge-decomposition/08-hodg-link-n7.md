---
title: "Liên kết: không gian Hilbert"
source: content/G6-riemann-surfaces/04-hodge-decomposition/08-hodg-link-n7.md
source_hash: "f62af453"
translator: agent
reviewed_by: ""
---

Mục này dành cho bạn đọc của N7. Phần còn lại của quyển không dùng đến nó.

## Không gian các dạng bình phương khả tích như một không gian Hilbert {#sec:hodg-link-n7-hilbert link=N7}

Một không gian tích trong đầy đủ được gọi là một không gian Hilbert. Vậy không gian $L^2(X)$ của @def:hodg-square-integrable là một không gian Hilbert, và @thm:hodg-projection chính là phân tích trực giao @thm:hilb-decomposition. N7 dùng các tích trong tuyến tính theo biến thứ hai. Việc đổi quy ước này lấy liên hợp mọi tích trong và không làm thay đổi khẳng định nào về tính trực giao.

Với lý thuyết độ đo, không gian này có một mô tả thứ hai. Các phần tử của nó là các $1$-dạng $P \, dx + Q \, dy$ có hệ số đo được và có $\int (|P|^2 + |Q|^2) \, dx \, dy$ hữu hạn trên mặt, xét sai khác một đẳng thức hầu khắp nơi. Bổ sung đầy đủ trong chương này tránh được các hàm đo được, và bổ đề Weyl cho thấy rằng không mất gì đối với các dạng điều hòa.

*Nghiệm yếu.* Một hàm $u$ là một nghiệm yếu của một phương trình vi phân nếu nó thỏa phương trình sau khi lấy tích phân với mọi hàm thử (@def:hilb-weak-solution). Các điều kiện @eq:hodg-weak là dạng yếu của $d \xi = 0$ và $d \star \xi = 0$. Bổ đề Weyl nói rằng một nghiệm yếu là một nghiệm thực sự. Các kết quả loại này được gọi là các định lý về tính chính quy.

*Biểu diễn phiếm hàm.* Có một con đường thứ hai đến định lý tồn tại, được Donaldson sử dụng. Cho $X$ compact, và cho $\rho$ là một $2$-dạng thực trơn trên $X$ với $\int_X \rho = 0$. Ta muốn tìm $f$ với $d \star df = \rho$. Trên $E$, ánh xạ $dg \mapsto - \int_X g \rho$ xác định tốt, vì $\int_X \rho = 0$. Nếu ánh xạ này bị chặn theo chuẩn $\| dg \|$ thì định lý Riesz-Fréchet (@thm:hilb-riesz-frechet) cho một phần tử của $E$ biểu diễn nó, và bổ đề Weyl biến phần tử này thành một dạng trơn $df$. Chặn cần có là một bất đẳng thức giống như @eq:hodg-poincare cho toàn bộ mặt.

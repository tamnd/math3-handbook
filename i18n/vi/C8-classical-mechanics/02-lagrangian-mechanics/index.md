---
title: "Cơ học Lagrange trên TQ"
source: content/C8-classical-mechanics/02-lagrangian-mechanics/index.md
source_hash: "de36b7fa"
translator: agent
reviewed_by: ""
---

Những tọa độ nào mô tả một con lắc? Quả nặng có hai tọa độ trong mặt phẳng của nó, nhưng thanh buộc chúng lại với nhau, và một góc là đủ. Một con lắc kép cần hai góc. Một góc không có đầu và không có cuối, nên hai góc là một điểm của một mặt xuyến, và một chuyển động là một đường cong trên đó, như trong @fig:lagm-opening. Chương này viết cơ học trên các không gian như vậy.

::: figure fig:lagm-opening {fig=c8-lagm-opening width=0.8}
Không gian các vị trí của một con lắc kép là một mặt xuyến. Góc $\theta_1$ của thanh trên chạy quanh trục, và góc $\theta_2$ của thanh dưới chạy quanh ống. Đường cong là chuyển động xuất phát từ trạng thái nghỉ tại $\theta_1 = 2.5$, $\theta_2 = 2$ (chấm), với $0 \le t \le 12$. Các phần bị khuất của nó được vẽ nét đứt.
:::

Các phương trình Newton chứa lực chưa biết của thanh. Nguyên lý d'Alembert loại bỏ nó: thanh không sinh công trên các dịch chuyển mà nó cho phép. Còn lại là một phương trình cho mỗi tọa độ, và tất cả đều đến từ một hàm $L = T - U$ trên phân thớ tiếp xúc. Dạng của các phương trình này như nhau trong mọi bản đồ. Vậy $L$ cho năng lượng, các lực trong một hệ quy chiếu quay, và lực của một từ trường. Cuối chương ta tính con lắc kép, và ta gặp một chuyển động mà không máy tính nào theo được lâu.

## Mục tiêu

Sau chương này, bạn có thể:

- tìm không gian cấu hình của một hệ có ràng buộc, và chọn các tọa độ trên đó;
- nói khi nào một ràng buộc là lý tưởng, và tính lực của nó bằng các nhân tử;
- viết các phương trình Lagrange của một hệ từ động năng và thế năng của nó;
- giải thích vì sao các phương trình không phụ thuộc vào bản đồ, và khi nào chúng là một trường vectơ trên $TQ$;
- dùng hàm năng lượng, và nói khi nào nó là $T + U$;
- tìm các lực trong một hệ quy chiếu quay, và các vị trí cân bằng của một hạt cườm trên một vòng quay;
- viết Lagrangian của một điện tích trong một trường điện từ;
- tính một chuyển động, và kiểm tra nó bằng năng lượng và bằng phần dư của các phương trình.

## Kiến thức cần có

Từ G4 bạn cần các [[regular-level-set|tập mức chính quy]] (@thm:sie-regular-level-set), [[tangent-bundle|phân thớ tiếp xúc]] với các bản đồ tự nhiên của nó (@def:tgt-tangent-bundle, @eq:tgt-natural-chart), quy tắc dây chuyền (@thm:tgt-chain-rule), các đường cong tích phân (@thm:vff-integral-curves) và [[riemannian-metric|mêtric Riemann]] (@def:tlie-riemannian-metric). Một bài tập dùng định lý Frobenius (@thm:frb-frobenius). Từ N2 bạn cần các [[lagrange-multiplier|nhân tử Lagrange]] (@thm:lagrange-several-constraints) và [[curl|rot]] (@def:curl). Từ N4 bạn cần các [[first-integral|tích phân đầu]] (@def:exu-first-integral), các hệ bảo toàn (@thm:phpl-energy), định lý Lyapunov (@thm:lyap-stability) và phương pháp Runge-Kutta (@alg:foe-rk4). Từ Chương 1 của tập này bạn cần các phương trình Newton, động năng và thế năng, và con lắc.

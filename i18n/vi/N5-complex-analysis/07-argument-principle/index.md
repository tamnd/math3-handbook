---
title: Nguyên lý acgumen và định lý Rouché
source: content/N5-complex-analysis/07-argument-principle/index.md
source_hash: "1d63b249"
translator: agent
reviewed_by: ""
---

Cho $p(z) = z^3 - z + 1/2$, và cho $z$ chạy một vòng quanh đường tròn $|z| = 3/2$. Giá trị $p(z)$ chạy quanh gốc tọa độ ba lần, như @fig:argp-opening cho thấy. Ba vòng này không phải ngẫu nhiên: $p$ có ba không điểm bên trong đường tròn. Nguyên lý acgumen của chương này nói rằng số vòng của đường cong ảnh quanh $0$ luôn bằng số không điểm bên trong đường cong, trừ đi số cực điểm.

::: figure fig:argp-opening {fig=n5-argp-opening width=1}
(a) Đường tròn $|z| = 3/2$ và ba không điểm của $p(z) = z^3 - z + 1/2$ bên trong nó. (b) Ảnh của đường tròn qua $p$, ảnh này quấn ba lần quanh $0$ và nằm ngoài đĩa bán kính $1.375$ quanh $0$.
:::

Khi đã có định lý thặng dư, chứng minh rất ngắn, và các hệ quả thì nhiều. Định lý Rouché đếm các không điểm của một hàm bằng cách so sánh nó với một hàm đơn giản hơn. Dạng địa phương chứng tỏ rằng gần một không điểm cấp $m$, một hàm chỉnh hình là một lũy thừa bậc $m$ trong một tọa độ mới, và định lý ánh xạ mở suy ra từ đó. Định lý Hurwitz kiểm soát các không điểm của các giới hạn, một công cụ cho định lý ánh xạ Riemann của Chương 10. Chương kết thúc bằng các phương pháp đếm và tính các không điểm từ các giá trị trên một đường cong, và bằng tính ổn định của đa thức.

## Mục tiêu

Sau chương này bạn có thể:

- đếm số không điểm trừ số cực điểm của một hàm bên trong một đường cong bằng tích phân của $f'/f$ hoặc bằng độ biến thiên của acgumen;
- đếm các không điểm của một đa thức hoặc một hàm chỉnh hình khác trong một đĩa hoặc một hình vành khăn bằng định lý Rouché;
- chứng minh dạng địa phương của một hàm chỉnh hình, định lý ánh xạ mở và tính chỉnh hình của hàm ngược của một hàm đơn diệp;
- dùng định lý Hurwitz về các không điểm của các giới hạn và về giới hạn của các hàm đơn diệp;
- tính các không điểm của một hàm chỉnh hình trong một đĩa bằng các tổng lũy thừa và các đẳng thức Newton, và đếm các không điểm trong một đa giác bằng độ biến thiên của acgumen;
- quyết định tính ổn định của một đa thức thực từ độ biến thiên của acgumen dọc trục ảo hoặc từ tiêu chuẩn Routh và Hurwitz.

## Kiến thức cần có

Từ Chương 6 bạn cần thặng dư và định lý thặng dư (@def:res-residue, @thm:res-residue-theorem). Từ Chương 5 bạn cần cực điểm, cấp của chúng và hàm phân hình (@def:laur-pole, @thm:laur-pole-order, @def:laur-meromorphic). Từ Chương 4 bạn cần cấp của không điểm, tính cô lập của không điểm, định lý đồng nhất và định lý Weierstrass về giới hạn đều địa phương (@prop:cif-factor, @prop:cif-zeros-isolated, @thm:cif-identity, @thm:cif-weierstrass). Từ Chương 3 bạn cần chỉ số của đường cong và lôgarit của một hàm không có không điểm (@def:cint-index, @thm:cint-index-integer, @cor:cint-log-simply-connected). Từ N3 bạn cần tính compact và định lý hàm ngược (@thm:cpt-heine-borel, @thm:bder-inverse-function).

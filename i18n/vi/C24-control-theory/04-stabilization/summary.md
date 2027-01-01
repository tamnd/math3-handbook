---
title: Tóm tắt
source: content/C24-control-theory/04-stabilization/summary.md
source_hash: "df6827df"
translator: agent
reviewed_by: ""
---

- Một luật điều khiển $u = Kx$ dùng bốn trạng thái của chiếc xe và cây chổi cho vòng kín một đa thức đặc trưng bất kỳ. Một luật điều khiển chỉ dùng góc và tốc độ thay đổi của góc không giữ được chiếc xe (@sec:stbz-opening).
- Với một cặp điều khiển được có một đầu vào, có đúng một $K$ cho một đa thức $p$ đã định trước, và @thm:stbz-ackermann cho nó dưới dạng $K = -e_n^{\mathsf T} \mathcal{C}(A, b)^{-1} p(A)$.
- Bổ đề Heymann đưa nhiều đầu vào về một đầu vào (@lem:stbz-heymann). Mọi đa thức monic thực $p$ bậc $n$ đều là đa thức của một $A + BK$ nào đó khi và chỉ khi $(A, B)$ điều khiển được (@thm:stbz-pole-placement).
- Ba điều kiện sau tương đương với tính ổn định hóa được: điều kiện hạng Hautus đúng với $\operatorname{Re} \lambda \ge 0$, $A_{22}$ là Hurwitz, và mỗi điểm xuất phát có thể được đưa tới $0$ (@thm:stbz-stabilizable). Với một cặp điều khiển được, độ lợi $-B^{\mathsf T} V_T^{-1}$ dùng được với mỗi $T > 0$ (@prop:stbz-kleinman-bass).
- Một bộ quan sát với $A - LC$ là Hurwitz tồn tại khi và chỉ khi cặp phát hiện được (@prop:stbz-observer). Với luật điều khiển $u = K \hat x$, vòng kín có các trị riêng của $A + BK$ và của $A - LC$ (@thm:stbz-separation). Một bộ điều khiển động tồn tại khi và chỉ khi đối tượng điều khiển ổn định hóa được và phát hiện được (@thm:stbz-output-feedback).
- Không luật điều khiển tĩnh liên tục $u = g(x)$ nào làm bộ tích phân kép ổn định tiệm cận (@prop:stbz-static-fails). Với một đầu vào và một đầu ra, các độ lợi tĩnh làm ổn định tạo thành hữu hạn khoảng mở (@prop:stbz-intervals).
- Một phần tuyến tính Hurwitz cho tính ổn định tiệm cận địa phương, và một trị riêng không điều khiển được có phần thực dương làm mọi luật điều khiển lớp $C^1$ thất bại (@thm:stbz-linearization). Tác động tích phân khử một sai số hằng khi điều kiện hạng @eq:stbz-integral-rank đúng (@thm:stbz-integral-action).
- Các độ lợi làm ổn định không nhất thiết tạo thành một tập lồi, nhưng các cặp $(P, Y)$ của @eq:stbz-lmi thì tạo thành một tập lồi (@prop:stbz-lmi). Một nghiệm chung cho các đỉnh của một đa diện lồi các đối tượng điều khiển cho một độ lợi chung cho mọi đối tượng điều khiển trong bao lồi, ngay cả khi đối tượng điều khiển thay đổi theo thời gian (@prop:stbz-polytope).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $K$ | độ lợi của phản hồi trạng thái $u = Kx$ | @sec:stbz-opening |
| $V_T$ | ma trận Gram của $(-A, B)$ trên $[0, T]$ trong độ lợi $-B^{\mathsf T} V_T^{-1}$ | @sec:stbz-stabilizable |
| $\hat x$ | trạng thái của bộ quan sát | @sec:stbz-observer |
| $L$ | độ lợi của bộ quan sát, với ma trận sai số $A - LC$ | @sec:stbz-observer |
| $M$ | ma trận của vòng kín có bộ quan sát | @sec:stbz-observer |
| $N$ | ma trận của vòng kín có bộ điều khiển động | @sec:stbz-observer |
| $J$ | độ lợi của luật điều khiển tĩnh $u = Jy$ | @sec:stbz-static |
| $S$ | tập các độ lợi tĩnh làm ổn định của một vòng | @sec:stbz-static |
| $\bar A$ | ma trận của đối tượng điều khiển khi thêm tích phân $z$ của sai số vào trạng thái, với ma trận đầu vào $\bar B$ | @sec:stbz-nonlinear |
| $P$ | ẩn xác định dương của bất đẳng thức ma trận, với $K = Y P^{-1}$ | @sec:stbz-lmi |
| $Y$ | ẩn $Y = KP$ của bất đẳng thức ma trận | @sec:stbz-lmi |

---
title: "Ổn định hóa và phép đặt cực điểm"
source: content/C24-control-theory/04-stabilization/index.md
source_hash: "2d7aa5fb"
translator: agent
reviewed_by: ""
---

Chương 2 đã hỏi một điều khiển có thể tới được những trạng thái nào, và Chương 3 đã hỏi một đầu ra cho thấy gì về trạng thái. Chương này dùng cả hai câu trả lời để dựng các luật điều khiển phản hồi. Một luật điều khiển $u = Kx$ biến $x' = Ax + Bu$ thành $x' = (A + BK) x$, và các nghiệm của đa thức $\det(sI - A - BK)$ quyết định vòng kín có ổn định lại hay không. Ví dụ mở đầu là một cây chổi trên một chiếc xe: bốn độ lợi giữ cây chổi thẳng đứng và đưa chiếc xe về vị trí ban đầu trên đường ray.

::: figure fig:stbz-cart {fig=c24-stbz-cart width=0.6}
Chiếc xe ở vị trí $z$ trên đường ray của nó, với tốc độ $z'$ và gia tốc $u$. Cây chổi dài $\ell$ quay quanh một trục trên chiếc xe, và $\theta$ là góc của nó so với phương thẳng đứng, với tốc độ thay đổi $\theta'$.
:::

Trước hết chương này đặt các nghiệm cho trường hợp một đầu vào bằng công thức Ackermann, rồi cho trường hợp nhiều đầu vào bằng bổ đề Heymann. Sau đó chương chỉ ra rằng có một luật điều khiển $u = Kx$ làm vòng kín ổn định khi và chỉ khi phần của hệ mà điều khiển không tới được tự nó đã ổn định. Khi ta chỉ đo được một đầu ra, một bộ quan sát dựng một ước lượng của trạng thái, và vòng kín với ước lượng này có các nghiệm của đa thức đặc trưng của cả hai phần. Một luật điều khiển chỉ dùng đầu ra hiện tại có thể thất bại. Chương kết thúc với các hệ phi tuyến, với tác động tích phân chống lại một nhiễu tác động hằng, và với một độ lợi chung cho cả một họ hệ.

## Mục tiêu

Sau chương này bạn có thể:

- tính độ lợi làm cho một cặp có một đầu vào có một đa thức đặc trưng đã chọn trước, bằng công thức Ackermann;
- quyết định một cặp có ổn định hóa được hay không, bằng các trị riêng và tiêu chuẩn Hautus, và tính một độ lợi làm ổn định bằng một ma trận Gram;
- dựng một bộ quan sát cho một cặp phát hiện được, và ghép nó với một phản hồi trạng thái nhờ nguyên lý tách;
- giải thích vì sao một luật điều khiển chỉ dùng đầu ra hiện tại có thể thất bại, và một luật điều khiển động mang lại thêm điều gì;
- ổn định hóa một hệ phi tuyến gần một điểm cân bằng bằng phần tuyến tính của nó, và khử một nhiễu tác động hằng bằng tác động tích phân;
- tìm một độ lợi chung cho cả một họ hệ bằng một bất đẳng thức ma trận tuyến tính.

## Kiến thức cần có

Từ Chương 1 bạn cần các điều khiển chấp nhận được, các hệ tuyến tính và phản hồi (@def:fbck-admissible, @prop:fbck-linear, @def:fbck-feedback), các đa thức và ma trận Hurwitz, và tiêu chuẩn Routh-Hurwitz (@def:fbck-hurwitz, @cor:fbck-hurwitz-minors). Từ Chương 2 bạn cần ma trận Gram (@def:ctrb-gramian), điều kiện hạng (@thm:ctrb-kalman), phép phân tích và tiêu chuẩn Hautus (@thm:ctrb-decomposition, @thm:ctrb-hautus), và dạng điều khiển được (@thm:ctrb-companion). Từ Chương 3 bạn cần tính phát hiện được (@thm:obsv-detectable). Từ A2 bạn cần định lý Cayley-Hamilton (@thm:minp-cayley-hamilton), ma trận đồng hành (@thm:rcf-cyclic-companion), dạng Jordan (@cor:jor-stability) và phương trình Sylvester (@cor:tp-sylvester). Từ N4 bạn cần phương trình Lyapunov (@thm:lyap-equation), tính ổn định theo phần tuyến tính (@cor:lyap-linearization) và định lý Chetaev (@thm:lyap-chetaev).

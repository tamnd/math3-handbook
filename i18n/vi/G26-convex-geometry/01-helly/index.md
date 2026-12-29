---
title: "Các định lý Carathéodory, Radon và Helly"
source: content/G26-convex-geometry/01-helly/index.md
source_hash: "370d4fa3"
translator: agent
reviewed_by: ""
---

Hãy vẽ vài tập lồi trong mặt phẳng, và giả sử rằng ba tập bất kỳ trong số chúng có một điểm chung. Khi đó tất cả các tập có buộc phải có một điểm chung không? Chương này trả lời các câu hỏi như vậy bằng ba định lý ngắn. Định lý Carathéodory cho biết cần bao nhiêu điểm để viết một điểm của một bao lồi. Định lý Radon chia một tập điểm thành hai phần có các bao lồi cắt nhau. Định lý Helly cho biết phải kiểm tra bao nhiêu tập trước khi biết rằng cả họ có điểm chung.

::: figure fig:cvxh-discs {fig=g26-cvxh-discs width=0.9}
Trái: ba hình tròn đơn vị có tâm tại các đỉnh của một tam giác đều cạnh $1.8$. Hai hình tròn bất kỳ cắt nhau, nhưng không có điểm nào nằm trong cả ba. Tam giác nhỏ màu sẫm có các cạnh cong là lỗ hổng giữa chúng. Phải: bốn hình tròn đơn vị có tâm tại các điểm $(\pm 0.65, \pm 0.65)$. Ba hình tròn bất kỳ trong số chúng cắt nhau, và phần tô bóng quanh gốc tọa độ nằm trong cả bốn.
:::

Mỗi định lý chỉ dài vài dòng, nhưng chúng có nhiều ứng dụng. Nhờ chúng, ta tìm được một điểm trung tâm của một tập hữu hạn điểm, một hình cầu nhỏ chứa một tập có đường kính cho trước, và các đường thẳng cắt mọi đoạn thẳng của một họ. Sau đó ta tách các tập lồi bằng siêu phẳng, và ta viết một tập lồi compact thành bao lồi của các điểm cực biên của nó. Mục cuối thêm màu vào định lý Carathéodory và chứng minh định lý Tverberg, định lý chia nhiều điểm thành nhiều phần.

Mọi tập trong chương này nằm trong $\mathbb{R}^n$ với tích vô hướng $\langle x, y \rangle$ và chuẩn $|x| = \sqrt{\langle x, x \rangle}$. Với một số thực $t$, hai vạch cho giá trị tuyệt đối $|t|$. Ta lấy $n \ge 1$.

## Mục tiêu

Sau chương này bạn có thể:

- tính bao lồi, bao afin, số chiều và phần trong tương đối của một tập lồi;
- viết một điểm của một bao lồi bằng nhiều nhất $n + 1$ điểm, và tìm hệ thức afin giúp bỏ đi một điểm;
- tìm một phân hoạch Radon của $n + 2$ điểm, và từ đó chứng minh định lý Helly;
- áp dụng định lý Helly để tìm điểm trung tâm, hình cầu nhỏ và đường thẳng chung;
- tách các tập lồi bằng siêu phẳng, và nói chính xác giả thiết nào cho kiểu tách nào;
- tìm các điểm cực biên của một tập lồi compact, và dùng chúng để tìm giá trị lớn nhất của một hàm tuyến tính;
- chứng minh định lý Carathéodory tô màu và định lý Tverberg, và tìm một phân hoạch Tverberg của một tập điểm nhỏ.

## Kiến thức cần có

Bạn cần hình học của $\mathbb{R}^n$ từ N2: hình cầu mở (@def:open-ball), phần trong và bao đóng (@def:interior, @def:closure, @prop:top-interior-closure), tập đóng và giới hạn của dãy (@prop:top-closed-sequences), và siêu phẳng (@def:hyperplane). Từ N2 ta cũng dùng tập compact (@def:compact-rn), định lý Heine-Borel (@thm:heine-borel), định lý Bolzano-Weierstrass (@thm:bolzano-weierstrass-rn) và định lý giá trị cực trị (@thm:extreme-value-rn). Từ N3 ta dùng sự kiện rằng một không gian mêtric compact thì compact đối với các phủ mở (@def:cpt-compact, @thm:cpt-sequential-equivalence). Từ A1 bạn cần độc lập tuyến tính (@def:linearly-independent, @prop:add-vector), cơ sở và số chiều (@def:basis, @thm:exchange, @def:dimension, @prop:subspace-dimension), và định lý về hạng và số chiều của hạt nhân (@thm:rank-nullity-maps). Ta cũng dùng phần bù trực giao và cơ sở trực chuẩn (@def:orthogonal-complement, @thm:complement, @cor:orth-basis-exists) và bất đẳng thức Cauchy-Schwarz (@thm:cauchy-schwarz). Một bài tập dùng định lý giá trị trung gian của N1 (@thm:intermediate-value).

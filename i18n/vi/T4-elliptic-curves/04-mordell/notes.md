---
title: Ghi chú
source: content/T4-elliptic-curves/04-mordell/notes.md
source_hash: "3c99eaa0"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1901, Poincaré hỏi về số nhỏ nhất các điểm hữu tỉ của một đường cong bậc ba mà từ đó dây cung và tiếp tuyến cho mọi điểm còn lại [@poincare1901]. Ông không biết số này có hữu hạn hay không.

Năm 1922, Mordell chứng minh rằng nó hữu hạn [@mordell1922]. Chứng minh của ông kết hợp một phép xuống thang bằng cách chia đôi điểm với một cận cho kích thước của các số, và đó là định lý xuống thang của @sec:mord-descent. Ông cũng đặt giả thuyết rằng một đường cong có giống ít nhất 2 chỉ có hữu hạn điểm hữu tỉ, và Faltings chứng minh điều này năm 1983.

Luận án năm 1929 của Weil mở rộng định lý cho các trường số và cho đa tạp Jacobi của các đường cong có giống bất kỳ [@weil1929]. Néron dựng độ cao chính tắc trên các đa tạp abel như một tổng các số hạng địa phương, mỗi số hạng ứng với một giá trị tuyệt đối [@neron1965]. Tate tìm ra cách dựng ngắn hơn bằng giới hạn của $h(2^nP)/4^n$, được dùng trong @sec:mord-canonical. Silverman và Tate trình bày toàn bộ chứng minh cho các đường cong có một điểm hữu tỉ cấp 2, ở mức của chương này [@silvermantate2015, Chapter 3].

## Đi tiếp từ đây

Chương 5 biến @sec:mord-weak thành một phương pháp tính hạng, với các phép thử địa phương loại bỏ các ứng viên. Chương 9 đặt đẳng giống bậc 2 của @prop:mord-two-isogeny vào lý thuyết các đẳng giống và đẳng giống đối ngẫu. Độ cao chính tắc và regulator xuất hiện lại trong giả thuyết Birch và Swinnerton-Dyer.

## Sách khác

[@silvermantate2015, Chapter 3] chứng minh định lý Mordell với cùng phép xuống thang và cùng đẳng giống bậc 2. [@silverman2009, Chapter VIII] chứng minh định lý Mordell-Weil yếu trên các trường số (Section VIII.1), định lý Mordell-Weil (Section VIII.6), và các tính chất của độ cao chính tắc (Section VIII.9).

Trong Mathlib [@mathlib2026], `AddCommGroup.fg_of_descent` và `AddCommGroup.fg_of_descent'` là các phiên bản của @thm:mord-descent. Độ cao ngây thơ của một điểm là `WeierstrassCurve.Affine.Point.naiveHeight`, tính chất hữu hạn của nó là `WeierstrassCurve.Affine.finite_naiveHeight_le`, và `WeierstrassCurve.Affine.approx_parallelogram_law` là đẳng thức hình bình hành xấp xỉ được dùng trong phần (d) của @prop:mord-canonical-quadratic.

## Liên kết

A3, Chương 8 cho cấu trúc của các nhóm abel hữu hạn sinh (@thm:fab-structure), biến định lý Mordell thành @eq:mord-structure. A5, Chương 8 chứng tỏ rằng một nghiệm của $x^n - a$ thay đổi dưới nhóm Galois bởi một căn của đơn vị (@thm:kumm-pure), mô hình cho @lem:mord-kernel. T1, Chương 9 phát biểu nguyên lý xuống thang (@prop:dio-descent): một độ cao giảm dần trên các nghiệm buộc tập nghiệm phải rỗng. @thm:mord-descent dùng một độ cao giảm dần để đi tới một tập sinh hữu hạn.

---
title: Ghi chú
source: content/G2-classical-geometry/10-hyperboloid/notes.md
source_hash: "d5e6d635"
translator: agent
reviewed_by: ""
---

## Lịch sử

Girolamo Saccheri nghiên cứu trường hợp góc nhọn năm 1733 và tin rằng ông đã bác bỏ nó [@saccheri1733]. Nikolai Lobachevsky công bố một hình học có nhiều đường song song từ năm 1829, và bản tóm tắt bằng tiếng Đức năm 1840 của ông đưa ra góc song song của @thm:hyb-angle-of-parallelism [@lobachevsky1840]. János Bolyai tìm ra cùng hình học đó và in nó năm 1832 dưới dạng một phụ lục cho một cuốn sách của cha ông [@bolyai1832]. Cả hai đều không có một mô hình, nên không ai chứng minh được rằng hình học này không có mâu thuẫn.

Felix Klein dựng mô hình xạ ảnh trên hình tròn năm 1871 [@klein1871], mô hình này cho thấy hình học đó không có mâu thuẫn nếu hình học Euclid không có mâu thuẫn. Wilhelm Killing tính toán với các điểm trên hyperboloid năm 1880 [@killing1880], và Henri Poincaré dùng hyperboloid và nhóm Lorentz năm 1881 để nghiên cứu các dạng toàn phương [@poincare1881]. Hermann Minkowski đưa dạng này vào vật lý trong bài giảng năm 1908 của ông [@minkowski1909]. William Reynolds viết một trình bày ngắn về mô hình này cho sinh viên năm 1993 [@reynolds1993], và các chứng minh của ta theo dàn ý của bài đó.

## Đi tiếp từ đây

Chương 11 chuyển mặt phẳng sang đĩa Poincaré và nửa mặt phẳng trên, nơi các góc được giữ đúng, và chứng minh rằng diện tích của một tam giác bằng độ hụt của nó. Chương 12 lấy các dây cung của @sec:hyb-parallels làm mô hình Klein và đặt cả ba hình học vào chương trình của Klein. G3 gặp lại $\mathbf{H}^2$ dưới dạng mặt đầy đủ có độ cong $-1$.

## Sách khác

Ratcliffe (2019) phát triển mô hình hyperboloid trong số chiều bất kỳ, cùng với nhóm Lorentz, ở Chương 3 và 4 [@ratcliffe2019]. Cannon, Floyd, Kenyon và Parry (1997) so sánh năm mô hình của mặt phẳng hyperbolic, với các công thức để chuyển giữa chúng [@cannon1997]. Stillwell (2005) đi tới mặt phẳng hyperbolic từ mặt cầu, như ta làm [@stillwell2005].

Mathlib có `Real.arcosh` với `Real.cosh_arcosh`, ký số của một dạng toàn phương qua `QuadraticForm.sigPos` và `QuadraticForm.sigNeg`, và các phép phản xạ dưới dạng `Module.reflection`. Nó có nửa mặt phẳng trên với khoảng cách của nó, `UpperHalfPlane.dist_eq`. Nó chưa có mô hình hyperboloid và chưa có nhóm Lorentz [@mathlib2026].

---
title: Ghi chú
source: content/G2-classical-geometry/07-spherical-geometry/notes.md
source_hash: "6c432207"
translator: agent
reviewed_by: ""
---

## Lịch sử

Khoảng năm 225 trước Công nguyên, Archimedes chứng minh rằng diện tích của một mặt cầu bằng bốn lần diện tích của một đường tròn lớn [@heath1897]. Năm 1629, Albert Girard phát biểu rằng diện tích của một tam giác cầu bằng số dư cầu của nó, dưới dạng tỉ lệ thức của @exr:sph-girard-invention [@girard1629].

Năm 1758, Leonhard Euler phát biểu công thức $V - E + F = 2$ cho các khối đa diện [@euler1758]. Năm 1782, ông suy ra lượng giác cầu từ một vài nguyên lý đầu tiên [@euler1782]. Bài báo của ông cố định các chữ $a$, $b$, $c$ cho các cạnh và $A$, $B$, $C$ cho các góc đối diện. Năm 1794, Adrien-Marie Legendre đưa ra chứng minh công thức Euler bằng định lý Girard mà ta trình bày trong @thm:sph-legendre-euler [@legendre1794]. Năm 1871, Felix Klein nhận ra rằng mặt cầu với các điểm xuyên tâm đối được đồng nhất là một hình học trong đó hai đường thẳng luôn gặp nhau, và ông gọi nó là eliptic [@klein1871].

## Đi tiếp từ đây

Chương 3 nghiên cứu nhóm $\mathrm{SO}(3)$ của các phép quay. Chương 8 chỉ ra rằng mặt phẳng eliptic là mặt phẳng xạ ảnh thực. Chương 10 và 11 dựng mặt phẳng hyperbolic, nơi các định lý côsin có $\cosh$ thay cho $\cos$ và diện tích của một tam giác là khuyết góc của nó. Chương 12 nối mặt cầu, mặt phẳng và mặt phẳng hyperbolic thành các hình học có độ cong hằng. Trong G3, mặt cầu là mặt có độ cong $1$, và một định lý về tích phân của độ cong mở rộng @thm:sph-girard cho mỗi mặt.

## Sách khác

[@vanbrummelen2013] dạy lượng giác cầu từ lịch sử của nó trong thiên văn và hàng hải. [@needham2023, Chapter 3] chứng minh các tính chất của phép chiếu nổi bằng các lập luận hình học thay cho các phép tính của ta. Mathlib không có tam giác cầu, định lý Girard hay các định lý lượng giác cầu [@mathlib2026]. Nó có mặt cầu đơn vị là `Metric.sphere 0 1`, khoảng cách cầu là `InnerProductGeometry.angle`, nhóm trực giao là `Matrix.orthogonalGroup`, phép phản xạ qua một không gian con là `reflection` và phép chiếu nổi là `stereographic`.

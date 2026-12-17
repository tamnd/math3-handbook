---
title: Đĩa Poincaré và nửa mặt phẳng
source: content/G2-classical-geometry/11-disc-half-plane/index.md
source_hash: "e62dc23e"
translator: agent
reviewed_by: ""
---

Hyperboloid của Chương 10 chứa mặt phẳng hyperbolic, nhưng nó nằm trong một không gian ba chiều, và một hình vẽ của nó trên giấy làm méo các góc của nó. Hãy chiếu nó từ điểm $(0, 0, -1)$ xuống mặt phẳng $x_3 = 0$. Ảnh là đĩa đơn vị mở, và ở đó các góc được giữ đúng. Các đường thẳng trở thành các cung tròn gặp biên theo góc vuông, và các viên lát của @fig:pdh-opening đều bằng nhau.

::: figure fig:pdh-opening {fig=g2-pdh-opening width=0.62}
Lát đều $\{7, 3\}$ của đĩa Poincaré: các hình bảy cạnh bằng nhau, ba hình tại mỗi đỉnh, đi ra tới năm phép phản xạ tính từ viên lát trung tâm. Mỗi cạnh nằm trên một đường tròn gặp đường tròn đơn vị theo góc vuông. Các viên lát trông nhỏ hơn ở gần mép, nhưng mỗi viên lát có diện tích $\pi / 3$.
:::

Trong đĩa, phép phản xạ qua một đường thẳng là một phép nghịch đảo qua một đường tròn. Vì vậy ta bắt đầu với phép nghịch đảo, một ánh xạ của mặt phẳng biến đường tròn thành đường tròn và giữ các góc. Các tích của các phép nghịch đảo là các ánh xạ $z \mapsto (az + b)/(cz + d)$ và các liên hợp của chúng, và các ánh xạ này đưa đĩa sang một mô hình thứ hai, nửa mặt phẳng trên. Ở đó các phép đẳng cự là các ma trận thực có định thức $1$.

Với hai mô hình này ta có thể đo độ dài và diện tích. Ta chứng minh rằng một đoạn thẳng là đường cong ngắn nhất giữa hai đầu mút của nó và diện tích của một tam giác bằng độ hụt của nó, như Chương 10 đã báo trước. Sau đó ta gặp các đường cong không có họ hàng Euclid, các đường horocycle và các đường cách đều, và các lát đều $\{p, q\}$. Một chương trình Go vẽ phép lát của @fig:pdh-opening bằng các phép phản xạ và đếm các viên lát của nó.

## Mục tiêu

Sau chương này bạn có thể:

- nghịch đảo điểm, đường thẳng và đường tròn qua một đường tròn, và viết mỗi phép nghịch đảo thành một công thức theo một biến phức;
- viết mỗi tích của các phép nghịch đảo và các phép phản xạ dưới dạng $z \mapsto (az + b)/(cz + d)$ hoặc $z \mapsto (a\overline{z} + b)/(c\overline{z} + d)$;
- chuyển điểm, đường thẳng và khoảng cách giữa hyperboloid, đĩa Poincaré và nửa mặt phẳng;
- tìm các phép đẳng cự của đĩa và của nửa mặt phẳng, và tính khoảng cách trong cả hai;
- tính độ dài và diện tích, và chứng minh rằng diện tích của một tam giác bằng độ hụt của nó;
- mô tả các đường horocycle, các đường cách đều và các lát đều $\{p, q\}$, và dựng một phép lát bằng máy tính.

## Kiến thức cần có

Từ S23 bạn cần mặt phẳng phức (@def:plane-complex-plane), môđun (@def:plane-modulus), số phức liên hợp (@def:cx-conjugate, @prop:cx-conj-rules) và đường tròn dưới dạng $|z - c| = r$ (@prop:plane-circle). Từ S16 bạn cần tiếp tuyến (@thm:cir-tangent-radius) và phương tích của một điểm (@def:cir-power, @prop:cir-power). Từ N1 bạn cần $\cosh$ và $\sinh$ (@def:cosh, @def:sinh) và tích phân suy rộng (@def:improper-integral). Từ A3 bạn cần nhóm con sinh bởi một tập (@def:cos-generated). Từ Chương 2 bạn cần các phép đồng dạng dưới dạng phức (@prop:ipl-complex-form), từ Chương 7 phép chiếu nổi (@def:sph-stereographic), và từ Chương 9 tỉ số kép (@def:pmap-cross-ratio). Chương 10 là nền tảng của cả chương: mô hình hyperboloid (@def:hyb-hyperboloid), các đường thẳng của nó (@def:hyb-line), góc (@def:hyb-angle), các phép đẳng cự (@thm:hyb-isometries), các điểm lý tưởng (@def:hyb-ideal-point) và độ hụt (@def:hyb-defect).

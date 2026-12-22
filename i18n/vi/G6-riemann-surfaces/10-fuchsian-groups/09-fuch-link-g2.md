---
title: "Liên kết: phép lát"
source: content/G6-riemann-surfaces/10-fuchsian-groups/09-fuch-link-g2.md
source_hash: "2fafa934"
translator: agent
reviewed_by: ""
---

Mục này dành cho bạn đọc G2. Phần còn lại của tập sách không dùng nó.

## Các phép lát của G2 và nhóm của chúng {#sec:fuch-link-g2-tilings link=G2}

G2 nghiên cứu đĩa như một hình học với các đường thẳng, góc và chuyển động. Công thức diện tích tam giác của G2 (@thm:pdh-area-defect) chính là @prop:fuch-triangle-area của ta. Các tự đẳng cấu của $\mathbb{D}$ ở đây là các chuyển động bảo toàn hướng của G2.

Theo @thm:pdh-tilings, lát đều $\{ p, q \}$ của @def:pdh-regular-tiling tồn tại đúng khi $\frac{1}{p} + \frac{1}{q} < \frac{1}{2}$. Đây là điều kiện của @prop:fuch-triangle-groups với các số $2$, $p$, $q$. Các đoạn thẳng từ tâm của một viên lát tới các đỉnh của nó và tới trung điểm các cạnh của nó cắt viên lát thành $2p$ tam giác với các góc $\frac{\pi}{2}$, $\frac{\pi}{p}$, $\frac{\pi}{q}$. Vậy $\Delta(2, p, q)$ gồm các tự đẳng cấu của $\mathbb{D}$ bảo toàn phép lát. Các bát giác của @fig:fuch-opening tạo thành $\{ 8, 8 \}$, với $16$ tam giác trong mỗi viên lát, và các thất giác tạo thành $\{ 7, 3 \}$, với $14$ tam giác.

Các nhóm trong @exr:pdh-fuchsian được sinh bởi các phép phản xạ. Các tích của một số chẵn phép phản xạ như vậy tạo thành một nhóm con có chỉ số $2$, là nhóm $\Delta(l, m, n)$ của Mục 10.4. Vậy một tam giác là một viên lát cho nhóm có các phép phản xạ, và cần hai tam giác cho nhóm Fuchs. Các miền cơ bản của nhóm hình nền trong @def:wpg-fundamental-domain phù hợp với các miền cơ bản của ta, nhưng diện tích thì khác. Một nhóm hình nền có thể được co dãn, nên viên lát của nó có thể có diện tích bất kỳ. Theo @prop:fuch-least-area, diện tích của một viên lát compact của một nhóm Fuchs ít nhất là $\frac{\pi}{21}$, và theo @thm:fuch-area, diện tích chỉ nhận các giá trị cho bởi các ký hiệu.

---
title: "Đại số tuyến tính symplectic"
source: content/G16-symplectic-geometry/01-linear-algebra/index.md
source_hash: "c56b7c9e"
translator: agent
reviewed_by: ""
---

Một ánh xạ tuyến tính của $\mathbb{R}^4$ có thể biến hình cầu đơn vị thành một ellipsoid dài và mảnh. Giả sử ánh xạ này đến từ cơ học, nên nó giữ nguyên dạng $\omega_0 = dq_1 \wedge dp_1 + dq_2 \wedge dp_2$. Khi đó hình chiếu của ellipsoid lên mặt phẳng của $q_1$ và $p_1$ vẫn có diện tích ít nhất là $\pi$. Một ánh xạ chỉ giữ nguyên thể tích có thể làm hình chiếu này nhỏ tùy ý. @fig:slin-shadows cho thấy hai ánh xạ thuộc loại thứ nhất và một ánh xạ thuộc loại thứ hai.

::: figure fig:slin-shadows {fig=g16-slin-shadows width=0.95}
Hình chiếu lên mặt phẳng của $q_1$ và $p_1$ của ba ảnh của hình cầu đơn vị trong $\mathbb{R}^4$. Đường tròn nét đứt là hình chiếu của hình cầu trước khi áp dụng ánh xạ. (a) Ánh xạ $\operatorname{diag}(\frac13, 3, \frac13, 3)$ của các tọa độ $(q_1, p_1, q_2, p_2)$ giữ nguyên dạng, và hình chiếu có diện tích $\pi$. (b) Ánh xạ $\operatorname{diag}(\frac13, \frac13, 3, 3)$ giữ nguyên thể tích nhưng không giữ nguyên dạng, và diện tích là $\pi/9$. (c) Ánh xạ $q_1' = q_1 + p_2$, $q_2' = q_2 + p_1$ giữ nguyên dạng, và diện tích là $\pi\sqrt2$.
:::

Các mục từ 1.2 đến 1.6 nghiên cứu các không gian vectơ có một dạng như vậy, các không gian con của chúng, các ánh xạ giữa chúng và các cấu trúc phức hợp với chúng. Các vòng gồm những ánh xạ như vậy, hay gồm những không gian con như vậy, mang một số nguyên, gọi là chỉ số Maslov. Các mục từ 1.7 đến 1.9 quay lại với hình cầu. Chúng đưa mỗi ellipsoid về một dạng chuẩn, chứng minh rằng một ánh xạ tuyến tính symplectic không thể nén một hình cầu vào một hình trụ mảnh hơn, và chỉ ra rằng tính chất này xác định lại dạng, sai khác một dấu. Chương 10 và Chương 11 chứng minh hai sự kiện cuối cho các ánh xạ không tuyến tính.

## Mục tiêu

Sau chương này bạn có thể:

- tìm phần bù symplectic của một không gian con, và nói không gian con đó là đẳng hướng, đối đẳng hướng, Lagrange hay symplectic;
- kiểm tra một ma trận có symplectic hay không, và gom nhóm các trị riêng của nó;
- chuyển qua lại giữa các cấu trúc phức tương thích, các ma trận đối xứng có chuẩn nhỏ hơn $1$ và các tích trong;
- viết một ma trận symplectic thành một ma trận unita nhân với một ma trận xác định dương;
- tính chỉ số Maslov của một vòng các ma trận hoặc các không gian con Lagrange;
- đưa một dạng toàn phương xác định dương về dạng chuẩn của nó, và đọc ra các diện tích $\pi r_j^2$;
- chặn dưới hình chiếu của một hình cầu, và tính bề rộng tuyến tính của một ellipsoid.

## Kiến thức cần có

Từ A2: các dạng thay phiên và cơ sở symplectic (@thm:form-symplectic-basis), căn bậc hai và dạng cực của một ma trận (@thm:spec-square-root, @thm:spec-polar). Từ C8: các ánh xạ chính tắc tuyến tính (@prop:cano-linear). Từ G4: định lý Sard (@thm:pou-sard), các nhóm con đóng và các không gian thuần nhất (@thm:lgp-closed-subgroup, @thm:lgp-homogeneous). Từ G5: nhóm cơ bản của đường tròn (@thm:fgrp-circle).

Các tọa độ của $\mathbb{R}^{2n}$ là $(q_1, \dots, q_n, p_1, \dots, p_n)$, trừ khi bài viết nêu một thứ tự khác. Ta viết $\langle v, w \rangle$ cho tích trong thông thường và $|v|$ cho độ dài. Hình cầu $B^{2n}(r)$ và hình trụ $Z(R) = \{ q_1^2 + p_1^2 < R^2 \}$ là các tập mở.

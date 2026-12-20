---
title: Tóm tắt
source: content/G4-manifolds/11-frobenius/summary.md
source_hash: "9e126130"
translator: agent
reviewed_by: ""
---

- Một phân bố hạng $k$ là một trường trơn các $k$-phẳng, cho gần mỗi điểm bởi một khung địa phương (@def:frb-distribution). Hạt nhân của một $1$-dạng không triệt tiêu ở đâu là một phân bố, với khung @eq:frb-kernel-frame. Các trường đường thẳng luôn tiếp xúc với các đường cong, theo định lý hộp dòng, nhưng các mặt phẳng $\ker(dz - y \, dx)$ không tiếp xúc với mặt nào.
- Một đa tạp tích phân có các mặt phẳng của $\mathcal{D}$ làm các mặt phẳng tiếp xúc của nó (@def:frb-integral-manifold). $\mathcal{D}$ là khả tích khi có các đa tạp tích phân đi qua mọi điểm (@def:frb-integrable), và là đối hợp khi nó đóng với móc (@def:frb-involutive). Khả tích kéo theo đối hợp (@thm:frb-integrable-involutive).
- $\ker\theta$ là đối hợp khi và chỉ khi $\theta \wedge d\theta = 0$ (@prop:frb-form-criterion). Một dạng tiếp xúc có $\theta \wedge d\theta \ne 0$ tại mỗi điểm (@def:frb-contact-form), và $dz - y \, dx$ là một dạng như vậy (@prop:frb-contact).
- Định lý Frobenius: đối hợp, khả tích và sự tồn tại của các bản đồ phẳng là tương đương (@thm:frb-frobenius). Chứng minh đi bằng quy nạp từ định lý hộp dòng. Các trường giao hoán độc lập tại một điểm là các trường tọa độ (@thm:frb-commuting-frame).
- Các lá của một phân bố đối hợp tạo thành một phân lá (@def:frb-foliation, @def:frb-leaf, @thm:frb-global-frobenius). Các ví dụ là các mặt cầu quanh $0$ (@prop:frb-spheres-foliation), các đường Kronecker của mặt xuyến, trù mật khi độ dốc vô tỉ (@prop:frb-kronecker-leaves), và phân lá Reeb của xuyến đặc @eq:frb-reeb-form.
- Phương trình vi phân toàn phần $u_x = f$, $u_y = g$ có một nghiệm đi qua mỗi điểm khi và chỉ khi $f_y + f_u g = g_x + g_u f$ (@prop:frb-total-equation). Với $f$ và $g$ không chứa $u$, điều này nói rằng một $1$-dạng đóng là khớp địa phương.
- Các mặt phẳng của một chiếc xe được sinh bởi chạy và lái, và móc của chúng là chuyển động sang ngang (@eq:frb-sideways). Bốn bước di chuyển dời chiếc xe sang ngang một lượng $t^2$ (@prop:frb-parking). Định lý Chow: nếu các móc sinh ra toàn bộ không gian tiếp xúc, các đường cong tiếp xúc với $\mathcal{D}$ nối hai điểm bất kỳ (@thm:frb-chow).
- Trên máy tính, tính đối hợp được kiểm tra bằng $\theta \wedge d\theta$ hoặc $\det(X, Y, [X, Y])$ trong số học chính xác (@alg:frb-involutive), và độ hở khi đỗ xe được so sánh với móc (@alg:frb-parking).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{D}$ | một phân bố trên $M$, với mặt phẳng $\mathcal{D}_p$ tại $p$ | @sec:frb-plane-fields |
| $\theta \wedge d\theta$ | $3$-dạng dùng để kiểm tra tính đối hợp của một trường mặt phẳng $\ker\theta$ | @sec:frb-involutive |

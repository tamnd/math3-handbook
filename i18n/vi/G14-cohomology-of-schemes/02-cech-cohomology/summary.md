---
title: "Tóm tắt"
source: content/G14-cohomology-of-schemes/02-cech-cohomology/summary.md
source_hash: "f68eefb2"
translator: agent
reviewed_by: ""
---

- Phức Čech có thứ tự, phức thay phiên và phức đầy đủ có cùng đối đồng điều (@prop:cech-alternating), và một phủ mịn hơn cho ta một ánh xạ không phụ thuộc vào các lựa chọn (@prop:cech-refinement).
- Ánh xạ so sánh $\kappa^i$ đi từ $\check{H}^i(\mathfrak{U}, \mathcal{F})$ đến $H^i(X, \mathcal{F})$. Nếu đối đồng điều bậc thấp hơn của mọi phần giao bằng $0$ thì ảnh của nó là tập các lớp trở thành $0$ trên các mảnh (@lem:cech-low).
- Một bó tựa mạch lạc trên một lược đồ afin không có đối đồng điều bậc cao, trên mọi vành (@thm:cech-affine). Vậy một phủ có các phần giao afin tính được $H^i(X, \mathcal{F})$ (@thm:cech-compare), và $r$ mảnh như vậy cho ta $H^i = 0$ với $i \geq r$ (@cor:cech-bound).
- Trên một lược đồ tựa compact và tựa tách, đối đồng điều giao hoán với phép địa phương hóa và với các đối giới hạn lọc (@prop:cech-localize).
- Một lược đồ tựa compact là afin khi và chỉ khi $H^1(X, \mathcal{I}) = 0$ với mọi bó iđêan tựa mạch lạc (@thm:cech-serre-criterion).
- Các bó $R^if_\ast\mathcal{F}$ là tựa mạch lạc (@thm:cech-direct-image), và một cấu xạ afin giữ nguyên đối đồng điều (@cor:cech-affine-morphism).
- Đối đồng điều giao hoán với phép đổi cơ sở phẳng (@thm:cech-flat-base-change). Một phép đổi cơ sở về một thớ có thể tạo ra các lát cắt mới (@ex:cech-not-flat).
- Tích cup là $c_{i_0 \dots i_p} \otimes c'_{i_p \dots i_{p+q}}$ trên các đối xích (@prop:cech-cup). Trên một trường, nó cho ta đối đồng điều của một tích (@thm:cech-kunneth).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\check{C}^p(\mathfrak{U}, \mathcal{G})$, $\check{H}^p(\mathfrak{U}, \mathcal{G})$ | các đối xích Čech có thứ tự và đối đồng điều Čech của phủ $\mathfrak{U}$ | @sec:cech-complex |
| $\check{C}_{\mathrm{full}}^p(\mathfrak{U}, \mathcal{G})$ | các đối xích trên mọi dãy chỉ số | @sec:cech-complex |
| $\check{C}_{\mathrm{alt}}^p(\mathfrak{U}, \mathcal{G})$ | các đối xích thay phiên | @sec:cech-complex |
| $\check{\mathcal{C}}^p(\mathfrak{U}, \mathcal{F})$ | các số hạng của giải thức Čech | @sec:cech-complex |
| $\kappa^i$ | ánh xạ so sánh $\check{H}^i(\mathfrak{U}, \mathcal{F}) \to H^i(X, \mathcal{F})$ | @sec:cech-complex |
| $\alpha \cup \beta$ | tích cup của các lớp trong đối đồng điều của bó | @sec:cech-products |
| $\mathcal{F} \boxtimes \mathcal{G}$ | $\mathrm{pr}_1^\ast\mathcal{F} \otimes \mathrm{pr}_2^\ast\mathcal{G}$ trên $X \times_k Y$ | @sec:cech-products |

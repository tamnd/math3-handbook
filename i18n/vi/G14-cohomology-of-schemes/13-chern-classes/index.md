---
title: "Các lớp Chern và lý thuyết giao"
source: content/G14-cohomology-of-schemes/13-chern-classes/index.md
source_hash: "cf670b5f"
translator: agent
reviewed_by: ""
---

Một trường vectơ trên mặt phẳng xạ ảnh có các không điểm. Nếu chúng cô lập và ta đếm chúng cùng với bội, thì luôn có ba không điểm (@fig:chrn-fields). Con số này từ đâu mà ra?

::: figure fig:chrn-fields {fig=g14-chrn-fields width=0.95}
Các đường cong của hai trường vectơ trên $\mathbb{P}^2$. Bên trái: ba không điểm đơn, là các đỉnh của một tam giác. Bên phải: một không điểm, và nó có bội ba.
:::

Chương 12 cắt một chu trình bằng một phương trình. Một trường vectơ có hai tọa độ, và chương này cắt bằng $e$ phương trình cùng một lúc. Các lớp Chern của một phân thớ cho ta lớp của các không điểm của một lát cắt. Đồng cấu Gysin cắt với một lược đồ con mà về mặt địa phương có $d$ phương trình, kể cả khi phần giao quá lớn. Cùng với đường chéo của một đa tạp trơn, nó cho ta một tích của các chu trình. Công thức của Serre cho các bội và định lý của Grothendieck, Riemann và Roch chỉ được phát biểu.

## Mục tiêu

Sau chương này bạn có thể:

- tính các lớp Chern bằng các dãy khớp và bằng các nghiệm, và đếm các không điểm của các lát cắt;
- tìm các nón pháp tuyến, và dùng đồng cấu Gysin của một phép nhúng chính quy;
- nhân các chu trình trên một đa tạp trơn, và so sánh bội tại một điểm với một độ dài;
- tính các đặc trưng Euler từ các số Chern.

## Kiến thức cần có

Bạn cần toàn bộ Chương 12.

Từ G13 bạn cần các phân thớ xạ ảnh và các lược đồ Grassmann (@def:fop-projective-bundle, @thm:fop-grassmannian), các phép nổ (@prop:prj-blow-up-pieces, @prop:prj-strict), các họ phẳng trên một đường thẳng (@prop:flm-curve), số chiều trên một trường (@prop:mph-dimension) và phổ tương đối (@thm:qcoh-relative-spec). Bạn cũng cần các lược đồ trơn (@def:smo-sheaf, @prop:smo-sheaf-rules, @prop:smo-locally-free, @thm:smo-euler, @prop:smo-permanence, @thm:smo-regular, @thm:smo-adjunction).

Từ A7 bạn cần các dạng bậc thấp nhất (@lem:hsam-lowest-form), và từ A10 bạn cần phức Koszul (@thm:exto-koszul-regular). Từ cuốn sách này bạn cần các vành Cohen-Macaulay (@def:sdua-cohen-macaulay, @prop:sdua-cm-rules) và các bó pháp (@def:cohb-normal). Các ví dụ dùng các đường thẳng trên một mặt bậc ba (@thm:cubs-27, @ex:cohb-line-on-cubic, @prop:cohb-hilbert-tangent). Các phép kiểm tra của Mục 13.5 dùng @cor:cpsp-numbers, @thm:rrcv-riemann-roch và Chương 7 (@thm:rrsf-riemann-roch, @thm:rrsf-noether, @eq:rrsf-hodge-sum).

---
title: Dạng vi phân
source: content/G4-manifolds/08-forms-on-manifolds/index.md
source_hash: "93a4db64"
translator: agent
reviewed_by: ""
---

Một $1$-dạng đo một vectơ tiếp xúc tại mỗi điểm, như vi phân $df$ của một hàm. Một $2$-dạng đo một mảnh mặt nhỏ căng bởi hai vectơ tiếp xúc, cùng với chiều quay của nó. Trên một đa tạp, các dạng như vậy không cần tọa độ và không cần mêtric, và chúng kéo lùi được theo mọi ánh xạ trơn. @fig:dfm-opening vẽ một $1$-dạng như một chồng đường mức, dạng diện tích của $S^2$ như một trường các hình vuông nhỏ, và một $2$-dạng trên mặt xuyến.

::: figure fig:dfm-opening {fig=g4-dfm-opening width=1.0}
Các dạng bậc $1$ và $2$. (a) $1$-dạng $df$ của $f(x, y) = x + y^2/4$ như chồng các đường mức $f = k/2$, với một vectơ $v = (0.9, 0.6)$ tại $p = (0.2, 0.5)$. Giá trị $(df)_p(v) = 1.05$ là số đường mà $v$ cắt qua, khoảng $2.1$, nhân với khoảng cách $1/2$ giữa chúng. (b) Dạng diện tích của $S^2$ như một trường các hình vuông tiếp xúc nhỏ có cùng diện tích, mỗi hình có một cung quay từ hướng đông sang hướng bắc, theo chiều của pháp tuyến hướng ra ngoài. (c) Dạng $d\theta \wedge d\varphi$ trên $T^2$, vẽ trên hình vuông $[0, 2\pi]^2$ với các cạnh đối diện được dán lại: mười sáu ô bằng nhau với cùng một cung ngược chiều kim đồng hồ.
:::

N2 đã xây dựng các dạng và đạo hàm ngoài $d$ trên các tập mở của $\mathbb{R}^n$, và A2 đã xây dựng đại số ngoài của một không gian vectơ. Chương này chuyển cả hai lên đa tạp. Một $k$-dạng trên $M$ là một cách chọn trơn một $k$-tensor thay phiên trên mỗi không gian tiếp xúc. Kéo lùi theo một ánh xạ trơn, tích ngoài và $d$ được định nghĩa mà không cần bản đồ, và chúng giao hoán với nhau. Vậy mọi công thức của N2 đều đúng trên $M$, và dạng diện tích của $S^2$, dạng góc của đường tròn và các dạng trên $SO(3)$ và $\mathbb{R}P^2$ trở thành các ví dụ.

Đạo hàm Lie của Chương 7 đo cách một dòng làm thay đổi một trường tensor. Trên các dạng, nó có một biểu thức ngắn theo $d$ và phép nhân trong, đó là công thức Cartan. Với công thức này, ta chỉ ra rằng các phép quay bảo toàn diện tích của mặt cầu, và rằng một dòng bảo toàn thể tích của $\mathbb{R}^n$ đúng khi trường của nó có độ phân kỳ $0$.

Một dạng với $d\omega = 0$ không nhất thiết là $d$ của một dạng khác. Dạng góc của đường tròn và dạng diện tích của mặt cầu là các ví dụ đầu tiên, và việc chúng không khớp phát hiện ra các lỗ hổng. Chương 9 và 10 làm cho điều này chính xác. Hai mục cuối cho thấy các dạng được dùng trong vật lý. Bốn phương trình Maxwell của điện từ học trở thành $dF = 0$ và $d{\star}F = j$, trong một hệ đơn vị thích hợp, với một $2$-dạng $F$ trên không gian và thời gian. Các phương trình Hamilton của cơ học trở thành $i_{X_H} \omega = dH$ với một dạng symplectic $\omega$, và con lắc là ví dụ xuyên suốt.

## Mục tiêu

Sau chương này, bạn có thể:

- tính tích ngoài và phép nhân trong của các tensor thay phiên, và khai triển chúng theo cơ sở gồm các tích ngoài;
- viết các dạng vi phân trên một đa tạp trong bản đồ, và đổi các thành phần của chúng từ bản đồ này sang bản đồ khác;
- kéo lùi các dạng theo các ánh xạ trơn, chẳng hạn bản đồ chiếu nổi và ánh xạ Hopf;
- tính đạo hàm ngoài trên một đa tạp, và sử dụng công thức bất biến của nó;
- tính đạo hàm Lie của các dạng bằng công thức Cartan, và quyết định xem một dòng có bảo toàn một dạng thể tích hay không;
- phân biệt dạng đóng với dạng khớp trên đường tròn, mặt xuyến và mặt cầu;
- viết các phương trình Maxwell bằng các dạng, và tìm một thế cùng với tự do chuẩn của nó;
- tìm trường vectơ Hamilton của một hàm trên một đa tạp symplectic, và chứng minh rằng dòng của nó bảo toàn năng lượng và thể tích;
- tính tích ngoài, $d$ và đạo hàm Lie của các dạng đa thức bằng một chương trình.

## Kiến thức cần có

Từ Chương 1, bạn cần các bản đồ chiếu nổi (@eq:smf-stereographic), mặt xuyến (@ex:smf-torus), $SO(3)$ (@thm:smf-so3) và $\mathbb{R}P^2$ (@def:smf-real-projective-space). Từ Chương 2, bạn cần phân thớ đối tiếp xúc (@def:tgt-cotangent-bundle) và @eq:tgt-df-coordinates. Từ Chương 3, bạn cần ánh xạ Hopf (@prop:sie-hopf-map). Từ Chương 4, bạn cần các hàm bướu (@def:pou-bump). Từ Chương 5, bạn cần dòng và móc Lie (@def:vff-flow, @def:vff-lie-bracket). Từ Chương 7, bạn cần các trường tensor, kéo lùi của tensor và đạo hàm Lie (@def:tlie-tensor-field, @eq:tlie-pullback-tensor, @def:tlie-lie-derivative, @thm:tlie-invariance). Từ A2, bạn cần [[alternating-map|ánh xạ thay phiên]], [[exterior-power|lũy thừa ngoài]] và [[hodge-star|toán tử sao Hodge]] (@def:wedge-alternating, @thm:wedge-basis, @def:wedge-hodge-star). Từ N2, bạn cần [[differential-form|dạng vi phân]], [[exterior-derivative|đạo hàm ngoài]] và [[pullback-form|kéo lùi]] trên các tập mở (@def:k-form, @def:exterior-derivative, @def:pullback-form), cùng bổ đề Poincaré (@thm:poincare-lemma-forms).

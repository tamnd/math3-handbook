---
title: "Riemann-Roch cho mặt"
source: content/G14-cohomology-of-schemes/07-riemann-roch-surfaces/index.md
source_hash: "82b69c38"
translator: agent
reviewed_by: ""
---

Với mỗi số nguyên tố $p$ từ $5$ đến $47$, ta lấy mọi đường cong trơn $y^2 = x^3 + ax + b$ trên $\mathbb{F}_p$ và đếm số điểm của chúng, kể cả điểm duy nhất ở vô cực. Các số này lấp đầy một dải quanh $p + 1$ có độ rộng $4\sqrt{p}$, và không số nào ra khỏi dải đó (@fig:rrsf-weil). Vì sao căn bậc hai của $p$ lại xuất hiện?

::: figure fig:rrsf-weil {fig=g14-rrsf-weil width=0.98}
Số điểm của mọi đường cong trơn $y^2 = x^3 + ax + b$ trên $\mathbb{F}_p$, với các số nguyên tố $5 \leq p \leq 47$. Các số này nằm giữa hai đường cong nét đứt $p + 1 \pm 2\sqrt{p}$, và mỗi số nguyên ở giữa hai đường cong đó đều xuất hiện.
:::

Câu trả lời đến từ một mặt. Các điểm của $C$ trên $\mathbb{F}_p$ là các điểm chung của hai đường cong trên $C \times C$, đó là đường chéo và đồ thị của cấu xạ Frobenius. Trên một mặt, hai đường cong bất kỳ đều có một số giao, và một đường cong cũng có số giao với chính nó. Các số này lập thành một dạng toàn phương với đúng một bình phương dương. Một bất đẳng thức cho một dạng như thế dẫn tới căn bậc hai.

Ta định nghĩa số giao bằng các đặc trưng Euler, nên không cần di chuyển đường cong nào. Khi đó định lý Riemann-Roch cho các mặt chỉ cần vài dòng, và công sức được dành cho các ứng dụng của nó. Định lý này cho ta giống của một đường cong trên một mặt, dấu của dạng toàn phương, và một phép kiểm tra các ước dồi dào chỉ bằng các con số.

Phép nổ tại một điểm là ví dụ đi cùng ta qua cả chương. Phép nổ này thêm vào một đường cong có số tự giao $-1$. Sáu phép nổ của mặt phẳng giải thích $27$ đường thẳng trên một mặt bậc ba.

## Mục tiêu

Sau chương này bạn có thể:

- tính các số giao trên một mặt, kể cả của một đường cong với chính nó;
- dùng định lý Riemann-Roch để tìm các đường cong trong một lớp cho trước;
- tìm giống số học của một đường cong từ lớp của nó;
- theo dõi các đường cong, nhóm Picard và ước chính tắc qua một phép nổ;
- phát biểu và chứng minh định lý chỉ số Hodge;
- dùng các số giao để xác định xem một ước có dồi dào hay không;
- chứng minh cận Weil cho số điểm của một đường cong trên một trường hữu hạn;
- tìm độ bất thường, giống hình học và $K^2$ của các mặt quen thuộc.

## Kiến thức cần có

Từ Chương 1 bạn cần dãy phổ của một ảnh trực tiếp (@cor:shfc-leray).

Từ Chương 2 bạn cần các tích (@thm:cech-kunneth), công thức chiếu (@prop:cech-projection) và phép đổi cơ sở phẳng (@thm:cech-flat-base-change).

Từ Chương 3 bạn cần đối đồng điều của $\mathbb{P}^n$ và của các phân thớ xạ ảnh (@thm:cpsp-cohomology, @cor:cpsp-numbers, @thm:cpsp-projective-bundle), các siêu mặt (@prop:cpsp-hypersurface) và @eq:cpsp-euler-sequence.

Từ Chương 4 bạn cần các đặc trưng Euler (@prop:sfin-euler) và giống số học (@def:sfin-arithmetic-genus, @eq:sfin-plane-genus). Bạn cũng cần @thm:sfin-serre, @thm:sfin-proper, @cor:sfin-functions và các bó dồi dào (@thm:sfin-ample, @prop:sfin-ample-finite).

Từ Chương 5 bạn cần tính đối ngẫu trên một lược đồ xạ ảnh trơn (@cor:sdua-smooth, @prop:sdua-cm-rules).

Từ Chương 6 bạn cần bậc trên một đường cong (@def:rrcv-degree, @thm:rrcv-degree, @prop:rrcv-pullback, @prop:rrcv-ample, @cor:rrcv-sections), @lem:rrcv-finite và giống của một đường cong kỳ dị (@prop:rrcv-singular-genus). Các ví dụ và các lời giải còn dùng @thm:rrcv-riemann-roch, @thm:rrcv-hurwitz, @prop:rrcv-genus-zero, @ex:rrcv-genus-two và @ex:rrcv-artin-schreier.

Từ G13 bạn cần các ước và các phân thớ đường (@thm:lbd-cartier-pic, @def:lbd-effective, @thm:lbd-factorial, @prop:lbd-zeros, @prop:lbd-open, @cor:lbd-pic-pn, @prop:lbd-cone, @ex:lbd-projective-cone), các ánh xạ đến không gian xạ ảnh (@thm:lbd-maps) và các bó dồi dào (@def:lbd-ample, @thm:lbd-ample, @lem:lbd-ample-rules). Về các phép nổ và các phân thớ bạn cần @def:prj-blow-up, @prop:prj-blow-up-pieces, @prop:prj-strict, @prop:prj-segre và @def:fop-projective-bundle. Về các lược đồ trơn bạn cần @thm:smo-regular, @def:smo-canonical, @cor:smo-hypersurface, @thm:smo-adjunction, @prop:smo-permanence, @prop:smo-locally-free và @lem:smo-det. Một lời giải dùng @prop:vlc-graph.

Từ A6 bạn cần @thm:jrad-nakayama. Từ A7 bạn cần các vành địa phương chính quy (@thm:rlr-domain, @prop:rlr-dimension-one, @prop:rlr-quotient, @thm:rlr-graded), @thm:pdec-zero-divisors, @prop:kpit-ufd và @prop:hsam-hypersurface. Từ A10 bạn cần giải thức Koszul (@thm:exto-koszul-regular).

Chương này bắt đầu từ các mặt bậc ba trong G7 (@thm:cubs-27, @thm:cubs-five-planes), và hai lời giải dùng @thm:cubs-27 và @thm:cubs-six-points. Chương so sánh các kết quả của mình với G7: định lý Bézout (@def:bzt-number, @thm:bzt-bezout) và các phép nổ của mặt phẳng (@cor:blw-negative, @thm:blw-classes, @thm:blw-resolution, @thm:blw-noether). Không có chứng minh nào trong phần chính phụ thuộc vào các kết quả đó.

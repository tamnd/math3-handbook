---
title: "Riemann-Roch cho đường cong"
source: content/G14-cohomology-of-schemes/06-riemann-roch-curves/index.md
source_hash: "5e99488b"
translator: agent
reviewed_by: ""
---

Hãy lấy một đường cong xạ ảnh trơn $C$ và một điểm $P$ trên đó. Với mỗi $n$, ta đếm số hàm độc lập tuyến tính có tại $P$ một cực điểm cấp nhiều nhất là $n$ và không có cực điểm nào khác. Trên đường thẳng xạ ảnh, số này là $n + 1$. Trên đường cong $y^2 = x^5 + 1$ với điểm duy nhất ở vô cực, có hai bước mà số này không tăng (@fig:rrcv-gaps). Sau đó, mỗi bước nó tăng thêm một, và luôn kém hai đơn vị so với đường thẳng. Hai bước còn thiếu ấy đo cái gì?

::: figure fig:rrcv-gaps {fig=g14-rrcv-gaps width=0.95}
Số chiều của $L(nP)$ với điểm ở vô cực của $y^2 = x^5 + 1$. Không có hàm nào có một cực điểm cấp $1$ hoặc $3$ tại đó. Đường nét đứt là $n + 1 - g$ với $g = 2$, và từ $n = 3$ trở đi, đường này cho ta số chiều.
:::

Hai bước đó đo giống $g = h^1(C, \mathcal{O}_C)$, một số thuộc về đường cong chứ không thuộc về điểm. Định lý Riemann-Roch cho ta số chiều của không gian các lát cắt của mọi phân thớ đường. Với một phân thớ đường bậc $d$, số chiều này là $d + 1 - g$ cộng với số chiều của một không gian các dạng vi phân có các không điểm cho trước.

Với đối đồng điều, định lý tách thành hai nửa. Nửa thứ nhất là $\chi(\mathcal{L}) = d + 1 - g$, và ta lấy đẳng thức này làm định nghĩa của $d$. Phần việc chính nằm ở các quy tắc để tính bậc này. Nửa thứ hai là tính đối ngẫu của Chương 5, biến $H^1$ thành các dạng vi phân. Không nửa nào cần đến một đường cong trơn hay một trường đóng đại số.

Sau đó ta nhúng các đường cong vào không gian xạ ảnh, rồi nghiên cứu các đường cong kỳ dị, các ánh xạ giữa các đường cong, các đường cong chính tắc và các phân thớ vectơ.

## Mục tiêu

Sau chương này bạn có thể:

- tính bậc của một phân thớ vectơ trên một đường cong xạ ảnh bất kỳ trên một trường;
- phát biểu và chứng minh định lý Riemann-Roch cho các bó tự do địa phương;
- dựa vào bậc để quyết định một phân thớ đường có là dồi dào, sinh bởi các lát cắt toàn cục hay rất dồi dào hay không;
- mô tả các đường cong có giống $0$, và các đường cong có giống $1$ với một điểm hữu tỉ, trên một trường bất kỳ;
- tìm giống, nhóm Picard và bó đối ngẫu hóa của một đường cong có các điểm nút và các điểm lùi;
- dùng công thức Hurwitz trong mọi đặc số;
- tìm các phương trình của các đường cong chính tắc có giống $3$, $4$ và $5$.

## Kiến thức cần có

Từ Chương 1 bạn cần các ảnh trực tiếp (@prop:shfc-direct-image, @cor:shfc-leray), nhóm Picard xem như một nhóm $H^1$ (@cor:shfc-picard) và các mở rộng (@prop:shfc-ext-one).

Từ Chương 2 bạn cần @thm:cech-compare, công thức chiếu (@prop:cech-projection) và phép đổi cơ sở phẳng (@thm:cech-flat-base-change). Các lời giải còn dùng các tích (@thm:cech-kunneth).

Từ Chương 3 bạn cần @cor:cpsp-numbers, các giao đầy đủ (@thm:cpsp-intersection) và các phân thớ trên đường thẳng (@def:cpsp-splitting-type, @thm:cpsp-splitting).

Từ Chương 4 bạn cần các đặc trưng Euler (@prop:sfin-euler), phép tháo gỡ (@lem:sfin-devissage) và giống số học (@def:sfin-arithmetic-genus, @eq:sfin-plane-genus). Bạn cũng cần @thm:sfin-serre, @thm:sfin-proper, @cor:sfin-functions và các bó dồi dào (@thm:sfin-ample, @prop:sfin-ample-finite, @cor:sfin-ample-reduced).

Từ Chương 5 bạn cần bó đối ngẫu hóa (@def:sdua-dualizing, @cor:sdua-smooth, @eq:sdua-hypersurface, @eq:sdua-complete-intersection, @prop:sdua-finite) và tính đối ngẫu (@prop:sdua-cm-rules, @thm:sdua-duality). Bạn cũng cần các thặng dư (@prop:sdua-repartitions, @thm:sdua-residues, @ex:sdua-node-cusp).

Từ G13 bạn cần các phân thớ đường và các ước (@thm:lbd-cartier-pic, @thm:lbd-factorial, @prop:lbd-zeros, @thm:lbd-maps, @thm:lbd-ample, @lem:lbd-ample-rules). Về các cấu xạ bạn cần @prop:mph-closed-points, @thm:mph-fibre-dimension, @thm:mph-normalization, @thm:mph-affine-local, @prop:vlc-constants, @prop:vlc-proper-rules, @prop:qcoh-nakayama, @thm:qcoh-serre và @ex:flm-conic. Về các vi phân bạn cần @lem:smo-det, @prop:smo-fields và @thm:smo-sequences.

Từ A6 bạn cần @thm:flen-length-additive và @thm:jrad-nakayama, và từ A7 bạn cần @thm:pdec-zero-divisors và @prop:kpit-avoidance.

Chương này so sánh các kết quả của nó với G7: các ước (@thm:cdiv-degree, @thm:cdiv-riemann-roch, @thm:cdiv-hurwitz), các phân bố (@def:cdiv-repartition, @def:cdiv-index, @prop:cdiv-index, @prop:cdiv-canonical) và các đường cong phẳng (@def:blw-delta, @thm:blw-genus). Không có chứng minh nào ở đây phụ thuộc vào các kết quả đó.

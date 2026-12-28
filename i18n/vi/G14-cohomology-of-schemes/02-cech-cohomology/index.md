---
title: "Đối đồng điều Čech"
source: content/G14-cohomology-of-schemes/02-cech-cohomology/index.md
source_hash: "3d6371cf"
translator: agent
reviewed_by: ""
---

Có hay không một đa thức $f$ theo $x$ và $y$, chia cho một lũy thừa của $x$, và một đa thức $g$, chia cho một lũy thừa của $y$, sao cho
$$ \frac{1}{xy} = \frac{f(x, y)}{x^a} - \frac{g(x, y)}{y^b} \ ? $$
Không. Trong phân thức thứ nhất, mọi đơn thức đều có số mũ của $y$ không âm, và trong phân thức thứ hai, mọi đơn thức đều có số mũ của $x$ không âm. Đơn thức $x^{-1}y^{-1}$ không có tính chất nào trong hai tính chất này. Các số mũ được vẽ trong @fig:cech-punctured: hai phân thức đi tới ba góc phần tư của lưới, và góc phần tư thứ tư còn thiếu.

::: figure fig:cech-punctured {fig=g14-cech-punctured width=0.85}
Các đơn thức $x^ay^b$, mỗi đơn thức ở vị trí $(a, b)$ của nó. Các hàm trên phần $x \neq 0$ của mặt phẳng dùng các vị trí có $b \geq 0$. Các hàm trên phần $y \neq 0$ dùng các vị trí có $a \geq 0$. Trên phần giao, mọi vị trí đều được phép. Không có tổng nào của hai loại đầu chứa một đơn thức với $a \leq -1$ và $b \leq -1$. Trên đường thẳng $a + b = -d$ có $d - 1$ vị trí như vậy.
:::

Hai phần $x \neq 0$ và $y \neq 0$ của mặt phẳng phủ mặt phẳng bỏ đi gốc tọa độ. Một phân thức trên phần giao mà không phải là hiệu của hai hàm trên hai phần thì là một cản trở, như trong Chương 1. Vậy các đơn thức còn thiếu hẳn phải là nhóm $H^1$ của mặt phẳng bỏ đi gốc tọa độ. Điều này đúng, và đây là một phép tính chỉ dùng các đa thức. Trong phép tính đó không có bó nội xạ hay bó nhão nào.

Lý do nằm ở một định lý: trên một lược đồ afin, một bó tựa mạch lạc không có đối đồng điều bậc cao. Vậy một phủ gồm các tập mở afin không giấu thông tin nào, và các lát cắt trên các mảnh và trên các phần giao của chúng xác định mọi nhóm $H^i$. Trong chương này ta chứng minh định lý đó cho mọi vành. Sau đó ta tính toán.

## Mục tiêu

Sau chương này bạn có thể:

- viết phức Čech của một phủ và tính đối đồng điều của nó bằng các đơn thức;
- chứng minh rằng các bó tựa mạch lạc trên một lược đồ afin không có đối đồng điều bậc cao, và dùng điều này cho mọi phủ afin của một lược đồ tách;
- quyết định bằng một nhóm đối đồng điều xem một lược đồ có là afin hay không;
- tính các ảnh trực tiếp bậc cao trên các tập mở afin, và chuyển chúng qua một phép đổi cơ sở phẳng;
- nhân các lớp bằng tích cup, và tìm đối đồng điều của tích của hai lược đồ trên một trường.

## Kiến thức cần có

Từ Chương 1 bạn cần đối đồng điều của các môđun (@thm:shfc-compare), giải thức nhão có tính hàm tử của Godement (@prop:shfc-godement), các hàm lũy linh (@prop:shfc-thickening) và các ảnh trực tiếp bậc cao (@prop:shfc-direct-image, @cor:shfc-leray).

Từ A10 bạn cần các phức, các phép đồng luân và các phức kép (Chương 1, @cor:chcx-rows-qis), các dãy khớp dài (Chương 2), phép kéo lùi các lớp và dãy Mayer-Vietoris (@prop:drvf-pullback, @thm:drvf-mayer-vietoris). Bạn cũng cần định lý Künneth cho các phức (@thm:exto-kunneth) và [[cech-complex-cover|phức Čech]] cùng với [[cech-to-derived-spectral-sequence|dãy phổ]] của nó (@thm:grss-cech).

Từ G13 bạn cần các bó tựa mạch lạc (@thm:qcoh-affine, @cor:qcoh-sections-exact, @prop:qcoh-operations, @thm:qcoh-closed, @thm:qcoh-direct-image), các lược đồ tựa compact và tựa tách (@def:schm-qcqs), tiêu chuẩn @thm:schm-affine-criterion, mặt phẳng bỏ đi gốc tọa độ (@prop:aff-punctured), các lược đồ tách (@prop:vlc-affine-intersection, @prop:vlc-separated-rules), các tích thớ (@lem:fpr-affine, @lem:fpr-open) và các cấu xạ phẳng (@prop:flm-affine). Từ A7 bạn cần địa phương hóa, các môđun phẳng và tính phẳng trung thành (@def:flt-faithfully-flat). Một bài tập dùng các iđêan nguyên tố có độ cao một của một miền nguyên chuẩn tắc (@eq:lbd-intersection).

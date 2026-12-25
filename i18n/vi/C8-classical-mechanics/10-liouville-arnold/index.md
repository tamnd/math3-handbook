---
title: "Định lý Liouville-Arnold"
source: content/C8-classical-mechanics/10-liouville-arnold/index.md
source_hash: "977b2c9b"
translator: agent
reviewed_by: ""
---

Một hành tinh trở về chỗ cũ sau một chu kỳ. Đường cong của @fig:larn-opening không bao giờ trở về, nhưng nó không phải là không có trật tự: nó có hai tần số, và nó lấp đầy một hình chữ nhật một cách đều đặn. Một vật rắn tự do chuyển động theo cách tương tự. Các lần chạy của con lắc kép trong Chương 2 trông khác hẳn: hai chuyển động có điểm xuất phát gần như giống nhau tách xa nhau rất nhanh. Điều gì tạo ra sự khác biệt?

::: figure fig:larn-opening {fig=c8-larn-opening width=0.95}
Các chuyển động của hai dao động tử không tác dụng lên nhau, trong mặt phẳng của $q^1$ và $q^2$. (a) Các tần số là $1$ và $2$. Quỹ đạo khép lại sau thời gian $2\pi$. (b) Các tần số là $1$ và $\sqrt2$, đến thời điểm $80$. Quỹ đạo không bao giờ khép lại, và nó đến gần mỗi điểm của hình chữ nhật.
:::

Câu trả lời của chương này là một phép đếm. Một hệ có $n$ bậc tự do và có $n$ tích phân đầu độc lập, giao hoán Poisson, chuyển động trên các xuyến có số chiều $n$. Trong các góc thích hợp, mỗi chuyển động trên một xuyến như vậy là một đường thẳng với tốc độ không đổi. Đây là định lý của Liouville và Arnold. Diện tích của $n$ đường cong kín trên các xuyến cho các động lượng tốt nhất. Chúng là các biến tác dụng, và chúng biến các phương trình Hamilton thành $I' = 0$ và $\varphi' = \nu(I)$.

## Mục tiêu

Sau chương này, bạn có thể:

- quyết định xem các hàm đã cho có làm cho một hệ khả tích không, và tìm nơi chúng phụ thuộc;
- giải thích vì sao một tập mức chính quy compact của $n$ tích phân đầu là một xuyến;
- tìm một cơ sở của một nhóm con rời rạc của $\mathbb{R}^n$;
- nói chuyển động nào trên một xuyến là tuần hoàn, chuyển động nào là trù mật, và tính các trung bình theo thời gian của chúng;
- tính các tác dụng như các diện tích, và các chu kỳ như các đạo hàm của tác dụng, bằng tay và trên máy tính;
- dựng các biến tác dụng-góc, và nói chúng không tồn tại ở đâu;
- tìm các tần số của một trường xuyên tâm, và giải thích vì sao bài toán Kepler chỉ có một tần số.

## Kiến thức cần có

Từ Chương 8 bạn cần móc Poisson (@def:cano-poisson-bracket), @prop:cano-bracket-fields và các tọa độ chính tắc (@def:cano-canonical-coordinates). Từ Chương 1 bạn cần thế năng hiệu dụng (@def:nwtn-effective-potential) và chu kỳ của con lắc (@prop:nwtn-pendulum-period). Từ G4 bạn cần các tập mức chính quy (@thm:sie-regular-level-set), các lát cắt địa phương của phép ngập (@thm:sie-submersion-sections), các trường đầy đủ (@thm:vff-compact-complete), các dòng giao hoán (@thm:vff-commuting-flows), các tác động trơn của [[lie-group|nhóm Lie]] (@def:lgp-smooth-action) và bổ đề Poincaré (@thm:drc-poincare-lemma). Mục 10.5 dùng định lý Stone-Weierstrass của N3 (@thm:sw-complex).

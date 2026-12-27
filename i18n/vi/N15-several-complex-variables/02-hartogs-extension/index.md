---
title: "Hiện tượng thác triển Hartogs"
source: content/N15-several-complex-variables/02-hartogs-extension/index.md
source_hash: "1a9af92e"
translator: agent
reviewed_by: ""
---

Trong mặt phẳng, ta dễ dàng xây dựng một hàm chỉnh hình có một điểm xấu. Hàm $\frac1z$ chỉnh hình ở mọi nơi trừ tại 0, và không có cách chọn giá trị nào tại 0 sửa được khuyết điểm này.

Hãy thử làm như vậy với hai biến $z$ và $w$. Bạn muốn có một hàm chỉnh hình trên $\mathbb{C}^2$ trừ tại gốc tọa độ. Công thức $\frac1z$ xấu trên cả đường thẳng $z = 0$. Công thức $\frac{1}{z^2 + w^2}$ xấu trên hai đường thẳng, còn $\frac{1}{z - w^2}$ xấu trên một đường cong. Trong @fig:hart-poles, mỗi đường cong xấu đi vào hình cầu nhỏ đều lại đi ra khỏi hình cầu đó, rồi đi tiếp đến rìa của hình vẽ.

::: figure fig:hart-poles {fig=n15-hart-poles width=0.95 panels=2}
Bên trái: trong mặt phẳng, một cực điểm nằm gọn trong một lỗ. Bên phải: phần thực của $\mathbb{C}^2$ với các cực điểm của $\frac1z$, của $\frac{1}{z - w^2}$ và của $\frac{1}{z - w}$. Mỗi đường cong trong số này chạy qua lỗ rồi ra khỏi lỗ.
:::

Có thể ta chưa tìm ra công thức đúng. Cũng có thể không có công thức nào như vậy. Chương này chứng minh rằng không có. Nếu một hàm của hai hay nhiều biến chỉnh hình ở xung quanh một lỗ, thì hàm đó cũng chỉnh hình trong lỗ: các giá trị ở xung quanh lỗ xác định một thác triển duy nhất. Hurwitz chỉ ra điều này cho $\mathbb{C}^2 \setminus \{0\}$ vào năm 1897, và Hartogs tổng quát hóa kết quả này vào năm 1906.

Chứng minh thứ nhất dùng công thức Cauchy trên các đường tròn đi vòng quanh lỗ. Chứng minh thứ hai dùng phương trình $\bar\partial u = f$. Trong mặt phẳng, hiếm khi có một nghiệm với giá compact. Với hai hay nhiều biến, luôn có một nghiệm như vậy khi $f$ có giá compact và thỏa mãn điều kiện $\bar\partial f = 0$. Sự khác biệt này lấp kín lỗ.

Ở cuối chương, lỗ trở lại. Trên $\mathbb{C}^2$ bỏ đi gốc tọa độ, có một phương trình $\bar\partial u = f$ với $\bar\partial f = 0$ mà không có nghiệm. Vậy lỗ không lộ ra qua các hàm chỉnh hình, nhưng lộ ra qua phương trình.

## Mục tiêu

Sau chương này bạn có thể:

- thác triển một hàm từ một hình Hartogs bằng một tích phân trên một đường tròn, và tính thác triển đó;
- khai triển một hàm trên một miền Reinhardt thành chuỗi Laurent, và tìm miền lớn hơn mà trên đó chuỗi hội tụ;
- giải $\bar\partial u = f$ trong mặt phẳng, và nói khi nào nghiệm có giá compact;
- giải $\bar\partial u = f$ với nghiệm có giá compact khi $n \ge 2$, và từ đó chứng minh định lý về các lỗ compact;
- quyết định xem một tập có bỏ được hay không: một điểm, một tập compact, tập không điểm của một hàm, tập nghiệm của hai phương trình;
- giải $\bar\partial u = f$ cho các dạng trên một đa đĩa;
- đưa ra một dạng đóng trên $\mathbb{C}^2 \setminus \{0\}$ mà không khớp.

## Kiến thức cần có

Từ Chương 1 ta dùng:

- @thm:hsev-equivalent, @thm:hsev-taylor, chuỗi hình học @eq:hsev-geometric và công thức thể tích @eq:hsev-volume;
- @thm:hsev-identity, @thm:hsev-maximum, @thm:hsev-weierstrass và, cho một bài tập, @exr:hsev-hurwitz;
- các dạng kiểu $(p, q)$ với @prop:hsev-dbar và @eq:hsev-compatible, cùng các đa tạp con, @def:hsev-submanifold.

N5 trình bày lý thuyết cho trường hợp một biến:

- các công thức Cauchy: @prop:cint-green, @thm:cif-integral-formula, @prop:cif-integral-holomorphic, @prop:cif-mean-value, @prop:cif-trapezoid-error;
- không điểm và điểm kỳ dị: @prop:cif-zeros-isolated, @thm:cif-identity, @thm:laur-laurent, @prop:laur-uniqueness, @thm:laur-riemann-removable, @thm:argp-argument-principle.

Từ N2 ta dùng định hướng của biên, @thm:green-general. Từ G4 ta dùng các hàm cắt trơn, @prop:pou-cutoff. Từ N3 ta dùng @cor:mcont-nearest-point và @thm:baire-category. Từ N6 ta dùng @thm:mct-dominated, @thm:mct-parameter-continuity, @thm:mct-parameter-derivative, @thm:fub-fubini, @thm:cvar-polar và @prop:cvar-power-integrable.

Như trước, một *miền* là một tập mở, liên thông và khác rỗng, còn $D(a, r)$ và $C(a, r)$ là đĩa và đường tròn trong mặt phẳng. Với $z \in \mathbb{C}^n$ và $n \ge 2$, ta thường viết $z = (z', w)$ với $z' \in \mathbb{C}^{n-1}$. Các chương trình nằm ở `examples/N15/hartogs/`.

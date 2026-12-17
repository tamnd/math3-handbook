---
title: "Cắt một mặt nón: đường tròn, đường elip, parabol và đường hypebol"
source: content/S24-precalculus/04-conic-sections/index.md
source_hash: "da71c511"
translator: agent
reviewed_by: ""
---

Chiếu một chiếc đèn pin thẳng vào tường, vệt sáng là một đĩa tròn. Nghiêng đèn đi một chút, đĩa tròn kéo dài thành một hình bầu dục. Nghiêng thêm nữa, hình bầu dục mở ra: một đầu chạy dài trên tường và không bao giờ quay lại. Chùm sáng của đèn pin là một hình nón ánh sáng, và bức tường là một mặt phẳng cắt nó. Một mặt phẳng có thể cắt ra từ một mặt nón bao nhiêu loại đường cong khác nhau, và phương trình của chúng là gì?

::: figure fig:con-opening {fig=s24-con-opening width=0.95}
Một mặt nón kép nhìn từ bên cạnh, bị cắt bởi một mặt phẳng nhìn theo cạnh (đường đậm). (a) Một mặt phẳng vuông góc với trục cắt ra một đường tròn. (b) Một mặt phẳng nghiêng ít hơn các đường sinh của mặt nón cắt ra một đường cong kín hình bầu dục, một đường elip. (c) Một mặt phẳng song song với một đường sinh cắt ra một parabol. (d) Một mặt phẳng dốc hơn cắt cả hai nửa của mặt nón, theo hai nhánh của một đường hypebol.
:::

@fig:con-opening cho thấy câu trả lời mà người Hy Lạp đã tìm ra từ hơn hai nghìn năm trước. Ngoài một vài nhát cắt qua đỉnh của mặt nón, có đúng bốn loại đường cong: đường tròn, đường elip, parabol và đường hypebol. Chương này chứng minh điều đó, cho mỗi đường cong một định nghĩa bằng khoảng cách trong mặt phẳng, và tìm phương trình của nó. Cuối cùng, mọi phương trình bậc hai theo $x$ và $y$ không có số hạng $xy$ hóa ra đều là một trong những đường cong này, hoặc một mảnh vỡ của một đường như vậy.

::: note {for=teachers}
@sec:con-slices cắt một mặt nón bằng một mặt phẳng và tìm phương trình của nhát cắt trong hệ tọa độ của mặt phẳng, với một dấu quyết định loại đường cong. @sec:con-ellipse định nghĩa đường elip bằng tổng khoảng cách đến hai tiêu điểm, tìm phương trình của nó, và chứng minh bằng các mặt cầu Dandelin rằng các nhát cắt của @sec:con-slices là đường elip theo nghĩa này. @sec:con-hyperbola làm điều tương tự cho hiệu các khoảng cách, và tìm các đường tiệm cận. @sec:con-parabola chỉ ra rằng mọi parabol có cùng một hình dạng và parabol là giới hạn của các đường elip có một đầu cố định. @sec:con-general phân loại các phương trình $Ax^2 + Cy^2 + Dx + Ey + F = 0$ bằng cách hoàn thành bình phương. Các lỗi thường gặp là về dấu: học sinh viết $c^2 = a^2 + b^2$ cho đường elip và $c^2 = a^2 - b^2$ cho đường hypebol. Học sinh cũng lấy mẫu số lớn hơn nằm dưới $y^2$ làm hướng $x$, và quên rằng hoàn thành bình phương làm thay đổi hằng số. Tiêu điểm và đường chuẩn của mỗi đường cong sẽ được bàn ở Chương 5.
:::

## Mục tiêu

Sau chương này bạn có thể:

1. cho biết một mặt phẳng cắt ra từ một mặt nón loại đường cong nào, dựa vào độ nghiêng của mặt phẳng, và gọi tên các nhát cắt qua đỉnh;
2. định nghĩa đường elip và đường hypebol bằng khoảng cách đến hai tiêu điểm, và thiết lập các phương trình $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$ và $\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1$ của chúng;
3. tìm các đỉnh, các tiêu điểm, các trục và các đường tiệm cận từ một phương trình, và phác họa đường cong;
4. giải thích vì sao mọi parabol có cùng một hình dạng, và vì sao một parabol là giới hạn của các đường elip;
5. hoàn thành bình phương trong $Ax^2 + Cy^2 + Dx + Ey + F = 0$, xác định đó là đường cong nào, và tìm tâm hoặc đỉnh của nó.

## Kiến thức cần có

Từ S1, bạn cần [[cone|khối nón]] và [[sphere|khối cầu]]. Từ S12, bạn cần [[distance-formula|công thức khoảng cách]], [[equation-of-circle|phương trình đường tròn]], [[pythagorean-theorem|định lý Pythagore]] và [[similar-figures|các hình đồng dạng]]. Từ S15, bạn cần [[completing-the-square|phương pháp hoàn thành bình phương]], [[parabola|parabol]] $y = ax^2$ cùng [[axis-of-symmetry|trục đối xứng]] của nó, và [[vertex-form|dạng đỉnh]]. Từ S16, bạn cần [[tangent-to-circle|tiếp tuyến của đường tròn]] và @thm:cir-equal-tangents, và từ S17, các [[slant-asymptote|tiệm cận xiên]] của một đồ thị. Từ @sec:new-from-old, bạn cần các phép tịnh tiến và co giãn đồ thị trong @sec:nfo-transformations.

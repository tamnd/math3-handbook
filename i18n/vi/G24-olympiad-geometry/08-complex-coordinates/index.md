---
title: "Số phức làm tọa độ"
source: content/G24-olympiad-geometry/08-complex-coordinates/index.md
source_hash: "1595f674"
translator: agent
reviewed_by: ""
---

Hãy vẽ một tam giác $ABC$ bất kỳ. Trên mỗi cạnh, hãy vẽ một tam giác đều nằm bên ngoài $ABC$ và đánh dấu tâm của nó. Ba tâm có vẻ tạo thành một tam giác đều (@fig:cxg-opening). Nếu chứng minh bằng cách biến đổi góc, ta phải xét nhiều trường hợp của hình vẽ. Có một chứng minh ngắn nào đúng cho mọi tam giác không?

::: figure fig:cxg-opening {fig=g24-cxg-opening width=0.6}
Ba tam giác đều dựng trên ba cạnh của một tam giác, cả ba đều nằm bên ngoài nó. Các tâm $P$, $Q$, $R$ của chúng có vẻ tạo thành một tam giác đều, vẽ bằng nét đứt.
:::

Có. Hãy viết mỗi điểm thành một số phức. Khi đó điều kiện để ba điểm tạo thành một tam giác đều là một đẳng thức bậc nhất, và tâm của tam giác này là một trung bình cộng. Điều phải chứng minh trở thành một đồng nhất thức giữa các đa thức bậc một, và @sec:cxg-similar kiểm tra nó. Cũng chứng minh ấy cho một tam giác thứ hai, khi mỗi tam giác đều được vẽ cùng phía với $ABC$ đối với đường thẳng chứa cạnh của nó. Tam giác thứ hai này chỉ là một điểm khi $ABC$ đều.

S23 xây dựng số phức, số phức liên hợp, môđun, acgumen và căn của đơn vị. Chương này dùng số phức làm tọa độ cho hình học Olympic.

## Mục tiêu

Sau chương này, bạn có thể:

1. chuyển trung điểm, đường thẳng song song và vuông góc, điểm thẳng hàng, góc định hướng và bốn điểm trên một đường tròn thành các đẳng thức có số phức liên hợp;
2. tính trên đường tròn đơn vị dây cung, tiếp tuyến, chân đường vuông góc, giao điểm của hai dây cung và của hai tiếp tuyến, và trực tâm;
3. viết tâm đường tròn nội tiếp theo các căn bậc hai của số phức của ba đỉnh, và chọn đúng các căn bậc hai này;
4. dùng các phép biến hình $z \mapsto \alpha z + \beta$ cho tam giác đồng dạng và tam giác đều;
5. xác định khi nào số phức phù hợp với bài toán, viết một lời giải bằng số phức với đủ các trường hợp, và kiểm tra một phỏng đoán bằng một chương trình.

## Kiến thức cần có

Từ S23, bạn cần số phức liên hợp, môđun, dạng lượng giác và căn của đơn vị (@prop:cx-conj-rules, @prop:plane-modulus-rules, @thm:plane-triangle, @def:moivre-exp-i-theta, @prop:moivre-exp-rules, @prop:polar-equal, @prop:polar-quotient, @prop:polar-rotate-about, @thm:uni-nth-roots, @eq:uni-polygon, @prop:uni-equilateral). Từ S16, bạn cần tiếp tuyến và góc nội tiếp (@thm:cir-tangent-radius, @thm:cir-inscribed, @cor:cir-semicircle). Từ Chương 1, bạn cần góc định hướng (@def:dan-directed-angle, @prop:dan-laws, @def:dan-orientation, @lem:dan-orientation, @prop:dan-signed, @thm:dan-concyclic). Từ Chương 2, bạn cần điểm chính giữa của cung (@thm:cyq-arc-midpoint). Từ Chương 5, bạn cần trực tâm và đường tròn chín điểm (@prop:tcc-ah-om, @thm:tcc-nine-point). Từ Chương 6, bạn cần thương ứng với một góc định hướng (@eq:hmt-arg), phép đồng dạng xoắn (@def:hmt-spiral) và hai tam giác đồng dạng cùng hướng (@sec:hmt-same-sense). Các bài tập còn dùng @thm:fta-factor của S23 và @cor:tcc-incentre-excentre của Chương 5.

::: note {for=teachers}
Hãy để học sinh tự tìm lại mỗi công thức của @sec:cxg-dictionary và @sec:cxg-unit-circle một lần trước khi dùng. @sec:cxg-incentre là phần khó. Hãy giao cho lớp @ex:cxg-imo2020 và cho một nửa lớp thử dùng số phức: so sánh hai cách làm dạy được nhiều hơn từng chứng minh riêng lẻ. Hãy hỏi về mọi mẫu số và về trường hợp mẫu số bằng 0.
:::

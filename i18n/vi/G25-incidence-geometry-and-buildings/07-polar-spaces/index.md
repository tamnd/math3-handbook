---
title: "Không gian cực"
source: content/G25-incidence-geometry-and-buildings/07-polar-spaces/index.md
source_hash: "107ff40b"
translator: agent
reviewed_by: ""
---

Lấy một bó thanh thẳng, gắn các đầu của chúng lên hai đường tròn nằm ngang, và xoay đường tròn phía trên một chút. Các thanh vẫn thẳng, nhưng cùng nhau các thanh tạo thành một mặt cong, là mặt của một số tháp làm mát. @fig:shlt-rods cho thấy mặt này. Mỗi điểm của mặt nằm trên hai thanh, mỗi họ một thanh. Hai thanh của cùng một họ không bao giờ cắt nhau. Hai thanh của hai họ khác nhau hoặc cắt nhau tại một điểm, hoặc song song, và trong không gian xạ ảnh, các thanh song song cắt nhau ở vô cực.

::: figure fig:shlt-rods {fig=g25-shlt-rods width=0.9}
Một hyperboloid một tầng làm bằng các thanh thẳng. Các thanh của một họ nghiêng sang trái, và các thanh của họ kia nghiêng sang phải. Mỗi điểm của mặt nằm trên một thanh của mỗi họ. Đường tròn ở giữa là tập các điểm có $z = 0$.
:::

Trong không gian xạ ảnh, mặt này trở thành một mặt bậc hai. Các điểm và các đường thẳng của mặt bậc hai này tuân theo một quy tắc ngắn: một điểm không nằm trên một đường thẳng thì cộng tuyến với đúng một điểm của đường thẳng đó, hoặc cộng tuyến với mọi điểm của đường thẳng đó. Chương này lấy quy tắc này làm một tiên đề, cùng với hai điều kiện nhỏ. Các không gian thỏa các tiên đề này là các không gian cực. Các không điểm của các dạng thay phiên, các dạng Hermite và các dạng toàn phương cho các ví dụ trong mỗi số chiều và trên mỗi trường.

Chỉ từ các tiên đề, ta chứng minh rằng các không gian con trong đó hai điểm bất kỳ cộng tuyến là các không gian xạ ảnh, và rằng các không gian con tối đại trong số đó đều có cùng một số chiều. Trên một trường hữu hạn, ta đếm các điểm và các không gian con tối đại của sáu họ dạng. Sau đó ta gặp mặt bậc hai Klein, mà các điểm của nó là các đường thẳng của một không gian xạ ảnh số chiều $3$. Cuối cùng, ta phát biểu, không chứng minh, định lý của Tits liệt kê các không gian cực có hạng ít nhất $3$.

## Mục tiêu

Sau chương này, bạn có thể:

- kiểm tra các tiên đề của một không gian cực, và nói vì sao tháp afin không thỏa các tiên đề, còn bổ sung xạ ảnh của tháp thì thỏa;
- chứng minh rằng các không gian con hoàn toàn kỳ dị của một dạng thay phiên, một dạng Hermite hoặc một dạng toàn phương tạo thành một không gian cực;
- chứng minh từ các tiên đề rằng mỗi không gian con kỳ dị là một không gian xạ ảnh, và rằng mọi không gian con kỳ dị tối đại có cùng một số chiều;
- đếm các điểm và các không gian con hoàn toàn kỳ dị tối đại của sáu họ dạng trên $\mathbb{F}_q$;
- chia các không gian con tối đại của một mặt bậc hai hyperbolic thành hai họ;
- chuyển đổi giữa các đường thẳng của $\mathbf{P}^3(F)$ và các điểm của mặt bậc hai Klein;
- nói định lý của Tits phát biểu điều gì, và chương này chứng minh những phần nào của định lý đó.

## Kiến thức cần có

Chương này làm việc trong một [[partial-linear-space|không gian tuyến tính bộ phận]] (@def:plax-partial-linear). Từ Chương 3, chương dùng các tiên đề của một không gian xạ ảnh tổng hợp (@def:vebl-space), cùng với cơ sở và số chiều (@thm:vebl-basis, @eq:vebl-dimension, @prop:vebl-hyperplane). Chương cũng dùng không gian $\mathbf{P}(V)$ trên một vành chia (@prop:vebl-linear) và định lý Desargues trong không gian (@thm:vebl-desargues). Từ A2, chương dùng các dạng thay phiên và các dạng toàn phương (@def:form-alternating, @def:form-quadratic-field, @thm:form-symplectic-basis), và bình phương ngoài (@thm:wedge-basis, @thm:wedge-decomposable, @thm:wedge-independence, @prop:wedge-product-rules). Từ A5, chương dùng các tự đẳng cấu và nhóm nhân của một trường hữu hạn (@thm:ffld-galois-cyclic, @prop:ffld-generators). Chương 9 của tập A15 chứng minh định lý mở rộng Witt. Chương này không dùng định lý đó: @sec:shlt-maximal chứng minh từ các tiên đề hệ quả mà ta cần, và @sec:shlt-counts đếm bằng phương pháp riêng của mục đó.

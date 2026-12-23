---
title: Các mặt ghép từ nhiều mảnh
source: content/N2-multivariable-calculus/15-stokes-gauss/03-sg-stokes-surface.md
source_hash: "5a2f755f"
translator: agent
reviewed_by: ""
---

Một mặt cầu, một mặt trụ cùng với nắp của nó, hay mặt ngoài của một cái lon, không thể cho bởi một mảnh chính quy duy nhất. Ta cắt một mặt như vậy thành các mảnh, áp dụng @thm:stokes-patch cho mỗi mảnh, rồi cộng lại. Các thông lượng cộng lại thành thông lượng qua toàn bộ mặt. Các tích phân đường cộng lại thành tích phân đường quanh bờ của toàn bộ mặt, vì mỗi cạnh bên trong được đi qua hai lần, mỗi lần theo một chiều, và hai lần đi triệt tiêu nhau. @fig:sg-stokes-cancellation cho thấy điều này với một mặt được cắt thành bốn mảnh.

::: figure fig:sg-stokes-cancellation {fig=n2-stokes-cancellation width=0.75}
Một mặt được cắt thành bốn mảnh, mỗi mảnh có đường cong biên của nó, được vẽ hơi lùi vào bên trong mảnh. Cả bốn mảnh có pháp tuyến hướng lên. Dọc theo mỗi cạnh bên trong, hai đường cong kề nhau chạy theo hai chiều ngược nhau, nên các tích phân đường của chúng triệt tiêu nhau. Phần còn lại là bờ ngoài của mặt, chạy ngược chiều kim đồng hồ khi nhìn từ trên xuống.
:::

## Định hướng của biên

Để có sự triệt tiêu, các định hướng của các mảnh phải khớp với nhau. Điều này cần một mặt định hướng, và một chiều trên bờ của nó khớp với định hướng đó.

::: definition def:sg-induced-orientation (Định hướng cảm sinh của biên) {lean="none: định nghĩa dùng một vectơ hướng vào trong một mặt cong, mà thư viện này chưa định nghĩa"}
Cho $S$ là một mặt với định hướng $\mathbf{n}$, có bờ $\partial S$ là hợp của hữu hạn đường cong đóng $C^1$ từng khúc. Một chiều trên các đường cong này là **định hướng cảm sinh** nếu, tại mỗi điểm $\mathbf{p}$ của $\partial S$ mà tại đó đường cong có vận tốc $\mathbf{v} \ne \mathbf{0}$, vectơ $\mathbf{n}(\mathbf{p}) \times \mathbf{v}$ hướng vào trong $S$. Ta viết $\partial S$ cho bờ với chiều này.
:::

Với mặt phẳng $xy$ và $\mathbf{n} = \mathbf{e}_3$, vectơ $\mathbf{e}_3 \times \mathbf{v} = (-v_2, v_1, 0)$ là $\mathbf{v}$ quay một phần tư vòng ngược chiều kim đồng hồ, nên định nghĩa này là @def:positively-oriented-boundary. Với một mảnh trên một hình chữ nhật và $\mathbf{n} = \mathbf{N}/\lVert \mathbf{N} \rVert$, định hướng cảm sinh là chiều của đường cong biên của @sec:sg-stokes-patch. Nói bằng lời: đi dọc theo $\partial S$ với đầu hướng theo $\mathbf{n}$, thì mặt nằm ở bên trái của bạn. Nếu ta đổi $\mathbf{n}$ thành $-\mathbf{n}$, chiều của $\partial S$ cũng đổi, và cả hai vế của công thức Stokes đổi dấu.

::: theorem thm:stokes-surface (Định lý Stokes) {lean="none: phát biểu dùng các mặt ghép từ nhiều mảnh và định hướng cảm sinh, mà thư viện này chưa định nghĩa"}
Cho $S$ là một mặt định hướng compact, gồm hữu hạn mảnh chính quy thuộc lớp $C^2$ chỉ gặp nhau dọc theo các cạnh của chúng, với định hướng $\mathbf{n}$. Cho bờ $\partial S$ của nó là hợp của hữu hạn đường cong đóng $C^1$ từng khúc, với định hướng cảm sinh. Cho $\mathbf{F}$ thuộc lớp $C^1$ trên một tập mở chứa $S$. Khi đó
$$ \oint_{\partial S} \mathbf{F} \cdot d\mathbf{r} = \iint_S \operatorname{curl} \mathbf{F} \cdot d\mathbf{S} . $$ {#eq:sg-stokes}
:::

Ta không chứng minh định lý này ở mức tổng quát như vậy. Giả sử các mảnh là các ánh xạ trên các hình chữ nhật, như trong @thm:stokes-patch. Giả sử thêm rằng mỗi cạnh bên trong là ảnh của một cạnh của hai hình chữ nhật, được đi qua theo hai chiều ngược nhau. Khi đó chứng minh là tổng của @eq:sg-stokes-patch trên các mảnh. Các tích phân thông lượng cộng lại theo @def:flux-integral, và các tích phân đường trên các cạnh bên trong triệt tiêu nhau. Một chứng minh đầy đủ phải chỉ ra rằng mỗi mặt của định lý có thể được cắt theo cách này, và nó cần một khái niệm chính xác về mặt có bờ. Đó là các công cụ của tập G4 Đa tạp. Với mỗi mặt trong chương này, ta đưa ra cách cắt bằng tay.

Định lý cần một định hướng. Dải Möbius của @prop:mobius-not-orientable không có định hướng, nên thông lượng của một rot qua nó không có nghĩa, và @thm:stokes-surface không nói gì về nó.

## Các hệ quả

Hai mặt $S_1$ và $S_2$ có cùng bờ và cùng chiều cảm sinh trên bờ đó thỏa mãn
$$ \iint_{S_1} \operatorname{curl} \mathbf{F} \cdot d\mathbf{S} = \iint_{S_2} \operatorname{curl} \mathbf{F} \cdot d\mathbf{S} , $$ {#eq:sg-same-boundary}
vì cả hai vế bằng cùng một tích phân đường. Vậy ta có thể chọn mặt dễ hơn, như trong @fig:sg-same-boundary.

::: example ex:sg-hemisphere-disc (Một nửa mặt cầu và một hình tròn)
Cho $\mathbf{F} = (y z, \ x z + x, \ x y)$ và cho $S$ là nửa trên của mặt cầu đơn vị với pháp tuyến hướng ra ngoài. Trường $(yz, xz, xy)$ là gradient của $xyz$, nên nó có rot $\mathbf{0}$ theo @chk:sg-curl-div, và $\operatorname{curl} \mathbf{F} = \operatorname{curl}(0, x, 0) = (0, 0, 1)$. Bờ của $S$ là đường tròn đơn vị, ngược chiều kim đồng hồ khi nhìn từ trên xuống. Hình tròn đơn vị $D$ trong mặt phẳng $xy$ với pháp tuyến $\mathbf{e}_3$ có cùng bờ với cùng chiều. Trên $D$, hàm dưới dấu tích phân là $\operatorname{curl} \mathbf{F} \cdot \mathbf{e}_3 = 1$, nên
$$ \iint_S \operatorname{curl} \mathbf{F} \cdot d\mathbf{S} = \iint_D 1 \, dA = \pi . $$
Phép tính trực tiếp trên nửa mặt cầu cần pháp tuyến của @eq:surf-sphere-normal và cho cùng con số đó (@exr:sg-hemisphere).
:::

Một [mặt kín]{.idx}, chẳng hạn một mặt cầu hay một mặt xuyến, không có bờ. Khi đó vế trái của @eq:sg-stokes bằng 0:
$$ \iint_S \operatorname{curl} \mathbf{F} \cdot d\mathbf{S} = 0 \quad \text{với mỗi mặt định hướng kín } S . $$ {#eq:sg-closed-curl}
Với mặt cầu, ta có thể thấy điều này bằng hai mảnh. Nửa trên và nửa dưới của mặt cầu với pháp tuyến hướng ra ngoài có cùng bờ là đường xích đạo, nhưng với hai chiều ngược nhau. Nhìn từ trên xuống, bờ của nửa trên chạy ngược chiều kim đồng hồ, còn bờ của nửa dưới chạy theo chiều kim đồng hồ. Vậy hai thông lượng triệt tiêu nhau.

Định lý Stokes cũng dùng được theo chiều ngược lại. Nó biến một tích phân đường khó thành một thông lượng qua một mặt do ta chọn.

::: example ex:sg-stokes-ellipse (Một tích phân đường qua một thông lượng)
Cho $C$ là đường cong mà mặt phẳng $z = y$ cắt mặt trụ $x^2 + y^2 = 1$, chạy ngược chiều kim đồng hồ khi nhìn từ trên xuống, và cho $\mathbf{F} = (-y^3, \ x^3, \ -z^3)$. Đường cong là một elip, và một phép tham số hóa trực tiếp cho một tích phân của $\sin^4$ và $\cos^4$. Thay vào đó, cho $S$ là phần của mặt phẳng nằm trong mặt trụ, đồ thị của $f(x, y) = y$ trên hình tròn đơn vị, với pháp tuyến hướng lên $(0, -1, 1)$. Bờ của nó với định hướng cảm sinh là $C$. Ở đây $\operatorname{curl} \mathbf{F} = (0, 0, 3x^2 + 3y^2)$, và theo @eq:surf-graph-flux
$$ \oint_C \mathbf{F} \cdot d\mathbf{r} = \iint_{x^2 + y^2 \le 1} 3(x^2 + y^2) \, dA = \int_0^{2\pi} \int_0^1 3 s^3 \, ds \, d\theta = \frac{3\pi}{2} . $$
:::

::: pitfall pit:sg-stokes-orientation (Khớp pháp tuyến với bờ)
Dấu trong định lý Stokes phụ thuộc vào sự khớp nhau giữa $\mathbf{n}$ và chiều của $\partial S$. Với pháp tuyến hướng ra ngoài trên nửa trên của mặt cầu, đường xích đạo phải chạy ngược chiều kim đồng hồ khi nhìn từ trên xuống, chứ không phải theo chiều kim đồng hồ. Trước khi dùng định lý, hãy kiểm tra quy tắc bàn tay phải tại một điểm của bờ.
:::

::: check chk:sg-stokes-surface
1. Cho $S$ là cái lon kín của @chk:surf-integral, với pháp tuyến hướng ra ngoài, và cho $\mathbf{F} = (x^2 z, \ e^y, \ \sin(xz))$. Không cần tính, hãy giải thích vì sao $\iint_S \operatorname{curl} \mathbf{F} \cdot d\mathbf{S} = 0$.
2. Cho $S$ là mặt xung quanh của mặt trụ $x^2 + y^2 = 1$, $0 \le z \le 1$, với pháp tuyến hướng ra ngoài. Bờ của nó gồm hai đường tròn. Tìm các chiều cảm sinh của chúng.
:::

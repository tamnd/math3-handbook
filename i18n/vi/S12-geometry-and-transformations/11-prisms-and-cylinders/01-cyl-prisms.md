---
title: Hình lăng trụ và mặt cắt
source: content/S12-geometry-and-transformations/11-prisms-and-cylinders/01-cyl-prisms.md
source_hash: "f9529e1f"
translator: agent
reviewed_by: ""
---

Một cây bút chì, một thanh sô-cô-la có hình tam giác ở mỗi đầu, và một căn phòng đều là hình lăng trụ. Trong mục này, bạn ôn lại các phần của một hình lăng trụ từ S7, và bạn cắt các hình lăng trụ bằng những mặt phẳng.

## Đáy và chiều cao

Ở S7, Chương 11, một [[prism|hình lăng trụ]] có hai đầu là cùng một đa giác, và một hình chữ nhật ứng với mỗi cạnh của một đầu. Trong chương này, ta gọi đầu nào cũng là đáy của hình lăng trụ. Ta viết $B$ cho diện tích đáy. Chiều cao $h$ của hình lăng trụ là khoảng cách giữa hai đầu.

Hãy nhìn @fig:cyl-parts. Hình lăng trụ thứ nhất đứng trên một đầu, nên đáy của nó ở dưới cùng và ở trên cùng. Hình lăng trụ thứ hai có dạng một ngôi nhà và nằm nghiêng. Đáy của nó là đầu hồi của ngôi nhà, một hình ngũ giác, chứ không phải hình chữ nhật nằm trên sàn. Chiều cao của nó là chiều dài của ngôi nhà.

::: figure fig:cyl-parts {fig=s12-cyl-parts width=0.8}
(a) Một hình lăng trụ đứng có hình tam giác ở mỗi đầu. Đầu trên là một đáy $B$, và $h$ là chiều cao. (b) Một hình lăng trụ có dạng ngôi nhà nằm nghiêng. Đáy $B$ của nó là hình ngũ giác ở phía trước, và chiều cao $h$ của nó là chiều dài của nó.
:::

Để tìm đáy của một hình lăng trụ, hãy tìm hai mặt là cùng một đa giác và nằm đối diện nhau. Nếu hình lăng trụ có nhiều hơn một cặp như thế, như một hình hộp, bạn có thể chọn cặp nào cũng được. Một hình hộp có ba cặp hình chữ nhật bằng nhau, nên mặt nào của hình hộp cũng có thể là đáy của nó.

Các mặt bên của các hình lăng trụ ở S7 là hình chữ nhật. Các hình lăng trụ này là hình lăng trụ đứng: các cạnh bên vuông góc với hai đầu. Ở phần sau của chương này, ta cũng đẩy đầu trên của một hình lăng trụ sang ngang. Khi đó các mặt bên trở thành hình bình hành, và hình lăng trụ nghiêng. Ta gọi một hình lăng trụ như thế là hình lăng trụ xiên. Chiều cao của nó vẫn là khoảng cách giữa hai mặt phẳng chứa hai đầu, đo vuông góc với chúng.

## Cắt một vật thể

Hãy cắt một ổ bánh mì, một quả dưa chuột hay một thanh sô-cô-la bằng dao. Mặt phẳng mà bạn nhìn thấy là hình dạng của vết cắt.

::: definition def:cyl-cross-section (Mặt cắt)
Một **mặt cắt** của một vật thể là hình phẳng tại chỗ một mặt phẳng cắt vật thể đó.
:::

Một vật thể có nhiều mặt cắt, mỗi mặt phẳng cắt nó cho một mặt cắt. Với một hình lăng trụ, các mặt phẳng hữu ích nhất là các mặt phẳng song song với đáy. @fig:cyl-cross-section cho thấy một hình lăng trụ có một ngũ giác đều ở mỗi đầu, và một hình trụ. Một mặt phẳng song song với đáy cắt mỗi vật thể theo một hình là bản sao của đáy.

::: figure fig:cyl-cross-section {fig=s12-cyl-cross-section width=0.8}
Các vật thể bị cắt bởi một mặt phẳng song song với đáy (nét đứt). (a) Mặt cắt của một hình lăng trụ có hình ngũ giác ở mỗi đầu là một hình ngũ giác bằng hai đầu. (b) Mặt cắt của một hình trụ là một hình tròn bằng hai đầu.
:::

::: proposition prop:cyl-same-section (Mặt cắt của một hình lăng trụ)
Mọi mặt cắt của một hình lăng trụ bởi một mặt phẳng song song với đáy của nó đều có cùng hình dạng và kích thước với đáy. Vậy mọi mặt cắt như thế đều có diện tích $B$. Điều này đúng cho cả hình lăng trụ đứng và hình lăng trụ xiên.
:::

::: proof
Đầu trên của hình lăng trụ là đáy được dời đi bởi một [[translation|phép tịnh tiến]]. Mỗi cạnh bên nối một đỉnh $P$ của đáy với đỉnh $P'$ của đầu trên, và mọi cạnh bên đều song song và có cùng độ dài. Một mặt phẳng song song với đáy, ở độ cao $t$ phía trên đáy, gặp mỗi cạnh bên tại cùng một phần $\frac{t}{h}$ độ dài của nó. Vậy mỗi đỉnh của mặt cắt là một đỉnh của đáy, được dời đi bởi cùng một phép tịnh tiến: phần $\frac{t}{h}$ của phép tịnh tiến từ đáy lên đầu trên. Các cạnh của mặt cắt nằm trên các mặt bên, và mỗi cạnh nối hai đỉnh đã được dời. Vậy mặt cắt là đáy được dời đi bởi một phép tịnh tiến. Một phép tịnh tiến giữ nguyên mọi độ dài và mọi góc, như các phép tịnh tiến của mặt phẳng ở @sec:mov-slides. Vậy mặt cắt là một bản sao của đáy, và diện tích của nó là $B$.
:::

Chứng minh này đúng vì các cạnh bên song song. Một vật thể có các cạnh chụm lại với nhau, như một hình chóp, có các mặt cắt nhỏ dần về phía đỉnh. Một hình chóp không phải là một hình lăng trụ.

::: example ex:cyl-which-prisms (Có phải hình lăng trụ không?)
- Một cây bút chì mới có sáu mặt phẳng là một hình lăng trụ. Đáy của nó là một hình lục giác.
- Một viên gạch là một hình lăng trụ. Mặt nào của nó cũng có thể là đáy.
- Một lon súp không phải là một hình lăng trụ, vì hai đầu của nó là hình tròn và mặt bên của nó cong. Nó là một hình trụ.
- Một hình chóp đáy vuông không phải là một hình lăng trụ. Một vết cắt song song với đáy của nó là một hình vuông, nhưng hình vuông nhỏ dần khi vết cắt đi lên.
:::

::: pitfall pit:cyl-floor-base (Mặt nằm trên sàn)
Tom nói rằng đáy của ngôi nhà trong @fig:cyl-parts (b) là hình chữ nhật nằm trên sàn. Nhưng các vết cắt song song với sàn là những hình chữ nhật có chiều rộng khác nhau, vì mái nhà hẹp dần. Đáy phải là một mặt mà các bản sao của nó lấp đầy vật thể: ở đây là hình ngũ giác ở phía trước.
:::

Các vết cắt khác của một hình lăng trụ có thể có hình dạng khác. Cắt một hình lập phương qua ba đỉnh của nó, và mặt cắt là một hình tam giác. Cắt nó qua chính giữa bằng một con dao nghiêng, và mặt cắt có thể là một hình lục giác. Trong chương này, ta chỉ dùng các vết cắt song song với đáy.

::: check chk:cyl-prisms
1. Một thanh sô-cô-la có hình tam giác ở mỗi đầu và dài 20 cm. Đáy của nó là gì, và chiều cao của nó là bao nhiêu?
2. Một hình hộp có ba kích thước 5 cm, 4 cm và 3 cm. Hãy kể tên ba cặp mặt có thể là đáy của nó, và cho biết chiều cao ứng với mỗi cặp.
3. Một hình lập phương có cạnh 4 cm bị cắt bởi một mặt phẳng song song với mặt dưới của nó, cách mặt dưới 1 cm. Mặt cắt có hình gì, và diện tích của nó là bao nhiêu?
:::

---
title: "Chuyển động như một đường cong"
source: content/C8-classical-mechanics/01-newton-two-body/01-nwtn-opening.md
source_hash: "91b5af6b"
translator: agent
reviewed_by: ""
---

Một chuyển động của $N$ điểm là một đường cong trong $(\mathbb{R}^3)^N$. Để nói những đường cong nào xảy ra trong tự nhiên, ta cần một mô tả không gian và thời gian mà mọi người quan sát cùng dùng, và một định luật chọn ra các chuyển động. Mục này cho cả hai [@arnold1989, §§1-2].

## Không gian, thời gian và nhóm Galileo

Một sự kiện là một điểm $(t, \mathbf{x})$ của $\mathbb{R} \times \mathbb{R}^3$: một thời điểm và một nơi. Những người quan sát thống nhất về khoảng thời gian $t_2 - t_1$ giữa hai sự kiện, và về khoảng cách $\lvert \mathbf{x}_2 - \mathbf{x}_1 \rvert$ giữa hai sự kiện đồng thời. Họ không thống nhất về khoảng cách giữa các sự kiện ở các thời điểm khác nhau: một hành khách trên tàu đặt một cái cốc xuống ở cùng một nơi trong tàu, nhưng ở hai nơi trên mặt đất.

::: definition def:nwtn-galilean-group (Nhóm Galileo)
Một phép biến đổi Galileo là một song ánh afin của $\mathbb{R} \times \mathbb{R}^3$ giữ nguyên khoảng thời gian giữa mỗi hai sự kiện và khoảng cách giữa mỗi hai sự kiện đồng thời. Các ánh xạ này lập thành một nhóm với phép hợp thành, gọi là **nhóm Galileo**.
:::

::: lean def:nwtn-galilean-group
:::

Có ba loại dễ thấy. Cho $\mathbf{u}, \mathbf{b} \in \mathbb{R}^3$, $s \in \mathbb{R}$ và $R \in O(3)$. Chuyển động đều là $g_1(t, \mathbf{x}) = (t, \mathbf{x} + \mathbf{u} t)$, phép tịnh tiến là $g_2(t, \mathbf{x}) = (t + s, \mathbf{x} + \mathbf{b})$, và phép quay là $g_3(t, \mathbf{x}) = (t, R\mathbf{x})$, phép này cũng có thể có phản xạ.

::: proposition prop:nwtn-galilean-structure (Dạng của một phép biến đổi Galileo)
Một ánh xạ $g$ của $\mathbb{R} \times \mathbb{R}^3$ là một phép biến đổi Galileo đúng khi có duy nhất $s \in \mathbb{R}$, $\mathbf{u}, \mathbf{b} \in \mathbb{R}^3$ và $R \in O(3)$ sao cho
$$ g(t, \mathbf{x}) = (t + s, \ R\mathbf{x} + \mathbf{u} t + \mathbf{b}) . $$ {#eq:nwtn-galilean}
Vậy mỗi phép biến đổi Galileo là, theo đúng một cách, một tích $g_1 \circ g_2 \circ g_3$ của một chuyển động đều, một phép tịnh tiến và một phép quay.
:::

::: proof
Một ánh xạ có dạng @eq:nwtn-galilean là afin và giữ các khoảng thời gian. Với hai sự kiện tại thời điểm $t$, các ảnh lệch nhau $R(\mathbf{x}_2 - \mathbf{x}_1)$, có độ dài $\lvert \mathbf{x}_2 - \mathbf{x}_1 \rvert$. Nghịch đảo của nó là $(t, \mathbf{x}) \mapsto (t - s, R^{\mathsf T}(\mathbf{x} - \mathbf{u}(t - s) - \mathbf{b}))$.

Ngược lại, một ánh xạ afin có dạng $g(t, \mathbf{x}) = (\alpha t + \mathbf{a} \cdot \mathbf{x} + s, \ B\mathbf{x} + \mathbf{u} t + \mathbf{b})$ với một ma trận cỡ $3 \times 3$ là $B$. Nếu $g$ là Galileo, thì $\alpha(t_2 - t_1) + \mathbf{a} \cdot (\mathbf{x}_2 - \mathbf{x}_1) = t_2 - t_1$ với mọi sự kiện, nên $\alpha = 1$ và $\mathbf{a} = \mathbf{0}$. Với các sự kiện đồng thời, các ảnh đồng thời và ở khoảng cách $\lvert B(\mathbf{x}_2 - \mathbf{x}_1) \rvert$. Vậy $\lvert B\mathbf{w} \rvert = \lvert \mathbf{w} \rvert$ với mọi $\mathbf{w}$, và $B$ trực giao.

Các tham số là duy nhất: $g(0, \mathbf{0}) = (s, \mathbf{b})$, $g(t, \mathbf{0})$ có vị trí $\mathbf{u} t + \mathbf{b}$, và $g(0, \mathbf{x})$ có vị trí $R\mathbf{x} + \mathbf{b}$. Cuối cùng, $g_1 \circ g_2 \circ g_3 (t, \mathbf{x}) = (t + s, R\mathbf{x} + \mathbf{b} + \mathbf{u}(t + s))$. Đây là $g$ đúng khi phép tịnh tiến dùng $\mathbf{b} - \mathbf{u} s$ thay cho $\mathbf{b}$.
:::

::: lean prop:nwtn-galilean-structure
:::

Vậy nhóm có $1 + 3 + 3 + 3 = 10$ tham số, và @exr:nwtn-galilean-dimension cho thấy nó là một đa tạp có số chiều 10.

## Các hệ quy chiếu quán tính

Một hệ quy chiếu là một cách chọn các tọa độ $(t, \mathbf{x})$. Galileo đã mô tả khoang của một con tàu trên mặt nước lặng: ở bên trong, không thí nghiệm nào cho thấy con tàu có chuyển động hay không.

::: definition def:nwtn-inertial-frame (Hệ quy chiếu quán tính) {lean="none: đây là một nguyên lý về tự nhiên, không phải một định nghĩa trong toán học"}
Nguyên lý tương đối của Galileo nói rằng có những hệ quy chiếu, gọi là các **hệ quy chiếu quán tính**, sao cho mọi phép biến đổi Galileo của một hệ quy chiếu quán tính đều là quán tính. Các định luật chuyển động của một hệ kín có cùng một dạng trong mọi hệ quy chiếu quán tính. Một hệ kín là một hệ điểm mà không gì ở ngoài tác động lên nó.
:::

Nguyên lý này là một sự kiện của kinh nghiệm, không phải một định lý. Nó sai trên một vòng quay ngựa gỗ đang quay, nơi các vật dường như chuyển động sang bên mà không có nguyên nhân. @fig:nwtn-galilean cho thấy một chuyển động trong hai hệ quy chiếu quán tính. Các đường đi khác nhau, nhưng các gia tốc trùng nhau.

::: figure fig:nwtn-galilean {fig=c8-nwtn-galilean width=1.0}
Một hòn đá ở $(t, 2t - t^2/2)$ trong hệ quy chiếu $K$, tại các thời điểm $0, 0.5, \dots, 4$. Trong hệ quy chiếu $K'$, chuyển động với vận tốc $(1.5, 0)$, nó ở $(-0.5 t, 2t - t^2/2)$. Các vòng cung khác nhau, nhưng gia tốc $(0, -1)$ (các mũi tên) là như nhau.
:::

## Các phương trình Newton

Nguyên lý tất định của Newton nói rằng các vị trí và các vận tốc của mọi điểm tại một thời điểm xác định toàn bộ chuyển động. Vậy chúng xác định các gia tốc. Với $N$ điểm có các khối lượng $m_i > 0$ và $\mathbf{x} = (\mathbf{x}_1, \dots, \mathbf{x}_N)$, các phương trình
$$ m_i \, \mathbf{x}_i'' = \mathbf{F}_i(\mathbf{x}, \mathbf{x}', t), \qquad i = 1, \dots, N , $$ {#eq:nwtn-newton}
là các **phương trình Newton**, và $\mathbf{F}_i$ là lực lên điểm $i$. Vật lý tìm các lực bằng thí nghiệm, như định luật hấp dẫn. Toán học coi chúng là cho trước.

Với $\mathbf{v} = \mathbf{x}'$, @eq:nwtn-newton trở thành hệ cấp một $\mathbf{x}' = \mathbf{v}$, $\mathbf{v}_i' = \mathbf{F}_i/m_i$ trong $\mathbb{R}^{6N}$. Từ đây trở đi các lực thuộc lớp $C^1$, nên chúng Lipschitz địa phương. Khi đó định lý Picard-Lindelöf (@thm:exu-picard-lindelof) cho đúng một nghiệm với mỗi thời điểm, vị trí và vận tốc ban đầu. Toán học phù hợp với nguyên lý tất định.

## Nguyên lý tương đối nói gì về các lực

Cho các lực của một hệ kín được xác định trên một tập các $(\mathbf{x}, \mathbf{v}, t)$ mà mọi phép biến đổi Galileo biến thành chính nó, trong đó $\mathbf{x}$ và $\mathbf{v}$ là của tất cả các điểm cùng lúc. Lực hấp dẫn được xác định ở nơi không có hai điểm nào gặp nhau. Một phép biến đổi Galileo $g$ đưa mỗi sự kiện $(t, \mathbf{x}_i(t))$ của một chuyển động đến $g(t, \mathbf{x}_i(t))$. Theo @def:nwtn-inertial-frame, ảnh của mỗi chuyển động lại là một chuyển động.

::: proposition prop:nwtn-galilean-invariance (Tính bất biến Galileo của các lực)
Cho mọi phép biến đổi Galileo biến các nghiệm của @eq:nwtn-newton thành các nghiệm. Khi đó:

1. các lực không phụ thuộc vào $t$;
2. chúng phụ thuộc vào các vị trí và các vận tốc chỉ qua các hiệu $\mathbf{x}_i - \mathbf{x}_j$ và $\mathbf{x}_i' - \mathbf{x}_j'$;
3. $\mathbf{F}_i(R\mathbf{x}, R\mathbf{v}) = R \, \mathbf{F}_i(\mathbf{x}, \mathbf{v})$ với mọi $R \in O(3)$, trong đó $R$ tác động lên từng điểm.
:::

::: proof
Cho $g$ có các tham số của @eq:nwtn-galilean. Ảnh của một nghiệm là $\mathbf{y}_i(t + s) = R\mathbf{x}_i(t) + \mathbf{u} t + \mathbf{b}$. Khi đó $\mathbf{y}_i' = R\mathbf{x}_i' + \mathbf{u}$ và $\mathbf{y}_i'' = R\mathbf{x}_i''$. Vì $\mathbf{y}$ là một nghiệm,
$$ R \, \mathbf{F}_i(\mathbf{x}, \mathbf{x}', t) = \mathbf{F}_i(R\mathbf{x} + \mathbf{u} t + \mathbf{b}, \ R\mathbf{x}' + \mathbf{u}, \ t + s) . $$
Theo @thm:exu-picard-lindelof, một nghiệm đi qua mỗi $(\mathbf{x}, \mathbf{v})$ tại mỗi thời điểm $t$, nên đẳng thức này đúng trên toàn bộ tập. Với $R = I$ và $\mathbf{u} = \mathbf{b} = \mathbf{0}$ ta được phần 1. Với $R = I$, $s = 0$, $\mathbf{u} = \mathbf{0}$ và $\mathbf{b} = -\mathbf{x}_1$, các lực bằng giá trị của chúng tại các điểm $\mathbf{x}_j - \mathbf{x}_1$. Với $t = 0$, $\mathbf{b} = \mathbf{0}$ và $\mathbf{u} = -\mathbf{v}_1$, điều tương tự đúng cho các vận tốc. Đây là phần 2. Phần 3 là trường hợp $s = 0$, $\mathbf{u} = \mathbf{b} = \mathbf{0}$.
:::

::: lean prop:nwtn-galilean-invariance
:::

::: example ex:nwtn-inertia (Một điểm trong không gian trống)
Với một điểm thì không có hiệu nào, nên lực $\mathbf{F}$ là một vectơ hằng. Theo phần 3 với $R = -I$, $-\mathbf{F} = \mathbf{F}$, nên $\mathbf{F} = \mathbf{0}$. Điểm chuyển động trên một đường thẳng với tốc độ không đổi. Đây là định luật quán tính của Galileo, tức định luật thứ nhất của Newton.
:::

::: pitfall pit:nwtn-frame-earth (Trái đất không phải là một hệ quy chiếu quán tính chính xác)
Mặt đất quay một vòng mỗi ngày, nên một hệ quy chiếu gắn với nó không phải là quán tính. Với các chuyển động ngắn và chậm, sai số là nhỏ. Chương này chỉ dùng các hệ quy chiếu quán tính.
:::

::: check chk:nwtn-opening
1. $(t, \mathbf{x}) \mapsto (2t, \mathbf{x})$ có phải là một phép biến đổi Galileo không? Còn $(t, \mathbf{x}) \mapsto (t, \mathbf{x} + (t^2, 0, 0))$ thì sao?
2. Các ánh xạ $(t, \mathbf{x}) \mapsto (t + 1, \mathbf{x})$ và $(t, \mathbf{x}) \mapsto (t, \mathbf{x} + \mathbf{u} t)$ có giao hoán không?
3. Một điểm duy nhất có thể chịu lực $-\mathbf{x}$ trong mọi hệ quy chiếu quán tính không?
:::

---
title: Thể tích của hình lăng trụ
source: content/S12-geometry-and-transformations/11-prisms-and-cylinders/02-cyl-prism-volume.md
source_hash: "12f66556"
translator: agent
reviewed_by: ""
---

Ở S7, Chương 10, bạn đã lấp đầy một hình hộp bằng các lớp hình lập phương. Trong mục này, bạn cắt các hình hộp thành từng mảnh, và bạn tìm thể tích của mọi hình lăng trụ đứng từ thể tích của một hình hộp.

## Hình hộp, từng lớp một

Hãy nhớ lại quy tắc cho một hình hộp có chiều dài $l$, chiều rộng $w$ và chiều cao $h$. Mặt đáy có diện tích $lw$, nên một lớp hình lập phương đơn vị chứa $lw$ hình lập phương, và hình hộp chứa $h$ lớp như thế. Vậy thể tích của hình hộp là
$$V = lwh = (\text{diện tích đáy}) \times (\text{chiều cao}).$$
Một hình hộp là một hình lăng trụ có đáy là hình chữ nhật. Bây giờ ta chỉ ra rằng cùng quy tắc đó vẫn đúng khi đáy là một hình tam giác hay một đa giác bất kỳ.

## Một nửa hình hộp

Lấy một hình hộp dài 4 cm, rộng 3 cm và cao 2 cm, như trong @fig:cyl-half-box. Cắt nó bằng một mặt phẳng thẳng đứng đi qua một đường chéo của mặt đáy. Vết cắt cũng đi xuống qua một đường chéo của mặt trên, và nó chia hình hộp thành hai mảnh.

::: figure fig:cyl-half-box {fig=s12-cyl-half-box width=0.8}
(a) Một hình hộp dài 4 cm, rộng 3 cm và cao 2 cm, bị cắt bởi một mặt phẳng thẳng đứng đi qua một đường chéo của đáy. (b) Hai mảnh là các hình lăng trụ có một tam giác vuông ở mỗi đầu, và chúng bằng nhau.
:::

Mỗi mảnh là một hình lăng trụ có một tam giác vuông ở mỗi đầu. Hai mảnh bằng nhau: một nửa vòng quay quanh đường thẳng đứng đi qua chính giữa hình hộp đưa mảnh này đến trùng với mảnh kia. Vậy mỗi mảnh có thể tích bằng một nửa thể tích hình hộp:
$$V = \frac{4 \times 3 \times 2}{2} = 12\ \text{cm}^3.$$
Đáy của mỗi mảnh là một tam giác vuông có hai cạnh góc vuông 4 cm và 3 cm, nên $B = \frac{4 \times 3}{2} = 6\ \text{cm}^2$, và chiều cao là 2 cm. Tích $Bh = 6 \times 2 = 12$ cho cùng thể tích. Quy tắc “đáy nhân chiều cao” đúng cho hai hình lăng trụ này.

Cùng cách cắt đó dùng được cho mọi hình hộp. Một hình hộp có đáy $a$ nhân $b$ và chiều cao $h$ cho hai hình lăng trụ có đáy là tam giác vuông. Mỗi hình có thể tích $\frac{abh}{2} = \frac{ab}{2} \times h$, và $\frac{ab}{2}$ là diện tích của tam giác.

## Tam giác bất kỳ, đa giác bất kỳ

Bây giờ lấy một tam giác $ABC$ không phải là tam giác vuông. Chọn cạnh dài nhất của nó làm $AB$, và vẽ đường cao $CD$ từ $C$ xuống $AB$, như trong @fig:cyl-cut-base (a). Khi đó hai góc tại $A$ và $B$ nhỏ hơn $90^\circ$, nên chân đường cao $D$ nằm giữa $A$ và $B$. Đường cao cắt tam giác thành hai tam giác vuông.

::: figure fig:cyl-cut-base {fig=s12-cyl-cut-base width=0.8}
(a) Đường cao $CD$ cắt tam giác $ABC$ thành hai tam giác vuông. Mỗi tam giác vuông là một nửa của một hình chữ nhật (nét đứt). (b) Hai đường chéo xuất phát từ một đỉnh cắt một hình ngũ giác thành ba tam giác.
:::

Dựng một hình lăng trụ đứng trên tam giác $ABC$, và cắt nó bằng mặt phẳng thẳng đứng đi qua $CD$. Bạn được hai hình lăng trụ đứng, mỗi hình có đáy là một tam giác vuông. Mọi đa giác đều cắt được thành các tam giác theo cùng cách đó, như trong @fig:cyl-cut-base (b). Với các vết cắt này, ta chứng minh quy tắc cho mọi hình lăng trụ đứng.

::: theorem thm:cyl-prism-volume (Thể tích của hình lăng trụ đứng)
Với một hình lăng trụ đứng có diện tích đáy $B$ và chiều cao $h$, **thể tích hình lăng trụ** là
$$V = Bh.$$
:::

::: proof
Trước hết, giả sử đáy là một tam giác vuông có hai cạnh góc vuông $a$ và $b$. Hai hình lăng trụ như thế ghép thành một hình hộp $a$ nhân $b$ nhân $h$, nên hình lăng trụ có thể tích $\frac{abh}{2}$. Đáy của nó có diện tích $B = \frac{ab}{2}$, nên $V = Bh$.

Tiếp theo, giả sử đáy là một tam giác bất kỳ. Đường cao ứng với cạnh dài nhất cắt nó thành hai tam giác vuông có diện tích $B_1$ và $B_2$, nên $B = B_1 + B_2$. Mặt phẳng thẳng đứng đi qua đường cao này cắt hình lăng trụ thành hai hình lăng trụ có chiều cao $h$. Theo bước thứ nhất, thể tích của chúng là $B_1 h$ và $B_2 h$, nên
$$V = B_1 h + B_2 h = (B_1 + B_2)h = Bh.$$

Cuối cùng, giả sử đáy là một đa giác bất kỳ. Cắt nó thành các tam giác có diện tích $B_1, B_2, \ldots, B_k$. Các mặt phẳng thẳng đứng đi qua các vết cắt chia hình lăng trụ thành các hình lăng trụ tam giác có chiều cao $h$. Cộng các thể tích của chúng: $V = B_1 h + \cdots + B_k h = (B_1 + \cdots + B_k)h = Bh$.
:::

Chứng minh này dùng hai sự thật về thể tích mà bạn đã biết từ S7. Các vật thể bằng nhau có thể tích bằng nhau. Nếu bạn cắt một vật thể thành nhiều mảnh, thể tích của các mảnh cộng lại bằng thể tích của vật thể.

::: example ex:cyl-tent (Một cái lều)
Một cái lều là một hình lăng trụ nằm nghiêng. Mặt trước của nó là một tam giác rộng 2 m ở dưới và cao 1.5 m, và cái lều dài 2.5 m. Đáy là tam giác ở phía trước, với diện tích
$$B = \frac{2 \times 1.5}{2} = 1.5\ \text{m}^2.$$
Chiều cao của hình lăng trụ là chiều dài của cái lều, nên $V = 1.5 \times 2.5 = 3.75\ \text{m}^3$. Cái lều chứa $3750$ lít không khí.
:::

::: example ex:cyl-pool (Một bể bơi)
Bể bơi ở @fig:cyl-pool dài 25 m và rộng 10 m. Độ sâu của nước là 1 m ở một đầu và 3 m ở đầu kia, và đáy bể dốc đều. Khối nước là một hình lăng trụ nằm nghiêng. Đáy của nó là hình thang ở mặt bên của bể, với hai cạnh song song 1 m và 3 m và khoảng cách 25 m giữa chúng. Ở S7, Chương 7, một hình thang có diện tích “nửa tổng hai cạnh song song nhân khoảng cách giữa chúng”:
$$B = \frac{1 + 3}{2} \times 25 = 50\ \text{m}^2.$$
Chiều cao của hình lăng trụ là chiều rộng của bể, nên $V = 50 \times 10 = 500\ \text{m}^3$. Đó là $500\,000$ lít nước.
:::

::: figure fig:cyl-pool {fig=s12-cyl-pool width=0.8}
Khối nước của một bể bơi dài 25 m và rộng 10 m. Độ sâu của nước là 1 m ở đầu bên trái và 3 m ở đầu bên phải. Khối nước là một hình lăng trụ có đáy là hình thang. Các độ sâu được vẽ lớn gấp đôi so với các chiều dài, để thấy rõ độ dốc.
:::

::: example ex:cyl-bar-length (Một chiều dài còn thiếu)
Một thanh sô-cô-la là một hình lăng trụ có một hình tam giác ở mỗi đầu. Diện tích của một đầu là $6\ \text{cm}^2$, và thanh sô-cô-la có thể tích $120\ \text{cm}^3$. Thanh sô-cô-la dài bao nhiêu? Gọi chiều dài là $h$. Khi đó $6h = 120$, nên $h = 20$ cm.
:::

::: pitfall pit:cyl-half (Quên một nửa)
Sara tính thể tích cái lều ở @ex:cyl-tent là $2 \times 1.5 \times 2.5$, và bạn ấy được $7.5\ \text{m}^3$. Bạn ấy đã quên thừa số $\frac{1}{2}$ trong diện tích tam giác. Số của bạn ấy là thể tích của một hình hộp bao quanh cái lều, gấp đôi cái lều.
:::

::: pitfall pit:cyl-which-height (Hai chiều cao)
Một hình lăng trụ tam giác có hai chiều cao khác nhau: chiều cao của tam giác ở đầu của nó, và chiều cao của hình lăng trụ, là khoảng cách giữa hai đầu. Dùng chiều cao của tam giác để tìm $B$, và dùng chiều cao của hình lăng trụ để tìm $V = Bh$.
:::

::: check chk:cyl-prism-volume
1. Một hình lăng trụ có một tam giác vuông với hai cạnh góc vuông 5 cm và 8 cm ở mỗi đầu, và nó dài 12 cm. Tìm thể tích của nó.
2. Một hình lăng trụ có đáy diện tích $35\ \text{cm}^2$ và thể tích $280\ \text{cm}^3$. Nó cao bao nhiêu?
3. Vì sao ta chọn cạnh dài nhất của tam giác trong chứng minh của @thm:cyl-prism-volume?
:::

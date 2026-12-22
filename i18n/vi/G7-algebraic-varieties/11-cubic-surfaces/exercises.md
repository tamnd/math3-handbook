---
title: "Bài tập"
source: content/G7-algebraic-varieties/11-cubic-surfaces/exercises.md
source_hash: "b8f3095b"
translator: agent
reviewed_by: ""
---

Như mọi khi trong sách này, $k$ là một trường đóng đại số có đặc số bất kỳ, trừ khi bài tập nói khác.

::: exercise exr:cubs-triple-plane {level=1}
Tìm mọi điểm kỳ dị của mặt $xyz = w^3$ với $\operatorname{char} k \ne 3$. Những mặt phẳng nào có dạng $z = cw$ và $z = cx$ cắt mặt này theo một đường bậc ba có nhân tử bội? So sánh với @prop:cubs-plane-sections.
:::

::: exercise exr:cubs-clebsch-line {level=1}
Ba đường thẳng nào của mặt chéo Clebsch đi qua điểm $[1 : -1 : 0 : 0 : 0]$? Vì sao không có thêm đường thẳng nào đi qua nó?
:::

::: exercise exr:cubs-ten {level=1}
Liệt kê theo ký hiệu Schläfli mười đường thẳng cắt $a_1$, và xếp chúng vào năm mặt phẳng tiếp xúc tại ba điểm chứa $a_1$. Làm điều tương tự với $c_{12}$.
:::

::: exercise exr:cubs-fermat-tritangent {level=2}
Cho $\operatorname{char} k \ne 2, 3$. Liệt kê các mặt phẳng tiếp xúc tại ba điểm của mặt Fermat, $45$ mặt phẳng tất cả. Trong những mặt phẳng nào thì ba đường thẳng cùng đi qua một điểm?
:::

::: exercise exr:cubs-triple-cover {level=2}
Cho $\operatorname{char} k \ne 3$, và cho $f(x, y, z)$ là một dạng trơn bậc $3$.

1. Chứng minh rằng $w^3 = f(x, y, z)$ là một mặt bậc ba trơn.
2. Một đường tiếp tuyến $t$ của đường cong $f = 0$ tại một điểm $p$ là một *tiếp tuyến uốn* nếu $f$ trên $t$ có một không điểm cấp $3$ tại $p$. Chứng minh rằng mặt phẳng chứa $t$ và $[0 : 0 : 0 : 1]$ cắt mặt theo ba đường thẳng cùng đi qua một điểm.
3. Đường cong $f = 0$ có đúng chín tiếp tuyến uốn. Chứng minh rằng điều này suy ra từ @thm:cubs-27.
:::

::: exercise exr:cubs-third-line {level=2}
Cho $l$ và $m$ là hai đường thẳng cắt nhau của một mặt bậc ba trơn $S$. Chứng minh rằng có đúng một đường thẳng $n$ của $S$ sao cho $l, m, n$ là các đường thẳng của một mặt phẳng tiếp xúc tại ba điểm. Tìm $n$ cho các cặp $a_1, b_2$ và $a_1, c_{12}$ và $c_{14}, c_{26}$. Chứng minh rằng một đường thẳng của $S$ không cắt $l$ và cũng không cắt $m$ thì cắt $n$.
:::

::: exercise exr:cubs-skew-pairs {level=2}
Đếm lại $216$ cặp đường thẳng chéo nhau theo loại của chúng trong ký hiệu Schläfli. Với bao nhiêu cặp đường chéo nhau thì $c_{12}$ là một trong năm đường cắt chung?
:::

::: exercise exr:cubs-forty-five {level=2}
1. Liệt kê $45$ mặt phẳng tiếp xúc tại ba điểm theo ký hiệu Schläfli, xếp thành hai loại.
2. Cho $H$ và $H'$ là hai mặt phẳng tiếp xúc tại ba điểm không có đường thẳng chung nào của $S$. Chứng minh rằng mỗi đường thẳng của $S$ trong $H$ cắt đúng một đường thẳng của $S$ trong $H'$.
:::

::: exercise exr:cubs-cayley-lines {level=2}
Chứng minh rằng mặt Cayley @eq:cubs-cayley chứa đúng chín đường thẳng. Hãy viết phương trình của nó thành $xy(z + w) = -zw(x + y)$ và xét các nhân tử trên một đường thẳng.
:::

::: exercise exr:cubs-three-lines {level=3}
Chứng minh phần 3 của @prop:cubs-three-lines. Tức là, xét một điểm $p$ của một mặt bậc ba trơn $S$. Nó nằm trên đúng ba đường thẳng của $S$ khi và chỉ khi nó có bội $3$ trên thiết diện cắt bởi mặt phẳng tiếp xúc tại đó.
:::

::: exercise exr:cubs-multiple-root {level=3}
Cho $F$ là một dạng bậc $3$ bằng $0$ trên đường thẳng $l$. Cho $p \notin l$ là một điểm kỳ dị của $F$, tức là một điểm mà tại đó $F$ và các đạo hàm của nó bằng $0$.

1. Chứng minh rằng $\Delta = 0$, hoặc mặt phẳng chứa $l$ và $p$ là một không điểm bội của $\Delta$.
2. Tính $\Delta$ cho mặt Cayley và đường thẳng $x + y = z + w = 0$.
3. Chứng tỏ rằng trường hợp $\Delta = 0$ có xảy ra, với một mặt nón trên một đường bậc ba.
:::

::: exercise exr:cubs-seventy-two {level=3}
Tìm mọi bộ sáu theo ký hiệu Schläfli, và xếp chúng theo số các đường thẳng $a_i$. Sau đó liệt kê $36$ bộ sáu kép.
:::

::: exercise exr:cubs-four-parameters {level=3}
1. Cho $S$ là một mặt bậc ba trơn. Chứng minh rằng chỉ có hữu hạn ánh xạ xạ ảnh của $\mathbb{P}^3$ chuyển $S$ thành chính nó.
2. Các mặt bậc ba là các điểm của một $\mathbb{P}^{19}$, và các mặt trơn là một tập con mở $U$. Chứng minh rằng các mặt có được từ một mặt $S$ cho trước bằng các ánh xạ xạ ảnh lập thành một tập có bao đóng với số chiều $15$. Theo nghĩa này các mặt bậc ba trơn phụ thuộc vào $19 - 15 = 4$ tham số.
3. Tìm lại con số $4$ từ sáu điểm của mặt phẳng.
:::

::: exercise exr:cubs-fermat-group {level=3}
Cho $\operatorname{char} k \ne 3$. Xét các hoán vị của các tọa độ và các phép nhân tọa độ với các căn bậc ba của $1$. Chứng minh rằng chúng cho một nhóm gồm $648$ ánh xạ xạ ảnh chuyển mặt Fermat thành chính nó. Chứng minh rằng nhóm này nối cả $27$ đường thẳng với nhau. Có bao nhiêu phần tử của nó cố định một đường thẳng cho trước?
:::

::: exercise exr:cubs-real-lines {level=4 source=segre1942}
Cho $S$ là một mặt bậc ba trơn có các hệ số thực. Phép liên hợp phức cho một phép đối xứng $\tau$ của cấu hình với $\tau^2 = 1$.

1. Chứng minh rằng $S$ có một đường thẳng thực $l$.
2. Phép liên hợp hoán vị năm mặt phẳng tiếp xúc tại ba điểm chứa $l$. Gọi $t$ là số các cặp mặt phẳng mà nó đổi chỗ. Gọi $n$ là số các mặt phẳng thực có hai đường thẳng còn lại bị đổi chỗ. Hãy biểu diễn số các đường thẳng thực cắt $l$ theo $t$ và $n$.
3. Có $16$ đường thẳng không cắt $l$. Trong mỗi mặt phẳng của năm mặt phẳng này, mỗi đường trong số đó cắt đúng một trong hai đường thẳng còn lại. Chứng minh rằng hai cách chọn năm đường thẳng như vậy luôn khác nhau ở một số chẵn mặt phẳng. Chứng minh thêm rằng cả $16$ cách chọn khác với một cách trong số đó ở một số chẵn mặt phẳng đều xảy ra.
4. Suy ra rằng $S$ có $27$, $15$, $7$ hoặc $3$ đường thẳng thực.
:::

::: exercise exr:cubs-monodromy {level=4 source=harris1979}
Xét tập $M$ gồm mọi cặp của một mặt bậc ba trơn $S$ và một bộ sáu có thứ tự $(l_1, \dots, l_6)$ gồm các đường thẳng của nó.

1. Chứng minh rằng mỗi bộ sáu có thứ tự gồm các đường thẳng $a_1, \dots, a_6$ của một ánh xạ thích hợp $S \to \mathbb{P}^2$ như trong @thm:cubs-six-points.
2. Gọi $V$ là tập mở trong $(\mathbb{P}^2)^6$ gồm các bộ sáu điểm ở vị trí tổng quát đối với đường bậc ba. Trên một số tập mở $V'$, các dạng bậc ba triệt tiêu tại sáu điểm có một cơ sở được cho bởi các đa thức. Chứng minh rằng các tập như vậy phủ $V$. Suy ra rằng $M$ là hợp của các ảnh của các đa tạp bất khả quy $V' \times \mathrm{GL}_4(k)$.
3. Một đường đi khép kín trong không gian các mặt bậc ba phức trơn làm $27$ đường thẳng chuyển động và cho một phép đối xứng. Hãy dùng sự kiện sau: một đa tạp phức bất khả quy là liên thông, kể cả khi ta bỏ đi một tập con đóng thực sự. Suy ra rằng cả $51840$ phép đối xứng đều đến từ các đường đi như vậy.
:::

::: exercise exr:cubs-random {level=2 compute=true}
Chọn ngẫu nhiên $1000$ dạng bậc $3$ trên $\mathbb{F}_7$ mà trơn trên bao đóng đại số. Đếm các đường thẳng trên $\mathbb{F}_7$ của mỗi mặt. Những con số nào xảy ra, và giá trị trung bình của chúng là bao nhiêu? Để kiểm tra tính trơn, trước hết hãy xét các tích của bốn đạo hàm của $F$ với mọi đơn thức bậc $3$. Chứng minh rằng dạng này trơn nếu các tích ấy sinh ra không gian các dạng bậc $5$.
:::

::: exercise exr:cubs-lean {level=1 lean=true}
Các điểm $[-\zeta y : y : -\eta w : w]$ với $\zeta^3 = \eta^3 = 1$ lập thành một trong các đường thẳng @eq:cubs-fermat-lines. Hãy chứng minh bằng Lean rằng chúng nằm trên mặt Fermat.

```lean
import Mathlib.Tactic.LinearCombination
import Mathlib.Algebra.Field.Basic

example {K : Type*} [Field K] (ζ η y w : K) (h : ζ ^ 3 = 1) (h' : η ^ 3 = 1) :
    (-(ζ * y)) ^ 3 + y ^ 3 + (-(η * w)) ^ 3 + w ^ 3 = 0 := by
  sorry
```
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao một tam giác đường thẳng trong một mặt phẳng là đủ để tìm ra con số $27$.
- Thảo luận với nhóm của bạn: vì sao định lý cần các mặt trơn, một trường đóng đại số và không gian xạ ảnh? Hãy cho một ví dụ cho mỗi điều kiện.
- Dạy lại ý chính bằng lời của bạn: làm sao sáu điểm của mặt phẳng cho một mặt trong không gian với $27$ đường thẳng?
- Dự án: làm một mô hình của mặt chéo Clebsch với $27$ đường thẳng của nó, trên giấy, trên màn hình hoặc bằng máy in 3D. Đánh dấu mười điểm Eckardt.

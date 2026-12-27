---
title: "Hình học và diện tích"
source: content/D11-olympiad-combinatorics/05-pigeonhole-arguments/03-php-area.md
source_hash: "331482ce"
translator: agent
reviewed_by: ""
---

Trong hình học các hộp là các mảnh của mặt phẳng. D1 đã cắt một hình vuông đơn vị thành $n^2$ hình vuông nhỏ, và tìm ra hai trong $n^2 + 1$ điểm ở khoảng cách nhiều nhất $\sqrt2/n$ (@ex:pig-square-points). Mục này dùng cùng cách cắt đó với một phép đếm lớn hơn, rồi thay các điểm bằng diện tích.

## Các điểm trong một hình vuông

::: example ex:php-fifty-one (Năm mươi mốt điểm)
Năm mươi mốt điểm nằm trong một hình vuông cạnh 1. Khi đó có ba điểm trong số chúng nằm trong một hình tròn bán kính $\frac17$. Cắt hình vuông thành $25$ hình vuông nhỏ cạnh $\frac15$, như trong @fig:php-square-points. Vì $51 > 2 \cdot 25$, nguyên lý tổng quát đặt ít nhất $\lceil 51/25 \rceil = 3$ điểm vào một hình vuông nhỏ. Hình tròn tâm là tâm của hình vuông nhỏ đó và đi qua các đỉnh của nó có bán kính bằng nửa đường chéo,
$$ \frac{\sqrt2}{10} \approx 0.1414 < 0.1428 \approx \frac17 . $$
Vậy hình tròn bán kính $\frac17$ có cùng tâm chứa hình vuông nhỏ và ba điểm.
:::

::: figure fig:php-square-points {fig=d11-php-square-points}
Năm mươi mốt điểm ngẫu nhiên trong một hình vuông đơn vị, được cắt thành một lưới $5 \times 5$. Hình vuông nhỏ tô bóng chứa ít nhất ba điểm, và đường tròn bán kính $\frac17$ quanh tâm của nó đi ra ngoài các đỉnh của nó.
:::

Các con số được chọn để vừa khớp. Với 25 hộp, 51 điểm là số ít nhất buộc ba điểm vào một hộp. Bán kính $\frac17$ là một số tròn hơi lớn hơn $\frac{\sqrt2}{10}$. Trong các bài toán loại này, hãy tìm số hộp từ số điểm, rồi kiểm tra rằng một hộp vừa vào hình mà bài toán nêu ra.

## Diện tích như một chiếc hộp

Điểm không có kích thước, nhưng các miền thì có. Diện tích cho một nguyên lý chuồng bồ câu cho các miền: nếu các mảnh có tổng diện tích lớn hơn $A$ nằm trong một miền có diện tích $A$, thì có hai mảnh chồng lên nhau. Thật vậy, nếu không có hai mảnh nào có điểm chung, diện tích hợp của chúng sẽ bằng tổng diện tích của chúng, lớn hơn $A$. Nhưng hợp nằm trong miền, mà diện tích miền chỉ là $A$.

Một điểm lưới là một điểm $(a, b)$ của mặt phẳng có tọa độ nguyên. Ta viết $\mathbb{Z}^2$ cho tập các điểm lưới. Các đường thẳng $x = a$ và $y = b$ với $a$ và $b$ nguyên cắt mặt phẳng thành các ô đơn vị, và mỗi ô là một hình vuông đơn vị $[a, a+1) \times [b, b+1)$ có một điểm lưới ở góc dưới bên trái.

::: theorem thm:php-blichfeldt (Bổ đề Blichfeldt)
Cho $R$ là một miền bị chặn của mặt phẳng có diện tích lớn hơn 1. Khi đó $R$ chứa hai điểm khác nhau $x$ và $y$ sao cho $x - y$ là một điểm lưới [@blichfeldt1914].
:::

::: proof
Các ô đơn vị cắt $R$ thành hữu hạn mảnh, vì $R$ bị chặn. Với mỗi điểm lưới $u$, cho $R_u$ là phần của $R$ trong ô có góc dưới bên trái $u$, và tịnh tiến nó một vectơ $-u$. Mảnh được tịnh tiến $R_u - u$ nằm trong ô đơn vị $[0, 1) \times [0, 1)$, và nó có cùng diện tích với $R_u$. Diện tích các mảnh có tổng bằng diện tích của $R$, lớn hơn 1, diện tích của ô. Vậy có hai mảnh được tịnh tiến chồng lên nhau: có các điểm lưới $u \ne v$ và một điểm $z$ với $z \in R_u - u$ và $z \in R_v - v$. Khi đó $x = z + u$ nằm trong $R_u$ và $y = z + v$ nằm trong $R_v$, cả hai đều trong $R$. Chúng khác nhau, vì $u \ne v$, và $x - y = u - v$ là một điểm lưới.
:::

::: lean thm:php-blichfeldt
:::

@fig:php-blichfeldt vẽ chứng minh. Hình elip có diện tích khoảng $1.81$, và lưới cắt nó thành sáu mảnh. Khi được tịnh tiến vào một ô, các mảnh phủ các phần của ô nhiều lần.

::: figure fig:php-blichfeldt {fig=d11-php-blichfeldt}
Trái: một hình elip diện tích khoảng $1.81$ trên lưới các ô đơn vị, được cắt thành sáu mảnh. Phải: sáu mảnh được tịnh tiến bởi các vectơ lưới vào một ô, vẽ lớn gấp đôi. Chúng chồng lên nhau, và điểm được đánh dấu $z$ nằm trong hai mảnh. Các điểm $x$ và $y$ của hình elip được tịnh tiến tới $z$ khác nhau một vectơ lưới $(1, 0)$.
:::

Bổ đề có một dạng thứ hai. Tịnh tiến $R$ một vectơ $-y$. Miền được tịnh tiến chứa các điểm lưới $0 = y - y$ và $x - y$. Vậy một miền có diện tích lớn hơn 1 có thể được tịnh tiến sao cho nó phủ hai điểm lưới. Cận 1 là tốt nhất có thể: ô đơn vị $[0, 1) \times [0, 1)$ có diện tích 1. Hai điểm bất kỳ của nó khác nhau một vectơ có cả hai tọa độ nằm giữa $-1$ và $1$, không cùng bằng 0, nên không khác nhau một điểm lưới.

## Định lý Minkowski

Một miền $R$ là lồi nếu, cùng với hai điểm bất kỳ của nó, nó chứa đoạn thẳng nối chúng. Nó đối xứng qua gốc tọa độ nếu, cùng với mỗi điểm $p$, nó chứa $-p$. Một hình tròn tâm gốc tọa độ, một hình vuông tâm gốc tọa độ và một hình elip tâm gốc tọa độ là lồi và đối xứng.

::: theorem thm:php-minkowski (Định lý Minkowski trong mặt phẳng)
Cho $R$ là một miền lồi bị chặn của mặt phẳng, đối xứng qua gốc tọa độ, có diện tích lớn hơn 4. Khi đó $R$ chứa một điểm lưới khác gốc tọa độ [@minkowski1896].
:::

::: proof
Cho $\frac12 R$ là miền gồm mọi điểm $\frac12 p$ với $p$ trong $R$. Diện tích của nó bằng một phần tư diện tích của $R$, nên nó lớn hơn 1. Theo @thm:php-blichfeldt, $\frac12 R$ chứa hai điểm khác nhau $\frac12 p$ và $\frac12 q$ mà hiệu của chúng là một điểm lưới $w$. Ở đây $p$ và $q$ nằm trong $R$, và $-q$ cũng vậy, do tính đối xứng. Trung điểm của $p$ và $-q$ là $\frac12 p - \frac12 q = w$, và nó nằm trong $R$ do tính lồi. Vì $\frac12 p \ne \frac12 q$, điểm lưới $w$ không phải gốc tọa độ.
:::

::: lean thm:php-minkowski
:::

Hình vuông mở gồm mọi điểm $(x, y)$ với $\lvert x \rvert < 1$ và $\lvert y \rvert < 1$ có diện tích 4, và điểm lưới duy nhất của nó là gốc tọa độ. Vậy cận 4 là tốt nhất có thể. Chứng minh kết hợp ba thứ: bổ đề Blichfeldt cho sự tồn tại của hai điểm, tính đối xứng để biến $q$ thành $-q$, và tính lồi để lấy một trung điểm. Mỗi thứ đều cần thiết, như @chk:php-area yêu cầu.

Minkowski dùng định lý để nghiên cứu các con số, không phải các điểm. Một miền xác định bởi các bất đẳng thức theo $x$ và $y$ chứa một điểm với $x$ và $y$ nguyên, và điểm đó là một nghiệm nguyên của các bất đẳng thức. @exr:php-dirichlet-minkowski chứng minh theo cách này một dạng của định lý xấp xỉ Dirichlet từ D1 Chương 4 (@thm:dirichlet-approximation), với cận $\frac1N$ thay cho $\frac{1}{N+1}$.

::: check chk:php-area
1. Bao nhiêu điểm trong một hình vuông đơn vị buộc bốn trong số chúng nằm trong một hình tròn bán kính $\frac17$, theo lập luận của @ex:php-fifty-one?
2. Đưa ra một miền bị chặn có diện tích lớn hơn 4, đối xứng qua gốc tọa độ nhưng không lồi, không chứa điểm lưới nào khác gốc tọa độ.
3. Đưa ra một miền lồi bị chặn có diện tích lớn hơn 4, không đối xứng qua gốc tọa độ, không chứa điểm lưới nào.
:::

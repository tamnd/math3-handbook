---
title: Eudoxus và định nghĩa tỉ số bằng nhau
source: content/F12-history-of-mathematics/03-greek-mathematics/05-eucl-eudoxus.md
source_hash: "9bf75d3b"
translator: agent
reviewed_by: ""
---

Một chứng minh về tỉ số của các đường thẳng mà đếm các đơn vị trong mỗi đường thẳng sẽ thất bại khi các đường thẳng là vô ước. Quyển V của bộ Elements đưa ra một lý thuyết tỉ số không bao giờ cần độ đo chung. Một scholium mà Heath thuật lại nói rằng “có người nói” quyển này là “phát hiện của Eudoxus” [@heath1908, vol. II, p. 112]. Scholium này là một trong các nguồn gắn Quyển V với Eudoxus ở Cnidus, một nhà toán học thuộc thế kỷ 4 trước Công nguyên.

## Định nghĩa 4 và 5

Định nghĩa 4 nói những đại lượng nào có thể có tỉ số [@heath1908, vol. II, p. 114]:

> “Các đại lượng được gọi là có tỉ số với nhau khi chúng có khả năng, lúc được nhân lên, vượt quá nhau.”

Vậy một đường thẳng không có tỉ số với một diện tích, còn hai đường thẳng $a$ và $b$ có tỉ số vì có một bội của mỗi đường thẳng vượt quá đường thẳng kia. Đây là tiên đề Archimedes của G2 (@def:hax-archimedes), ở đây đóng vai trò một điều kiện để có tỉ số. Sau đó Định nghĩa 5 nói khi nào hai tỉ số là như nhau (p. 114):

> “Các đại lượng được gọi là có cùng tỉ số, đại lượng thứ nhất với đại lượng thứ hai và đại lượng thứ ba với đại lượng thứ tư, khi, nếu lấy những bội cùng số lần bất kỳ của đại lượng thứ nhất và đại lượng thứ ba, và những bội cùng số lần bất kỳ của đại lượng thứ hai và đại lượng thứ tư, thì các bội trước cùng lớn hơn, cùng bằng, hoặc cùng nhỏ hơn các bội sau, lấy tương ứng theo thứ tự.”

Bằng lời hiện đại, cho $a, b$ là các đại lượng cùng một loại và $c, d$ là các đại lượng cùng một loại, có thể là loại khác. Khi đó $a : b$ là **cùng tỉ số** với $c : d$ nếu, với mọi số nguyên $m, n \ge 1$,
$$ na > mb \iff nc > md, \qquad na = mb \iff nc = md, \qquad na < mb \iff nc < md. $$ {#eq:eucl-def5}
Khi đó ta viết $a : b = c : d$, và ta cũng nói rằng các tỉ số này là *tỉ số bằng nhau*. Định nghĩa so sánh mỗi bội $na$ với mọi bội $mb$, và đòi hỏi $nc$ và $md$ đứng theo cùng thứ tự. Nó không bao giờ chia một đại lượng cho một đại lượng khác và không bao giờ đòi hỏi một độ đo chung.

@fig:eucl-eudoxus cho thấy một phép thử. Cho $a$ và $b$ là cạnh và đường chéo của một hình vuông, và $c$ và $d$ là cạnh và đường chéo của một hình vuông lớn hơn. Với $n = 5$, bội $5a$ nằm giữa $3b$ và $4b$, vì $3\sqrt 2 < 5 < 4\sqrt 2$. Bội $5c$ nằm giữa $3d$ và $4d$ vì cùng lý do. Vậy các phép thử với $n = 5$ và $m = 3$ hoặc $m = 4$ phù hợp với nhau. Định nghĩa 5 đòi hỏi điều này với mọi $m$ và $n$, và @exr:eucl-ratio-tests làm thêm hai trường hợp.

::: figure fig:eucl-eudoxus {fig=f12-eucl-eudoxus width=0.9}
Định nghĩa 5 cho cạnh $a$ và đường chéo $b$ của một hình vuông, và cạnh $c$ và đường chéo $d$ của một hình vuông lớn hơn. Trên mỗi đường, các vạch đánh dấu các bội của đường chéo, và chấm đánh dấu năm lần cạnh. Cả hai chấm đều nằm giữa bội thứ ba và bội thứ tư.
:::

## Định nghĩa và lát cắt

Phép thử “$mb < na$” nói rằng phân số $m/n$ nằm dưới tỉ số của $a$ với $b$. Vậy một tỉ số quyết định những phân số nào nằm dưới nó, và Định nghĩa 5 nói rằng hai tỉ số bằng nhau khi chúng quyết định theo cùng một cách. Đây là ý tưởng của một lát cắt Dedekind.

Ta chỉ dùng các sự kiện sau về các đại lượng cùng một loại. Hai đại lượng bất kỳ so sánh được với nhau, nên đúng một trong các hệ thức $x < y$, $x = y$, $x > y$ xảy ra. Tổng và bội có tính chất như trong số học, chẳng hạn $m(nx) = (mn)x$ và $k(x + y) = kx + ky$. Ngoài ra $x < y$ khi và chỉ khi $nx < ny$, và khi đó $x + z < y + z$. Nếu $x < y$ thì $y = x + z$ với một đại lượng $z$ nào đó. Và tiên đề Archimedes đúng. Với các đại lượng $a, b$ như thế, đặt
$$ L(a, b) = \{ m/n : m, n \ge 1 \text{ và } mb < na \}. $$ {#eq:eucl-lower}
Nếu $m/n = m'/n'$ thì $mn' = m'n$, và $mb < na$ khi và chỉ khi $n'mb < n'na$, tức là $n(m'b) < n(n'a)$, tức là $m'b < n'a$. Vậy phép thử chỉ phụ thuộc vào phân số, và $L(a, b)$ là một tập hợp các số hữu tỉ dương được xác định đúng đắn.

::: theorem thm:eucl-eudoxus-cuts (Định nghĩa 5 và lát cắt) {lean="none: Euclid's magnitudes are no Mathlib structure, and over the reals the statement is a tautology"}
Cho $a, b$ là các đại lượng cùng một loại và $c, d$ là các đại lượng cùng một loại, với các sự kiện ở trên. Khi đó $a : b = c : d$ theo nghĩa của Định nghĩa 5 khi và chỉ khi $L(a, b) = L(c, d)$.
:::

::: proof
Nếu $a : b = c : d$ thì điều kiện thứ nhất của @eq:eucl-def5 nói rằng $mb < na$ khi và chỉ khi $md < nc$, nên $L(a, b) = L(c, d)$.

Bây giờ giả sử $L(a, b) = L(c, d)$. Khi đó $mb < na$ khi và chỉ khi $md < nc$, với mọi $m, n$. Tiếp theo ta chỉ ra rằng $na = mb$ kéo theo $nc = md$. Cho $na = mb$. Nếu $nc > md$ thì $m/n$ nằm trong $L(c, d) = L(a, b)$, nên $mb < na$, điều này sai. Nếu $nc < md$, viết $md = nc + e$. Theo tiên đề Archimedes, có $k$ với $ke > c$. Khi đó
$$ (km)d = (kn)c + ke > (kn + 1)c, \qquad (km)b = (kn)a < (kn + 1)a. $$
Vậy phân số $km/(kn + 1)$ nằm trong $L(a, b)$ nhưng không nằm trong $L(c, d)$, điều này sai. Vậy $nc = md$. Cùng lập luận đó với hai cặp đổi chỗ cho nhau cho thấy $nc = md$ kéo theo $na = mb$. Bây giờ $na > mb$ đúng khi và chỉ khi cả $na < mb$ lẫn $na = mb$ đều không đúng, và điều tương tự cũng đúng với $c$ và $d$. Vậy cả ba điều kiện của @eq:eucl-def5 đều đúng.
:::

Với các số thực dương, $mb < na$ nói rằng $m/n < a/b$. Vậy $L(a, b)$, cùng với các số hữu tỉ $q \le 0$, là lát cắt của số thực $a/b$ theo nghĩa của @def:reals-dedekind-cut trong N1. Chính Dedekind đã chỉ về Euclid. Trong lời tựa của tiểu luận năm 1888, ông mô tả việc định nghĩa một số vô tỉ bằng các số hữu tỉ nằm dưới nó và nằm trên nó. Trong bản dịch của Beman, ông nói rằng với tỉ số của hai đại lượng, cách định nghĩa này “đã được trình bày theo cách rõ ràng nhất có thể” bởi Euclid. Ông muốn nói tới “định nghĩa nổi tiếng mà Euclid đưa ra về sự bằng nhau của hai tỉ số (Elements, V., 5)” [@dedekind1888, preface]. Ông nêu tên Euclid, không nêu tên Eudoxus.

## Phát biểu lại làm mất gì

Định lý này đúng, nhưng nó đặt một khung hiện đại quanh Euclid. Ba điểm khác biệt là quan trọng.

1. Với Euclid, một tỉ số là một quan hệ giữa hai đại lượng, không phải một số. Quyển V định nghĩa khi nào hai tỉ số là như nhau và khi nào một tỉ số lớn hơn. Nó không cộng các tỉ số như các số, và nó không nhân chúng như các số.
2. Lát cắt là một tập hợp các phân số, và các số thực của N1 được xây dựng từ những tập hợp như thế. Euclid không xây dựng gì từ các tỉ số. Ông so sánh chúng, mỗi lần một cặp bội.
3. Trong Định nghĩa 5, cặp thứ nhất và cặp thứ hai có thể thuộc các loại khác nhau, chẳng hạn hai đường thẳng và hai diện tích. Người đọc hiện đại biến cả hai tỉ số thành một số thực và làm mất sự phân biệt đó.

Vậy Quyển V không phải là một cách xây dựng các số thực. Nó cho một phép thử sự bằng nhau mà, trên mỗi cặp tỉ số, phù hợp với sự bằng nhau của các số thực mà ta gắn với chúng.

::: check chk:eucl-eudoxus

1. Dùng @eq:eucl-def5 với $n = 1$ và $m = 1$ để chỉ ra rằng $a : b = c : d$ và $a > b$ kéo theo $c > d$.
2. Với đường chéo $a$ và cạnh $b$ của một hình vuông, $7/5$ có nằm trong $L(a, b)$ không? $3/2$ thì sao?
3. Vì sao phân số $km/(kn + 1)$ trong chứng minh là một phân số có dạng đúng?
:::

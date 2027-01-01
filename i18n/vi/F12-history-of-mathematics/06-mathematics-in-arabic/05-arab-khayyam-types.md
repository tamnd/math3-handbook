---
title: Hai mươi lăm loại của Khayyam
source: content/F12-history-of-mathematics/06-mathematics-in-arabic/05-arab-khayyam-types.md
source_hash: "0b5c5d95"
translator: agent
reviewed_by: ""
---

Cuốn đại số của Omar Khayyam thêm một bậc thứ tư vào ba bậc của al-Khwarizmi. Trong bản dịch của Woepcke, ba bậc đầu tiên là “le nombre, la chose et le carré”, và lập phương là bậc thứ tư [@woepcke1851, p. 9]. Vật (*la chose*) là căn chưa biết. Với bốn bậc có nhiều loại phương trình hơn, và phần lớn các loại mới cần nhiều hơn những gì Euclid có.

## Danh sách

Khayyam xếp các phương trình thành loại đơn và loại ghép, và xếp các loại ghép thành tam thức và tứ thức [@woepcke1851, pp. 9-12]. Có sáu loại đơn, mười hai tam thức và bảy tứ thức. Ông kết thúc danh sách bằng các từ “toutes ces vingt-cinq espèces”, tất cả hai mươi lăm loại này [@woepcke1851, p. 12].

Ta viết số là $c$, các căn là $bx$ và các bình phương là $ax^2$, với $a, b, c > 0$. Các ghi chú của Woepcke dùng những chữ cái khác, nhưng cách chọn này giữ $c$ là số, như trong Mục 6.3. @fig:arab-types liệt kê hai mươi lăm loại bằng các chữ cái này.

::: figure fig:arab-types {fig=f12-arab-types width=0.85}
Hai mươi lăm loại phương trình của Khayyam, trong ba cột theo số hạng tử. Sáu loại không có lập phương là các loại của al-Khwarizmi, và mười chín loại có lập phương mang một màu thứ hai. Theo [@woepcke1851, pp. 9-12].
:::

Số hai mươi lăm là @prop:arab-count với $n = 4$. Bốn hạng tử $c$, $bx$, $ax^2$ và $x^3$ tạo thành một tập bốn phần tử, và một loại là một cặp không thứ tự gồm hai tập hạng tử khác rỗng và rời nhau. Vậy có $(81 - 32 + 1)/2 = 25$ loại. Một cặp có tất cả $k$ hạng tử có thể được chọn theo $\binom 4k (2^{k-1} - 1)$ cách. Điều này cho 6, 12 và 7 với $k = 2$, 3 và 4, và đó là cách chia của Khayyam.

Chương trình trong examples/F12/arabic liệt kê các loại theo cách chứng minh của @prop:arab-count đếm chúng. Mỗi hạng tử đi sang vế trái, sang vế phải hoặc không đi đâu, và hạng tử cao nhất đi sang vế trái.

```go file=examples/F12/arabic/arabic.go region=types
var left, right []Term
c := code
for i := 0; i < n; i++ { // term i goes left (1), right (2) or nowhere (0)
    switch c % 3 {
    case 1:
        left = append(left, Term(i))
    case 2:
        right = append(right, Term(i))
    }
    c /= 3
}
if len(left) == 0 || len(right) == 0 || len(left)+len(right) != k {
    continue
}
if right[len(right)-1] > left[len(left)-1] {
    continue // the same pair with the sides exchanged
}
out = append(out, Type{left, right})
```

Với bậc 2 nó trả về sáu loại của Mục 6.3, và với bậc 3 nó trả về hai mươi lăm loại.

## Những loại nào là mới

Mười chín trong hai mươi lăm loại chứa một lập phương. Năm loại trong số đó đưa được về các loại thấp hơn. Loại $x^3 = ax^2$ cho $x = a$, và $x^3 = bx$ cho $x^2 = b$. Ba tam thức $x^3 + ax^2 = bx$, $x^3 + bx = ax^2$ và $x^3 = ax^2 + bx$ trở thành các loại của al-Khwarizmi sau khi chia cho $x$. Khayyam kể rằng các nhà đại số gọi ba loại này là tỉ lệ với ba loại đầu tiên, nhưng họ không chứng minh điều đó cho các đại lượng [@woepcke1851, p. 11].

Còn lại mười bốn loại: $x^3 = c$, sáu tam thức và bảy tứ thức. Về sáu tam thức, Khayyam viết [@woepcke1851, p. 11]:

> De ces six espèces rien n'a paru dans les traités d'algèbre, excepté la discussion isolée d'une d'entre elles.

Nghĩa là: chưa có gì về sáu loại này xuất hiện trong các chuyên luận đại số, trừ phần bàn riêng lẻ về một loại trong số đó. Hai câu sau, ông gọi tên công cụ của mình: “La démonstration de ces six espèces n'est possible qu'au moyen des propriétés des sections coniques” [@woepcke1851, p. 11]. Về bảy tứ thức, ông nói rằng ông không giải được loại nào “que géométriquement”, trừ cách giải bằng hình học [@woepcke1851, p. 12].

Ngay cả $x^3 = c$ cũng cần một đường cônic. Khayyam đưa nó về hai trung bình tỉ lệ giữa đơn vị và $c$ [@woepcke1851, p. 32]. Phép dựng hai trung bình tỉ lệ của ông là phép thứ hai trong hai phép dựng được gán cho Menaechmus, như Woepcke ghi chú [@woepcke1851, p. 29]. Đây là giao điểm của hai parabol trong @prop:eucl-menaechmus.

## Số và đường thẳng

Khayyam đòi hỏi hai kiểu lời giải. Euclid cho lời giải hình học với ba bậc đầu tiên, và Khayyam thêm một lời giải bằng số. Với các loại bậc ba ông không làm được điều này, và ông nói ra như vậy. Câu của ông bắt đầu bằng “Lorsque l'objet du problème est un nombre absolu”, và tiếp tục [@woepcke1851, p. 9]:

> ni moi, ni aucun des savants qui se sont occupés d'algèbre, n'avons réussi à trouver la démonstration de ces équations (et peut-être un autre qui nous succédera comblera-t-il cette lacune), que lorsqu'elles renferment seulement les trois premiers degrés

Nghĩa là: khi đối tượng là một số tuyệt đối, chưa ai tìm ra chứng minh, trừ trường hợp ba bậc đầu tiên. Có lẽ một người đến sau sẽ lấp chỗ trống này. Ghi chú của Woepcke giải thích “nombre absolu”: nhiệm vụ là thỏa mãn phương trình “par un nombre entier”, bằng một số nguyên [@woepcke1851, p. 9]. Vậy chỗ trống là một quy tắc cho một nghiệm nguyên của một phương trình bậc ba, như các quy tắc của al-Khwarizmi cho các nghiệm của bậc hai. Chương 7 theo các nhà đại số Ý, những người đã tìm ra các quy tắc cho phương trình bậc ba bằng các căn của số.

Trong lời giải hình học, mỗi hạng tử là một đại lượng của chiều thứ ba. “Nombre solide” của Khayyam là một khối có đáy là hình vuông đơn vị và có chiều cao là số đã cho [@woepcke1851, p. 33]. Vậy số $b$ của các căn trở thành một hình vuông $p^2$ trên một đường thẳng $p$, và hạng tử $bx$ trở thành khối $p^2 x$. Số $c$ trở thành một khối $p^2 q$ có cùng đáy, nên $q = c/b$. Mục 6.6 dùng đúng hai đường thẳng này, $p = \sqrt b$ và $q = c/b$.

::: check chk:arab-khayyam-types

1. Dùng @prop:arab-count để đếm các loại phương trình với các hạng tử $1$, $x$, $x^2$, $x^3$ và $x^4$.
2. Loại nào của Khayyam trở thành $x^2 + c = bx$ sau khi chia cho $x$? Viết nó với $a$ và $b$.
3. Với $x^3 + 6x = 20$, tìm các đường thẳng $p$ và $q$ của các số khối.
:::

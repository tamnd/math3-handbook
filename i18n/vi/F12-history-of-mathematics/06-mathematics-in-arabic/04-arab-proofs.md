---
title: Chứng minh bằng hình vẽ
source: content/F12-history-of-mathematics/06-mathematics-in-arabic/04-arab-proofs.md
source_hash: "02112507"
translator: agent
reviewed_by: ""
---

Al-Khwarizmi phát biểu sáu quy tắc trước và chứng minh chúng sau. Ba loại không cần lấy một nửa số căn, và cho ba loại kia ông viết các chương riêng, “trong đó một hình vẽ sẽ được đưa ra cho mỗi trường hợp, để chỉ ra lý do của việc lấy một nửa” [@rosen1831, p. 13]. Mục này theo các hình vẽ của hai loại ghép đầu tiên.

## Loại thứ nhất với hai hình vẽ

Hình vẽ thứ nhất là @fig:arab-first-figure của Mục 6.1. Văn bản của Rosen đặt bốn hình chữ nhật chiều rộng $2\frac12$, một phần tư của mười căn, lên bốn cạnh của hình vuông [@rosen1831, p. 14]. Còn thiếu bốn hình vuông ở góc, mỗi hình $2\frac12$ nhân $2\frac12$, và chúng thêm 25 [@rosen1831, pp. 14-15]. Rồi cuốn sách giải thích vì sao nó bình phương một nửa chứ không bình phương một phần tư. Bốn lần bình phương của một phần tư một số bằng bình phương của một nửa số đó [@rosen1831, p. 15].

Hình vẽ thứ hai chỉ cần hai hình chữ nhật. Mỗi hình có chiều dài năm, một nửa số căn, và chiều rộng của nó là cạnh của hình vuông. Chúng đứng trên hai cạnh của hình vuông, và một hình vuông ở góc, năm nhân năm, hoàn thành hình vuông lớn [@rosen1831, pp. 15-16]. @fig:arab-second-figure vẽ nó với các diện tích thay cho các chữ cái.

::: figure fig:arab-second-figure {fig=f12-arab-second-figure width=0.4}
Hình vẽ thứ hai của al-Khwarizmi cho $x^2 + 10x = 39$. Hình vuông $x^2$ và hai hình chữ nhật $5x$ tạo thành 39. Hình vuông ở góc 25 hoàn thành một hình vuông cạnh $x + 5$, tức là 64. Theo [@rosen1831, pp. 15-16].
:::

::: proposition prop:arab-gnomon (Hình vẽ thứ hai) {lean="none: an identity of polynomials read off a figure, which the text proves in one line"}
Cho $b, c > 0$, và cho $x > 0$ thỏa mãn $x^2 + bx = c$. Khi đó
$$ \left(x + \frac b2\right)^2 = c + \left(\frac b2\right)^2 , $$
nên $x = \sqrt{c + (b/2)^2} - b/2$.
:::

::: proof
Hình vuông cạnh $x + b/2$ gồm hình vuông $x^2$, hai hình chữ nhật $\frac b2 x$ và hình vuông ở góc $(b/2)^2$. Hình vuông và hai hình chữ nhật tạo thành $x^2 + bx = c$. Lấy căn dương của cả hai vế và trừ đi $b/2$.
:::

Với $b = 10$ và $c = 39$, đây là phép tính của cuốn sách: $39 + 25 = 64$, cạnh là 8, và $8 - 5 = 3$ [@rosen1831, p. 16]. Phần được tô màu của hình là gnomon của phép [[cut-and-paste-geometry|cắt và ghép]] ở Chương 2 (@fig:meso-gnomon).

## Loại thứ hai với các chữ cái của Rosen

Hình vẽ cho $x^2 + 21 = 10x$ khó hơn, vì số đứng ở cùng vế với bình phương. Rosen đưa ra nó với các chữ cái, ở các trang 16 tới 18. @fig:arab-two-roots chép lại các chữ cái của ông và vẽ các độ dài của ví dụ.

::: figure fig:arab-two-roots {fig=f12-arab-two-roots width=0.75}
Hình vẽ của al-Khwarizmi cho $x^2 + 21 = 10x$, với các chữ cái của Rosen. Hình vuông $AD$ có cạnh $x = 3$ và hình chữ nhật $HB$ có diện tích 21, nên $HC = 10$. Hình vuông $MT$ trên $TK = 5$ có diện tích 25, và dải $MR$ bằng dải $TA$. Vậy hình vuông nhỏ $KR$ là $25 - 21 = 4$. Theo [@rosen1831, pp. 16-18].
:::

::: theorem thm:arab-two-roots (Hình vẽ của loại thứ hai) {lean="none: the proof compares areas of a figure, and its modern content is the identity of Elements II.5, which the text checks"}
Cho $b, c > 0$, và cho $x$ là một nghiệm của $x^2 + c = bx$ với $0 < x < b/2$. Khi đó
$$ \left(\frac b2 - x\right)^2 = \left(\frac b2\right)^2 - c , $$ {#eq:arab-two-roots}
nên $x = b/2 - \sqrt{(b/2)^2 - c}$. Số $b/2 + \sqrt{(b/2)^2 - c} = b - x$ là một nghiệm thứ hai.
:::

::: proof
Ta theo các bước của cuốn sách [@rosen1831, pp. 16-18]. Cho $AD$ là một hình vuông cạnh $x$, với cạnh trên $AC$ và cạnh phải $CD$. Ghép vào nó hình chữ nhật $HB$, với chiều rộng $HN = x$ và diện tích $c$. Cả hình chữ nhật $HD$ có diện tích $x^2 + c = bx$ và chiều rộng $x$, nên chiều dài $HC$ của nó là $b$.

Cho $G$ là trung điểm của $HC$, nên $GC = HG = b/2$, và cho $GT$ song song với $CD$, với $GT = x$. Kéo dài $TG$ quá $G$ tới $K$ với $TK = b/2$, và hoàn thành hình vuông $MT$ với các đỉnh $M$, $K$, $T$ và $N$. Diện tích của nó là $(b/2)^2$. Trên $KM$ lấy $KL = KG$, và cho $LR$ cắt $HC$ tại $R$. Khi đó $KR$ là một hình vuông với cạnh $KG = b/2 - x$.

Hình chữ nhật $MR$ có các cạnh $ML = b/2 - KG = x$ và $MH = KG$. Hình chữ nhật $TA$ có các cạnh $TG = x$ và $GA = HA - HG = (b - x) - b/2 = b/2 - x$. Vậy hai hình chữ nhật bằng nhau. Hình vuông $MT$ gồm hình chữ nhật $HT$, hình chữ nhật $MR$ và hình vuông $KR$. Đặt $TA$ vào chỗ của $MR$. Các hình chữ nhật $HT$ và $TA$ tạo thành $HB$, có diện tích là $c$. Vậy
$$ \left(\frac b2\right)^2 = c + KR , $$
và hình vuông $KR$ là $(b/2)^2 - c$. Đây là @eq:arab-two-roots. Cạnh của nó là $RG = GA = \sqrt{(b/2)^2 - c}$, và nghiệm là $AC = GC - GA$.

Với nghiệm thứ hai, đặt $y = b - x$. Khi đó $y^2 + c = b^2 - 2bx + (x^2 + c) = b^2 - bx = by$. Trong hình vẽ, $y = CG + GR = CR$.
:::

Với $b = 10$ và $c = 21$, hình vuông $KR$ là 4 và $RG = 2$. Vậy $AC = 5 - 2 = 3$. Cuốn sách nói thêm rằng $CG + GR = 7$ là “căn của một bình phương lớn hơn” [@rosen1831, p. 18]. Đây là nghiệm thứ hai của Mục 6.3.

## Hình vẽ chứng minh được gì

Hình vẽ giả thiết $x < b/2$, vì điểm $A$ nằm giữa $G$ và $C$. Nếu $x = b/2$, hình vuông $KR$ co lại thành điểm $G$, và @eq:arab-two-roots nói $(b/2)^2 = c$. Đây là trường hợp bằng nhau của cuốn sách. Nếu $x > b/2$, thì $b - x < b/2$, và hình vẽ vẽ nghiệm kia. Vậy một hình vẽ bao quát mọi trường hợp có nghiệm.

Viết bằng chữ cái, chứng minh là đồng nhất thức
$$ x(b - x) + \left(\frac b2 - x\right)^2 = \left(\frac b2\right)^2 , $$
với $x(b - x) = c$. Đây là @eq:eucl-ii5, đồng nhất thức của Elements II.5 trong @ex:eucl-ii5. Hình vẽ của Euclid có các đường thẳng và các diện tích nhưng không có số. Hình vẽ của al-Khwarizmi có số: hình chữ nhật $HB$ là 21, và hình vuông $MT$ là 25. Mỗi bước của quy tắc trong Mục 6.3 trở thành một bước của hình vẽ. Lấy một nửa số căn là điểm $G$, bình phương nửa đó là hình vuông $MT$, và bớt đi số thì còn lại $KR$.

Cuốn sách hứa một hình vẽ cho mỗi loại trong ba loại cần lấy một nửa số căn [@rosen1831, p. 13]. Bản dịch của Rosen cho hình vẽ của loại thứ ba, $x^2 = 3x + 4$, ở pp. 19-20. @exr:arab-third-figure yêu cầu một hình vẽ như thế với các chữ cái. Chương 7 đưa mạch các hình vẽ và các quy tắc tới phương trình bậc ba.

::: check chk:arab-proofs

1. Trong hình vẽ thứ hai cho $x^2 + 6x = 16$, diện tích của hai hình chữ nhật và của hình vuông ở góc là bao nhiêu? $x$ bằng bao nhiêu?
2. Vẽ hình của @thm:arab-two-roots cho $x^2 + 16 = 10x$. Tìm $GC$, hình vuông $KR$, $RG$, $AC$ và $CR$.
3. Trong chứng minh của @thm:arab-two-roots, vì sao độ dài $HC$ bằng $b$?
:::

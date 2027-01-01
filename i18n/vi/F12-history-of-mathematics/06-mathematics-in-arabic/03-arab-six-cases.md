---
title: Sáu loại phương trình
source: content/F12-history-of-mathematics/06-mathematics-in-arabic/03-arab-six-cases.md
source_hash: "c3e52b72"
translator: agent
reviewed_by: ""
---

Al-Khwarizmi làm việc với ba loại số: căn, bình phương và số đơn thuần [@rosen1831, p. 5]. Một bài toán trong sách của ông phát biểu rằng một vài trong số chúng, gộp lại với nhau, bằng một vài số khác. Nhiệm vụ đầu tiên của ông là đưa mọi bài toán như thế về một dạng trong một danh sách nhỏ các dạng. Hai phép toán trong nhan đề của ông làm việc này.

## Phục hồi và đối lập

Rosen giải thích hai từ Ả Rập trong phần ghi chú của ông. Động từ đứng sau *jebr*, theo cách viết của ông, “nghĩa gốc là phục hồi một vật bị gãy, nhất là chữa một cái xương bị gãy” [@rosen1831, pp. 177-178]. Trong đại số, nó có nghĩa là “chuyển các lượng âm sang vế đối diện bằng cách đổi dấu của chúng” [@rosen1831, p. 178]. Ví dụ của ông biến $x^2 - 6 = 23$ thành $x^2 = 29$. Với *mokābalah*, Rosen dịch lời của một tác giả Ả Rập muộn hơn, Abu Abdallah al-Hosain ben Ahmed. Từ này có nghĩa là “sự loại bỏ các đại lượng bằng nhau ở cả hai vế (của phương trình)” [@rosen1831, p. 183].

::: definition def:arab-jabr (al-jabr và al-muqabala) {lean="none: the names of two steps of a calculation, not a mathematical object"}
Cho một phương trình mà mỗi vế là một tổng các hạng tử, và có một vài hạng tử bị trừ đi. Hai bước đưa phương trình đó về một dạng chuẩn là **al-jabr và al-muqabala (phép bù và phép cân bằng)**. *Al-jabr* (phục hồi, tức phép bù) cộng mỗi hạng tử bị trừ vào cả hai vế, để không còn hạng tử nào bị trừ. *Al-muqabala* (đối lập, tức phép cân bằng) bớt đi ở cả hai vế cùng một lượng của một lũy thừa có mặt ở cả hai vế, để mỗi lũy thừa chỉ đứng ở một vế.
:::

Ví dụ, ta bắt đầu từ $2x^2 + 5 - 3x = x^2 + 3 + x$. Al-jabr cộng $3x$ vào cả hai vế, được $2x^2 + 5 = x^2 + 4x + 3$. Al-muqabala bớt $x^2$ và $3$ ở cả hai vế, được $x^2 + 2 = 4x$. Các quy tắc dưới đây lấy một bình phương, nên một bước cuối chia cả hai vế cho số bình phương. Cuốn sách nói: “Mỗi khi bạn gặp một bội hoặc một phần của một bình phương, hãy đưa nó về một bình phương trọn vẹn” [@rosen1831, p. 13]. Ở đây số bình phương đã là 1.

## Sáu loại

Sau hai bước, mỗi loại trong ba loại số đứng ở một vế hoặc vắng mặt. Al-Khwarizmi liệt kê các dạng thu được [@rosen1831, pp. 5-8]. Ba dạng là đơn: bình phương bằng căn, bình phương bằng số, và căn bằng số. Ba dạng là ghép: bình phương và căn bằng số, bình phương và số bằng căn, và căn và số bằng bình phương. Ông không có dạng nào với số 0 ở một vế. Trong một dạng như thế, mọi hạng tử đều dương, nên tổng của chúng không bao giờ bằng 0.

Số sáu suy ra từ một quy tắc tổng quát. Mục 6.5 dùng cùng quy tắc đó cho các phương trình bậc ba.

::: proposition prop:arab-count (Số các loại) {lean="none: a count of pairs of sets, which the text proves in four lines by inclusion and exclusion"}
Cho $n \ge 1$. Số các cặp không thứ tự $\{L, R\}$ gồm hai tập con khác rỗng và rời nhau của một tập có $n$ phần tử là
$$ \frac{3^n - 2 \cdot 2^n + 1}{2} . $$ {#eq:arab-count}
Với $n = 3$ số này là $6$, và với $n = 4$ nó là $25$.
:::

::: proof
Mỗi phần tử đi vào $L$, vào $R$ hoặc không vào tập nào. Điều này cho $3^n$ cặp có thứ tự $(L, R)$ gồm các tập con rời nhau. Trong số đó, $2^n$ cặp có $L$ rỗng và $2^n$ cặp có $R$ rỗng, và một cặp có cả hai tập rỗng. Vậy $3^n - 2 \cdot 2^n + 1$ cặp có thứ tự có cả hai tập khác rỗng. Phép đổi chỗ $(L, R) \mapsto (R, L)$ xếp chúng thành các đôi. Không cặp có thứ tự nào là ảnh của chính nó qua phép đổi chỗ, vì $L = R$ với $L \cap R$ rỗng buộc $L$ phải rỗng. Vậy số các cặp không thứ tự bằng một nửa số các cặp có thứ tự. Với $n = 3$ số này là $(27 - 16 + 1)/2 = 6$, và với $n = 4$ nó là $(81 - 32 + 1)/2 = 25$.
:::

Các hạng tử $x^2$, $x$ và $1$ tạo thành một tập ba phần tử, nên có sáu loại. Với số bình phương được đưa về 1 và $b, c > 0$, chúng là
$$ x^2 = bx, \quad x^2 = c, \quad x = c, \quad x^2 + bx = c, \quad x^2 + c = bx, \quad x^2 = bx + c . $$
Mỗi loại đơn có một nghiệm dương: lần lượt là $b$, $\sqrt c$ và $c$.

## Các quy tắc cho các loại ghép

Loại ghép thứ nhất là bài toán của Mục 6.1. Nghiệm dương duy nhất của nó là @eq:arab-first-rule, như @prop:meso-cut-and-paste chứng minh. Loại thứ hai là loại đầu tiên có hai đáp số. Ví dụ của al-Khwarizmi viết [@rosen1831, p. 11]:

> “một bình phương và hai mươi mốt đơn vị số bằng mười căn của cùng bình phương đó”

Trong ký hiệu của chúng ta, đây là $x^2 + 21 = 10x$. Lấy một nửa số căn, được 5, và bình phương nửa đó, được 25. Bớt đi 21, còn lại 4, có căn là 2. Trừ 2 khỏi 5, và căn của bình phương là 3. Rồi cuốn sách viết tiếp: “Hoặc bạn có thể cộng căn vào một nửa số căn; tổng là bảy” [@rosen1831, p. 11]. Cả $9 + 21 = 30$ và $49 + 21 = 70$ đều đúng. Cuốn sách cũng bảo người đọc “thử giải nó bằng phép cộng, và nếu cách đó không được, thì phép trừ chắc chắn sẽ được” [@rosen1831, p. 11]. Nếu bình phương của nửa đó nhỏ hơn số, “trường hợp ấy là không thể”. Nếu hai số bằng nhau, căn là nửa số căn [@rosen1831, p. 12].

Loại thứ ba có một đáp số. Ví dụ là “ba căn và bốn số đơn thuần bằng một bình phương” [@rosen1831, p. 12]. Lấy một nửa số căn, được $1\frac12$, và bình phương nó, được $2\frac14$. Cộng 4, được $6\frac14$, có căn là $2\frac12$. Cộng nửa đó vào, và căn là 4 [@rosen1831, pp. 12-13]. Phép thử là $12 + 4 = 16$.

Theo cách nói hiện đại, các quy tắc là mệnh đề sau. Nó chỉ đếm các nghiệm dương, như cuốn sách.

::: proposition prop:arab-rules (Các quy tắc của loại thứ hai và loại thứ ba) {lean="none: two cases of the quadratic formula for positive numbers, which the text proves by completing the square"}
Cho $b, c > 0$.

1. Nếu $(b/2)^2 > c$, thì $x^2 + c = bx$ có hai nghiệm dương $b/2 - \sqrt{(b/2)^2 - c}$ và $b/2 + \sqrt{(b/2)^2 - c}$. Nếu $(b/2)^2 = c$, nó có nghiệm duy nhất $b/2$. Nếu $(b/2)^2 < c$, nó không có nghiệm thực.
2. Phương trình $x^2 = bx + c$ có nghiệm dương duy nhất $b/2 + \sqrt{(b/2)^2 + c}$.
:::

::: proof
Theo [[completing-the-square|phương pháp hoàn thành bình phương]] (@thm:cs-complete),
$$ x^2 - bx + c = \left(x - \frac b2\right)^2 - \left(\frac{b^2}{4} - c\right) . $$
Vậy các nghiệm của loại thứ hai là các $x$ với $(x - b/2)^2 = (b/2)^2 - c$. Điều này cho ba trường hợp của phần 1, như trong @thm:qf-discriminant. Trong trường hợp thứ nhất, $\sqrt{(b/2)^2 - c} < b/2$ vì $c > 0$, nên cả hai nghiệm đều dương.

Tương tự, $x^2 - bx - c = (x - b/2)^2 - ((b/2)^2 + c)$. Vậy các nghiệm của loại thứ ba là $b/2 \pm \sqrt{(b/2)^2 + c}$. Vì $\sqrt{(b/2)^2 + c} > b/2$, nghiệm với dấu cộng là dương và nghiệm kia là âm.
:::

Ba trường hợp của phần 1 là ba trường hợp của al-Khwarizmi. Số $(b/2)^2 - c$ bằng một phần tư của [[discriminant|biệt thức]] $b^2 - 4c$. Trong trường hợp bằng nhau, hai nghiệm trùng nhau thành một [[double-root|nghiệm kép]].

Chương trình trong examples/F12/arabic phát biểu quy tắc của loại thứ hai như cuốn sách. Với $b = 10$ và $c = 21$, nó trả về 3 và 7.

```go file=examples/F12/arabic/arabic.go region=rules
h := b / 2   // halve the roots
d := h*h - c // square the half and take away the number
switch {
case d < 0:
    return nil // the problem is impossible
case d == 0:
    return []float64{h} // the root is the half
}
r := math.Sqrt(d)
return []float64{h - r, h + r} // subtract the root, or add it
```

Cuốn sách chứng minh ba quy tắc bằng hình vẽ. Mục 6.4 trình bày các chứng minh này.

::: check chk:arab-six-cases

1. Dùng al-jabr và al-muqabala cho $3x^2 + 4 - x = 2x^2 + 7x - 8$. Loại nào thu được, và các nghiệm dương của nó là gì?
2. Với những $c > 0$ nào thì $x^2 + c = 8x$ có hai nghiệm dương? Điều gì xảy ra với $c = 16$?
3. Một bài toán có $x^2$, $x$, $1$ và cả $x^3$. Bây giờ @eq:arab-count cho bao nhiêu loại?
:::

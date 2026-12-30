---
title: "Ba bài toán mà thước thẳng và compa không giải được"
source: content/S16-euclidean-geometry/11-constructions/05-cns-impossible.md
source_hash: "dfc97bf5"
translator: agent
reviewed_by: ""
---

## Ba bài toán

Các nhà hình học Hy Lạp ở thế kỷ V trước Công nguyên đã đặt ra ba bài toán dựng hình [@heath1921v1, Chapter VII]. Trong mỗi bài, dụng cụ là một thước thẳng không có vạch chia và một compa, và các quy tắc là những quy tắc của @sec:cns-rules.

1. Gấp đôi hình lập phương. Cho cạnh của một hình lập phương, hãy dựng cạnh của hình lập phương có thể tích gấp đôi. Lấy cạnh đã cho làm đơn vị, bài toán này đòi hỏi dựng độ dài $\sqrt[3]{2}$.
2. Chia ba một góc. Cho một góc, hãy dựng một góc có số đo bằng một phần ba góc đó.
3. Cầu phương hình tròn. Cho một hình tròn, hãy dựng một hình vuông có cùng diện tích. Lấy bán kính làm đơn vị, hình tròn có diện tích $\pi$, nên bài toán này đòi hỏi dựng độ dài $\sqrt{\pi}$.

S12, Chương 7, đã kể câu chuyện về bàn thờ ở Delos, gắn với bài toán thứ nhất. Trong hơn hai nghìn năm, không ai giải được bài nào trong ba bài, và cũng không ai chứng minh được rằng chúng không có lời giải. Câu trả lời đến vào thế kỷ XIX, và nó đến từ đại số.

## Câu trả lời

Theo @thm:cns-field và @rem:cns-only-these, các độ dài dựng được chính là các số dương được tạo từ 1 bằng bốn phép tính và phép khai căn bậc hai. Mỗi số loại này là nghiệm của một phương trình đa thức với hệ số nguyên. Chẳng hạn, $x = \sqrt{2 + \sqrt3}$ cho $x^2 - 2 = \sqrt3$, nên $(x^2 - 2)^2 = 3$, và $x^4 - 4x^2 + 1 = 0$. Bậc là 4, một lũy thừa của 2, vì có hai phép khai căn bậc hai. Năm 1837, Pierre Wantzel chứng minh rằng đây là quy luật chung, và quy luật này loại bỏ hai bài toán đầu [@wantzel1837]. Năm 1882, Ferdinand Lindemann chứng minh rằng $\pi$ không là nghiệm của bất kỳ đa thức nào như vậy [@lindemann1882].

::: theorem thm:cns-impossible (Hình lập phương và phép chia ba góc)
(a) (Wantzel, 1837) Một phương trình bậc ba $x^3 + px^2 + qx + s = 0$ với hệ số nguyên mà không có nghiệm nào là phân số thì không có nghiệm nào dựng được. Đặc biệt, $\sqrt[3]{2}$, một nghiệm của $x^3 - 2 = 0$, không phải là độ dài dựng được, và không thể gấp đôi hình lập phương.

(b) (Wantzel, 1837) Không thể chia ba góc $60^\circ$: không thể dựng góc $20^\circ$ từ một đoạn thẳng đơn vị.
:::

::: theorem thm:cns-lindemann (Không thể cầu phương hình tròn) {lean="none: Lindemann's theorem is quoted for its consequence, and its proof needs analysis far beyond this volume"}
(Lindemann, 1882) Số $\pi$ không là nghiệm của bất kỳ đa thức nào với hệ số nguyên, trừ đa thức không. Vậy $\sqrt\pi$ không phải là độ dài dựng được, và không thể cầu phương hình tròn.
:::

Ta không chứng minh các định lý này trong cuốn sách này. Chứng minh của @thm:cns-impossible dùng đại số về trường và bậc của trường, và nó nằm ở A5, Chương 3. Chứng minh của @thm:cns-lindemann dùng giải tích và khó hơn nhiều. Tuy vậy, ta vẫn có thể thấy vì sao (b) suy ra từ (a). Nếu dựng được góc $20^\circ$ thì cũng dựng được tam giác vuông có góc này và cạnh huyền bằng 2, bằng cách hạ một đường vuông góc. Lượng giác ở một tập sau cho thấy cạnh góc vuông kề với góc này, $x = 2\cos 20^\circ$, là nghiệm của
$$ x^3 - 3x - 1 = 0 . $$
Phương trình bậc ba này không có nghiệm nào là phân số (@exr:cns-no-fraction), nên theo (a), $x$ không phải là độ dài dựng được.

Phần (b) không nói rằng không có góc nào chia ba được. Góc $90^\circ$ chia ba được: một phần ba của nó, $30^\circ$, bằng một nửa góc của tam giác đều. Góc $180^\circ$ và góc $45^\circ$ cũng chia ba được. Định lý nói rằng không có một phép dựng duy nhất nào dùng được cho mọi góc, vì nó không làm được với góc $60^\circ$.

::: pitfall pit:cns-impossible-meaning (“Không thể” nghĩa là gì)
“Không ai chia ba được một góc” không có nghĩa là “chưa ai tìm ra cách”. Đó là một định lý đã được chứng minh, với các quy tắc chính xác: một thước thẳng không có vạch chia, một compa, và một số hữu hạn bước. Mỗi năm, người ta vẫn gửi các “phép chia ba góc” đến các khoa toán. Mỗi phép đều phạm một quy tắc: nó dùng một vạch trên thước, hoặc vô hạn bước, hoặc nó cho một góc chỉ gần bằng một phần ba. Một phép dựng chính xác đến một phần triệu vẫn không phải là chính xác, và không tồn tại một chứng minh chính xác cho một khẳng định sai. Trước khi kiểm tra một phép dựng như vậy, hãy đo: sai số thường nhìn thấy được.
:::

Một phép chia ba sai thường gặp là chia cạnh đối diện thành ba phần bằng nhau. @fig:cns-wrong-trisection cho thấy vì sao cách đó sai.

::: figure fig:cns-wrong-trisection {fig=s16-cns-wrong-trisection width=0.55}
Trong tam giác cân có góc ở đỉnh $120^\circ$, các điểm $D$ và $E$ chia $BC$ thành ba phần bằng nhau. Các góc tại $A$ là $30^\circ$, $60^\circ$ và $30^\circ$, chứ không phải ba góc $40^\circ$.
:::

@exr:cns-wrong-trisection chứng minh rằng góc ở giữa luôn lớn nhất trong ba góc.

## Các dụng cụ khác và đa giác đều

Với các dụng cụ khác, các bài toán này giải được. Một thước thẳng có hai vạch là đủ để chia ba mọi góc. Phép dựng dưới đây nằm trong một tập hợp các bổ đề được truyền lại đến nay dưới tên Archimedes. Người Hy Lạp gọi phép dựng dùng một thước có vạch trượt đi là *neusis*.

::: remark rem:cns-neusis (Chia ba một góc bằng thước có vạch)
Cho $\angle AOB = 3x$ là một góc nhọn với $A$ và $B$ nằm trên đường tròn tâm $O$ bán kính $r$ (@fig:cns-neusis). Đánh dấu hai điểm cách nhau $r$ trên một thước. Đặt thước đi qua $B$, rồi trượt và xoay thước cho đến khi một vạch $D$ nằm trên đường thẳng $AO$, ở phía bên kia của $O$, và vạch kia $C$ nằm trên đường tròn, ở giữa $B$ và $D$. Khi đó $\angle ODC = x$, bằng một phần ba của $\angle AOB$. Lý do: các tam giác $DCO$ và $COB$ là tam giác cân, và định lý góc ngoài (@cor:pll-exterior-angle) được áp dụng hai lần (@exr:cns-neusis-proof). Một góc tù gồm $90^\circ$ và một góc nhọn. Một phần ba của $90^\circ$ là $30^\circ$, góc mà ta dựng được, nên ta cộng $30^\circ$ với một phần ba của phần góc nhọn. Bước “trượt cho đến khi” không được phép theo các quy tắc của @sec:cns-rules: nó không phải là giao điểm của những đường thẳng và đường tròn ta đã vẽ.
:::

::: figure fig:cns-neusis {fig=s16-cns-neusis width=0.6}
Phép chia ba góc của Archimedes. Thước đi qua $B$ mang các vạch $C$ và $D$ với $CD = r$. Khi đó $CD = CO = OB$, và góc tại $D$ bằng một phần ba của $\angle AOB$.
:::

Các đa giác đều đặt ra một câu hỏi cuối cùng cùng loại. Thước thẳng và compa dựng được các đa giác đều có 3, 4, 5, 6, 8 và 10 cạnh. Từ tam giác đều và ngũ giác đều, chúng cũng cho đa giác đều 15 cạnh, vì $\frac{2}{5} - \frac{1}{3} = \frac{1}{15}$ của một vòng đầy. Người Hy Lạp đã biết tất cả những điều này [@joyce1996iv16]. Năm 1796, chàng trai trẻ Carl Friedrich Gauss phát hiện ra rằng đa giác đều 17 cạnh cũng dựng được. Trong cuốn sách năm 1801, ông mô tả tất cả các đa giác đều $n$ cạnh dựng được. Số $n$ phải bằng một lũy thừa của 2 nhân với một tích các số nguyên tố khác nhau có dạng $2^{2^k} + 1$, gọi là các số nguyên tố Fermat, như 3, 5, 17, 257 và 65537 [@gauss1801, Section VII]. Gauss khẳng định rằng không có $n$ nào khác dùng được, và Wantzel chứng minh điều đó vào năm 1837. Vậy không dựng được đa giác đều 7 cạnh và đa giác đều 9 cạnh. Đa giác đều 9 cạnh lại là bài toán chia ba góc: góc ở tâm của nó, $40^\circ$, bằng một phần ba của $120^\circ$.

::: check chk:cns-impossible
1. Độ dài nào sẽ gấp đôi một hình lập phương có cạnh 3?
2. Có thể chia ba góc $45^\circ$ bằng thước thẳng và compa không?
3. Trong các đa giác đều có 12, 14, 20 và 51 cạnh, những đa giác nào dựng được? (Chú ý rằng $51 = 3 \cdot 17$.)
:::

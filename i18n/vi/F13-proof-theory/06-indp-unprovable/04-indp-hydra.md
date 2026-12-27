---
title: "Hercules và con hydra"
source: content/F13-proof-theory/06-indp-unprovable/04-indp-hydra.md
source_hash: "626a2b42"
translator: agent
reviewed_by: ""
---

Nhiệm vụ thứ hai của Hercules là giết con hydra ở Lerna, một con vật có nhiều đầu. Khi anh ta chặt một cái đầu, những cái đầu mới mọc ra. Kirby và Paris đã làm một trò chơi toán học từ câu chuyện này và công bố nó cùng với định lý của họ về các dãy Goodstein [@kirby1982]. Con hydra là một cây, các đầu là các lá của cây, và các đầu mới mọc theo một cách xác định. Trong mỗi bước, Hercules chặt một đầu. Con hydra ngày càng lớn. Anh ta có thắng được không?

## Các quy tắc

::: definition def:indp-hydra (Hydra và trận đấu) {lean="none: dự kiến làm trong math3-lean trên các mã của Chương 3"}
Một *hydra* là một cây có gốc hữu hạn trong đó các con của mỗi nút có một thứ tự từ trái sang phải. Một *đầu* là một nút không có con nào và không phải là gốc.

**Trò chơi hydra** diễn ra qua các *giai đoạn*, được đánh số $s, s + 1, s + 2, \dots$ kể từ một giai đoạn đầu tiên $s \ge 0$. Ở giai đoạn $n$, Hercules chọn một đầu $x$ và chặt nó. Gọi $p$ là cha của $x$.

1. Nếu $p$ là gốc thì không có gì mọc ra.
2. Nếu $p$ không phải là gốc, gọi $q$ là cha của $p$, và gọi $T$ là phần của con hydra từ $p$ trở lên sau nhát chặt. Con hydra mọc thêm $n$ bản sao mới của $T$ tại $q$, ngay bên cạnh $T$. Vậy bây giờ $q$ có $n + 1$ nhánh giống nhau ở chỗ của nhánh đã bị thương.

Sau đó giai đoạn $n + 1$ bắt đầu. *Trận đấu* kết thúc khi chỉ còn lại gốc, và khi đó Hercules đã thắng. Một *chiến lược* là một quy tắc cho biết anh ta chặt đầu nào.
:::

Số bản sao mới chính là số của giai đoạn. Vì vậy con hydra mọc ngày càng nhanh. @fig:indp-hydra-step cho thấy một nhát chặt ở giai đoạn 2.

::: figure fig:indp-hydra-step {fig=f13-indp-hydra-step width=0.95}
Một nhát chặt ở giai đoạn 2. Bên trái là con hydra trước nhát chặt, với đầu sắp bị chặt được đánh dấu. Cha $p$ của đầu này còn giữ lại một đầu. Bên phải là con hydra sau nhát chặt. Hai bản sao của nhánh bị thương đã mọc ra tại ông $q$, nên có ba nhánh giống nhau. Các phần khác của con hydra không thay đổi.
:::

::: example ex:indp-small-battles (Các hydra nhỏ)
Mọi trận đấu đều bắt đầu ở giai đoạn 1.

1. *Một đầu trên gốc.* Hercules chặt đầu ấy và thắng sau 1 bước. Với $k$ đầu trên gốc, anh ta cần $k$ bước, vì không có gì mọc ra.
2. *Một đầu trên một cái cổ.* Gốc có một con $p$, và $p$ có một con $x$. Hercules chặt $x$ ở giai đoạn 1. Bây giờ $p$ không có con nào, và gốc có thêm 1 bản sao của $p$. Vậy có hai đầu trên gốc, và anh ta cần thêm 2 bước. Tổng cộng là 3 bước.
3. *Một cái cổ và một đầu.* Ta thêm một đầu tại gốc vào con hydra của phần 2. Nếu Hercules chặt đầu này trước thì cái cổ bị chặt ở giai đoạn 2 và cho ba đầu. Tổng cộng là $1 + 1 + 3 = 5$ bước. Nếu anh ta bắt đầu từ cái cổ thì có $1 + 3 = 4$ bước.

Vậy thứ tự của các nhát chặt làm thay đổi độ dài.
:::

@fig:indp-hydra-battle cho thấy phần đầu của một trận đấu dài hơn. Con hydra là một đường đi có ba cạnh, và nó có một đầu. Sau hai bước nó có ba đầu, và sau ba bước nó có sáu đầu.

::: figure fig:indp-hydra-battle {fig=f13-indp-hydra-battle width=0.95}
Tám con hydra đầu tiên của một trận đấu bắt đầu ở giai đoạn 1 với một đường đi có ba cạnh. Hercules luôn chặt đầu bên phải. Dưới mỗi con hydra là giai đoạn và số thứ tự của nó. Trận đấu kéo dài 37 bước.
:::

## Số thứ tự của một con hydra

Số đầu có thể tăng trong một bước, và số nút cũng vậy. Cái gì giảm? Nhánh bị thương trở nên đơn giản hơn, và đổi lại con hydra nhận được nhiều bản sao của nhánh đơn giản hơn ấy. Đây là tình huống của @thm:onot-multiset: một thứ được thay bằng một số hữu hạn bất kỳ những thứ nhỏ hơn. Để dùng điều này ở mọi độ cao cùng một lúc, ta gán cho mỗi nút một số thứ tự.

Một nút không có con nào nhận số thứ tự 0. Nếu các con của một nút có các số thứ tự $\alpha_1, \dots, \alpha_k$ thì nút ấy nhận
$$ \omega^{\alpha_1} \oplus \omega^{\alpha_2} \oplus \dots \oplus \omega^{\alpha_k} , $$ {#eq:indp-hydra-ordinal}
với tổng tự nhiên của @def:onot-natural-sum. *Số thứ tự của con hydra* là số thứ tự của gốc của nó. Tổng tự nhiên không phụ thuộc vào thứ tự của các số hạng, nên thứ tự của các nhánh không ảnh hưởng gì đến số thứ tự. Theo @prop:onot-trees, số thứ tự cho ta biết con hydra, chỉ trừ thứ tự các nhánh này: các mã là các cây có gốc, và mỗi mã dưới $\varepsilon_0$ là số thứ tự của một con hydra.

Sau đây là bốn ví dụ. Con hydra chỉ gồm một gốc có số thứ tự 0. Với $k$ đầu trên gốc, số thứ tự là $k$. Cái cổ trong @ex:indp-small-battles có số thứ tự $\omega^1 = \omega$, và khi có thêm một đầu, số thứ tự là $\omega + 1$. Một đường đi có ba cạnh có số thứ tự $\omega^\omega$. Một đường đi có $k + 2$ cạnh có số thứ tự $e_k$, vì thêm một cạnh ở dưới là thêm một $\omega$ ở dưới.

Các số thứ tự của tám con hydra trong @fig:indp-hydra-battle là
$$ \omega^\omega , \; \omega^2 , \; \omega \cdot 3 , \; \omega \cdot 2 + 4 , \; \omega \cdot 2 + 3 , \; \omega \cdot 2 + 2 , \; \omega \cdot 2 + 1 , \; \omega \cdot 2 . $$
Chúng giảm trong mỗi bước. Lý do như sau.

::: theorem thm:indp-hydra-ends (Hercules luôn thắng) {lean="none: dự kiến làm trong math3-lean trên các mã của Chương 3"}
Mỗi nhát chặt làm cho số thứ tự của con hydra nhỏ đi. Vậy mỗi trận đấu đều kết thúc, từ mỗi con hydra và mỗi giai đoạn đầu tiên, với mỗi chiến lược. Điều này vẫn đúng nếu trong mỗi bước con hydra được chọn một số hữu hạn bất kỳ các bản sao mới, thay cho số của giai đoạn.
:::

::: proof
Giả sử trong bước đang xét con hydra mọc $r$ bản sao, với $r$ là một số tự nhiên bất kỳ. Ta theo dõi các số thứ tự từ nhát chặt xuống đến gốc.

*Tại cha.* Gọi $\rho$ là số thứ tự của $p$ sau nhát chặt. Trước nhát chặt, $p$ có thêm một con, là đầu $x$ với số thứ tự 0. Vậy số thứ tự của $p$ khi ấy là $\rho \oplus \omega^0 = \rho \oplus 1$. Theo phần 2 của @prop:onot-natural-sum, $\rho < \rho \oplus 1$. Nếu $p$ là gốc thì đây là điều phải chứng minh.

*Tại ông.* Giả sử $p$ có cha là $q$, và gọi $\sigma$ là tổng tự nhiên của các lũy thừa ứng với các con khác của $q$. Số thứ tự của $q$ trước đây là $\sigma \oplus \omega^{\rho \oplus 1}$. Bây giờ nó là $\sigma \oplus \omega^\rho \cdot (r + 1)$, vì $r + 1$ nhánh giống nhau cho $r + 1$ số hạng bằng nhau. Từ $\rho < \rho \oplus 1$, ta được $\omega^\rho < \omega^{\rho \oplus 1}$. Theo phần 4 của @prop:onot-natural-sum, một tổng tự nhiên của hữu hạn số thứ tự dưới $\omega^{\rho \oplus 1}$ thì ở dưới $\omega^{\rho \oplus 1}$. Vậy $\omega^\rho \cdot (r + 1) < \omega^{\rho \oplus 1}$. Theo phần 2 của mệnh đề ấy, số thứ tự của $q$ trở nên nhỏ hơn.

*Xuống thấp hơn nữa.* Cho một nút $z$ có một con $y$ mà số thứ tự đã đi từ $\eta$ đến $\eta' < \eta$, và giả sử không có gì khác thay đổi tại $z$. Số thứ tự của $z$ đã đi từ $\sigma \oplus \omega^\eta$ đến $\sigma \oplus \omega^{\eta'}$, trong đó $\sigma$ ứng với các con khác. Số thứ tự này cũng nhỏ đi. Ta dùng điều đó cho các nút từ $q$ xuống đến gốc. Vậy số thứ tự của con hydra nhỏ đi.

Một trận đấu không có hồi kết sẽ cho ta một dãy vô hạn các số thứ tự giảm dần, mà không có dãy nào như vậy. Vậy mỗi trận đấu đều kết thúc. Nó chỉ có thể kết thúc khi không còn đầu nào, và khi đó chỉ còn lại gốc.
:::

Định lý này có một mặt đáng ngạc nhiên: Hercules không thể chơi dở. Anh ta không cần kế hoạch nào, và không kế hoạch nào cứu được con hydra. Nó có thể mọc một triệu bản sao ở giai đoạn 1 mà vẫn thua.

::: pitfall pit:indp-hydra-below (Các bản sao mọc ở đâu)
Các bản sao mọc tại *ông* của đầu bị chặt, thấp hơn vết thương một mức. Nếu chúng có thể mọc tại cha thì con hydra có thể thắng. Hãy chặt một đầu và để hai đầu mới mọc tại cùng nút ấy: khi đó trận đấu không bao giờ kết thúc. Chứng minh cần việc cả một nhánh được thay bằng các bản sao của một nhánh nhỏ hơn, mà hai đầu mới thì không nhỏ hơn đầu cũ.
:::

## Một trận đấu có thể dài đến đâu?

Với số bản sao theo các quy tắc, chứ không phải số bản sao tùy ý, độ dài có một cận. Trong mỗi bước chỉ có hữu hạn đầu để chọn. Xét cây gồm mọi trận đấu từ một con hydra $h$ ở một giai đoạn $s$. Mỗi nút của cây này có hữu hạn nút kế tiếp, và theo định lý, cây không có đường đi vô hạn nào. Theo bổ đề Kőnig, cây này hữu hạn. Vậy có một trận đấu dài nhất từ $(h, s)$. Nếu con hydra được chọn số bản sao thì lập luận này không dùng được, và không có cận nào ngay cả với con hydra trong phần 2 của @ex:indp-small-battles.

Với các hydra nhỏ, một chương trình có thể xem hết mọi trận đấu từ giai đoạn 1.

| Hydra | Trận đấu ngắn nhất | Trận đấu dài nhất |
| --- | --- | --- |
| $\omega$ | 3 | 3 |
| $\omega + 1$ | 4 | 5 |
| $\omega \cdot 2$ | 7 | 9 |
| $\omega^2$ | 10 | 13 |

Trong bốn trường hợp này, trận đấu dài nhất đến từ một chiến lược: luôn chặt đầu bên phải, nếu các nhánh nhỏ hơn đứng ở bên phải. Mục tiếp theo nghiên cứu chiến lược này.

::: check chk:indp-hydra

1. Vẽ một con hydra có số thứ tự $\omega^{\omega + 2} + \omega$. Nó có bao nhiêu đầu?
2. Một nhát chặt ở giai đoạn 3 trúng một đầu mà cha của nó có thêm hai đầu nữa và ông của nó là gốc. Số thứ tự thay đổi thế nào?
3. Vì sao chứng minh dùng tổng tự nhiên mà không dùng tổng thông thường của các số thứ tự?
4. Trong mỗi bước, Hercules chặt hai đầu, đầu này sau đầu kia, và cả hai nhát chặt được tính vào cùng một giai đoạn. Anh ta có còn luôn thắng không?
:::

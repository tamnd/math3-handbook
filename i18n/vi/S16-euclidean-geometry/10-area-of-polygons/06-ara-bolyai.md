---
title: "Cắt một đa giác thành một đa giác khác"
source: content/S16-euclidean-geometry/10-area-of-polygons/06-ara-bolyai.md
source_hash: "ede0f4fa"
translator: agent
reviewed_by: ""
---

Ta quay lại câu hỏi thứ hai ở phần mở đầu. Có thể cắt hình chữ L thành các mảnh ghép lại được thành hình vuông có cạnh $\sqrt3$ không?

::: definition def:ara-equidecomposable (Tương đương cắt ghép)
Hai miền đa giác $P$ và $Q$ **tương đương cắt ghép** khi $P$ có thể cắt thành các miền tam giác $T_1, \dots, T_n$ và $Q$ có thể cắt thành các miền tam giác $T_1', \dots, T_n'$, mỗi tập không có các miền chồng lên nhau, sao cho $T_k \cong T_k'$ với mỗi $k$.
:::

Nói cách khác: ta cắt $P$ thành các mảnh, di chuyển mỗi mảnh bằng một phép dời hình, và ghép các mảnh lại không chồng lên nhau để được $Q$. Các mảnh có thể là đa giác, không nhất thiết là tam giác, vì mỗi mảnh đa giác có thể cắt tiếp thành các tam giác, theo cùng một cách trong $P$ và trong $Q$. Tiên đề 7 (b) và (c) cho ngay một chiều.

::: proposition prop:ara-equal-area (Các miền tương đương cắt ghép có diện tích bằng nhau)
Nếu $P$ và $Q$ tương đương cắt ghép thì $\operatorname{area}(P) = \operatorname{area}(Q)$.
:::

::: proof
Với các ký hiệu của định nghĩa, $\operatorname{area}(P) = \operatorname{area}(T_1) + \dots + \operatorname{area}(T_n)$ theo Tiên đề 7 (c), và cùng tổng đó với $T_k'$ cho $\operatorname{area}(Q)$. Các số hạng bằng nhau từng đôi một theo Tiên đề 7 (b).
:::

Điều bất ngờ nằm ở chiều đảo. Farkas Bolyai và Paul Gerwien đã chứng minh nó vào những năm 1830 [@ciesielska2018].

::: theorem thm:ara-bolyai (Bolyai và Gerwien)
Hai miền đa giác có cùng diện tích thì tương đương cắt ghép.
:::

Chứng minh có bốn bước. Ta chứng minh đầy đủ ba bước đầu và phác thảo bước cuối.

## Bước 1: từ một tam giác thành một hình chữ nhật

::: lemma lem:ara-triangle-rectangle (Từ một tam giác thành một hình chữ nhật)
Mọi tam giác đều tương đương cắt ghép với một hình chữ nhật có một cạnh là cạnh dài nhất của tam giác, và cạnh kia bằng một nửa chiều cao ứng với cạnh đó.
:::

::: proof
Cho $AB$ là cạnh dài nhất của tam giác $ABC$, và gọi $h$ là chiều cao ứng với cạnh đó. Các góc tại $A$ và $B$ là góc nhọn: nếu góc tại $A$ là góc vuông hoặc góc tù thì cạnh đối diện $BC$ sẽ dài hơn $AB$ theo @cor:iso-longest-side. Gọi $M$ và $N$ là trung điểm của $CA$ và $CB$. Theo định lý đường trung bình (@thm:pgm-midpoint), $MN \parallel AB$ và $MN = \tfrac12 AB$. Gọi $P$ là chân đường vuông góc kẻ từ $C$ đến đường thẳng $MN$ (@fig:ara-triangle-rectangle (a)).

Trước hết, $P$ nằm giữa $M$ và $N$. Góc $\angle CMN$ bằng góc nhọn $\angle A$, vì chúng là hai góc đồng vị tạo bởi hai đường thẳng song song $MN$ và $AB$ (@thm:pll-parallel-alternate), và tương tự $\angle CNM = \angle B$ là góc nhọn. Nếu $P = N$ thì góc $\angle CNM$ là góc vuông. Nếu $N$ nằm giữa $M$ và $P$ thì tam giác $CNP$ có một góc vuông tại $P$, nên góc $\angle CNP$ của nó là góc nhọn (@cor:pll-one-obtuse), và $\angle CNM$, kề bù với nó, là góc tù. Cả hai trường hợp đều mâu thuẫn với $\angle CNM = \angle B$, và các trường hợp ở phía $M$ cũng như vậy. Vậy đoạn $CP$ cắt tam giác $CMN$ thành hai tam giác vuông $CMP$ và $CNP$.

Bây giờ quay tam giác $CMP$ nửa vòng quanh $M$. Gọi $M'$ là điểm trên tia đối của tia $MP$ sao cho $MM' = MP$. Hai tam giác $CMP$ và $AMM'$ có $CM = AM$, $MP = MM'$, và hai góc đối đỉnh bằng nhau tại $M$, nên chúng bằng nhau theo trường hợp c.g.c (@def:cgr-axiom-sas), và $\angle AM'M = \angle CPM = 90^\circ$. Tương tự, điểm $N'$ trên tia đối của tia $NP$ sao cho $NN' = NP$ cho $\triangle CNP \cong \triangle BNN'$ với một góc vuông tại $N'$.

Các đoạn $AM'$ và $BN'$ đều vuông góc với đường thẳng $MN$, nên chúng song song, và $M'N'$ nằm trên đường thẳng $MN$, đường thẳng này song song với $AB$. Vậy $ABN'M'$ là một hình bình hành có các góc vuông tại $M'$ và $N'$, tức là một hình chữ nhật, và cạnh $M'N'$ của nó bằng $AB$. Cạnh còn lại của nó là $AM' = CP$. Đường thẳng $CP$ cũng vuông góc với $AB$ (@cor:pll-perp-to-parallel), nên nó cắt $AB$ tại chân $H$ của đường cao, và $CH = CP + PH$. Ở đây $PH = AM'$ theo @cor:pgm-parallel-segments, vì cả hai đều là đoạn vuông góc nằm giữa hai đường thẳng $MN$ và $AB$. Vậy $h = 2 CP$, và hình chữ nhật có các cạnh $AB$ và $\tfrac12 h$.

Tam giác $ABC$ gồm hình thang $ABNM$ và hai tam giác $CMP$ và $CNP$. Hình chữ nhật $ABN'M'$ gồm cùng hình thang đó và hai tam giác $AMM'$ và $BNN'$, lần lượt bằng $CMP$ và $CNP$. Vậy hai miền này tương đương cắt ghép.
:::

::: figure fig:ara-triangle-rectangle {fig=s16-ara-triangle-rectangle width=0.8}
(a) Tam giác $ABC$ được cắt theo đường trung bình $MN$ và đường vuông góc $CP$ thành ba mảnh. (b) Phép quay nửa vòng quanh $M$ và phép quay nửa vòng quanh $N$ di chuyển hai tam giác nhỏ, và các mảnh tạo thành hình chữ nhật $ABN'M'$.
:::

Bổ đề này cho một chứng minh thứ ba của @thm:ara-triangle: diện tích hình chữ nhật là $AB \cdot \tfrac12 h$, và diện tích tam giác cũng bằng như vậy theo @prop:ara-equal-area.

## Bước 2: từ một hình bình hành thành một hình chữ nhật

::: lemma lem:ara-shear (Các hình bình hành có cùng đáy)
Hai hình bình hành có cùng đáy và nằm giữa hai đường thẳng song song thì tương đương cắt ghép.
:::

::: proof
Cho $ABCD$ và $ABEF$ là hai hình bình hành, với $C$, $D$, $E$, $F$ nằm trên một đường thẳng $m$ song song với $AB$. Các cạnh $DC$ và $FE$ nằm trên $m$ đều có độ dài $AB$.

*Trường hợp 1: hai cạnh trên $DC$ và $FE$ có một điểm chung.* Đặt tên các hình bình hành sao cho $F$ nằm trên đoạn $DC$, như ở @fig:ara-shear (a). Khi đó hình bình hành $ABCD$ gồm tam giác $ADF$ và hình thang $ABCF$, và hình bình hành $ABEF$ gồm cùng hình thang đó và tam giác $BCE$. Hai tam giác $ADF$ và $BCE$ bằng nhau theo trường hợp c.c.c: $AD = BC$ và $AF = BE$ là các cạnh đối của hai hình bình hành, và $DF = DC - FC = FE - FC = CE$. Vậy hai hình bình hành tương đương cắt ghép. Nếu $F = C$ thì hình thang là tam giác $ABC$, và lập luận vẫn như vậy.

*Trường hợp 2: hai cạnh trên không gặp nhau.* Trượt cạnh trên $DC$ dọc theo $m$ về phía $FE$, mỗi bước một đoạn bằng $AB$. Ta được các đoạn $D_k C_k$ trên $m$, với $D_0 C_0 = DC$, mỗi đoạn có độ dài $AB$, và mỗi đoạn có chung một đầu mút với đoạn kế tiếp. Các hình bình hành $AB C_k D_k$ đều nằm giữa hai đường thẳng song song đó. Vì $FE$ cũng có độ dài $AB$ nên sau một số bước, cạnh trên $D_k C_k$ có một điểm chung với $FE$ (@fig:ara-shear (b)). Trường hợp 1 áp dụng được cho mỗi cặp hình kề nhau trong chuỗi này và cho hình cuối cùng của chuỗi với $ABEF$. Bước 4 dưới đây chỉ ra rằng quan hệ tương đương cắt ghép truyền được dọc theo một chuỗi, nên $ABCD$ và $ABEF$ tương đương cắt ghép.
:::

::: figure fig:ara-shear {fig=s16-ara-shear width=0.95}
(a) Khi hai cạnh trên chồng lên nhau, tam giác tô đậm $ADF$ được chuyển đến $BCE$. (b) Khi chúng không chồng lên nhau, một chuỗi các hình bình hành có cùng đáy, mỗi hình dịch thêm một bước bằng $AB$, nối hai hình với nhau.
:::

Một hình chữ nhật là một hình bình hành, nên mỗi hình bình hành tương đương cắt ghép với hình chữ nhật có cùng đáy và nằm giữa hai đường thẳng song song đó.

## Bước 3: một hình chữ nhật có một cạnh cho trước

::: lemma lem:ara-given-side (Một hình chữ nhật có một cạnh cho trước)
Cho $c > 0$. Mọi hình chữ nhật đều tương đương cắt ghép với một hình chữ nhật có một cạnh bằng $c$.
:::

::: proof
Cho hình chữ nhật có các cạnh $x$ và $y$. Nếu $y > c$, cắt nó thành hai nửa có các cạnh $x$ và $\tfrac12 y$, rồi đặt chúng cạnh nhau để được một hình chữ nhật có các cạnh $2x$ và $\tfrac12 y$ (@fig:ara-given-side (a)). Hai nửa là hai hình chữ nhật bằng nhau, nên đây là một lần cắt và một lần di chuyển. Lặp lại cho đến khi cạnh ngắn hơn $y$ không lớn hơn $c$.

Bây giờ cho $ABCD$ là hình chữ nhật có $AB = x$ và $BC = y \le c$. Đánh dấu điểm $F$ trên đường thẳng $DC$ sao cho $DF = \sqrt{c^2 - y^2}$. Theo định lý Pythagore, $AF^2 = AD^2 + DF^2 = c^2$, nên $AF = c$. Gọi $E$ là điểm của đường thẳng $DC$ sao cho $FE = DC$ theo hướng từ $D$ đến $C$. Khi đó $ABEF$ là một hình bình hành có cạnh $AF = c$, có cùng đáy $AB$ với hình chữ nhật và nằm giữa hai đường thẳng song song đó, nên hai hình này tương đương cắt ghép theo @lem:ara-shear (@fig:ara-given-side (b)). Bây giờ xem hình bình hành $ABEF$ với đáy $AF$, nằm giữa hai đường thẳng song song $AF$ và $BE$. Lại theo @lem:ara-shear, nó tương đương cắt ghép với hình chữ nhật có đáy $AF$ nằm giữa hai đường thẳng đó. Hình chữ nhật này có cạnh $c$ (@fig:ara-given-side (c)). Cùng với Bước 4, hình chữ nhật đầu tiên tương đương cắt ghép với hình chữ nhật cuối cùng.
:::

::: figure fig:ara-given-side {fig=s16-ara-given-side width=0.95}
(a) Một hình chữ nhật được cắt đôi và xếp lại, dài gấp đôi và cao bằng một nửa. (b) Hình chữ nhật $ABCD$ và hình bình hành $ABEF$ có cạnh $AF = c$. (c) Hình bình hành $ABEF$ được xem với đáy $AF$, và hình chữ nhật có cạnh $c$ trên đáy đó.
:::

## Bước 4: phần còn lại của chứng minh

::: lemma lem:ara-chain (Tương đương cắt ghép có tính bắc cầu)
Nếu $P$ tương đương cắt ghép với $Q$, và $Q$ tương đương cắt ghép với $R$, thì $P$ tương đương cắt ghép với $R$.
:::

::: proof
Ta phác thảo ý tưởng. Miền $Q$ mang hai cách cắt thành tam giác: một cách từ $P$ và một cách từ $R$. Vẽ cả hai cách cắt cùng lúc. Mỗi tam giác của cách cắt thứ nhất gặp mỗi tam giác của cách cắt thứ hai theo một đa giác lồi hoặc không gặp nhau, và các đa giác lồi nhỏ này cắt $Q$ thành các mảnh làm mịn cả hai cách cắt. Cắt mỗi đa giác nhỏ thành các tam giác. Mỗi tam giác nhỏ nằm trong một tam giác của cách cắt thứ nhất, là bản sao đã di chuyển của một tam giác của $P$. Vậy nó có một bản sao trong $P$, và tương tự có một bản sao trong $R$. Các bản sao này cắt $P$ và $R$ thành các tam giác bằng nhau tương ứng.
:::

::: proof
Bây giờ là chứng minh của @thm:ara-bolyai. Cho $P$ và $Q$ có cùng diện tích $S$. Cắt $P$ thành các tam giác. Theo Bước 1 và Bước 3, mỗi tam giác tương đương cắt ghép với một hình chữ nhật có cạnh 1, và cạnh kia của hình chữ nhật đó bằng diện tích của tam giác, theo @prop:ara-equal-area. Xếp chồng các hình chữ nhật này lên nhau: chúng tạo thành một hình chữ nhật có các cạnh 1 và $S$. Gộp các cách cắt của mọi tam giác lại và dùng @lem:ara-chain, ta thấy $P$ tương đương cắt ghép với hình chữ nhật có các cạnh 1 và $S$. Điều tương tự đúng với $Q$, với cùng hình chữ nhật đó. Dùng @lem:ara-chain thêm một lần nữa, đi từ $P$ đến hình chữ nhật rồi quay về $Q$, là xong chứng minh.
:::

Vậy câu trả lời cho câu hỏi ở phần mở đầu là có. Hình chữ L và hình vuông có cạnh $\sqrt3$ có cùng diện tích, nên có một cách cắt hình chữ L thành hữu hạn tam giác cho các mảnh ghép lại được thành hình vuông. Chứng minh còn cho ta biết cách tìm các mảnh, nhưng nó dùng rất nhiều mảnh. Những người làm câu đố đã tìm được các cách cắt với ít mảnh cho nhiều cặp hình.

::: remark rem:ara-hilbert-third (Bài toán thứ ba của Hilbert)
Điều tương tự có đúng trong không gian không? Hai khối có các mặt phẳng, có cùng thể tích: liệu có luôn cắt được khối này thành hữu hạn mảnh ghép lại được thành khối kia? Năm 1900, David Hilbert đặt câu hỏi này ở vị trí thứ ba trong danh sách 23 bài toán của ông cho thế kỷ mới [@hilbert1902b]. Ông dự đoán câu trả lời là không. Học trò của ông, Max Dehn, đã chứng minh điều đó ngay trong năm ấy [@oconnor2014d; @dehn1901]. Một hình lập phương và một tứ diện đều có cùng thể tích thì không tương đương cắt ghép. Dehn gắn cho mỗi khối một số thứ hai, xây dựng từ độ dài các cạnh và các góc giữa các mặt của nó, mà việc cắt và di chuyển không làm thay đổi. Số này bằng không với hình lập phương và khác không với tứ diện. Vậy trong không gian, thể tích không thể xây dựng chỉ bằng cắt và di chuyển, và thể tích của hình chóp cần một giới hạn hoặc một tiên đề bổ sung.
:::

::: check chk:ara-bolyai
1. Một hình chữ nhật có các cạnh 8 cm và 2 cm được cắt thành hai nửa ghép lại thành một hình vuông. Cắt theo cách nào, và cạnh của hình vuông bằng bao nhiêu?
2. Trong @lem:ara-triangle-rectangle, tam giác có cạnh dài nhất 10 cm và chiều cao ứng với cạnh đó là 6 cm. Các cạnh của hình chữ nhật bằng bao nhiêu?
3. Vì sao một hình vuông có cạnh 2 cm không tương đương cắt ghép với một tam giác có diện tích 5 cm²?
:::

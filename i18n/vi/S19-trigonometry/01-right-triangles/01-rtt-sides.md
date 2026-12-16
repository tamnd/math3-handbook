---
title: "Các cạnh của tam giác vuông, nhìn từ một góc"
source: content/S19-trigonometry/01-right-triangles/01-rtt-sides.md
source_hash: "21c5e29c"
translator: agent
reviewed_by: ""
---

Một cây gậy cao 1,5 m dựng thẳng đứng trên mặt đất phẳng, và bóng của nó dài 2 m. Cùng lúc đó, một cái cây gần đó có bóng dài 12 m. Cái cây cao bao nhiêu? Các tia nắng mặt trời song song với nhau, nên cây gậy và cái cây nhìn mặt trời dưới cùng một góc. Trong mục này, ta chứng minh rằng hai tam giác vuông có một góc nhọn bằng nhau thì có cùng các tỉ số giữa các cạnh, và ta dùng điều này để trả lời những câu hỏi như vậy.

## Cạnh đối và cạnh kề

Trong một tam giác vuông, cạnh dài nhất nằm đối diện với góc vuông. Đó là [[hypotenuse|cạnh huyền]]. Hai cạnh còn lại là các cạnh góc vuông. Khi ta nhìn từ một trong hai góc nhọn, hai cạnh góc vuông đóng những vai trò khác nhau.

::: definition def:rtt-sides (Cạnh đối và cạnh kề)
Cho $ABC$ là một tam giác vuông tại $C$. Với góc nhọn $A$, cạnh góc vuông $BC$ không chạm vào $A$ là **cạnh đối** của $A$. Cạnh góc vuông $AC$, là một cạnh của góc $A$, là **cạnh kề** của $A$.
:::

Ta dùng các chữ cái quen thuộc: $a = BC$, $b = CA$ và $c = AB$, nên mỗi cạnh mang chữ cái thường của đỉnh đối diện với nó. Khi đó, với góc $A$, cạnh đối là $a$, cạnh kề là $b$ và cạnh huyền là $c$. Với góc $B$, hai cạnh góc vuông đổi vai trò cho nhau: cạnh đối là $b$ và cạnh kề là $a$. @fig:rtt-sides cho thấy cả hai cách nhìn.

::: figure fig:rtt-sides {fig=s19-rtt-sides width=1}
(a) Nhìn từ góc $A$, cạnh góc vuông $a$ là cạnh đối và cạnh góc vuông $b$ là cạnh kề. (b) Nhìn từ góc $B$, cạnh góc vuông $b$ là cạnh đối và cạnh góc vuông $a$ là cạnh kề. Cạnh huyền $c$ giữ nguyên trong cả hai cách nhìn.
:::

::: pitfall pit:rtt-which-angle (Gọi tên các cạnh theo góc)
“Đối” và “kề” không có nghĩa gì cho tới khi bạn nói rõ mình nhìn từ góc nào. Cạnh đối của $A$ là cạnh kề của $B$. Trước khi viết một tỉ số, hãy đánh dấu góc trên hình, rồi đánh dấu cạnh đối và cạnh kề của nó. Chỉ có cạnh huyền giữ tên của nó với cả hai góc.
:::

## Các tỉ số chỉ phụ thuộc vào góc

Vẽ hai tam giác vuông có một góc nhọn bằng $35^\circ$, một tam giác nhỏ và một tam giác lớn. Chúng không có các cạnh giống nhau, nhưng chúng có cùng hình dạng. Định lý sau nói rằng các tỉ số giữa các cạnh của chúng bằng nhau.

::: theorem thm:rtt-ratios (Các tỉ số chỉ phụ thuộc vào góc)
Cho $ABC$ và $A'B'C'$ là các tam giác vuông tại $C$ và $C'$, và $\angle A = \angle A'$. Khi đó
$$ \frac{BC}{AB} = \frac{B'C'}{A'B'}, \qquad \frac{AC}{AB} = \frac{A'C'}{A'B'}, \qquad \frac{BC}{AC} = \frac{B'C'}{A'C'} . $$
:::

::: proof
Hai tam giác có $\angle A = \angle A'$ và $\angle C = \angle C' = 90^\circ$. Theo trường hợp g.g (@thm:smr-aa), $\triangle ABC \sim \triangle A'B'C'$, với $A \to A'$, $B \to B'$ và $C \to C'$. Theo @def:smr-similar, có một số $k > 0$ sao cho
$$ A'B' = k \cdot AB, \qquad B'C' = k \cdot BC, \qquad C'A' = k \cdot CA . $$
Do đó $\frac{B'C'}{A'B'} = \frac{k \cdot BC}{k \cdot AB} = \frac{BC}{AB}$. Hệ số $k$ triệt tiêu theo cùng cách đó trong hai tỉ số còn lại.
:::

Nói bằng lời: tỉ số giữa cạnh đối và cạnh huyền là như nhau trong mọi tam giác vuông có góc $A$. Điều tương tự đúng với cạnh kề chia cho cạnh huyền, và với cạnh đối chia cho cạnh kề. Các tỉ số này thuộc về góc, không thuộc về tam giác.

::: example ex:rtt-measure (Đo các tỉ số của góc $35^\circ$)
Vẽ một tia từ một điểm $A$, và một tia thứ hai từ $A$ tạo với tia thứ nhất một góc $35^\circ$. Tại các khoảng cách 2 cm, 4 cm và 6 cm từ $A$ trên tia thứ nhất, kẻ các đường vuông góc lên tới tia thứ hai, như trong @fig:rtt-similar. Một hình vẽ cẩn thận cho các chiều cao 1,4 cm; 2,8 cm và 4,2 cm. Trong mỗi tam giác vuông trong ba tam giác đó,
$$ \frac{\text{cạnh đối}}{\text{cạnh kề}} = \frac{1.4}{2} = \frac{2.8}{4} = \frac{4.2}{6} = 0.70 . $$
Theo @thm:rtt-ratios, đẳng thức này không phải là một sự trùng hợp may mắn của hình vẽ. Mọi tam giác vuông có góc $35^\circ$ đều có tỉ số này, khoảng 0,70.
:::

::: figure fig:rtt-similar {fig=s19-rtt-similar width=0.9}
Ba tam giác vuông có góc $35^\circ$ tại $A$. Các cạnh kề là 2, 4 và 6, và các cạnh đối khoảng 1,4; 2,8 và 4,2. Mỗi cạnh đối bằng khoảng 0,70 lần cạnh kề của nó.
:::

Một hình vẽ cho một tỉ số chính xác tới một hoặc hai chữ số. Ở mục sau, máy tính cầm tay cho nó với nhiều chữ số, nhưng ý tưởng vẫn như vậy.

## Chiều cao từ bóng nắng

Các tia nắng mặt trời song song với nhau. Vì vậy, tại một thời điểm, mặt trời tạo với mặt đất cùng một góc ở mọi nơi gần ta: các góc đó là các góc đồng vị tạo bởi các tia song song. Một cây gậy thẳng đứng và bóng của nó tạo thành một tam giác vuông có góc này, và một cái cây cùng bóng của nó cũng vậy.

::: example ex:rtt-shadow (Chiều cao của một cái cây)
Ta trả lời câu hỏi ở đầu mục. Trong @fig:rtt-shadow, cây gậy và bóng của nó tạo thành một tam giác vuông có góc $\alpha$ của mặt trời ở đầu mút của bóng. Cái cây và bóng của nó tạo thành một tam giác vuông khác có cùng góc $\alpha$. Với góc $\alpha$, chiều cao là cạnh đối và bóng là cạnh kề. Theo @thm:rtt-ratios,
$$ \frac{h}{12} = \frac{1.5}{2} = 0.75, \qquad \text{nên} \qquad h = 0.75 \cdot 12 = 9 . $$
Cái cây cao 9 m. Ta không cần biết góc $\alpha$. Ta chỉ cần biết rằng nó như nhau trong cả hai tam giác.
:::

::: figure fig:rtt-shadow {fig=s19-rtt-shadow width=1}
Một cây gậy cao 1,5 m có bóng dài 2 m. Cùng lúc đó, một cái cây có bóng dài 12 m. Các tia nắng song song của mặt trời tạo với mặt đất cùng một góc $\alpha$ trong cả hai tam giác vuông.
:::

Người ta kể rằng Thales xứ Miletus đã đo chiều cao của một kim tự tháp theo cách này, hơn 2500 năm trước. Phần ghi chú ở cuối chương kể lại câu chuyện đó.

::: check chk:rtt-sides
1. Tam giác $PQR$ vuông tại $Q$. Hãy gọi tên cạnh huyền của nó, cạnh đối của góc $P$, và cạnh kề của góc $R$.
2. Một cây cột cao 2 m có bóng dài 3 m. Cùng lúc đó, một tòa nhà có bóng dài 27 m. Tòa nhà cao bao nhiêu?
3. Hai tam giác vuông có một góc nhọn $A$ bằng nhau. Trong tam giác thứ nhất, cạnh đối của $A$ bằng 3 và cạnh huyền bằng 4. Trong tam giác thứ hai, cạnh huyền bằng 10. Tìm cạnh đối của $A$ trong tam giác thứ hai.
:::

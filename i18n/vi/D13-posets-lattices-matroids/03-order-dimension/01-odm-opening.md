---
title: "Hai cách xếp hạng"
source: content/D13-posets-lattices-matroids/03-order-dimension/01-odm-opening.md
source_hash: "dccf1879"
translator: agent
reviewed_by: ""
---

Một gia đình tìm thuê một căn hộ. Có mười căn được rao, từ A đến J, mỗi căn có một giá thuê hằng tháng tính bằng euro và một diện tích sàn tính bằng mét vuông:

| Căn hộ | A | B | C | D | E | F | G | H | I | J |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Giá thuê | 410 | 450 | 520 | 560 | 610 | 680 | 720 | 790 | 850 | 930 |
| Diện tích | 37 | 28 | 52 | 33 | 46 | 70 | 41 | 63 | 76 | 58 |

Gia đình muốn giá thuê thấp và diện tích lớn. Ta nói một căn hộ *tốt hơn* một căn hộ khác khi nó có giá thuê thấp hơn và diện tích lớn hơn. Chẳng hạn, C tốt hơn D, vì $520 < 560$ và $52 > 33$. Nhưng A và C không so sánh được: A rẻ hơn, còn C rộng hơn. Quan hệ “tốt hơn” là một thứ tự bộ phận ngặt trên mười căn hộ, và @fig:odm-flats vẽ quan hệ này.

Tập sắp thứ tự này đến từ hai cách xếp hạng. Xếp các căn hộ theo giá thuê, từ đắt nhất đến rẻ nhất, và theo diện tích, từ nhỏ nhất đến lớn nhất:
$$ J \, I \, H \, G \, F \, E \, D \, C \, B \, A \qquad \text{và} \qquad B \, D \, A \, G \, E \, C \, J \, H \, F \, I . $$
Một căn hộ $y$ tốt hơn một căn hộ $x$ khi và chỉ khi $y$ đứng sau $x$ trong cả hai cách xếp hạng. Mỗi cách xếp hạng là một mở rộng tuyến tính của tập sắp thứ tự, và tập sắp thứ tự là giao của hai cách xếp hạng đó.

Những tập sắp thứ tự nào đến từ hai cách xếp hạng theo cách này? Hãy thử tập sắp thứ tự sáu phần tử sau đây. Nó có ba cặp $a_1, b_1$ và $a_2, b_2$ và $a_3, b_3$, với $a_i < b_j$ khi và chỉ khi $i \ne j$. Như vậy mỗi $a_i$ nằm dưới hai phần tử $b_j$ của hai cặp kia, và không nằm dưới phần tử nào khác. Với mỗi $i$, hai cách xếp hạng phải đặt $b_i$ trước $a_i$ trong ít nhất một cách. Bạn sẽ thấy rằng hai cách xếp hạng không làm được điều này, và @sec:odm-standard chứng minh điều đó. Ba cách xếp hạng là đủ.

Số nhỏ nhất các cách xếp hạng cho ra một tập sắp thứ tự là số chiều của nó. @sec:odm-realizers định nghĩa số chiều, và @sec:odm-standard tính số chiều cho tập sắp thứ tự ở trên và cho các tập sắp thứ tự lớn hơn cùng loại với nó. @sec:odm-critical đưa câu hỏi về một vài cặp phần tử. @sec:odm-width và @sec:odm-hiraguchi chặn số chiều bằng độ rộng và bằng số phần tử. @sec:odm-two mô tả các tập sắp thứ tự có số chiều $2$, và @sec:odm-interval nghiên cứu các tập sắp thứ tự gồm các đoạn của đường thẳng.

Mọi tập sắp thứ tự trong chương này đều hữu hạn. Ta viết $n$ cho số phần tử của tập sắp thứ tự $P$, và viết $x \parallel y$ khi $x$ và $y$ là hai phần tử khác nhau không so sánh được.

::: check chk:odm-opening

1. Những căn hộ nào tốt hơn G?
2. Tìm ba căn hộ sao cho không căn nào trong ba căn đó tốt hơn một căn khác.
3. Một căn hộ mới K có giá thuê $600$ và diện tích $60$. K tốt hơn những căn hộ nào, và những căn hộ nào tốt hơn K?
:::

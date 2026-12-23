---
title: Liên thuộc
source: content/G2-classical-geometry/01-hilbert-axioms/02-hax-incidence.md
source_hash: "e313cd1e"
translator: agent
reviewed_by: ""
---

Hilbert không nói điểm và đường thẳng là gì. Ông lấy “điểm”, “đường thẳng” và “nằm trên” làm các khái niệm không định nghĩa, và các tiên đề là những sự kiện duy nhất về chúng mà một chứng minh được phép dùng. Ta theo dạng hiện đại thông thường, trong đó một đường thẳng là một [[set|tập]] các điểm và “nằm trên” nghĩa là “là một phần tử của” [@hartshorne2000, Chapter 2]. Các điểm thẳng hàng khi có một đường thẳng chứa tất cả chúng.

::: definition def:hax-incidence-geometry (Hình học liên thuộc)
Một **hình học liên thuộc** là một tập mà các phần tử của nó được gọi là điểm, cùng một họ các tập con được gọi là đường thẳng, sao cho:

- I1: với mỗi hai điểm phân biệt $A$ và $B$, có đúng một đường thẳng chứa cả hai;
- I2: mỗi đường thẳng chứa ít nhất hai điểm;
- I3: có ba điểm không thẳng hàng.
:::

::: lean def:hax-incidence-geometry
:::

Khi $A \ne B$, ta gọi đường thẳng đi qua $A$ và $B$ là đường thẳng $AB$. Theo I1, hai đường thẳng phân biệt có nhiều nhất một điểm chung (@exr:hax-two-lines). Hai đường thẳng song song, $\ell \parallel m$, khi chúng không có điểm chung.

## Các mô hình

Các tiên đề là những phát biểu về các khái niệm không định nghĩa. Khi ta cho các khái niệm đó một nghĩa, mỗi tiên đề trở thành một phát biểu đúng hoặc sai.

::: definition def:hax-model (Mô hình)
Một **mô hình của một hệ tiên đề** là một cách chọn nghĩa cho mỗi khái niệm không định nghĩa sao cho mỗi tiên đề trở thành một phát biểu đúng.
:::

::: lean def:hax-model
:::

Mặt phẳng $\mathbb{R}^2$ với các đường thẳng thông thường của nó là một mô hình của I1 đến I3, và @sec:hax-cartesian chứng minh rằng nó là một mô hình của mọi tiên đề của Hilbert. Các mô hình nhỏ của @fig:hax-models và @fig:hax-fano hữu ích hơn cho các câu hỏi đầu tiên của ta.

::: example ex:hax-small-models (Ba mô hình nhỏ)
Mỗi cấu trúc dưới đây là một hình học liên thuộc. Việc kiểm tra I1 là xem xét từng cặp điểm, còn I2 và I3 là rõ ràng.

- Mô hình ba điểm: các điểm $A$, $B$, $C$, và ba đường thẳng $\{ A, B \}$, $\{ B, C \}$, $\{ A, C \}$.
- Mô hình bốn điểm: các điểm $A$, $B$, $C$, $D$, và sáu đường thẳng, mỗi đường gồm hai điểm.
- [Mặt phẳng Fano]{.idx}: các điểm $0, 1, \dots, 6$, và bảy đường thẳng $\{ 0, 1, 4 \}$, $\{ 0, 2, 5 \}$, $\{ 0, 3, 6 \}$, $\{ 1, 2, 6 \}$, $\{ 2, 3, 4 \}$, $\{ 1, 3, 5 \}$, $\{ 4, 5, 6 \}$.
:::

::: figure fig:hax-models {fig=g2-hax-models width=1}
(a) Mô hình ba điểm, với ba đường thẳng. (b) Mô hình bốn điểm, với sáu đường thẳng. Các đoạn thẳng trong hình chỉ cho thấy những điểm nào tạo thành một đường thẳng; một đường thẳng của một mô hình không có điểm nào khác.
:::

::: figure fig:hax-fano {fig=g2-hax-fano width=0.45}
Mặt phẳng Fano. Bảy đường thẳng của nó là ba cạnh, ba đường trung tuyến và đường tròn nội tiếp. Mỗi đường thẳng có ba điểm, và mỗi điểm nằm trên ba đường thẳng.
:::

## Đường song song trong các mô hình

Ba mô hình cho ba câu trả lời cho câu hỏi về đường song song. Trong mô hình ba điểm, lấy đường thẳng $\{ A, B \}$ và điểm $C$. Các đường thẳng đi qua $C$ là $\{ A, C \}$ và $\{ B, C \}$, và cả hai đều gặp $\{ A, B \}$. Vậy không có đường song song nào. Trong mô hình bốn điểm, các đường thẳng đi qua $C$ là $\{ A, C \}$, $\{ B, C \}$ và $\{ C, D \}$, và chỉ $\{ C, D \}$ không gặp $\{ A, B \}$. Mỗi đường thẳng và mỗi điểm nằm ngoài nó đều hành xử theo cùng cách, nên mô hình bốn điểm thỏa mãn tiên đề Playfair với đúng một đường song song. Trong mô hình có năm điểm và cả mười đường thẳng hai điểm, đường thẳng $\{ A, B \}$ có hai đường song song $\{ C, D \}$ và $\{ C, E \}$ đi qua $C$.

::: proposition prop:hax-fano-no-parallels (Mặt phẳng Fano không có đường song song)
Trong mặt phẳng Fano, hai đường thẳng bất kỳ đều gặp nhau.
:::

::: proof
Danh sách cho thấy mỗi điểm nằm trên đúng ba đường thẳng. Cho $\ell$ là một đường thẳng và $P$ là một điểm không nằm trên $\ell$. Với mỗi điểm $Q$ trong ba điểm của $\ell$, I1 cho đường thẳng $PQ$ đi qua $P$ và $Q$. Ba đường thẳng này phân biệt: nếu một đường thẳng chứa $P$ và hai điểm của $\ell$, thì theo I1 nó là $\ell$, mà $P$ không nằm trên $\ell$. Vậy cả ba đường thẳng đi qua $P$ đều gặp $\ell$, và không đường thẳng nào đi qua $P$ song song với $\ell$. Hai đường thẳng phân biệt $\ell$ và $m$ luôn cho một cặp như vậy, với $P$ là một điểm của $m$ không nằm trên $\ell$, nên $m$ gặp $\ell$.
:::

::: lean prop:hax-fano-no-parallels
:::

## Tính phi mâu thuẫn và tính độc lập

Một mô hình trả lời hai câu hỏi về một hệ tiên đề. Câu hỏi thứ nhất là tính phi mâu thuẫn. Nếu trong các hệ quả của các tiên đề có một mâu thuẫn, thì mâu thuẫn đó sẽ đúng trong mỗi mô hình, điều này không thể xảy ra. Vậy một hệ tiên đề có một mô hình thì phi mâu thuẫn, miễn là phần toán học mà trong đó ta dựng mô hình là phi mâu thuẫn. Mô hình ba điểm là một tập hữu hạn, nên các tiên đề liên thuộc phi mâu thuẫn nếu số học của các tập hữu hạn phi mâu thuẫn.

Câu hỏi thứ hai là tính độc lập. Một phát biểu $S$ độc lập với một hệ tiên đề khi cả $S$ lẫn phủ định của nó đều không suy ra từ các tiên đề. Để chứng minh điều này, ta đưa ra một mô hình của các tiên đề trong đó $S$ đúng và một mô hình trong đó nó sai.

::: proposition prop:hax-parallels-independent (Đường song song và các tiên đề liên thuộc)
Mỗi phát biểu trong ba phát biểu sau độc lập với I1, I2 và I3. (a) Không có đường song song. (b) Qua một điểm nằm ngoài một đường thẳng có đúng một đường song song. (c) Qua một điểm nào đó nằm ngoài một đường thẳng nào đó có ít nhất hai đường song song.
:::

::: proof
Mỗi phát biểu đúng trong một số mô hình ở trên và sai trong các mô hình khác. Phát biểu (a) đúng trong mô hình ba điểm và mặt phẳng Fano, (b) đúng trong mô hình bốn điểm, và (c) đúng trong mô hình năm điểm.
:::

::: lean prop:hax-parallels-independent
:::

Vậy các tiên đề liên thuộc để ngỏ câu hỏi về đường song song. Mặt phẳng của Euclid, mặt cầu của Chương 7 với các điểm xuyên tâm đối được đồng nhất, và đĩa của Chương 11 đều thỏa mãn I1 đến I3, với một, không và nhiều đường song song.

Hai mô hình đẳng cấu khi chúng chỉ khác nhau ở tên của các điểm. Một đẳng cấu giữa các hình học liên thuộc là một song ánh giữa các tập điểm của chúng biến mỗi đường thẳng thành một đường thẳng, và ánh xạ ngược của nó cũng làm như vậy. Mỗi hình học liên thuộc có ba điểm đều đẳng cấu với mô hình ba điểm, và @exr:hax-seven-points đếm các điểm và các đường thẳng của mỗi hình học trông giống mặt phẳng Fano.

::: check chk:hax-incidence
1. Cho các điểm là $1, 2, 3, 4$ và các đường thẳng $\{ 1, 2, 3 \}$, $\{ 1, 4 \}$, $\{ 2, 4 \}$, $\{ 3, 4 \}$. Đây có phải là một hình học liên thuộc không? Nó có các đường thẳng song song không?
2. Trong mô hình bốn điểm, đường thẳng nào đi qua $B$ song song với $\{ A, D \}$?
3. Cho các điểm là các điểm của một mặt cầu và các đường thẳng là các đường tròn lớn của nó. Tiên đề liên thuộc nào không đúng?
:::

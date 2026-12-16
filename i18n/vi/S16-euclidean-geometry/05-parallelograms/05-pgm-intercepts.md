---
title: Các đoạn chắn bằng nhau và hình bình hành trung điểm
source: content/S16-euclidean-geometry/05-parallelograms/05-pgm-intercepts.md
source_hash: "adf19d37"
translator: agent
reviewed_by: ""
---

Một tờ giấy kẻ dòng có các đường thẳng song song cách đều nhau. Đặt nghiêng một cái thước cắt ngang các dòng kẻ, và các dòng kẻ chia mép thước thành những đoạn bằng nhau. Nghiêng thước nhiều hơn, các đoạn dài ra, nhưng chúng vẫn bằng nhau. Những đoạn mà các đường thẳng chắn trên một cát tuyến được gọi là các đoạn chắn. Mục này chứng minh rằng các đoạn chắn bằng nhau trên một cát tuyến cho các đoạn chắn bằng nhau trên mọi cát tuyến.

::: theorem thm:pgm-equal-intercepts (Các đoạn chắn bằng nhau)
Cho $\ell_1$, $\ell_2$ và $\ell_3$ là ba đường thẳng song song. Cho một cát tuyến $t$ cắt chúng tại $A_1$, $A_2$ và $A_3$, với $A_1 A_2 = A_2 A_3$, và một cát tuyến khác $s$ cắt chúng tại $B_1$, $B_2$ và $B_3$. Khi đó $B_1 B_2 = B_2 B_3$.
:::

@fig:pgm-intercepts cho thấy các đường thẳng và đoạn thẳng phụ mà chứng minh dùng đến.

::: figure fig:pgm-intercepts {fig=s16-pgm-intercepts width=0.6}
Ba đường thẳng song song chắn trên $t$ những đoạn bằng nhau, nên chúng chắn trên $s$ những đoạn bằng nhau. Đoạn thẳng $A_1 B_3$ cắt $\ell_2$ tại trung điểm $X$ của nó.
:::

::: proof
Nếu $B_3 = A_3$ thì $A_2$ là trung điểm của cạnh $A_1 A_3$ của tam giác $A_1 B_1 A_3$, và $\ell_2$ là đường thẳng qua $A_2$ song song với $A_1 B_1$. Theo @thm:pgm-midpoint-converse, $\ell_2$ cắt $B_1 B_3$ tại trung điểm của nó, đó là $B_2$. Trường hợp $B_1 = A_1$ tương tự. Nếu $s$ song song với $t$ thì các tứ giác $A_1 A_2 B_2 B_1$ và $A_2 A_3 B_3 B_2$ là hình bình hành, và @thm:pgm-properties cho $B_1 B_2 = A_1 A_2 = A_2 A_3 = B_2 B_3$.

Trong các trường hợp còn lại, nối $A_1$ với $B_3$. Trước hết, đoạn thẳng $A_1 B_3$ cắt $\ell_2$. Thật vậy, $A_1$ và $A_3$ nằm ở hai phía khác nhau của $\ell_2$, vì $A_2$ nằm giữa chúng. Và $A_3$ và $B_3$ nằm cùng phía đối với $\ell_2$, vì đoạn thẳng $A_3 B_3$ nằm trên $\ell_3$, đường thẳng không cắt $\ell_2$. Vậy $A_1$ và $B_3$ nằm ở hai phía khác nhau của $\ell_2$, và theo Tiên đề 3 (b), đoạn thẳng $A_1 B_3$ cắt $\ell_2$ tại một điểm $X$.

Trong tam giác $A_1 A_3 B_3$, điểm $A_2$ là trung điểm của $A_1 A_3$, và $\ell_2$ là đường thẳng qua $A_2$ song song với $A_3 B_3$. Theo @thm:pgm-midpoint-converse, $\ell_2$ cắt $A_1 B_3$ tại trung điểm của nó, nên $X$ là trung điểm của $A_1 B_3$. Bây giờ trong tam giác $B_3 B_1 A_1$, điểm $X$ là trung điểm của $B_3 A_1$, và $\ell_2$ là đường thẳng qua $X$ song song với $A_1 B_1$. Lại theo @thm:pgm-midpoint-converse, $\ell_2$ cắt $B_3 B_1$ tại trung điểm của nó. Điểm này nằm trên $\ell_2$ và trên $s$, nên nó là $B_2$. Vậy $B_1 B_2 = B_2 B_3$.
:::

Định lý mở rộng được cho số đường thẳng song song bất kỳ. Nếu các đường thẳng $\ell_1, \ell_2, \dots, \ell_n$ song song và chắn trên một cát tuyến những đoạn bằng nhau $A_1 A_2 = A_2 A_3 = \dots = A_{n-1} A_n$, hãy áp dụng định lý cho từng ba đường thẳng liên tiếp. Mỗi đoạn trên cát tuyến kia bằng đoạn kề nó, nên mọi đoạn đều bằng nhau. Chương 6 dùng dạng này để chứng minh rằng các đường thẳng song song chia các cát tuyến theo cùng một tỉ số.

::: example ex:pgm-divide
Ta chia một đoạn thẳng $AB$ thành ba phần bằng nhau bằng thước thẳng và compa. Xem @fig:pgm-divide.

1. Vẽ một tia bất kỳ từ $A$ không nằm trên đường thẳng $AB$.
2. Dùng compa, đánh dấu các điểm $P_1$, $P_2$ và $P_3$ trên tia với $AP_1 = P_1 P_2 = P_2 P_3$.
3. Nối $P_3$ với $B$.
4. Qua $P_1$ và $P_2$, vẽ các đường thẳng song song với $P_3 B$. Để vẽ một đường song song, hãy chép góc tại $P_3$ sang $P_2$ và sang $P_1$, như trong S12, Chương 1. Các góc đồng vị bằng nhau cho các đường thẳng song song theo @cor:pll-corresponding-parallel.
5. Hai đường thẳng đó cắt $AB$ tại $Q_1$ và $Q_2$. Khi đó $AQ_1 = Q_1 Q_2 = Q_2 B$.

Lý do: vẽ thêm đường thẳng qua $A$ song song với $P_3 B$. Bốn đường thẳng song song chắn trên tia những đoạn bằng nhau, nên theo @thm:pgm-equal-intercepts chúng chắn trên $AB$ những đoạn bằng nhau. Cùng phương pháp này chia một đoạn thẳng thành số phần bằng nhau bất kỳ.
:::

::: figure fig:pgm-divide {fig=s16-pgm-divide width=0.57}
Chia $AB$ thành ba phần bằng nhau. Các đường thẳng qua $P_1$ và $P_2$ song song với $P_3 B$.
:::

## Hình bình hành trung điểm

Bây giờ ta có thể trả lời câu hỏi của @fig:pgm-opening. Pierre Varignon đưa ra định lý này trong một cuốn sách được in năm 1731, sau khi ông mất [@oconnor2007v].

::: theorem thm:pgm-varignon (Định lý Varignon)
Cho $ABCD$ là một tứ giác lồi, và $P$, $Q$, $R$ và $S$ là trung điểm của các cạnh $AB$, $BC$, $CD$ và $DA$. Khi đó $PQRS$ là một hình bình hành. Các cạnh của nó song song với hai đường chéo của $ABCD$ và bằng một nửa chúng: $PQ = SR = \tfrac{1}{2} AC$ và $QR = PS = \tfrac{1}{2} BD$.
:::

@fig:pgm-varignon cho thấy ý tưởng của chứng minh: cắt $ABCD$ dọc theo một đường chéo.

::: figure fig:pgm-varignon {fig=s16-pgm-varignon width=0.53}
Chứng minh định lý Varignon. Đường chéo $AC$ chia $ABCD$ thành hai tam giác $ABC$ và $ACD$. Các đường trung bình $PQ$ và $SR$ của hai tam giác đều song song với $AC$.
:::

::: proof
Trong tam giác $ABC$, $PQ$ là một đường trung bình, nên $PQ \parallel AC$ và $PQ = \tfrac{1}{2} AC$ theo @thm:pgm-midpoint. Trong tam giác $ADC$, $SR$ là một đường trung bình, nên $SR \parallel AC$ và $SR = \tfrac{1}{2} AC$. Tương tự, đường chéo $BD$ cho $QR \parallel BD$, $PS \parallel BD$ và $QR = PS = \tfrac{1}{2} BD$.

Hai đường thẳng $PQ$ và $SR$ là hai đường thẳng khác nhau. Thật vậy, theo @lem:pgm-diagonals, $B$ và $D$ nằm ở hai phía khác nhau của đường thẳng $AC$. Điểm $P$ nằm trên tia $AB$, nên nó nằm cùng phía với $B$, theo @lem:prf-ray-one-side, và $S$ nằm cùng phía với $D$. Đường thẳng $PQ$ không cắt đường thẳng $AC$, nên mọi điểm của nó nằm cùng phía với $P$, và đường thẳng $SR$ nằm cùng phía với $S$. Vậy hai đường thẳng không có điểm chung. Cả hai đều song song với $AC$, nên theo @cor:pll-transitive chúng song song với nhau. Tương tự, $QR \parallel PS$. Vậy $PQRS$ là một hình bình hành.
:::

Định lý cũng đúng với một tứ giác có một chỗ lõm, như trong @fig:pgm-opening (b). Ở đó một trong hai đường chéo nằm bên ngoài, và trong chứng minh ta phải chọn dùng đường chéo nào để xét các phía của đường thẳng; @exr:pgm-varignon-dent yêu cầu trình bày chi tiết. Hình bình hành $PQRS$ cũng có chu vi đơn giản: $PQ + QR + RS + SP = AC + BD$, tổng hai đường chéo của $ABCD$.

::: remark rem:pgm-varignon-family
Theo định lý, hình dạng của $PQRS$ chỉ phụ thuộc vào hai đường chéo của $ABCD$. Vậy $PQRS$ là hình thoi khi $AC = BD$, và là hình chữ nhật khi $AC \perp BD$, theo các kết quả của @sec:pgm-special. Chẳng hạn, trung điểm các cạnh của một hình chữ nhật tạo thành một hình thoi, và trung điểm các cạnh của một hình cánh diều tạo thành một hình chữ nhật.
:::

::: check chk:pgm-intercepts
1. Bốn đường thẳng song song chia một cát tuyến thành ba đoạn, mỗi đoạn dài 2 cm. Chúng cắt một cát tuyến thứ hai tại $B_1$, $B_2$, $B_3$ và $B_4$, với $B_1 B_4 = 12$ cm. Hãy tính $B_1 B_2$.
2. Hai đường chéo của một tứ giác lồi dài 10 và 16. Hãy tính chu vi hình bình hành trung điểm của nó.
3. Nối trung điểm các cạnh của một hình vuông. Chúng tạo thành hình gì?
:::

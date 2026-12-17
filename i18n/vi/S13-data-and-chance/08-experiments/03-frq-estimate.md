---
title: Ước lượng xác suất từ dữ liệu
source: content/S13-data-and-chance/08-experiments/03-frq-estimate.md
source_hash: "9ba9abd7"
translator: agent
reviewed_by: ""
---

Với một con xúc xắc, ta có thể tìm xác suất ra mặt 6 trước khi gieo. Với chiếc đinh ghim của Mai thì không: chiếc đinh ghim không có tính đối xứng, và hai kết quả của nó không đồng khả năng. Luật số lớn của @sec:frq-settle cho một cách khác. Hãy thả chiếc đinh ghim nhiều lần, và dùng tần số tương đối.

## Xác suất thực nghiệm

::: definition def:frq-experimental (Xác suất thực nghiệm) {lean="none: the school name for a relative frequency of many trials used as an estimate of a probability"}
Tần số tương đối của một biến cố trong một số lớn lần thử, được dùng để ước lượng xác suất của biến cố đó, là **xác suất thực nghiệm** của biến cố.
:::

Từ 100 lần thả của Mai ở @fig:frq-opening, xác suất thực nghiệm của mũi chĩa lên là $\tfrac{62}{100} = 0.62$. Đó là một ước lượng, và nhiều lần thử hơn cho một ước lượng tốt hơn. Xác suất của Chương 7, mà ta đếm từ các kết quả đồng khả năng, đôi khi được gọi là xác suất lý thuyết, để phân biệt hai loại.

Cả lớp có thể cùng giúp. Năm nhóm, mỗi nhóm thả cùng một loại đinh ghim 20 lần. @fig:frq-pins cho thấy các tần số tương đối của mũi chĩa lên của các nhóm.

::: figure fig:frq-pins {fig=s13-frq-pins width=0.85}
Năm nhóm, mỗi nhóm thả một chiếc đinh ghim 20 lần. Các tần số tương đối của mũi chĩa lên là 0.7, 0.55, 0.65, 0.45 và 0.75. Cột sẫm màu, cho cả 100 lần thả gộp lại, nằm ở 0.62.
:::

::: example ex:frq-pool (Gộp kết quả của năm nhóm)
Các nhóm được mũi chĩa lên 14, 11, 13, 9 và 15 lần. Gộp lại là $14 + 11 + 13 + 9 + 15 = 62$ lần trong 100 lần thả, nên tần số tương đối gộp là $\tfrac{62}{100} = 0.62$. Kết quả của các nhóm chạy từ 0.45 đến 0.75, và kết quả gộp nằm giữa chúng.
:::

Kết quả gộp luôn nằm giữa kết quả nhỏ nhất và kết quả lớn nhất của các nhóm.

::: proposition prop:frq-pool (Tần số tương đối gộp nằm giữa các nhóm)
Một số nhóm thực hiện các lần thử của cùng một phép thử. Gọi $m$ là tần số tương đối nhỏ nhất và $M$ là tần số tương đối lớn nhất của một biến cố A trong các nhóm. Khi đó tần số tương đối của A trong tất cả các lần thử gộp lại nằm từ $m$ đến $M$.
:::

::: proof
Giả sử một nhóm thực hiện $n$ lần thử, và A xảy ra trong $f$ lần. Tần số tương đối $\tfrac{f}{n}$ của nhóm ít nhất là $m$, nên $f \geq m \times n$. Hãy cộng các bất đẳng thức này cho tất cả các nhóm. Ở vế trái, ta được $F$, số lần thử có A trong tất cả các nhóm. Ở vế phải, ta được $m \times N$, trong đó $N$ là số tất cả các lần thử. Vậy $F \geq m \times N$, tức là $\tfrac{F}{N} \geq m$. Tương tự, $f \leq M \times n$ với mỗi nhóm cho $\tfrac{F}{N} \leq M$.
:::

Vậy việc gộp không bao giờ cho một kết quả nằm ngoài kết quả của các nhóm. Với 100 lần thử, nó cho một ước lượng tốt hơn bất kỳ nhóm 20 lần nào.

## Dự đoán một số đếm

Khi ta biết hoặc ước lượng được xác suất $p$ của một biến cố, ta có thể dự đoán nó xảy ra bao nhiêu lần trong $n$ lần thử. Tần số tương đối nên gần $p$, nên tần số nên gần $p \times n$.

::: example ex:frq-predict (Bao nhiêu lần trong 500 lần thả?)
Leo sẽ thả cùng một loại đinh ghim 500 lần. Khoảng bao nhiêu lần nó sẽ rơi với mũi chĩa lên?

Bước 1. Lấy ước lượng tốt nhất của xác suất: kết quả gộp 0.62.

Bước 2. Nhân với số lần thử: $0.62 \times 500 = 310$.

Bước 3. Nói rõ ý nghĩa: khoảng 310 lần. Số đếm có lẽ sẽ không đúng bằng 310, và 300 hay 320 cũng không có gì đáng ngạc nhiên.
:::

::: example ex:frq-five-throws (Một phản ví dụ: năm lần thả)
Mai thả một chiếc nắp chai 5 lần và được “mặt trên hướng lên” 4 lần. Bạn ấy nói rằng xác suất mặt trên hướng lên là 0.8. Năm lần thử là quá ít: theo @prop:frq-jump, mỗi lần thử mới vẫn có thể làm tần số tương đối thay đổi đến $\tfrac{1}{6}$. Một nhóm 20 lần thả ở @fig:frq-pins có thể lệch 0.17, như nhóm D. Một xác suất thực nghiệm cần nhiều lần thử.
:::

Một phép thử cũng có thể kiểm tra một xác suất mà ta tin là đúng. Một con xúc xắc cân đối nên ra mặt 6 trong khoảng một phần sáu số lần gieo. Nếu một con xúc xắc ra mặt 6 trong 160 của 600 lần gieo, tần số tương đối 0.27 cách xa 0.17, và ta bắt đầu nghi ngờ rằng con xúc xắc có thật sự cân đối không.

::: pitfall pit:frq-groups-differ (Các nhóm khác nhau, các câu trả lời khác nhau)
Nhóm D tìm được 0.45 và nhóm E tìm được 0.75. Leo nghĩ rằng một trong hai nhóm hẳn đã nhầm. Không phải vậy: tần số tương đối của 20 lần thử thay đổi nhiều từ nhóm này sang nhóm khác, như các loạt tung đồng xu của Mai và Leo. Hãy gộp các kết quả để có một ước lượng tốt hơn.
:::

::: check chk:frq-estimate
1. Một chiếc nắp chai rơi với mặt trên hướng lên 132 lần trong 200 lần thả. Hãy tìm xác suất thực nghiệm của mặt trên hướng lên.
2. Hãy dùng câu trả lời của câu 1. Khoảng bao nhiêu lần chiếc nắp chai sẽ rơi với mặt trên hướng lên trong 50 lần thả?
3. Ba nhóm tìm được các tần số tương đối 0.3, 0.42 và 0.35 cho cùng một biến cố. Tần số tương đối gộp có thể là 0.45 không?
4. Xác suất nào cần một phép thử để tìm: ra mặt 6 với một con xúc xắc cân đối, ra mặt ngửa với một đồng xu bị cong, hay lấy được một thẻ đỏ từ một túi có 3 thẻ đỏ và 5 thẻ xanh lam?
:::

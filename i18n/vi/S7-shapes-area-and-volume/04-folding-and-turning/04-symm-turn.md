---
title: Đối xứng quay
source: content/S7-shapes-area-and-volume/04-folding-and-turning/04-symm-turn.md
source_hash: "4776523f"
translator: agent
reviewed_by: ""
---

Ben làm một cái chong chóng giấy. Bạn ấy ghim nó vào một que tre qua tâm của nó rồi thổi. Chong chóng quay. Bạn ấy nói: “Khi nó dừng lại, trông nó vẫn giống như trước. Nhưng nó có thật sự như cũ không?” Trong bài này, bạn gặp tính đối xứng của các phép quay.

## Một hình quay lên chính nó

Hãy nhìn @fig:symm-pinwheel. Ben đánh một dấu chấm lên một cánh. Sau khi quay một phần tư vòng quanh cái ghim, dấu chấm nằm trên một cánh khác. Nhưng cả cái chong chóng vẫn nằm đúng chỗ cũ. Nếu không có dấu chấm, bạn không thể biết là nó đã di chuyển.

::: figure fig:symm-pinwheel {fig=s7-symm-pinwheel width=0.85}
(a) Một cái chong chóng có một cánh được đánh dấu. (b) Sau khi quay một phần tư vòng, cánh được đánh dấu ở trên cùng. Trông chong chóng vẫn như cũ.
:::

Một hình có **đối xứng quay** khi một phép quay quanh một điểm, ít hơn [[full-turn|một vòng]], đặt hình nằm khít lên chính nó. Điểm đó là tâm quay. Chong chóng có đối xứng quay, với một phần tư vòng. Thử gấp nó xem: không nếp gấp nào làm hai nửa của nó khớp nhau. Vậy một hình có thể có đối xứng quay mà không có trục đối xứng nào.

## Phép thử giấy can

Đặt một tờ giấy can lên hình và can lại nó. Chọc đầu bút chì qua giấy can tại tâm, để giữ nó như một cái ghim. Xoay tờ giấy can thật chậm. Mỗi lần hình can lại khớp với hình, hãy dừng lại và ghi lại góc đã quay. @fig:symm-turn-test cho thấy phép thử này với một hình bình hành.

::: figure fig:symm-turn-test {fig=s7-symm-turn-test width=0.95}
Phép thử giấy can. (a) Hình can nằm trên hình bình hành. (b) Sau một phần tư vòng, nó không khớp. (c) Sau nửa vòng, nó lại khớp.
:::

Hình bình hành khớp với chính nó sau nửa vòng, nên nó có đối xứng quay. Nó lại khớp sau nửa vòng thứ hai. Như vậy là một vòng, và hình can trở về chỗ ban đầu. Trong một vòng, hình bình hành khớp với chính nó 2 lần.

## Bậc của đối xứng quay

Trong một vòng, hãy đếm xem một hình khớp với chính nó bao nhiêu lần. Tính cả lúc kết thúc vòng quay là một lần. Ta gọi số này là bậc của đối xứng quay. Với hình bình hành, các góc quay làm hình khớp là $180^\circ$ và $360^\circ$, nên bậc của nó là 2. Một hình có bậc 1 chỉ khớp với chính nó lúc kết thúc một vòng. Hình đó không có đối xứng quay.

Hãy nhìn @fig:symm-turn-orders. Với mỗi hình, hãy viết ra góc quay nhỏ nhất làm hình khớp, và bậc của nó.

::: figure fig:symm-turn-orders {fig=s7-symm-turn-orders width=1.0}
Bốn hình, với bậc đối xứng quay và góc quay nhỏ nhất của chúng. Cánh được tô màu của con quay cho thấy một cánh đi tới đâu.
:::

| hình | góc quay nhỏ nhất | bậc | góc quay nhỏ nhất $\times$ bậc |
|---|---|---|---|
| chữ S | $180^\circ$ | 2 | $360^\circ$ |
| con quay | $120^\circ$ | 3 | $360^\circ$ |
| hình vuông | $90^\circ$ | 4 | $360^\circ$ |
| lục giác đều | $60^\circ$ | 6 | $360^\circ$ |

Cột cuối luôn là $360^\circ$, một vòng. Đây không phải là chuyện tình cờ.

::: proposition prop:symm-order (Góc quay nhỏ nhất và bậc)
Với một hình có đối xứng quay, góc quay nhỏ nhất làm hình khớp nhân với bậc bằng $360^\circ$. Vậy góc quay nhỏ nhất bằng $360^\circ$ chia cho bậc.
:::

::: proof (Vì sao điều này đúng)
Gọi góc quay nhỏ nhất làm hình khớp là $s$. Nếu một phép quay làm hình khớp, thì quay như thế hai lần liên tiếp cũng làm hình khớp. Vậy các góc quay $s$, $2 \times s$, $3 \times s$ và cứ thế đều làm hình khớp. Có góc quay $t$ nào làm hình khớp mà không nằm trong danh sách này không? Khi đó $t$ nằm giữa hai góc trong danh sách, chẳng hạn giữa $2 \times s$ và $3 \times s$. Quay một góc $t$, rồi quay ngược lại một góc $2 \times s$. Cả hai bước đều đặt hình lên chính nó, nên kết quả cũng làm hình khớp. Nhưng kết quả là một phép quay một góc $t - 2 \times s$, nhỏ hơn $s$. Điều này không thể xảy ra, vì $s$ là góc quay nhỏ nhất làm hình khớp. Vậy các góc quay làm hình khớp chính là $s$, $2 \times s$, $3 \times s$, và cứ thế. Một vòng $360^\circ$ làm hình khớp, nên nó là một trong các góc đó. Nếu nó bằng $n \times s$, thì hình khớp với chính nó $n$ lần trong một vòng, và bậc là $n$.
:::

::: example ex:symm-star (Bậc của một ngôi sao)
Một ngôi sao có 5 cánh giống hệt nhau. Góc quay nhỏ nhất của nó là bao nhiêu? Bậc của nó là 5, vì mỗi cánh trong 5 cánh đều có thể quay lên trên cùng. Theo @prop:symm-order, góc quay nhỏ nhất là $360^\circ \div 5 = 72^\circ$. Hãy kiểm tra bằng giấy can.
:::

::: pitfall pit:symm-two-kinds (Hai kiểu đối xứng)
Kim nói: “Tam giác cân là hình đối xứng, nên nó cũng có đối xứng quay.” Hãy can nó và xoay hình can. Nó không khớp cho tới hết một vòng, nên bậc của nó là 1. Đối xứng trục và đối xứng quay là hai điều khác nhau. Chong chóng có đối xứng quay mà không có trục đối xứng. Tam giác cân có một trục đối xứng mà không có đối xứng quay. Hình vuông có cả hai.
:::

::: check chk:symm-turn
1. Bậc đối xứng quay của một hình chữ nhật không phải hình vuông là bao nhiêu? Góc quay nhỏ nhất của nó là bao nhiêu?
2. Một hình có bậc 8. Góc quay nhỏ nhất của nó là bao nhiêu?
3. Trong các chữ cái in hoa H, N, S, T và Z, những chữ nào khớp với chính nó sau nửa vòng?
:::

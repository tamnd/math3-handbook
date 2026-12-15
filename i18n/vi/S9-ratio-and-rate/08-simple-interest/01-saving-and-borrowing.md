---
title: "Gửi tiết kiệm và vay tiền"
source: content/S9-ratio-and-rate/08-simple-interest/01-saving-and-borrowing.md
source_hash: "ba378ce3"
translator: agent
reviewed_by: ""
---

Leo muốn một chiếc xe đạp giá 500, nhưng bạn ấy không có tiền. Một ngân hàng cho bạn ấy vay 500. Bạn ấy phải trả lại 500, và bạn ấy còn phải trả cho ngân hàng vì đã dùng tiền của ngân hàng. Mai có 2000 mà bây giờ bạn ấy chưa cần. Bạn ấy gửi số tiền đó vào một ngân hàng. Ngân hàng dùng tiền của bạn ấy, và trả cho bạn ấy vì việc dùng đó. Gửi tiết kiệm và vay tiền là cùng một thỏa thuận, nhìn từ hai phía.

## Ba từ

::: definition def:sint-principal (Tiền gốc) {lean="none: the name of a sum of money in a problem; the propositions of this chapter state the facts"}
**Tiền gốc** là số tiền mà một người vay, hay gửi vào một ngân hàng để tiết kiệm.
:::

::: definition def:sint-interest (Tiền lãi) {lean="none: the name of a sum of money in a problem; the propositions of this chapter state the facts"}
**Tiền lãi** trên một khoản tiền gốc là số tiền mà người vay trả vì đã dùng khoản tiền gốc đó. Ngân hàng trả tiền lãi cho người gửi tiết kiệm, và người vay trả tiền lãi cho ngân hàng.
:::

::: definition def:sint-rate (Lãi suất) {lean="none: the name of a percent in a problem; the propositions of this chapter state the facts"}
**Lãi suất** là tiền lãi cho một năm, viết dưới dạng một phần trăm của tiền gốc. Lãi suất 5 % một năm nghĩa là tiền lãi cho một năm bằng 5 % của tiền gốc.
:::

Vậy tiền gốc là tổng thể, và tiền lãi cho một năm là một phần của nó. Lãi suất là phần trăm của phần đó. Trong chương này mọi lãi suất đều là lãi suất cho một năm, trừ khi bài toán nói khác.

## Tiền lãi cho một năm

Tiền lãi cho một năm bằng lãi suất tính trên tiền gốc. Đây là phần trăm của một đại lượng, như trong @prop:pct-of. Với Mai, tiền gốc là 2000 và lãi suất là 5 % một năm. @fig:sint-rate tìm 5 % của 2000 bằng một [[ratio-table|bảng tỉ số]].

::: figure fig:sint-rate {fig=s9-sint-rate width=1}
Tiền lãi cho một năm trên 2000 với 5 %. 100 % của tiền gốc là 2000. Chia cả hai cho 100: 1 % là 20. Nhân cả hai với 5: 5 % là 100.
:::

Trong một bước, tiền lãi cho một năm là $\tfrac{5}{100} \times 2000 = 100$. Mỗi năm ngân hàng trả cho Mai 100.

::: example ex:sint-loan (Một khoản vay để mua xe đạp)
Leo vay 500 với lãi suất 8 % một năm. Tiền lãi cho một năm là bao nhiêu?

1 % của 500 là 5, nên 8 % là $8 \times 5 = 40$. Leo trả cho ngân hàng 40 cho mỗi năm của khoản vay.
:::

::: example ex:sint-compare-banks (Hai ngân hàng)
Ngân hàng A trả 3 % một năm. Ngân hàng B trả 4 % một năm. Mai có 2500 để gửi tiết kiệm. Ở ngân hàng B, bạn ấy được nhiều hơn bao nhiêu tiền lãi trong một năm?

Ở ngân hàng A bạn ấy được $0.03 \times 2500 = 75$. Ở ngân hàng B bạn ấy được $0.04 \times 2500 = 100$. Ngân hàng B trả nhiều hơn 25. Hiệu của hai lãi suất là 1 %, và 1 % của 2500 là 25.
:::

Lãi suất cho phép bạn so sánh các khoản vay và các khoản tiết kiệm có độ lớn bất kì, như một phần trăm so sánh các phần của một tổng thể bất kì. Lãi suất 4 % một năm nghĩa là 4 cho mỗi 100 tiền gốc, cho mỗi năm.

::: pitfall pit:sint-rate-not-money (Lãi suất không phải là một số tiền)
Leo vay 500 với 8 % một năm. Bạn ấy nghĩ rằng mình trả 8 cho một năm. Nhưng 8 % là một phần của tiền gốc, không phải một số tiền. Tiền lãi là 8 % của 500, tức là 40.
:::

::: check chk:sint-words
1. Mai gửi tiết kiệm 3000 với lãi suất 2 % một năm. Hãy gọi tên tiền gốc và lãi suất, và tìm tiền lãi cho một năm.
2. Một cửa hàng cho vay 1200 với 15 % một năm. Tiền lãi cho một năm là bao nhiêu?
3. Ngân hàng A trả 4 % một năm trên 1500. Ngân hàng B trả 5 % một năm trên 1200. Ngân hàng nào trả nhiều tiền lãi hơn cho một năm?
:::

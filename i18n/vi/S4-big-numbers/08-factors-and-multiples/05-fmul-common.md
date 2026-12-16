---
title: Bội chung và ước chung
source: content/S4-big-numbers/08-factors-and-multiples/05-fmul-common.md
source_hash: "ffa30401"
translator: agent
reviewed_by: ""
---

Hai số có thể có chung các bội, và chúng có thể có chung các thừa số. Trong mục này bạn tìm các số mà hai danh sách có chung, và bạn chơi một trò chơi với các thừa số.

## Bội chung

Lan mua cốc theo gói 4 cái và đĩa theo gói 6 cái. Bạn ấy muốn số cốc bằng số đĩa. Số nhỏ nhất mà bạn ấy có thể mua là bao nhiêu?

Số cốc là các bội của 4: 4, 8, 12, 16, 20, 24, và cứ thế tiếp tục. Số đĩa là các bội của 6: 6, 12, 18, 24, và cứ thế tiếp tục. Hãy nhìn @fig:s4-fmul-two-lines. Các bước nhảy 4 và các bước nhảy 6 đều dừng ở 12 và ở 24.

::: figure fig:s4-fmul-two-lines {fig=s4-fmul-two-lines width=0.9}
Các bước nhảy 4 trên tia số ở trên và các bước nhảy 6 trên tia số ở dưới. Cả hai đều dừng ở 12 và ở 24.
:::

Một số có mặt trong cả hai danh sách là một **bội chung** của 4 và 6. Các bội chung của 4 và 6 là 12, 24, 36, và cứ thế tiếp tục. Số đầu tiên là 12. Vậy Lan mua 12 cái cốc và 12 cái đĩa: 3 gói cốc và 2 gói đĩa.

::: example ex:fmul-six-eight (Gói 6 và gói 8)
Bánh mì được bán theo gói 6 cái, và xúc xích được bán theo gói 8 cái. Ben muốn số bánh mì bằng số xúc xích. Hãy tìm số nhỏ nhất.

*Đáp án.* Các bội của 8 là 8, 16, 24, 32, và cứ thế tiếp tục. Kiểm tra từng số trong danh sách các bội của 6: 8 không, 16 không, 24 có, vì $4 \times 6 = 24$. Vậy bội chung nhỏ nhất là 24: 4 gói bánh mì và 3 gói xúc xích.
:::

::: pitfall pit:fmul-product (Không phải lúc nào cũng là tích)
Ben nói rằng bội chung đầu tiên của 4 và 6 là $4 \times 6 = 24$. Số 24 là một bội chung, nhưng nó không phải là bội chung đầu tiên: 12 đứng trước nó. Tích của hai số luôn là một bội chung, nhưng có thể có một bội chung nhỏ hơn.
:::

## Ước chung

Kim có 24 hạt đỏ và 36 hạt xanh. Bạn ấy muốn chia chúng vào các túi giống hệt nhau, không thừa hạt nào. Bạn ấy có thể làm được bao nhiêu túi?

Số túi phải là một thừa số của 24 và là một thừa số của 36. @fig:s4-fmul-venn cho thấy các thừa số của 24 và của 36 trong hai vòng. Các số có trong cả hai vòng nằm ở giữa.

::: figure fig:s4-fmul-venn {fig=s4-fmul-venn width=0.65}
Các thừa số của 24 trong vòng bên trái và các thừa số của 36 trong vòng bên phải. Các ước chung 1, 2, 3, 4, 6 và 12 nằm ở chỗ hai vòng chồng lên nhau.
:::

Một số là thừa số của cả hai số được gọi là một **ước chung** của hai số đó. Các ước chung của 24 và 36 là 1, 2, 3, 4, 6 và 12. Vậy Kim có thể làm 1, 2, 3, 4, 6 hoặc 12 túi. Số lớn nhất là 12, *ước chung lớn nhất* của 24 và 36. Với 12 túi, mỗi túi có $24 \div 12 = 2$ hạt đỏ và $36 \div 12 = 3$ hạt xanh.

::: example ex:fmul-twelve-eighteen (Ước chung của 12 và 18)
Tìm các ước chung của 12 và 18, và ước chung lớn nhất.

*Đáp án.* Các thừa số của 12 là 1, 2, 3, 4, 6 và 12. Các thừa số của 18 là 1, 2, 3, 6, 9 và 18. Các số có trong cả hai danh sách là 1, 2, 3 và 6. Vậy các ước chung là 1, 2, 3 và 6, và ước chung lớn nhất là 6.
:::

## Trò chơi: Trò chơi thừa số

Người chơi: 2. Bạn cần một bàn chơi có các số từ 1 đến 30 xếp thành 5 hàng, mỗi hàng 6 số, và hai cây bút chì khác màu.

1. Người chơi A chọn một số còn trống và tô màu số đó.
2. Người chơi B tô màu tất cả các thừa số còn trống của số đó, trừ chính số đó.
3. Bạn không được chọn một số không còn thừa số nào trống.
4. Rồi B chọn một số, và A tô màu các thừa số còn trống của số đó. Cứ thế lần lượt chơi tiếp.
5. Khi không ai còn chọn được số nào, mỗi người chơi cộng các số có màu của mình. Tổng lớn hơn thắng.

@fig:s4-fmul-game cho thấy một bàn chơi sau ba lượt. A chọn 29, và B được 1. Rồi B chọn 25, và A được 5. Rồi A chọn 27, và B được 3 và 9.

::: figure fig:s4-fmul-game {fig=s4-fmul-game width=0.85}
Trò chơi thừa số sau ba lượt. Các số của người chơi A có hình tròn tô màu: 29, 5 và 27. Các số của người chơi B có vòng tròn nét đậm: 1, 25, 3 và 9.
:::

Hãy trao đổi về trò chơi. Vì sao 29 là một số đầu tiên tốt cho A? Vì sao chọn 30 sớm là không tốt?

::: check chk:fmul-common
1. Tìm hai bội chung đầu tiên của 3 và 4.
2. Tìm tất cả các ước chung của 20 và 30.
3. Trong trò chơi thừa số, lúc bắt đầu, số nào cho người chơi kia nhiều hơn: 29 hay 30?
:::

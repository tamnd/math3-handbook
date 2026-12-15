---
title: Một hình ứng với hai
source: content/S2-adding-and-subtracting/12-picture-graphs/03-one-picture-for-two.md
source_hash: "c5e04a2f"
translator: agent
reviewed_by: ""
---

Lớp 2B đặt một câu hỏi mới: “Bạn đến trường bằng cách nào?” Lớp có 31 bạn. Mỗi bạn một hình thì các hàng sẽ dài và không vừa trang giấy. Vì vậy cả lớp vẽ một khuôn mặt cho mỗi 2 bạn, như trong @fig:pic-two. Dưới biểu đồ, một dòng chữ cho biết một khuôn mặt ứng với bao nhiêu: một khuôn mặt là 2 bạn.

::: figure fig:pic-two {fig=s2-graph-two width=0.8}
Các bạn lớp 2B đến trường bằng cách nào. Một khuôn mặt ứng với 2 bạn, và nửa khuôn mặt ứng với 1 bạn.
:::

Để đọc một hàng, hãy đếm cách hai, như ở @sec:skip-count. Hàng xe buýt có 6 khuôn mặt: 2, 4, 6, 8, 10, 12. Vậy 12 bạn đến trường bằng xe buýt. Hàng xe đạp có 2 khuôn mặt và nửa khuôn mặt. Hai khuôn mặt là 4 bạn, và nửa khuôn mặt là thêm 1. Vậy 5 bạn đến trường bằng xe đạp.

::: proposition prop:pic-count-twos (Đếm cách hai)
Khi một hình ứng với 2, hãy đếm các hình nguyên của một hàng theo cách hai. Nếu hàng kết thúc bằng nửa hình, hãy cộng thêm 1.
:::

::: proof (Vì sao lại như vậy)
Mỗi hình nguyên là 2 bạn, nên các hình nguyên gộp lại là 2, 4, 6 và cứ thế, mỗi hình một bước 2. Nửa hình là một nửa của 2, tức là 1 bạn. Nó chỉ có thể nằm ở cuối hàng, nên bạn cộng nó sau cùng.
:::

::: example ex:pic-walk (Có bao nhiêu bạn đi bộ?)
Hàng đi bộ có 4 khuôn mặt. Đếm cách hai: 2, 4, 6, 8. Vậy 8 bạn đi bộ đến trường. Hàng ô tô có 3 khuôn mặt: 2, 4, 6. Vậy 6 bạn đến trường bằng ô tô. Bây giờ cộng cả bốn hàng: $8 + 12 + 6 + 5 = 31$, cả lớp.
:::

::: pitfall pit:pic-each-one (Đọc dòng chữ dưới biểu đồ)
Lan đếm các khuôn mặt ở hàng đi bộ và nói: “4 bạn đi bộ.” Nhưng mỗi khuôn mặt là 2 bạn, nên 8 bạn đi bộ. Trước khi đọc một biểu đồ tranh, hãy đọc dòng chữ cho biết một hình ứng với bao nhiêu.
:::

::: check chk:pic-two
1. Một ngôi sao ứng với 2 bạn. 5 ngôi sao biểu diễn bao nhiêu bạn?
2. 3 ngôi sao và nửa ngôi sao biểu diễn bao nhiêu bạn?
3. Bạn muốn biểu diễn 10 bạn bằng những hình ứng với 2. Bạn vẽ bao nhiêu hình?
:::

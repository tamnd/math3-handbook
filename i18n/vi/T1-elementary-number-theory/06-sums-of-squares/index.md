---
title: Tổng của hai và của bốn bình phương
source: content/T1-elementary-number-theory/06-sums-of-squares/index.md
source_hash: "13a62d4b"
translator: agent
reviewed_by: ""
---

Những số nào là tổng của hai bình phương? Số 5 bằng $2^2 + 1^2$, và 25 vừa bằng $5^2 + 0^2$ vừa bằng $4^2 + 3^2$. Số 3 không là tổng của hai bình phương, và 21 cũng không. Mỗi cách viết $n = x^2 + y^2$ là một điểm có tọa độ nguyên trên đường tròn bán kính $\sqrt n$, như trong @fig:sqs-opening.

::: figure fig:sqs-opening {fig=t1-sqs-opening width=0.95}
Các điểm có tọa độ nguyên trên các đường tròn $x^2 + y^2 = n$ với $n = 5$, $25$ và $65$. Dấu và thứ tự đều được tính, nên $5 = (\pm 2)^2 + (\pm 1)^2 = (\pm 1)^2 + (\pm 2)^2$ cho 8 điểm.
:::

Fermat tìm ra câu trả lời cho các số nguyên tố vào năm 1640: một số nguyên tố lẻ là tổng của hai bình phương khi và chỉ khi nó chia cho 4 dư 1. Chương này chứng minh khẳng định của ông hai lần, một lần bằng nguyên lý chuồng bồ câu và một lần bằng một phép đối hợp duy nhất. Sau đó chương tìm mọi tổng của hai bình phương, đếm các điểm trên mỗi đường tròn bằng các số nguyên Gauss $a + bi$, và chứng minh định lý Lagrange rằng mọi số nguyên dương là tổng của bốn bình phương. Chương kết thúc với ba bình phương và với bài toán Waring cho lập phương và các lũy thừa cao hơn.

## Mục tiêu

Sau chương này, bạn có thể:

- quyết định $n$ có là tổng của hai bình phương hay không từ phân tích ra thừa số nguyên tố của nó, và đếm số cách viết;
- viết nhanh một số nguyên tố $p \equiv 1 \pmod 4$ dưới dạng $x^2 + y^2$, từ một căn bậc hai của $-1$ modulo $p$;
- chia có dư trong $\mathbb{Z}[i]$, chạy thuật toán Euclid trong đó, và liệt kê các số nguyên tố Gauss;
- chứng minh rằng mọi số nguyên dương là tổng của bốn bình phương, và $4^a(8b + 7)$ không là tổng của ba bình phương;
- phát biểu bài toán Waring và các giá trị $g(2) = 4$, $g(3) = 9$ và $g(4) = 19$.

## Kiến thức cần có

Từ F1, bạn cần [[prime|các số nguyên tố]], [[congruence|đồng dư]], [[euclid-lemma|bổ đề Euclid]] cùng chứng minh của nó bằng [[bezout-identity|đẳng thức Bézout]], [[fundamental-theorem-of-arithmetic|định lý cơ bản của số học]], và [[pigeonhole-principle|nguyên lý chuồng bồ câu]] (@cor:card-pigeonhole). Từ Chương 3, bạn cần sự kiện $-1$ là số chính phương modulo một số nguyên tố lẻ $p$ khi và chỉ khi $p \equiv 1 \pmod 4$ (@sec:qres-minus-one-two), và tiêu chuẩn Euler (@thm:qres-euler-criterion). @sec:sqs-gaussian dùng các số phức $a + bi$ và giá trị tuyệt đối của chúng ở phổ thông.

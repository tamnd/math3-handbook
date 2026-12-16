---
title: Nguyên lý
source: content/D1-discrete-mathematics/04-pigeonhole/01-the-principle.md
source_hash: "49352106"
translator: agent
reviewed_by: ""
---

F1 Chương 10 đã chứng minh rằng không có đơn ánh nào từ một tập $n + 1$ phần tử vào một tập $n$ phần tử, và từ đó suy ra nguyên lý chuồng bồ câu, @cor:card-pigeonhole. Ta phát biểu lại nguyên lý bằng ngôn ngữ của vật và hộp, và đưa ra một chứng minh thứ hai chỉ dùng quy tắc cộng.

::: theorem thm:pigeonhole (Nguyên lý chuồng bồ câu)
Cho $A$ và $B$ là các tập hữu hạn với $\lvert A \rvert > \lvert B \rvert$, và cho $f \colon A \to B$ là một hàm. Khi đó có hai phần tử $a \ne a'$ của $A$ với $f(a) = f(a')$. Nói bằng lời: nếu nhiều hơn $n$ vật được xếp vào $n$ hộp, thì có một hộp nhận ít nhất hai vật.
:::

::: proof
Với mỗi $b \in B$, đặt $A_b = \{a \in A \mid f(a) = b\}$ là tập các vật trong hộp $b$. Mỗi $a \in A$ thuộc đúng một tập $A_b$, cụ thể là $A_{f(a)}$, nên các tập $A_b$ đôi một rời nhau và hợp của chúng là $A$. Theo quy tắc cộng @thm:sum-rule,
$$ \lvert A \rvert = \sum_{b \in B} \lvert A_b \rvert . $$
Nếu mỗi hộp chứa nhiều nhất một vật, thì tổng không vượt quá $\lvert B \rvert$, một số nhỏ hơn $\lvert A \rvert$. Vậy có một tập $A_b$ chứa hai phần tử $a \ne a'$, và $f(a) = f(a') = b$.
:::

::: lean thm:pigeonhole
:::

Các tập $A_b$ là các thớ của $f$, và đẳng thức $\lvert A \rvert = \sum_b \lvert A_b \rvert$ là nguồn gốc của mọi dạng của nguyên lý trong chương này. Ở dạng phản đảo, định lý nói rằng nếu có một hàm [[injective]] $f \colon A \to B$ giữa các tập hữu hạn thì $\lvert A \rvert \le \lvert B \rvert$. Mathlib phát biểu định lý này là `Fintype.exists_ne_map_eq_of_card_lt`.

Nguyên lý cho ta biết có một hộp chứa hai vật. Nó không cho biết đó là hộp nào, và không có cách tìm hộp đó ngoài việc nhìn vào từng hộp. Đây vừa là sức mạnh vừa là giới hạn của nó: nó chứng minh sự tồn tại chỉ bằng phép đếm, nên nó dùng được cả khi ta không biết gì về hàm ngoài số phần tử của hai tập.

## Chọn các hộp

Trong một bài toán, các vật thường đã cho sẵn, còn các hộp thì không. Một chứng minh bằng nguyên lý chuồng bồ câu có ba bước: chọn các hộp, kiểm tra rằng số hộp ít hơn số vật, và kiểm tra rằng hai vật trong cùng một hộp cho ta điều cần chứng minh.

::: example ex:pig-consecutive (Hai số liên tiếp)
Chọn $n + 1$ số bất kỳ từ $\{1, 2, \dots, 2n\}$. Khi đó có hai số được chọn là hai số liên tiếp. Ta lấy các hộp là $n$ cặp
$$ \{1, 2\}, \ \{3, 4\}, \ \dots, \ \{2n - 1, 2n\} . $$
Mỗi số thuộc một cặp, và $n + 1$ số trong $n$ cặp buộc hai số phải cùng một cặp. Hai số của một cặp là hai số liên tiếp. Vì hai số liên tiếp không có ước chung nào lớn hơn 1, ta cũng được hai số được chọn nguyên tố cùng nhau. Số $n + 1$ là tốt nhất: $n$ số lẻ $1, 3, \dots, 2n - 1$ không chứa hai số liên tiếp nào.
:::

::: example ex:pig-remainders (Số dư)
Trong $n + 1$ số nguyên bất kỳ, có hai số có hiệu chia hết cho $n$. Các hộp là $n$ số dư $0, 1, \dots, n - 1$ khi chia cho $n$, như ở F1 Chương 8. Hai số nguyên có cùng số dư $r$ là $qn + r$ và $q'n + r$, và hiệu $(q - q')n$ của chúng chia hết cho $n$. F1 Chương 10 đã xét trường hợp $n = 5$.
:::

::: example ex:pig-hairs (Tóc trên đầu)
Một người có ít hơn một triệu sợi tóc, nên số sợi tóc trên một đầu người là một trong một triệu số $0, 1, \dots, 999\,999$. Một thành phố hai triệu dân có số người nhiều hơn số các số đó. Vậy có hai người trong thành phố có cùng số sợi tóc. Nguyên lý không chỉ ra được hai người đó là ai. Với một thành phố $3\,500\,000$ dân, dạng tổng quát của Mục 2 cho nhiều hơn: có một số sợi tóc mà ít nhất 4 người cùng có.
:::

Ví dụ cuối cùng đã có từ lâu: một cuốn sách năm 1622 đã lập luận theo cách này [@rittaud2014]. Phần ghi chú kể thêm về lịch sử.

::: check chk:pig-principle
1. Một ngăn kéo đựng tất thuộc 5 màu. Bạn phải lấy bao nhiêu chiếc tất trong bóng tối để chắc chắn có hai chiếc cùng màu?
2. Chọn 6 số từ $\{1, \dots, 10\}$. Vì sao có hai số trong đó có tổng bằng 11?
3. Hãy đưa ra 5 số từ $\{1, \dots, 10\}$ không có hai số nào liên tiếp, và giải thích vì sao điều này không mâu thuẫn với @ex:pig-consecutive.
:::

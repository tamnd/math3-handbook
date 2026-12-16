---
title: "Các cách chọn qua nhiều bước"
source: content/S21-counting-and-probability/03-choosing-subsets/04-cmb-mixed.md
source_hash: "627ab9c6"
translator: agent
reviewed_by: ""
---

Nhiều phép đếm cần dùng tổ hợp cùng với quy tắc nhân và quy tắc cộng của Chương 1. Hãy chia việc chọn thành các bước. Ở mỗi bước, áp dụng phép thử của @sec:cmb-order.

## Chọn từ hai nhóm

::: example ex:cmb-women-men (Một ban chọn từ hai nhóm)
Một câu lạc bộ có 6 nữ và 4 nam. Một ban gồm 4 thành viên có đúng 2 nữ và 2 nam. Có bao nhiêu ban như vậy?

Chọn các bạn nữ trước: $\binom{6}{2} = 15$ cách. Với mỗi cách chọn các bạn nữ, chọn các bạn nam: $\binom{4}{2} = 6$ cách. Theo @thm:mpr-product, có $15 \cdot 6 = 90$ ban.
:::

::: example ex:cmb-full-house (Một bộ cù lũ)
Một bộ cù lũ là một bộ 5 lá bài trên tay có ba lá cùng một giá trị và hai lá cùng một giá trị khác, chẳng hạn ba lá già và hai lá 7. Một cỗ bài có 13 giá trị, mỗi giá trị có 4 lá. Có bao nhiêu bộ bài trên tay là cù lũ?

Chọn giá trị của ba lá: 13 cách. Chọn ba trong 4 lá của giá trị đó: $\binom{4}{3} = 4$ cách. Chọn giá trị của hai lá từ 12 giá trị còn lại: 12 cách. Chọn hai trong 4 lá của giá trị đó: $\binom{4}{2} = 6$ cách. Vậy có $13 \cdot 4 \cdot 12 \cdot 6 = 3744$ bộ cù lũ. Ở đây hai giá trị được chọn theo thứ tự, vì chúng có vai trò khác nhau: ba lá già và hai lá 7 không phải là cùng một bộ bài với ba lá 7 và hai lá già.
:::

## Một ban có trưởng ban

::: example ex:cmb-chair (Đếm theo hai thứ tự)
Một câu lạc bộ có 10 thành viên chọn một ban gồm 4 thành viên, và một trong 4 người là trưởng ban. Câu lạc bộ có thể làm việc này theo bao nhiêu cách?

Cách thứ nhất: chọn ban, $\binom{10}{4} = 210$ cách, rồi chọn trưởng ban từ 4 thành viên của ban. Ta được $210 \cdot 4 = 840$. Cách thứ hai: chọn trưởng ban từ cả 10 thành viên, rồi chọn 3 thành viên còn lại từ 9 người còn lại, $\binom{9}{3} = 84$ cách. Ta được $10 \cdot 84 = 840$. Hai cách đếm cùng các đối tượng, nên chúng phải cho cùng kết quả.
:::

Hai cách của @ex:cmb-chair cho một đẳng thức với mọi $n$ và $k$.

::: proposition prop:cmb-chair (Các ban có trưởng ban)
Cho $1 \le k \le n$. Khi đó
$$ k \binom{n}{k} = n \binom{n - 1}{k - 1}. $$
:::

::: proof
Đếm các ban gồm $k$ người từ $n$ người, với một thành viên làm trưởng ban. Nếu ta chọn ban trước rồi chọn trưởng ban, có $\binom{n}{k} \cdot k$ cách. Nếu ta chọn trưởng ban trước rồi chọn $k - 1$ thành viên còn lại từ $n - 1$ người còn lại, có $n \cdot \binom{n - 1}{k - 1}$ cách. Cả hai số đều đếm cùng một tập, nên chúng bằng nhau.
:::

Một chứng minh loại này là một chứng minh bằng cách đếm theo hai cách. Chương 4 dùng lại nó cho quy tắc Pascal.

## Chia trường hợp

::: example ex:cmb-at-least (Có ít nhất một bạn nữ)
Trong câu lạc bộ của @ex:cmb-women-men, có bao nhiêu ban 4 người có ít nhất một bạn nữ?

Chia theo số bạn nữ, 1, 2, 3 hoặc 4. Các trường hợp này không chồng lên nhau. Theo hai quy tắc của Chương 1, số đếm là
$$ \binom{6}{1}\binom{4}{3} + \binom{6}{2}\binom{4}{2} + \binom{6}{3}\binom{4}{1} + \binom{6}{4}\binom{4}{0} = 24 + 90 + 80 + 15 = 209. $$
Có một cách ngắn hơn. Tất cả các ban là $\binom{10}{4} = 210$, và chỉ có một ban không có bạn nữ nào: 4 bạn nam. Vậy có $210 - 1 = 209$. Chương 6 phát triển cách đếm này (@sec:inx-complement).
:::

::: pitfall pit:cmb-double-count (Chọn một người, rồi chọn phần còn lại)
Với @ex:cmb-at-least, Rui nói: “Chọn một bạn nữ, 6 cách, để chắc chắn có một bạn nữ. Rồi chọn 3 thành viên còn lại từ 9 người còn lại, $\binom{9}{3} = 84$ cách. Vậy có $6 \cdot 84 = 504$ ban.” Lấy ban gồm hai bạn nữ Ann và Bea và hai bạn nam Cy và Dan. Rui đếm ban này hai lần: một lần với Ann là bạn nữ được chọn trước, và một lần với Bea. Đáp số phải là 209, nhỏ hơn tổng số 210 ban. Hãy kiểm tra rằng mỗi đối tượng được tạo ra theo đúng một cách.
:::

::: check chk:cmb-mixed
1. Một đội 5 người có 3 bạn nữ từ 8 bạn nữ và 2 bạn nam từ 7 bạn nam. Có bao nhiêu đội?
2. Mười điểm nằm trên một đường tròn. Có bao nhiêu đoạn thẳng nối hai điểm trong số đó? Có bao nhiêu tam giác có ba đỉnh là ba điểm trong số đó?
3. Một đa giác 12 cạnh có bao nhiêu đường chéo? Một đường chéo nối hai đỉnh không kề nhau.
4. Kiểm tra @prop:cmb-chair với $n = 6$ và $k = 2$.
:::

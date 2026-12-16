---
title: "Hệ gồm nhiều bộ phận"
source: content/S21-counting-and-probability/09-independent-events/04-idp-systems.md
source_hash: "5c4c0d04"
translator: agent
reviewed_by: ""
---

Một cỗ máy được làm từ các bộ phận, và mỗi bộ phận có thể hỏng. Các kỹ sư hỏi: nếu ta biết độ tin cậy của mỗi bộ phận, thì cỗ máy tin cậy đến mức nào? Khi các bộ phận hỏng một cách độc lập, quy tắc tích trả lời câu hỏi này. Mục này xét hai cách đơn giản nhất để ghép các bộ phận.

## Nối tiếp và song song

Trong một hệ nối tiếp, các bộ phận tạo thành một chuỗi, và hệ chỉ hoạt động khi mọi bộ phận đều hoạt động. Trong một hệ song song, các bộ phận là bản sao của nhau, và hệ hoạt động khi ít nhất một bộ phận hoạt động.

@fig:idp-systems cho thấy hai cách. Một dây đèn mà một bóng hỏng làm hỏng cả dây là mắc nối tiếp. Hai động cơ của một máy bay có thể bay bằng một động cơ là mắc song song.

::: figure fig:idp-systems {fig=s21-idp-systems width=0.9}
Bên trái: ba bộ phận mắc nối tiếp. Một tín hiệu chỉ đi được từ trái sang phải khi cả ba bộ phận đều hoạt động. Bên phải: ba bộ phận mắc song song. Một tín hiệu đi được khi ít nhất một bộ phận hoạt động.
:::

::: theorem thm:idp-systems (Nối tiếp và song song)
Cho các bộ phận của một hệ hoạt động một cách độc lập, và cho bộ phận $i$ hoạt động với xác suất $p_i$, với $i = 1, \ldots, n$.

1. Một hệ nối tiếp hoạt động với xác suất $p_1 p_2 \cdots p_n$.
2. Một hệ song song hoạt động với xác suất $1 - (1 - p_1)(1 - p_2) \cdots (1 - p_n)$.
:::

::: proof
1. Hệ nối tiếp hoạt động khi và chỉ khi mọi bộ phận đều hoạt động. Do tính độc lập, điều này có xác suất $p_1 p_2 \cdots p_n$.
2. Hệ song song hỏng khi và chỉ khi mọi bộ phận đều hỏng. Các lần hỏng cũng độc lập (@thm:idp-complement cho hai bộ phận, và @exr:idp-mutual-n cho $n$ bộ phận), nên mọi bộ phận đều hỏng với xác suất $(1 - p_1) \cdots (1 - p_n)$. Lấy phần bù.
:::

Một hệ nối tiếp yếu hơn bộ phận yếu nhất của nó, và một hệ song song mạnh hơn bộ phận mạnh nhất của nó.

::: example ex:idp-chain (Một chuỗi dài)
Một cỗ máy có 10 bộ phận mắc nối tiếp, và mỗi bộ phận hoạt động với xác suất 0.99. Cỗ máy hoạt động với xác suất $0.99^{10} \approx 0.904$. Cứ khoảng mười cỗ máy thì có một cỗ máy hỏng, mặc dù mỗi bộ phận chỉ hỏng một lần trong một trăm lần. Với 100 bộ phận như vậy, cỗ máy hoạt động với xác suất $0.99^{100} \approx 0.366$.
:::

::: example ex:idp-pumps (Một máy bơm dự phòng)
Một máy bơm hoạt động với xác suất 0.9. Một máy bơm thứ hai mắc song song cho
$$ 1 - 0.1 \cdot 0.1 = 0.99. $$
Khả năng hỏng giảm từ 0.1 xuống 0.01. Một máy bơm thứ ba cho $1 - 0.001 = 0.999$. Mỗi máy dự phòng chia khả năng hỏng cho 10.
:::

## Hệ hỗn hợp

Các hệ lớn hơn ghép các khối nối tiếp và song song. Hãy tìm xác suất cho mỗi khối trước, rồi ghép các khối.

::: example ex:idp-mixed (Một máy bơm và hai van)
Nước chảy qua một máy bơm, hoạt động với xác suất 0.9, rồi qua hai van mắc song song, mỗi van hoạt động với xác suất 0.8. Khối van hoạt động với xác suất $1 - 0.2^2 = 0.96$. Máy bơm và khối van mắc nối tiếp, nên hệ hoạt động với xác suất
$$ 0.9 \cdot 0.96 = 0.864. $$
Một máy bơm dự phòng sẽ giúp nhiều hơn một van thứ ba: hai máy bơm và hai van cho $0.99 \cdot 0.96 \approx 0.950$, còn một máy bơm và ba van cho $0.9 \cdot 0.992 \approx 0.893$.
:::

::: pitfall pit:idp-common-cause (Một nguyên nhân chung)
Các công thức cần các lần hỏng độc lập. Hai máy bơm dùng chung một đường điện, hoặc hai động cơ lấy nhiên liệu từ một thùng, có thể cùng hỏng. Khi đó tích $0.1 \cdot 0.1$ là quá nhỏ. Các kỹ sư gọi đây là hỏng do nguyên nhân chung. Trước khi nhân, hãy hỏi liệu một biến cố có thể làm cho nhiều bộ phận cùng hỏng một lúc không.
:::

::: check chk:idp-systems
1. Bốn bộ phận mắc nối tiếp, mỗi bộ phận hoạt động với xác suất 0.95. Tìm xác suất để hệ hoạt động.
2. Hai bộ phận mắc song song hoạt động với xác suất 0.7 và 0.6. Tìm xác suất để hệ hoạt động.
3. Phải mắc song song bao nhiêu bộ phận có xác suất 0.5 để được một hệ hoạt động với xác suất ít nhất 0.99?
:::

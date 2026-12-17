---
title: Quy tắc nhân
source: content/S13-data-and-chance/09-trees-tables/03-tre-product.md
source_hash: "72ed3298"
translator: agent
reviewed_by: ""
---

Một sơ đồ cây có 2 nhánh đầu và 3 nhánh sau mỗi nhánh đầu thì có $2 \times 3 = 6$ đường đi. Một bảng có 6 hàng và 6 cột thì có $6 \times 6 = 36$ ô. Ta có thể đếm các kết quả của các giai đoạn mà không cần vẽ mọi đường đi.

## Đếm các kết quả của hai giai đoạn

::: theorem thm:tre-product (Quy tắc nhân để đếm)
Giả sử giai đoạn thứ nhất của một phép thử có $m$ kết quả, và sau mỗi kết quả đó, giai đoạn thứ hai có $n$ kết quả. Khi đó phép thử có $m \times n$ kết quả.
:::

::: proof
Vẽ sơ đồ cây. Nó có $m$ nhánh đầu. Sau mỗi nhánh đầu có $n$ nhánh thứ hai, và mỗi nhánh này kết thúc một đường đi. Vậy các đường đi chia thành $m$ nhóm, mỗi nhóm ứng với một nhánh đầu, với $n$ đường đi trong mỗi nhóm. Mỗi đường đi là một kết quả, và số đường đi là $n + n + \ldots + n$ với $m$ số hạng, tức là $m \times n$.
:::

Số $n$ phải như nhau sau mỗi kết quả đầu, nhưng bản thân các kết quả có thể thay đổi. Khi lấy không hoàn lại từ một túi có 3 thẻ, có 3 kết quả đầu và 2 kết quả thứ hai sau mỗi kết quả đầu, nên có $3 \times 2 = 6$ kết quả, như ở @fig:tre-bag.

::: example ex:tre-lock (Một ổ khóa với một chữ cái và một chữ số)
Một ổ khóa mở bằng một mã: một trong các chữ cái A, B và C, rồi một trong các chữ số từ 0 đến 9. Có bao nhiêu mã? Leo quên mã và thử ngẫu nhiên một mã. Tìm xác suất để ổ khóa mở.

Bước 1. Giai đoạn thứ nhất có $m = 3$ kết quả, và sau mỗi kết quả đó, giai đoạn thứ hai có $n = 10$ kết quả.

Bước 2. Theo @thm:tre-product, có $3 \times 10 = 30$ mã.

Bước 3. Một trong 30 mã đồng khả năng mở được ổ khóa, nên xác suất là $\tfrac{1}{30}$.
:::

::: pitfall pit:tre-add-counts (Cộng hay nhân?)
Mai nói rằng ổ khóa có $3 + 10 = 13$ mã. Nhưng mỗi chữ cái đi với mỗi chữ số: A0, A1, ..., A9 đã là 10 mã, và B và C mỗi chữ cho thêm 10 mã nữa. Số kết quả của các giai đoạn nhân với nhau, như số hàng nhân số cột.
:::

## Nhân các xác suất

Khi các cặp của một phép thử hai giai đoạn là đồng khả năng, quy tắc nhân cũng cho xác suất của “A ở giai đoạn thứ nhất, rồi B ở giai đoạn thứ hai”.

::: proposition prop:tre-multiply (Các xác suất của hai giai đoạn nhân với nhau)
Xét một phép thử hai giai đoạn với $m$ kết quả ở giai đoạn thứ nhất và $n$ kết quả ở giai đoạn thứ hai, và giả sử tất cả $m \times n$ cặp đều đồng khả năng. Gọi A là một biến cố của giai đoạn thứ nhất và B là một biến cố của giai đoạn thứ hai. Khi đó
$$P(\text{A, rồi B}) = P(\text{A}) \times P(\text{B}).$$
:::

::: proof
Giả sử A chứa $a$ trong $m$ kết quả đầu, và B chứa $b$ trong $n$ kết quả thứ hai. Các cặp có kết quả đầu thuộc A và kết quả thứ hai thuộc B tạo thành một phép thử hai giai đoạn với $a$ rồi $b$ kết quả. Theo @thm:tre-product, có $a \times b$ cặp như vậy trong $m \times n$ cặp đồng khả năng. Vậy $P(\text{A, rồi B}) = \tfrac{a \times b}{m \times n} = \tfrac{a}{m} \times \tfrac{b}{n} = P(\text{A}) \times P(\text{B})$.
:::

Ở hội chợ của trường, $P(\text{mặt ngửa, rồi màu đỏ}) = \tfrac{1}{2} \times \tfrac{1}{3} = \tfrac{1}{6}$, như bảng ở @fig:tre-opening đã cho thấy. Với hai con xúc xắc, $P(\text{hai số 6}) = \tfrac{1}{6} \times \tfrac{1}{6} = \tfrac{1}{36}$, và $P(\text{hai số chẵn}) = \tfrac{1}{2} \times \tfrac{1}{2} = \tfrac{1}{4}$.

Quy tắc này cũng giải thích phép mô phỏng các quả phạt đền của Leo ở Chương 8. @fig:tre-penalties cho thấy sơ đồ cây của hai quả phạt đền, cùng với các cặp chữ số từ 00 đến 99 cho mỗi đường đi.

::: figure fig:tre-penalties {fig=s13-tre-penalties width=0.9}
Hai quả phạt đền, mỗi quả là một bàn thắng G với xác suất 0.7 và một quả sút trượt M với xác suất 0.3. Một bàn thắng là một trong 7 chữ số từ 0 đến 6. Các lá đếm các cặp chữ số: 49 cho GG, 21 cho GM, 21 cho MG và 9 cho MM, tổng cộng 100.
:::

::: example ex:tre-two-goals (Hai bàn thắng)
100 cặp chữ số là đồng khả năng. Một bàn thắng là một trong 7 chữ số, nên GG là một trong $7 \times 7 = 49$ cặp, và $P(\text{GG}) = \tfrac{49}{100} = 0.7 \times 0.7 = 0.49$. Đúng một bàn thắng là GM hoặc MG, với $21 + 21 = 42$ cặp, nên xác suất của nó là 0.42. Kiểm tra: $0.49 + 0.42 + 0.09 = 1$.
:::

::: example ex:tre-no-multiply (Một phản ví dụ: không hoàn lại)
Một túi có 2 thẻ đỏ và 1 thẻ xanh lam, và Mai lấy hai thẻ không hoàn lại. Leo nhân: $P(\text{đỏ}) \times P(\text{đỏ}) = \tfrac{2}{3} \times \tfrac{2}{3} = \tfrac{4}{9}$. Nhưng @ex:tre-bag đã tìm được $\tfrac{1}{3}$. Không áp dụng được @prop:tre-multiply, vì giai đoạn thứ hai phụ thuộc vào giai đoạn thứ nhất. Sau một thẻ đỏ, chỉ 1 trong 2 thẻ còn lại là thẻ đỏ.
:::

::: check chk:tre-product
1. Một quán cà phê có 4 loại bánh mì kẹp và 3 loại đồ uống. Có bao nhiêu cách chọn một bánh mì kẹp và một đồ uống?
2. Tìm xác suất được mặt ngửa rồi số 5, với một đồng xu và một con xúc xắc.
3. Leo sút thành công một quả phạt đền với xác suất 0.7. Tìm xác suất để bạn ấy sút trượt hai quả phạt đền.
4. Một vòng quay có 5 phần bằng nhau, 2 phần trong đó màu đỏ. Quay nó hai lần. Tìm xác suất được màu đỏ cả hai lần.
:::

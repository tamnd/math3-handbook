---
title: Hai điều kiện cùng lúc
source: content/S14-linear-functions/06-two-conditions/01-tcs-systems.md
source_hash: "2c71f2af"
translator: agent
reviewed_by: ""
---

Một trường học mua 40 vé xem kịch. Một vé học sinh giá 4, và một vé người lớn giá 7. Trường trả tất cả 196. Trường đã mua bao nhiêu vé mỗi loại? Có hai ẩn và hai dữ kiện. Trong mục này, ta viết các dữ kiện thành hai phương trình, và tìm cặp số làm cho cả hai phương trình đúng.

## Hệ phương trình và nghiệm của hệ

Một dữ kiện về hai ẩn là một [[linear-equation-in-two-variables|phương trình bậc nhất hai ẩn]], và nó có nhiều nghiệm. Với các đồng xu của Mai, dữ kiện “10 đồng xu” là $x + y = 10$. Các cặp $(0, 10)$, $(1, 9)$, $(2, 8)$, và cứ thế, đều là nghiệm. Một dữ kiện thứ hai chọn ra một cặp trong số đó.

::: definition def:tcs-system (Hệ phương trình) {lean="none: the school name for a finite list of equations in the same unknowns that must hold at the same time, and for a tuple of values that satisfies every equation of the list"}
Một **hệ phương trình** là một danh sách các phương trình với cùng các ẩn, mà tất cả phải đúng cùng lúc. Một **nghiệm của hệ** là một cách chọn giá trị cho các ẩn làm cho mọi phương trình của hệ đều đúng.
:::

Trong chương này, một hệ có hai phương trình bậc nhất với các ẩn $x$ và $y$. Khi đó một nghiệm là một cặp $(x, y)$, và ta có thể vẽ nó thành một điểm. Ta viết hai phương trình cạnh nhau, như
$$x + y = 10, \qquad 2x + 5y = 32.$$
Giải một hệ là tìm tất cả các nghiệm của nó.

::: example ex:tcs-check (Một nghiệm)
Cặp $(6, 4)$ là một nghiệm của hệ $x + y = 10$, $2x + 5y = 32$. Thay $x = 6$ và $y = 4$ vào mỗi phương trình. Phương trình thứ nhất cho $6 + 4 = 10$, đúng. Phương trình thứ hai cho $2 \times 6 + 5 \times 4 = 12 + 20 = 32$, cũng đúng.
:::

::: example ex:tcs-not-solution (Hai phản ví dụ)
Cặp $(5, 5)$ không phải là nghiệm của cùng hệ đó. Nó qua được phép thử thứ nhất, vì $5 + 5 = 10$. Nhưng $2 \times 5 + 5 \times 5 = 35$, không phải 32. Cặp $(1, 6)$ cũng không phải là nghiệm. Nó qua được phép thử thứ hai, vì $2 + 30 = 32$, nhưng $1 + 6 = 7$, không phải 10. Một nghiệm phải qua được cả hai phép thử.
:::

## Giải bằng bảng

Khi một phương trình là $x + y = s$, một bảng sẽ tìm ra nghiệm. Với các đồng xu của Mai, hãy liệt kê các cặp có $x + y = 10$, và tính giá trị $2x + 5y$ của mỗi cặp.

| $x$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $y$ | 10 | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| $2x + 5y$ | 50 | 47 | 44 | 41 | 38 | 35 | 32 | 29 | 26 | 23 | 20 |

Giá trị 32 xuất hiện một lần, với $(6, 4)$. Dòng cuối có một quy luật: mỗi bước sang phải bớt đi 3. Một bước đổi một đồng 5 thành một đồng 2, nên giá trị giảm $5 - 2 = 3$. @fig:tcs-steps cho thấy cùng các bước đó trên đường thẳng $x + y = 10$.

::: figure fig:tcs-steps {fig=s14-tcs-steps width=0.6}
Các cặp số tự nhiên có $x + y = 10$, là các chấm trên đường thẳng. Cạnh mỗi chấm là giá trị $2x + 5y$ của nó. Từ một chấm đến chấm tiếp theo, giá trị giảm 3, nên giá trị 32 chỉ xuất hiện tại một chấm, $(6, 4)$.
:::

Quy luật này đúng với mọi hệ thuộc loại này. Điều đó cho ta một cách ngắn để giải hệ.

::: proposition prop:tcs-steps (Các hệ có x + y = s)
Cho $a$, $b$, $c$ và $s$ là các số với $a \neq b$. Hệ
$$x + y = s, \qquad ax + by = c$$
có đúng một nghiệm. Nghiệm đó là
$$x = \frac{c - bs}{a - b}, \qquad y = s - x.$$
:::

::: proof
Một cặp $(x, y)$ là nghiệm của phương trình thứ nhất khi và chỉ khi $y = s - x$. Với một cặp như vậy,
$$ax + by = ax + b(s - x) = (a - b)x + bs.$$
Vậy cặp đó là nghiệm của hệ khi và chỉ khi $y = s - x$ và $(a - b)x + bs = c$. Điều kiện thứ hai là một phương trình bậc nhất một ẩn. Vì $a - b \neq 0$, nó có đúng một nghiệm, $x = \frac{c - bs}{a - b}$, như trong S11. Khi đó $y = s - x$ cho một giá trị của $y$. Vậy hệ có đúng một nghiệm.
:::

Phép chứng minh cũng giải thích bảng. Khi $x$ tăng 1, giá trị $(a - b)x + bs$ thay đổi một lượng $a - b$, như nhau ở mỗi bước. Giá trị $bs$ là chỗ bắt đầu của bảng, tại $x = 0$. Chương 7 biến ý tưởng của phép chứng minh này thành một phương pháp cho mọi hệ.

::: example ex:tcs-tickets (Vé xem kịch)
Trường mua 40 vé, giá 4 cho một học sinh và 7 cho một người lớn, và trả 196. Tìm số vé mỗi loại.

Bước 1. Đặt tên các ẩn. Gọi $x$ là số vé học sinh và $y$ là số vé người lớn.

Bước 2. Viết một phương trình cho mỗi dữ kiện: $x + y = 40$ và $4x + 7y = 196$.

Bước 3. Suy nghĩ với bảng. Nếu cả 40 vé đều là vé học sinh, chúng sẽ có giá $4 \times 40 = 160$. Mỗi vé người lớn thay cho một vé học sinh thêm vào $7 - 4 = 3$. Trường đã trả nhiều hơn $196 - 160 = 36$, nên có $36 \div 3 = 12$ vé người lớn.

Bước 4. Dùng @prop:tcs-steps để xác nhận: $x = \frac{196 - 7 \times 40}{4 - 7} = \frac{-84}{-3} = 28$, và $y = 40 - 28 = 12$.

Bước 5. Kiểm tra trong cả hai phương trình: $28 + 12 = 40$ và $4 \times 28 + 7 \times 12 = 112 + 84 = 196$. Trường đã mua 28 vé học sinh và 12 vé người lớn.
:::

Khi $a = b$, mệnh đề không áp dụng được. Khi đó $ax + by = a(x + y) = as$ với mọi cặp có $x + y = s$. Nếu $c = as$, mọi cặp của đường thẳng thứ nhất đều là nghiệm của hệ. Nếu $c \neq as$, không cặp nào là nghiệm. Mục 3 nghiên cứu hai trường hợp này.

::: pitfall pit:tcs-one-test (Một phép thử là chưa đủ)
Lan nói rằng $(1, 6)$ là nghiệm của hệ của Mai, vì $2 \times 1 + 5 \times 6 = 32$. Bạn ấy chỉ kiểm tra phương trình thứ hai. Phương trình thứ nhất không đúng: $1 + 6 = 7$, không phải 10. Hãy luôn thay cặp số vào mọi phương trình của hệ. Một cặp qua được một phép thử là nghiệm của phương trình đó, không phải của hệ.
:::

::: check chk:tcs-systems
1. Cặp nào trong các cặp $(3, 4)$, $(4, 3)$, $(5, 2)$ và $(8, -1)$ là nghiệm của hệ $x + y = 7$, $x - y = 1$?
2. Hai số có tổng là 20 và hiệu là 6. Viết một hệ cho chúng, và tìm hai số đó.
3. Hoa có 12 đồng xu loại 1 và loại 2, tất cả có giá trị 19. Viết một hệ, và dùng @prop:tcs-steps để tìm số đồng xu mỗi loại.
4. Giải thích vì sao hệ $x + y = 5$, $3x + 3y = 15$ có nhiều hơn một nghiệm.
:::

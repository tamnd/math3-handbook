---
title: Mô hình thanh cho các bài toán
source: content/S11-expressions-and-equations/09-word-problems/02-bar-models-for-problems.md
source_hash: "098e9ece"
translator: agent
reviewed_by: ""
---

Ở Chương 2, bạn đã vẽ [[bar-model|mô hình thanh]] cho các biểu thức. Mô hình thanh cũng giúp ở Bước 2, khi bạn viết phương trình. Vẽ một thanh cho ẩn. Vẽ các lượng khác từ thanh đó, với độ dài bằng nhau cho các lượng bằng nhau. Rồi đọc ra phương trình.

## Tuổi

Tuổi của Mia gấp 3 lần tuổi của Leo. Tổng số tuổi của hai bạn là 32. Mỗi bạn bao nhiêu tuổi? @fig:wor-ages vẽ hai số tuổi đúng tỉ lệ.

::: figure fig:wor-ages {fig=s11-wor-ages width=0.7}
Tuổi của Leo là một thanh, còn tuổi của Mia là ba thanh như thế. Bốn thanh gộp lại là 32 tuổi.
:::

::: example ex:wor-ages (Mia và Leo)
Bước 1. Gọi $\ell$ là tuổi của Leo, tính bằng năm. Khi đó tuổi của Mia là $3\ell$ năm.

Bước 2. Các thanh cho phương trình $\ell + 3\ell = 32$, tức là $4\ell = 32$.

Bước 3. Chia cho 4: $\ell = 8$.

Bước 4. Leo 8 tuổi và Mia 24 tuổi. Thử lại: $24 = 3 \cdot 8$ và $8 + 24 = 32$.
:::

## Tổng và hiệu

Hai số có tổng là 50, và số lớn hơn số nhỏ 14. Hai số đó là bao nhiêu? Euler đặt một bài toán loại này đầu tiên trong danh sách bài toán của ông [@euler1984, Part I, Section IV, Chapter III]. @fig:wor-sum-diff vẽ các thanh.

::: figure fig:wor-sum-diff {fig=s11-wor-sum-diff width=0.7}
Thanh lớn là thanh nhỏ thêm 14. Nếu bạn cắt bỏ phần 14, còn lại hai thanh bằng nhau, và chúng bằng $50 - 14 = 36$.
:::

::: example ex:wor-sum-diff (Hai số biết tổng và hiệu)
Bước 1. Gọi $s$ là số nhỏ. Khi đó số lớn là $s + 14$.

Bước 2. Hai thanh bằng 50, nên $s + (s + 14) = 50$, tức là $2s + 14 = 50$.

Bước 3. Trừ 14: $2s = 36$. Chia cho 2: $s = 18$.

Bước 4. Hai số là 18 và 32. Thử lại: $18 + 32 = 50$ và $32 - 18 = 14$.
:::

Các thanh cho thấy cùng các bước như phương trình. Cắt bỏ phần 14 là bước “trừ 14”, và chia đôi hai thanh bằng nhau là bước “chia cho 2”.

## Gấp đôi

Sam có số tiền gấp đôi Tia. Sam cho Tia 10 euro, và sau đó hai bạn có số tiền bằng nhau. Lúc đầu mỗi bạn có bao nhiêu tiền? Ở đây ẩn nằm ở cả hai vế của phương trình, như ở Chương 7. @fig:wor-twice vẽ các thanh trước và sau khi cho tiền.

::: figure fig:wor-twice {fig=s11-wor-twice width=0.85}
(a) Trước: Sam có hai thanh và Tia có một thanh. (b) Sau: Sam lấy 10 euro từ thanh thứ hai cho Tia. Bây giờ hai hàng bằng nhau, nên thanh thứ hai của Sam gồm hai đoạn 10.
:::

::: example ex:wor-twice (Sam và Tia)
Bước 1. Gọi $t$ là số tiền của Tia, tính bằng euro. Khi đó Sam có $2t$ euro.

Bước 2. Sau khi cho, Sam có $2t - 10$ euro và Tia có $t + 10$ euro. Hai số này bằng nhau, nên mô hình là $2t - 10 = t + 10$.

Bước 3. Trừ $t$ ở hai vế: $t - 10 = 10$. Cộng 10: $t = 20$.

Bước 4. Tia có 20 euro và Sam có 40 euro. Thử lại: sau khi cho, Sam có 30 euro và Tia có 30 euro.
:::

Hình vẽ cho đáp số mà không cần phương trình. Ở hình (b), thanh thứ hai của Sam dài bằng thanh của Tia, nên nó là $t$. Nó cũng gồm hai đoạn 10. Vậy $t = 20$.

Một mô hình thanh vẽ không đúng tỉ lệ có thể làm bạn hiểu sai. Nếu bạn vẽ thanh của Mia ngắn hơn thanh của Leo, hình vẽ nói rằng Mia ít tuổi hơn, và bạn có thể viết nhầm $\ell = 3m$. Hãy vẽ các thanh theo đúng thứ tự lớn nhỏ trước khi đọc ra phương trình.

::: pitfall pit:wor-more-than (Đọc “nhiều hơn” và “gấp mấy lần” theo đúng chiều)
“Ana có nhiều hơn Ben 5 euro” nghĩa là $a = b + 5$, không phải $b = a + 5$. “Tuổi của Mia gấp 3 lần tuổi của Leo” nghĩa là $m = 3\ell$, không phải $\ell = 3m$. Để kiểm tra phương trình, hãy thay một số nhỏ vào. Nếu Leo 1 tuổi thì Mia 3 tuổi, và $m = 3\ell$ cho $3 = 3 \cdot 1$. Phương trình kia cho $1 = 3 \cdot 3$, là sai.
:::

::: check chk:wor-bars
1. Số nhãn dán của Kim gấp 4 lần số nhãn dán của Lou. Hai bạn có tất cả 45 nhãn dán. Hãy vẽ các thanh và tìm hai số đó.
2. Hai số có tổng là 30, và số này lớn hơn số kia 6. Tìm hai số đó.
3. Trong một lớp, số bạn nữ nhiều hơn số bạn nam là 7. Với $g$ bạn nữ và $b$ bạn nam, phương trình nào đúng: $g = b + 7$ hay $b = g + 7$?
:::

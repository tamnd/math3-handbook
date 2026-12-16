---
title: "Mặt, cạnh và đỉnh"
source: content/S7-shapes-area-and-volume/11-nets-and-surface-area/01-nets-faces-edges-vertices.md
source_hash: "bf122f05"
translator: agent
reviewed_by: ""
---


Một cái hộp, một con xúc xắc và một cái lều có các mặt phẳng. Trong mục này, bạn học tên gọi cho các đường và các góc của những khối hình này, và bạn đếm chúng.

## Các phần của một khối hình

Hãy nhìn khối lập phương ở @fig:nets-parts. Mỗi mặt là một hình vuông. Hai mặt gặp nhau dọc theo một đường. Đường này là một **cạnh** của khối hình. Ba cạnh gặp nhau ở một góc của khối lập phương. Một góc của khối hình là một **đỉnh**.

::: figure fig:nets-parts {fig=s7-nets-parts width=0.45}
Một khối lập phương với một mặt được tô màu, một cạnh được vẽ đậm và một đỉnh được đánh dấu bằng một chấm. Các nét đứt là các cạnh ở phía sau, mà bạn không nhìn thấy.
:::

Trong hình vẽ một khối hình, ta không nhìn thấy phía sau của nó. Ta vẽ các cạnh ở phía sau bằng nét đứt, để có thể đếm chúng.

::: example ex:nets-count-cube (Đếm các phần của một khối lập phương)
Một khối lập phương có 6 mặt: mặt trên, mặt dưới, mặt trước, mặt sau, mặt trái và mặt phải. Nó có 4 đỉnh ở trên và 4 đỉnh ở dưới, nên nó có 8 đỉnh. Nó có 4 cạnh quanh mặt trên, 4 cạnh quanh mặt dưới và 4 cạnh chạy dọc lên các mặt bên, nên nó có 12 cạnh.
:::

Một hình hộp có cùng các phần như một khối lập phương. Các mặt của nó là hình chữ nhật, và không nhất thiết đều là hình vuông. Một hình hộp cũng có 6 mặt, 8 đỉnh và 12 cạnh.

::: pitfall pit:nets-count-twice (Đừng đếm một cạnh hai lần)
Ben đếm các cạnh của khối lập phương theo từng mặt. Mỗi mặt có 4 cạnh, và $6 \times 4 = 24$. Nhưng mỗi cạnh nằm trên hai mặt, nên bạn ấy đếm mỗi cạnh hai lần. Số đúng là $24 \div 2 = 12$. Để đếm các cạnh, hãy đi quanh mặt trên, rồi quanh mặt dưới, rồi dọc lên các mặt bên.
:::

## Hình lăng trụ và hình chóp

@fig:nets-solids cho thấy thêm những khối hình có mặt phẳng. Hãy nhìn hai khối đầu tiên. Mỗi khối có hai mặt là cùng một đa giác, mỗi đầu một mặt. Các mặt còn lại là những hình chữ nhật nối hai đầu với nhau. Một khối hình như vậy là một **hình lăng trụ**. Một hình hộp là một hình lăng trụ có hình chữ nhật ở hai đầu. Một cái lều và một thanh sô-cô-la có hình tam giác ở mỗi đầu là những hình lăng trụ tam giác.

Bây giờ hãy nhìn hai khối cuối. Mỗi khối có một mặt ở dưới, và mọi mặt khác của nó là những hình tam giác gặp nhau tại một đỉnh ở trên cùng. Một khối hình như vậy là một **hình chóp**. Các kim tự tháp ở Ai Cập có một hình vuông ở dưới, nên mỗi kim tự tháp là một hình chóp đáy vuông.

::: figure fig:nets-solids {fig=s7-nets-solids width=1}
Bốn khối hình có mặt phẳng. (a) Một hình lăng trụ tam giác. (b) Một hình lăng trụ lục giác, có một hình lục giác ở mỗi đầu. (c) Một hình chóp đáy vuông. (d) Một hình chóp tam giác.
:::

Ta gọi tên một hình lăng trụ hay một hình chóp theo hình dạng của đầu nó, hoặc của mặt dưới của nó: hình lăng trụ tam giác, hình lăng trụ lục giác, hình chóp đáy vuông. Khối trụ không phải là hình lăng trụ và khối nón không phải là hình chóp, vì chúng có một mặt cong.

## Một bảng số đếm

Hãy đếm các mặt, các đỉnh và các cạnh của những khối hình ở @fig:nets-solids. Hãy dùng cả các cạnh nét đứt. Bảng sau cho các số đếm.

| Khối hình | Mặt | Đỉnh | Cạnh |
| --- | --- | --- | --- |
| khối lập phương | 6 | 8 | 12 |
| hình lăng trụ tam giác | 5 | 6 | 9 |
| hình lăng trụ lục giác | 8 | 12 | 18 |
| hình chóp đáy vuông | 5 | 5 | 8 |
| hình chóp tam giác | 4 | 4 | 6 |

Với một hình lăng trụ, có một cách đếm nhanh. Giả sử đầu của hình lăng trụ là một đa giác có $n$ cạnh.

::: proposition prop:nets-prism (Các phần của một hình lăng trụ)
Một hình lăng trụ có hai đầu là đa giác $n$ cạnh thì có $n + 2$ mặt, $2 \times n$ đỉnh và $3 \times n$ cạnh.
:::

::: proof (Vì sao lại như vậy)
Mỗi cạnh của đầu có một hình chữ nhật, nên có $n$ hình chữ nhật. Thêm hai đầu nữa, có $n + 2$ mặt. Mỗi đầu có $n$ đỉnh, và hình lăng trụ không có đỉnh nào khác, nên nó có $2 \times n$ đỉnh. Mỗi đầu có $n$ cạnh. Còn có một cạnh đi từ mỗi đỉnh của đầu trước tới đỉnh nằm phía sau nó, nên có thêm $n$ cạnh. Tổng cộng là $n + n + n = 3 \times n$ cạnh.
:::

Với hình lăng trụ lục giác, $n = 6$. Nó có $6 + 2 = 8$ mặt, 12 đỉnh và 18 cạnh, như trong bảng. Tương tự, một hình chóp có mặt dưới là đa giác $n$ cạnh thì có $n + 1$ mặt, $n + 1$ đỉnh và $2 \times n$ cạnh. Phép chứng minh nằm trong phần bài tập.

## Một quy luật cần tìm

Lấy số mặt ở một hàng của bảng. Cộng thêm số đỉnh, rồi trừ đi số cạnh. Với khối lập phương, $6 + 8 - 12 = 2$. Với hình chóp đáy vuông, $5 + 5 - 8 = 2$. Hãy thử các hàng khác. Lần nào bạn cũng được 2.

Điều này đúng với mọi khối hình có các mặt phẳng và không có lỗ thủng. Nhà toán học Leonhard Euler đã viết về nó năm 1750, và nó được gọi là công thức Euler [@richeson2008]. Ta không chứng minh nó trong cuốn sách này, nhưng bạn có thể dùng nó để kiểm tra một phép đếm. Nếu bạn đếm các phần của một khối hình và kết quả không phải là 2, hãy đếm lại.

::: check chk:nets-parts
1. Một hình lăng trụ tam giác có bao nhiêu mặt, bao nhiêu đỉnh và bao nhiêu cạnh? Hãy kiểm tra đáp số bằng công thức Euler.
2. Một hình lăng trụ có hai đầu là đa giác 5 cạnh. Nó có bao nhiêu mặt, bao nhiêu đỉnh và bao nhiêu cạnh?
3. Một hình chóp có mặt dưới là đa giác 8 cạnh. Nó có bao nhiêu mặt?
4. Kim nói rằng một hình hộp có 6 mặt, 8 đỉnh và 14 cạnh. Hãy dùng công thức Euler để chỉ ra rằng bạn ấy sai.
:::

---
title: "Nơi các chiều khác nhau"
source: content/G27-dimension-and-continua/05-inductive-dimensions/08-indd-differ.md
source_hash: "47bd9987"
translator: agent
reviewed_by: ""
---

Bên ngoài các không gian mêtric khả li, ba chiều có thể khác nhau. Mục này chỉ phát biểu một số kết quả đã biết, không chứng minh, và nêu tên các bài báo nơi ta tìm thấy chúng.

## Các không gian mêtric

Với các không gian mêtric không khả li, Katětov và Morita đã chứng minh độc lập với nhau rằng $\operatorname{Ind} X = \dim X$ [@katetov1952; @morita1954]. Cuốn sách này không trình bày chứng minh của họ.

Chiều quy nạp nhỏ có thể nhỏ hơn. Roy đã dựng một không gian mêtric $X$ với $\operatorname{ind} X = 0$ và $\operatorname{Ind} X = 1$ [@roy1968]. Theo định lý của Katětov và Morita, cũng có $\dim X = 1$. Vậy @thm:indd-coincidence cần tính khả li. Với không gian của Roy, con đường chứng minh ấy đã hỏng ngay ở chiều 0: phần 3 của @prop:indd-zero, phần cho $\operatorname{Ind} X \le 0$ từ $\operatorname{ind} X \le 0$, dùng tính chất Lindelöf.

## Các không gian chuẩn tắc và các không gian compact

Với các không gian chuẩn tắc, Dowker đã đưa ra một ví dụ với $\operatorname{ind} X = 0$ và $\operatorname{Ind} X = 1$ [@dowker1955]. Vậy bất đẳng thức của @prop:indd-ind-le-ind có thể là ngặt với các không gian chuẩn tắc.

Các không gian Hausdorff compact là chuẩn tắc, nhưng chúng cũng không hành xử như các không gian mêtric compact. Lokucievskii đã dựng một không gian Hausdorff compact là hợp của hai không gian con đóng có chiều nhỏ hơn, nên định lý tổng không đúng ở đó với $\operatorname{ind}$ và $\operatorname{Ind}$. Filippov đã dựng những không gian Hausdorff compact với $\operatorname{ind} X \ne \operatorname{Ind} X$. Ta chỉ nêu tên các kết quả này bằng lời, vì ta chưa mở các bài báo ấy.

Mặt phẳng Sorgenfrey của @ex:indd-sorgenfrey-plane thậm chí không chuẩn tắc. Nó có $\operatorname{ind} = 0$, còn $\operatorname{Ind}$ và $\dim$ không được định nghĩa cho nó trong cuốn sách này.

## Một bảng

| Không gian | $\operatorname{ind}$ | $\operatorname{Ind}$ | $\dim$ | Nguồn |
|---|---|---|---|---|
| mêtric khả li | $n$ | $n$ | $n$ | @thm:indd-coincidence |
| không gian Erdős $E$ | $1$ | $1$ | $1$ | @prop:indd-erdos |
| không gian của Roy | $0$ | $1$ | $1$ | [@roy1968] |
| không gian của Dowker | $0$ | $1$ |  | [@dowker1955] |
| mặt phẳng Sorgenfrey | $0$ | không được định nghĩa | không được định nghĩa | @ex:indd-sorgenfrey-plane |

Một ô trống là một giá trị mà ta không phát biểu.

::: check chk:indd-differ
1. Vì sao không gian của Roy không thể khả li?
2. Kết quả nào của chương này cho thấy một không gian chuẩn tắc với $\operatorname{Ind} X = 0$ có $\operatorname{ind} X = 0$?
:::

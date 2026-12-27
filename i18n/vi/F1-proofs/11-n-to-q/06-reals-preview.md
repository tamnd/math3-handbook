---
title: Số thực phải làm được gì
source: content/F1-proofs/11-n-to-q/06-reals-preview.md
source_hash: "a22df1c9"
translator: agent
reviewed_by: ""
---

Mỗi bước của chương này thêm các số để sửa một khiếm khuyết. Số nguyên sửa phép trừ, và số hữu tỉ sửa phép chia. @prop:rationals-gap cho thấy khiếm khuyết của $\mathbb{Q}$: một số tập bị chặn trên không có cận trên nhỏ nhất. Số thực sửa khiếm khuyết này. Mục này liệt kê những gì chúng phải làm được. Số thực được trình bày chính thức ở Chương 1 của N1, chương này lấy danh sách làm các tiên đề và rút ra các hệ quả.

## Danh sách

Ta muốn một tập $\mathbb{R}$ chứa $\mathbb{Q}$, với một phép cộng, một phép nhân và một thứ tự khớp với các phép toán và thứ tự của $\mathbb{Q}$ trên các số hữu tỉ, sao cho:

1. $\mathbb{R}$ là một trường: các quy tắc của @prop:rat-pair-field-ops đúng;
2. $\mathbb{R}$ là một trường sắp thứ tự: thứ tự là toàn phần, và nó tương thích với phép cộng và với phép nhân với các số dương;
3. $\mathbb{R}$ đầy đủ: mỗi tập con khác rỗng của $\mathbb{R}$ bị chặn trên đều có một cận trên nhỏ nhất trong $\mathbb{R}$.

Các số hữu tỉ có tính chất 1 và 2 nhưng không có tính chất 3. Trong $\mathbb{R}$, tập $A$ của @sec:gaps-in-q có một cận trên nhỏ nhất $b$, và N1 chứng minh rằng $b^2 = 2$. Vậy $\sqrt2$ tồn tại như một số thực. N1 cũng phát biểu rằng ba tính chất này xác định $\mathbb{R}$ (@prop:reals-unique-field): hai trường sắp thứ tự đầy đủ là như nhau, sai khác một song ánh giữ nguyên các phép toán và thứ tự.

## Hai cách xây dựng ℝ

N1 phác thảo hai cách xây dựng một trường sắp thứ tự đầy đủ từ $\mathbb{Q}$ (@sec:constructions-of-r), và cả hai đều dùng các công cụ của tập này.

Một lát cắt Dedekind (@def:reals-dedekind-cut) là một tập khác rỗng các số hữu tỉ, không phải toàn bộ $\mathbb{Q}$, chứa mọi số hữu tỉ nhỏ hơn một phần tử bất kỳ của nó và không có phần tử lớn nhất. Tập $A$ cùng với các số hữu tỉ âm là một lát cắt, và nó đại diện cho $\sqrt2$. Một số thực là một lát cắt, thứ tự là quan hệ bao hàm giữa các tập, và cận trên nhỏ nhất của một tập các lát cắt là hợp của chúng. Vậy các số thực là các tập số hữu tỉ, và tính đầy đủ đến từ phép hợp của Chương 4.

Một dãy Cauchy các số hữu tỉ là một dãy có các số hạng tiến lại gần nhau, như hai chuỗi của @fig:rationals-gap. Hai dãy như vậy tương đương khi hiệu của chúng dần tới 0, và một số thực là một lớp tương đương. Vậy các số thực là một tập thương, được xây dựng theo cùng phương pháp như $\mathbb{Z}$ và $\mathbb{Q}$ trong chương này.

Các số thập phân vô hạn là một mô hình thứ ba, gần với trường phổ thông. Phép chia dài cho mỗi số hữu tỉ một khai triển thập phân, và một số thập phân vô hạn gọi tên số thực mà $n$ chữ số đầu tiên của nó tiến tới. Ở đây cũng có một quan hệ tương đương: $0.4999\ldots$ và $0.5000\ldots$ gọi tên cùng một số thực, vì chúng sai khác nhau ít hơn $10^{-n}$ với mỗi $n$.

## Cái giá của mỗi bước

Mỗi hệ mới được thêm một tính chất và mất một tính chất. $\mathbb{Z}$ được thêm phép trừ và mất nguyên lý sắp thứ tự tốt: tập các số nguyên âm không có phần tử nhỏ nhất. $\mathbb{Q}$ được thêm phép chia và mất tính rời rạc: không có số hữu tỉ nào là số liền sau $x$. $\mathbb{R}$ được thêm tính đầy đủ và mất tính đếm được: theo Chương 10, $\mathbb{N}$, $\mathbb{Z}$ và $\mathbb{Q}$ là đếm được, còn $\mathbb{R}$ thì không. Thêm một bước nữa, sang số phức của S23, ta được một căn bậc hai của $-1$ và mất thứ tự: không có thứ tự toàn phần nào trên $\mathbb{C}$ tương thích với các phép toán của nó.

::: check chk:nq-reals
1. Tính chất nào trong ba tính chất của danh sách không đúng với $\mathbb{Q}$, và tập nào cho thấy điều đó?
2. Lát cắt Dedekind nào là số hữu tỉ $\frac12$?
3. Giải thích vì sao $0.999\ldots$ và $1$ gọi tên cùng một số thực.
:::

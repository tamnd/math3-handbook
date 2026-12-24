---
title: "Một thị trấn có luật lệ"
source: content/D7-extremal-combinatorics/08-linear-algebra-method/01-ldim-opening.md
source_hash: "df5bd4fe"
translator: agent
reviewed_by: ""
---

## Luật lẻ

Gọi $1, \dots, 6$ là những người của thị trấn. Theo luật lẻ, ta dễ tìm một danh sách gồm sáu câu lạc bộ: mỗi người là một câu lạc bộ có một thành viên. Mọi kích thước bằng 1, và hai câu lạc bộ không có thành viên chung. Các câu lạc bộ ở bên trái của @fig:ldim-opening lớn hơn. Đó là sáu tập có năm thành viên. Hai tập trong số đó có bốn thành viên chung, nên luật lại được thỏa mãn.

Có thể có bảy câu lạc bộ không? Tìm bằng tay thì lâu, vì có 32 tập có kích thước lẻ. Ta cần một lý do đúng cho mọi tập cùng một lúc.

Hãy viết một câu lạc bộ $S$ thành một hàng gồm sáu số. Phần tử ở vị trí $i$ bằng 1 nếu $i$ là thành viên của $S$, và bằng 0 nếu không. Với hai câu lạc bộ $S$ và $T$, hãy nhân hai hàng theo từng vị trí rồi cộng lại. Một tích bằng 1 đúng khi người đó ở trong cả hai câu lạc bộ. Vậy tổng bằng $\lvert S \cap T \rvert$. Với $S = T$, tổng này là $\lvert S \rvert$.

Bây giờ ta chỉ phân biệt chẵn và lẻ, nên $1 + 1 = 0$. Khi đó luật lẻ nói rằng tích của một hàng với chính nó bằng 1, và tích của hai hàng khác nhau bằng 0. Đó là các quy tắc của một danh sách vectơ đơn vị đôi một vuông góc. Trong một không gian thực có sáu tọa độ, có không quá sáu vectơ như vậy. Mục tiếp theo cho thấy điều này vẫn đúng khi ta đếm modulo 2, và cho cận $n$ với $n$ người.

## Luật chẵn

Theo luật chẵn, mỗi hàng có tích với chính nó bằng 0. Không vectơ thực khác không nào có tính chất này, nhưng trên $\mathbb{F}_2$ điều đó là bình thường. Hãy ghép sáu người thành ba cặp vợ chồng, và để hai người của mỗi cặp cùng vào một câu lạc bộ hoặc cùng không vào. Có $2^3 = 8$ câu lạc bộ như vậy, và câu lạc bộ rỗng là một trong số đó. Phần bên phải của @fig:ldim-opening cho thấy các câu lạc bộ này. Mọi kích thước và mọi giao đều chẵn.

::: example ex:ldim-six (Sáu người)
Với sáu người, luật lẻ cho phép không quá 6 câu lạc bộ, và luật chẵn cho phép không quá 8. Ta chứng minh cả hai cận trong @sec:ldim-oddtown. Các câu lạc bộ gồm những cặp vợ chồng cho thấy 8 là đạt được. Có thể thêm một câu lạc bộ nữa bên cạnh sáu tập có một thành viên không? Một câu lạc bộ mới $S$ phải có giao chẵn với mỗi tập $\{i\}$, nên $i \notin S$ với mọi $i$. Khi đó $S$ rỗng, và kích thước 0 của nó là số chẵn. Vậy danh sách này không thể dài thêm, và theo định lý, không danh sách nào khác dài hơn.
:::

Một danh sách không thể dài thêm không phải lúc nào cũng là danh sách dài nhất. Theo luật lẻ, hãy lấy hai câu lạc bộ $\{1, 2, 3, 4, 5\}$ và $\{6\}$. Một câu lạc bộ thứ ba $S$ phải có một số chẵn thành viên trong $1, \dots, 5$, và không được chứa 6. Khi đó kích thước của nó là chẵn. Vậy danh sách gồm hai câu lạc bộ này cũng không thể dài thêm. Một cận cho mọi danh sách cần một chứng minh không phụ thuộc vào cách lập danh sách.

## Các hàng cho biết điều gì

@fig:ldim-opening có hai bảng, và phương pháp của ta đọc một bảng như vậy theo hai cách. Nếu xem bảng là một danh sách các hàng, ta có một danh sách vectơ trong một không gian có số chiều bằng số người. Nếu xem bảng là một ma trận $A$, ta có tích $A A^{\mathsf T}$, và phần tử của tích này ứng với các câu lạc bộ $S$ và $T$ là $\lvert S \cap T \rvert$. Hạng của $A A^{\mathsf T}$ không quá hạng của $A$, và hạng của $A$ không quá số cột. Vậy nếu luật làm cho $A A^{\mathsf T}$ là một ma trận có hạng đầy đủ, thì số câu lạc bộ không quá số người.

Ta được chọn trường. Các số nguyên $\lvert S \cap T \rvert$ có thể được hiểu trong $\mathbb{R}$, hoặc modulo một số nguyên tố $p$. Một luật về tính chẵn lẻ đòi hỏi $\mathbb{F}_2$. Trong @sec:ldim-intersections, một luật modulo $p$ dùng số nguyên tố $p$. Cùng một ma trận có thể có hạng khác nhau trên các trường khác nhau, nên mỗi chứng minh phải nói rõ dùng trường nào.

::: check chk:ldim-opening
1. Năm câu lạc bộ của một thị trấn có năm người có các kích thước $1, 1, 1, 1, 5$. Luật lẻ có thể được thỏa mãn không?
2. Trong một thị trấn có 7 người theo luật chẵn, ba cặp vợ chồng và một người độc thân cho bao nhiêu câu lạc bộ, nếu hai người của mỗi cặp luôn đi cùng nhau?
3. Các phần tử trên đường chéo của $A A^{\mathsf T}$ là gì, với $A$ là một bảng các câu lạc bộ?
:::

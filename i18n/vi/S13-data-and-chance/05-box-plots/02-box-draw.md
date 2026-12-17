---
title: Vẽ biểu đồ hộp
source: content/S13-data-and-chance/05-box-plots/02-box-draw.md
source_hash: "678b879f"
translator: agent
reviewed_by: ""
---

Một danh sách năm con số thì ngắn, nhưng một hình vẽ còn đọc nhanh hơn. Ta vẽ bộ năm số tóm tắt phía trên một thang đo, như trong @fig:box-build. Nửa ở giữa của dữ liệu trở thành một hộp, và phần tư dưới cùng với phần tư trên cùng trở thành hai đoạn thẳng.

::: figure fig:box-build {fig=s13-box-build width=1}
Số sách của 11 học sinh. Bên dưới: biểu đồ chấm. Bên trên: biểu đồ hộp trên cùng thang đo, vẽ từ bộ năm số tóm tắt 2, 5, 8, 12, 21.
:::

## Hộp và râu

::: definition def:box-plot (Biểu đồ hộp) {lean="none: a school picture of the five-number summary above a scale"}
**Biểu đồ hộp** của dữ liệu định lượng được vẽ phía trên một thang đo từ bộ năm số tóm tắt. Một hộp đi từ $Q_1$ đến $Q_3$, với một đoạn thẳng cắt ngang hộp tại số trung vị. Hai đoạn thẳng, gọi là hai râu, đi từ hai đầu hộp đến giá trị nhỏ nhất và đến giá trị lớn nhất.
:::

Biểu đồ hộp còn được gọi là biểu đồ hộp và râu. Nó có thể nằm dọc theo thang đo, như trong sách này, hoặc đứng thẳng bên cạnh một thang đo.

::: example ex:box-draw (Vẽ biểu đồ hộp của số sách)
Vẽ biểu đồ hộp của số sách trong @ex:box-books.

Bước 1. Bộ năm số tóm tắt là 2, 5, 8, 12, 21.

Bước 2. Vẽ một thang đo bao được mọi giá trị, từ 0 đến 24, với các bước đều nhau.

Bước 3. Phía trên thang đo, vẽ một hộp từ 5 đến 12, và một đoạn thẳng cắt ngang hộp tại 8.

Bước 4. Vẽ một râu từ 2 đến đầu trái của hộp, và một râu từ đầu phải của hộp đến 21. Đặt tên cho thang đo: số sách đọc trong một năm.
:::

## Đọc biểu đồ hộp

Bốn phần của một biểu đồ hộp là râu trái, hai phần của hộp và râu phải. Mỗi phần chứa khoảng một phần tư dữ liệu. Hộp chứa khoảng một nửa dữ liệu, tức nửa ở giữa. Chiều dài của hộp là khoảng tứ phân vị. Cả biểu đồ, từ đầu mút của râu này đến đầu mút của râu kia, dài bằng khoảng biến thiên.

Các phần có thể có độ dài khác nhau. Trong @fig:box-build, râu phải, từ 12 đến 21, dài hơn râu trái, từ 2 đến 5. Cả hai râu đều ứng với khoảng một phần tư số học sinh. Râu dài cho biết các giá trị của phần tư trên cùng trải rộng, từ 12 đến 21 cuốn sách. Râu ngắn cho biết các giá trị của phần tư dưới cùng nằm sát nhau. Một biểu đồ hộp có phần bên phải dài cho thấy dữ liệu [[skewed-data|lệch]] phải.

::: example ex:box-not-bar (Một phản ví dụ: một cột cho số trung bình cộng)
Sam vẽ một cột từ 0 lên đến 9.2, số trung bình cộng của số sách. Cột này cho thấy trung tâm, nhưng không cho biết gì về độ phân tán. Nó không cho thấy các tứ phân vị, giá trị nhỏ nhất hay giá trị lớn nhất. Đó là một cột cho một con số, không phải một biểu đồ hộp.
:::

Biểu đồ hộp ngắn gọn vì nó chỉ giữ lại năm con số. Phần còn lại của dữ liệu bị mất. Vì vậy những dữ liệu khác nhau có thể cho cùng một hình vẽ.

::: proposition prop:box-same-plot (Dữ liệu khác nhau, cùng một biểu đồ hộp)
Có hai bộ dữ liệu khác nhau có cùng một biểu đồ hộp.
:::

::: proof
@fig:box-same cho thấy hai bộ dữ liệu, mỗi bộ có 11 giá trị. Dữ liệu A là 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, và dữ liệu B là 0, 2, 2, 2, 2, 5, 8, 8, 8, 8, 10. Cả hai đều có giá trị nhỏ nhất 0, số trung vị 5 ở vị trí thứ sáu và giá trị lớn nhất 10. Nửa dưới của A là 0, 1, 2, 3, 4, và nửa dưới của B là 0, 2, 2, 2, 2, nên cả hai đều có $Q_1 = 2$. Nửa trên của A là 6, 7, 8, 9, 10, và nửa trên của B là 8, 8, 8, 8, 10, nên cả hai đều có $Q_3 = 8$. Hai bộ năm số tóm tắt bằng nhau, nên hai biểu đồ hộp giống nhau.
:::

::: figure fig:box-same {fig=s13-box-same width=1}
Dữ liệu A và dữ liệu B có biểu đồ chấm khác nhau, nhưng có cùng bộ năm số tóm tắt 0, 2, 5, 8, 10, và do đó có cùng biểu đồ hộp.
:::

Dữ liệu A trải đều, còn dữ liệu B dồn thành hai đống, tại 2 và tại 8. Biểu đồ hộp không thấy được điều này. Khi hình dạng là quan trọng, hãy vẽ thêm một biểu đồ chấm hoặc một biểu đồ tần số ghép nhóm.

::: pitfall pit:box-long-part (Một phần dài hơn không chứa nhiều giá trị hơn)
Ben thấy râu phải dài của số sách và nói: “Phần lớn học sinh đọc từ 12 đến 21 cuốn sách.” Điều này sai. Mỗi phần trong bốn phần chứa khoảng một phần tư số học sinh, dù nó dài bao nhiêu. Một phần dài nghĩa là các giá trị của nó trải rộng, và một phần ngắn nghĩa là các giá trị dồn sát vào nhau.
:::

::: check chk:box-plots
1. Một biểu đồ hộp có các râu từ 12 đến 20 và từ 35 đến 50, và một hộp từ 20 đến 35 với số trung vị tại 26. Hãy cho bộ năm số tóm tắt và khoảng tứ phân vị.
2. Trong biểu đồ hộp ở câu 1, khoảng bao nhiêu phần các giá trị nằm từ 12 đến 20? Khoảng bao nhiêu phần nằm từ 20 đến 50?
3. Râu phải của một biểu đồ hộp dài gấp ba lần râu trái. Râu phải có chứa nhiều giá trị hơn không?
4. Bạn có thể đọc mốt từ một biểu đồ hộp không? Hãy dùng @fig:box-same.
:::

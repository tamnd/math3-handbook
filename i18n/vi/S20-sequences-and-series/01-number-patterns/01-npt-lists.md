---
title: "Các danh sách có thứ tự"
source: content/S20-sequences-and-series/01-number-patterns/01-npt-lists.md
source_hash: "707e535d"
translator: agent
reviewed_by: ""
---

Ở S8 bạn đã viết tiếp các mẫu số như 5, 8, 11, 14. Bạn tìm số tiếp theo bằng một [[step-rule]], và một số ở xa bằng một [[general-rule]]. Trong cuốn sách này ta nghiên cứu chính những danh sách như vậy. Ta đặt cho chúng một cái tên, một ký hiệu và một nghĩa chính xác.

## Dãy số và số hạng

Các số chính phương 1, 4, 9, 16, 25 đến theo một thứ tự cố định. Số thứ nhất là 1, số thứ hai là 4, và số thứ năm là 25. Một danh sách các số theo một thứ tự cố định, có số thứ nhất, số thứ hai, và cứ thế tiếp tục, là một **dãy số**. Các số trong danh sách là các **số hạng của dãy số**.

::: definition def:npt-sequence (Dãy số)
Một dãy số là một danh sách các số theo một thứ tự cố định: một số hạng thứ nhất, một số hạng thứ hai, một số hạng thứ ba, và cứ thế tiếp tục. Ta viết $a_1$ cho số hạng thứ nhất, $a_2$ cho số hạng thứ hai, và $a_n$ cho số hạng ở vị trí $n$. Số $n$ là chỉ số của số hạng. Ta viết cả dãy số là $(a_n)$, hoặc là $a_1, a_2, a_3, \dots$.
:::

Đọc $a_n$ là “a chỉ số n”. Các dãy số khác dùng các chữ cái khác, như $b_n$ hay $c_n$. Chỉ số cho biết vị trí, và số hạng là số ở vị trí đó. Với các số chính phương, $a_5 = 25$: chỉ số là 5 và số hạng là 25.

Một dãy số có thể dừng lại, hoặc có thể kéo dài mãi mãi. Dãy số 2, 4, 6, 8, 10 có năm số hạng và dừng lại. Đó là một dãy số hữu hạn. Dãy số 2, 4, 6, 8, ... gồm mọi số chẵn không có số hạng cuối cùng. Đó là một dãy số vô hạn. Ba dấu chấm có nghĩa là “và cứ thế tiếp tục theo cùng một cách”, và người đọc phải biết cách đó. Với một dãy số vô hạn, ta cần một quy tắc cho mọi số hạng.

Thứ tự của các số hạng là một phần của dãy số. Hai dãy số 1, 2, 3 và 3, 2, 1 có cùng các số, nhưng chúng là hai dãy số khác nhau, vì số hạng thứ nhất của chúng khác nhau. Một số cũng có thể xuất hiện lại. Dãy số 1, 0, 1, 0, 1, 0, ... có vô hạn số hạng, nhưng chỉ có hai số khác nhau.

::: example ex:npt-kinds (Nhiều loại dãy số)
1. Các số lẻ 1, 3, 5, 7, 9, ... là một dãy số vô hạn với $a_1 = 1$ và $a_4 = 7$.
2. Các chữ số thập phân của $\frac17 = 0.142857142857\ldots$ tạo nên dãy số 1, 4, 2, 8, 5, 7, 1, 4, 2, ... Ở đây $a_7 = a_1 = 1$, và sáu chữ số này lặp lại mãi.
3. Sara ghi nhiệt độ cao nhất của mỗi ngày trong một tuần: 21, 23, 22, 19, 18, 20, 24. Đây là một dãy số hữu hạn gồm 7 số hạng. Nó không có quy tắc nào, nhưng nó vẫn là một dãy số.
4. Các số nguyên tố 2, 3, 5, 7, 11, 13, ... tạo nên một dãy số vô hạn. Không ai biết một công thức đơn giản cho các số hạng của nó, nhưng mỗi số hạng đều xác định: $a_6 = 13$, và $a_{100} = 541$.
:::

## Dãy số từ các mẫu

Nhiều dãy số đến từ một [[growing-pattern]]. Mỗi hình của mẫu cho một số hạng: số chấm, số viên gạch hoặc số que trong hình đó. @fig:npt-triangles vẽ các [[triangle-number|số tam giác]] của S8. Hình $n$ có $n$ hàng, với 1, 2, ..., $n$ chấm, và các số đếm được tạo nên dãy số 1, 3, 6, 10, 15, ...

::: figure fig:npt-triangles {fig=s20-npt-triangles width=0.8}
Các số tam giác. Mỗi hình có nhiều hơn hình trước nó một hàng, và hàng mới dài hơn hàng dưới cùng cũ một chấm. Các số đếm được là 1, 3, 6, 10 và 15.
:::

Hình vẽ cho ngay một quy tắc bước. Hình $n + 1$ là hình $n$ thêm một hàng mới gồm $n + 1$ chấm, nên $a_{n+1} = a_n + (n + 1)$. Với quy tắc này, $a_6 = 15 + 6 = 21$ và $a_7 = 21 + 7 = 28$. Chương 3 tìm một công thức cho $a_n$ không cần các số hạng trước đó (@prop:gau-first-n).

## Dãy số là một hàm số

@fig:npt-arrows vẽ các số chính phương thành các mũi tên đi từ các vị trí tới các số hạng. Mỗi vị trí $n = 1, 2, 3, \dots$ nhận đúng một số hạng $a_n$. Đây là điều kiện của một [[function-machine|hàm số]] ở S17 (@def:dom-function): mỗi đầu vào có một đầu ra.

::: figure fig:npt-arrows {fig=s20-npt-arrows width=0.8}
Dãy các số chính phương là một hàm số. Mỗi vị trí $n$ ở hàng trên gửi một mũi tên tới số hạng $a_n = n^2$ của nó ở hàng dưới.
:::

Vậy một dãy số vô hạn là một hàm số có tập xác định là tập các số nguyên dương $1, 2, 3, \dots$. Số hạng $a_n$ là giá trị của hàm số này tại $n$. Ta viết $a_n$ chứ không viết $a(n)$, nhưng nghĩa là như nhau. Một dãy số hữu hạn gồm $k$ số hạng là một hàm số có tập xác định là $1, 2, \dots, k$.

Có những dãy số dễ viết hơn với chỉ số bắt đầu từ 0. Các lũy thừa của 2 là $1, 2, 4, 8, \dots$, và với $a_0 = 1$ ta được $a_n = 2^n$. Với $a_1 = 1$ ta được $a_n = 2^{n-1}$. Cả hai đều đúng. Luôn nói rõ chỉ số bắt đầu từ đâu.

::: pitfall pit:npt-index (Chỉ số và số hạng)
Tom đọc “$a_3 = 10$” là “số hạng 3 ở vị trí 10”. Như vậy là ngược. Số nhỏ là vị trí, và số sau dấu $=$ là số hạng: số hạng thứ ba là 10. Cũng vậy, $a_{n+1}$ là số hạng đứng sau $a_n$, và $a_{2n}$ là số hạng ở vị trí $2n$.
:::

::: check chk:npt-lists
1. Viết năm số hạng đầu của dãy các bội của 7. $a_4$ bằng bao nhiêu?
2. Trong dãy các số nguyên tố, với $n$ nào thì $a_n = 11$?
3. Hai dãy 1, 2, 3, 4 và 4, 3, 2, 1 có phải là cùng một dãy số không? Nêu lý do.
4. Các lũy thừa của 3 là $1, 3, 9, 27, \dots$. Viết một công thức cho số hạng ở vị trí $n$, trước hết với chỉ số bắt đầu từ 0, sau đó với chỉ số bắt đầu từ 1.
:::

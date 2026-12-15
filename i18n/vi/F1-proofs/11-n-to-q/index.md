---
title: Từ ℕ đến ℚ
source: content/F1-proofs/11-n-to-q/index.md
source_hash: "791786d7"
translator: agent
reviewed_by: ""
---

Số $-3$ là gì? Bạn dùng được nó: bạn biết $5 + (-3) = 2$ và $(-3) \cdot (-3) = 9$. Nhưng nó từ đâu ra, và vì sao âm nhân âm lại thành dương? Các câu hỏi đó cũng đặt ra cho $\frac23$, và cho chính số 2. Ở trường phổ thông, các hệ thống số lần lượt xuất hiện, mỗi hệ có các quy tắc của nó, và ta học thuộc các quy tắc chứ không chứng minh chúng. Chương này xây dựng các hệ thống số theo thứ tự, từ một điểm xuất phát duy nhất. Điểm xuất phát là một danh sách ngắn các tiên đề cho số tự nhiên, của Dedekind và Peano. Từ chúng, ta định nghĩa phép cộng, phép nhân và thứ tự trên $\mathbb{N}$ và chứng minh các quy tắc của chúng. Sau đó hai tập thương, như trong Chương 6, cho ta số nguyên và số hữu tỉ, và các quy tắc của mỗi hệ được chứng minh từ các quy tắc của hệ trước nó.

::: figure fig:number-towers {fig=f1-number-towers width=0.8}
Các hệ thống số của chương này, hệ này nằm trong hệ kia. Mỗi bước thêm các số mới, và cùng với chúng là một phép toán mà hệ nhỏ hơn không phải lúc nào cũng cho phép: $\mathbb{Z}$ cho phép mọi phép trừ, và $\mathbb{Q}$ cho phép mọi phép chia cho một số khác 0. Bước cuối, sang $\mathbb{R}$, thêm các cận trên nhỏ nhất. Chương này cho thấy vì sao cần bước đó, và N1 thực hiện nó.
:::

@fig:number-towers cho thấy kế hoạch. Ở mỗi bước, hệ mới chứa hệ cũ bên trong, với cùng các phép toán trên các số cũ. Cuối cùng ta gặp giới hạn của phương pháp. Các số hữu tỉ có những lỗ hổng: tập các số hữu tỉ có bình phương nhỏ hơn 2 bị chặn trên nhưng không có cận trên nhỏ nhất trong $\mathbb{Q}$. Các số thực lấp đầy các lỗ hổng, và các mục cuối nói chúng phải làm được gì và cho thấy những bước đầu của phép xây dựng trong Lean.

Cả chương là một bài tập dài với các công cụ của những chương trước. Mỗi chứng minh đều ngắn, và phần lớn là chứng minh bằng quy nạp hoặc bằng việc kiểm tra trên các đại diện. Điều đáng nói không phải là các quy tắc gây bất ngờ. Điều đáng nói là chỉ vài tiên đề đã đủ để chứng minh tất cả chúng, và bạn có thể nhìn thấy các chứng minh. Hãy làm các phép tính cùng một người bạn: một người viết quy tắc, người kia kiểm tra rằng mỗi bước dùng một quy tắc đã được chứng minh.

## Mục tiêu

Học xong chương này, bạn có thể:

- phát biểu các tiên đề Peano, và kiểm tra xem một tập có một phần tử đầu và một bước có phải là một hệ Peano hay không;
- phát biểu định lý đệ quy, và giải thích vì sao chứng minh của nó xây dựng một tập các cặp;
- định nghĩa phép cộng, phép nhân và thứ tự trên $\mathbb{N}$ bằng đệ quy, và chứng minh các quy tắc của chúng bằng quy nạp;
- định nghĩa số nguyên là các lớp của các cặp số tự nhiên, cùng phép nhân và thứ tự của chúng, và kiểm tra rằng mỗi phép toán xác định tốt;
- định nghĩa số hữu tỉ là các lớp của các cặp số nguyên, chứng minh rằng các phép toán trường xác định tốt, và tính các khai triển thập phân;
- chứng minh rằng tập các số hữu tỉ có bình phương nhỏ hơn 2 không có cận trên nhỏ nhất trong $\mathbb{Q}$;
- liệt kê các tính chất mà số thực phải có;
- đọc một định nghĩa Lean của số tự nhiên và các chứng minh Lean ngắn về nó.

## Kiến thức cần có

Bạn cần số tự nhiên và phép quy nạp của Chương 7 (@def:natural-numbers, @thm:induction) và định nghĩa đệ quy (@prop:recursion-unique). Từ Chương 6, bạn cần quan hệ tương đương, tập thương và hàm xác định tốt (@def:quotient-set, @prop:well-defined-quotient-map), số nguyên là các lớp của các cặp (@def:int-pair, @prop:int-from-pairs), thứ tự toàn phần (@def:total-order) và cận trên nhỏ nhất (@def:least-upper-bound). Từ Chương 3, bạn cần chứng minh rằng không có số hữu tỉ nào có bình phương bằng 2 (@thm:no-rational-square-two). Mục về số thập phân dùng nguyên lý chuồng bồ câu của Chương 10 (@cor:card-pigeonhole), và chứng minh về dạng tối giản dùng ước chung lớn nhất và đẳng thức Bézout của Chương 8.

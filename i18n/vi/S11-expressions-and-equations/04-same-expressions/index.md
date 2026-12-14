---
title: Khi nào hai biểu thức như nhau?
source: content/S11-expressions-and-equations/04-same-expressions/index.md
source_hash: "350ef643"
translator: agent
reviewed_by: ""
---

Ba bạn, mỗi bạn làm một cỗ máy số. Máy A của Ana cộng thêm 3 rồi nhân đôi. Máy B của Ben nhân đôi rồi cộng thêm 6. Máy C của Cleo nhân đôi rồi cộng thêm 3. Các bạn cho số 5 vào từng máy, như trong @fig:sam-opening. Máy A và máy B đều cho 16, còn máy C cho 13. Ana nói: “Máy của mình và máy của Ben là cùng một máy.” Bạn ấy đúng với mọi số, hay chỉ đúng với số 5?

::: figure fig:sam-opening {fig=s11-sam-opening width=0.7}
Ba cỗ máy với số vào là 5. Máy A và máy B cho cùng một số ra là 16. Máy C cho 13. Máy A và máy B có cho kết quả như nhau với mọi số vào không?
:::

Viết bằng chữ, máy A tính $2(x + 3)$, máy B tính $2x + 6$ và máy C tính $2x + 3$. Chương này xoay quanh một câu hỏi: khi nào hai biểu thức có cùng giá trị với mọi số? Bạn học ba công cụ. Một bảng giá trị có thể chỉ ra rằng hai biểu thức khác nhau. Một quy tắc cho biểu thức bậc nhất chỉ cần hai giá trị. Một chuỗi các bước dựa trên các tính chất của phép toán chứng minh rằng hai biểu thức có cùng giá trị với mọi số.

::: note {for=teachers}
Chương này cho từ “tương đương” một nghĩa chính xác: hai biểu thức tương đương khi chúng có cùng giá trị với mọi số. Người học thấy rằng chỉ một cột của bảng có hai giá trị khác nhau là đủ để trả lời câu hỏi, nhưng không bảng nào gồm toàn các giá trị bằng nhau chứng minh được sự tương đương. Chứng minh đến từ các tính chất của phép toán, dưới dạng một chuỗi biểu thức bằng nhau, và với biểu thức bậc nhất thì đến từ phép thử bằng hai giá trị. Hãy chú ý các lỗi sau. Người học coi vài cột có giá trị bằng nhau là một chứng minh. Người học tin rằng $(a + b)^2$ là $a^2 + b^2$. Người học viết $-(n - 1)$ thành $-n - 1$. Người học dùng phép thử hai giá trị cho những biểu thức không phải bậc nhất. Wu [@wu2020] bàn về lý do vì sao các tính chất của phép toán là cơ sở của mỗi bước.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- dùng bảng giá trị để quyết định hai biểu thức có thể tương đương hay không;
- bác bỏ một khẳng định về sự tương đương bằng một phản ví dụ, được kiểm tra cẩn thận;
- kiểm tra hai biểu thức bậc nhất có tương đương hay không bằng hai giá trị, và giải thích vì sao phép thử này đúng;
- chứng minh hai biểu thức tương đương bằng một chuỗi các bước, mỗi bước nêu tên một tính chất;
- dùng mô hình diện tích để giải thích vì sao $(a + b)^2$ và $a^2 + b^2$ khác nhau.

## Trước khi bắt đầu

Bạn cần [[expression|biểu thức]], [[value-of-expression|giá trị của biểu thức]] và [[table-of-values|bảng giá trị]] ở Chương 1. Từ Chương 3, bạn cần [[distributive-law|tính chất phân phối]], [[like-terms|hạng tử đồng dạng]] và ý tưởng về [[linear-expression|biểu thức bậc nhất]]: biểu thức viết được dưới dạng $ax + b$.

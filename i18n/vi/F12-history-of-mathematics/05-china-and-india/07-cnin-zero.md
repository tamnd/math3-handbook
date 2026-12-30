---
title: Số không, số âm và bản chép tay Bakhshali
source: content/F12-history-of-mathematics/05-china-and-india/07-cnin-zero.md
source_hash: "2c77b4ac"
translator: agent
reviewed_by: ""
---

Brahmagupta soạn *Brahmasphutasiddhanta* năm 628, tức là 129 năm sau *Aryabhatiya* nếu ta chấp nhận niên đại 499 [@clark1930, p. xi]. Chương XVIII của nó bàn về đại số, và Colebrooke dịch nó năm 1817. Trong các khổ thơ 31 tới 36, Brahmagupta cho các quy tắc về các đại lượng “khẳng định” và “âm” và về “số rỗng”, tức số không của chúng ta [@colebrooke1817, pp. 339-340]. Đây là quy tắc của ông cho các tích (p. 339):

> “Tích của một đại lượng âm và một đại lượng khẳng định là âm; của hai đại lượng âm là dương; của hai đại lượng khẳng định là khẳng định. Tích của số rỗng và đại lượng âm, hoặc của số rỗng và đại lượng khẳng định, bằng không; của hai số rỗng là số rỗng.”

Các quy tắc cho tổng và hiệu cũng thuộc cùng loại. Ví dụ, “Đại lượng âm, lấy đi từ số rỗng, trở thành dương” (p. 339). Đây là bước của @sec:cnin-fangcheng lấy một số từ chỗ không có gì. Rồi các quy tắc cho phép chia nói “Số rỗng, chia cho số rỗng, bằng không” (p. 339). Một số dương hoặc âm chia cho số rỗng “là một phân số có nó làm mẫu số” (p. 340).

## Một trường giữ những quy tắc nào

Theo cách nói hiện đại, các đại lượng là các phần tử của một trường, như $\mathbb{Q}$ hoặc $\mathbb{R}$, và số rỗng là số không của trường đó. Một trường giữ mọi quy tắc của Brahmagupta cho tổng, hiệu và tích. Nó không giữ quy tắc nào của ông cho phép chia cho số không.

::: proposition prop:cnin-zero-rules (Các quy tắc của Brahmagupta trong một trường) {lean="none: three one-line consequences of the field axioms, and a counterexample with the numbers 0 and 1"}
Cho $F$ là một trường.

1. Với mọi $a, b \in F$, $0 \cdot a = 0$ và $(-a)(-b) = ab$.
2. Không có $z \in F$ nào thỏa mãn $0 \cdot z = 1$, nên $a/0$ không có giá trị trong $F$.
3. Mở rộng phép chia bằng quy tắc $0/0 = 0$. Khi đó $a/a = 1$ sai tại $a = 0$, và quy tắc $a/b + c/d = (ad + bc)/(bd)$ sai tại $a = b = 0$, $c = d = 1$.
:::

::: proof
Với 1, $0 \cdot a = (0 + 0)a = 0 \cdot a + 0 \cdot a$, và ta trừ $0 \cdot a$ ở cả hai vế. Khi đó $(-a)b + ab = (-a + a)b = 0$, nên $(-a)b = -(ab)$. Dùng hai lần, điều này cho $(-a)(-b) = -(a(-b)) = -(-(ab)) = ab$. Với 2, theo 1, $0 \cdot z = 0$, và $0 \ne 1$ là một tiên đề của trường. Với 3, $0/0 = 0 \ne 1$. Ngoài ra $0/0 + 1/1 = 0 + 1 = 1$, nhưng quy tắc cho $(0 \cdot 1 + 1 \cdot 0)/(0 \cdot 1) = 0/0 = 0$.
:::

Vậy quy tắc “Số rỗng, chia cho số rỗng, bằng không” phá vỡ các luật của phân số. Đại số hiện đại để $a/0$ không có giá trị. Một số trợ lý chứng minh, trong đó có thư viện Mathlib của Lean, quả thật đặt $a/0 = 0$ theo quy ước, để phép chia được định nghĩa ở mọi nơi. Chúng trả giá cho điều đó bằng giả thiết $a \ne 0$ trong các luật như $a/a = 1$.

*Phát biểu lại mất đi những gì.* Các từ “khẳng định”, “âm” và “số rỗng” là của Colebrooke. Mệnh đề đặt các đại lượng vào một trường mà Brahmagupta không có. Các quy tắc của ông là một danh sách các trường hợp, mỗi trường hợp cho một cặp dấu, còn trường cho ra chúng từ một vài tiên đề. Cụm từ “một phân số có nó làm mẫu số” giữ $a/0$ như một dạng viết, và một trường không có dạng như vậy.

## Bản chép tay Bakhshali

Bản chép tay Bakhshali là một văn bản toán học trên vỏ cây bạch dương, được tìm thấy năm 1881. Các tuổi cacbon phóng xạ của nó và phép kiểm định của chúng có trong @sec:srcm-dating. Ở đây ta theo các khẳng định về niên đại của nó, và bằng chứng cho mỗi khẳng định, theo thứ tự công bố. @fig:cnin-bakhshali cho thấy chúng như các khoảng năm.

1. Trước năm 2017. Ngày 14 tháng 9 năm 2017, Thư viện Bodleian nhắc lại rằng một nghiên cứu của Hayashi đã cho niên đại có khả năng là “giữa thế kỷ 8 và thế kỷ 12” [@bodleian2017].
2. Ngày 14 tháng 9 năm 2017. Cùng thông cáo báo chí đó nói rằng định tuổi bằng cacbon phóng xạ cho thấy nó “có niên đại sớm tới thế kỷ 3 hoặc 4”. Thông cáo gọi bản chép tay là “nguồn gốc được ghi lại cổ nhất thế giới của ký hiệu số không mà ta dùng ngày nay” [@bodleian2017]. Năm 2017 phòng thí nghiệm đã định tuổi các tờ 16, 17 và 33 [@chivall2024, p. 3]. Thông cáo báo chí không phải là một báo cáo, và báo cáo ra đời năm 2024.
3. Tháng 10 năm 2017. Wujastyk, Hayashi, Keller, Montelle và Plofker trả lời, và ghi rằng khẳng định này đến “không qua bình duyệt” [@wujastyk2017]. Về logic của việc định niên đại, họ viết:

   > “chúng tôi lập luận rằng tờ có niên đại sớm nhất của bản chép tay này khó có thể là niên đại của toàn bộ văn bản. Đúng hơn, về logic, tờ muộn nhất có thể định niên đại mới là niên đại của công việc sao chép.”

4. Năm 2024. Báo cáo của phòng thí nghiệm ra đời. Một mẫu thứ hai của tờ 16 “cho thấy lần xác định đầu tiên là không chính xác” (p. 3). Năm tuổi không qua được phép kiểm định của @ex:srcm-bakhshali-five, và bốn tuổi không có tờ 16 qua được nó (@ex:srcm-bakhshali-four). Với bốn tờ này, khoảng đã hiệu chuẩn là từ năm 889 tới năm 979 sau Công nguyên (p. 7). Khoảng này định niên đại vỏ cây, nên nó là một niên đại mà sau đó việc viết mới được làm.

::: figure fig:cnin-bakhshali {fig=f12-cnin-bakhshali width=0.85}
Các khẳng định về niên đại của bản chép tay Bakhshali. Ở trên cùng là quan điểm trước đó và niên đại của thông cáo báo chí năm 2017 [@bodleian2017]. Bên dưới chúng là các khoảng đã hiệu chuẩn của năm tờ (95.4 phần trăm) [@chivall2024, p. 4]. Thanh cuối là khoảng của bốn tờ không có tờ 16 (p. 7). Một thế kỷ được vẽ như một trăm năm của nó.
:::

Lời trả lời năm 2017 nêu một quy tắc về bằng chứng: một văn bản được sao chép qua thời gian được định niên đại theo tờ muộn nhất của nó, không theo tờ sớm nhất. Chúng tôi chưa mở nghiên cứu sau đó của Houben (2018), nên mục này không dùng nó. Trường hợp này cho thấy thứ tự công bố quan trọng như thế nào. Niên đại sớm đến với báo chí trước, và bằng chứng sửa nó đến muộn hơn bảy năm.

::: check chk:cnin-zero

1. Chứng minh từ các tiên đề của trường rằng $(-1) \cdot (-1) = 1$, và nêu tên quy tắc của Brahmagupta mà nó khớp.
2. Giả sử một trường có một phần tử $\infty$ với $1/0 = \infty$, sao cho $\infty \cdot 0 = 1$. Điều này mâu thuẫn với phần nào của @prop:cnin-zero-rules?
3. Trong @fig:cnin-bakhshali, niên đại của thông cáo báo chí có gặp khoảng nào trong năm khoảng đã hiệu chuẩn không? Tờ nào có khoảng muộn nhất?

:::

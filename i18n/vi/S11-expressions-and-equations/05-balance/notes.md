---
title: Ghi chú
source: content/S11-expressions-and-equations/05-balance/notes.md
source_hash: "fec7d146"
translator: agent
reviewed_by: ""
---

## Lịch sử

Trong một thời gian dài, người ta viết phương trình bằng lời. Từ “đại số” (algebra) bắt nguồn từ một cuốn sách của Muhammad ibn Musa al-Khwarizmi, người làm việc ở Nhà Thông thái tại Baghdad vào đầu những năm 800. Cuốn sách của ông về cách giải phương trình có tên là *Hisab al-jabr w'al-muqabala*, và chữ al-jabr trong tên sách này đã cho ta từ algebra [@oconnor1999a]. Al-jabr có nghĩa là “làm cho đầy đủ”: nó loại bỏ một hạng tử bị trừ khỏi phương trình. Al-muqabala loại bỏ những hạng tử cùng loại có mặt ở cả hai vế [@oconnor1999a]. Theo ngôn ngữ của chương này, cả hai đều là những phép biến đổi giữ nguyên tập nghiệm. Từ $2x - 3 = x + 5$, al-jabr cộng $3$ vào cả hai vế và cho $2x = x + 8$. Sau đó al-muqabala bớt $x$ ở cả hai vế và cho $x = 8$.

Robert Recorde, một bác sĩ và nhà toán học người xứ Wales, đã đưa ra dấu “$=$” trong cuốn sách *The Whetstone of Witte* năm 1557 [@oconnor2002]. Ông chọn hai đoạn thẳng song song dài bằng nhau “bicause noe 2 thynges can be moare equalle” (vì không có hai thứ nào có thể bằng nhau hơn) [@oconnor2002].

::: note {for=history}
Bạn có biết? Recorde viết tất cả các cuốn sách của mình bằng tiếng Anh, không phải bằng tiếng Latinh hay tiếng Hy Lạp, để nhiều người đọc hơn có thể dùng chúng. Nhờ những cuốn sách đó, ông đã đưa đại số vào nước Anh. *The Whetstone of Witte* là cuốn sách về đại số của ông [@oconnor2002].
:::

Dấu “$=$” không được dùng rộng rãi ngay. Một số tác giả dùng dấu $\|$, và nhiều người dùng các chữ ae, từ chữ Latinh aequalis, cho đến tận những năm 1700 [@oconnor2002]. Cajori lần theo lịch sử của dấu bằng và của những dấu cạnh tranh với nó [@cajori1928, Volume 1].

## Kiến thức này dẫn tới đâu

Trong Chương 6, bạn giải những phương trình cần một hoặc hai phép biến đổi, và trong Chương 7 là những phương trình có ẩn ở cả hai vế, như câu đố của cô bán hàng. Chương 8 thêm phân số và dấu ngoặc. Trong mỗi chương, các phép biến đổi đều là hai phép biến đổi của @thm:bal-moves, nên mỗi lời giải ở đó là một chuỗi phương trình tương đương. Chương 10 đặt cùng câu hỏi đó cho bất phương trình, khi phép nhân với một số âm cần được làm cẩn thận. Chương 12 quay lại ba loại tập nghiệm: một số, không có số nào và mọi số.

Trong thư viện Mathlib của Lean, hai phần của định lý có tên riêng. Sự kiện $b + a = c + a$ đúng khi và chỉ khi $b = c$ có tên là `add_left_inj`. Sự kiện $a \cdot c = b \cdot c$ đúng khi và chỉ khi $a = b$, với $c \ne 0$, có tên là `mul_left_inj'` [@mathlib2026].

## Sách tham khảo

Wu [@wu2020] viết cho giáo viên. Ông định nghĩa phương trình là một câu hỏi về những số làm cho một câu trở thành đúng, và ông giải thích vì sao mỗi phép biến đổi khi giải là được phép. Gelfand và Shen [@gelfand1993] dạy đại số bằng nhiều bài toán ngắn, và các bài toán về phương trình của họ là một bước tiếp theo tốt sau chương này.

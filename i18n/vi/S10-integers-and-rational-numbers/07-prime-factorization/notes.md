---
title: "Ghi chú"
source: content/S10-integers-and-rational-numbers/07-prime-factorization/notes.md
source_hash: "bfc94696"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bộ *Elements* (Cơ sở) của Euclid, viết bằng tiếng Hy Lạp cách đây khoảng 2300 năm, đã có phần lớn nội dung của chương này. Quyển VII, Mệnh đề 30, nói rằng nếu một số nguyên tố chia hết tích của hai số, thì nó chia hết một trong hai số đó [@joyce1996d]. Đây là @prop:prm-euclid. Quyển IX, Mệnh đề 20, nói rằng có nhiều số nguyên tố hơn bất kỳ số lượng số nguyên tố cho trước nào [@joyce1996b]. Nói cách khác, danh sách các số nguyên tố không bao giờ kết thúc. @exr:prm-endless đề nghị bạn đi theo lập luận của Euclid.

Euclid không phát biểu @thm:prm-fundamental theo dạng của chương này. Hardy và Wright [@hardy2008] chứng minh định lý đó từ @prop:prm-euclid, theo cùng cách như ở @sec:only-one-way.

::: note {for=history}
Bạn có biết? Mọi số nguyên tố lớn hơn 3 đều lớn hơn hoặc nhỏ hơn một bội của 6 đúng 1 đơn vị. Chẳng hạn, $5 = 6 - 1$, $7 = 6 + 1$, $23 = 24 - 1$ và $97 = 96 + 1$. Lý do: mọi số khác đều là bội của 2 hoặc của 3. Nhưng không phải mọi số có dạng này đều là số nguyên tố: $25 = 24 + 1$.
:::

## Kiến thức này dẫn tới đâu

Chương 8 dùng phân tích ra thừa số nguyên tố để tìm ước chung lớn nhất và bội chung nhỏ nhất của hai số. Chương 9 dùng nó để rút gọn phân số về dạng tối giản. Chương 10 giải thích các lũy thừa, như $2^3$, xuất hiện trong các phân tích. Ở S15, cùng ý tưởng đó, tách thành các thừa số không tách được nữa, được dùng cho các biểu thức như $x^2 - 9 = (x - 3) \times (x + 3)$. Chứng minh đầy đủ của @prop:prm-euclid, với phương pháp của Euclid ở Chương 8, có trong F1. Các mã bảo vệ dữ liệu trên internet dùng sự kiện rằng nhân hai số nguyên tố lớn thì dễ, nhưng tìm lại chúng từ tích thì khó.

## Sách tham khảo

Rusczyk và các đồng tác giả [@rusczyk2011] có một chương dài gồm các bài toán về số nguyên tố, phân tích ra thừa số và ước. Kodaira [@kodaira1992] trình bày sàng và cây thừa số cho học sinh phổ thông. Stillwell [@stillwell2010] kể lịch sử của các số nguyên tố và của định lý này. Hardy và Wright [@hardy2008] là cuốn sách kinh điển về lý thuyết số, để đọc sau này. Van de Walle và các đồng tác giả [@vandewalle2019] bàn về cách dạy số nguyên tố và thừa số bằng hình chữ nhật và các mảng xếp hàng.

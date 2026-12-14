---
title: Ghi chú
source: content/S11-expressions-and-equations/12-how-many-solutions/notes.md
source_hash: "bf9a03b2"
translator: agent
reviewed_by: ""
---

## Lịch sử

Diophantus ở Alexandria viết cuốn *Arithmetica* vào khoảng năm 250. Ông chỉ tìm các nghiệm hữu tỉ dương [@oconnor1999b]. Ông gọi phương trình $4 = 4x + 20$ là “vô lý”, vì nó dẫn tới một đáp số không có ý nghĩa đối với ông [@oconnor1999b]. Ngày nay ta nói phương trình này có nghiệm $x = -4$. Một phương trình có nghiệm hay không phụ thuộc vào những số mà ta cho phép dùng.

::: note {for=history}
Bạn có biết? Đối với Diophantus, $4 = 4x + 20$ vô nghiệm, còn đối với chúng ta thì nó có một nghiệm. Phương trình không thay đổi. Tập hợp các số đã thay đổi. Ở @exr:how-diophantus, bạn xét phương trình này với các số tự nhiên, với các số dương và với mọi số.
:::

Muhammad ibn Musa al-Khwarizmi làm việc ở Baghdad vào đầu những năm 800, dưới thời khalip al-Mamun [@oconnor1999a]. Trong cuốn sách về al-jabr và al-muqabala, trước hết ông đưa mỗi phương trình về một trong sáu dạng chuẩn. Một trong các dạng đó là “các căn bằng các số”, mà ngày nay ta viết là $ax = b$ [@oconnor1999a]. Vậy cách làm của @sec:the-form-ax-equals-b, tức là đưa phương trình về một dạng chuẩn ngắn gọn rồi đọc ra đáp số, đã có từ hơn một nghìn năm trước.

## Kiến thức này dẫn tới đâu

Ba trường hợp này còn trở lại ở nhiều chỗ. Trong một tập sau, bạn sẽ giải cùng lúc hai phương trình bậc nhất hai ẩn. Mỗi phương trình là một đường thẳng, và hai đường thẳng thì cắt nhau tại một điểm, không bao giờ cắt nhau, hoặc trùng nhau. Đó lại là các trường hợp một nghiệm, vô nghiệm, và mọi điểm của một đường thẳng. Phương trình bậc hai, chẳng hạn $x^2 = 9$, có thể có hai nghiệm, một nghiệm hoặc vô nghiệm. Ở đó, bình phương hai vế và chia cho một biểu thức chứa ẩn trở thành những bước làm thường ngày, và các cách kiểm tra ở @sec:steps-that-change-solutions trở thành những thói quen thường ngày.

Tham số có mặt ở khắp nơi trong toán học và khoa học. Một công thức như $d = vt$ có tham số $v$ khi bạn hỏi một chuyến đi mất bao lâu với một vận tốc cố định. Trong thư viện Mathlib của Lean [@mathlib2026], những sự kiện như định lý về $ax = b$ được suy ra từ các quy tắc chung về phép chia cho một số khác $0$.

## Sách tham khảo

Cuốn *Cơ sở đại số* (*Elements of Algebra*) của Euler [@euler1984], in lần đầu bằng tiếng Đức năm 1770, giải nhiều phương trình bằng lời, từng bước một. Gelfand và Shen [@gelfand1993] đưa ra những bài toán ngắn khiến bạn phải suy nghĩ về từng bước. Rusczyk [@rusczyk2007] có nhiều bài toán khó hơn về phương trình bậc nhất. Wu [@wu2020] viết cho giáo viên và giải thích giải một phương trình nghĩa là gì, và vì sao mỗi bước của lời giải cần có lý do.

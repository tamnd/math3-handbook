---
title: "Tóm tắt"
source: content/S8-patterns-rules-and-data/05-points-on-a-grid/summary.md
source_hash: "def0fc7b"
translator: agent
reviewed_by: ""
---

- Ở đầu chương, Ben tìm thấy kho báu của Kim nhờ hai số: 4 dọc theo hàng rào và 3 lên trên. Kho báu nằm ở điểm $(4, 3)$.
- Gốc tọa độ là góc nơi hai tia số của một lưới gặp nhau. Nó là điểm $(0, 0)$.
- Một điểm có hai tọa độ. Tọa độ thứ nhất cho biết phải đi sang ngang bao xa từ gốc tọa độ, và tọa độ thứ hai cho biết phải đi lên bao xa. Sang ngang trước, rồi lên trên.
- Thứ tự là quan trọng: $(1, 4)$ và $(4, 1)$ là hai điểm khác nhau. Mỗi điểm có đúng một cặp tọa độ (@prop:pog-one-pair).
- Hai điểm có cùng tọa độ thứ hai nằm trên một đường kẻ nằm ngang, và khoảng cách giữa chúng là hiệu của hai tọa độ thứ nhất (@prop:pog-length).
- Để trượt một điểm $a$ sang phải và $b$ lên trên, hãy cộng $a$ vào tọa độ thứ nhất và $b$ vào tọa độ thứ hai (@prop:pog-slide). Để trượt một hình, hãy trượt từng đỉnh.
- Tọa độ có thể là số thập phân, chẳng hạn $(2.5, 1)$, cho các điểm nằm giữa các đường kẻ.

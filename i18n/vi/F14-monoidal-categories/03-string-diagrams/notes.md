---
title: Ghi chú
source: content/F14-monoidal-categories/03-string-diagrams/notes.md
source_hash: "5ae7a4ec"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1980, Kelly và Laplaza mô tả phạm trù đóng compact tự do trên một phạm trù [@kellylaplaza1980]. Ta có thể vẽ các cấu xạ của nó thành các cung và các vòng có nhãn. Năm 1991, Joyal và Street chứng minh rằng các hình là đúng cho các phạm trù monoidal, với các đường cong trong mặt phẳng và các phép biến dạng [@joyalstreet1991]. Họ gọi các đồ thị này là tiến. Delpeuch và Vicary nghiên cứu bước hoán đổi như một quy tắc viết lại năm 2022 [@delpeuchvicary2022]. Họ cũng chứng minh một dạng mạnh hơn của định lý Joyal và Street, trong đó các đồ thị không nhất thiết luôn là đồ thị tiến trong suốt phép biến dạng.

## Đi tiếp từ đây

Chương 4 vẽ các quy tắc của các đại số Hopf theo cách này. Trong Chương 5, một sợi có thể cắt qua một sợi khác. Chương 6 uốn cong các sợi của các vật, và các đẳng thức zigzag của @prop:strd-adjunction trở thành định nghĩa của một vật đối ngẫu.

## Mathlib

Mathlib [@mathlib2026] viết một tầng bằng các toán tử `X ◁ f` và `f ▷ Y`, là những toán tử đặt một sợi ở bên trái hoặc ở bên phải $f$. Bước hoán đổi cho hai hộp là bổ đề `whisker_exchange`. Tệp `Tactic/Widget/StringDiagram.lean` cho thấy hình của một mục tiêu bên cạnh chứng minh. Chúng tôi không tìm thấy phạm trù $\mathcal{D}(\Sigma)$ hay định lý của Joyal và Street trong Mathlib.

## Sách khác

Bài tổng quan của Selinger [@selinger2010] liệt kê các ngôn ngữ hình cho nhiều loại phạm trù monoidal. Heunen và Vicary [@heunenvicary2019] và Coecke và Kissinger [@coeckekissinger2017] dạy lý thuyết lượng tử bằng các hình, và họ đọc chúng từ dưới lên trên.

---
title: Vectơ
source: content/A1-linear-algebra/01-vectors/index.md
source_hash: "c9f4894f"
translator: agent
reviewed_by: ""
---

::: figure fig:vectors-opening {fig=a1-vectors-opening width=0.85}
Một vectơ, hai cách nhìn. Mũi tên nói “3 về phía đông và 2 về phía bắc”, còn cột bên phải chứa đúng hai số đó. Các mũi tên màu xám có cùng độ dài và cùng hướng, nên chúng là cùng một vectơ, chỉ được vẽ từ những điểm xuất phát khác.
:::

Một robot trên lưới ô vuông có thể đi hai loại bước. Bước $\mathbf{u}$ đưa nó đi 2 ô về phía đông và 1 ô về phía bắc; bước $\mathbf{v}$ đưa nó đi 1 ô về phía đông và 3 ô về phía bắc. Nó cũng có thể đi lùi một bước, hoặc chỉ đi một phần của bước. Robot có đi được từ gốc tọa độ đến điểm $(8, 9)$ không? Những điểm nào nó đến được bằng các bước trọn vẹn, và những điểm nào đến được bằng các phần của bước? Câu hỏi này cần cùng lúc hai ý tưởng: một mũi tên để vẽ, và một danh sách số để tính toán. Vectơ là cả hai.

Chương này xây dựng song song hai cách nhìn đó. Trong mặt phẳng và trong không gian, bạn có thể vẽ mọi ý tưởng trước khi chứng minh nó. Tổng của hai mũi tên là đường chéo của một hình bình hành. Tích vô hướng là một độ dài nhân với một cái bóng. Một mặt phẳng được xác định bởi một mũi tên vuông góc với nó. Sau đó phần đại số làm việc được với số thành phần bất kỳ, nơi hình vẽ dừng lại, và chính ở đó đại số tuyến tính làm phần lớn công việc của mình. @sec:linear-combinations trả lời câu hỏi về robot.

## Mục tiêu

Học xong chương này, bạn có thể:

- tính tổng, bội, tổ hợp tuyến tính, tích vô hướng, độ dài, góc và tích có hướng của các vectơ;
- quyết định một vectơ có thuộc bao tuyến tính của các vectơ khác trong $\mathbb{R}^2$ và $\mathbb{R}^3$ hay không, và mô tả bao tuyến tính đó là một đường thẳng, một mặt phẳng hay toàn bộ không gian;
- chứng minh bất đẳng thức Cauchy-Schwarz và bất đẳng thức tam giác, và giải thích chúng bằng hình vẽ;
- viết phương trình của đường thẳng và mặt phẳng, và tìm khoảng cách từ một điểm đến một mặt phẳng;
- giải thích những tính chất nào của vectơ đúng trong $\mathbb{R}^n$ với mọi $n$ và những tính chất nào chỉ đúng trong $\mathbb{R}^3$.

## Kiến thức cần có

Bạn cần phần đại số tọa độ trong mặt phẳng ở phổ thông, định lý Pythagoras, định lý côsin trong tam giác, và cách giải hệ hai [[linear-equation>|phương trình tuyến tính]] hai ẩn. Từ tập sách đồng hành về chứng minh, chương này dùng ngôn ngữ [[set>|tập hợp]], như $\{\, x \mid \dots \,\}$, và có một chỗ ta đọc vectơ có $n$ thành phần như một [[function>]] trên $\{1, \dots, n\}$.

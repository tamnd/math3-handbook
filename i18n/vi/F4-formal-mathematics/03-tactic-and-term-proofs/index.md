---
title: Chứng minh bằng tactic và chứng minh bằng hạng thức
source: content/F4-formal-mathematics/03-tactic-and-term-proofs/index.md
source_hash: "e5bec9e9"
translator: agent
reviewed_by: ""
---

Chương 2 đã cho thấy một chứng minh là một hạng thức: một chứng minh của một mệnh đề là một hạng thức có kiểu là mệnh đề đó. Trong Chương 1 và trong F1, bạn đã viết chứng minh theo một cách khác, như một danh sách các tactic sau `by`. Chương này nối hai cách đó lại. Một chứng minh bằng tactic là một chương trình dựng nên một hạng thức, từng bước một, và Lean kiểm tra hạng thức đó ở cuối. @fig:tac-opening cho thấy một chứng minh ở cả hai dạng.

::: figure fig:tac-opening {fig=f4-tac-opening width=1.0}
Một chứng minh ở hai dạng. Bên trái là một kịch bản tactic cho $(p \to q) \to (q \to r) \to p \to r$ sau khi đã đưa vào `hpq` và `hqr`. Bên phải là hạng thức sau mỗi dòng: `?m` là một lỗ mà một tactic sau đó lấp vào. Hạng thức cuối cùng, `fun hp => hqr (hpq hp)`, không còn lỗ nào, và đó là hạng thức mà Lean kiểm tra.
:::

Chương này bắt đầu với trạng thái tactic, tức các mục tiêu mà khung infoview hiển thị. Sau đó nó đi qua các tactic cơ bản, và với mỗi tactic, nó cho biết hạng thức mà tactic đó dựng nên. Mục 3.3 viết chứng minh trực tiếp dưới dạng hạng thức, và Mục 3.4 chuyển qua lại giữa hai dạng bằng `show_term` và `exact?`. Đẳng thức có một mục riêng, vì `rw` là tactic bạn dùng nhiều nhất và hạng thức của nó khó thấy nhất. Mục 3.6 cho một chứng minh dài một cấu trúc mà bạn đọc được. Mục cuối hỏi Lean tin vào cái gì khi nó chấp nhận một chứng minh: nhân kiểm tra, ba tiên đề, và không gì khác.

Hãy học chương này với Lean đang mở. Trong mỗi đoạn mã, hãy đặt con trỏ sau từng tactic và so sánh khung infoview với văn bản. Các mục tiêu trong văn bản đến từ `trace_state`, lệnh in các mục tiêu vào phần thông báo; khung infoview cho thấy cùng nội dung đó.

## Mục tiêu

Học xong chương này, bạn có thể:

- đọc một trạng thái tactic: các giả thiết, đích và tên của các trường hợp;
- dùng các tactic cơ bản của Lean và Mathlib, và nói mỗi tactic dựng nên hạng thức nào;
- viết một chứng minh ngắn dưới dạng hạng thức, với `fun`, hàm tạo vô danh, `match` và `▸`;
- biến một chứng minh bằng tactic thành một hạng thức bằng `show_term`, và tìm một bổ đề bằng `exact?`;
- chứng minh các phương trình bằng `rw`, `calc`, `congr`, `funext` và `ext`, và nói `rw` làm gì với hạng thức;
- cho một chứng minh dài một cấu trúc bằng `have`, `suffices`, `case` và dấu chấm tập trung;
- nói nhân kiểm tra kiểm tra cái gì, vì sao không cần tin các tactic, và một định lý dùng những tiên đề nào.

## Kiến thức cần có

Bạn cần Chương 1 và 2 của cuốn sách này: khung infoview, và cách đọc mệnh đề là kiểu (@def:typ-propositions-as-types). Từ F1, bạn cần phần logic của Chương 1 đến 3 và phép quy nạp của Chương 7. F1, @sec:paper-to-lean đã dùng những tactic đầu tiên (@def:tactic), và F1, @sec:what-lean-checks đã dùng `#print axioms`; ở đây cả hai có lý do của mình.

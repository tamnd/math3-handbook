---
title: "Các định lý cổ điển"
source: content/F11-homotopy-type-theory/12-type-theory-and-lean/06-hlea-classical.md
source_hash: "9f172315"
translator: agent
reviewed_by: ""
---

Có một con đường khác tới lý thuyết đồng luân trong Lean, con đường của các sách giáo khoa. Một không gian là một tập hợp với một tôpô. Một đường là một ánh xạ liên tục từ đoạn $[0, 1]$, và nó là một dữ liệu. Ở đó một vòng của đường tròn có thể khác vòng hằng, vì hai vòng là hai hàm khác nhau. Đẳng thức `Eq` của Lean chỉ so sánh các hàm như vậy, và không có quy tắc nào làm cho hai đường bằng nhau.

Quan điểm này được gọi là quan điểm giải tích. Quan điểm của cuốn sách này được gọi là quan điểm tổng hợp. Ta gọi việc nghiên cứu các đường, các nhóm đồng luân, các phân thớ và các mặt cầu trong một lý thuyết kiểu mà ở đó các kiểu là các không gian là **lý thuyết đồng luân tổng hợp**. Trong lý thuyết này, các kiểu đồng nhất và các kiểu quy nạp bậc cao là các khái niệm cơ bản. Không có tôpô và không có số thực nào xuất hiện trong nó. Hai quan điểm chứng minh các định lý tương tự nhau về các đối tượng khác nhau, nên một chứng minh trong quan điểm này không phải là một chứng minh trong quan điểm kia.

## Mathlib có gì

Ta đã xem Mathlib tại bản commit `fc4f59e577fe` ngày 16 tháng 11 năm 2026 [@mathlib2026], với Lean 4.36.0. Mỗi tên trong bảng đã được biên dịch ở đó ngày 30 tháng 12 năm 2026.

| Khái niệm của cuốn sách này | Với các không gian tôpô | Tên trong Mathlib |
| --- | --- | --- |
| các vòng sai khác một đồng luân | nhóm cơ bản và grupoit cơ bản | `FundamentalGroup`, `FundamentalGroupoid` |
| $\pi_1(S^1) \cong \mathbb{Z}$ | số vòng quấn như một đẳng cấu | `AddCircle.windingNumberIso` |
| $\pi_n(X, x)$ | các nhóm đồng luân | `HomotopyGroup.Pi` |
| Eckmann-Hilton | $\pi_n$ giao hoán với $n \ge 2$ | `HomotopyGroup.commGroup` |
| các phủ | các ánh xạ phủ, với phép nâng các đường | `IsCoveringMap`, `IsCoveringMap.liftPath` |
| tác động của $\pi_1$ lên một thớ | đơn đạo | `IsCoveringMap.monodromy` |
| các H-không gian | các H-không gian | `HSpace` |
| các grupoit, các thần kinh | giống hệt, dưới dạng các tập hợp | `CategoryTheory.nerve`, `SSet.KanComplex` |

Một song ánh giữa nhóm với $n = 1$ và nhóm cơ bản là `HomotopyGroup.pi1EquivFundamentalGroup`. Tệp về các H-không gian chứng minh rằng các nhóm tôpô và các không gian vòng là các H-không gian. Danh sách các việc còn mở của tệp đó có định lý rằng $S^0$, $S^1$, $S^3$ và $S^7$ là các mặt cầu duy nhất có cấu trúc này.

## Những gì ta không tìm thấy

Ta đã tìm trong Mathlib tại cùng bản commit đó theo tên và theo từ, và ta không tìm thấy các định lý sau:

- một nhóm đồng luân của một mặt cầu có số chiều ít nhất là 2;
- dãy khớp dài của các nhóm đồng luân của một phân thớ;
- phân thớ Hopf;
- định lý Freudenthal, và định lý Blakers và Massey;
- định lý Seifert và van Kampen cho các không gian tôpô;
- phép phân loại các phủ của một không gian;
- phát biểu của @thm:hlea-nerve-kan, rằng thần kinh của một grupoit là một phức Kan.

Một lần tìm kiếm có thể bỏ sót một định lý có tên khác thường, và Mathlib lớn lên mỗi ngày. Vậy hãy coi danh sách này như một bức ảnh của tháng 12 năm 2026. Nó cho thấy quan điểm tổng hợp mang lại gì. Chương 8 đến 10 chứng minh $\pi_3(S^2) \cong \mathbb{Z}$ và $\pi_n(S^n) \cong \mathbb{Z}$ từ các quy tắc, không cần tôpô tập điểm.

Nó cũng cho thấy những gì quan điểm tổng hợp không tự động mang lại. Các định lý của ta nói về các kiểu. Để được một phát biểu về các phức Kan, ta diễn giải chứng minh trong mô hình đơn hình, và mô hình đó cũng phải có các kiểu quy nạp bậc cao mà chứng minh dùng [@lumsdaineshulman2020]. Để được một phát biểu về mặt cầu trong $\mathbb{R}^3$, sau đó ta phải so sánh mặt cầu này với kiểu $S^2$ trong mô hình. Cuốn sách này không làm việc nào trong hai việc đó.

::: check chk:hlea-classical

1. Trong quan điểm giải tích một đường là gì, và trong quan điểm tổng hợp nó là gì?
2. Trong Mathlib, các vòng của đường tròn sai khác một đồng luân tạo thành một nhóm đẳng cấu với $\mathbb{Z}$. Vì sao điều này không mâu thuẫn với @prop:hlea-circle-collapse?
3. Định lý nào của Chương 2 là dạng tổng hợp của `HomotopyGroup.commGroup`?
:::

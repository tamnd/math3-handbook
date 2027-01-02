---
title: Ghi chú
source: content/C24-control-theory/06-linear-quadratic-regulator/notes.md
source_hash: "4ac25ffa"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1724, Riccati đã nghiên cứu phương trình cấp một chứa bình phương của ẩn, phương trình mà nay mang tên ông [@riccati1724]. Năm 1960, Kalman đã giải bài toán điều chỉnh cho một hệ tuyến tính với chi phí bậc hai bằng một phương trình Riccati ma trận, và tìm ra rằng điều khiển tối ưu là một phản hồi tuyến tính của trạng thái [@kalman1960b]. Năm 1968, Kleinman đã thay phương trình bậc hai bằng một dãy các phương trình Lyapunov tuyến tính, tức là phương pháp của @sec:lqrg-kleinman [@kleinman1968]. Năm 1971, Willems đã mô tả mọi nghiệm đối xứng của phương trình Riccati đại số qua các không gian con bất biến của ma trận Hamilton, với một nghiệm nhỏ nhất và một nghiệm lớn nhất, và ông cho phép các chi phí không xác định dấu [@willems1971]. @exr:lqrg-largest là một phần của bức tranh này.

Chứng minh rằng phương pháp hạ gradient theo độ lợi hội tụ, dù chi phí không lồi, đến muộn hơn nhiều. Năm 2018, Fazel, Ge, Kakade và Mesbahi đã chứng minh điều này cho thời gian rời rạc, cùng với một phiên bản ước lượng gradient từ các lần chạy [@fazel2018]. Mohammadi, Zare, Soltanolkotabi và Jovanović đã chứng minh các kết quả tương ứng cho thời gian liên tục [@mohammadi2022].

## Đi tiếp đến đâu

Chương 7 dùng ánh xạ Riccati của @sec:lqrg-discrete với cặp $(A^{\mathsf T}, C^{\mathsf T})$ cho bộ lọc Kalman, và ghép bộ lọc với bộ điều chỉnh của chương này. Mục 7.6 chỉ ra rằng độ dự trữ biên độ của @thm:lqrg-margin có thể mất khi luật điều khiển dùng một ước lượng của trạng thái. Chương 8 dùng @lem:lqrg-stable-subspace với dấu ngược lại của $N$ cho bổ đề thực bị chặn. Mục 9.8 gặp lại thời hạn hữu hạn của @sec:lqrg-finite qua nguyên lý cực đại, với đối trạng thái $-2Px$. Mục 10.3 dùng nó làm một ví dụ về phép kiểm chứng cho phương trình Hamilton-Jacobi-Bellman.

Phương trình Lyapunov của @lem:lqrg-lyapunov là @thm:lyap-equation của N4, với vế phải nửa xác định dương. Chứng minh của @thm:lqrg-policy dùng các nghiệm cực đại và hiện tượng bùng nổ từ N4. C4 định nghĩa bất đẳng thức Polyak-Łojasiewicz cho các hàm trên toàn bộ $\mathbb{R}^n$, nên chứng minh lặp lại lập luận ngắn cho tốc độ tuyến tính trên tập mở $\mathcal{S}$. @exr:lqrg-sdp biến chi phí nhỏ nhất thành một bài toán quy hoạch nửa xác định thuộc loại mà C4 trình bày.

## Sách khác

Chương 8 trong sách của Sontag [@sontag1998] trình bày bộ điều chỉnh với thời hạn hữu hạn và vô hạn ở các Mục 8.2 đến 8.4 (trang 363-389). Bài tập 8.4.8 ở đó cho độ dự trữ biên độ dưới dạng $[\frac12, \infty)$; hãy so sánh với @thm:lqrg-margin và @exr:lqrg-half. Hệ quả 8.4.9 là tính duy nhất của nghiệm xác định dương.

Trong Mathlib [@mathlib2026], `Matrix.PosSemidef` và `Matrix.PosDef` là các điều kiện $X \succeq 0$ và $X \succ 0$. `Matrix.schur_complement_eq₁₁` viết dạng toàn phương của một ma trận khối thành tổng của hai dạng, như trong phép đưa về bình phương đủ ở @thm:lqrg-finite. `Matrix.PosDef.fromBlocks₂₂` là phần 1 của @exr:lqrg-sdp. Mathlib chưa có các hệ điều khiển và chưa có các phương trình Riccati.

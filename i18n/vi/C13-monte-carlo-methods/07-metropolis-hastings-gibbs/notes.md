---
title: "Ghi chú"
source: content/C13-monte-carlo-methods/07-metropolis-hastings-gibbs/notes.md
source_hash: "cb8bb560"
translator: agent
reviewed_by: ""
---

## Lịch sử

N. Metropolis, A. Rosenbluth, M. Rosenbluth, A. Teller và E. Teller đã tính các phương trình trạng thái bằng một bước ngẫu nhiên đối xứng và xác suất chấp nhận $\min(1, \pi(y)/\pi(x))$ [@metropolis1953]. W. K. Hastings cho phép các đề xuất không đối xứng [@hastings1970], và P. H. Peskun so sánh các quy tắc chấp nhận trên các tập hữu hạn [@peskun1973]. S. Geman và D. Geman đặt tên cho bộ lấy mẫu Gibbs và dùng nó để khôi phục ảnh [@geman1984]. A. Gelfand và A. Smith đưa nó, cùng với bổ sung dữ liệu, vào thống kê Bayes [@gelfand1990c]. L. Tierney đặt lý thuyết này trên các không gian tổng quát [@tierney1994] và mở rộng thứ tự Peskun [@tierney1998]. G. Roberts, A. Gelman và W. Gilks tìm ra tỉ lệ $0.234$ [@roberts1997], và R. Neal đưa ra bộ lấy mẫu lát cắt dùng được trong thực hành [@neal2003].

## Đi tiếp từ đây

Chương 8 đo tốc độ hội tụ của các xích này bằng các điều kiện trôi, và chứng minh định lý giới hạn trung tâm cho các xích trên không gian tổng quát. Chương 9 dùng gradient của $\log \pi$ trong đề xuất.

## Sách khác

Tập bài giảng [@sanzalonso2024] trình bày phương pháp Monte Carlo xích Markov ở mức của chương này. Bài báo của Tierney [@tierney1994] đến nay vẫn là một bản trình bày ngắn gọn và rõ ràng về lý thuyết tổng quát.

Vào ngày 2026-12-31, Mathlib có các hạch khả nghịch dưới tên `ProbabilityTheory.Kernel.IsReversible`, bước `ProbabilityTheory.Kernel.IsReversible.invariant`, phép hợp thành `MeasureTheory.Measure.bind`, và các ma trận dưới tên `Matrix` [@mathlib2026]. Mathlib chưa có hạch Metropolis-Hastings, bộ lấy mẫu Gibbs hay thứ tự Peskun.

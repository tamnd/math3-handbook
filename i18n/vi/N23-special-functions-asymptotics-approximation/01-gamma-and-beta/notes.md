---
title: "Ghi chú"
source: content/N23-special-functions-asymptotics-approximation/01-gamma-and-beta/notes.md
source_hash: "dc5b9f31"
translator: agent
reviewed_by: ""
---

## Lịch sử

Leonhard Euler tìm ra hàm gamma trong các năm 1729 và 1730. Ông mô tả hàm này trong các bức thư gửi Christian Goldbach, trước hết dưới dạng một tích vô hạn, sau đó dưới dạng một tích phân. Philip Davis kể lại câu chuyện này [@davis1959].

Carl Friedrich Gauss lấy công thức giới hạn @eq:gz-gauss làm định nghĩa trong công trình của ông về chuỗi siêu bội [@gauss1813b]. Công thức nhân và các giá trị của hàm digamma tại các điểm hữu tỉ cũng nằm trong công trình ấy. Các cận của @cor:gmfn-gauss-bounds đến từ chứng minh của @thm:gmfn-bohr-mollerup.

Joseph Ludwig Raabe tìm ra tích phân của $\ln \Gamma$ trên một khoảng có độ dài 1 [@raabe1843], và Ernst Eduard Kummer tìm ra chuỗi Fourier của @exr:gmfn-kummer [@kummer1847b]. Hermann Hankel đưa ra chu tuyến của @sec:gmfn-hankel, ngày nay mang tên ông [@olver2026, Mục 5.9(i)].

Năm 1886, Otto Hölder chứng minh rằng $\Gamma$ không thỏa mãn phương trình vi phân đại số nào có các hệ số là hàm hữu tỉ [@holder1886]. Vậy $\Gamma$ không phải là nghiệm của một phương trình giống như các phương trình của hàm mũ hay của các hàm Bessel. Đây là một lý do khiến người ta tìm những tính chất khác xác định $\Gamma$. Harald Bohr và Johannes Mollerup công bố định lý của họ năm 1922 trong một giáo trình giải tích bằng tiếng Đan Mạch. Emil Artin đưa định lý này thành trung tâm của một cuốn sách ngắn [@artin1931]. Helmut Wielandt tìm ra định lý của ông năm 1939. Định lý ấy vẫn ít được biết đến, và Reinhold Remmert viết một bài báo về nó với một số ứng dụng [@remmert1996].

## Đi tiếp từ đây

Chương 2 tìm độ lớn của $\Gamma$ trên toàn mặt phẳng có vết cắt. Chương đó đưa ra công thức Stirling cùng các cận sai số, và giải thích vì sao quy tắc hình thang của @sec:gmfn-computing chính xác đến thế. Chương 7 dùng ký hiệu Pochhammer cho chuỗi siêu bội, và giá trị của chuỗi này tại 1 là một thương của bốn hàm gamma. Chu tuyến Hankel trở lại với các hàm Bessel ở Chương 9 và với biến đổi Laplace ngược ở Chương 10. Ở Chương 11, $\Gamma$ là biến đổi Mellin của $e^{-x}$, và các cực điểm của nó cho chuỗi lũy thừa của $e^{-x}$.

## Sách khác

[@andrewsaskeyroy1999, Chương 1] có hầu hết các định lý của chương này và nhiều tích phân khác nữa. Đây là cuốn sách nên đọc tiếp nhất. [@artin1931] chứng minh các kết quả chính trên trục thực từ tính lồi trong vài trang. [@olver2026, Chương 5, 7 và 8] là tài liệu tra cứu công thức, với đồ thị, bảng và danh sách chương trình. [@schmelzertrefethen2007] so sánh các chu tuyến và các xấp xỉ hữu tỉ của $1/\Gamma$.

Trong Mathlib [@mathlib2026], các hàm này là `Real.Gamma`, `Complex.Gamma` và `Complex.betaIntegral`. Tính lồi của $\ln \Gamma$ là `Real.convexOn_log_Gamma`, và định lý Bohr-Mollerup là `Real.eq_Gamma_of_log_convex`. Hàm digamma là `Complex.digamma`, với quy tắc `Complex.digamma_apply_add_one`, công thức phản xạ `Complex.digamma_one_sub` và giá trị `Complex.digamma_one_half`. Các thể tích của @cor:gmfn-p-balls là `MeasureTheory.volume_sum_rpow_le` với $p \ge 1$. Hàm gamma không đầy đủ dưới là `Complex.partialGamma`. Mathlib không có định lý Wielandt, không có công thức nhân cho nhiều hơn hai thừa số, không có định lý Gauss về $\psi(\frac pq)$, không có tích phân Dirichlet và không có tích phân chu tuyến cho $1/\Gamma$.
